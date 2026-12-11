"""Load, clean and combine the three tables into one row per applicant."""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from . import config


def clean_application(df: pd.DataFrame) -> pd.DataFrame:
    """Minimal, row-by-row cleaning (nothing is learned from the data,
    so it is safe before the train/validation split)."""
    df = df.copy()

    # placeholder 365243 (~1000 years, mostly pensioners) -> missing, but keep the info as a flag
    df["DAYS_EMPLOYED_ANOM"] = (df["DAYS_EMPLOYED"] == 365243).astype(int)
    df["DAYS_EMPLOYED"] = df["DAYS_EMPLOYED"].replace(365243, np.nan)

    # readable versions: years instead of negative days
    df["AGE_YEARS"] = -df["DAYS_BIRTH"] / 365
    df["YEARS_EMPLOYED"] = -df["DAYS_EMPLOYED"] / 365

    # junk category "XNA" in gender -> missing
    df["CODE_GENDER"] = df["CODE_GENDER"].replace("XNA", np.nan)

    # how big is the loan compared to the income?
    df["CREDIT_INCOME_RATIO"] = df["AMT_CREDIT"] / df["AMT_INCOME_TOTAL"]
    return df


def bureau_features(raw_dir=config.RAW) -> pd.DataFrame:
    """Loans at other banks, summarised to one row per applicant."""
    b = pd.read_csv(raw_dir / "bureau.csv", usecols=[
        "SK_ID_CURR", "CREDIT_ACTIVE", "DAYS_CREDIT", "CREDIT_DAY_OVERDUE",
        "AMT_CREDIT_SUM", "AMT_CREDIT_SUM_DEBT", "AMT_CREDIT_SUM_OVERDUE",
    ])
    b["IS_ACTIVE"] = (b["CREDIT_ACTIVE"] == "Active").astype(int)
    b["IS_OVERDUE"] = (b["AMT_CREDIT_SUM_OVERDUE"] > 0).astype(int)

    agg = b.groupby("SK_ID_CURR").agg(
        BUR_LOAN_COUNT=("CREDIT_ACTIVE", "size"),
        BUR_ACTIVE_COUNT=("IS_ACTIVE", "sum"),
        BUR_OVERDUE_COUNT=("IS_OVERDUE", "sum"),
        BUR_MAX_DAYS_OVERDUE=("CREDIT_DAY_OVERDUE", "max"),
        BUR_DEBT_SUM=("AMT_CREDIT_SUM_DEBT", "sum"),
        BUR_CREDIT_SUM=("AMT_CREDIT_SUM", "sum"),
        BUR_LAST_LOAN_DAYS=("DAYS_CREDIT", "max"),
    ).reset_index()
    agg["BUR_DEBT_RATIO"] = agg["BUR_DEBT_SUM"] / agg["BUR_CREDIT_SUM"]
    return agg


def previous_application_features(raw_dir=config.RAW) -> pd.DataFrame:
    """Earlier applications at Home Credit, summarised to one row per applicant."""
    p = pd.read_csv(raw_dir / "previous_application.csv", usecols=[
        "SK_ID_CURR", "NAME_CONTRACT_STATUS", "AMT_APPLICATION", "AMT_CREDIT", "DAYS_DECISION",
    ])
    p["IS_REFUSED"] = (p["NAME_CONTRACT_STATUS"] == "Refused").astype(int)
    p["IS_APPROVED"] = (p["NAME_CONTRACT_STATUS"] == "Approved").astype(int)
    p["GOT_VS_ASKED"] = p["AMT_CREDIT"] / p["AMT_APPLICATION"]   # < 1: got less than asked for

    return p.groupby("SK_ID_CURR").agg(
        PREV_APP_COUNT=("NAME_CONTRACT_STATUS", "size"),
        PREV_APPROVED_COUNT=("IS_APPROVED", "sum"),
        PREV_REFUSED_SHARE=("IS_REFUSED", "mean"),
        PREV_GOT_VS_ASKED=("GOT_VS_ASKED", "mean"),
        PREV_AMT_CREDIT_MEAN=("AMT_CREDIT", "mean"),
        PREV_LAST_DECISION_DAYS=("DAYS_DECISION", "max"),
    ).reset_index()


def build_dataset(raw_dir=config.RAW, cache=config.PROCESSED / "dataset.parquet", rebuild=False) -> pd.DataFrame:
    """application_train (cleaned) + credit history features. Cached as parquet."""
    if cache.exists() and not rebuild:
        df = pd.read_parquet(cache)
    else:
        app = clean_application(pd.read_csv(raw_dir / "application_train.csv"))
        df = (app.merge(bureau_features(raw_dir), on="SK_ID_CURR", how="left")
                 .merge(previous_application_features(raw_dir), on="SK_ID_CURR", how="left"))

        # no rows in a history table = no history: counts become 0, ratios stay missing
        df["HAS_BUREAU"] = df["BUR_LOAN_COUNT"].notna().astype(int)
        df["HAS_PREV"] = df["PREV_APP_COUNT"].notna().astype(int)
        counts = ["BUR_LOAN_COUNT", "BUR_ACTIVE_COUNT", "BUR_OVERDUE_COUNT", "PREV_APP_COUNT", "PREV_APPROVED_COUNT"]
        df[counts] = df[counts].fillna(0)
        df = df.replace([np.inf, -np.inf], np.nan)
        assert len(df) == len(app), "merge changed the number of rows"

        cache.parent.mkdir(parents=True, exist_ok=True)
        df.to_parquet(cache, index=False)

    for c in df.select_dtypes(exclude="number").columns:
        df[c] = df[c].astype("category")
    return df


def history_columns(columns) -> list[str]:
    return [c for c in columns if c.startswith(("BUR_", "PREV_", "HAS_"))]


def split(df: pd.DataFrame):
    """The same stratified 80/20 split used in every step of the project."""
    return train_test_split(df.index, test_size=config.VAL_SIZE, stratify=df["TARGET"],
                            random_state=config.RANDOM_STATE)
