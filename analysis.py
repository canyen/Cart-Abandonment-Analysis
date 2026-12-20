"""Phân tích hành vi bỏ giỏ hàng - NovaRetail v1.0 (quy trình 9 bước của Nhóm 4-ST3).

Chạy: python analysis.py  -> bảng in ra màn hình, lưu CSV + summary.txt vào outputs/.
"""
from pathlib import Path

import matplotlib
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

matplotlib.use("Agg")
import matplotlib.pyplot as plt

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
ARM_LABELS = {"control": "Đối chứng", "generic_email": "Email thường",
              "personalised_email": "Email cá nhân hóa", "paid_social": "Quảng cáo MXH",
              "discount_10": "Giảm giá 10%"}
ARM_COLORS = {"control": "#6B7280", "generic_email": "#2563EB", "personalised_email": "#059669",
              "paid_social": "#D97706", "discount_10": "#7C3AED"}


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


# ---------- Bước 1: chấm điểm và tạo phân khúc RFM ----------
def rfm(df, reference=None):
    df = df.copy()
    b = df[df["new_customer"] == 0]
    reference = b if reference is None else reference[reference["new_customer"] == 0]

    def quint(s):
        values = np.sort(reference[s.name].to_numpy())
        left = np.searchsorted(values, s, side="left")
        right = np.searchsorted(values, s, side="right")
        rank = (left + right + (right > left)) / 2
        return np.clip(np.ceil(rank / len(values) * 5), 1, 5).astype(int)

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


def cart_quantity_audit(df):
    """Đối chiếu hai tổng số lượng ở cấp phiên."""
    d = df[df["has_cart"] == 1].copy()
    gap = d["items_purchased"] - d["cart_additions"]
    d["quantity_status"] = np.select(
        [d["converted"] == 0, gap < 0, gap == 0],
        ["no_purchase", "purchased_less", "purchased_equal"],
        default="purchased_more",
    )
    counts = pd.crosstab(d["arm"], d["quantity_status"]).reindex(
        columns=["no_purchase", "purchased_less", "purchased_equal", "purchased_more"], fill_value=0
    )
    counts.loc["TOTAL"] = counts.sum()
    return counts.assign(with_cart=counts.sum(axis=1))


# ---------- Bước 3: tỷ lệ bỏ giỏ nền theo nhóm con (chỉ nhóm đối chứng) ----------
SUBGROUPS = ["loyalty_tier", "new_customer", "device_type", "traffic_source", "age_group",
             "region", "preferred_category", "rfm_segment", "month"]


def baseline_subgroups(df):
    d = df[(df["arm"] == "control") & (df["has_cart"] == 1)]
    rates, tests = [], []
    for v in SUBGROUPS:
        tab = pd.crosstab(d[v], d["abandoned"])
        chi2, p, dof, expected = chi2_contingency(tab)
        tests.append(dict(variable=v, chi2=chi2, dof=dof, p=p, cramers_v=np.sqrt(chi2 / len(d)),
                          min_expected=expected.min(), share_expected_lt_5=(expected < 5).mean()))
        r = d.groupby(v)["abandoned"].agg(n="size", abandon_rate="mean").reset_index().rename(columns={v: "level"})
        rates.append(r.assign(variable=v))
    tests = pd.DataFrame(tests)
    tests["p_holm"] = multipletests(tests["p"], method="holm")[1]
    return pd.concat(rates)[["variable", "level", "n", "abandon_rate"]], tests


def adjusted_baseline(df):
    """Logistic đa biến ở khách có giỏ trong nhóm đối chứng."""
    data = df[(df["arm"] == "control") & (df["has_cart"] == 1)]
    _, odds = fit_logit(data, "abandoned", COVARS)
    return odds.assign(p_holm=multipletests(odds["p"], method="holm")[1])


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
            # Phân khúc Never purchased đã chứa thông tin new_customer.
            covars = COVARS
            if m == "rfm_segment":
                covars = " + ".join(term for term in COVARS.split(" + ") if term != "new_customer")
            res = smf.ols(f"{y} ~ {TREAT} * {mod_term(m)} + {covars}", df).fit(cov_type="HC3")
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


