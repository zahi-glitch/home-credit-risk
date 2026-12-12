"""Metrics and analyses: AUC, business view, cut-off, error analysis, SHAP drivers, calibration."""

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, confusion_matrix, roc_auc_score

SHARES = (0.05, 0.10, 0.20, 0.30)

PLAIN = {
    "EXT_SOURCE_1": "external credit score 1", "EXT_SOURCE_2": "external credit score 2",
    "EXT_SOURCE_3": "external credit score 3", "AMT_ANNUITY": "monthly instalment",
    "AMT_CREDIT": "loan amount", "AMT_GOODS_PRICE": "price of the goods",
    "DAYS_BIRTH": "age", "AGE_YEARS": "age", "DAYS_EMPLOYED": "years in current job",
    "DAYS_EMPLOYED_ANOM": "no current job (pensioner)", "ORGANIZATION_TYPE": "employer type",
    "OCCUPATION_TYPE": "occupation", "NAME_EDUCATION_TYPE": "education",
    "NAME_CONTRACT_TYPE": "contract type", "NAME_INCOME_TYPE": "income type",
    "CREDIT_INCOME_RATIO": "loan / income", "AMT_INCOME_TOTAL": "income",
    "DAYS_ID_PUBLISH": "years since ID issued", "DAYS_REGISTRATION": "years since registration change",
    "DAYS_LAST_PHONE_CHANGE": "years since phone change", "OWN_CAR_AGE": "age of own car",
    "PREV_GOT_VS_ASKED": "got less than asked before", "PREV_REFUSED_SHARE": "share of past refusals",
    "PREV_AMT_CREDIT_MEAN": "size of past loans", "PREV_LAST_DECISION_DAYS": "years since last application",
    "PREV_APP_COUNT": "number of past applications", "PREV_APPROVED_COUNT": "number of past approvals",
    "BUR_DEBT_RATIO": "unpaid share of other loans", "BUR_LAST_LOAN_DAYS": "years since last loan elsewhere",
    "BUR_CREDIT_SUM": "total borrowed elsewhere", "BUR_DEBT_SUM": "total debt elsewhere",
    "BUR_ACTIVE_COUNT": "active loans elsewhere", "BUR_LOAN_COUNT": "loans elsewhere",
    "BUR_MAX_DAYS_OVERDUE": "days overdue elsewhere", "BUR_OVERDUE_COUNT": "overdue loans elsewhere",
}


def scores(y, p) -> dict:
    return {"roc_auc": roc_auc_score(y, p), "pr_auc": average_precision_score(y, p)}


def capture(y, p, shares=SHARES) -> dict:
    """Riskiest X% of applications -> share of all defaulters in that group (in %)."""
    ys = np.asarray(y)[np.argsort(-np.asarray(p))]
    return {f"{int(s * 100)}%": 100 * ys[: int(len(ys) * s)].sum() / ys.sum() for s in shares}


def cost_cutoff(y, p, ratio: float) -> dict:
    """Check the k riskiest applications by hand. Cost = ratio * missed defaulters + good clients checked.
    Returns the k with the lowest cost (chosen on the data given: slightly optimistic)."""
    y = np.asarray(y)
    order = np.argsort(-np.asarray(p))
    ys = y[order]
    n = len(ys)
    caught = np.concatenate([[0], np.cumsum(ys)])
    k = np.arange(n + 1)
    cost = ratio * (ys.sum() - caught) + (k - caught)
    i = int(np.argmin(cost))
    no_check = ratio * ys.sum()
    return {
        "ratio": ratio,
        "share_checked_%": 100 * i / n,
        "defaulters_caught_%": 100 * caught[i] / ys.sum(),
        "default_rate_in_checked_%": 100 * caught[i] / max(i, 1),
        "cost_saving_%": 100 * (1 - cost[i] / no_check),
        "threshold": float(np.asarray(p)[order][max(i - 1, 0)]),
        "curve_share_%": 100 * k / n,
        "curve_saving_%": 100 * (1 - cost / no_check),
    }


