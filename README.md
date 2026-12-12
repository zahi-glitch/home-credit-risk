# Home Credit Default Risk – week 07

Bootcamp project (neuefische) on the [Home Credit Default Risk](https://www.kaggle.com/competitions/home-credit-default-risk) dataset from Kaggle.
The question: can we predict from the application data whether a client will have trouble paying back their loan?

`TARGET = 1` → client had payment difficulties, `TARGET = 0` → everything fine. Only about 8% of clients are 1s, so the classes are quite imbalanced.

## Project structure

```
week_07/
├── run_pipeline.py                     # runs the whole project: data → models → evaluation → report
├── src/
│   ├── config.py                       # paths, split, model settings, cost assumption
│   ├── data.py                         # cleaning + credit history features + train/validation split
│   ├── models.py                       # rule baseline, logistic regression, LightGBM, tuning
│   ├── evaluate.py                     # AUC, business view, cut-off, error analysis, SHAP, calibration
│   └── figures.py                      # charts for figures/
├── notebooks/                          # exploration record, step by step (see below)
│   ├── data_cleaning.ipynb             # first look, red flags, cleaning function
│   ├── baseline.ipynb                  # milestone 1: baselines + what it means for the business
│   ├── Milestone02.ipynb               # milestone 2: LightGBM vs. logistic regression, overfitting, tuning
│   ├── credit_history_features.ipynb   # milestone 2: bureau + previous_application features
│   └── final_model.ipynb               # milestone 3: final model, cut-off, error analysis, SHAP
├── reports/                            # results.md + metrics.json written by the pipeline
├── figures/                            # charts written by the pipeline
├── slides/                             # presentation (Marp), see slides/README.md
│   ├── slides.md
│   ├── slides.pdf                      # exported presentation
│   ├── make_images.py                  # makes the slide charts
│   └── images/
├── data/                               # not on GitHub
│   ├── raw/home-credit-default-risk/   # original Kaggle files
│   └── processed/dataset.parquet       # cleaned application + credit history (cache)
├── pyproject.toml / uv.lock
└── README.md
```

The code in `src/` is the cleaned-up version of everything the notebooks did, in one pipeline: Lamar's cleaning, baselines and tuning search, plus the credit history features, the final model and the evaluation. The notebooks are kept as the record of how we got there.

## Which tables we use

The dataset has 7 tables. We use three of them:

| table | what's in it | used? |
|---|---|---|
| `application_train` | 1 row per applicant, has the TARGET | ✅ main table |
| `bureau` | the client's past loans at other banks | ✅ |
| `previous_application` | the client's earlier applications at Home Credit | ✅ |
| `bureau_balance` | monthly status of the bureau loans | ❌ |
| `POS_CASH_balance`, `credit_card_balance`, `installments_payments` | monthly history of previous Home Credit loans | ❌ |

The extra tables have several rows per client, so they have to be aggregated to one row per client before joining on `SK_ID_CURR`.
We skip the monthly tables because they are very large, need two levels of aggregation, and mostly add detail to the two tables we already use.
More on this in `data_cleaning.ipynb`.

## Cleaning so far

Done in `clean_application()` in the cleaning notebook:

- `DAYS_EMPLOYED` uses `365243` as a placeholder (~18% of rows, almost all pensioners) → replaced with NaN, plus a flag column `DAYS_EMPLOYED_ANOM`
- `CODE_GENDER = "XNA"` (4 rows) → NaN
- new columns: `AGE_YEARS`, `YEARS_EMPLOYED`, `CREDIT_INCOME_RATIO`
- one applicant with an income of ~117 million left in for now (noted, not removed)

The function doesn't learn anything from the data, so it can run before the train/validation split. Output: `data/processed/application_train_clean.parquet`.

## Milestone 1: baseline

`baseline.ipynb` sets the reference point that every later model has to beat. Everything is compared on the same 20% validation split.

| model | idea | ROC-AUC |
|---|---|---|
| dummy | "nobody defaults" | 0.50 |
| simple rule | sort clients by their external credit scores (`EXT_SOURCE`) | 0.716 |
| logistic regression | simple, explainable model on ~15 application features | **0.741** |

**Why not accuracy?** Only ~8% of clients default, so a model that predicts "no default" for everyone is 92% accurate and still catches no one. We use ROC-AUC (how well the model ranks risky clients above safe ones) instead.

**In business terms:** if the bank took a closer look at the riskiest 10% of applications, the baseline would catch about **32%** of the clients who later default (random choice: 10%). In that group about 1 in 4 defaults, vs. 8% on average.

Most of the signal so far comes from the external credit scores: the model only beats the simple rule by a bit. The loan-to-income ratio alone has no predictive power (AUC 0.498). So far we only use the information from the application form. The client's credit history comes in milestone 2.

## Milestone 2: a better model, then the credit history

### Step 1: LightGBM on the same features (`Milestone02.ipynb`)

First question: does a tree-based model beat the logistic regression **on exactly the same ~15 features and the same split**? `Milestone02.ipynb` (which starts with a copy of the baseline notebook) trains LightGBM in the same preprocessing pipeline, checks for overfitting and tunes it with `RandomizedSearchCV` (20 settings, 3-fold stratified CV, scored on ROC-AUC).

| model | train AUC | validation AUC | gap |
|---|---|---|---|
| logistic regression | 0.740 | 0.741 | -0.002 |
| LightGBM, default settings | 0.801 | 0.754 | 0.048 |
| LightGBM, tuned | 0.779 | **0.756** | 0.023 |

- LightGBM ranks clients a bit better than the logistic regression (AUC 0.741 → 0.756).
- With default settings it overfits: the training AUC is much higher than the validation AUC. Tuning (fewer leaves, more samples per leaf, regularisation, lower learning rate) halves the gap and still improves validation AUC.
- Best settings found: `num_leaves=20`, `max_depth=10`, `min_child_samples=100`, `learning_rate=0.03`, `n_estimators=500`, `subsample=0.7`, `colsample_bytree=0.8`, `reg_alpha=1`, `reg_lambda=0.1`.
- At the default 0.5 threshold both models flag almost nobody (recall under 2%), because defaults are rare. That's why we compare on AUC and choose the threshold separately (milestone 3).

### Step 2: adding the credit history (`credit_history_features.ipynb`)

`credit_history_features.ipynb` summarises the two history tables to **one row per client** (`groupby("SK_ID_CURR")`) and joins them onto the cleaned application table with a left join, so clients without any history are kept.

**16 new features**, kept simple on purpose so each one can be explained in one sentence:

| from | features |
|---|---|
| `bureau` (other banks) | number of loans, number still active, number with overdue money, max days overdue, total debt, total borrowed, debt ratio (debt / borrowed), days since the most recent loan |
| `previous_application` (Home Credit) | number of applications, number approved, share refused, got vs. asked (amount granted / amount requested), average loan amount, days since the most recent application |
| flags | `HAS_BUREAU`, `HAS_PREV` (any history at all) |

No history means 0 for the counts and missing for the ratios. Like the cleaning, the aggregation only uses each client's own rows, so it is safe before the split, and it only uses information the bank has at application time.

**Results** (same 20% validation split as milestone 1, `CODE_GENDER` left out of the model). Here LightGBM uses **all** application columns, not just the ~15 from step 1, with fixed settings (not yet the tuned ones):

| model | ROC-AUC |
|---|---|
| logistic regression (baseline, ~15 features) | 0.741 |
| LightGBM, all application columns | 0.758 |
| LightGBM, all application columns + credit history | **0.768** |

**What mattered** (LightGBM gain importance, an embedded feature selection method):

- The external credit scores (`EXT_SOURCE_1/2/3`) are still the strongest features.
- The credit history makes up **20%** of the model's total gain, and **5 of the top 10** features are new: `PREV_GOT_VS_ASKED`, `BUR_DEBT_RATIO`, `BUR_LAST_LOAN_DAYS`, `PREV_AMT_CREDIT_MEAN`, `PREV_REFUSED_SHARE`.
- **Past refusals:** clients never refused before default 7.1% of the time; clients refused in more than half of their past applications default 15.9% of the time (about 2×).
- **No bureau record:** 14% of clients have no loans at other banks on record, and they default more often (10.1% vs. 7.7%). That's Home Credit's "thin file" customer group.

**Caveats:** gain shows what the model relies on, not the direction of an effect (that's SHAP, milestone 3). `ORGANIZATION_TYPE` has ~58 categories, which can inflate its gain. `DAYS_EMPLOYED` and `YEARS_EMPLOYED` carry the same information.

**Deliberately not done:** the monthly tables, hundreds of automatic aggregations, feature selection loops. A small set of explainable features fits a 12-minute business presentation better.

## Milestone 3: final model, error analysis, business decision

The final model (`run_pipeline.py`, explored in `notebooks/final_model.ipynb`) is LightGBM with the tuned settings from `Milestone02.ipynb`, on the application data plus the credit history features (`CODE_GENDER` and the duplicate `YEARS_EMPLOYED` left out). Same validation split as before. The tuning search from `Milestone02.ipynb` can be rerun on this full feature set (application + credit history) with `python run_pipeline.py --tune`; the settings above came from the ~15-feature search.

| model | validation AUC |
|---|---|
| logistic regression (baseline) | 0.741 |
| LightGBM tuned, ~15 features | 0.756 |
| **final: tuned + credit history** | **0.768** |

Train AUC 0.807, PR-AUC 0.262. Tuning did not raise the AUC on the full feature set (the untuned model also reached 0.768), but keeps the train–validation gap moderate. The bigger gains came from better data.

**In business terms:** the riskiest 10% of applications contain **35%** of all later defaulters (baseline 32%, random 10%). In that group 29% default, vs. 8% on average. The predicted probabilities are well calibrated (predicted ≈ actual default rate in every decile).

**Cut-off.** Assuming a missed defaulter costs 5× a manual check, the cheapest rule is to check the riskiest **12%** of applications: that catches **40%** of defaulters and lowers the total cost by **19%** compared with checking nobody. Per 100 applicants: 3 defaulters caught, 5 missed, 9 good clients checked. Since 3 in 4 flagged clients still pay back, we recommend manual review, not automatic rejection. Sensitivity: at 3× check ~5%, at 10× check ~28%. The cut-off was chosen on the validation set, which is slightly optimistic.

**Error analysis.** Missed defaulters look like good clients on paper: average external credit score 0.48, vs. 0.52 for good clients and 0.28 for caught defaulters. The model is weakest for clients aged 60+ (15% of defaulters caught at the cut-off) and strongest for under-30s (52%). Results per income type, contract type, education and credit history are in the notebook.

**What drives the score** (SHAP values computed by LightGBM): the three external credit scores matter most; from the credit history, getting less than asked for before and a high unpaid share of other loans raise the risk.

## Setup

The project uses [uv](https://docs.astral.sh/uv/). All dependencies are listed in `pyproject.toml` and pinned in `uv.lock`.

```bash
uv sync                      # creates .venv and installs everything
brew install graphviz        # the graphviz program itself, needed for the table diagram
brew install libomp          # needed by LightGBM on macOS
```

In VS Code / Jupyter (for the notebooks), pick the `.venv` of this folder as the kernel.

### Getting the data

The data is not in this repo (too big, and the competition rules don't allow re-sharing it). To download it:

1. Create an API token on Kaggle (Settings → API → Generate New Token) and save it in `~/.kaggle/access_token`. Never commit it.
2. Accept the competition rules on the Kaggle competition page
3. Run:

```bash
kaggle competitions download -c home-credit-default-risk -p data/raw/home-credit-default-risk
cd data/raw/home-credit-default-risk && unzip home-credit-default-risk.zip
```

Then run the whole project:

```bash
uv run python run_pipeline.py              # about 5 minutes
uv run python run_pipeline.py --tune       # also re-tune LightGBM on all features (RandomizedSearchCV, slow)
uv run python run_pipeline.py --quick      # 30,000 applicants, to check the code runs
```

Results go to `reports/results.md` and `reports/metrics.json`, charts to `figures/`.
The first run builds `data/processed/dataset.parquet`; add `--rebuild` to rebuild it from the raw files.

The notebooks in `notebooks/` are the exploration record. They expect to be run with the project root as working directory (in VS Code: setting "Jupyter: Notebook File Root" = `${workspaceFolder}`).

## Limitations and next steps

- The cost ratio (missed defaulter = 5× a manual check) is an assumption; real figures from the bank would change the cut-off.
- The cut-off was chosen on the validation set; cross-validation would be more robust.
- A single LightGBM model; combining several model types (e.g. LightGBM, CatBoost, XGBoost, a small neural network) in a rank-averaged or stacked ensemble usually adds some AUC on this dataset, at the cost of explainability.
- The monthly history tables (`bureau_balance`, `POS_CASH_balance`, `credit_card_balance`, `installments_payments`) are not used.
- Feature importance and SHAP show what the model relies on, not causes.
- Fairness (e.g. performance per gender) was not analysed in depth.
- A model like this needs monitoring after launch (drift, performance per group) and regular retraining.
