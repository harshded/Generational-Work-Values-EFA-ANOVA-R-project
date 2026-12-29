# ==============================================================================
# Generational Differences in Work Values — EFA, ANOVA, Tukey HSD & Demographics
# ==============================================================================
# Purpose : End-to-end statistical pipeline in R to:
#           1. Reduce 22 Likert work-value survey items (q1–q22) into 5 latent
#              factors via Exploratory Factor Analysis (Varimax rotation).
#           2. Test generational differences (6 cohorts) via one-way ANOVA +
#              eta-squared effect sizes and Tukey HSD post-hoc contrasts.
#           3. Evaluate Baby Boomer cohort homogeneity (Generations 2, 3, 4 vs
#              consolidated 4-group Gen_4 coding).
#           4. Benchmark 7 demographic & workplace variables via Welch t-tests
#              and one-way ANOVAs.
#
# Data Governance Note:
#   The original academic case dataset (GenDiff.xlsx, N = 1,066) is copyrighted
#   and excluded from this repository. To run the pipeline:
#   - Option A (Original data): Place your licensed GenDiff.xlsx in data/
#     or set DATA_PATH=/path/to/GenDiff.xlsx.
#   - Option B (Synthetic demo): Run scripts/generate_synthetic_survey.R first
#     to generate data/synthetic_work_values_demo.csv, then run this script.
# ==============================================================================

suppressPackageStartupMessages({
  library(readxl)
  library(dplyr)
  library(psych)
  library(ggplot2)
})

# ------------------------------------------------------------------------------
# 0. Configuration & Data Loading
# ------------------------------------------------------------------------------
xlsx_path <- Sys.getenv("DATA_PATH", unset = file.path("data", "GenDiff.xlsx"))
csv_fallback <- file.path("data", "synthetic_work_values_demo.csv")
output_dir <- "outputs"

if (!dir.exists(output_dir)) {
  dir.create(output_dir, recursive = TRUE)
}

if (file.exists(xlsx_path)) {
  message("[INFO] Loading Excel dataset: ", xlsx_path)
  GenDif <- read_excel(xlsx_path, sheet = "Sheet1")
  data_mode <- "licensed_excel"
} else if (file.exists(csv_fallback)) {
  message("[INFO] GenDiff.xlsx not found. Loading synthetic demo dataset: ", csv_fallback)
  GenDif <- read.csv(csv_fallback, stringsAsFactors = FALSE)
  data_mode <- "synthetic_demo"
} else {
  stop(
    paste(
      "No input dataset found.",
      "Place licensed GenDiff.xlsx at 'data/GenDiff.xlsx', set DATA_PATH,",
      "or run 'Rscript scripts/generate_synthetic_survey.R' to create a synthetic demo file."
    )
  )
}

required_cols <- c(
  paste0("q", 1:22),
  "Generation", "Gen_4", "Education", "First_language",
  "Gender", "mgr_status", "pay_status", "union_status", "work_location"
)
missing_cols <- setdiff(required_cols, names(GenDif))
if (length(missing_cols) > 0) {
  stop("Missing required columns: ", paste(missing_cols, collapse = ", "))
}

message(sprintf("[INFO] Loaded %d rows x %d columns (mode: %s)", nrow(GenDif), ncol(GenDif), data_mode))
message(sprintf("[INFO] Total missing values across required columns: %d", sum(is.na(GenDif[, required_cols]))))

# ------------------------------------------------------------------------------
# 1. Data Preparation
# ------------------------------------------------------------------------------
factor_cols <- c(
  "Generation", "Gen_4", "Education", "First_language",
  "Gender", "mgr_status", "pay_status", "union_status", "work_location"
)
GenDif <- GenDif %>%
  mutate(across(all_of(factor_cols), as.factor))

# Helper: compute eta-squared from an aov() object
eta_squared_aov <- function(aov_obj) {
  tbl <- summary(aov_obj)[[1]]
  ss <- tbl[["Sum Sq"]]
  round(ss[1] / sum(ss), 4)
}

# ------------------------------------------------------------------------------
# 2. Exploratory Factor Analysis (Varimax, 5 Factors)
# ------------------------------------------------------------------------------
message("\n=== STEP 2: EXPLORATORY FACTOR ANALYSIS ===")
questions <- GenDif[, paste0("q", 1:22)]

# Sampling adequacy & sphericity diagnostics
kmo_res <- psych::KMO(questions)
bartlett_res <- psych::cortest.bartlett(cor(questions), n = nrow(questions))
message(sprintf("KMO Overall MSA: %.3f | Bartlett's Chi-Sq: %.2f (p = %.3e)",
                kmo_res$MSA, bartlett_res$chisq, bartlett_res$p.value))

fa_result <- psych::fa(questions, nfactors = 5, rotate = "varimax")
print(fa_result$loadings, cutoff = 0.40)

scores <- as.data.frame(psych::factor.scores(questions, fa_result)$scores)

# Safe named mapping matching verified EFA structure (MR1, MR2, MR4, MR5, MR3)
expected_mr <- c("MR1", "MR2", "MR4", "MR5", "MR3")
named_factors <- c(
  MR1 = "Growth_Recognition",
  MR2 = "Work_Life",
  MR4 = "Autonomy_Prestige",
  MR5 = "Meaningful_Work",
  MR3 = "Social_Environment"
)

if (all(expected_mr %in% colnames(scores))) {
  scores <- scores[, expected_mr]
  colnames(scores) <- unname(named_factors[expected_mr])
} else {
  colnames(scores) <- unname(named_factors)
}

GenDif <- cbind(GenDif, scores)

