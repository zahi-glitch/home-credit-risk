"""Home Credit default risk: the whole project in one run.

    uv run python run_pipeline.py              # full run (~5 minutes)
    uv run python run_pipeline.py --tune       # also re-tune LightGBM on all features (slow, ~30+ min)
    uv run python run_pipeline.py --quick      # 30,000 applicants, to test the code fast
    uv run python run_pipeline.py --rebuild    # rebuild data/processed/dataset.parquet from the raw CSVs

Steps:
 1. data      clean application_train + credit history features (bureau, previous_application)
 2. split     the same stratified 80/20 split as in every notebook
 3. models    rule on external scores, logistic regression baseline, LightGBM (application only,
              + credit history, final tuned)
 4. business  riskiest X% -> share of defaulters caught; cut-off from the cost assumption
 5. errors    confusion matrix at the cut-off, weak groups, what missed defaulters look like
 6. drivers   SHAP values from LightGBM, calibration
Outputs: reports/results.md, reports/metrics.json, charts in figures/.
"""

import argparse
import json
import time

import numpy as np
import pandas as pd

from src import config, data, evaluate, figures, models


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tune", action="store_true", help="re-run RandomizedSearchCV on all features")
    ap.add_argument("--tune-iter", type=int, default=20)
    ap.add_argument("--quick", action="store_true", help="use 30,000 applicants")
    ap.add_argument("--rebuild", action="store_true", help="rebuild the cached dataset")
    args = ap.parse_args()

    config.FIGURES.mkdir(exist_ok=True)
    config.REPORTS.mkdir(exist_ok=True)

    # 1-2. data and split ------------------------------------------------------------------
    log("building dataset")
    df = data.build_dataset(rebuild=args.rebuild)
    if args.quick:
        df = df.sample(30_000, random_state=config.RANDOM_STATE).reset_index(drop=True)
    idx_tr, idx_va = data.split(df)
    y_tr, y_va = df.loc[idx_tr, "TARGET"].to_numpy(), df.loc[idx_va, "TARGET"].to_numpy()
    log(f"{len(df):,} applicants, {df['TARGET'].mean():.1%} defaults, "
        f"{data.history_columns(df.columns).__len__()} credit history features")

    features = [c for c in df.columns if c not in config.DROP_FROM_MODEL]
    app_features = [c for c in features if c not in data.history_columns(features)]
    X_tr, X_va = df.loc[idx_tr, features], df.loc[idx_va, features]

    # 3. models -----------------------------------------------------------------------------
    results, preds = {}, {}

    preds["rule: external scores"] = models.ext_score_rule(df.loc[idx_tr], df.loc[idx_va])

    log("logistic regression baseline")
    logreg = models.logistic_baseline().fit(df.loc[idx_tr], y_tr)
    preds["logistic regression (baseline)"] = logreg.predict_proba(df.loc[idx_va])[:, 1]

    log("LightGBM, application data only")
    m_app = models.lightgbm().fit(X_tr[app_features], y_tr)
    preds["LightGBM, application only"] = m_app.predict_proba(X_va[app_features])[:, 1]

    log("LightGBM, + credit history")
    m_hist = models.lightgbm().fit(X_tr, y_tr)
    preds["LightGBM + credit history"] = m_hist.predict_proba(X_va)[:, 1]

    params = config.TUNED_PARAMS
    if args.tune:
        log(f"tuning LightGBM on all features ({args.tune_iter} settings x 3 folds)")
        params = models.tune_lightgbm(X_tr, y_tr, n_iter=args.tune_iter)
    log("final model: tuned LightGBM + credit history")
    final = models.lightgbm(params).fit(X_tr, y_tr)
    p_va = final.predict_proba(X_va)[:, 1]
    p_tr = final.predict_proba(X_tr)[:, 1]
    preds["final: tuned LightGBM + credit history"] = p_va

    for name, p in preds.items():
        results[name] = evaluate.scores(y_va, p)
        log(f"  {name:42s} AUC {results[name]['roc_auc']:.4f}  PR-AUC {results[name]['pr_auc']:.4f}")
    train_auc = evaluate.scores(y_tr, p_tr)["roc_auc"]

    # 4. business view + cut-off ---------------------------------------------------------------
    caught = {name: evaluate.capture(y_va, preds[name])
              for name in ["logistic regression (baseline)", "final: tuned LightGBM + credit history"]}
    top10 = np.argsort(-p_va)[: int(len(p_va) * 0.10)]
    cuts = {r: evaluate.cost_cutoff(y_va, p_va, r) for r in (3, config.COST_RATIO, 10)}
    cut = cuts[config.COST_RATIO]

    # 5. error analysis -------------------------------------------------------------------------
    val = df.loc[idx_va].copy()
    val["p"] = p_va
    val["flag"] = val["p"] >= cut["threshold"]
    cm = evaluate.confusion(val["TARGET"], val["flag"])
    errors = evaluate.error_analysis(val)

    # 6. drivers + calibration ------------------------------------------------------------------
    drivers = evaluate.shap_drivers(final, X_va)
    cal = evaluate.calibration(y_va, p_va)

    # figures -------------------------------------------------------------------------------------
    F = config.FIGURES
    figures.auc_comparison(results, F / "auc_comparison.png")
    figures.capture({"baseline": caught["logistic regression (baseline)"],
                     "final model": caught["final: tuned LightGBM + credit history"]}, F / "capture.png")
    figures.cost_curve(cut, F / "cost_cutoff.png")
    figures.drivers(drivers, F / "drivers.png")
    figures.caught_by_group(errors["groups"]["AGE_GROUP"], "Defaulters caught at the cut-off, by age",
                            F / "errors_by_age.png")
    figures.calibration(cal, F / "calibration.png")

    # report ---------------------------------------------------------------------------------------
    metrics = {
        "applicants": len(df), "default_rate_%": 100 * df["TARGET"].mean(),
        "auc": {k: v["roc_auc"] for k, v in results.items()},
        "pr_auc": {k: v["pr_auc"] for k, v in results.items()},
        "final_train_auc": train_auc, "final_params": params,
        "captured_%": caught, "default_rate_riskiest_10%": 100 * y_va[top10].mean(),
        "cutoff": {r: {k: v for k, v in c.items() if not k.startswith("curve")} for r, c in cuts.items()},
        "confusion_at_cutoff": cm,
        "ext_score_profile": errors["ext_profile"].to_dict(),
        "drivers": drivers.to_dict("records"),
    }
    (config.REPORTS / "metrics.json").write_text(json.dumps(metrics, indent=2, default=float))

    def table(d, index=True):
        return "```\n" + d.to_string(index=index) + "\n```"

    final_name = "final: tuned LightGBM + credit history"
    cut_df = pd.DataFrame({r: {k: v for k, v in c.items() if not k.startswith("curve") and k != "ratio"}
                         for r, c in cuts.items()}).T.round(3).rename_axis("cost ratio")
    lines = [
        "# Results", "",
        f"{len(df):,} applicants, {df['TARGET'].mean():.1%} defaults. Validation set: {len(idx_va):,} applicants.", "",
        "## Models (validation set)", "",
        table(pd.DataFrame(results).T.round(3)), "",
        f"Final model train AUC {train_auc:.3f} (gap {train_auc - results[final_name]['roc_auc']:.3f}).", "",
        "## Business view: riskiest X% -> share of all defaulters caught (%)", "",
        table(pd.DataFrame(caught).round(0)), "",
        f"Default rate in the riskiest 10%: {100 * y_va[top10].mean():.1f}% (average {100 * y_va.mean():.1f}%).", "",
        "## Cut-off (cost of a missed defaulter vs. a manual check)", "",
        table(cut_df), "",
        f"At {config.COST_RATIO}x: {cm}", "",
        "## Error analysis at the cut-off", "",
        "Average external credit score:", "",
        table(errors["ext_profile"].round(3).to_frame()), "",
    ]
    for col, rep in errors["groups"].items():
        lines += [f"### {col}", "", table(rep.round(3)), ""]
    lines += ["## What drives the score (SHAP)", "", table(drivers.round(3), index=False), "",
              "## Calibration", "", table(cal.round(1)), ""]
    (config.REPORTS / "results.md").write_text("\n".join(lines))
    log(f"done: {config.REPORTS / 'results.md'}, charts in {config.FIGURES}")


if __name__ == "__main__":
    main()