def segments(df):
    """Bảng mô tả theo RFM ở bước 7, dùng chung tỷ lệ bỏ giỏ nền của bước 3."""
    ctrl_cart = df[(df["arm"] == "control") & (df["has_cart"] == 1)]
    seg = effect_by_level(df, "rfm_segment")
    seg.insert(0, "control_abandon_rate", ctrl_cart.groupby("rfm_segment")["abandoned"].mean())
    return seg


# ---------- Bước 8: hai mô hình logistic theo giai đoạn ----------
def fit_logit(data, outcome, predictors):
    result = smf.logit(f"{outcome} ~ {predictors}", data).fit(disp=0)
    ci = result.conf_int()
    odds = pd.DataFrame({"odds_ratio": np.exp(result.params), "ci_low": np.exp(ci[0]),
                         "ci_high": np.exp(ci[1]), "p": result.pvalues}).drop("Intercept")
    return result, odds


def stage_logit(data, outcome):
    return fit_logit(data, outcome, f"{TREAT} + {COVARS} + {' + '.join(SESSION)}")


def compare_cart_stages(add_odds, abandon_odds):
    if not add_odds.index.equals(abandon_odds.index):
        raise ValueError("Hai mô hình cần cùng hệ số và nhóm tham chiếu để đối chiếu.")

    comparison = add_odds.add_prefix("add_").join(abandon_odds.add_prefix("abandon_"))
    for stage in ("add", "abandon"):
        comparison[f"{stage}_p_holm"] = multipletests(comparison[f"{stage}_p"], method="holm")[1]

    def direction(ratio):
        return np.select([ratio > 1, ratio < 1], ["Tăng", "Giảm"], default="Bằng 1")

    comparison["add_direction"] = direction(comparison["add_odds_ratio"])
    comparison["abandon_direction"] = direction(comparison["abandon_odds_ratio"])
    comparison["both_increase_holm"] = (
        (comparison["add_odds_ratio"] > 1) & (comparison["abandon_odds_ratio"] > 1)
        & (comparison["add_p_holm"] < 0.05) & (comparison["abandon_p_holm"] < 0.05)
    )
    return comparison.sort_values("both_increase_holm", ascending=False, kind="stable")


def abandonment_model(df):
    d = df[df["has_cart"] == 1]
    logit, odds = stage_logit(d, "abandoned")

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


def prediction_time_check(df):
    """So sánh AUC trên cùng tập kiểm tra theo thời gian trong mỗi giai đoạn."""
    rows = []
    for outcome, data in [("has_cart", df), ("abandoned", df[df["has_cart"] == 1])]:
        early = data["month"] <= 9
        y = data[outcome]
        cat = CAT + ["arm"]
        for feature_set, num in [("profile_and_arm", NUM), ("full_session", NUM + SESSION)]:
            X = data[cat + num]
            model = make_pipeline(ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"), cat),
                                                     ("num", StandardScaler(), num)]),
                                  LogisticRegression(max_iter=2000))
            model.fit(X[early], y[early])
            auc = roc_auc_score(y[~early], model.predict_proba(X[~early])[:, 1])
            rows.append(dict(outcome=outcome, feature_set=feature_set, n_train=int(early.sum()),
                             n_test=int((~early).sum()), test_rate=y[~early].mean(), test_auc=auc))
    return pd.DataFrame(rows).set_index(["outcome", "feature_set"])


# ---------- Bước 9: đánh giá phương án chọn chiến dịch ngoài mẫu bằng IPW ----------
def ipw_value(arm, y, p, chosen):
    """Lợi nhuận/khách kỳ vọng nếu áp chính sách `chosen`, ước lượng từ dữ liệu gán ngẫu nhiên."""
    return float(np.mean((np.asarray(arm) == np.asarray(chosen)) * np.asarray(y) / np.asarray(p)))


