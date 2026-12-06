"""Statistical and econometric analysis pipeline for:
'AI in Industries Till Now & How India's Job Market Has Changed' (FY19-FY26).

Loads all verified primary CSVs from ./data/, runs panel regressions,
Within-Firm Fixed Effects, Chow structural break F-tests, Welch t-tests,
crossover/concentration/asymmetry metrics, and outputs ./results/analysis_results.json.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"


def _clean_float(val: Any, digits: int = 4) -> float | None:
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return None
    return round(float(val), digits)


def ols_fit(X: np.ndarray, y: np.ndarray, names: list[str], df_override: int | None = None) -> dict[str, Any]:
    """Fit OLS with exact t-stats, p-values, R2, and SSR."""
    n, k = X.shape
    df_resid = df_override if df_override is not None else (n - k)
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ (X.T @ y)
    y_hat = X @ beta
    resid = y - y_hat
    ssr = float(resid.T @ resid)
    sst = float(((y - y.mean()) ** 2).sum())
    r2 = 1.0 - ssr / sst if sst > 0 else 0.0
    adj_r2 = 1.0 - (1.0 - r2) * (n - 1) / df_resid if df_resid > 0 else 0.0
    sigma2 = ssr / df_resid
    cov = sigma2 * XtX_inv
    se = np.sqrt(np.diag(cov))
    t_vals = beta / se
    p_vals = 2.0 * stats.t.sf(np.abs(t_vals), df=df_resid)

    params = {}
    for i, name in enumerate(names):
        params[name] = {
            "coef": round(float(beta[i]), 6),
            "se": round(float(se[i]), 6),
            "t_stat": round(float(t_vals[i]), 4),
            "p_value": round(float(p_vals[i]), 6),
        }
    return {
        "n": int(n),
        "k_params": int(k),
        "df_resid": int(df_resid),
        "ssr": round(ssr, 8),
        "sst": round(sst, 8),
        "r2": round(r2, 4),
        "adj_r2": round(adj_r2, 4),
        "params": params,
    }


def analyze_big5_panel() -> dict[str, Any]:
    """Analyze the 40-row Big-5 Indian IT services panel (FY19-FY26)."""
    df = pd.read_csv(DATA_DIR / "big5_it_panel_fy19_fy26.csv")
    df["fy_num"] = df["fiscal_year"].str.replace("FY", "", regex=False).astype(int) + 2000
    df = df.sort_values(["company", "fy_num"]).reset_index(drop=True)
    df["rpe_usd"] = (df["revenue_usd_m"] * 1e6) / df["headcount"]

    # Annual aggregate summary (FY19-FY26)
    agg = (
        df.groupby(["fiscal_year", "fy_num", "era"], as_index=False)
        .agg(revenue_usd_m=("revenue_usd_m", "sum"), headcount=("headcount", "sum"))
        .sort_values("fy_num")
        .reset_index(drop=True)
    )
    agg["revenue_usd_b"] = agg["revenue_usd_m"] / 1000.0
    agg["rpe_usd"] = (agg["revenue_usd_m"] * 1e6) / agg["headcount"]
    agg["rev_yoy_pct"] = agg["revenue_usd_m"].pct_change() * 100.0
    agg["hc_yoy_pct"] = agg["headcount"].pct_change() * 100.0
    agg["net_hc_change"] = agg["headcount"].diff()
    agg["idx_rev_fy19"] = agg["revenue_usd_m"] / agg.loc[0, "revenue_usd_m"] * 100.0
    agg["idx_hc_fy19"] = agg["headcount"] / agg.loc[0, "headcount"] * 100.0

    fy19 = agg.loc[agg["fiscal_year"] == "FY19"].iloc[0]
    fy23 = agg.loc[agg["fiscal_year"] == "FY23"].iloc[0]
    fy26 = agg.loc[agg["fiscal_year"] == "FY26"].iloc[0]

    pre_rev_delta_b = (fy23["revenue_usd_m"] - fy19["revenue_usd_m"]) / 1000.0
    pre_hc_delta = int(fy23["headcount"] - fy19["headcount"])
    genai_rev_delta_b = (fy26["revenue_usd_m"] - fy23["revenue_usd_m"]) / 1000.0
    genai_hc_delta = int(fy26["headcount"] - fy23["headcount"])

    era_comparison = {
        "pre_genai_fy19_fy23": {
            "years": 4,
            "rev_start_b": round(float(fy19["revenue_usd_b"]), 3),
            "rev_end_b": round(float(fy23["revenue_usd_b"]), 3),
            "rev_delta_b": round(float(pre_rev_delta_b), 3),
            "rev_growth_pct": round(float((fy23["revenue_usd_m"] / fy19["revenue_usd_m"] - 1) * 100), 2),
            "rev_cagr_pct": round(float(((fy23["revenue_usd_m"] / fy19["revenue_usd_m"]) ** (1 / 4) - 1) * 100), 2),
            "hc_start": int(fy19["headcount"]),
            "hc_end": int(fy23["headcount"]),
            "hc_delta": pre_hc_delta,
            "hc_growth_pct": round(float((fy23["headcount"] / fy19["headcount"] - 1) * 100), 2),
            "hc_cagr_pct": round(float(((fy23["headcount"] / fy19["headcount"]) ** (1 / 4) - 1) * 100), 2),
            "jobs_per_1b_rev": round(float(pre_hc_delta / pre_rev_delta_b), 1),
            "rpe_start_usd": round(float(fy19["rpe_usd"]), 0),
            "rpe_end_usd": round(float(fy23["rpe_usd"]), 0),
            "rpe_change_pct": round(float((fy23["rpe_usd"] / fy19["rpe_usd"] - 1) * 100), 2),
        },
        "genai_era_fy23_fy26": {
            "years": 3,
            "rev_start_b": round(float(fy23["revenue_usd_b"]), 3),
            "rev_end_b": round(float(fy26["revenue_usd_b"]), 3),
            "rev_delta_b": round(float(genai_rev_delta_b), 3),
            "rev_growth_pct": round(float((fy26["revenue_usd_m"] / fy23["revenue_usd_m"] - 1) * 100), 2),
            "rev_cagr_pct": round(float(((fy26["revenue_usd_m"] / fy23["revenue_usd_m"]) ** (1 / 3) - 1) * 100), 2),
            "hc_start": int(fy23["headcount"]),
            "hc_end": int(fy26["headcount"]),
            "hc_delta": genai_hc_delta,
            "hc_growth_pct": round(float((fy26["headcount"] / fy23["headcount"] - 1) * 100), 2),
            "hc_cagr_pct": round(float(((fy26["headcount"] / fy23["headcount"]) ** (1 / 3) - 1) * 100), 2),
            "jobs_per_1b_rev": round(float(genai_hc_delta / genai_rev_delta_b), 1),
            "rpe_start_usd": round(float(fy23["rpe_usd"]), 0),
            "rpe_end_usd": round(float(fy26["rpe_usd"]), 0),
            "rpe_change_pct": round(float((fy26["rpe_usd"] / fy23["rpe_usd"] - 1) * 100), 2),
        },
    }

    # Per-firm scorecard
    firm_rows = []
    for comp, g in df.groupby("company", sort=False):
        g = g.sort_values("fy_num").set_index("fiscal_year")
        r19, r23, r26 = g.loc["FY19", "revenue_usd_m"], g.loc["FY23", "revenue_usd_m"], g.loc["FY26", "revenue_usd_m"]
        h19, h23, h26 = int(g.loc["FY19", "headcount"]), int(g.loc["FY23", "headcount"]), int(g.loc["FY26", "headcount"])
        e19, e23, e26 = g.loc["FY19", "rpe_usd"], g.loc["FY23", "rpe_usd"], g.loc["FY26", "rpe_usd"]
        firm_rows.append({
            "company": comp,
            "rev_fy19_m": round(float(r19), 1),
            "rev_fy23_m": round(float(r23), 1),
            "rev_fy26_m": round(float(r26), 1),
            "hc_fy19": h19,
            "hc_fy23": h23,
            "hc_fy26": h26,
            "rev_delta_pre_m": round(float(r23 - r19), 1),
            "hc_delta_pre": h23 - h19,
            "rev_delta_genai_m": round(float(r26 - r23), 1),
            "rev_pct_genai": round(float((r26 / r23 - 1) * 100), 2),
            "hc_delta_genai": h26 - h23,
            "hc_pct_genai": round(float((h26 / h23 - 1) * 100), 2),
            "rpe_fy19_usd": round(float(e19), 0),
            "rpe_fy23_usd": round(float(e23), 0),
            "rpe_fy26_usd": round(float(e26), 0),
            "rpe_genai_gain_pct": round(float((e26 / e23 - 1) * 100), 2),
        })

    # Firm-year growth panel (n = 35: FY20-FY26)
    g_rows = []
    for comp, grp in df.groupby("company"):
        grp = grp.sort_values("fy_num").copy()
        grp["d_log_rev"] = np.log(grp["revenue_usd_m"] / grp["revenue_usd_m"].shift(1))
        grp["d_log_hc"] = np.log(grp["headcount"] / grp["headcount"].shift(1))
        grp["pct_rev"] = grp["revenue_usd_m"].pct_change() * 100.0
        grp["pct_hc"] = grp["headcount"].pct_change() * 100.0
        grp["pct_rpe"] = grp["rpe_usd"].pct_change() * 100.0
        g_rows.append(grp.dropna(subset=["d_log_rev", "d_log_hc"]))
    gdf = pd.concat(g_rows, ignore_index=True)
    gdf["post_genai"] = (gdf["fy_num"] >= 2024).astype(int)

    pre_g = gdf[gdf["post_genai"] == 0]
    post_g = gdf[gdf["post_genai"] == 1]

    # Era-specific pooled OLS on log differences
    pre_lr = stats.linregress(pre_g["d_log_rev"], pre_g["d_log_hc"])
    post_lr = stats.linregress(post_g["d_log_rev"], post_g["d_log_hc"])

    # Pooled OLS with interaction & Chow test (n=35)
    y = gdf["d_log_hc"].to_numpy()
    x = gdf["d_log_rev"].to_numpy()
    d = gdf["post_genai"].to_numpy()
    dx = d * x

    X_res = np.column_stack([np.ones(len(y)), x])
    X_unr = np.column_stack([np.ones(len(y)), x, d, dx])
    pooled_restricted = ols_fit(X_res, y, ["intercept", "d_log_rev"])
    pooled_unrestricted = ols_fit(X_unr, y, ["intercept", "d_log_rev", "post_genai", "post_x_d_log_rev"])

    ssr_r = pooled_restricted["ssr"]
    ssr_u = pooled_unrestricted["ssr"]
    chow_f = ((ssr_r - ssr_u) / 2.0) / (ssr_u / (len(y) - 4))
    chow_p = float(stats.f.sf(chow_f, 2, len(y) - 4))

    # Within-Firm Fixed Effects (LSDV equivalent via within-firm demeaning)
    gdf_fe = gdf.copy()
    for col in ["d_log_hc", "d_log_rev", "post_genai"]:
        gdf_fe[f"{col}_w"] = gdf_fe[col] - gdf_fe.groupby("company")[col].transform("mean")
    gdf_fe["dx"] = gdf_fe["post_genai"] * gdf_fe["d_log_rev"]
    gdf_fe["dx_w"] = gdf_fe["dx"] - gdf_fe.groupby("company")["dx"].transform("mean")

    n_obs = len(gdf_fe)
    n_firms = gdf_fe["company"].nunique()
    y_w = gdf_fe["d_log_hc_w"].to_numpy()
    X_fe_res = gdf_fe[["d_log_rev_w"]].to_numpy()
    X_fe_unr = gdf_fe[["d_log_rev_w", "post_genai_w", "dx_w"]].to_numpy()

    fe_restricted = ols_fit(X_fe_res, y_w, ["d_log_rev"], df_override=n_obs - n_firms - 1)
    fe_unrestricted = ols_fit(
        X_fe_unr, y_w, ["d_log_rev", "post_genai", "post_x_d_log_rev"], df_override=n_obs - n_firms - 3
    )
    fe_chow_f = ((fe_restricted["ssr"] - fe_unrestricted["ssr"]) / 2.0) / (
        fe_unrestricted["ssr"] / (n_obs - n_firms - 3)
    )
    fe_chow_p = float(stats.f.sf(fe_chow_f, 2, n_obs - n_firms - 3))

    # Welch t-test on firm-year RPE % growth
    welch_rpe = stats.ttest_ind(post_g["pct_rpe"], pre_g["pct_rpe"], equal_var=False)

    annual_records = []
    for _, r in agg.iterrows():
        annual_records.append({
            "fiscal_year": r["fiscal_year"],
            "era": r["era"],
            "revenue_usd_b": round(float(r["revenue_usd_b"]), 3),
            "headcount": int(r["headcount"]),
            "rpe_usd": round(float(r["rpe_usd"]), 0),
            "rev_yoy_pct": _clean_float(r["rev_yoy_pct"], 2),
            "hc_yoy_pct": _clean_float(r["hc_yoy_pct"], 2),
            "net_hc_change": None if pd.isna(r["net_hc_change"]) else int(r["net_hc_change"]),
            "idx_rev_fy19": round(float(r["idx_rev_fy19"]), 2),
            "idx_hc_fy19": round(float(r["idx_hc_fy19"]), 2),
        })

    return {
        "n_firm_years": int(len(df)),
        "n_growth_obs": int(len(gdf)),
        "annual_aggregate": annual_records,
        "era_comparison": era_comparison,
        "firm_scorecard": firm_rows,
        "econometrics": {
            "pre_genai_ols": {
                "n": int(len(pre_g)),
                "elasticity_beta": round(float(pre_lr.slope), 4),
                "intercept": round(float(pre_lr.intercept), 4),
                "pearson_r": round(float(pre_lr.rvalue), 4),
                "r2": round(float(pre_lr.rvalue ** 2), 4),
                "p_value": round(float(pre_lr.pvalue), 6),
                "se": round(float(pre_lr.stderr), 4),
            },
            "genai_era_ols": {
                "n": int(len(post_g)),
                "elasticity_beta": round(float(post_lr.slope), 4),
                "intercept": round(float(post_lr.intercept), 4),
                "pearson_r": round(float(post_lr.rvalue), 4),
                "r2": round(float(post_lr.rvalue ** 2), 4),
                "p_value": round(float(post_lr.pvalue), 6),
                "se": round(float(post_lr.stderr), 4),
            },
            "pooled_interaction": pooled_unrestricted,
            "pooled_chow_test": {
                "f_stat": round(float(chow_f), 4),
                "df1": 2,
                "df2": int(len(y) - 4),
                "p_value": round(float(chow_p), 6),
            },
            "within_fe_interaction": fe_unrestricted,
            "within_fe_chow_test": {
                "f_stat": round(float(fe_chow_f), 4),
                "df1": 2,
                "df2": int(n_obs - n_firms - 3),
                "p_value": round(float(fe_chow_p), 6),
            },
            "rpe_growth_welch_test": {
                "pre_mean_pct": round(float(pre_g["pct_rpe"].mean()), 2),
                "post_mean_pct": round(float(post_g["pct_rpe"].mean()), 2),
                "diff_pp": round(float(post_g["pct_rpe"].mean() - pre_g["pct_rpe"].mean()), 2),
                "t_stat": round(float(welch_rpe.statistic), 4),
                "p_value": round(float(welch_rpe.pvalue), 6),
            },
        },
    }


def analyze_gcc_and_macro(big5_agg: list[dict[str, Any]]) -> dict[str, Any]:
    """Analyze the NASSCOM-GCC macro crossover & Aggregation Illusion."""
    df = pd.read_csv(DATA_DIR / "nasscom_gcc_macro_fy19_fy26.csv")
    b5 = pd.DataFrame(big5_agg)[["fiscal_year", "revenue_usd_b", "headcount"]].rename(
        columns={"revenue_usd_b": "big5_rev_usd_b", "headcount": "big5_hc"}
    )
    m = df.merge(b5, on="fiscal_year", how="left")
    m["big5_hc_m"] = m["big5_hc"] / 1e6

    r19 = m[m["fiscal_year"] == "FY19"].iloc[0]
    r23 = m[m["fiscal_year"] == "FY23"].iloc[0]
    r24 = m[m["fiscal_year"] == "FY24"].iloc[0]
    r26 = m[m["fiscal_year"] == "FY26"].iloc[0]

    # CAGRs FY19 -> FY26 (7 yrs)
    gcc_rev_cagr = ((r26["gcc_rev_usd_b"] / r19["gcc_rev_usd_b"]) ** (1 / 7) - 1) * 100
    gcc_hc_cagr = ((r26["gcc_workforce_m"] / r19["gcc_workforce_m"]) ** (1 / 7) - 1) * 100
    b5_rev_cagr = ((r26["big5_rev_usd_b"] / r19["big5_rev_usd_b"]) ** (1 / 7) - 1) * 100
    b5_hc_cagr = ((r26["big5_hc"] / r19["big5_hc"]) ** (1 / 7) - 1) * 100
    nasscom_rev_cagr = ((r26["nasscom_rev_restated_usd_b"] / r19["nasscom_rev_restated_usd_b"]) ** (1 / 7) - 1) * 100
    nasscom_hc_cagr = ((r26["nasscom_workforce_m"] / r19["nasscom_workforce_m"]) ** (1 / 7) - 1) * 100

    # Revenue gap (Big-5 minus GCC)
    gap_fy19 = float(r19["big5_rev_usd_b"] - r19["gcc_rev_usd_b"])
    gap_fy23 = float(r23["big5_rev_usd_b"] - r23["gcc_rev_usd_b"])
    gap_fy24 = float(r24["big5_rev_usd_b"] - r24["gcc_rev_usd_b"])
    gap_fy26 = float(r26["big5_rev_usd_b"] - r26["gcc_rev_usd_b"])
    # Linear interpolation between FY24 and FY26
    crossover_fy = 2024.0 + 2.0 * (gap_fy24 / (gap_fy24 - gap_fy26))

    # Macro labor intensity (NASSCOM jobs per $1B incremental revenue)
    pre_nasscom_rev_add = float(r23["nasscom_rev_restated_usd_b"] - r19["nasscom_rev_restated_usd_b"])
    pre_nasscom_hc_add = float((r23["nasscom_workforce_m"] - r19["nasscom_workforce_m"]) * 1e6)
    post_nasscom_rev_add = float(r26["nasscom_rev_restated_usd_b"] - r23["nasscom_rev_restated_usd_b"])
    post_nasscom_hc_add = float((r26["nasscom_workforce_m"] - r23["nasscom_workforce_m"]) * 1e6)

    pre_jobs_per_b = pre_nasscom_hc_add / pre_nasscom_rev_add
    post_jobs_per_b = post_nasscom_hc_add / post_nasscom_rev_add
    intensity_drop_pct = (post_jobs_per_b / pre_jobs_per_b - 1) * 100

    # Net job decomposition FY23 -> FY26
    b5_net_23_26 = int(r26["big5_hc"] - r23["big5_hc"])
    gcc_net_23_26 = int(round((r26["gcc_workforce_m"] - r23["gcc_workforce_m"]) * 1e6))
    gcc_net_24_26 = int(round((r26["gcc_workforce_m"] - r24["gcc_workforce_m"]) * 1e6))
    nasscom_net_23_26 = int(round(post_nasscom_hc_add))

    return {
        "cagrs_fy19_fy26_pct": {
            "gcc_revenue": round(float(gcc_rev_cagr), 2),
            "gcc_workforce": round(float(gcc_hc_cagr), 2),
            "big5_revenue": round(float(b5_rev_cagr), 2),
            "big5_workforce": round(float(b5_hc_cagr), 2),
            "nasscom_revenue_restated": round(float(nasscom_rev_cagr), 2),
            "nasscom_workforce": round(float(nasscom_hc_cagr), 2),
        },
        "crossover_metrics": {
            "big5_minus_gcc_fy19_b": round(gap_fy19, 2),
            "big5_minus_gcc_fy23_b": round(gap_fy23, 2),
            "big5_minus_gcc_fy24_b": round(gap_fy24, 2),
            "big5_minus_gcc_fy26_b": round(gap_fy26, 2),
            "gcc_lead_fy26_b": round(-gap_fy26, 2),
            "estimated_crossover_fy": round(float(crossover_fy), 2),
            "gcc_rev_per_employee_fy26_usd": round(float(r26["gcc_rev_usd_b"] * 1e9 / (r26["gcc_workforce_m"] * 1e6)), 0),
        },
        "net_job_decomposition_fy23_fy26": {
            "big5_it_net": b5_net_23_26,
            "gcc_net_fy23_26_est": gcc_net_23_26,
            "gcc_net_fy24_26": gcc_net_24_26,
            "nasscom_total_net": nasscom_net_23_26,
            "rest_of_ecosystem_implied": nasscom_net_23_26 - b5_net_23_26 - gcc_net_23_26,
        },
        "macro_labor_intensity": {
            "pre_fy19_23_rev_delta_b": round(pre_nasscom_rev_add, 1),
            "pre_fy19_23_hc_delta": int(round(pre_nasscom_hc_add)),
            "pre_jobs_per_1b_rev": round(pre_jobs_per_b, 0),
            "post_fy23_26_rev_delta_b": round(post_nasscom_rev_add, 1),
            "post_fy23_26_hc_delta": int(round(post_nasscom_hc_add)),
            "post_jobs_per_1b_rev": round(post_jobs_per_b, 0),
            "intensity_change_pct": round(intensity_drop_pct, 2),
        },
    }


def analyze_mckinsey_funnel() -> dict[str, Any]:
    """Analyze 2017-2026 global AI adoption slopes & EBIT conversion funnel."""
    df = pd.read_csv(DATA_DIR / "mckinsey_ai_adoption_2017_2026.csv")
    pre = df[(df["year"] >= 2018) & (df["year"] <= 2022)]
    post = df[(df["year"] >= 2022) & (df["year"] <= 2026)]

    pre_lr = stats.linregress(pre["year"], pre["any_ai_adoption_pct"])
    post_lr = stats.linregress(post["year"], post["any_ai_adoption_pct"])

    r26 = df[df["year"] == 2026].iloc[0]
    adopt_26 = float(r26["any_ai_adoption_pct"])
    scale_26 = float(r26["enterprise_scaling_pct"])
    any_ebit_26 = float(r26["any_ebit_impact_pct"])
    high_ebit_26 = float(r26["high_ebit_5pct_plus"])

    return {
        "plateau_2018_2022": {
            "slope_pp_per_yr": round(float(pre_lr.slope), 2),
            "r2": round(float(pre_lr.rvalue ** 2), 4),
            "min_pct": float(pre["any_ai_adoption_pct"].min()),
            "max_pct": float(pre["any_ai_adoption_pct"].max()),
        },
        "surge_2022_2026": {
            "slope_pp_per_yr": round(float(post_lr.slope), 2),
            "r2": round(float(post_lr.rvalue ** 2), 4),
            "start_pct": float(post["any_ai_adoption_pct"].iloc[0]),
            "end_pct": float(post["any_ai_adoption_pct"].iloc[-1]),
            "acceleration_vs_plateau_x": round(float(abs(post_lr.slope / pre_lr.slope)), 1),
        },
        "funnel_2026": {
            "adopt_pct": adopt_26,
            "worker_productivity_pct": 80.0,
            "enterprise_scale_pct": scale_26,
            "any_ebit_pct": any_ebit_26,
            "high_ebit_5pct_plus_pct": high_ebit_26,
            "adopt_to_scale_conv_pct": round(scale_26 / adopt_26 * 100.0, 1),
            "adopt_to_any_ebit_conv_pct": round(any_ebit_26 / adopt_26 * 100.0, 1),
            "adopt_to_high_ebit_conv_pct": round(high_ebit_26 / adopt_26 * 100.0, 1),
        },
    }


def analyze_polarization_hubs_asymmetry() -> dict[str, Any]:
    """Analyze Naukri JobSpeak 2026 divergence, GCC HHI, & Stanford Talent-Capital paradox."""
    # 1. Naukri JobSpeak 2026
    nk = pd.read_csv(DATA_DIR / "naukri_jobspeak_2026_divergence.csv")
    ai_series = nk["ai_ml_yoy_pct"].dropna()
    it_series = nk["it_services_yoy_pct"].dropna()
    paired = nk.dropna(subset=["ai_ml_yoy_pct", "it_services_yoy_pct"])
    spread = paired["ai_ml_yoy_pct"] - paired["it_services_yoy_pct"]
    paired_t = stats.ttest_rel(paired["ai_ml_yoy_pct"], paired["it_services_yoy_pct"])
    wilcox = stats.wilcoxon(paired["ai_ml_yoy_pct"], paired["it_services_yoy_pct"])

    naukri_summary = {
        "n_months_total": int(len(nk)),
        "ai_ml_yoy": {
            "n": int(len(ai_series)),
            "mean_pct": round(float(ai_series.mean()), 2),
            "min_pct": float(ai_series.min()),
            "max_pct": float(ai_series.max()),
        },
        "it_services_yoy": {
            "n": int(len(it_series)),
            "mean_pct": round(float(it_series.mean()), 2),
            "min_pct": float(it_series.min()),
            "max_pct": float(it_series.max()),
        },
        "paired_ai_vs_it": {
            "months": paired["month"].tolist(),
            "n": int(len(paired)),
            "ai_mean_pct": round(float(paired["ai_ml_yoy_pct"].mean()), 2),
            "it_mean_pct": round(float(paired["it_services_yoy_pct"].mean()), 2),
            "mean_spread_pp": round(float(spread.mean()), 2),
            "min_spread_pp": float(spread.min()),
            "max_spread_pp": float(spread.max()),
            "paired_t_stat": round(float(paired_t.statistic), 4),
            "paired_p_value": round(float(paired_t.pvalue), 6),
            "wilcoxon_p_value": round(float(wilcox.pvalue), 6),
        },
        "auto_mean_pct": round(float(nk["auto_yoy_pct"].dropna().mean()), 2),
        "senior_16p_mean_pct": round(float(nk["senior_16p_yoy_pct"].dropna().mean()), 2),
        "fresher_0_3y_mean_pct": round(float(nk["fresher_0_3y_yoy_pct"].dropna().mean()), 2),
    }

    # 2. GCC City Concentration
    gcc = pd.read_csv(DATA_DIR / "gcc_city_concentration_fy26.csv")
    shares = gcc["talent_share_pct"].to_numpy(dtype=float)
    hhi = float((shares ** 2).sum())
    t1_shares = gcc[gcc["tier"] == "Tier-1"]["talent_share_pct"].to_numpy(dtype=float)
    t1_sorted = np.sort(t1_shares)
    n_t1 = len(t1_sorted)
    gini_t1 = float(
        np.sum((2 * np.arange(1, n_t1 + 1) - n_t1 - 1) * t1_sorted) / (n_t1 * np.sum(t1_sorted))
    )

    hub_summary = {
        "top2_share_pct": float(gcc.nlargest(2, "talent_share_pct")["talent_share_pct"].sum()),
        "top6_tier1_share_pct": float(t1_shares.sum()),
        "tier2_3_share_pct": float(gcc[gcc["tier"] != "Tier-1"]["talent_share_pct"].sum()),
        "hhi_all_7_buckets": round(hhi, 1),
        "tier1_gini": round(gini_t1, 4),
        "bengaluru_est_workforce_k": float(gcc.loc[gcc["city"] == "Bengaluru", "est_workforce_k"].iloc[0]),
    }

    # 3. Global Talent-Capital Asymmetry
    gl = pd.read_csv(DATA_DIR / "global_ai_talent_vs_capital_2025.csv")
    both = gl.dropna(subset=["rel_ai_skill_penetration", "private_ai_inv_2025_usd_b"]).copy()
    both["log10_cap"] = np.log10(both["private_ai_inv_2025_usd_b"])
    both["z_skill"] = (both["rel_ai_skill_penetration"] - both["rel_ai_skill_penetration"].mean()) / both[
        "rel_ai_skill_penetration"
    ].std(ddof=1)
    both["z_log_cap"] = (both["log10_cap"] - both["log10_cap"].mean()) / both["log10_cap"].std(ddof=1)
    both["talent_surplus_index"] = both["z_skill"] - both["z_log_cap"]
    both = both.sort_values("talent_surplus_index", ascending=False)

    us_row = both[both["country"] == "United States"].iloc[0]
    in_row = both[both["country"] == "India"].iloc[0]

    country_records = []
    for _, r in both.iterrows():
        country_records.append({
            "country": r["country"],
            "private_ai_inv_2025_usd_b": float(r["private_ai_inv_2025_usd_b"]),
            "cum_private_ai_inv_13_24_usd_b": float(r["cum_private_ai_inv_13_24_usd_b"]),
            "rel_ai_skill_penetration": float(r["rel_ai_skill_penetration"]),
            "z_skill": round(float(r["z_skill"]), 3),
            "z_log_cap": round(float(r["z_log_cap"]), 3),
            "talent_surplus_index": round(float(r["talent_surplus_index"]), 3),
        })

    asymmetry_summary = {
        "n_countries_paired": int(len(both)),
        "us_to_india_2025_vc_ratio": round(
            float(us_row["private_ai_inv_2025_usd_b"] / in_row["private_ai_inv_2025_usd_b"]), 2
        ),
        "us_to_india_cum_vc_ratio": round(
            float(us_row["cum_private_ai_inv_13_24_usd_b"] / in_row["cum_private_ai_inv_13_24_usd_b"]), 2
        ),
        "india_to_us_skill_ratio": round(
            float(in_row["rel_ai_skill_penetration"] / us_row["rel_ai_skill_penetration"]), 2
        ),
        "countries": country_records,
    }

    return {
        "naukri_2026": naukri_summary,
        "gcc_hubs": hub_summary,
        "talent_capital_asymmetry": asymmetry_summary,
    }


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    big5 = analyze_big5_panel()
    gcc_macro = analyze_gcc_and_macro(big5["annual_aggregate"])
    mckinsey = analyze_mckinsey_funnel()
    polar_asymm = analyze_polarization_hubs_asymmetry()

    out = {
        "metadata": {
            "project": "AI in Industries Till Now & How India's Job Market Has Changed",
            "period": "FY19-FY26 (2017-2026 global benchmarks)",
            "author": "Muhammed Musharaf",
        },
        "big5_it_panel": big5,
        "gcc_and_macro": gcc_macro,
        "mckinsey_adoption_funnel": mckinsey,
        "polarization_and_asymmetry": polar_asymm,
    }

    out_path = RESULTS_DIR / "analysis_results.json"
    out_path.write_text(json.dumps(out, indent=2), encoding="utf-8")

    # Concise CLI audit printout
    e = big5["era_comparison"]
    ec = big5["econometrics"]
    print("=== BIG-5 IT PANEL (N=40 firm-years, n=35 YoY growth obs) ===")
    print(
        f"Pre-GenAI (FY19-FY23): Rev +${e['pre_genai_fy19_fy23']['rev_delta_b']}B "
        f"(+{e['pre_genai_fy19_fy23']['rev_growth_pct']}%), HC {e['pre_genai_fy19_fy23']['hc_delta']:+,} "
        f"(+{e['pre_genai_fy19_fy23']['hc_growth_pct']}%), Jobs/$1B={e['pre_genai_fy19_fy23']['jobs_per_1b_rev']:+,.0f}, "
        f"RPE ${e['pre_genai_fy19_fy23']['rpe_start_usd']:,.0f}->${e['pre_genai_fy19_fy23']['rpe_end_usd']:,.0f} "
        f"({e['pre_genai_fy19_fy23']['rpe_change_pct']:+.2f}%)"
    )
    print(
        f"GenAI Era (FY23-FY26): Rev +${e['genai_era_fy23_fy26']['rev_delta_b']}B "
        f"(+{e['genai_era_fy23_fy26']['rev_growth_pct']}%), HC {e['genai_era_fy23_fy26']['hc_delta']:+,} "
        f"({e['genai_era_fy23_fy26']['hc_growth_pct']}%), Jobs/$1B={e['genai_era_fy23_fy26']['jobs_per_1b_rev']:+,.0f}, "
        f"RPE ${e['genai_era_fy23_fy26']['rpe_start_usd']:,.0f}->${e['genai_era_fy23_fy26']['rpe_end_usd']:,.0f} "
        f"({e['genai_era_fy23_fy26']['rpe_change_pct']:+.2f}%)"
    )
    print(
        f"Pre-GenAI Elasticity: beta={ec['pre_genai_ols']['elasticity_beta']} "
        f"(r={ec['pre_genai_ols']['pearson_r']}, R2={ec['pre_genai_ols']['r2']}, p={ec['pre_genai_ols']['p_value']})"
    )
    print(
        f"GenAI-Era Elasticity: beta={ec['genai_era_ols']['elasticity_beta']} "
        f"(r={ec['genai_era_ols']['pearson_r']}, R2={ec['genai_era_ols']['r2']}, p={ec['genai_era_ols']['p_value']})"
    )
    print(
        f"Pooled Chow F({ec['pooled_chow_test']['df1']},{ec['pooled_chow_test']['df2']})="
        f"{ec['pooled_chow_test']['f_stat']}, p={ec['pooled_chow_test']['p_value']}"
    )
    print(
        f"Within-FE Chow F({ec['within_fe_chow_test']['df1']},{ec['within_fe_chow_test']['df2']})="
        f"{ec['within_fe_chow_test']['f_stat']}, p={ec['within_fe_chow_test']['p_value']}"
    )
    print(f"Within-FE Interaction params: {ec['within_fe_interaction']['params']}")
    print(f"Welch RPE Growth t-test: {ec['rpe_growth_welch_test']}")
    print("\n=== GCC CROSSOVER & MACRO ===")
    print(f"Crossover: {gcc_macro['crossover_metrics']}")
    print(f"Net Jobs FY23-26: {gcc_macro['net_job_decomposition_fy23_fy26']}")
    print(f"Macro Labor Intensity: {gcc_macro['macro_labor_intensity']}")
    print("\n=== MCKINSEY FUNNEL & SLOPES ===")
    print(mckinsey)
    print("\n=== NAUKRI 2026 / HUBS / STANFORD ASYMMETRY ===")
    print(polar_asymm["naukri_2026"]["paired_ai_vs_it"])
    print(polar_asymm["gcc_hubs"])
    print(
        f"US/India VC={polar_asymm['talent_capital_asymmetry']['us_to_india_2025_vc_ratio']}x, "
        f"India Surplus={polar_asymm['talent_capital_asymmetry']['countries'][0]}"
    )
    print(f"\nSaved full JSON -> {out_path}")


if __name__ == "__main__":
    main()
