"""Phân tích hành vi bỏ giỏ hàng - NovaRetail v1.0 (thuyết minh Nhóm 4-ST3, bước 1-10).

Chạy: python analysis.py  -> bảng in ra màn hình, lưu CSV + summary.txt vào outputs/.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import chi2_contingency
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import RepeatedStratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from statsmodels.stats.multitest import multipletests

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "NovaRetail_Dataset_v1.0.csv"
OUT = ROOT / "outputs"
SEED = 20260910

ARMS = {"Control": "control", "Generic Email": "generic_email", "Personalised Email": "personalised_email",
        "Paid Social": "paid_social", "10% Discount": "discount_10"}
TREATED = [a for a in ARMS.values() if a != "control"]
# Biến hồ sơ biết trước phiên (dùng cho kiểm soát, cân bằng, mô hình)
CAT = ["region", "age_group", "device_type", "traffic_source", "loyalty_tier", "preferred_category"]
NUM = ["customer_tenure_months", "previous_purchases", "recency_days", "new_customer", "historical_spend_gbp"]
COVARS = " + ".join([f"C({c})" for c in CAT] + NUM)
TREAT = "C(arm, Treatment('control'))"
SESSION = ["campaign_clicked", "pages_viewed", "product_views", "session_duration_min"]
MODERATORS = ["loyalty_tier", "device_type", "new_customer", "rfm_segment"]


# ---------- Bước 1: chuẩn bị dữ liệu ----------
def load(path=DATA):
    # "None" là một hạng thành viên, không phải giá trị thiếu; chỉ satisfaction_score được phép trống
    df = pd.read_csv(path, keep_default_na=False, na_values={"satisfaction_score": [""]})
    df["campaign_date"] = pd.to_datetime(df["campaign_date"], format="%d/%m/%Y")
    df["month"] = df["campaign_date"].dt.month
    df["arm"] = df["campaign_group"].map(ARMS)
    assert df["arm"].notna().all(), "campaign_group có giá trị ngoài 5 nhóm"
    df["has_cart"] = (df["cart_additions"] > 0).astype(int)
    df["abandoned"] = ((df["has_cart"] == 1) & (df["converted"] == 0)).astype(int)
    df["new_customer"] = (df["days_since_last_purchase"] == 999).astype(int)  # 999 = chưa từng mua
    df["recency_days"] = df["days_since_last_purchase"].where(df["new_customer"] == 0, 0)
    df["profit_pre_mkt"] = df["gross_profit_gbp"] + df["marketing_cost_gbp"]
    assert not ((df["converted"] == 1) & (df["has_cart"] == 0)).any(), "có đơn mua không qua giỏ"
    return rfm(df)


# ---------- Bước 9 (dùng sớm cho bước 3): phân khúc RFM ----------
def rfm(df):
    df = df.copy()
    b = df[df["new_customer"] == 0]
    quint = lambda s: np.ceil(s.rank(pct=True) * 5).astype(int)  # khách bằng giá trị nhận cùng điểm, không phụ thuộc thứ tự dòng
    r, f, m = 6 - quint(b["days_since_last_purchase"]), quint(b["previous_purchases"]), quint(b["historical_spend_gbp"])
    df.loc[b.index, ["R", "F", "M"]] = np.c_[r, f, m]
    seg = np.select(
        [(r >= 4) & (f >= 4) & (m >= 4), (r >= 3) & (f >= 4), r >= 4, (r <= 2) & (f >= 3), r <= 2],
        ["Champions", "Loyal", "Potential loyalist", "At risk", "Hibernating"], "Need attention")
    df["rfm_segment"] = "Never purchased"
    df.loc[b.index, "rfm_segment"] = seg
    return df


# ---------- Bước 2: phễu ----------
def funnel(df):
    g = df.groupby("arm").agg(customers=("customer_id", "size"),
                              not_bounced=("bounced", lambda s: (s == 0).sum()),
                              with_cart=("has_cart", "sum"), purchased=("converted", "sum"),
                              abandoned=("abandoned", "sum"))
    g.loc["TOTAL"] = g.sum()
    g["abandon_rate"] = g["abandoned"] / g["with_cart"]
    return g


# ---------- Bước 3: tỷ lệ bỏ giỏ nền theo nhóm con (chỉ nhóm đối chứng) ----------
SUBGROUPS = ["loyalty_tier", "new_customer", "device_type", "traffic_source", "age_group",
             "region", "preferred_category", "rfm_segment", "month"]


def baseline_subgroups(df):
    d = df[(df["arm"] == "control") & (df["has_cart"] == 1)]
    rates, tests = [], []
    for v in SUBGROUPS:
        tab = pd.crosstab(d[v], d["abandoned"])
        chi2, p, dof, _ = chi2_contingency(tab)
        tests.append(dict(variable=v, chi2=chi2, dof=dof, p=p, cramers_v=np.sqrt(chi2 / len(d))))  # bảng k x 2
        r = d.groupby(v)["abandoned"].agg(n="size", abandon_rate="mean").reset_index().rename(columns={v: "level"})
        rates.append(r.assign(variable=v))
    tests = pd.DataFrame(tests)
    tests["p_holm"] = multipletests(tests["p"], method="holm")[1]
    return pd.concat(rates)[["variable", "level", "n", "abandon_rate"]], tests


# ---------- Bước 4: kiểm tra cân bằng (SMD) ----------
def balance(df):
    X = pd.get_dummies(df[CAT], dtype=float).join(df[NUM])
    c = X[df["arm"] == "control"]
    smd = pd.DataFrame({a: (X[df["arm"] == a].mean() - c.mean()) / np.sqrt((X[df["arm"] == a].var() + c.var()) / 2)
                        for a in TREATED})
    summary = smd.abs().max().rename("max_abs_smd").to_frame()
    summary["balanced"] = summary["max_abs_smd"] < 0.1
    return smd, summary


# ---------- Bước 5: tác động chiến dịch ----------
OUTCOMES = ["has_cart", "converted", "gross_profit_gbp", "future_90d_revenue_gbp"]


def campaign_effects(df):
    rows = []
    for y in OUTCOMES:
        res = smf.ols(f"{y} ~ {TREAT} + {COVARS}", df).fit(cov_type="HC3")
        ci = res.conf_int()
        for a in TREATED:
            k = f"{TREAT}[T.{a}]"
            rows.append(dict(outcome=y, arm=a, effect=res.params[k], se=res.bse[k],
                             ci_low=ci.loc[k, 0], ci_high=ci.loc[k, 1], p=res.pvalues[k]))
    t = pd.DataFrame(rows)
    t["p_holm"] = t.groupby("outcome")["p"].transform(lambda p: multipletests(p, method="holm")[1])
    return t


def decompose(df):
    """Tách mức tăng tỷ lệ mua = thêm giỏ nhiều hơn + khách có giỏ mua nhiều hơn (cộng đúng bằng tổng)."""
    g = df.groupby("arm").agg(cart_rate=("has_cart", "mean"), conv_rate=("converted", "mean"))
    g["conv_given_cart"] = g["conv_rate"] / g["cart_rate"]
    c = g.loc["control"]
    g["delta_conv"] = g["conv_rate"] - c["conv_rate"]
    g["from_more_carts"] = (g["cart_rate"] - c["cart_rate"]) * c["conv_given_cart"]
    g["from_cart_to_purchase"] = g["cart_rate"] * (g["conv_given_cart"] - c["conv_given_cart"])
    g["share_from_carts"] = g["from_more_carts"] / g["delta_conv"]
    return g


# ---------- Bước 6: hiệu quả kinh tế ----------
def economics(df):
    g = df.groupby("arm").agg(n=("customer_id", "size"), cost_per_customer=("marketing_cost_gbp", "mean"),
                              profit=("gross_profit_gbp", "mean"), profit_pre_mkt=("profit_pre_mkt", "mean"),
                              revenue_90d=("future_90d_revenue_gbp", "mean"))
    c = g.loc["control"]
    g["incr_profit_pre_mkt"] = g["profit_pre_mkt"] - c["profit_pre_mkt"]
    g["incr_profit_net"] = g["profit"] - c["profit"]  # = tăng thêm trước chi phí - chi phí
    # gross_profit đã trừ chi phí marketing -> cộng lại trước khi chia để không tính chi phí hai lần
    g["romi"] = g["incr_profit_pre_mkt"] / g["cost_per_customer"].replace(0, np.nan)
    g["incr_revenue_90d"] = g["revenue_90d"] - c["revenue_90d"]
    g["incr_revenue_90d_per_gbp"] = g["incr_revenue_90d"] / g["cost_per_customer"].replace(0, np.nan)
    return g.sort_values("incr_profit_net", ascending=False)


# ---------- Bước 7: tác động theo nhóm con (kiểm định tương tác) ----------
def mod_term(m):
    return m if m in NUM else f"C({m})"


def interactions(df):
    rows = []
    for y in ["gross_profit_gbp", "converted"]:
        for m in MODERATORS:
            res = smf.ols(f"{y} ~ {TREAT} * {mod_term(m)} + {COVARS}", df).fit(cov_type="HC3")
            names = [n for n in res.params.index if ":" in n and n.startswith(TREAT)]
            R = np.zeros((len(names), len(res.params)))
            for i, n in enumerate(names):
                R[i, res.params.index.get_loc(n)] = 1
            w = res.wald_test(R, scalar=True)
            rows.append(dict(outcome=y, moderator=m, df=len(names), wald_chi2=float(w.statistic), p=float(w.pvalue)))
    t = pd.DataFrame(rows)
    t["p_holm"] = t.groupby("outcome")["p"].transform(lambda p: multipletests(p, method="holm")[1])
    t["significant"] = t["p_holm"] < 0.05
    return t


def effect_by_level(df, by, y="gross_profit_gbp"):
    """Chênh lệch trung bình y của từng chiến dịch so với đối chứng trong mỗi nhóm con."""
    pt = df.pivot_table(values=y, index=by, columns="arm", aggfunc="mean")
    out = pt[TREATED].sub(pt["control"], axis=0)
    out["n"] = df.groupby(by).size()
    return out


# ---------- Bước 8: mô hình bỏ giỏ (khách có giỏ) ----------
def abandonment_model(df):
    d = df[df["has_cart"] == 1]
    # Chỉ biến hồ sơ + nhóm chiến dịch + hành vi trong phiên; không dùng biến sau mua / 90 ngày
    logit = smf.logit(f"abandoned ~ {TREAT} + {COVARS} + {' + '.join(SESSION)}", d).fit(disp=0)
    ci = logit.conf_int()
    odds = pd.DataFrame({"odds_ratio": np.exp(logit.params), "ci_low": np.exp(ci[0]),
                         "ci_high": np.exp(ci[1]), "p": logit.pvalues}).drop("Intercept")

    cat, num = CAT + ["arm"], NUM + SESSION
    pipe = make_pipeline(ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"), cat),
                                            ("num", StandardScaler(), num)]),
                         LogisticRegression(max_iter=2000))
    X, y = d[cat + num], d["abandoned"]
    cv_auc = cross_val_score(pipe, X, y, scoring="roc_auc",
                             cv=RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=SEED))
    early = d["month"] <= 9  # huấn luyện T1-T9, kiểm tra T10-T12: khả năng khái quát theo thời gian
    pipe.fit(X[early], y[early])
    time_auc = roc_auc_score(y[~early], pipe.predict_proba(X[~early])[:, 1])
    perf = pd.DataFrame({"metric": ["cv_auc_mean", "cv_auc_sd", "time_split_auc", "n", "abandon_rate", "pseudo_r2"],
                         "value": [cv_auc.mean(), cv_auc.std(), time_auc, len(d), y.mean(), logit.prsquared]})
    return odds, perf


# ---------- Bước 9: bỏ giỏ và phản ứng chiến dịch theo phân khúc RFM ----------
def segments(df):
    ctrl_cart = df[(df["arm"] == "control") & (df["has_cart"] == 1)]
    seg = effect_by_level(df, "rfm_segment")
    seg.insert(0, "control_abandon_rate", ctrl_cart.groupby("rfm_segment")["abandoned"].mean())
    return seg


# ---------- Bước 10: nhắm đối tượng, đánh giá ngoài mẫu bằng IPW ----------
def ipw_value(arm, y, p, chosen):
    """Lợi nhuận/khách kỳ vọng nếu áp chính sách `chosen`, ước lượng từ dữ liệu gán ngẫu nhiên."""
    return float(np.mean((np.asarray(arm) == np.asarray(chosen)) * np.asarray(y) / np.asarray(p)))


def targeting(df, moderators, n_splits=200, y="gross_profit_gbp"):
    p = df["arm"].map(df["arm"].value_counts(normalize=True)).to_numpy()
    rng = np.random.default_rng(SEED)
    rows = []
    for s in range(n_splits):
        train = rng.random(len(df)) < 0.5
        tr, te, p_te = df[train], df[~train], p[~train]
        best = tr.groupby("arm")[y].mean().idxmax()
        base = ipw_value(te["arm"], te[y], p_te, best)
        for m in moderators:
            rule = tr.groupby([m, "arm"])[y].mean().unstack().idxmax(axis=1)
            chosen = te[m].map(rule).fillna(best)
            val = ipw_value(te["arm"], te[y], p_te, chosen)
            rows.append(dict(moderator=m, baseline_best_arm=base, targeted=val, gain=val - base))
    r = pd.DataFrame(rows)
    out = r.groupby("moderator").agg(baseline_best_arm=("baseline_best_arm", "mean"), targeted=("targeted", "mean"),
                                     gain=("gain", "mean"), gain_sd=("gain", "std"),
                                     win_share=("gain", lambda g: (g > 0).mean()))
    out["rule_full_data"] = [df.groupby([m, "arm"])[y].mean().unstack().idxmax(axis=1).to_dict() for m in out.index]
    return out


def main():
    OUT.mkdir(exist_ok=True)
    df = load()
    pd.set_option("display.width", 200, "display.max_columns", 30, "display.float_format", "{:.4f}".format)
    lines = []

    def show(title, table, name):
        table.to_csv(OUT / f"{name}.csv", encoding="utf-8-sig")
        text = f"\n=== {title} ===\n{table.to_string()}"
        print(text)
        lines.append(text)

    show("B2. Phễu theo nhóm chiến dịch", funnel(df), "02_funnel")
    rates, tests = baseline_subgroups(df)
    show("B3. Tỷ lệ bỏ giỏ nền theo nhóm con (đối chứng)", rates, "03_baseline_rates")
    show("B3. Chi-square + Cramér's V + Holm", tests, "03_chi_square")
    smd, bal = balance(df)
    smd.to_csv(OUT / "04_smd_full.csv", encoding="utf-8-sig")
    show("B4. Cân bằng: |SMD| lớn nhất mỗi nhóm (yêu cầu < 0,1)", bal, "04_balance")
    show("B5. Tác động chiến dịch (OLS, HC3, kiểm soát hồ sơ, Holm theo từng chỉ tiêu)", campaign_effects(df), "05_effects")
    show("B5. Tách mức tăng tỷ lệ mua", decompose(df), "05_decomposition")
    show("B6. Hiệu quả kinh tế (£/khách; ROMI = LN tăng thêm trước CP marketing / CP)", economics(df), "06_economics")
    inter = interactions(df)
    show("B7. Kiểm định tương tác chiến dịch x nhóm con", inter, "07_interactions")
    for m in MODERATORS:
        show(f"B7. Lợi nhuận tăng thêm so với đối chứng theo {m}", effect_by_level(df, m), f"07_effect_by_{m}")
    odds, perf = abandonment_model(df)
    show("B8. Hồi quy logistic bỏ giỏ: odds ratio", odds, "08_logit_odds")
    show("B8. Độ ổn định / khái quát hóa", perf, "08_model_performance")
    show("B9. Phân khúc RFM: bỏ giỏ nền + lợi nhuận tăng thêm theo chiến dịch", segments(df), "09_rfm_segments")
    tgt = targeting(df, MODERATORS)
    sig = inter[inter["outcome"] == "gross_profit_gbp"].set_index("moderator")["significant"]
    tgt.insert(0, "interaction_significant", sig)  # chỉ khẳng định khi tương tác có ý nghĩa (bước 7)
    show("B10. Nhắm theo nhóm con vs chiến dịch tốt nhất cho tất cả (IPW, 200 lần chia 50/50)", tgt, "10_targeting")
    (OUT / "summary.txt").write_text("\n".join(lines), encoding="utf-8")
    print(f"\nĐã lưu kết quả vào {OUT}")


if __name__ == "__main__":
    main()
