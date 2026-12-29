# Methodology & Verified Statistical Results

> **Data Governance & Attribution Notice:** All statistical outputs below come from the verified R execution on the original academic case study dataset (`N = 1,066` respondents, 31 variables, 0 missing values). Because the source workbook (`GenDiff.xlsx`) is a copyrighted case publisher dataset, it is strictly excluded from this repository. A schema-compatible synthetic generator (`scripts/generate_synthetic_survey.R`) is provided solely for code reproducibility testing.

---

## 1. Dataset Schema Summary

| Variable Group | Columns | Scale / Levels |
|---|---|---|
| **Generational Cohorts (6-group)** | `Generation` | 6 levels: `1` Veterans, `2` Early Boomers, `3` Mid Boomers, `4` Late Boomers, `5` Gen X, `6` Gen Y |
| **Generational Cohorts (4-group)** | `Gen_4` | 4 levels: `1` Veterans, `2` Combined Baby Boomers (`2, 3, 4`), `3` Gen X, `4` Gen Y |
| **Work-Value Survey Items** | `q1` – `q22` | 22 items measured on a 1–7 Likert importance scale |
| **Demographic & Job Controls** | `Gender`, `Education`, `mgr_status`, `pay_status`, `union_status`, `First_language`, `work_location` | 4 binary variables (Welch t-test) + 3 multi-level categorical variables (One-Way ANOVA) |

---

## 2. Exploratory Factor Analysis (Varimax Rotation)

Using `psych::fa(questions, nfactors = 5, rotate = "varimax")`, the 22 work-value survey items condensed into **5 orthogonal latent factors** explaining **44.8%** of total variance (cutoff `0.40`). Two items (`q8` and `q19`) showed weak factor loadings below `0.40` and did not load strongly onto any single factor.

| Factor Column | R Component | High-Loading Survey Items ($\ge 0.40$) | SS Loadings | Proportion Var | Cumulative Var |
|---|---|---|---:|---:|---:|
| **Growth & Recognition** | `MR1` | `q3` (0.647), `q10` (0.632), `q6` (0.532), `q17` (0.503), `q13` (0.467), `q18` (0.459), `q9` (0.447), `q2` (0.440) | 3.084 | 14.0% | 14.0% |
| **Work-Life Balance** | `MR2` | `q12` (0.661), `q14` (0.480), `q11` (0.476), `q7` (0.440) | 1.908 | 8.7% | 22.7% |
| **Autonomy & Prestige** | `MR4` | `q15` (0.590), `q21` (0.458), `q20` (0.444), `q16` (0.435), `q13` (0.416 cross-load) | 1.831 | 8.3% | 31.0% |
| **Meaningful Work** | `MR5` | `q22` (0.609), `q1` (0.503) | 1.613 | 7.3% | 38.3% |
| **Social Environment** | `MR3` | `q5` (0.664), `q4` (0.571) | 1.424 | 6.5% | **44.8%** |

---

## 3. Q1 — One-Way ANOVA Across 6 Generations (`N = 1,066`)

Hypotheses: $H_0: \mu_1 = \mu_2 = \dots = \mu_6$ vs. $H_1:$ at least one generational cohort mean differs.

| Work-Value Factor | Df (Between / Resid) | Sum Sq (Between) | Mean Sq | F-value | p-value | $\eta^2$ (Effect Size) | Decision ($\alpha = 0.05$) |
|---|---:|---:|---:|---:|---:|---:|---|
| **Meaningful Work** | 5 / 1060 | 56.0 | 11.200 | **11.770** | **4.31e-11** | **0.0526** | Highly Significant (`***`) |
| **Work-Life Balance** | 5 / 1060 | 17.7 | 3.534 | **3.577** | **0.00326** | **0.0166** | Significant (`**`) |
| **Growth & Recognition** | 5 / 1060 | 11.1 | 2.216 | **2.228** | **0.0495** | **0.0104** | Borderline Significant (`*`) |
| **Social Environment** | 5 / 1060 | 9.0 | 1.805 | 1.812 | 0.108 | 0.0085 | Not Significant |
| **Autonomy & Prestige** | 5 / 1060 | 8.1 | 1.621 | 1.626 | 0.150 | 0.0076 | Not Significant |

**Interpretation:** Generational differences are statistically real on **3 of 5 dimensions** (strongest on Meaningful Work, moderate on Work-Life Balance, and borderline on Growth & Recognition), while Autonomy & Prestige and Social Environment are consistent across age cohorts.

---

## 4. Q2 — Tukey HSD Post-Hoc Pairwise Contrasts (95% Family-Wise CI)

Only statistically significant pairwise comparisons ($p_{\text{adj}} < 0.05$) are highlighted below:

### Work-Life Balance (`Work_Life`)
| Cohort Pair | Mean Difference | 95% CI Lower | 95% CI Upper | Adjusted p-value | Direction |
|---|---:|---:|---:|---:|---|
| **Gen 4 (Late Boomers) − Gen 1 (Veterans)** | +0.308 | +0.003 | +0.613 | **0.0463** | Later cohort higher |
| **Gen 5 (Gen X) − Gen 1 (Veterans)** | +0.301 | +0.011 | +0.590 | **0.0364** | Later cohort higher |
| **Gen 6 (Gen Y) − Gen 1 (Veterans)** | +0.398 | +0.091 | +0.704 | **0.0031** | Later cohort higher |

