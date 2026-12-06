# Data Dictionary & Source Audit

All datasets in `data/` use **only verified figures** from official corporate filings, industry associations, and published benchmark reports. Missing cells are deliberately left blank (`NaN`) rather than imputed unless explicitly documented in analytical derivations.

---

## 1. `big5_it_panel_fy19_fy26.csv` (40 Firm-Year Rows)
- **Scope:** India's Top-5 Tier-1 IT services firms (`TCS`, `Infosys`, `HCLTech`, `Wipro`, `Tech Mahindra`) across Indian fiscal years **FY19–FY26** (each FY ends March 31; e.g., `FY26` = April 1, 2025 – March 31, 2026).
- **Columns:**
  - `company`: Firm name.
  - `fiscal_year`: `FY19` through `FY26`.
  - `era`: `pre_genai` (`FY19–FY23`, prior to commercial enterprise GenAI scaling) vs. `genai_era` (`FY24–FY26`, post-ChatGPT rollout).
  - `revenue_usd_m`: Annual revenue in USD millions.
  - `headcount`: Closing employee headcount as of Q4 / March 31 of that fiscal year.
  - `reporting_basis`:
    - `TCS` & `Infosys`: Consolidated IFRS revenue.
    - `HCLTech`: Consolidated US GAAP revenue.
    - `Wipro`: IT Services segment USD revenue (`$10,478.1M` in FY26) paired with closing IT Services/corporate headcount disclosures.
    - `Tech Mahindra`: Consolidated USD revenue and Q4 closing headcount.
  - `source`: Official annual reports, IFRS/US GAAP filings, and Q4 earnings press releases.

## 2. `nasscom_gcc_macro_fy19_fy26.csv` (8 Annual Rows)
- **Scope:** India total technology sector (NASSCOM Strategic Review) and India Global Capability Centers (NASSCOM–Zinnov India GCC Landscape Reports).
- **Columns:**
  - `nasscom_rev_usd_b`: Originally reported NASSCOM Strategic Review headline technology revenue ($B).
  - `nasscom_rev_restated_usd_b`: Harmonized series incorporating NASSCOM SR2025/SR2026 upward baseline restatements (`FY24` restated from `$253.9B` to `$268.8B`, `FY25` revised from `$282.6B` to `$297.0B`, `FY26` projected at `$315.0B` including `$10–12B` direct AI revenue).
  - `nasscom_workforce_m`: Total direct tech workforce in millions (`5.95M` in FY26).
  - `nasscom_net_additions`: Annual net employee additions (`450,000` peak in FY22 down to `60,000` in FY24 and `135,000` in FY26).
  - `gcc_centers`: Unique GCC parent centers (`2,117` in FY26 across `3,728` individual units).
  - `gcc_rev_usd_b`: Total GCC market value/revenue in USD billions (`$40.4B` in FY19 → `$64.6B` in FY24 → `$98.4B` in FY26).
  - `gcc_workforce_m`: Total GCC workforce in millions (`1.40M` in FY19 → `1.90M` in FY24 → `2.36M` in FY26, including `250,000+` AI/ML specialists). FY23 headcount uses midpoint `1.75M` of Zinnov's `~1.7–1.8M` reported band; intermediate unindexed years are left blank.

## 3. `mckinsey_ai_adoption_2017_2026.csv` (10 Annual Rows)
- **Scope:** McKinsey & Company *Global Survey on the State of AI* longitudinal series (`2017–2026`).
- **Columns:**
  - `any_ai_adoption_pct`: Share of surveyed organizations reporting AI use in at least one business function (`20%` in 2017 → `50%–58%` plateau in 2018–2022 → `89%` in 2026).
  - `genai_adoption_pct`: Share adopting Generative AI (`33%` in 2023 → `79%` in 2025).
  - `enterprise_scaling_pct`: Share actively scaling AI across multiple enterprise functions (`38%` in 2025 → `44%` in 2026).
  - `any_ebit_impact_pct`: Share attributing any enterprise-wide EBIT impact to AI (`39%` in 2025 → `37%` in 2026).
  - `high_ebit_5pct_plus`: "AI High Performers" attributing `≥5%` of total EBIT to AI (`6%` in both 2025 and 2026).

## 4. `naukri_jobspeak_2026_divergence.csv` (7 Monthly Rows, Apr–Oct 2026)
- **Scope:** Monthly **Naukri JobSpeak** (Info Edge) white-collar hiring index and verified Year-over-Year (`YoY %`) growth sub-indices across roles, sectors, and experience cohorts.
- **Notes:** Cells where a specific monthly press release did not publish an exact YoY percentage for a given sub-index are left blank (`NaN`). Paired AI/ML vs. IT Services comparison uses the 5 months (`May, Jun, Aug, Sep, Oct 2026`) where both series are verified.

## 5. `gcc_city_concentration_fy26.csv` (7 Geographic Rows)
- **Scope:** NASSCOM–Zinnov FY26 installed GCC talent distribution across India's Top-6 Tier-1 metros (`94%`) and Tier-2/3 emerging hubs (`6%`), anchored to the `2.36M` (`2,360k`) total FY26 GCC workforce.

## 6. `global_ai_talent_vs_capital_2025.csv` (9 Country Rows)
- **Scope:** Stanford HAI *AI Index Report (2025 & 2026)* combining **2025 Annual Private AI Investment** (`USD B`, Quid VC/PE deals `>$1.5M`, excluding corporate R&D CapEx and state guidance funds), **2013–2024 Cumulative Private AI Investment** (`USD B`), and **Relative AI Skill Penetration** (LinkedIn Skills Genome index where `1.0 = global average`). China and France leave `rel_ai_skill_penetration` blank because exact comparative LinkedIn score values were not paired in the verified table.

---

## Methodological Caveats
1. **Confounders in the FY24–FY26 IT Break:** The Big-5 IT Services headcount break (`FY24–FY26`) reflects **both** GenAI/automation productivity gains **and** concurrent macroeconomic discretionary IT spend tightening in US/European client budgets following the FY21–FY22 pandemic over-hiring super-cycle. Econometric tests establish a statistically rigorous structural break in headcount-to-revenue elasticity, **not** pure single-cause AI attribution.
2. **Reporting Basis Differences:** Wipro reports IT Services segment USD revenue alongside total IT Services headcount; TCS, Infosys, HCLTech, and Tech Mahindra report consolidated figures (IFRS / US GAAP). Fixed-effects models demean within each firm (`company` FE), neutralizing static baseline differences across firms.
3. **Cross-Source Definitions:** McKinsey tracks global self-reported enterprise surveys; NASSCOM India AI Adoption Index (`2.47/4.0`, `87%` overall adoption, `47%` multiple GenAI use cases in production) tracks Indian mid-to-large enterprises; Naukri JobSpeak tracks formal online job postings in India rather than informal or unadvertised campus hiring.
