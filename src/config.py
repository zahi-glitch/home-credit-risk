"""Paths and settings shared by the whole pipeline."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "home-credit-default-risk"
PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "figures"
REPORTS = ROOT / "reports"

RANDOM_STATE = 42
VAL_SIZE = 0.2

# Not used as model features: target, ID, gender (EU rules on credit decisions),
# YEARS_EMPLOYED (same information as DAYS_EMPLOYED).
DROP_FROM_MODEL = ["TARGET", "SK_ID_CURR", "CODE_GENDER", "YEARS_EMPLOYED"]

# Logistic regression baseline (Lamar, baseline notebook): a small, explainable feature set
EXT_COLS = ["EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3"]
BASELINE_NUM = EXT_COLS + ["AGE_YEARS", "YEARS_EMPLOYED", "DAYS_EMPLOYED_ANOM", "CREDIT_INCOME_RATIO"]
BASELINE_MONEY = ["AMT_INCOME_TOTAL", "AMT_CREDIT", "AMT_ANNUITY", "AMT_GOODS_PRICE"]
BASELINE_CAT = ["CODE_GENDER", "NAME_CONTRACT_TYPE", "NAME_EDUCATION_TYPE", "NAME_INCOME_TYPE", "FLAG_OWN_CAR"]

# LightGBM settings found by RandomizedSearchCV in notebooks/Milestone02.ipynb.
# Rerun the search on the full feature set with:  python run_pipeline.py --tune
TUNED_PARAMS = dict(
    n_estimators=500, learning_rate=0.03, num_leaves=20, max_depth=10,
    min_child_samples=100, subsample=0.7, subsample_freq=1, colsample_bytree=0.8,
    reg_alpha=1, reg_lambda=0.1,
)

# Search space for --tune (same as Milestone02.ipynb)
PARAM_DIST = {
    "n_estimators": [100, 200, 300, 500],
    "learning_rate": [0.01, 0.03, 0.05, 0.1],
    "num_leaves": [15, 20, 31, 40],
    "max_depth": [3, 5, 7, 10, -1],
    "min_child_samples": [20, 50, 100, 200],
    "reg_alpha": [0, 0.1, 0.5, 1],
    "reg_lambda": [0, 0.1, 1, 5, 10],
    "subsample": [0.7, 0.8, 1.0],
    "subsample_freq": [1],
    "colsample_bytree": [0.7, 0.8, 1.0],
}

# Business assumption for the cut-off: a missed defaulter costs this many times a manual check
COST_RATIO = 5