### Meaningful Work (`Meaningful_Work`)
| Cohort Pair | Mean Difference | 95% CI Lower | 95% CI Upper | Adjusted p-value | Direction |
|---|---:|---:|---:|---:|---|
| **Gen 4 (Late Boomers) − Gen 1 (Veterans)** | −0.428 | −0.727 | −0.129 | **0.00068** | Older cohort higher |
| **Gen 5 (Gen X) − Gen 1 (Veterans)** | −0.419 | −0.703 | −0.135 | **0.00040** | Older cohort higher |
| **Gen 6 (Gen Y) − Gen 1 (Veterans)** | −0.729 | −1.030 | −0.428 | **< 0.00001** | Older cohort higher |
| **Gen 6 (Gen Y) − Gen 2 (Early Boomers)** | −0.555 | −0.858 | −0.252 | **0.000003** | Older cohort higher |
| **Gen 6 (Gen Y) − Gen 3 (Mid Boomers)** | −0.530 | −0.834 | −0.227 | **0.000011** | Older cohort higher |
| **Gen 6 (Gen Y) − Gen 5 (Gen X)** | −0.310 | −0.601 | −0.019 | **0.02897** | Older cohort higher |

### Growth & Recognition (`Growth_Recognition`)
- **No individual pair reached significance** after Tukey family-wise error adjustment (closest contrast: `Gen 3 − Gen 2`, diff = `+0.303`, $p_{\text{adj}} = 0.0539$). This confirms the omnibus $p = 0.0495$ reflects mild aggregate dispersion rather than a sharp two-cohort split.

---

## 5. Q3 — Baby Boomers Homogeneity Test (`Generations 2, 3, 4` vs. `Gen_4`)

| Analysis Method | Factor Tested | Df | F-value | p-value | Result |
|---|---|---:|---:|---:|---|
| **Method 1: Within Boomers Only** (`Generation %in% c(2,3,4)`, $n = 515$) | Work-Life Balance | 2 / 512 | 1.379 | 0.253 | Homogeneous (No diff) |
| **Method 1: Within Boomers Only** | Growth & Recognition | 2 / 512 | 4.529 | **0.0112** | Internal variation (`*`) |
| **Method 1: Within Boomers Only** | Meaningful Work | 2 / 512 | 3.605 | **0.0279** | Internal variation (`*`) |
| **Method 2: Consolidated `Gen_4`** ($N = 1,066$) | Work-Life Balance | 3 / 1062 | 5.107 | **0.00164** | Significant (`**`) |
| **Method 2: Consolidated `Gen_4`** | Growth & Recognition | 3 / 1062 | 0.987 | 0.398 | Not Significant |
| **Method 2: Consolidated `Gen_4`** | Meaningful Work | 3 / 1062 | 17.190 | **6.61e-11** | Highly Significant (`***`) |

**Decision:** Combining Baby Boomers into `Gen_4` preserves the two strongest cross-generational signals (`Meaningful_Work` and `Work_Life`) while masking modest within-Boomer variation on `Growth_Recognition` ($p = 0.0112$) and `Meaningful_Work` ($p = 0.0279$). For executive HR segmentation, Boomers can be treated as a single cohort with a caveat that Early vs. Late Boomers diverge slightly on career-growth and purpose expectations.

---

## 6. Q4 — Demographic & Workplace Impact Matrix (21 Hypothesis Tests)

| Demographic Variable | Test | Work-Life Balance | Growth & Recognition | Meaningful Work |
|---|---|---|---|---|
| **Gender** | Welch t-test | **$t = -5.031$, $p = 5.74\text{e-}7$ (`***`)** | $t = 1.207$, $p = 0.228$ (NS) | **$t = -2.451$, $p = 0.0144$ (`*`)** |
| **Education** | One-Way ANOVA | $F = 2.370$, $p = 0.0691$ (NS) | **$F = 25.850$, $p = 3.86\text{e-}16$ (`***`)** | **$F = 3.134$, $p = 0.0248$ (`*`)** |
| **Managerial Status** | Welch t-test | $t = -1.942$, $p = 0.0525$ (NS) | **$t = 5.561$, $p = 3.84\text{e-}8$ (`***`)** | **$t = 3.241$, $p = 0.00125$ (`**`)** |
| **Pay Status** | Welch t-test | **$t = -2.265$, $p = 0.0238$ (`*`)** | **$t = -8.566$, $p < 2.2\text{e-}16$ (`***`)** | $t = 0.094$, $p = 0.925$ (NS) |
| **Union Status** | Welch t-test | $t = -0.244$, $p = 0.808$ (NS) | **$t = -4.052$, $p = 9.10\text{e-}5$ (`***`)** | $t = 0.313$, $p = 0.755$ (NS) |
| **First Language** | One-Way ANOVA | **$F = 3.115$, $p = 0.0448$ (`*`)** | $F = 1.826$, $p = 0.162$ (NS) | $F = 0.689$, $p = 0.502$ (NS) |
| **Work Location** | One-Way ANOVA | $F = 0.650$, $p = 0.583$ (NS) | $F = 2.233$, $p = 0.0828$ (NS) | **$F = 4.397$, $p = 0.00439$ (`**`)** |

**Key Insight:** While **Generation** consistently predicts both `Work_Life` and `Meaningful_Work`, **Education** ($F = 25.85, p = 3.86\text{e-}16$) and **Pay Status** ($t = -8.57, p < 2.2\text{e-}16$) are far stronger drivers of **Growth & Recognition** than age cohort alone ($F = 2.23, p = 0.0495$). Effective HR policy should therefore pair generational flexibility programs with role- and credential-tiered career ladders.