# ------------------------------------------------------------------------------
# 3. Q1: Do Generational Differences Exist? (One-Way ANOVA across 6 Cohorts)
# ------------------------------------------------------------------------------
message("\n=== STEP 3: ONE-WAY ANOVA ACROSS GENERATIONS (Q1) ===")
factor_names <- c(
  "Growth_Recognition", "Work_Life", "Autonomy_Prestige",
  "Meaningful_Work", "Social_Environment"
)

anova_models <- list()
for (fn in factor_names) {
  fml <- as.formula(paste(fn, "~ Generation"))
  fit <- aov(fml, data = GenDif)
  anova_models[[fn]] <- fit
  message(sprintf("\n--- ANOVA: %s ~ Generation (eta^2 = %.4f) ---", fn, eta_squared_aov(fit)))
  print(summary(fit))
}

# Save generational boxplots for the 3 statistically significant factors
save_boxplot <- function(df, x_var, y_var, title_text, file_name) {
  p <- ggplot(df, aes(x = .data[[x_var]], y = .data[[y_var]])) +
    geom_boxplot(fill = "#DCE8F5", color = "#1F3B5C", outlier.alpha = 0.65) +
    labs(title = title_text, x = x_var, y = y_var) +
    theme_minimal(base_size = 12) +
    theme(plot.title = element_text(face = "bold"))
  ggsave(file.path(output_dir, file_name), plot = p, width = 8, height = 5.5, dpi = 150)
}

save_boxplot(GenDif, "Generation", "Work_Life",
             "Work-Life Balance across Generations", "01_work_life_across_generations.png")
save_boxplot(GenDif, "Generation", "Growth_Recognition",
             "Growth & Recognition across Generations", "02_growth_recognition_across_generations.png")
save_boxplot(GenDif, "Generation", "Meaningful_Work",
             "Meaningful Work across Generations", "03_meaningful_work_across_generations.png")

# ------------------------------------------------------------------------------
# 4. Q2: Which Generations Differ? (Tukey HSD Post-Hoc Tests)
# ------------------------------------------------------------------------------
message("\n=== STEP 4: TUKEY HSD POST-HOC COMPARISONS (Q2) ===")
for (fn in c("Growth_Recognition", "Work_Life", "Meaningful_Work")) {
  message(sprintf("\n--- Tukey HSD: %s ---", fn))
  print(TukeyHSD(anova_models[[fn]]))
}

# ------------------------------------------------------------------------------
# 5. Q3: Can Baby Boomers Be Combined? (Subgroup vs Consolidated Gen_4 ANOVA)
# ------------------------------------------------------------------------------
message("\n=== STEP 5: BABY BOOMERS HOMOGENEITY ANALYSIS (Q3) ===")
boomers <- subset(GenDif, Generation %in% c("2", "3", "4"))

message("--- Method 1: Within Baby Boomers (Generations 2, 3, 4) ---")
for (fn in c("Work_Life", "Growth_Recognition", "Meaningful_Work")) {
  fit <- aov(as.formula(paste(fn, "~ Generation")), data = boomers)
  message(sprintf("\nBoomers Only | %s (eta^2 = %.4f):", fn, eta_squared_aov(fit)))
  print(summary(fit))
}

message("\n--- Method 2: Consolidated 4-Group Cohort Variable (Gen_4) ---")
for (fn in c("Work_Life", "Growth_Recognition", "Meaningful_Work")) {
  fit <- aov(as.formula(paste(fn, "~ Gen_4")), data = GenDif)
  message(sprintf("\nGen_4 | %s (eta^2 = %.4f):", fn, eta_squared_aov(fit)))
  print(summary(fit))
}

# ------------------------------------------------------------------------------
# 6. Q4: Do Demographic Variables Affect Work Values?
# ------------------------------------------------------------------------------
message("\n=== STEP 6: DEMOGRAPHIC IMPACT ANALYSIS (Q4) ===")
core_factors <- c("Work_Life", "Growth_Recognition", "Meaningful_Work")

# Binary demographics -> Welch Two-Sample t-test
binary_vars <- c("Gender", "mgr_status", "pay_status", "union_status")
for (dv in binary_vars) {
  message(sprintf("\n--- Welch t-tests by %s ---", dv))
  for (fn in core_factors) {
    res <- t.test(as.formula(paste(fn, "~", dv)), data = GenDif)
    message(sprintf("  %-20s | t = %7.3f | df = %6.1f | p = %.4g",
                    fn, unname(res$statistic), unname(res$parameter), res$p.value))
  }
}

# Multi-level demographics -> One-Way ANOVA
multi_vars <- c("Education", "First_language", "work_location")
for (mv in multi_vars) {
  message(sprintf("\n--- One-Way ANOVA by %s ---", mv))
  for (fn in core_factors) {
    fit <- aov(as.formula(paste(fn, "~", mv)), data = GenDif)
    tbl <- summary(fit)[[1]]
    message(sprintf("  %-20s | F = %7.3f | p = %.4g | eta^2 = %.4f",
                    fn, tbl[["F value"]][1], tbl[["Pr(>F)"]][1], eta_squared_aov(fit)))
  }
}

# Save demographic boxplots
save_boxplot(GenDif, "Gender", "Work_Life",
             "Work-Life Balance by Gender", "04_work_life_by_gender.png")
save_boxplot(GenDif, "Education", "Growth_Recognition",
             "Growth & Recognition by Education", "05_growth_recognition_by_education.png")
save_boxplot(GenDif, "work_location", "Meaningful_Work",
             "Meaningful Work by Work Location", "06_meaningful_work_by_work_location.png")

message("\n[DONE] Analysis complete. Boxplots saved to: ", normalizePath(output_dir, mustWork = FALSE))
