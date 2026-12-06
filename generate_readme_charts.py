"""Generate 4 publication-grade dark-mode SVG visualizations for README.md.

Reads directly from ./data/*.csv and ./results/analysis_results.json.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_PATH = BASE_DIR / "results" / "analysis_results.json"
ASSETS_DIR = BASE_DIR / "assets"

BG = "#070B14"
CARD = "#0F172A"
FG = "#F8FAFC"
MUTED = "#94A3B8"
GRID = "#1E293B"
CYAN = "#38BDF8"
INDIGO = "#818CF8"
PURPLE = "#C084FC"
AMBER = "#FBBF24"
RED = "#F87171"
GREEN = "#34D399"

plt.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans"],
    "text.color": FG,
    "svg.fonttype": "none",
    "text.parse_math": False,
})


def style_ax(ax: plt.Axes) -> None:
    ax.set_facecolor(CARD)
    for spine in ax.spines.values():
        spine.set_color(GRID)
        spine.set_linewidth(1.1)
    ax.tick_params(colors=MUTED, labelsize=10.5)
    ax.grid(color=GRID, linewidth=0.9, alpha=0.85)
    ax.set_axisbelow(True)


def add_header_footer(fig: plt.Figure, tag: str, title: str, footer: str) -> None:
    fig.text(0.045, 0.945, tag, fontsize=10.5, color=CYAN, family="Consolas", weight="bold")
    fig.text(0.045, 0.908, title, fontsize=17.5, color=FG, weight="bold")
    fig.add_artist(plt.Line2D([0.045, 0.955], [0.065, 0.065], color=GRID, lw=1.0))
    fig.text(0.045, 0.032, footer, fontsize=9.5, color=MUTED)
    fig.text(0.955, 0.032, "Muhammed Musharaf  ·  Senior AI Engineer", fontsize=9.5, color=MUTED, ha="right")


def save_svg(fig: plt.Figure, name: str, preview_dir: Path | None = None) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    svg_path = ASSETS_DIR / name
    fig.savefig(svg_path, format="svg", facecolor=BG)
    if preview_dir is not None:
        preview_dir.mkdir(parents=True, exist_ok=True)
        fig.savefig(preview_dir / name.replace(".svg", ".png"), dpi=130, facecolor=BG)
    plt.close(fig)
    print(f"Saved {svg_path}")


def chart_01_big5_decoupling(res: dict, preview_dir: Path | None) -> None:
    df = pd.read_csv(DATA_DIR / "big5_it_panel_fy19_fy26.csv")
    df["fy_num"] = df["fiscal_year"].str.replace("FY", "", regex=False).astype(int) + 2000
    df = df.sort_values(["company", "fy_num"])
    ann = pd.DataFrame(res["big5_it_panel"]["annual_aggregate"])
    ec = res["big5_it_panel"]["econometrics"]
    era = res["big5_it_panel"]["era_comparison"]

    # Firm-year growth panel
    g_list = []
    for _, grp in df.groupby("company"):
        grp = grp.sort_values("fy_num").copy()
        grp["pct_rev"] = grp["revenue_usd_m"].pct_change() * 100.0
        grp["pct_hc"] = grp["headcount"].pct_change() * 100.0
        grp["post"] = grp["fy_num"] >= 2024
        g_list.append(grp.dropna(subset=["pct_rev", "pct_hc"]))
    gdf = pd.concat(g_list, ignore_index=True)

    fig = plt.figure(figsize=(14, 6.4), facecolor=BG)
    add_header_footer(
        fig,
        "BIG-5 INDIAN IT SERVICES  ·  N = 40 AUDITED FIRM-YEARS (FY19–FY26)",
        "The Great Decoupling: Revenue Kept Growing While Headcount Contracted",
        "Sources: TCS, Infosys, HCLTech, Wipro & Tech Mahindra Annual Reports / Q4 Filings (FY19–FY26)",
    )

    # Left: Indexed Revenue vs Headcount
    ax1 = fig.add_axes([0.06, 0.16, 0.41, 0.67])
    style_ax(ax1)
    x = np.arange(len(ann))
    ax1.axvspan(4, 7, color=AMBER, alpha=0.08)
    ax1.axvline(4, color=AMBER, ls="--", lw=1.3, alpha=0.85)
    ax1.plot(x, ann["idx_rev_fy19"], marker="o", lw=2.8, ms=6.5, color=CYAN, label="Combined Revenue (FY19 = 100)")
    ax1.plot(x, ann["idx_hc_fy19"], marker="s", lw=2.8, ms=6.0, color=AMBER, label="Combined Headcount (FY19 = 100)")
    ax1.fill_between(x[4:], ann["idx_hc_fy19"].iloc[4:], ann["idx_rev_fy19"].iloc[4:], color=AMBER, alpha=0.14)

    ax1.set_xticks(x)
    ax1.set_xticklabels(ann["fiscal_year"], fontsize=10)
    ax1.set_ylim(93, 165)
    ax1.set_ylabel("Index (FY19 = 100)", fontsize=11, color=MUTED)
    ax1.set_title("A. Aggregate Scissor Break (FY19–FY26)", fontsize=12.5, color=FG, weight="bold", loc="left", pad=10)
    ax1.legend(loc="upper left", frameon=True, facecolor=BG, edgecolor=GRID, fontsize=9.5)

    ax1.text(4.15, 159.5, "GenAI Era (FY23→FY26)", fontsize=9.5, color=AMBER, weight="bold")
    ax1.text(
        4.15,
        155.5,
        f"Rev: +${era['genai_era_fy23_fy26']['rev_delta_b']:.2f}B (+{era['genai_era_fy23_fy26']['rev_growth_pct']:.1f}%)\n"
        f"Jobs: {era['genai_era_fy23_fy26']['hc_delta']:,} ({era['genai_era_fy23_fy26']['hc_growth_pct']:.1f}%)",
        fontsize=9.1,
        color=FG,
        family="Consolas",
        va="top",
        bbox=dict(facecolor=BG, edgecolor=GRID, boxstyle="round,pad=0.35"),
    )
    ax1.annotate(
        f"RPE: ${era['genai_era_fy23_fy26']['rpe_start_usd']:,.0f} → ${era['genai_era_fy23_fy26']['rpe_end_usd']:,.0f}\n"
        f"(+{era['genai_era_fy23_fy26']['rpe_change_pct']:.2f}%)",
        xy=(7, ann["idx_rev_fy19"].iloc[-1]),
        xytext=(4.35, 117),
        fontsize=9.2,
        color=GREEN,
        family="Consolas",
        weight="bold",
        arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.2),
        bbox=dict(facecolor=BG, edgecolor=GREEN, alpha=0.9, boxstyle="round,pad=0.3"),
    )

    # Right: Firm-Year Elasticity Shift
    ax2 = fig.add_axes([0.555, 0.16, 0.40, 0.67])
    style_ax(ax2)
    pre = gdf[~gdf["post"]]
    post = gdf[gdf["post"]]
    ax2.scatter(pre["pct_rev"], pre["pct_hc"], s=58, color=CYAN, alpha=0.88, edgecolor=BG, lw=0.7,
                label=f"Pre-GenAI FY20–23 (n={len(pre)}, β={ec['pre_genai_ols']['elasticity_beta']:.2f})")
    ax2.scatter(post["pct_rev"], post["pct_hc"], s=65, marker="D", color=AMBER, alpha=0.92, edgecolor=BG, lw=0.7,
                label=f"GenAI Era FY24–26 (n={len(post)}, β={ec['genai_era_ols']['elasticity_beta']:.2f})")

    # Regression lines in percentage space for visual clarity
    for sub, col, ls in [(pre, CYAN, "-"), (post, AMBER, "--")]:
        b = np.polyfit(sub["pct_rev"], sub["pct_hc"], 1)
        xs = np.linspace(sub["pct_rev"].min() - 1, sub["pct_rev"].max() + 1, 20)
        ax2.plot(xs, np.polyval(b, xs), color=col, lw=2.3, ls=ls)

    ax2.axhline(0, color=MUTED, lw=0.9, alpha=0.5)
    ax2.axvline(0, color=MUTED, lw=0.9, alpha=0.5)
    ax2.set_xlabel("Annual Revenue Growth (%)", fontsize=11, color=MUTED)
    ax2.set_ylabel("Annual Headcount Growth (%)", fontsize=11, color=MUTED)
    ax2.set_title("B. Within-Firm Growth Elasticity (n = 35 Firm-Years)", fontsize=12.5, color=FG, weight="bold", loc="left", pad=10)
    ax2.legend(loc="upper left", frameon=True, facecolor=BG, edgecolor=GRID, fontsize=9.2)

    ax2.text(
        0.97,
        0.05,
        f"Pooled Chow F = {ec['pooled_chow_test']['f_stat']:.2f} (p = {ec['pooled_chow_test']['p_value']:.3f})\n"
        f"Within-FE Chow F = {ec['within_fe_chow_test']['f_stat']:.2f} (p = {ec['within_fe_chow_test']['p_value']:.3f})\n"
        f"FE Era Intercept Shift: {ec['within_fe_interaction']['params']['post_genai']['coef']*100:+.1f}%",
        transform=ax2.transAxes,
        ha="right",
        va="bottom",
        fontsize=8.8,
        color=FG,
        family="Consolas",
        bbox=dict(facecolor=BG, edgecolor=PURPLE, boxstyle="round,pad=0.4"),
    )

    save_svg(fig, "01_big5_decoupling_elasticity.svg", preview_dir)


def chart_02_gcc_crossover(res: dict, preview_dir: Path | None) -> None:
    macro = pd.read_csv(DATA_DIR / "nasscom_gcc_macro_fy19_fy26.csv")
    ann = pd.DataFrame(res["big5_it_panel"]["annual_aggregate"])
    merged = macro.merge(ann[["fiscal_year", "revenue_usd_b", "headcount"]], on="fiscal_year")
    cm = res["gcc_and_macro"]["crossover_metrics"]
    firms = res["big5_it_panel"]["firm_scorecard"]
    decomp = res["gcc_and_macro"]["net_job_decomposition_fy23_fy26"]

    fig = plt.figure(figsize=(14, 6.4), facecolor=BG)
    add_header_footer(
        fig,
        "THE AGGREGATION ILLUSION  ·  INDIA GCCs vs. BIG-5 IT SERVICES (FY19–FY26)",
        "Global Capability Centers Overtook Big-5 IT Revenue & Drove 100%+ of Net Tech Jobs",
        "Sources: NASSCOM Strategic Review (2025–26), NASSCOM-Zinnov GCC Landscape Reports, Big-5 Annual Filings",
    )

    # Left: Revenue Trajectory & Crossover
    ax1 = fig.add_axes([0.06, 0.16, 0.41, 0.67])
    style_ax(ax1)
    x = np.arange(len(merged))
    ax1.plot(x, merged["revenue_usd_b"], marker="o", lw=2.8, ms=6.5, color=CYAN, label="Big-5 IT Services Combined ($B)")
    gcc_valid = merged.dropna(subset=["gcc_rev_usd_b"])
    ax1.plot(
        gcc_valid.index,
        gcc_valid["gcc_rev_usd_b"],
        marker="D",
        lw=3.0,
        ms=7.5,
        color=GREEN,
        label="India GCC Ecosystem ($B, indexed milestones)",
    )
    ax1.scatter([5.89], [79.6], s=110, color=AMBER, zorder=6, edgecolor=BG, lw=1.2)
    ax1.annotate(
        f"Crossover (~FY25)\nGCCs now +${cm['gcc_lead_fy26_b']:.1f}B ahead",
        xy=(5.89, 79.6),
        xytext=(2.3, 93),
        fontsize=9.5,
        color=AMBER,
        weight="bold",
        arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.3),
        bbox=dict(facecolor=BG, edgecolor=AMBER, boxstyle="round,pad=0.35"),
    )
    ax1.text(7, 98.4 + 2.8, "$98.4B", ha="right", color=GREEN, family="Consolas", weight="bold", fontsize=10.5)
    ax1.text(7, 81.7 - 5.2, "$81.7B", ha="right", color=CYAN, family="Consolas", weight="bold", fontsize=10.5)

    ax1.set_xticks(x)
    ax1.set_xticklabels(merged["fiscal_year"], fontsize=10)
    ax1.set_ylim(32, 112)
    ax1.set_ylabel("Annual Revenue ($ Billions)", fontsize=11, color=MUTED)
    ax1.set_title("A. Revenue Trajectory: GCCs Surpass Big-5 IT", fontsize=12.5, color=FG, weight="bold", loc="left", pad=10)
    ax1.legend(loc="lower right", frameon=True, facecolor=BG, edgecolor=GRID, fontsize=9.2)

    # Right: Net Headcount Shift Decomposition (FY23-FY26)
    ax2 = fig.add_axes([0.59, 0.16, 0.365, 0.67])
    style_ax(ax2)
    sorted_firms = sorted(firms, key=lambda r: r["hc_delta_genai"])
    labels = [r["company"] for r in sorted_firms] + [
        "Big-5 IT Total",
        "India GCCs (FY24–26)",
        "NASSCOM Total Tech",
    ]
    vals_k = [r["hc_delta_genai"] / 1000.0 for r in sorted_firms] + [
        decomp["big5_it_net"] / 1000.0,
        decomp["gcc_net_fy24_26"] / 1000.0,
        decomp["nasscom_total_net"] / 1000.0,
    ]
    cols = [RED if v < -5 else (AMBER if v <= 5 else GREEN) for v in vals_k[:-3]] + [RED, GREEN, CYAN]

    y_pos = np.arange(len(labels))
    ax2.barh(y_pos, vals_k, color=cols, height=0.62, edgecolor="none")
    ax2.axvline(0, color=MUTED, lw=1.2)
    ax2.axhline(4.5, color=GRID, lw=1.3, ls="--")
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(labels, fontsize=10, color=FG)
    ax2.set_xlim(-155, 675)
    ax2.grid(axis="y", visible=False)
    ax2.set_xlabel("Net Headcount Change (Thousands, FY23–FY26)", fontsize=10.5, color=MUTED)
    ax2.set_title("B. Where the Jobs Actually Went", fontsize=12.5, color=FG, weight="bold", loc="left", pad=10)

    for j, val in enumerate(vals_k):
        if val >= 0:
            ax2.text(val + 10, j, f"{val:+.1f}K", va="center", ha="left", fontsize=9.5, family="Consolas", color=FG)
        else:
            ax2.text(val - 10, j, f"{val:+.1f}K", va="center", ha="right", fontsize=9.5, family="Consolas", color=FG)

    save_svg(fig, "02_gcc_vs_big5_crossover.svg", preview_dir)


def chart_03_adoption_and_asymmetry(res: dict, preview_dir: Path | None) -> None:
    mk = pd.read_csv(DATA_DIR / "mckinsey_ai_adoption_2017_2026.csv")
    mk_meta = res["mckinsey_adoption_funnel"]
    asym = res["polarization_and_asymmetry"]["talent_capital_asymmetry"]
    countries = pd.DataFrame(asym["countries"])

    fig = plt.figure(figsize=(14, 6.4), facecolor=BG)
    add_header_footer(
        fig,
        "GLOBAL ADOPTION vs. VALUE CAPTURE  ·  STANFORD TALENT–CAPITAL ASYMMETRY",
        "89% Adopt AI, Only 6% Capture ≥5% EBIT — While India Tops Global AI Skill Density",
        "Sources: McKinsey State of AI (2017–2026); Stanford HAI AI Index (2025–2026) / Quid & LinkedIn Skills Genome",
    )

    # Left: McKinsey Adoption Surge + 2026 Conversion Funnel inset bars
    ax1 = fig.add_axes([0.06, 0.44, 0.41, 0.39])
    style_ax(ax1)
    ax1.axvspan(2022, 2026, color=CYAN, alpha=0.07)
    ax1.plot(mk["year"], mk["any_ai_adoption_pct"], marker="o", lw=2.8, color=CYAN, label="Any AI Function (%)")
    g_sub = mk.dropna(subset=["genai_adoption_pct"])
    ax1.plot(g_sub["year"], g_sub["genai_adoption_pct"], marker="D", lw=2.4, ls="--", color=PURPLE, label="Generative AI (%)")
    ax1.set_xticks(mk["year"])
    ax1.set_xticklabels([str(y)[2:] for y in mk["year"]], fontsize=9.5)
    ax1.set_ylim(8, 104)
    ax1.set_ylabel("Share of Firms (%)", fontsize=10, color=MUTED)
    ax1.set_title("A1. Global AI Adoption Curve (2017–2026)", fontsize=12, color=FG, weight="bold", loc="left", pad=8)
    ax1.legend(loc="upper left", frameon=True, facecolor=BG, edgecolor=GRID, fontsize=8.8)
    ax1.text(
        2019.0,
        18.0,
        f"Plateau (18–22): +{mk_meta['plateau_2018_2022']['slope_pp_per_yr']:.1f} pp/yr\n"
        f"Post-GPT (22–26): +{mk_meta['surge_2022_2026']['slope_pp_per_yr']:.1f} pp/yr ({mk_meta['surge_2022_2026']['acceleration_vs_plateau_x']:.1f}×)",
        fontsize=8.6,
        color=CYAN,
        family="Consolas",
        bbox=dict(facecolor=BG, edgecolor=GRID, boxstyle="round,pad=0.3"),
    )

    ax1b = fig.add_axes([0.16, 0.14, 0.31, 0.22])
    style_ax(ax1b)
    f_labels = ["High EBIT (≥5%)", "Any EBIT Impact", "Enterprise Scale", "Worker Gain", "Any AI Adopt"][::-1]
    f_vals = [6, 37, 44, 80, 89][::-1]
    f_cols = [AMBER, INDIGO, PURPLE, GREEN, CYAN][::-1]
    # Reverse order so top bar is 89% and bottom bar is 6%
    f_labels = ["Any AI Adopt", "Worker Gain", "Enterprise Scale", "Any EBIT Impact", "High EBIT (≥5%)"][::-1]
    f_vals = [89, 80, 44, 37, 6][::-1]
    f_cols = [CYAN, GREEN, PURPLE, INDIGO, AMBER][::-1]
    ax1b.barh(range(5), f_vals, color=f_cols, height=0.62)
    ax1b.set_yticks(range(5))
    ax1b.set_yticklabels(f_labels, fontsize=9, color=FG)
    ax1b.set_xlim(0, 108)
    ax1b.grid(axis="y", visible=False)
    ax1b.set_title("A2. 2026 Pilot-to-EBIT Funnel (%)", fontsize=10.5, color=FG, weight="bold", loc="left", pad=4)
    for j, val in enumerate(f_vals):
        ax1b.text(val + 2, j, f"{val}%", va="center", fontsize=9, family="Consolas", color=FG, weight="bold")

    # Right: Stanford Global Talent-Capital Asymmetry Quadrant
    ax2 = fig.add_axes([0.56, 0.16, 0.395, 0.67])
    style_ax(ax2)
    ax2.set_xscale("log")
    for _, r in countries.iterrows():
        is_india = r["country"] == "India"
        is_us = r["country"] == "United States"
        col = AMBER if is_india else (CYAN if is_us else INDIGO)
        sz = 190 if is_india else (160 if is_us else 90)
        ax2.scatter(r["private_ai_inv_2025_usd_b"], r["rel_ai_skill_penetration"], s=sz, color=col, edgecolor=BG, lw=1.2, zorder=5)

    offsets = {
        "India": (12, -3, "left"),
        "United States": (-10, 10, "right"),
        "Germany": (10, 4, "left"),
        "Israel": (8, 8, "left"),
        "Canada": (10, 2, "left"),
        "United Kingdom": (10, -4, "left"),
        "Singapore": (-6, -16, "left"),
    }
    for _, r in countries.iterrows():
        dx, dy, ha = offsets[r["country"]]
        col = AMBER if r["country"] == "India" else (CYAN if r["country"] == "United States" else FG)
        wt = "bold" if r["country"] in {"India", "United States"} else "normal"
        lbl = f"{r['country']} ({r['rel_ai_skill_penetration']:.2f}×, ${r['private_ai_inv_2025_usd_b']:.1f}B)"
        if r["country"] == "India":
            lbl = f"India (#1 Skill: {r['rel_ai_skill_penetration']:.1f}×, ${r['private_ai_inv_2025_usd_b']:.2f}B)"
        ax2.annotate(lbl, (r["private_ai_inv_2025_usd_b"], r["rel_ai_skill_penetration"]),
                     xytext=(dx, dy), textcoords="offset points", fontsize=8.8, color=col, weight=wt, ha=ha)

    ax2.axhline(1.0, color=MUTED, ls=":", lw=1.1)
    ax2.text(55.0, 1.04, "Global Avg Skill (1.0×)", fontsize=8.5, color=MUTED)
    ax2.set_xlim(1.15, 520)
    ax2.set_ylim(0.85, 3.35)
    ax2.set_xticks([2, 5, 10, 30, 100, 300])
    ax2.set_xticklabels(["$2B", "$5B", "$10B", "$30B", "$100B", "$300B"])
    ax2.xaxis.set_minor_formatter(mticker.NullFormatter())
    ax2.set_xlabel("2025 Private AI VC Investment ($B, Log Scale)", fontsize=10.5, color=MUTED)
    ax2.set_ylabel("Relative AI Skill Penetration (× Global Avg)", fontsize=10.5, color=MUTED)
    ax2.set_title("B. Talent-Capital Asymmetry (Stanford AI Index)", fontsize=12.5, color=FG, weight="bold", loc="left", pad=10)
    ax2.text(
        0.97,
        0.95,
        f"US/India VC Ratio: {asym['us_to_india_2025_vc_ratio']:.1f}×\n"
        f"India Talent Surplus Z: +{asym['countries'][0]['talent_surplus_index']:.2f} (#1)\n"
        f"Global capital hires via GCCs",
        transform=ax2.transAxes,
        ha="right",
        va="top",
        fontsize=8.8,
        color=AMBER,
        family="Consolas",
        bbox=dict(facecolor=BG, edgecolor=AMBER, boxstyle="round,pad=0.35"),
    )

    save_svg(fig, "03_ai_adoption_ebit_gap_and_talent_capital.svg", preview_dir)


def chart_04_polarization_and_hubs(res: dict, preview_dir: Path | None) -> None:
    nk = pd.read_csv(DATA_DIR / "naukri_jobspeak_2026_divergence.csv")
    hubs = pd.read_csv(DATA_DIR / "gcc_city_concentration_fy26.csv")
    paired = res["polarization_and_asymmetry"]["naukri_2026"]["paired_ai_vs_it"]
    hub_meta = res["polarization_and_asymmetry"]["gcc_hubs"]

    fig = plt.figure(figsize=(14, 6.4), facecolor=BG)
    add_header_footer(
        fig,
        "INDIA 2026 HIRING POLARIZATION  ·  ROLE BIFURCATION & METRO CONCENTRATION",
        "AI/ML Hiring Averaged +27.9% YoY While General IT Stalled (+0.4%) — 94% in 6 Metros",
        "Sources: Naukri JobSpeak (Apr–Oct 2026); NASSCOM–Zinnov India GCC Landscape (FY26, 2.36M Workforce)",
    )

    # Left: Naukri JobSpeak 2026 Monthly Divergence
    ax1 = fig.add_axes([0.06, 0.16, 0.42, 0.67])
    style_ax(ax1)
    x = np.arange(len(nk))
    months = [m[-2:] + "/26" for m in nk["month"]]

    ax1.plot(x, nk["ai_ml_yoy_pct"], marker="o", lw=3.0, ms=7, color=CYAN, label="AI / ML Roles (+27.9% mean)")
    it_v = nk.dropna(subset=["it_services_yoy_pct"])
    ax1.plot(it_v.index, it_v["it_services_yoy_pct"], marker="s", lw=2.6, ms=6.5, color=RED, label="General IT Services (+0.4% mean)")
    au_v = nk.dropna(subset=["auto_yoy_pct"])
    ax1.plot(au_v.index, au_v["auto_yoy_pct"], marker="^", lw=2.2, ls="--", ms=6.5, color=GREEN, label="Auto & Ancillary (+22.0% mean)")
    sr_v = nk.dropna(subset=["senior_16p_yoy_pct"])
    ax1.plot(sr_v.index, sr_v["senior_16p_yoy_pct"], marker="D", lw=2.0, ls=":", ms=6.0, color=PURPLE, label="Senior 16+ Years (+13.3% mean)")

    ax1.axhline(0, color=MUTED, lw=1.0, alpha=0.6)
    ax1.set_xticks(x)
    ax1.set_xticklabels(months, fontsize=10)
    ax1.set_ylim(-14, 52)
    ax1.set_ylabel("YoY Hiring Growth (%)", fontsize=11, color=MUTED)
    ax1.set_title("A. Naukri JobSpeak 2026 Monthly YoY Divergence", fontsize=12.5, color=FG, weight="bold", loc="left", pad=10)
    ax1.legend(loc="upper left", frameon=True, facecolor=BG, edgecolor=GRID, fontsize=8.8)

    ax1.text(
        0.97,
        0.04,
        f"Paired AI vs IT (n={paired['n']} mos): +{paired['mean_spread_pp']:.1f} pp spread\n"
        f"Paired t = {paired['paired_t_stat']:.2f}, p = {paired['paired_p_value']:.5f}",
        transform=ax1.transAxes,
        ha="right",
        va="bottom",
        fontsize=8.8,
        color=CYAN,
        family="Consolas",
        bbox=dict(facecolor=BG, edgecolor=CYAN, boxstyle="round,pad=0.35"),
    )

    # Right: GCC Metro Concentration
    ax2 = fig.add_axes([0.59, 0.16, 0.365, 0.67])
    style_ax(ax2)
    h_sorted = hubs.iloc[::-1].reset_index(drop=True)
    y_pos = np.arange(len(h_sorted))
    bar_cols = [MUTED if t != "Tier-1" else (CYAN if c == "Bengaluru" else INDIGO)
                for c, t in zip(h_sorted["city"], h_sorted["tier"])]
    ax2.barh(y_pos, h_sorted["talent_share_pct"], color=bar_cols, height=0.62)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(h_sorted["city"], fontsize=10.5, color=FG)
    ax2.set_xlim(0, 44)
    ax2.grid(axis="y", visible=False)
    ax2.set_xlabel("Share of India's 2.36M GCC Talent (%)", fontsize=10.5, color=MUTED)
    ax2.set_title("B. Geographic Concentration of GCC Talent (FY26)", fontsize=12.5, color=FG, weight="bold", loc="left", pad=10)

    for j, (_, r) in enumerate(h_sorted.iterrows()):
        ax2.text(r["talent_share_pct"] + 0.8, j, f"{r['talent_share_pct']}% ({r['est_workforce_k']:.0f}K)",
                 va="center", fontsize=9.5, family="Consolas", color=FG)

    ax2.text(
        0.97,
        0.12,
        f"Top-6 Tier-1 Share: {hub_meta['top6_tier1_share_pct']:.0f}%\n"
        f"Top-2 (BLR + HYD): {hub_meta['top2_share_pct']:.0f}%\n"
        f"Concentration HHI: {hub_meta['hhi_all_7_buckets']:,.0f}",
        transform=ax2.transAxes,
        ha="right",
        va="bottom",
        fontsize=9.2,
        color=AMBER,
        family="Consolas",
        bbox=dict(facecolor=BG, edgecolor=AMBER, boxstyle="round,pad=0.35"),
    )

    save_svg(fig, "04_india_job_polarization_and_hubs.svg", preview_dir)


def main() -> None:
    res = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    preview_dir = Path(r"C:\Users\Musharaf\.gemini\antigravity\brain\73b8e6fa-27bb-4d2b-a2d7-68a835a71517\scratch\svg_previews")
    chart_01_big5_decoupling(res, preview_dir)
    chart_02_gcc_crossover(res, preview_dir)
    chart_03_adoption_and_asymmetry(res, preview_dir)
    chart_04_polarization_and_hubs(res, preview_dir)
    print("All 4 SVG charts generated successfully.")


if __name__ == "__main__":
    main()
