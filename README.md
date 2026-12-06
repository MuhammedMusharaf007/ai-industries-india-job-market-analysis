<div align="center">

# AI in Industries Till Now & How India's Job Market Has Changed

**An econometric, longitudinal, and labor-market analysis across 40 audited Big-5 IT firm-years (FY19–FY26), NASSCOM–Zinnov GCC benchmarks, McKinsey global enterprise adoption surveys (2017–2026), Stanford AI Index capital/talent telemetry, and Naukri JobSpeak 2026 hiring data.**

[![Audited Firm-Years](https://img.shields.io/badge/Audited_Firm--Years-40-38BDF8?style=for-the-badge)](./analyze_ai_india_jobs.py)
[![Big-5 Net Jobs](https://img.shields.io/badge/Big--5_IT_Jobs_FY23--26--65.0K-F87171?style=for-the-badge)](#-2-indias-big-5-it-services-structural-break-fy19fy26)
[![GCC Revenue](https://img.shields.io/badge/India_GCCs_FY26-%2498.4B-34D399?style=for-the-badge)](#-3-the-aggregation-illusion-gccs-overtook-big-5-it)
[![High EBIT Capture](https://img.shields.io/badge/Global_AI_%E2%89%A55%25_EBIT-6%25-FBBF24?style=for-the-badge)](#-1-ai-in-industries-till-now-the-89--6-conversion-funnel)
[![Python](https://img.shields.io/badge/Python-SciPy_%2B_NumPy-3776AB?style=for-the-badge&logo=python&logoColor=white)](./analyze_ai_india_jobs.py)

</div>

---

## Executive Summary: The Great Decoupling

Between **FY19 and FY23**, India's Big-5 IT services giants (**TCS, Infosys, HCLTech, Wipro, and Tech Mahindra**) operated on a reliable linear growth equation: adding **`+$22.06B`** in revenue required hiring **`+518,695`** net employees (**`+23,518` net jobs per `$1B` incremental revenue**).

Between **FY23 and FY26**, that equation broke. Combined Big-5 revenue still grew **`+$5.21B` (`+6.81%`)** to **`$81.70B`**, yet combined headcount **shrank by `-65,044` (`-4.08%`)** — flipping labor intensity to **`-12,483` net jobs per `$1B` incremental revenue** while pushing Revenue per Employee (RPE) up **`+11.35%`** to an all-time high of **`$53,398`**.

Yet headline Indian tech employment *still grew* by **`+550,000`** (`5.40M → 5.95M`) over the same three years. This repository unpacks **why** across four empirical pillars:

1. **The `89% → 6%` Industry AI Funnel:** Global AI adoption accelerated **`27.8×` faster** post-ChatGPT (`+11.1 pp/yr` vs `+0.4 pp/yr`), reaching `89%` globally (`87%` in India), yet only **`6%`** of organizations capture `≥5%` enterprise EBIT impact.
2. **The Linear IT Pyramid Break:** A Within-Firm Fixed-Effects **Chow structural break test** confirms a statistically significant regime shift in Big-5 headcount growth (`F(2, 27) = 3.51, p = 0.0442`), alongside a **`+3.88 pp/yr`** surge in annual RPE productivity (`Welch t = 2.44, p = 0.0203`).
3. **The GCC Crossover & Talent–Capital Paradox:** **India's Global Capability Centers (GCCs)** crossed Big-5 IT combined revenue around late FY25 (`~FY24.89`), reaching **`$98.4B`** and **`2.36M`** workers in FY26 (**`+$16.7B` ahead** of Big-5 IT's `$81.7B`). Driven by a **`69.9×` VC capital gap** vs the US (`$285.88B` vs `$4.09B`) paired with **#1 global AI skill penetration (`3.00×` global avg)**, global capital taps Indian AI talent directly through captive GCCs rather than headcount-linear outsourcing.
4. **The Hollowed Pyramid:** In Apr–Oct 2026, **AI/ML hiring averaged `+27.86% YoY`** while **General IT Services stalled at `+0.40% YoY`** (`+25.60 pp` paired spread, `p < 0.0001`), accompanied by a **`+56%` AI wage premium**, skills-first fresher stratification, and **`94%`** metro concentration (`HHI = 1,922`).

---

## 1. AI in Industries Till Now: The `89% → 6%` Conversion Funnel

<div align="center">
  <img src="./assets/03_ai_adoption_ebit_gap_and_talent_capital.svg" alt="Global AI Adoption Curve, 2026 Pilot-to-EBIT Funnel, and Stanford Talent-Capital Asymmetry" width="100%" />
</div>

From **2018 to 2022**, global enterprise AI adoption stalled in a narrow **`47%–58%`** band (`+0.4 pp/yr` OLS slope, $R^2 = 0.019$). Following generative AI's commercial inflection in late 2022, adoption surged at **`+11.1 pp/yr`** ($R^2 = 0.910$) — **`27.8×` faster** — reaching **`89%`** globally in 2026 (**McKinsey State of AI**).

Yet enterprise value realization remains sharply pinched:

| Funnel Stage (2026 Global Benchmark) | Share of Firms | Conversion From Adopters | Real-World Bottleneck |
| :--- | :---: | :---: | :--- |
| **Regular AI Use in ≥1 Function** | **`89%`** | `100.0%` | Individual copilots & off-the-shelf LLM tools (`80%` worker gain) |
| **Enterprise-Wide Multi-Function Scaling** | **`44%`** | `49.4%` | Workflow rewiring, governance, legacy data silos (`40%` of `$1B+` firms scale agents) |
| **Any Measurable Enterprise EBIT Impact** | **`37%`** | `41.6%` | Local productivity gains fail to translate into P&L cost savings |
| **AI High Performers (`≥5%` Total EBIT)** | **`6%`** | **`6.7%`** | Flat YoY (`6%` in both 2025 and 2026); constrained by inference & integration costs |

### Industry AI Maturity Matrix (Global & India Benchmarks)

| Industry Vertical | Global Pattern (McKinsey) | India Standing (NASSCOM Index `2.47 / 4.0`) | India 2026 Hiring Signal (Naukri JobSpeak) | Primary Production Use Cases |
| :--- | :--- | :--- | :--- | :--- |
| **IT, Tech & GCCs** | Sector leader; highest agentic coding rollout | Clear leader (`87%` active India AI use; `47%` multi-case prod; `$10–12B` AI rev) | **AI/ML `+27.9% YoY`** vs **General IT `+0.4% YoY`** | Coding copilots, agentic SDLC, internal ops automation |
| **BFSI & Insurance** | Top investor cohort; heavy compliance guardrails | Core value-add driver; highest risk/governance maturity | **Insurance `+1%` to `+12% YoY`** | Credit underwriting, fraud detection, localized vernacular bots |
| **Auto & Manufacturing** | Operational predictive maintenance & supply chain | Advanced **Expert** mover in Index 2.0 (Auto & Electronics) | **Auto `+22.0% YoY` mean** (up to `+36%` in Oct 26) | Computer-vision QA, digital twins, predictive maintenance |
| **Retail & CPG** | Heavy marketing/sales personalization; margin-sensitive | **Enthusiast → Expert** foundational driver | Demand in e-commerce/quick-commerce analytics | Demand sensing, dynamic pricing, hyper-personalization |
| **Healthcare & Pharma** | Leading knowledge-mgmt agents; pharma R&D budgets | **Lagging / Data-Sensitive** due to fragmentation & privacy | Selective R&D & clinical health-tech growth | Medical imaging, clinical transcription, trial matching |

---

## 2. India's Big-5 IT Services Structural Break (FY19–FY26)

<div align="center">
  <img src="./assets/01_big5_decoupling_elasticity.svg" alt="Big-5 Indian IT Revenue vs Headcount Scissor Break and Within-Firm Growth Elasticity" width="100%" />
</div>

Using **40 audited firm-year observations** (`FY19–FY26`) across TCS, Infosys, HCLTech, Wipro (IT Services segment), and Tech Mahindra:

| Aggregate Metric (Big-5 Combined) | Pre-GenAI (`FY19 → FY23`) | GenAI Era (`FY23 → FY26`) | Regime Shift |
| :--- | :---: | :---: | :--- |
| **Combined Revenue Trajectory** | `$54.44B → $76.49B` (**`+$22.06B`**) | `$76.49B → $81.70B` (**`+$5.21B`**) | Growth decelerated (`8.88% → 2.22%` CAGR), still positive |
| **Combined Closing Headcount** | `1,076,422 → 1,595,117` (**`+518,695`**) | `1,595,117 → 1,530,073` (**`-65,044`**) | `+48.19%` expansion flipped to **`-4.08%`** contraction |
| **Net Jobs per `$1B` Incremental Revenue** | **`+23,518`** | **`-12,483`** | **Total breakdown of linear headcount scaling** |
| **Revenue per Employee (RPE)** | `$50,571 → $47,954` (**`-5.18%`**) | `$47,954 → $53,398` (**`+11.35%`**) | All-time high productivity per seat (`+$5,444/employee`) |

### Econometric Structural Break Tests (`n = 35` Firm-Year Growth Observations, `FY20–FY26`)

Modeling firm-level annual log headcount growth $\Delta \ln(\text{HC}_{it})$ against log revenue growth $\Delta \ln(\text{Rev}_{it})$ with a GenAI-era dummy $D_t = \mathbb{1}[\text{FY} \ge 2024]$:

| Model / Statistical Test | Key Parameter / Statistic | Estimate | $p$-Value | Interpretation |
| :--- | :--- | :---: | :---: | :--- |
| **Pre-GenAI OLS (`FY20–FY23`, `n=20`)** | Headcount-to-Rev Elasticity $\beta$ | **`+0.815`** ($R^2 = 0.525$) | `0.00030` | `1%` revenue growth drove `~0.82%` hiring growth |
| **GenAI-Era OLS (`FY24–FY26`, `n=15`)** | Headcount-to-Rev Elasticity $\beta$ | **`+0.525`** ($R^2 = 0.191$) | `0.10365` | Correlation ceases to be statistically significant |
| **Pooled OLS Chow Test (`n=35`)** | Structural Break $F(2, 31)$ | **`4.287`** | **`0.0227`** | Significant joint shift in intercept & elasticity |
| **Within-Firm Fixed-Effects (`n=35`, 5 firm FEs)** | Era Dummy Shift `post_genai` | **`-0.0470`** (`~-4.6%`/yr) | `0.0552` | Lower baseline hiring even within the same firm |
| **Within-Firm FE Chow Test (`df=2, 27`)** | Structural Break $F(2, 27)$ | **`3.509`** | **`0.0442`** | Regime break holds after absorbing firm FEs |
| **Welch Two-Sample $t$-Test (Firm RPE Growth)** | Pre (`-1.00%`) vs Post (`+2.89%`) | **`+3.88 pp/yr`** ($t = 2.44$) | **`0.0203`** | Statistically significant acceleration in RPE |

### Company-by-Company Decoupling Scorecard

| Company | FY23 Rev | FY26 Rev (`Δ%`) | FY23 Headcount | FY26 Headcount (`Net Δ`) | FY23 RPE | FY26 RPE (`Δ%`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **TCS** | `$27,927M` | `$30,017M` (`+7.48%`) | `614,795` | `584,519` (**`-30,276`**) | `$45,425` | `$51,353` (**`+13.05%`**) |
| **Infosys** | `$18,212M` | `$20,158M` (`+10.69%`) | `343,234` | `328,594` (**`-14,640`**) | `$53,060` | `$61,346` (**`+15.62%`**) |
| **HCLTech** | `$12,586M` | `$14,664M` (`+16.51%`) | `225,944` | `227,181` (**`+1,237`**) | `$55,704` | `$64,548` (**`+15.88%`**) |
| **Wipro** *(IT Svcs)* | `$11,160M` | `$10,478M` (`-6.11%`) | `258,744` | `242,156` (**`-16,588`**) | `$43,130` | `$43,270` (`+0.33%`) |
| **Tech Mahindra** | `$6,607M` | `$6,385M` (`-3.36%`) | `152,400` | `147,623` (**`-4,777`**) | `$43,353` | `$43,252` (`-0.23%`) |

---

## 3. The Aggregation Illusion: GCCs Overtook Big-5 IT

<div align="center">
  <img src="./assets/02_gcc_vs_big5_crossover.svg" alt="India GCCs Surpassing Big-5 IT Services Revenue and Driving Net Tech Job Additions" width="100%" />
</div>

Looking strictly at NASSCOM headline totals hides the structural rotation inside India's tech labor market:

- **The Revenue Crossover (`~FY24.89`):** In FY19, Big-5 IT services led India's GCC ecosystem by **`+$14.04B`** (`$54.44B` vs `$40.40B`), widening to **`+$30.49B`** at the FY23 pandemic peak. Between FY23 and FY26, GCC revenue compounded to **`$98.40B`** across **`2,117` parent centers (`3,728` units)** — overtaking all 5 IT services giants combined (`$81.70B`) by **`+$16.70B`** (`13.56%` 7-yr CAGR vs Big-5's `5.97%`).
- **Where the `550,000` Net Tech Jobs Actually Came From (`FY23 → FY26`):**
  - **NASSCOM Total Tech Workforce:** `5.40M → 5.95M` (**`+550,000`** net seats).
  - **Big-5 IT Services Combined:** `1.60M → 1.53M` (**`-65,044`** net seats).
  - **India GCCs:** `~1.75M` (`1.90M` in FY24) → **`2.36M`** (**`+460,000` in FY24–FY26 alone**; `~+610,000` over FY23–FY26), embedding **`250,000+` dedicated AI/ML specialists**.
- **Macro Labor Intensity Halved:** Across India's entire tech sector (NASSCOM restated revenue basis), jobs created per `$1B` of incremental revenue fell **`-61.32%`** — from **`20,313` jobs/`$1B`** (`FY19–FY23`) to **`7,857` jobs/`$1B`** (`FY23–FY26`).

### Why Global Capital Buys Indian AI Talent via GCCs (Stanford AI Index 2025–2026)

| Country | 2025 Private AI VC (`$B`) | 2013–24 Cum. VC (`$B`) | Relative AI Skill Penetration (`×` Global) | Talent Surplus Index (`z_skill - z_logCap`) |
| :--- | :---: | :---: | :---: | :---: |
| **India** | `$4.09B` | `$11B` | **`3.00×` (#1 Globally)** | **`+2.274` (#1)** |
| **Germany** | `$3.89B` | `$13B` | `1.85×` | `+0.488` |
| **Singapore** | `$1.82B` | `$7B` | `1.25×` | `-0.007` |
| **Israel** | `$3.58B` | `$15B` | `1.45×` | `-0.094` |
| **Canada** | `$4.28B` | `$15B` | `1.40×` | `-0.279` |
| **United Kingdom** | `$5.90B` | `$28B` | `1.25×` | `-0.707` |
| **United States** | **`$285.88B`** (`69.9×` India) | `$471B` (`42.8×` India) | `2.10×` | `-1.675` |

> **The Structural Link:** India ranks **#1 globally in workforce AI skill density (`3.00×`)** while capturing **`1/70th`** of US private AI venture capital (`$4.09B` vs `$285.88B`). Rather than routing that gap through domestic frontier labs or billing-hours vendors, multinationals establish **captive GCCs** directly inside India's tier-1 talent hubs.

---

## 4. The Hollowed Pyramid: 2026 Hiring, Wage & Metro Polarization

<div align="center">
  <img src="./assets/04_india_job_polarization_and_hubs.svg" alt="Naukri JobSpeak 2026 Role Bifurcation and GCC Geographic Concentration" width="100%" />
</div>

### A. Role & Sector Bifurcation (Naukri JobSpeak, Apr–Oct 2026)
- **AI/ML vs. General IT Services Spread:** Across all 7 observed months (`Apr–Oct 2026`), AI/ML hiring averaged **`+27.86% YoY`** (`+20%` to `+33%`), whereas General IT Services averaged **`+0.40% YoY`** (`-7%` to `+11%`). Across the 5 paired months (`May, Jun, Aug, Sep, Oct`), AI/ML outperformed General IT by **`+25.60 pp`** every single month (paired $t = 15.70, p = 0.000096$).
- **Physical-Economy Pull:** Automotive & Ancillary averaged **`+22.00% YoY`** (`+11%` to `+36%`), outpacing traditional IT software services on the back of EV, embedded software, and Industry 4.0 plant automation.

### B. Wage Premium, Experience Barbell & Skills-First Reset
- **Wage Bifurcation:** Roles requiring AI skills command a **`+56%` to `+62%` global wage premium** (PwC AI Jobs Barometer) and **`1.4×–2.0×`** Indian lateral premiums (**₹30+ LPA** AI/ML listings rose **`+27% YoY`**).
- **The Experience Barbell:** Senior profiles (**`16+` years**) posted `+5%` to `+22%` YoY growth (`+13.33%` mean) across Aug–Oct 2026, while mass campus fresher drives (`200,000+` annual intake in FY22) permanently reset into selective, **tiered compensation bands** (flat legacy base vs `₹7–11+ LPA` AI/Digital tracks).
- **Skills > Degrees & Talent Friction:** **58%** of Indian employers report insufficient applicant volume for specialized AI roles and **40%** now prioritize demonstrable AI portfolios/skills over conventional college pedigree (NASSCOM). Meanwhile, **WEF** estimates **`28%`** structural job disruption in India (vs `23%` global), with **`82%`** of Indian employers expecting AI business transformation (vs `60%` global) and **`72%`** rating AI literacy mandatory.

### C. Geographic Concentration (`HHI = 1,922`, Top-6 = `94%`)
- **Bengaluru (`34%`, ~802K)** and **Hyderabad (`14%`, ~330K)** capture **`48%`** of India's `2.36M` GCC workforce and roughly two-thirds of net new GCC units, followed by **Pune (`13%`, 307K)**, **Chennai (`12%`, 283K)**, **Mumbai (`11%`, 260K)**, and **Delhi NCR (`10%`, 236K)** — leaving just **`6%` (~142K)** across all Tier-2/3 cities (**`HHI = 1,922`**, Tier-1 Gini = `0.231`).

---

## Caveats & Methodological Limitations

1. **Macroeconomic vs. AI Attribution:** The FY24–FY26 break in Big-5 IT hiring coincided with **both** generative AI tooling adoption **and** post-pandemic US/European enterprise discretionary spend tightening following FY22 over-hiring. Our Within-Firm FE Chow test proves a statistically significant structural break in the revenue-to-headcount relationship (`p = 0.0442`), **not** single-cause causal isolation of AI alone.
2. **Reporting Basis Harmonization:** TCS, Infosys, HCLTech, and Tech Mahindra report consolidated figures (IFRS / US GAAP); Wipro pairs IT Services segment USD revenue with IT Services closing headcount. Firm fixed effects absorb static level differences across reporting scopes.
3. **NASSCOM Baseline Restatements:** NASSCOM SR2025/SR2026 revised FY24–FY25 macro baselines upward (`FY24: $253.9B → $268.8B`, `FY25: $282.6B → $297.0B`) to expand hardware and GCC coverage; our macro labor-intensity calculation uses the harmonized restated series consistently.
4. **Incomplete Monthly Sub-Indices:** Naukri JobSpeak press releases omit some sector YoY figures in specific months; unverified cells are preserved as `NaN` in `./data/naukri_jobspeak_2026_divergence.csv` rather than interpolated.

---

## Repository Structure & Reproducibility

```text
ai-industries-india-job-market-analysis/
├── README.md                                  # Full analysis report & findings (this page)
├── LICENSE                                    # MIT License
├── requirements.txt                           # Python dependencies
├── analyze_ai_india_jobs.py                   # Econometric, Chow F-test, Welch & asymmetry pipeline
├── generate_readme_charts.py                  # Dark-mode 4-panel SVG chart generator
├── data/
│   ├── DATA_DICTIONARY.md                     # Exact schemas, definitions & caveats
│   ├── big5_it_panel_fy19_fy26.csv            # 40 audited firm-year rows (TCS, Infy, HCL, Wipro, TechM)
│   ├── nasscom_gcc_macro_fy19_fy26.csv        # NASSCOM Strategic Review & Zinnov GCC macro series
│   ├── mckinsey_ai_adoption_2017_2026.csv     # McKinsey State of AI 10-year adoption & EBIT funnel
│   ├── naukri_jobspeak_2026_divergence.csv    # Monthly 2026 AI/ML vs IT/Auto/Experience hiring YoY
│   ├── gcc_city_concentration_fy26.csv        # FY26 GCC talent share & workforce across hubs
│   └── global_ai_talent_vs_capital_2025.csv   # Stanford AI Index 2025 VC vs Relative Skill Penetration
├── assets/
│   ├── 01_big5_decoupling_elasticity.svg
│   ├── 02_gcc_vs_big5_crossover.svg
│   ├── 03_ai_adoption_ebit_gap_and_talent_capital.svg
│   └── 04_india_job_polarization_and_hubs.svg
└── results/
    └── analysis_results.json                  # Full serialized statistical outputs
```

### Run Locally
```bash
pip install -r requirements.txt
python analyze_ai_india_jobs.py
python generate_readme_charts.py
```

---

## Primary Data Sources
- **Corporate Filings (`FY19–FY26`):** TCS (IFRS), Infosys (IFRS), HCLTech (US GAAP), Wipro (IT Services Segment), Tech Mahindra (Consolidated) Annual Reports & Q4 Earnings Releases.
- **Indian Tech & GCC Ecosystem:** NASSCOM Strategic Review (`2025`, `2026`), NASSCOM–Zinnov India GCC Landscape Reports (`FY19–FY26`), NASSCOM AI Adoption Index (`2.47/4.0`).
- **Global Enterprise AI:** McKinsey & Company *The State of AI* (`2017–2026`).
- **Global Talent & Capital:** Stanford HAI *AI Index Report* (`2025`, `2026`), Quid VC Data, LinkedIn Economic Graph / Skills Genome.
- **Labor Market, Wages & Skilling:** Info Edge *Naukri JobSpeak* (`Apr–Oct 2026`), PwC *Global AI Jobs Barometer*, World Economic Forum *Future of Jobs* (India insights), TeamLease Digital.

---
<div align="center">
  Built by <a href="https://github.com/MuhammedMusharaf007">Muhammed Musharaf</a> · <a href="https://www.linkedin.com/in/m-musharaf/">LinkedIn</a>
</div>