def targeting(df, moderators, n_splits=200, y="gross_profit_gbp", min_arm_n=20):
    p = df["arm"].map(df["arm"].value_counts(normalize=True)).to_numpy()
    rng = np.random.default_rng(SEED)
    rows = []
    def choose_rule(data, moderator):
        stats = data.groupby([moderator, "arm"])[y].agg(["mean", "size"])
        eligible = stats["mean"].where(stats["size"] >= min_arm_n).unstack().dropna(how="all")
        return eligible.idxmax(axis=1)

    for _ in range(n_splits):
        train = rng.random(len(df)) < 0.5
        tr, te, p_te = df[train], df[~train], p[~train]
        best = tr.groupby("arm")[y].mean().idxmax()
        base = ipw_value(te["arm"], te[y], p_te, best)
        rfm_tr, rfm_te = (rfm(tr), rfm(te, reference=tr)) if "rfm_segment" in moderators else (tr, te)
        for m in moderators:
            fit_data, holdout = (rfm_tr, rfm_te) if m == "rfm_segment" else (tr, te)
            rule = choose_rule(fit_data, m)
            mapped = holdout[m].map(rule)
            chosen = mapped.fillna(best)
            val = ipw_value(te["arm"], te[y], p_te, chosen)
            rows.append(dict(moderator=m, baseline_best_arm=base, targeted=val, gain=val - base,
                             fallback_share=mapped.isna().mean()))
    r = pd.DataFrame(rows)
    out = r.groupby("moderator").agg(baseline_best_arm=("baseline_best_arm", "mean"), targeted=("targeted", "mean"),
                                     gain=("gain", "mean"), gain_sd=("gain", "std"),
                                     gain_p025=("gain", lambda g: g.quantile(0.025)),
                                     gain_p975=("gain", lambda g: g.quantile(0.975)),
                                     fallback_share=("fallback_share", "mean"),
                                     win_share=("gain", lambda g: (g > 0).mean()))
    out["rule_full_data"] = [choose_rule(df, m).to_dict() for m in out.index]
    return out


