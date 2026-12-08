# Home Credit Default Risk – week 07

Bootcamp project (neuefische) on the [Home Credit Default Risk](https://www.kaggle.com/competitions/home-credit-default-risk) dataset from Kaggle.
The question: can we predict from the application data whether a client will have trouble paying back their loan?

`TARGET = 1` → client had payment difficulties, `TARGET = 0` → everything fine. Only about 8% of clients are 1s, so the classes are quite imbalanced.

## Project structure

```
week_07/
├── data/
│   ├── raw/home-credit-default-risk/   # original Kaggle files (not on GitHub)
│   └── processed/                      # cleaned tables as parquet (not on GitHub)
├── data_cleaning.ipynb                 # first look, red flags, cleaning function
├── baseline.ipynb                      # milestone 1: baselines + what it means for the business
├── .gitignore
└── README.md
```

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

## Setup

The project uses [uv](https://docs.astral.sh/uv/). All dependencies are listed in `pyproject.toml` and pinned in `uv.lock`.

```bash
uv sync                      # creates .venv and installs everything
brew install graphviz        # the graphviz program itself, needed for the table diagram
```

In VS Code / Jupyter, pick the `.venv` of this folder as the kernel.

### Getting the data

The data is not in this repo (too big, and the competition rules don't allow re-sharing it). To download it:

1. Create an API token on Kaggle (Settings → API) and set it up for the `kaggle` command
2. Accept the competition rules on the Kaggle competition page
3. Run:

```bash
kaggle competitions download -c home-credit-default-risk -p data/raw/home-credit-default-risk
cd data/raw/home-credit-default-risk && unzip home-credit-default-risk.zip
```

Then run the notebooks in this order: `data_cleaning.ipynb` → `baseline.ipynb`.

## Next steps (milestone 2)

- aggregate `bureau` and `previous_application` per client and join them
- try a tree-based model (e.g. LightGBM) and compare it to the baseline
- agree with the business side on the cost of a missed defaulter vs. a rejected good client, so we can choose a cut-off
