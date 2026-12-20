import numpy as np
import pandas as pd

import analysis as a


def test_ipw_recovers_arm_mean():
    arm, y, p = ["x", "y", "x", "y"], [1, 0, 3, 0], [0.5] * 4
    assert a.ipw_value(arm, y, p, "x") == 2.0  # = trung bình y của nhóm x


def test_real_data_checks(tmp_path):
    df = a.load()
    assert df["has_cart"].sum() == 2789 and df.query("arm == 'control'")["has_cart"].sum() == 459
    assert set(df["loyalty_tier"]) == {"None", "Bronze", "Silver", "Gold"}
    assert df.loc[df["new_customer"] == 0, ["R", "F", "M"]].isin([1, 2, 3, 4, 5]).all().all()
    d = a.decompose(df)
    assert np.allclose(d["from_more_carts"] + d["from_cart_to_purchase"], d["delta_conv"])
    e = a.economics(df)
    assert np.allclose(e["incr_profit_net"], e["incr_profit_pre_mkt"] - e["cost_per_customer"])
    # ROMI dùng lợi nhuận TRƯỚC chi phí marketing (không trừ chi phí hai lần)
    assert np.isclose(e.loc["paid_social", "romi"], e.loc["paid_social", "incr_profit_pre_mkt"] / 0.68)
    # Phân khúc RFM không phụ thuộc thứ tự dòng
    shuffled = a.rfm(df.drop(columns=["R", "F", "M", "rfm_segment"]).sample(frac=1, random_state=1))
    assert shuffled.set_index("customer_id")["rfm_segment"].equals(
        df.set_index("customer_id")["rfm_segment"].loc[shuffled["customer_id"]])
    assert a.cart_quantity_audit(df).loc["TOTAL"].tolist() == [1622, 222, 550, 395, 2789]
    a.save_charts(a.funnel(df), a.campaign_effects(df), d, e, tmp_path)
    assert {p.name for p in tmp_path.iterdir()} == {
        f"{name}.{ext}"
        for name in ["02_funnel", "05_financial_effects", "05_conversion_decomposition", "06_economics"]
        for ext in ["svg", "png"]
    }


def test_rfm_holdout_uses_only_training_reference():
    df = a.load()
    train = df[df["month"] <= 9]
    test = df[df["month"] > 9]
    first = test.iloc[:1]
    assert a.rfm(first, reference=train)["rfm_segment"].equals(
        a.rfm(test, reference=train).loc[first.index, "rfm_segment"]
    )
