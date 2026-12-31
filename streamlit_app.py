"""
Generational Differences in Work Values — Interactive HR Analytics Showcase
===========================================================================
Copyright & Data Governance Notice:
  The original academic case workbook (GenDiff.xlsx, Ivey Publishing 7B12E005)
  is strictly excluded from this repository and is NEVER loaded or written here.
  - Tabs 1–3 ("Verified Study Explorer") present exact, verified statistical
    outputs from the original N = 1,066 R pipeline (psych::fa, aov, TukeyHSD,
    Welch t-tests, and curated ggplot2 PNG boxplots in assets/).
  - Tab 4 ("Interactive Synthetic Survey & ANOVA Lab") runs a 100% in-memory
    Python simulation mirroring scripts/generate_synthetic_survey.R using numpy
    and scipy.stats without reading or writing any external dataset files.
"""

from __future__ import annotations

import inspect
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from scipy import stats

# ---------------------------------------------------------------------------
# Page Configuration & Academic / HR-Analytics Styling
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Generational Work Values | EFA & ANOVA Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

NAVY = "#1F3B5C"
TEAL = "#0288D1"
GREEN = "#2E7D32"
AMBER = "#B45309"
CRIMSON = "#B91C1C"
SLATE = "#64748B"
LIGHT_BG = "#F8FAFC"

