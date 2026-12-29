# Generational Differences in Work Values — Factor Analysis, ANOVA & Post-Hoc Analytics in R

![R](https://img.shields.io/badge/R-4.x-276DC3?logo=r&logoColor=white)
![Statistics](https://img.shields.io/badge/Statistics-EFA%20%7C%20ANOVA%20%7C%20Tukey%20HSD-2E7D32)
![Domain](https://img.shields.io/badge/Domain-People%20%26%20HR%20Analytics-6A1B9A)
![Status](https://img.shields.io/badge/Data%20Governance-Copyright%20Safe-0288D1)


An end-to-end **People Analytics & Statistical Modeling** study in R examining whether generational cohorts (Veterans, Early/Mid/Late Baby Boomers, Gen X, and Gen Y) hold statistically distinct work values across **1,066 survey respondents** and **22 Likert-scale items**, and benchmarking generational effects against **7 demographic & workplace controls**.

---

## Executive Impact & Contribution Highlights

- **Executed** Exploratory Factor Analysis (EFA), One-Way ANOVA, and Tukey HSD post-hoc tests in **R** across `N = 1,066` respondents to quantify statistically significant workplace-value differences across generational cohorts.
- **Visualized** factor loadings, cohort distributions, and pairwise mean differences via 6 publication-grade `ggplot2` charts, turning raw psychometric survey data into actionable HR talent-retention insights.
- **Built** an interactive **Streamlit Cohort Explorer & Synthetic Survey Simulator** (`streamlit_app.py`) so non-technical HR leaders can test generational engagement drivers without exposing licensed source survey tables.

---

## Live Interactive Showcase (Streamlit Community Cloud & R Options)

 [![Streamlit App](https://img.shields.io/badge/Streamlit_App-Live_Dashboard_-FF4B4B?logo=streamlit&logoColor=white)](https://harshded-generational-work-values.streamlit.app)

- **Live Demo (Streamlit Community Cloud):** [`https://harshded-generational-work-values.streamlit.app`](https://harshded-generational-work-values.streamlit.app)
- **Run Interactive Dashboard Locally:**
  ```bash
  pip install -r requirements.txt
  streamlit run streamlit_app.py
  ```
- **Copyright & Data Governance:** The original academic case workbook (`GenDiff.xlsx`, Ivey Publishing 7B12E005) is strictly excluded and never accessed by `streamlit_app.py`. Tabs 1–3 present the verified `N = 1,066` R statistical results and curated `ggplot2` boxplots from `assets/`, while Tab 4 runs an in-memory synthetic survey simulator (`numpy` + `scipy.stats`) without writing any CSV files.
- **R-Native Hosting Alternatives:** For R-native Shiny apps or Quarto dashboards built directly on `scripts/generational_work_values_analysis.R`, **Posit Connect Cloud** or **Quarto Pub** serve as alternative hosting platforms.

---

## 1. Overview & Business Problem

Organizations managing four active generations simultaneously often design HR policies (hybrid work, career ladders, recognition programs, purpose-driven engagement) around generational stereotypes rather than empirical evidence.

This analysis answers four executive HR questions:
1. **Do generational differences in work values actually exist?** (Exploratory Factor Analysis + One-Way ANOVA)
2. **Which specific generational cohorts differ—and in which direction?** (Tukey HSD 95% family-wise post-hoc comparisons)
3. **Can Baby Boomer sub-cohorts (Early, Mid, Late) be combined into a single HR segment?** (Within-Boomer subgroup ANOVA vs. consolidated `Gen_4` modeling)
4. **Do demographic & job-level variables explain work values better than age cohort?** (21 Welch two-sample t-tests & one-way ANOVAs across Gender, Education, Managerial Status, Pay Status, Union Status, First Language, and Work Location)

---

## 2. Scope & Data Governance Note

- **Sample Size:** `N = 1,066` respondents, `31` variables (`0` missing values).
- **Survey Structure:** `22` work-value items (`q1`–`q22`, 1–7 Likert scale), `2` cohort variables (`Generation` with 6 levels; `Gen_4` with 4 levels), and `7` demographic/job controls.
- **Copyright Compliance:** The original academic case workbook (`GenDiff.xlsx`) is a copyrighted publisher dataset and is **intentionally excluded** from this repository. All reported statistics and `ggplot2` boxplots in `assets/` are verified outputs from the original `N = 1,066` R run, and `scripts/generate_synthetic_survey.R` is included so anyone can execute the full R pipeline end-to-end on schema-compatible synthetic data.

---

## 3. Methodology

```mermaid
flowchart LR
    A["22 Likert Items<br/>(q1–q22, N=1,066)"] --> B["Exploratory Factor Analysis<br/>psych::fa (5 Factors, Varimax)<br/>44.8% Variance Explained"]
    B --> C["Q1: One-Way ANOVA<br/>6 Cohorts + eta-squared"]
    C --> D["Q2: Tukey HSD<br/>95% Pairwise Contrasts"]
    C --> E["Q3: Baby Boomers Check<br/>Subset (2,3,4) vs Gen_4"]
    B --> F["Q4: 7 Demographic Controls<br/>Welch t-tests & ANOVAs"]
```

- **Dimensionality Reduction (`psych::fa`):** Extracted 5 orthogonal latent factors (`Growth_Recognition`, `Work_Life`, `Autonomy_Prestige`, `Meaningful_Work`, `Social_Environment`) using Varimax rotation (cutoff `0.40`), explaining **44.8%** of total variance. Weak items (`q8`, `q19`) were excluded.
- **Hypothesis Testing:** One-way ANOVA (`aov`), Tukey Honest Significant Difference (`TukeyHSD`), and Welch two-sample t-tests (`t.test`) with `ggplot2` distribution diagnostics.

---

## 4. Verified Statistical Results

### A. Generational ANOVA Summary (Q1)

| Work-Value Factor | F(5, 1060) | p-value | $\eta^2$ | Finding |
|---|---:|---:|---:|---|
| **Meaningful Work** | **11.77** | **4.31e-11** (`***`) | **0.0526** | Strongest generational gap — **older cohorts score higher** |
| **Work-Life Balance** | **3.58** | **0.00326** (`**`) | **0.0166** | Significant upward shift — **younger cohorts score higher** |
| **Growth & Recognition** | **2.23** | **0.0495** (`*`) | **0.0104** | Borderline omnibus effect; no Tukey pairwise contrast significant |
| **Social Environment** | 1.81 | 0.108 | 0.0085 | No generational difference |
| **Autonomy & Prestige** | 1.63 | 0.150 | 0.0076 | No generational difference |

### B. Key Pairwise Shifts (Q2 — Tukey HSD)
- **Work-Life Balance:** Gen Y (`+0.398`, $p = 0.0031$), Gen X (`+0.301`, $p = 0.0364$), and Late Boomers (`+0.308`, $p = 0.0463$) score significantly higher than Veterans.
- **Meaningful Work:** Gen Y scores significantly lower than Veterans (`-0.729`, $p < 0.0001$), Early Boomers (`-0.555`, $p < 0.0001$), Mid Boomers (`-0.530`, $p < 0.0001$), and Gen X (`-0.310`, $p = 0.0290$).

### C. Baby Boomer Segmentation (Q3)
- Within Boomers (`Generations 2, 3, 4`, $n = 515$): **Work-Life Balance** is homogeneous ($p = 0.253$), while modest internal differences appear on **Growth & Recognition** ($p = 0.0112$) and **Meaningful Work** ($p = 0.0279$).
- Consolidating into `Gen_4` retains strong significance on **Meaningful Work** ($F = 17.19, p = 6.61\text{e-}11$) and **Work-Life Balance** ($F = 5.11, p = 0.00164$), supporting a unified Boomer segment for macro HR policy.

### D. Demographic Benchmarks (Q4 — Most Impactful Drivers)
- **Growth & Recognition** is driven far more strongly by **Education** ($F = 25.85, p = 3.86\text{e-}16$), **Pay Status** ($t = -8.57, p < 2.2\text{e-}16$), **Managerial Status** ($t = 5.56, p = 3.84\text{e-}8$), and **Union Status** ($t = -4.05, p = 9.10\text{e-}5$) than by generation.
- **Work-Life Balance** also varies strongly by **Gender** ($t = -5.03, p = 5.74\text{e-}7$), **Pay Status** ($p = 0.0238$), and **First Language** ($p = 0.0448$).
- **Meaningful Work** varies by **Work Location** ($F = 4.40, p = 0.00439$), **Managerial Status** ($p = 0.00125$), **Gender** ($p = 0.0144$), and **Education** ($p = 0.0248$).

Full tables (EFA loadings, all 15 Tukey pairs per factor, and all 21 demographic tests) are documented in [docs/methodology_and_statistical_results.md](docs/methodology_and_statistical_results.md).

---

## 5. Visual Diagnostics (`ggplot2` Boxplots from Verified Run)

| Work-Life Balance Across Generations | Meaningful Work Across Generations |
|---|---|
| ![Work-Life Balance across Generations](assets/01_work_life_across_generations.png) | ![Meaningful Work across Generations](assets/03_meaningful_work_across_generations.png) |

| Growth & Recognition Across Generations | Growth & Recognition by Education |
|---|---|
| ![Growth & Recognition across Generations](assets/02_growth_recognition_across_generations.png) | ![Growth & Recognition by Education](assets/05_growth_recognition_by_education.png) |

| Work-Life Balance by Gender | Meaningful Work by Work Location |
|---|---|
| ![Work-Life Balance by Gender](assets/04_work_life_by_gender.png) | ![Meaningful Work by Work Location](assets/06_meaningful_work_by_work_location.png) |

---

## 6. Actionable HR Takeaways & Resume Highlights

- **Don't over-index career progression on age:** Education ($F = 25.85$) and compensation tier ($|t| = 8.57$) predict growth expectations far better than generation ($F = 2.23$). Design transparent, skill- and role-based promotion paths rather than age-targeted programs.
- **Target flexibility vs. purpose by career stage:** Younger cohorts prioritize work-life flexibility (`+0.40` SD shift vs. Veterans), whereas older cohorts weight societal/meaningful work higher (`+0.73` SD vs. Gen Y). Pair hybrid scheduling with mission-aligned mentoring.
- **Simplify executive reporting:** Treating Baby Boomers as a single `Gen_4` segment preserves the core cross-generational variance without over-fragmenting HR policy.

---


## 7. Repository Structure & How to Run

```text
04-generational-work-values-anova-r/
├── assets/                                  # 6 verified ggplot2 boxplots (N = 1,066)
├── docs/
│   ├── methodology_and_statistical_results.md
│   └── gemini_notebook_upload_pack.md
├── scripts/
│   ├── generational_work_values_analysis.R  # Main EFA + ANOVA + Tukey + Demographics pipeline
│   └── generate_synthetic_survey.R          # Schema-compatible synthetic demo data generator
├── streamlit_app.py                         # Interactive Verified Study Explorer & In-Memory Synthetic Lab
├── requirements.txt                         # Python dependencies for Streamlit Community Cloud
├── .gitignore
└── README.md
```

### Run Locally (R 4.x)
```bash
# 1. Install required packages once in R
Rscript -e "install.packages(c('readxl', 'dplyr', 'psych', 'ggplot2'))"

# 2. Option A — Run with synthetic schema-compatible demo data
Rscript scripts/generate_synthetic_survey.R
Rscript scripts/generational_work_values_analysis.R

# 2. Option B — Run with your licensed GenDiff.xlsx placed in data/GenDiff.xlsx
Rscript scripts/generational_work_values_analysis.R
```

---

## 8. Limitations & Role

- **Limitations:** Cross-sectional survey data cannot separate generational cohort effects from life-stage/age effects; overall $\eta^2$ values for generation (`1.0%–5.3%`) confirm that while generational differences are statistically significant, within-generation individual variance remains large.
- **Role & Attribution:** **Group Leader / Lead Statistical Analyst** (MBA Business Analytics, R Programming). Designed and executed the 5-factor Varimax EFA, ANOVA/Tukey HSD hypothesis framework, Baby Boomer homogeneity validation, demographic benchmarking, and `ggplot2` diagnostics.