# Generational Differences in Work Values — Factor Analysis, ANOVA & Post-Hoc Analytics in R

![R](https://img.shields.io/badge/R-4.x-276DC3?logo=r&logoColor=white)
![Statistics](https://img.shields.io/badge/Statistics-EFA%20%7C%20ANOVA%20%7C%20Tukey%20HSD-2E7D32)
![Domain](https://img.shields.io/badge/Domain-People%20%26%20HR%20Analytics-6A1B9A)
![Live App](https://img.shields.io/badge/Streamlit-Live%20Dashboard-FF4B4B?logo=streamlit&logoColor=white)

> **Live Interactive Dashboard:** [Generational Work Values Explorer](https://harshded-generational-work-values.streamlit.app)

An end-to-end **People Analytics & Statistical Modeling** study in R examining whether generational cohorts (Veterans, Early/Mid/Late Baby Boomers, Gen X, and Gen Y) hold statistically distinct workplace values across **1,066 survey respondents** and **22 Likert-scale items**—and testing whether age cohort or job-level demographics (education, pay tier, managerial role, gender) actually drive employee expectations.

| Project Snapshot | Details |
|---|---|
| **Business Domain** | People Analytics, HR Strategy & Workforce Segmentation |
| **Sample & Scope** | `N = 1,066` respondents, `22` work-value items (`1–7` scale), `7` demographic controls (`0` missing values) |
| **Core Tools** | R (`psych`, `dplyr`, `ggplot2`, `readxl`), Python (`streamlit`, `plotly`, `scipy`, `numpy`) |
| **Primary Deliverable** | Verified R statistical pipeline, 6 publication-grade boxplots, and an interactive 4-tab Streamlit Explorer |
| **Key Business Insight** | Education (`F = 25.85`) and pay status (`|t| = 8.57`) drive growth expectations far more strongly than generation (`F = 2.23`) |

---

## 1. Business Context & Problem Statement

Organizations managing four active generations at once often design HR policies—such as hybrid schedules, promotion tracks, and recognition programs—around generational stereotypes rather than data. Misdiagnosing what motivates employees leads to wasted retention budgets and disengaged talent.

This study was designed to answer four practical HR leadership questions:
1. **Do generational differences in work values actually exist?** (Exploratory Factor Analysis + One-Way ANOVA)
2. **Which specific generations differ, and in which direction?** (Tukey HSD pairwise comparisons)
3. **Can Early, Mid, and Late Baby Boomers be managed as one HR segment?** (Within-Boomer subgroup test vs. 4-group `Gen_4` model)
4. **Do job and demographic factors matter more than age cohort?** (21 Welch t-tests and One-Way ANOVAs across 7 workplace variables)

---

## 2. What I Did, How I Did It & Business Impact

- **Condensed 22 survey questions into 5 clear workplace themes:** Ran Exploratory Factor Analysis (`psych::fa` with Varimax rotation) in R to group 22 Likert items into 5 distinct factors (*Growth & Recognition*, *Work-Life Balance*, *Autonomy & Prestige*, *Meaningful Work*, and *Social Environment*), explaining **44.8%** of total variance while filtering out 2 weak items (`q8`, `q19`).
- **Quantified where generation truly matters—and where it doesn't:** Executed One-Way ANOVA and Tukey HSD post-hoc tests across 6 generational cohorts (`N = 1,066`), proving that **Meaningful Work** (`F = 11.77, p = 4.31e-11, η² = 0.0526`) is stronger among older cohorts while **Work-Life Balance** (`F = 3.58, p = 0.00326, η² = 0.0166`) is higher among younger cohorts—whereas *Social Environment* and *Autonomy & Prestige* show no generational gap.
- **Simplified HR reporting segments:** Validated Baby Boomer homogeneity (`n = 515`), confirming that consolidating Early, Mid, and Late Boomers into a single `Gen_4` segment preserves the core cross-generational signal (`F = 17.19` for Meaningful Work; `F = 5.11` for Work-Life Balance) without over-fragmenting policy.
- **Proved job context outweighs age for career growth:** Benchmarked generation against 7 demographic controls across 21 statistical tests, showing that **Education** (`F = 25.85, p = 3.86e-16`), **Pay Status** (`t = -8.57, p < 2.2e-16`), and **Managerial Status** (`t = 5.56, p = 3.84e-8`) predict *Growth & Recognition* expectations far better than age cohort.
- **Translated R statistics into an interactive management tool:** Built a 4-tab Streamlit dashboard (`streamlit_app.py`) combining verified R study findings with an in-memory synthetic simulator so HR stakeholders can explore cohort trade-offs interactively without accessing copyrighted survey files.

### Decision Matrix for HR Leadership

| Strategic Question | Empirical Finding | Recommended Management Action |
|---|---|---|
| **Career Growth & Promotions** | Education (`F = 25.85`) & Pay Tier (`\|t\| = 8.57`) outweigh Generation (`F = 2.23`) | Build transparent, role- and skill-based career ladders instead of age-based programs |
| **Flexibility vs. Purpose** | Gen Y scores `+0.40 SD` higher on Work-Life Balance; Veterans score `+0.73 SD` higher on Meaningful Work | Pair hybrid/flexible work policies with mission-driven mentoring and cross-generational teams |
| **HR Policy Segmentation** | `Gen_4` retains strong statistical power (`F = 17.19` Meaningful Work) | Report Baby Boomers as one unified cohort for executive dashboards and benefit design |

---

## 3. End-to-End Analytical Workflow

```mermaid
flowchart LR
    A["1. Survey Data Prep<br/>22 Likert Items (q1–q22)<br/>N = 1,066 | 0 Missing"] --> B["2. Factor Reduction (EFA)<br/>psych::fa (5 Factors, Varimax)<br/>44.8% Variance Explained"]
    B --> C["3. Cohort Testing (Q1–Q3)<br/>One-Way ANOVA + η²<br/>Tukey HSD + Boomer Check"]
    B --> D["4. Demographic Benchmark (Q4)<br/>21 Welch t-tests & ANOVAs<br/>Across 7 Workplace Controls"]
    C --> E["5. Executive Delivery<br/>6 ggplot2 Boxplots +<br/>4-Tab Streamlit Explorer"]
    D --> E
```

1. **Data Preparation & Governance:** Verified `N = 1,066` complete responses across 31 variables (`22` items, `2` cohort definitions, `7` demographic controls). Excluded the copyrighted publisher workbook (`GenDiff.xlsx`) and built `scripts/generate_synthetic_survey.R` so the full R pipeline remains reproducible.
2. **Dimensionality Reduction (EFA):** Extracted 5 uncorrelated work-value factors using Varimax rotation (`0.40` cutoff), converting 22 raw questions into standardized factor scores.
3. **Generational & Subgroup Hypothesis Testing:** Ran 6-cohort One-Way ANOVA (`aov`), 95% family-wise Tukey HSD contrasts (`TukeyHSD`), and a within-Boomer (`n = 515`) vs. consolidated `Gen_4` comparison.
4. **Demographic Benchmarking:** Executed 21 Welch two-sample t-tests and One-Way ANOVAs across Gender, Education, Managerial Status, Pay Status, Union Status, First Language, and Work Location.
5. **Visualization & Interactive Delivery:** Exported 6 diagnostic `ggplot2` boxplots to `assets/` and deployed `streamlit_app.py` with an interactive in-memory simulator.

---

## 4. Key Concepts Explained Simply

- **Exploratory Factor Analysis (EFA):** A technique that groups many related survey questions into a few core underlying themes (factors) so managers can focus on 5 clear drivers instead of 22 individual items.
- **Varimax Rotation:** A mathematical adjustment in factor analysis that makes each survey question load cleanly onto one main theme, making the resulting factors easier to name and interpret.
- **One-Way ANOVA (F-statistic):** A statistical test that checks whether the average score of a work value differs meaningfully across three or more groups (such as six generations) at once.
- **Eta-Squared ($\eta^2$):** An effect-size metric showing what percentage of total employee differences is actually explained by generation—helping distinguish statistical significance from practical business impact.
- **Tukey HSD (Post-Hoc Test):** A follow-up test after ANOVA that compares every pair of generations while controlling for false positives, pinpointing exactly which two cohorts differ.
- **Welch Two-Sample t-Test:** A reliable comparison test between two groups (like managers vs. non-managers) that stays accurate even when group sizes or score spreads are unequal.

---

## 5. Verified Statistical Results (`N = 1,066`)

### A. Generational ANOVA Summary (Q1)

| Work-Value Factor | F(5, 1060) | p-value | $\eta^2$ | Business Takeaway |
|---|---:|---:|---:|---|
| **Meaningful Work** | **11.77** | **4.31e-11** (`***`) | **0.0526** | Strongest generational gap — **older cohorts score higher** |
| **Work-Life Balance** | **3.58** | **0.00326** (`**`) | **0.0166** | Clear upward shift — **younger cohorts score higher** |
| **Growth & Recognition** | **2.23** | **0.0495** (`*`) | **0.0104** | Borderline overall effect; no individual pair significant after Tukey adjustment |
| **Social Environment** | 1.81 | 0.108 | 0.0085 | No generational difference |
| **Autonomy & Prestige** | 1.63 | 0.150 | 0.0076 | No generational difference |

### B. Key Pairwise Shifts (Q2 — Tukey HSD)
- **Work-Life Balance:** Gen Y (`+0.398 SD`, $p = 0.0031$), Gen X (`+0.301 SD`, $p = 0.0364$), and Late Boomers (`+0.308 SD`, $p = 0.0463$) score significantly higher than Veterans.
- **Meaningful Work:** Gen Y scores significantly lower than Veterans (`-0.729 SD`, $p < 0.0001$), Early Boomers (`-0.555 SD`, $p < 0.0001$), Mid Boomers (`-0.530 SD`, $p < 0.0001$), and Gen X (`-0.310 SD`, $p = 0.0290$).

### C. Demographic Drivers vs. Generation (Q4)
- **Growth & Recognition:** Driven most strongly by **Education** ($F = 25.85, p = 3.86\text{e-}16$), **Pay Status** ($t = -8.57, p < 2.2\text{e-}16$), **Managerial Status** ($t = 5.56, p = 3.84\text{e-}8$), and **Union Status** ($t = -4.05, p = 9.10\text{e-}5$).
- **Work-Life Balance:** Varies strongly by **Gender** ($t = -5.03, p = 5.74\text{e-}7$), **Pay Status** ($p = 0.0238$), and **First Language** ($p = 0.0448$).
- **Meaningful Work:** Varies by **Work Location** ($F = 4.40, p = 0.00439$), **Managerial Status** ($p = 0.00125$), **Gender** ($p = 0.0144$), and **Education** ($p = 0.0248$).

Full tables (EFA loadings, all 15 Tukey pairs per factor, and all 21 demographic tests) are documented in [docs/methodology_and_statistical_results.md](docs/methodology_and_statistical_results.md).

---

## 6. Visual Diagnostics (`ggplot2` Boxplots from Verified R Run)

| Work-Life Balance Across Generations | Meaningful Work Across Generations |
|---|---|
| ![Work-Life Balance across Generations](assets/01_work_life_across_generations.png) | ![Meaningful Work across Generations](assets/03_meaningful_work_across_generations.png) |
| *Younger cohorts (Gen X & Gen Y) consistently prioritize work-life balance higher than Veterans.* | *Veterans and Boomers place significantly higher weight on meaningful, purpose-driven work than Gen Y.* |

| Growth & Recognition Across Generations | Growth & Recognition by Education |
|---|---|
| ![Growth & Recognition across Generations](assets/02_growth_recognition_across_generations.png) | ![Growth & Recognition by Education](assets/05_growth_recognition_by_education.png) |
| *Generational differences in growth expectations are mild (`F = 2.23`) with overlapping distributions.* | *Education (`F = 25.85`) creates a much sharper separation in growth expectations than age cohort.* |

| Work-Life Balance by Gender | Meaningful Work by Work Location |
|---|---|
| ![Work-Life Balance by Gender](assets/04_work_life_by_gender.png) | ![Meaningful Work by Work Location](assets/06_meaningful_work_by_work_location.png) |
| *Gender shows a highly significant Welch t-test difference (`t = -5.03`) in work-life balance priorities.* | *Workplace location significantly influences how employees value meaningful work (`F = 4.40`).* |

---

## 7. Repository Structure & Quick Start

```text
Generational Work Values EFA & ANOVA R project/
├── assets/                                  # 6 verified ggplot2 boxplots (N = 1,066)
│   ├── 01_work_life_across_generations.png
│   ├── 02_growth_recognition_across_generations.png
│   ├── 03_meaningful_work_across_generations.png
│   ├── 04_work_life_by_gender.png
│   ├── 05_growth_recognition_by_education.png
│   └── 06_meaningful_work_by_work_location.png
├── docs/
│   ├── methodology_and_statistical_results.md
│   └── gemini_notebook_upload_pack.md
├── scripts/
│   ├── generational_work_values_analysis.R  # Main EFA + ANOVA + Tukey + Demographics pipeline
│   └── generate_synthetic_survey.R          # Schema-compatible synthetic survey generator
├── streamlit_app.py                         # 4-tab Interactive Explorer & In-Memory Simulator
├── requirements.txt                         # Python dependencies for Streamlit app
├── .gitattributes
├── .gitignore
└── README.md
```

### Run the Interactive Dashboard (Python / Streamlit)
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

### Run the Statistical Pipeline (R 4.x)
```bash
# 1. Install required R packages once
Rscript -e "install.packages(c('readxl', 'dplyr', 'psych', 'ggplot2'))"

# 2. Run end-to-end on synthetic schema-compatible demo data
Rscript scripts/generate_synthetic_survey.R
Rscript scripts/generational_work_values_analysis.R

# (Or place a licensed GenDiff.xlsx in data/GenDiff.xlsx and run the analysis script directly)
```

---

## 8. Data Governance, Limitations & Role

- **Data Governance:** The original academic case workbook (`GenDiff.xlsx`, Ivey Publishing 7B12E005) is copyrighted and strictly excluded from this repository. Tabs 1–3 of `streamlit_app.py` display verified summary statistics and plots from the `N = 1,066` R run, while Tab 4 simulates data 100% in memory.
- **Limitations:** Cross-sectional survey data cannot completely separate generational cohort effects from life-stage effects; generation explains `1.0%–5.3%` of total variance ($\eta^2$), confirming that individual and role-level differences remain large.
- **Role:** **Group Leader / Lead Statistical Analyst** (MBA Business Analytics, R Programming). Led the 5-factor Varimax EFA, ANOVA/Tukey HSD hypothesis testing, Baby Boomer segmentation check, demographic benchmarking, `ggplot2` visual diagnostics, and Streamlit showcase.