st.markdown(
    f"""
    <style>
        .block-container {{
            padding-top: 1.6rem;
            padding-bottom: 2.5rem;
            max-width: 1220px;
        }}
        .gov-banner {{
            background: linear-gradient(135deg, #F0F6FC 0%, #F8FAFC 100%);
            border: 1px solid #CBD5E1;
            border-left: 5px solid {NAVY};
            border-radius: 8px;
            padding: 1rem 1.25rem;
            margin-bottom: 1.25rem;
        }}
        .gov-banner h4 {{
            margin: 0 0 0.35rem 0;
            color: {NAVY};
            font-size: 1.02rem;
        }}
        .gov-banner p {{
            margin: 0;
            color: #334155;
            font-size: 0.92rem;
            line-height: 1.5;
        }}
        .pill-verified {{
            display: inline-block;
            background-color: #E8F5E9;
            color: {GREEN};
            border: 1px solid #A5D6A7;
            border-radius: 999px;
            padding: 0.15rem 0.65rem;
            font-size: 0.78rem;
            font-weight: 600;
            margin-right: 0.4rem;
        }}
        .pill-synthetic {{
            display: inline-block;
            background-color: #FFF7ED;
            color: {AMBER};
            border: 1px solid #FDBA74;
            border-radius: 999px;
            padding: 0.15rem 0.65rem;
            font-size: 0.78rem;
            font-weight: 600;
        }}
        .insight-card {{
            background-color: {LIGHT_BG};
            border: 1px solid #E2E8F0;
            border-radius: 8px;
            padding: 0.9rem 1.1rem;
            margin-top: 0.6rem;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

ASSETS_DIR = Path(__file__).resolve().parent / "assets"

# ---------------------------------------------------------------------------
# Verified Study Data Constants (Verbatim from R Run, N = 1,066)
# ---------------------------------------------------------------------------
COHORT_METADATA = pd.DataFrame(
    [
        {"Code": 1, "Cohort": "Veterans", "Gen_4 Group": "1 — Veterans"},
        {"Code": 2, "Cohort": "Early Boomers", "Gen_4 Group": "2 — Combined Baby Boomers"},
        {"Code": 3, "Cohort": "Mid Boomers", "Gen_4 Group": "2 — Combined Baby Boomers"},
        {"Code": 4, "Cohort": "Late Boomers", "Gen_4 Group": "2 — Combined Baby Boomers"},
        {"Code": 5, "Cohort": "Gen X", "Gen_4 Group": "3 — Gen X"},
        {"Code": 6, "Cohort": "Gen Y", "Gen_4 Group": "4 — Gen Y"},
    ]
)

EFA_SUMMARY = pd.DataFrame(
    [
        {
            "Factor": "Growth & Recognition",
            "R Component": "MR1",
            "High-Loading Items (>= 0.40)": "q3 (0.647), q10 (0.632), q6 (0.532), q17 (0.503), q13 (0.467), q18 (0.459), q9 (0.447), q2 (0.440)",
            "SS Loadings": 3.084,
            "Proportion Var (%)": 14.0,
            "Cumulative Var (%)": 14.0,
        },
        {
            "Factor": "Work-Life Balance",
            "R Component": "MR2",
            "High-Loading Items (>= 0.40)": "q12 (0.661), q14 (0.480), q11 (0.476), q7 (0.440)",
            "SS Loadings": 1.908,
            "Proportion Var (%)": 8.7,
            "Cumulative Var (%)": 22.7,
        },
        {
            "Factor": "Autonomy & Prestige",
            "R Component": "MR4",
            "High-Loading Items (>= 0.40)": "q15 (0.590), q21 (0.458), q20 (0.444), q16 (0.435), q13 (0.416 cross-load)",
            "SS Loadings": 1.831,
            "Proportion Var (%)": 8.3,
            "Cumulative Var (%)": 31.0,
        },
        {
            "Factor": "Meaningful Work",
            "R Component": "MR5",
            "High-Loading Items (>= 0.40)": "q22 (0.609), q1 (0.503)",
            "SS Loadings": 1.613,
            "Proportion Var (%)": 7.3,
            "Cumulative Var (%)": 38.3,
        },
        {
            "Factor": "Social Environment",
            "R Component": "MR3",
            "High-Loading Items (>= 0.40)": "q5 (0.664), q4 (0.571)",
            "SS Loadings": 1.424,
            "Proportion Var (%)": 6.5,
            "Cumulative Var (%)": 44.8,
        },
    ]
)

# Exact verified loadings >= 0.40 across the 22 Likert items (q8, q19 excluded < 0.40)
EFA_LOADINGS_LONG = pd.DataFrame(
    [
        ("q3", "Growth & Recognition (MR1)", 0.647),
        ("q10", "Growth & Recognition (MR1)", 0.632),
        ("q6", "Growth & Recognition (MR1)", 0.532),
        ("q17", "Growth & Recognition (MR1)", 0.503),
        ("q13", "Growth & Recognition (MR1)", 0.467),
        ("q18", "Growth & Recognition (MR1)", 0.459),
        ("q9", "Growth & Recognition (MR1)", 0.447),
        ("q2", "Growth & Recognition (MR1)", 0.440),
        ("q12", "Work-Life Balance (MR2)", 0.661),
        ("q14", "Work-Life Balance (MR2)", 0.480),
        ("q11", "Work-Life Balance (MR2)", 0.476),
        ("q7", "Work-Life Balance (MR2)", 0.440),
        ("q15", "Autonomy & Prestige (MR4)", 0.590),
        ("q21", "Autonomy & Prestige (MR4)", 0.458),
        ("q20", "Autonomy & Prestige (MR4)", 0.444),
        ("q16", "Autonomy & Prestige (MR4)", 0.435),
        ("q13", "Autonomy & Prestige (MR4)", 0.416),
        ("q22", "Meaningful Work (MR5)", 0.609),
        ("q1", "Meaningful Work (MR5)", 0.503),
        ("q5", "Social Environment (MR3)", 0.664),
        ("q4", "Social Environment (MR3)", 0.571),
    ],
    columns=["Item", "Factor", "Loading"],
)

Q1_ANOVA = pd.DataFrame(
    [
        {
            "Work-Value Factor": "Meaningful Work",
            "R Component": "MR5",
            "Df": "5 / 1060",
            "Sum Sq": 56.0,
            "Mean Sq": 11.200,
            "F-value": 11.770,
            "p-value": "4.31e-11",
            "p_num": 4.31e-11,
            "Eta-Squared": 0.0526,
            "Significance": "Highly Significant (***)",
            "Finding": "Strongest generational gap — older cohorts score higher",
        },
        {
            "Work-Value Factor": "Work-Life Balance",
            "R Component": "MR2",
            "Df": "5 / 1060",
            "Sum Sq": 17.7,
            "Mean Sq": 3.534,
            "F-value": 3.577,
            "p-value": "0.00326",
            "p_num": 0.00326,
            "Eta-Squared": 0.0166,
            "Significance": "Significant (**)",
            "Finding": "Significant upward shift — younger cohorts score higher",
        },
        {
            "Work-Value Factor": "Growth & Recognition",
            "R Component": "MR1",
            "Df": "5 / 1060",
            "Sum Sq": 11.1,
            "Mean Sq": 2.216,
            "F-value": 2.228,
            "p-value": "0.0495",
            "p_num": 0.0495,
            "Eta-Squared": 0.0104,
            "Significance": "Borderline Significant (*)",
            "Finding": "Borderline omnibus effect; no Tukey pairwise contrast significant",
        },
        {
            "Work-Value Factor": "Social Environment",
            "R Component": "MR3",
            "Df": "5 / 1060",
            "Sum Sq": 9.0,
            "Mean Sq": 1.805,
            "F-value": 1.812,
            "p-value": "0.108",
            "p_num": 0.108,
            "Eta-Squared": 0.0085,
            "Significance": "Not Significant (NS)",
            "Finding": "No generational difference",
        },
        {
            "Work-Value Factor": "Autonomy & Prestige",
            "R Component": "MR4",
            "Df": "5 / 1060",
            "Sum Sq": 8.1,
            "Mean Sq": 1.621,
            "F-value": 1.626,
            "p-value": "0.150",
            "p_num": 0.150,
            "Eta-Squared": 0.0076,
            "Significance": "Not Significant (NS)",
            "Finding": "No generational difference",
        },
    ]
)

Q2_TUKEY = pd.DataFrame(
    [
        {
            "Factor": "Work-Life Balance",
            "Cohort Pair": "Gen 4 (Late Boomers) − Gen 1 (Veterans)",
            "Mean Diff": 0.308,
            "CI Lower": 0.003,
            "CI Upper": 0.613,
            "Adjusted p": "0.0463",
            "Direction": "Later cohort higher",
        },
        {
            "Factor": "Work-Life Balance",
            "Cohort Pair": "Gen 5 (Gen X) − Gen 1 (Veterans)",
            "Mean Diff": 0.301,
            "CI Lower": 0.011,
            "CI Upper": 0.590,
            "Adjusted p": "0.0364",
            "Direction": "Later cohort higher",
        },
        {
            "Factor": "Work-Life Balance",
            "Cohort Pair": "Gen 6 (Gen Y) − Gen 1 (Veterans)",
            "Mean Diff": 0.398,
            "CI Lower": 0.091,
            "CI Upper": 0.704,
            "Adjusted p": "0.0031",
            "Direction": "Later cohort higher",
        },
        {
            "Factor": "Meaningful Work",
            "Cohort Pair": "Gen 4 (Late Boomers) − Gen 1 (Veterans)",
            "Mean Diff": -0.428,
            "CI Lower": -0.727,
            "CI Upper": -0.129,
            "Adjusted p": "0.00068",
            "Direction": "Older cohort higher",
        },
        {
            "Factor": "Meaningful Work",
            "Cohort Pair": "Gen 5 (Gen X) − Gen 1 (Veterans)",
            "Mean Diff": -0.419,
            "CI Lower": -0.703,
            "CI Upper": -0.135,
            "Adjusted p": "0.00040",
            "Direction": "Older cohort higher",
        },
        {
            "Factor": "Meaningful Work",
            "Cohort Pair": "Gen 6 (Gen Y) − Gen 1 (Veterans)",
            "Mean Diff": -0.729,
            "CI Lower": -1.030,
            "CI Upper": -0.428,
            "Adjusted p": "< 0.00001",
            "Direction": "Older cohort higher",
        },
        {
            "Factor": "Meaningful Work",
            "Cohort Pair": "Gen 6 (Gen Y) − Gen 2 (Early Boomers)",
            "Mean Diff": -0.555,
            "CI Lower": -0.858,
            "CI Upper": -0.252,
            "Adjusted p": "0.000003",
            "Direction": "Older cohort higher",
        },
        {
            "Factor": "Meaningful Work",
            "Cohort Pair": "Gen 6 (Gen Y) − Gen 3 (Mid Boomers)",
            "Mean Diff": -0.530,
            "CI Lower": -0.834,
            "CI Upper": -0.227,
            "Adjusted p": "0.000011",
            "Direction": "Older cohort higher",
        },
        {
            "Factor": "Meaningful Work",
            "Cohort Pair": "Gen 6 (Gen Y) − Gen 5 (Gen X)",
            "Mean Diff": -0.310,
            "CI Lower": -0.601,
            "CI Upper": -0.019,
            "Adjusted p": "0.02897",
            "Direction": "Older cohort higher",
        },
    ]
)

Q3_BOOMERS = pd.DataFrame(
    [
        {
            "Analysis Method": "Within Boomers Only (Gen 2, 3, 4 | n = 515)",
            "Factor": "Work-Life Balance",
            "Df": "2 / 512",
            "F-value": 1.379,
            "p-value": "0.253",
            "Result": "Homogeneous (No diff)",
        },
        {
            "Analysis Method": "Within Boomers Only (Gen 2, 3, 4 | n = 515)",
            "Factor": "Growth & Recognition",
            "Df": "2 / 512",
            "F-value": 4.529,
            "p-value": "0.0112",
            "Result": "Internal variation (*)",
        },
        {
            "Analysis Method": "Within Boomers Only (Gen 2, 3, 4 | n = 515)",
            "Factor": "Meaningful Work",
            "Df": "2 / 512",
            "F-value": 3.605,
            "p-value": "0.0279",
            "Result": "Internal variation (*)",
        },
        {
            "Analysis Method": "Consolidated Gen_4 (4 Cohorts | N = 1,066)",
            "Factor": "Work-Life Balance",
            "Df": "3 / 1062",
            "F-value": 5.107,
            "p-value": "0.00164",
            "Result": "Significant (**)",
        },
        {
            "Analysis Method": "Consolidated Gen_4 (4 Cohorts | N = 1,066)",
            "Factor": "Growth & Recognition",
            "Df": "3 / 1062",
            "F-value": 0.987,
            "p-value": "0.398",
            "Result": "Not Significant (NS)",
        },
        {
            "Analysis Method": "Consolidated Gen_4 (4 Cohorts | N = 1,066)",
            "Factor": "Meaningful Work",
            "Df": "3 / 1062",
            "F-value": 17.190,
            "p-value": "6.61e-11",
            "Result": "Highly Significant (***)",
        },
    ]
)

Q4_DEMOGRAPHICS = pd.DataFrame(
    [
        # Gender
        {"Driver": "Gender", "Test Type": "Welch t-test", "Factor": "Work-Life Balance", "Stat Label": "t = -5.031", "Abs Stat": 5.031, "p-value": "5.74e-7", "p_num": 5.74e-7, "Tier": "***"},
        {"Driver": "Gender", "Test Type": "Welch t-test", "Factor": "Growth & Recognition", "Stat Label": "t = 1.207", "Abs Stat": 1.207, "p-value": "0.228", "p_num": 0.228, "Tier": "NS"},
        {"Driver": "Gender", "Test Type": "Welch t-test", "Factor": "Meaningful Work", "Stat Label": "t = -2.451", "Abs Stat": 2.451, "p-value": "0.0144", "p_num": 0.0144, "Tier": "*"},
        # Education
        {"Driver": "Education", "Test Type": "One-Way ANOVA", "Factor": "Work-Life Balance", "Stat Label": "F = 2.370", "Abs Stat": 2.370, "p-value": "0.0691", "p_num": 0.0691, "Tier": "NS"},
        {"Driver": "Education", "Test Type": "One-Way ANOVA", "Factor": "Growth & Recognition", "Stat Label": "F = 25.850", "Abs Stat": 25.850, "p-value": "3.86e-16", "p_num": 3.86e-16, "Tier": "***"},
        {"Driver": "Education", "Test Type": "One-Way ANOVA", "Factor": "Meaningful Work", "Stat Label": "F = 3.134", "Abs Stat": 3.134, "p-value": "0.0248", "p_num": 0.0248, "Tier": "*"},
        # Managerial Status
        {"Driver": "Managerial Status", "Test Type": "Welch t-test", "Factor": "Work-Life Balance", "Stat Label": "t = -1.942", "Abs Stat": 1.942, "p-value": "0.0525", "p_num": 0.0525, "Tier": "NS"},
        {"Driver": "Managerial Status", "Test Type": "Welch t-test", "Factor": "Growth & Recognition", "Stat Label": "t = 5.561", "Abs Stat": 5.561, "p-value": "3.84e-8", "p_num": 3.84e-8, "Tier": "***"},
        {"Driver": "Managerial Status", "Test Type": "Welch t-test", "Factor": "Meaningful Work", "Stat Label": "t = 3.241", "Abs Stat": 3.241, "p-value": "0.00125", "p_num": 0.00125, "Tier": "**"},
        # Pay Status
        {"Driver": "Pay Status", "Test Type": "Welch t-test", "Factor": "Work-Life Balance", "Stat Label": "t = -2.265", "Abs Stat": 2.265, "p-value": "0.0238", "p_num": 0.0238, "Tier": "*"},
        {"Driver": "Pay Status", "Test Type": "Welch t-test", "Factor": "Growth & Recognition", "Stat Label": "t = -8.566", "Abs Stat": 8.566, "p-value": "< 2.2e-16", "p_num": 2.2e-16, "Tier": "***"},
        {"Driver": "Pay Status", "Test Type": "Welch t-test", "Factor": "Meaningful Work", "Stat Label": "t = 0.094", "Abs Stat": 0.094, "p-value": "0.925", "p_num": 0.925, "Tier": "NS"},
        # Union Status
        {"Driver": "Union Status", "Test Type": "Welch t-test", "Factor": "Work-Life Balance", "Stat Label": "t = -0.244", "Abs Stat": 0.244, "p-value": "0.808", "p_num": 0.808, "Tier": "NS"},
        {"Driver": "Union Status", "Test Type": "Welch t-test", "Factor": "Growth & Recognition", "Stat Label": "t = -4.052", "Abs Stat": 4.052, "p-value": "9.10e-5", "p_num": 9.10e-5, "Tier": "***"},
        {"Driver": "Union Status", "Test Type": "Welch t-test", "Factor": "Meaningful Work", "Stat Label": "t = 0.313", "Abs Stat": 0.313, "p-value": "0.755", "p_num": 0.755, "Tier": "NS"},
        # First Language
        {"Driver": "First Language", "Test Type": "One-Way ANOVA", "Factor": "Work-Life Balance", "Stat Label": "F = 3.115", "Abs Stat": 3.115, "p-value": "0.0448", "p_num": 0.0448, "Tier": "*"},
        {"Driver": "First Language", "Test Type": "One-Way ANOVA", "Factor": "Growth & Recognition", "Stat Label": "F = 1.826", "Abs Stat": 1.826, "p-value": "0.162", "p_num": 0.162, "Tier": "NS"},
        {"Driver": "First Language", "Test Type": "One-Way ANOVA", "Factor": "Meaningful Work", "Stat Label": "F = 0.689", "Abs Stat": 0.689, "p-value": "0.502", "p_num": 0.502, "Tier": "NS"},
        # Work Location
        {"Driver": "Work Location", "Test Type": "One-Way ANOVA", "Factor": "Work-Life Balance", "Stat Label": "F = 0.650", "Abs Stat": 0.650, "p-value": "0.583", "p_num": 0.583, "Tier": "NS"},
        {"Driver": "Work Location", "Test Type": "One-Way ANOVA", "Factor": "Growth & Recognition", "Stat Label": "F = 2.233", "Abs Stat": 2.233, "p-value": "0.0828", "p_num": 0.0828, "Tier": "NS"},
        {"Driver": "Work Location", "Test Type": "One-Way ANOVA", "Factor": "Meaningful Work", "Stat Label": "F = 4.397", "Abs Stat": 4.397, "p-value": "0.00439", "p_num": 0.00439, "Tier": "**"},
    ]
)

VERIFIED_PNGS = {
    "01 — Work-Life Balance Across Generations (Q1)": (
        "01_work_life_across_generations.png",
        "Verified ggplot2 Boxplot (N = 1,066): Work-Life Balance rises monotonically across younger cohorts (F = 3.577, p = 0.00326).",
    ),
    "02 — Growth & Recognition Across Generations (Q1)": (
        "02_growth_recognition_across_generations.png",
        "Verified ggplot2 Boxplot (N = 1,066): Mild omnibus variation (F = 2.228, p = 0.0495) with no significant Tukey pairwise contrast.",
    ),
    "03 — Meaningful Work Across Generations (Q1)": (
        "03_meaningful_work_across_generations.png",
        "Verified ggplot2 Boxplot (N = 1,066): Strongest generational gradient — Veterans & Boomers score higher than Gen Y (F = 11.770, p = 4.31e-11).",
    ),
    "04 — Work-Life Balance by Gender (Q4)": (
        "04_work_life_by_gender.png",
        "Verified ggplot2 Boxplot (N = 1,066): Significant Welch t-test gap by Gender (t = -5.031, p = 5.74e-7).",
    ),
    "05 — Growth & Recognition by Education (Q4)": (
        "05_growth_recognition_by_education.png",
        "Verified ggplot2 Boxplot (N = 1,066): Education is the single strongest driver of Growth & Recognition (F = 25.850, p = 3.86e-16).",
    ),
    "06 — Meaningful Work by Work Location (Q4)": (
        "06_meaningful_work_by_work_location.png",
        "Verified ggplot2 Boxplot (N = 1,066): Work Location shows significant variance in Meaningful Work (F = 4.397, p = 0.00439).",
    ),
}


def render_image_safe(img_path: Path, caption: str) -> None:
    """Display an image without triggering version-specific Streamlit kwargs errors."""
    sig = inspect.signature(st.image).parameters
    if "use_container_width" in sig:
        st.image(str(img_path), caption=caption, use_container_width=True)
    else:
        st.image(str(img_path), caption=caption)


def simulate_synthetic_survey(
    n: int,
    seed: int,
    gen_shift: float,
    demo_shift: float,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    In-memory Python mirror of scripts/generate_synthetic_survey.R +
    scripts/generational_work_values_analysis.R hypothesis tests.
    Writes zero files and uses zero external data.
    """
    rng = np.random.default_rng(seed)

    generation = rng.choice(
        [1, 2, 3, 4, 5, 6],
        size=n,
        p=[0.14, 0.16, 0.16, 0.16, 0.21, 0.17],
    )
    gen_4 = np.where(
        generation == 1,
        1,
        np.where(np.isin(generation, [2, 3, 4]), 2, np.where(generation == 5, 3, 4)),
    )

    gender = rng.choice([1, 2], size=n, p=[0.52, 0.48])
    education = rng.choice([1, 2, 3, 4], size=n, p=[0.20, 0.35, 0.30, 0.15])
    mgr_status = rng.choice([1, 2], size=n, p=[0.32, 0.68])
    pay_status = rng.choice([1, 2], size=n, p=[0.35, 0.65])
    union_status = rng.choice([1, 2], size=n, p=[0.12, 0.88])
    first_language = rng.choice([1, 2, 3], size=n, p=[0.70, 0.20, 0.10])
    work_location = rng.choice([1, 2, 3, 4], size=n, p=[0.25, 0.30, 0.25, 0.20])

    # Latent factors mirroring scripts/generate_synthetic_survey.R
    f_growth = rng.normal(
        loc=demo_shift * (0.25 * (education - 2.5) - 0.30 * (mgr_status - 1.5)),
        scale=0.9,
        size=n,
    )
    f_worklife = rng.normal(
        loc=gen_shift * 0.10 * (generation - 3.5) + demo_shift * 0.25 * (gender - 1.5),
        scale=0.9,
        size=n,
    )
    f_autonomy = rng.normal(loc=0.0, scale=1.0, size=n)
    f_meaning = rng.normal(
        loc=gen_shift * (-0.15 * (generation - 3.5)),
        scale=0.9,
        size=n,
    )
    f_social = rng.normal(loc=0.0, scale=1.0, size=n)

    def likert(latent: np.ndarray, loading: float = 0.70, base: float = 5.0) -> np.ndarray:
        raw = base + loading * latent + rng.normal(0.0, 0.85, size=n)
        return np.clip(np.rint(raw), 1, 7).astype(int)

    factor_map = {
        "q1": f_meaning,
        "q2": f_growth,
        "q3": f_growth,
        "q4": f_social,
        "q5": f_social,
        "q6": f_growth,
        "q7": f_worklife,
        "q8": rng.normal(0.0, 1.0, size=n),
        "q9": f_growth,
        "q10": f_growth,
        "q11": f_worklife,
        "q12": f_worklife,
        "q13": f_growth,
        "q14": f_worklife,
        "q15": f_autonomy,
        "q16": f_autonomy,
        "q17": f_growth,
        "q18": f_growth,
        "q19": rng.normal(0.0, 1.0, size=n),
        "q20": f_autonomy,
        "q21": f_autonomy,
        "q22": f_meaning,
    }

    gen_labels = {
        1: "1: Veterans",
        2: "2: Early Boomers",
        3: "3: Mid Boomers",
        4: "4: Late Boomers",
        5: "5: Gen X",
        6: "6: Gen Y",
    }

    df = pd.DataFrame(
        {
            "Generation": generation,
            "Cohort": [gen_labels[g] for g in generation],
            "Gen_4": gen_4,
            "Gender": gender,
            "Education": education,
            "mgr_status": mgr_status,
            "pay_status": pay_status,
            "union_status": union_status,
            "First_language": first_language,
            "work_location": work_location,
        }
    )

    for q_col, latent_vec in factor_map.items():
        df[q_col] = likert(latent_vec)

    # Standardized item composites matching the 5 verified factor groupings
    factor_items = {
        "Growth_Recognition": ["q2", "q3", "q6", "q9", "q10", "q13", "q17", "q18"],
        "Work_Life": ["q7", "q11", "q12", "q14"],
        "Autonomy_Prestige": ["q15", "q16", "q20", "q21"],
        "Meaningful_Work": ["q1", "q22"],
        "Social_Environment": ["q4", "q5"],
    }
    for fname, cols in factor_items.items():
        raw_mean = df[cols].mean(axis=1)
        std_val = raw_mean.std(ddof=1)
        df[fname] = (raw_mean - raw_mean.mean()) / (std_val if std_val > 0 else 1.0)

    # Live Q1 One-Way ANOVA across the 6 Generations
    anova_rows = []
    for fname in factor_items:
        groups = [df.loc[df["Generation"] == g, fname].values for g in sorted(df["Generation"].unique())]
        f_stat, p_val = stats.f_oneway(*groups)
        grand_mean = df[fname].mean()
        ss_between = sum(len(grp) * (grp.mean() - grand_mean) ** 2 for grp in groups)
        ss_total = ((df[fname] - grand_mean) ** 2).sum()
        eta_sq = ss_between / ss_total if ss_total > 0 else 0.0
        anova_rows.append(
            {
                "Factor": fname,
                "F-value": round(float(f_stat), 3),
                "p-value": f"{p_val:.4g}",
                "Eta-Squared": round(float(eta_sq), 4),
                "Significant (p < 0.05)": "Yes" if p_val < 0.05 else "No",
            }
        )
    sim_anova_df = pd.DataFrame(anova_rows)

    # Live Q4 Demographic Welch t-tests & ANOVAs on the 3 core factors
    core_factors = ["Work_Life", "Growth_Recognition", "Meaningful_Work"]
    binary_vars = ["Gender", "mgr_status", "pay_status", "union_status"]
    multi_vars = ["Education", "First_language", "work_location"]
    demo_rows = []
    for var in binary_vars:
        for fname in core_factors:
            g1 = df.loc[df[var] == 1, fname].values
            g2 = df.loc[df[var] == 2, fname].values
            t_stat, p_val = stats.ttest_ind(g1, g2, equal_var=False)
            demo_rows.append(
                {
                    "Demographic": var,
                    "Test": "Welch t-test",
                    "Factor": fname,
                    "Statistic": f"t = {t_stat:.3f}",
                    "p-value": f"{p_val:.4g}",
                    "Significant (p < 0.05)": "Yes" if p_val < 0.05 else "No",
                }
            )
    for var in multi_vars:
        for fname in core_factors:
            groups = [df.loc[df[var] == lvl, fname].values for lvl in sorted(df[var].unique())]
            f_stat, p_val = stats.f_oneway(*groups)
            demo_rows.append(
                {
                    "Demographic": var,
                    "Test": "One-Way ANOVA",
                    "Factor": fname,
                    "Statistic": f"F = {f_stat:.3f}",
                    "p-value": f"{p_val:.4g}",
                    "Significant (p < 0.05)": "Yes" if p_val < 0.05 else "No",
                }
            )
    sim_demo_df = pd.DataFrame(demo_rows)

    return df, sim_anova_df, sim_demo_df


# ---------------------------------------------------------------------------
# Header & Data Governance Banner
# ---------------------------------------------------------------------------
st.title("Generational Differences in Work Values — EFA & ANOVA Analytics")
st.caption(
    "People & HR Analytics Portfolio Showcase | R Statistical Pipeline (`psych::fa`, One-Way ANOVA, Tukey HSD, Welch t-tests)"
)

st.markdown(
    """
    <div class="gov-banner">
        <h4>Data Governance & Copyright Compliance Notice</h4>
        <p>
            <span class="pill-verified">Tabs 1–3: Verified R Study (N = 1,066)</span>
            <span class="pill-synthetic">Tab 4: 100% Synthetic In-Memory Simulator</span>
            <br/><br/>
            The original academic case workbook (<code>GenDiff.xlsx</code>, Ivey Publishing 7B12E005) is a copyrighted
            publisher dataset and is <strong>strictly excluded</strong> from this repository—it is never opened, cached,
            or distributed here. Tabs 1–3 present exact verified statistical outputs and <code>ggplot2</code> boxplots
            from the original <code>N = 1,066</code> R run, while Tab 4 executes an interactive Python simulation
            entirely in memory.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Top-level verified KPI strip
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric(
    "Verified Survey Sample",
    "N = 1,066",
    "31 variables | 0 missing",
    help="Total complete employee survey responses analyzed in the verified R study across 6 generational cohorts.",
)
kpi2.metric(
    "EFA Variance Explained",
    "44.8%",
    "5 Varimax factors (22 items)",
    help="Share of total survey information captured after grouping 22 Likert questions into 5 clean workplace themes.",
)
kpi3.metric(
    "Strongest Cohort Gap",
    "Meaningful Work",
    "F = 11.77, η² = 0.0526",
    help="Work-value theme with the largest generational difference: older cohorts prioritize purpose-driven work higher than Gen Y.",
)
kpi4.metric(
    "Strongest Demographic Driver",
    "Education (GR)",
    "F = 25.85, p = 3.86e-16",
    help="Education explains Growth & Recognition expectations far more strongly than generation (F = 2.23).",
)

with st.expander("Quick Guide: How to Use This App & Key Concepts Explained", expanded=False):
    st.markdown(
        """
        **How to navigate this dashboard:**
        - **Tab 1 (EFA & ANOVA):** See how 22 survey questions group into 5 workplace themes and which themes actually vary by generation.
        - **Tab 2 (Tukey HSD & Boomers):** Inspect exactly which generation pairs differ and whether Baby Boomers can be managed as one HR segment.
        - **Tab 3 (Demographics & Visuals):** Compare generation against 7 workplace controls (Education, Pay, Role, Gender) and view verified `ggplot2` boxplots.
        - **Tab 4 (Synthetic Lab):** Adjust sample size and effect strength to test how ANOVA and t-tests respond on simulated survey data in real time.

        **Key concepts in plain English:**
        - **EFA (Exploratory Factor Analysis):** Groups many related survey questions into a few clear themes so HR leaders can act on 5 drivers instead of 22 items.
        - **One-Way ANOVA (F-value & p-value):** Tests whether average scores differ meaningfully across 3+ groups; higher `F` and `p < 0.05` mean a real group difference.
        - **Eta-Squared (η²):** Shows what percentage of total employee variation is explained by generation (practical size of the gap).
        - **Tukey HSD:** Follow-up test comparing every pair of generations while guarding against false positives.
        """
    )

st.divider()

# ---------------------------------------------------------------------------
# Main Application Tabs
# ---------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs(
    [
        "1. EFA & Generational ANOVA (Q1)",
        "2. Tukey HSD & Boomer Segmentation (Q2 & Q3)",
        "3. Demographic Impact Matrix & Visuals (Q4)",
        "4. Interactive Synthetic Survey & ANOVA Lab",
    ]
)

# ===========================================================================
# TAB 1 — EFA & Generational ANOVA (Q1)
# ===========================================================================
with tab1:
    st.subheader("Exploratory Factor Analysis & Q1 Generational ANOVA (N = 1,066)")
    st.caption(
        "What this view shows: EFA reduces 22 survey questions into 5 clean workplace themes, and One-Way ANOVA tests whether average theme scores actually differ across the 6 generations."
    )
    st.markdown(
        "Using `psych::fa(questions, nfactors = 5, rotate = \"varimax\")` with a `0.40` loading cutoff, "
        "**22 Likert items** (`q1`–`q22`, 1–7 scale) condensed into **5 orthogonal work-value factors** "
        "explaining **44.8%** of total variance (`q8` and `q19` were excluded for loadings `< 0.40`)."
    )

    factor_options = ["All 5 Factors"] + EFA_SUMMARY["Factor"].tolist()
    selected_factor = st.selectbox(
        "Highlight / Inspect Work-Value Factor:",
        options=factor_options,
        index=0,
        key="tab1_factor_select",
    )

    col_efa_left, col_efa_right = st.columns([1.25, 1.0])

    with col_efa_left:
        # Build 22-item x 5-factor loading matrix for heatmap
        all_items = [f"q{i}" for i in range(1, 23)]
        factor_cols = [
            "Growth & Recognition (MR1)",
            "Work-Life Balance (MR2)",
            "Autonomy & Prestige (MR4)",
            "Meaningful Work (MR5)",
            "Social Environment (MR3)",
        ]
        matrix_df = pd.DataFrame(0.0, index=all_items, columns=factor_cols)
        for _, row in EFA_LOADINGS_LONG.iterrows():
            matrix_df.loc[row["Item"], row["Factor"]] = row["Loading"]

        if selected_factor != "All 5 Factors":
            target_col = next(c for c in factor_cols if c.startswith(selected_factor))
            # Sort items so selected factor's items appear cleanly at the top
            matrix_df = matrix_df.sort_values(by=target_col, ascending=False)

        text_vals = matrix_df.map(lambda v: f"{v:.3f}" if v >= 0.40 else "")
        fig_efa = go.Figure(
            data=go.Heatmap(
                z=matrix_df.values,
                x=matrix_df.columns.tolist(),
                y=matrix_df.index.tolist(),
                text=text_vals.values,
                texttemplate="%{text}",
                textfont={"size": 11},
                colorscale=[[0.0, "#F1F5F9"], [0.4, "#BAE6FD"], [0.7, "#0288D1"], [1.0, "#1F3B5C"]],
                zmin=0.0,
                zmax=0.70,
                colorbar=dict(title="Loading"),
                hovertemplate="Item: %{y}<br>Factor: %{x}<br>Loading: %{z:.3f}<extra></extra>",
            )
        )
        fig_efa.update_layout(
            title="Verified 5-Factor Varimax Loading Matrix (Cutoff ≥ 0.40; q8 & q19 < 0.40)",
            height=560,
            margin=dict(l=40, r=20, t=50, b=40),
            yaxis=dict(autorange="reversed", title="Survey Item (q1–q22)"),
            xaxis=dict(title="Latent Factor (R Component)", tickangle=-15),
        )
        st.plotly_chart(fig_efa, use_container_width=True)

    with col_efa_right:
        st.markdown("##### Variance Explained by Factor (Cumulative = 44.8%)")
        efa_display = EFA_SUMMARY.copy()
        if selected_factor != "All 5 Factors":
            efa_display = efa_display[efa_display["Factor"] == selected_factor]
        st.dataframe(efa_display, use_container_width=True, hide_index=True)

        st.markdown("##### 6 Generational Cohorts & `Gen_4` Mapping")
        st.dataframe(COHORT_METADATA, use_container_width=True, hide_index=True)

        st.markdown(
            """
            <div class="insight-card">
                <strong>Cross-loading & Excluded Item Note:</strong>
                <code>q13</code> cross-loads onto both <em>Growth & Recognition (0.467)</em> and
                <em>Autonomy & Prestige (0.416)</em>. Items <code>q8</code> and <code>q19</code>
                fell below the <code>0.40</code> Varimax threshold.
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()
    st.subheader("Q1 — One-Way ANOVA Across 6 Generations (Df = 5 / 1,060)")

    metric_choice = st.radio(
        "Compare Generational Effects by:",
        options=["F-value (ANOVA F-statistic)", "Eta-Squared (η² Effect Size)"],
        horizontal=True,
        key="tab1_metric_radio",
    )
    metric_col = "F-value" if metric_choice.startswith("F-value") else "Eta-Squared"

    q1_plot = Q1_ANOVA.sort_values(by=metric_col, ascending=True).copy()
    q1_plot["Color"] = q1_plot.apply(
        lambda r: TEAL
        if (selected_factor != "All 5 Factors" and r["Work-Value Factor"] == selected_factor)
        else (NAVY if r["p_num"] < 0.05 else "#94A3B8"),
        axis=1,
    )

    fig_q1 = go.Figure(
        go.Bar(
            x=q1_plot[metric_col],
            y=q1_plot["Work-Value Factor"],
            orientation="h",
            marker_color=q1_plot["Color"],
            text=[
                f"{val:.4f} | p={p}" if metric_col == "Eta-Squared" else f"F={val:.3f} | p={p}"
                for val, p in zip(q1_plot[metric_col], q1_plot["p-value"])
            ],
            textposition="outside",
            hovertemplate=(
                "<b>%{y}</b><br>"
                + f"{metric_col}: %{{x}}<br>"
                + "Significance: %{customdata[0]}<br>"
                + "%{customdata[1]}<extra></extra>"
            ),
            customdata=q1_plot[["Significance", "Finding"]].values,
        )
    )
    fig_q1.update_layout(
        title=f"Generational ANOVA Comparison Across 6 Cohorts — {metric_choice}",
        height=360,
        margin=dict(l=20, r=130, t=50, b=30),
        xaxis=dict(title=metric_choice, rangemode="tozero", range=[0, q1_plot[metric_col].max() * 1.28]),
        yaxis=dict(title=""),
    )
    st.plotly_chart(fig_q1, use_container_width=True)

    st.dataframe(
        Q1_ANOVA[
            [
                "Work-Value Factor",
                "Df",
                "Sum Sq",
                "Mean Sq",
                "F-value",
                "p-value",
                "Eta-Squared",
                "Significance",
                "Finding",
            ]
        ],
        use_container_width=True,
        hide_index=True,
    )

# ===========================================================================
# TAB 2 — Tukey HSD & Boomer Segmentation (Q2 & Q3)
# ===========================================================================
with tab2:
    st.subheader("Q2 — Tukey HSD Post-Hoc Pairwise Contrasts (95% Family-Wise CI)")
    st.caption(
        "What this view shows: Tukey HSD pinpoints which specific generation pairs differ (e.g., Gen Y vs. Veterans), and the Boomer test checks if Early, Mid, and Late Boomers can be combined for simpler HR reporting."
    )
    st.markdown(
        "Only statistically significant pairwise comparisons ($p_{\\text{adj}} < 0.05$) out of 15 cohort pairs "
        "per factor are shown below. For **Growth & Recognition**, no individual pair reached significance after "
        "Tukey family-wise error adjustment (closest contrast: `Gen 3 − Gen 2`, diff = `+0.303`, $p_{\\text{adj}} = 0.0539$)."
    )

    tukey_filter = st.radio(
        "Filter Tukey HSD Forest Plot by Factor:",
        options=["Both Significant Factors", "Work-Life Balance", "Meaningful Work", "Growth & Recognition"],
        horizontal=True,
        key="tab2_tukey_filter",
    )

    if tukey_filter == "Growth & Recognition":
        st.info(
            "Growth & Recognition (omnibus F = 2.228, p = 0.0495, η² = 0.0104): "
            "No individual cohort pair reached statistical significance under Tukey HSD 95% family-wise correction "
            "(closest pair: Gen 3 Mid Boomers − Gen 2 Early Boomers, Mean Diff = +0.303, adjusted p = 0.0539)."
        )
    else:
        tukey_df = Q2_TUKEY.copy()
        if tukey_filter != "Both Significant Factors":
            tukey_df = tukey_df[tukey_df["Factor"] == tukey_filter]

        tukey_df["Label"] = tukey_df["Factor"] + " | " + tukey_df["Cohort Pair"]
        tukey_df = tukey_df.iloc[::-1].reset_index(drop=True)

        fig_tukey = go.Figure()
        for factor_name, color in [("Work-Life Balance", TEAL), ("Meaningful Work", NAVY)]:
            sub = tukey_df[tukey_df["Factor"] == factor_name]
            if sub.empty:
                continue
            fig_tukey.add_trace(
                go.Scatter(
                    x=sub["Mean Diff"],
                    y=sub["Label"],
                    mode="markers",
                    name=factor_name,
                    marker=dict(size=10, color=color),
                    error_x=dict(
                        type="data",
                        symmetric=False,
                        array=(sub["CI Upper"] - sub["Mean Diff"]).tolist(),
                        arrayminus=(sub["Mean Diff"] - sub["CI Lower"]).tolist(),
                        color=color,
                        thickness=2,
                        width=5,
                    ),
                    customdata=sub[["CI Lower", "CI Upper", "Adjusted p", "Direction"]].values,
                    hovertemplate=(
                        "<b>%{y}</b><br>"
                        "Mean Diff: %{x:+.3f}<br>"
                        "95% CI: [%{customdata[0]:+.3f}, %{customdata[1]:+.3f}]<br>"
                        "Adjusted p: %{customdata[2]}<br>"
                        "Direction: %{customdata[3]}<extra></extra>"
                    ),
                )
            )
        fig_tukey.add_vline(x=0, line_dash="dash", line_color="#64748B", annotation_text="Null (0.0)")
        fig_tukey.update_layout(
            title="Verified Tukey HSD 95% Family-Wise Confidence Intervals",
            height=420 if tukey_filter == "Both Significant Factors" else 300,
            margin=dict(l=20, r=20, t=50, b=40),
            xaxis=dict(title="Mean Difference (Factor Score SD Units)"),
            yaxis=dict(title=""),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        )
        st.plotly_chart(fig_tukey, use_container_width=True)
        st.dataframe(tukey_df.drop(columns=["Label"]).iloc[::-1], use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("Q3 — Baby Boomers Homogeneity Test (Generations 2, 3, 4 vs. Consolidated Gen_4)")
    st.markdown(
        "Testing whether **Early (`2`), Mid (`3`), and Late (`4`) Baby Boomers** (`n = 515`) can be consolidated "
        "into a single HR segment inside the 4-level cohort coding (`Gen_4`, `N = 1,066`)."
    )

    col_q3_chart, col_q3_table = st.columns([1.0, 1.25])

    with col_q3_chart:
        fig_q3 = px.bar(
            Q3_BOOMERS,
            x="Factor",
            y="F-value",
            color="Analysis Method",
            barmode="group",
            text="F-value",
            color_discrete_map={
                "Within Boomers Only (Gen 2, 3, 4 | n = 515)": AMBER,
                "Consolidated Gen_4 (4 Cohorts | N = 1,066)": NAVY,
            },
            title="Q3 F-Value Comparison: Within Boomers (n = 515) vs. Gen_4 (N = 1,066)",
        )
        fig_q3.update_traces(texttemplate="%{text:.3f}", textposition="outside")
        fig_q3.update_layout(
            height=380,
            margin=dict(l=20, r=20, t=55, b=30),
            yaxis=dict(title="ANOVA F-value", range=[0, 20.5]),
            xaxis=dict(title=""),
            legend=dict(orientation="h", yanchor="bottom", y=-0.30, xanchor="center", x=0.5),
        )
        st.plotly_chart(fig_q3, use_container_width=True)

    with col_q3_table:
        st.dataframe(Q3_BOOMERS, use_container_width=True, hide_index=True)
        st.markdown(
            """
            <div class="insight-card">
                <strong>Executive Segmentation Decision:</strong><br/>
                • <strong>Work-Life Balance</strong> is homogeneous within Boomers (<code>F = 1.379, p = 0.253</code>).<br/>
                • Modest internal Boomer variation exists on <strong>Growth & Recognition</strong> (<code>p = 0.0112</code>)
                  and <strong>Meaningful Work</strong> (<code>p = 0.0279</code>).<br/>
                • Consolidating into <code>Gen_4</code> retains strong signal on <strong>Meaningful Work</strong>
                  (<code>F = 17.190, p = 6.61e-11</code>) and <strong>Work-Life Balance</strong>
                  (<code>F = 5.107, p = 0.00164</code>), supporting unified Boomer reporting for macro HR policy.
            </div>
            """,
            unsafe_allow_html=True,
        )

# ===========================================================================
# TAB 3 — Demographic Impact Matrix & Visuals (Q4)
# ===========================================================================
with tab3:
    st.subheader("Q4 — Demographic & Workplace Impact Matrix (21 Hypothesis Tests vs. Generation)")
    st.caption(
        "What this view shows: Benchmarks generation directly against 7 job and demographic factors (Education, Pay, Role, Gender, Union, Language, Location) to see what truly drives employee expectations."
    )
    st.markdown(
        "Comparing all **21 Welch two-sample t-tests & One-Way ANOVAs** across 7 demographic/job controls against "
        "the **Generation** baseline across the 3 core work-value factors."
    )

    # Combine Generation (3 core factors) + 21 demographic tests for direct benchmarking
    gen_bench = pd.DataFrame(
        [
            {"Driver": "Generation (6 Cohorts)", "Test Type": "One-Way ANOVA", "Factor": "Work-Life Balance", "Stat Label": "F = 3.577", "Abs Stat": 3.577, "p-value": "0.00326", "p_num": 0.00326, "Tier": "**"},
            {"Driver": "Generation (6 Cohorts)", "Test Type": "One-Way ANOVA", "Factor": "Growth & Recognition", "Stat Label": "F = 2.228", "Abs Stat": 2.228, "p-value": "0.0495", "p_num": 0.0495, "Tier": "*"},
            {"Driver": "Generation (6 Cohorts)", "Test Type": "One-Way ANOVA", "Factor": "Meaningful Work", "Stat Label": "F = 11.770", "Abs Stat": 11.770, "p-value": "4.31e-11", "p_num": 4.31e-11, "Tier": "***"},
        ]
    )
    matrix_all = pd.concat([gen_bench, Q4_DEMOGRAPHICS], ignore_index=True)
    matrix_all["NegLog10P"] = -np.log10(matrix_all["p_num"])

    view_mode = st.radio(
        "Matrix Display Metric:",
        options=["Statistical Significance Intensity (-log10 p-value)", "Test Statistic Magnitude (|t| or F)"],
        horizontal=True,
        key="tab3_matrix_mode",
    )

    value_col = "NegLog10P" if view_mode.startswith("Statistical") else "Abs Stat"
    driver_order = [
        "Generation (6 Cohorts)",
        "Education",
        "Pay Status",
        "Managerial Status",
        "Gender",
        "Union Status",
        "Work Location",
        "First Language",
    ]
    factor_order = ["Work-Life Balance", "Growth & Recognition", "Meaningful Work"]

    piv_val = matrix_all.pivot(index="Driver", columns="Factor", values=value_col).loc[driver_order, factor_order]
    piv_lbl = matrix_all.pivot(index="Driver", columns="Factor", values="Stat Label").loc[driver_order, factor_order]
    piv_p = matrix_all.pivot(index="Driver", columns="Factor", values="p-value").loc[driver_order, factor_order]
    piv_tier = matrix_all.pivot(index="Driver", columns="Factor", values="Tier").loc[driver_order, factor_order]

    annot_text = np.empty(piv_val.shape, dtype=object)
    for i in range(piv_val.shape[0]):
        for j in range(piv_val.shape[1]):
            annot_text[i, j] = f"{piv_lbl.iloc[i, j]} ({piv_tier.iloc[i, j]})<br>p = {piv_p.iloc[i, j]}"

    fig_q4 = go.Figure(
        data=go.Heatmap(
            z=piv_val.values,
            x=factor_order,
            y=driver_order,
            text=annot_text,
            texttemplate="%{text}",
            textfont={"size": 11},
            colorscale="Blues",
            colorbar=dict(title="-log10(p)" if value_col == "NegLog10P" else "|t| or F"),
            hovertemplate="Driver: %{y}<br>Factor: %{x}<br>%{text}<extra></extra>",
        )
    )
    fig_q4.update_layout(
        title="Benchmark Heatmap: Generation vs. 7 Demographic & Workplace Controls (N = 1,066)",
        height=480,
        margin=dict(l=20, r=20, t=55, b=30),
        yaxis=dict(autorange="reversed", title=""),
        xaxis=dict(title="Core Work-Value Factor"),
    )
    st.plotly_chart(fig_q4, use_container_width=True)

    with st.expander("View Complete 21-Test Demographic Table (Exact Verified R Outputs)", expanded=False):
        st.dataframe(
            Q4_DEMOGRAPHICS[["Driver", "Test Type", "Factor", "Stat Label", "p-value", "Tier"]],
            use_container_width=True,
            hide_index=True,
        )

    st.divider()
    st.subheader("Verified `ggplot2` Boxplots from Original R Execution (`assets/`)")
    selected_png_label = st.selectbox(
        "Select a Verified Diagnostic Boxplot:",
        options=list(VERIFIED_PNGS.keys()),
        index=0,
        key="tab3_png_select",
    )
    png_filename, png_caption = VERIFIED_PNGS[selected_png_label]
    png_path = ASSETS_DIR / png_filename
    if png_path.exists():
        col_img_l, col_img_c, col_img_r = st.columns([0.12, 0.76, 0.12])
        with col_img_c:
            render_image_safe(png_path, caption=png_caption)
    else:
        st.warning(f"Expected curated asset not found at `{png_path}`.")

# ===========================================================================
# TAB 4 — Interactive Synthetic Survey & ANOVA Lab (In-Memory Demo)
# ===========================================================================
with tab4:
    st.subheader("Interactive Synthetic Survey & ANOVA Lab (100% In-Memory)")
    st.caption(
        "What this view shows: A safe sandbox where you can change sample size and generational/demographic signal strength to see how ANOVA F-values and boxplots respond live."
    )
    st.warning(
        "**Synthetic Simulation Disclaimer:** This tab mirrors `scripts/generate_synthetic_survey.R` in Python "
        "(`numpy` + `scipy.stats`) and runs **100% in memory** without reading `GenDiff.xlsx` or writing any CSV files. "
        "Results shown here demonstrate pipeline mechanics only and do not alter the verified `N = 1,066` study findings in Tabs 1–3."
    )

    ctrl1, ctrl2, ctrl3, ctrl4 = st.columns(4)
    sim_n = ctrl1.slider("Synthetic Sample Size (N)", min_value=300, max_value=2000, value=1066, step=50)
    sim_gen_shift = ctrl2.slider("Generational Shift Intensity", min_value=0.0, max_value=2.5, value=1.0, step=0.1)
    sim_demo_shift = ctrl3.slider("Demographic Shift Intensity", min_value=0.0, max_value=2.5, value=1.0, step=0.1)
    sim_seed = int(ctrl4.number_input("Random Seed", min_value=1, max_value=9999, value=42, step=1))

    sim_df, sim_anova_df, sim_demo_df = simulate_synthetic_survey(
        n=sim_n,
        seed=sim_seed,
        gen_shift=sim_gen_shift,
        demo_shift=sim_demo_shift,
    )

    sim_col_l, sim_col_r = st.columns([1.05, 1.0])

    with sim_col_l:
        st.markdown("##### Simulated Q1 One-Way ANOVA Across 6 Generations")
        st.dataframe(sim_anova_df, use_container_width=True, hide_index=True)

        fig_sim_anova = px.bar(
            sim_anova_df.sort_values("F-value"),
            x="F-value",
            y="Factor",
            orientation="h",
            color="Significant (p < 0.05)",
            color_discrete_map={"Yes": NAVY, "No": "#94A3B8"},
            text="Eta-Squared",
            title=f"Live Synthetic ANOVA F-Values (N = {sim_n})",
        )
        fig_sim_anova.update_traces(texttemplate="η² = %{text:.4f}", textposition="outside")
        fig_sim_anova.update_layout(
            height=330,
            margin=dict(l=20, r=80, t=50, b=30),
            xaxis=dict(range=[0, max(sim_anova_df["F-value"].max() * 1.32, 4.0)]),
            yaxis=dict(title=""),
        )
        st.plotly_chart(fig_sim_anova, use_container_width=True)

    with sim_col_r:
        st.markdown("##### Interactive Synthetic Boxplot Explorer")
        bp_factor = st.selectbox(
            "Work-Value Factor (Standardized Composite):",
            options=["Meaningful_Work", "Work_Life", "Growth_Recognition", "Social_Environment", "Autonomy_Prestige"],
            index=0,
            key="tab4_bp_factor",
        )
        bp_group = st.selectbox(
            "Grouping Variable:",
            options=["Cohort", "Education", "Gender", "mgr_status", "pay_status", "union_status", "work_location"],
            index=0,
            key="tab4_bp_group",
        )

        plot_df = sim_df.copy()
        if bp_group != "Cohort":
            plot_df[bp_group] = plot_df[bp_group].astype(str)
        else:
            plot_df = plot_df.sort_values("Generation")

        fig_box = px.box(
            plot_df,
            x=bp_group,
            y=bp_factor,
            color=bp_group,
            title=f"Synthetic {bp_factor} by {bp_group} (N = {sim_n})",
        )
        fig_box.update_layout(
            height=415,
            showlegend=False,
            margin=dict(l=20, r=20, t=50, b=30),
            yaxis=dict(title=f"{bp_factor} (z-score)"),
        )
        st.plotly_chart(fig_box, use_container_width=True)

    st.markdown("##### Simulated Q4 Demographic Welch t-Tests & One-Way ANOVAs (21 Tests)")
    st.dataframe(sim_demo_df, use_container_width=True, hide_index=True)

    with st.expander("Preview In-Memory Synthetic Respondent Sample (Top 15 Rows, 31-Column Schema)", expanded=False):
        st.dataframe(sim_df.head(15), use_container_width=True, hide_index=True)
