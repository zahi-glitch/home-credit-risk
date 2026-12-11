"""The models: rule baselines, logistic regression baseline, LightGBM (+ optional tuning)."""

import lightgbm as lgb
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import RandomizedSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler

from . import config


def ext_score_rule(X_train: pd.DataFrame, X_val: pd.DataFrame) -> np.ndarray:
    """No training: lower average external credit score = riskier."""
    fill = X_train[config.EXT_COLS].mean(axis=1).median()
    return -X_val[config.EXT_COLS].mean(axis=1).fillna(fill).to_numpy()


def _to_object(X):
    return X.astype(object)


def logistic_baseline() -> Pipeline:
    """Simple, explainable baseline. Imputing and scaling are learned on the training data only."""
    prep = ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), config.BASELINE_NUM),
        ("money", make_pipeline(SimpleImputer(strategy="median"),
                                FunctionTransformer(np.log1p, feature_names_out="one-to-one"),
                                StandardScaler()), config.BASELINE_MONEY),
        ("cat", make_pipeline(FunctionTransformer(_to_object, feature_names_out="one-to-one"),
                              SimpleImputer(strategy="most_frequent"),
                              OneHotEncoder(handle_unknown="ignore")), config.BASELINE_CAT),
    ])
    return Pipeline([("prep", prep), ("model", LogisticRegression(max_iter=1000))])


def lightgbm(params: dict | None = None) -> lgb.LGBMClassifier:
    """LightGBM on all features (text columns are pandas categories, handled natively)."""
    defaults = dict(n_estimators=600, learning_rate=0.05, num_leaves=31, subsample=0.8,
                    subsample_freq=1, colsample_bytree=0.8)
    return lgb.LGBMClassifier(**(params or defaults), random_state=config.RANDOM_STATE, verbose=-1)


def tune_lightgbm(X: pd.DataFrame, y, n_iter: int = 20) -> dict:
    """RandomizedSearchCV (3-fold, ROC-AUC) on the full feature set, as in Milestone02 but
    now including the credit history. Slow: about 60 model fits."""
    search = RandomizedSearchCV(
        lgb.LGBMClassifier(random_state=config.RANDOM_STATE, verbose=-1, n_jobs=1),
        param_distributions=config.PARAM_DIST, n_iter=n_iter, scoring="roc_auc",
        cv=StratifiedKFold(n_splits=3, shuffle=True, random_state=config.RANDOM_STATE),
        random_state=config.RANDOM_STATE, n_jobs=-1, verbose=1,
    )
    search.fit(X, y)
    print(f"best CV AUC {search.best_score_:.4f} with {search.best_params_}")
    return search.best_params_