def confusion(y, flag) -> dict:
    tn, fp, fn, tp = confusion_matrix(y, flag).ravel()
    return {"defaulters_caught": int(tp), "defaulters_missed": int(fn),
            "good_checked": int(fp), "good_passed": int(tn)}


def group_report(df: pd.DataFrame, col: str, min_n: int = 500) -> pd.DataFrame:
    """Per group: size, default rate, share of defaulters caught, share checked, AUC.
    df needs TARGET, p (score) and flag (checked yes/no)."""
    rows = {}
    for name, d in df.groupby(col, observed=True):
        if len(d) < min_n or d["TARGET"].nunique() < 2:
            continue
        rows[name] = {"applicants": len(d),
                      "default_rate_%": 100 * d["TARGET"].mean(),
                      "caught_%": 100 * d.loc[d["TARGET"] == 1, "flag"].mean(),
                      "checked_%": 100 * d["flag"].mean(),
                      "auc": roc_auc_score(d["TARGET"], d["p"])}
    return pd.DataFrame(rows).T


def error_analysis(val: pd.DataFrame) -> dict:
    """Which defaulters are missed at the cut-off, and in which groups is the model weaker?"""
    val = val.copy()
    val["AGE_GROUP"] = pd.cut(val["AGE_YEARS"], [0, 30, 40, 50, 60, 120],
                              labels=["<30", "30-39", "40-49", "50-59", "60+"])
    val["CREDIT_HISTORY"] = np.where(val["HAS_BUREAU"] == 1, "has bureau record", "no bureau record")
    groups = {col: group_report(val, col) for col in
              ["AGE_GROUP", "NAME_INCOME_TYPE", "NAME_CONTRACT_TYPE", "NAME_EDUCATION_TYPE", "CREDIT_HISTORY"]}

    ext = val[["EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3"]].mean(axis=1)
    defaulted = val["TARGET"] == 1
    profile = pd.Series({
        "good clients": ext[~defaulted].mean(),
        "missed defaulters": ext[defaulted & ~val["flag"]].mean(),
        "caught defaulters": ext[defaulted & val["flag"]].mean(),
    }, name="average external credit score")
    return {"groups": groups, "ext_profile": profile}


def shap_drivers(model, X: pd.DataFrame, n_sample: int = 5000, top: int = 10, seed: int = 42) -> pd.DataFrame:
    """SHAP values from LightGBM itself (pred_contrib=True): average push per feature and its direction."""
    sample = X.sample(min(n_sample, len(X)), random_state=seed)
    contrib = pd.DataFrame(model.predict(sample, pred_contrib=True)[:, :-1], columns=X.columns, index=sample.index)
    importance = contrib.abs().mean().sort_values(ascending=False)

    rows = []
    for f in importance.index[:top]:
        direction = None
        if pd.api.types.is_numeric_dtype(sample[f]):
            x = sample[f].astype(float)
            if f.startswith("DAYS_") or f.endswith("_DAYS"):
                x = -x                     # negative days -> "longer ago / older"
            ok = x.notna()
            if ok.sum() > 50:
                r = x[ok].corr(contrib.loc[ok, f], method="spearman")
                direction = "higher → riskier" if r > 0 else "higher → safer"
        rows.append({"feature": f, "plain": PLAIN.get(f, f), "mean_abs_shap": importance[f], "direction": direction})
    return pd.DataFrame(rows)


def calibration(y, p, bins: int = 10) -> pd.DataFrame:
    cal = pd.DataFrame({"p": p, "y": np.asarray(y)})
    cal["decile"] = pd.qcut(cal["p"], bins, labels=False, duplicates="drop") + 1
    return cal.groupby("decile").agg(predicted_pct=("p", "mean"), actual_pct=("y", "mean")) * 100
