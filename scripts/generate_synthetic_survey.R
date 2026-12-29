# ==============================================================================
# Synthetic Survey Generator (Schema-Compatible Demo Data)
# ==============================================================================
# Purpose:
#   Generates a 100% synthetic 1,066-row survey CSV matching the 31-column
#   schema of the work-values analysis so reviewers can execute
#   scripts/generational_work_values_analysis.R without requiring the
#   copyrighted case study workbook (GenDiff.xlsx).
#
# Note:
#   Statistical results produced on this synthetic CSV are for pipeline
#   verification ONLY. For the verified academic findings, see README.md and
#   docs/methodology_and_statistical_results.md.
# ==============================================================================

set.seed(42)

n <- 1066
if (!dir.exists("data")) dir.create("data", recursive = TRUE)

# 6 generational cohorts: 1=Veterans, 2=Early Boomers, 3=Mid Boomers,
# 4=Late Boomers, 5=Gen X, 6=Gen Y
Generation <- sample(1:6, n, replace = TRUE, prob = c(0.14, 0.16, 0.16, 0.16, 0.21, 0.17))
Gen_4 <- ifelse(Generation == 1, 1,
         ifelse(Generation %in% c(2, 3, 4), 2,
         ifelse(Generation == 5, 3, 4)))

# 7 demographic variables
Gender         <- sample(1:2, n, replace = TRUE, prob = c(0.52, 0.48))
Education      <- sample(1:4, n, replace = TRUE, prob = c(0.20, 0.35, 0.30, 0.15))
mgr_status     <- sample(1:2, n, replace = TRUE, prob = c(0.32, 0.68))
pay_status     <- sample(1:2, n, replace = TRUE, prob = c(0.35, 0.65))
union_status   <- sample(1:2, n, replace = TRUE, prob = c(0.12, 0.88))
First_language <- sample(1:3, n, replace = TRUE, prob = c(0.70, 0.20, 0.10))
work_location  <- sample(1:4, n, replace = TRUE, prob = c(0.25, 0.30, 0.25, 0.20))

# Latent factors with mild synthetic directional shifts
f_growth   <- rnorm(n, mean = 0.25 * (Education - 2.5) - 0.30 * (mgr_status - 1.5), sd = 0.9)
f_worklife <- rnorm(n, mean = 0.10 * (Generation - 3.5) + 0.25 * (Gender - 1.5), sd = 0.9)
f_autonomy <- rnorm(n, mean = 0, sd = 1.0)
f_meaning  <- rnorm(n, mean = -0.15 * (Generation - 3.5), sd = 0.9)
f_social   <- rnorm(n, mean = 0, sd = 1.0)

likert <- function(latent, loading = 0.70, base = 5.0) {
  raw <- base + loading * latent + rnorm(length(latent), 0, 0.85)
  pmin(7, pmax(1, round(raw)))
}

df <- data.frame(
  Generation = Generation,
  Gen_4 = Gen_4,
  Gender = Gender,
  Education = Education,
  mgr_status = mgr_status,
  pay_status = pay_status,
  union_status = union_status,
  First_language = First_language,
  work_location = work_location
)

# 22 Likert items (1–7 scale) mapped to the 5 latent factors
factor_map <- list(
  q1  = f_meaning,  q2  = f_growth,   q3  = f_growth,   q4  = f_social,
  q5  = f_social,   q6  = f_growth,   q7  = f_worklife, q8  = rnorm(n),
  q9  = f_growth,   q10 = f_growth,   q11 = f_worklife, q12 = f_worklife,
  q13 = f_growth,   q14 = f_worklife, q15 = f_autonomy, q16 = f_autonomy,
  q17 = f_growth,   q18 = f_growth,   q19 = rnorm(n),   q20 = f_autonomy,
  q21 = f_autonomy, q22 = f_meaning
)

for (q in names(factor_map)) {
  df[[q]] <- likert(factor_map[[q]])
}

out_file <- file.path("data", "synthetic_work_values_demo.csv")
write.csv(df, out_file, row.names = FALSE)
message(sprintf("[DONE] Wrote synthetic demo dataset (%d rows x %d cols) to %s",
                nrow(df), ncol(df), out_file))