def save_funnel_chart(funnel_table, out):
    stages = ["customers", "not_bounced", "with_cart", "purchased"]
    labels = ["Tổng khách", "Không thoát", "Có giỏ", "Mua hàng"]
    levels = np.arange(len(stages))
    counts = funnel_table.loc["TOTAL", stages]
    rates = 100 * counts / counts["customers"]
    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=150, constrained_layout=True)
    ax.barh(levels, rates, left=-rates / 2, height=0.44,
            color=["#BFDBFE", "#60A5FA", "#2563EB", "#1E3A8A"])
    for level, count, rate in zip(levels, counts, rates):
        count_label = f"{count:,.0f}".replace(",", ".")
        rate_label = f"{rate:.1f}".replace(".", ",").removesuffix(",0")
        ax.text(0, level + 0.27, f"{count_label} khách ({rate_label}%)", ha="center", va="top", fontsize=10)
    ax.set(title="Phễu chuyển đổi tổng thể", xlim=(-54, 54), ylim=(len(stages) - 0.4, -0.45),
           xticks=[], yticks=levels, yticklabels=labels)
    ax.grid(False)
    ax.tick_params(axis="y", length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.savefig(out / "02_funnel.svg", metadata={"Date": None})
    fig.savefig(out / "02_funnel.png")
    plt.close(fig)


def save_financial_chart(effects, out):
    outcomes = {"gross_profit_gbp": "Lợi nhuận ròng", "future_90d_revenue_gbp": "Doanh thu 90 ngày"}
    data = effects[effects["outcome"].isin(outcomes)]
    arms = data[data["outcome"] == "gross_profit_gbp"].sort_values("effect", ascending=False)["arm"]
    levels = np.arange(len(arms))
    fig, axes = plt.subplots(2, 1, figsize=(9, 6.5), dpi=150, sharex=True, constrained_layout=True)
    fig.suptitle("Tác động tài chính so với đối chứng\nKTC 95% chưa hiệu chỉnh · * p Holm < 0,05")
    for ax, (outcome, title) in zip(axes, outcomes.items()):
        rows = data[data["outcome"] == outcome].set_index("arm").loc[arms]
        estimates = rows["effect"]
        significant = rows["p_holm"] < 0.05
        ax.barh(levels, estimates, height=0.48, color=np.where(significant, "#2563EB", "#CBD5E1"))
        ax.errorbar(estimates, levels, xerr=[estimates - rows["ci_low"], rows["ci_high"] - estimates],
                    fmt="o", markersize=3, color="#1E293B", capsize=3, linewidth=1.2)
        for level, effect, sig in zip(levels, estimates, significant):
            label = f"{effect:+.2f}".replace(".", ",") + (" *" if sig else "")
            ax.text(1.02, level, label, transform=ax.get_yaxis_transform(), va="center")
        ax.axvline(0, color="#64748B", linewidth=1)
        ax.set(title=title, yticks=levels, yticklabels=[ARM_LABELS[a] for a in arms],
               ylim=(len(arms) - 0.5, -0.5))
        ax.grid(False)
        ax.grid(axis="x", alpha=0.2)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        ax.spines[["top", "right", "left"]].set_visible(False)
    axes[-1].set_xlabel("Tác động đã điều chỉnh (£/khách)")
    fig.savefig(out / "05_financial_effects.svg", metadata={"Date": None})
    fig.savefig(out / "05_financial_effects.png")
    plt.close(fig)


def save_charts(funnel_table, effects, decomposition, economic, out):
    """Lưu bốn biểu đồ quyết định chính dưới dạng SVG, không làm thay đổi bảng phân tích."""
    out.mkdir(parents=True, exist_ok=True)
    treated_labels = [ARM_LABELS[a] for a in TREATED]
    style = {"font.family": "DejaVu Sans", "axes.spines.top": False, "axes.spines.right": False,
             "axes.grid": True, "axes.axisbelow": True, "grid.alpha": 0.2, "figure.dpi": 120}

    with plt.rc_context(style):
        save_funnel_chart(funnel_table, out)

        save_financial_chart(effects, out)

        d = decomposition.loc[TREATED]
        carts = d["from_more_carts"] * 100
        checkout = d["from_cart_to_purchase"] * 100
        fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
        ax.bar(treated_labels, carts, label="Từ thêm giỏ nhiều hơn", color="#60A5FA")
        ax.bar(treated_labels, checkout, bottom=carts, label="Từ giỏ đến mua tốt hơn", color="#059669")
        for i, total in enumerate((carts + checkout).to_numpy()):
            ax.text(i, total + 0.15, f"{total:.1f}", ha="center", va="bottom")
        ax.set(title="Nguồn tạo ra mức tăng chuyển đổi", ylabel="Mức tăng tỷ lệ mua (điểm %)")
        ax.tick_params(axis="x", rotation=12)
        ax.legend(frameon=False)
        fig.savefig(out / "05_conversion_decomposition.svg", metadata={"Date": None})
        fig.savefig(out / "05_conversion_decomposition.png")
        plt.close(fig)

        d = economic.loc[TREATED]
        fig, ax = plt.subplots(figsize=(8, 5), constrained_layout=True)
        for i, arm in enumerate(TREATED):
            x, y = d.loc[arm, ["cost_per_customer", "incr_profit_net"]]
            ax.scatter(x, y, s=80, color=ARM_COLORS[arm])
            ax.annotate(ARM_LABELS[arm], (x, y), xytext=(6, 7 if i % 2 else -13), textcoords="offset points")
        ax.axhline(0, color="#6B7280", linewidth=1)
        ax.set(title="Chi phí và lợi nhuận ròng tăng thêm", xlabel="Chi phí marketing (£/khách)",
               ylabel="Lợi nhuận ròng tăng thêm (£/khách)")
        fig.savefig(out / "06_economics.svg", metadata={"Date": None})
        fig.savefig(out / "06_economics.png")
        plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    df = load()
    pd.set_option("display.width", 200, "display.max_columns", 30, "display.float_format", "{:.4f}".format)
    lines = []

    def show(title, table, name):
        table.to_csv(OUT / f"{name}.csv", encoding="utf-8-sig")
        table_text = "\n".join(line.rstrip() for line in table.to_string().splitlines())
        text = f"\n=== {title} ===\n{table_text}"
        print(text)
        lines.append(text)

    funnel_table = funnel(df)
    show("B2. Phễu toàn bộ mẫu và theo nhóm chiến dịch", funnel_table, "02_funnel")
    show("B2. Đối chiếu số lượng thêm giỏ và mua", cart_quantity_audit(df), "02_cart_quantities")
    rates, tests = baseline_subgroups(df)
    show("B3. Tỷ lệ bỏ giỏ nền theo nhóm con (đối chứng)", rates, "03_baseline_rates")
    show("B3. Chi-square + Cramér's V + Holm", tests, "03_chi_square")
    show("B3. Logistic đa biến trên nhóm đối chứng có giỏ", adjusted_baseline(df), "03_adjusted_baseline")
    smd, bal = balance(df)
    smd.to_csv(OUT / "04_smd_full.csv", encoding="utf-8-sig")
    show("B4. Cân bằng: |SMD| lớn nhất mỗi nhóm (yêu cầu < 0,1)", bal, "04_balance")
    effects = campaign_effects(df)
    decomposition = decompose(df)
    economic = economics(df)
    show("B5. Tác động chiến dịch (OLS, HC3, kiểm soát hồ sơ, Holm theo từng chỉ tiêu)", effects, "05_effects")
    show("B5. Phân rã mô tả mức tăng tỷ lệ mua", decomposition, "05_decomposition")
    show("B6. Hiệu quả kinh tế (£/khách; ROMI = LN tăng thêm trước CP marketing / CP)", economic, "06_economics")
    save_charts(funnel_table, effects, decomposition, economic, OUT / "charts")
    inter = interactions(df)
    show("B7. Kiểm định tương tác chiến dịch x nhóm con", inter, "07_interactions")
    for m in MODERATORS:
        show(f"B7. Chênh lệch lợi nhuận mô tả so với đối chứng theo {m}", effect_by_level(df, m), f"07_effect_by_{m}")
    show("B7. Mô tả theo RFM: bỏ giỏ nền và chênh lệch lợi nhuận theo chiến dịch", segments(df), "07_rfm_segments")
    _, add_odds = stage_logit(df, "has_cart")
    odds, perf = abandonment_model(df)
    comparison = compare_cart_stages(add_odds, odds)
    show("B8A. Thêm giỏ trên toàn mẫu: odds ratio", add_odds, "08_add_cart_odds")
    show("B8B. Không mua trong phiên ở khách có giỏ: odds ratio", odds, "08_logit_odds")
    show("B8B. Độ ổn định / khái quát hóa", perf, "08_model_performance")
    show("B8C. Đối chiếu thêm giỏ và không mua trong phiên", comparison, "08_cart_stage_comparison")
    show("B8D. Đánh giá theo thời điểm có dữ liệu", prediction_time_check(df), "08_prediction_time")
    tgt = targeting(df, MODERATORS)
    sig = inter[inter["outcome"] == "gross_profit_gbp"].set_index("moderator")["significant"]
    tgt.insert(0, "interaction_significant", sig)  # chỉ khẳng định khi tương tác có ý nghĩa (bước 7)
    show("B9. Đánh giá phương án chọn chiến dịch (IPW ngoài mẫu, 200 lần chia ngẫu nhiên)", tgt, "09_targeting")
    (OUT / "summary.txt").write_text("\n".join(lines), encoding="utf-8")
    print(f"\nĐã lưu kết quả vào {OUT}")


if __name__ == "__main__":
    main()
