## Data

The data comes from the Kaggle competition
[Home Credit Default Risk](https://www.kaggle.com/competitions/home-credit-default-risk/data).
It is not included in this repo because of its size.

### Option 1: Manual download
1. Sign in to Kaggle and open the [competition page](https://www.kaggle.com/competitions/home-credit-default-risk).
2. Click **"Late Submission"** and accept the rules.
   (The competition has ended, so this is how you get access to the data. You don't need to submit anything.)
3. Download the data from the "Data" tab and unzip it into:
   ````
   data/raw/home-credit-default-risk/
   ````

### Option 2: Kaggle CLI
1. Create an API token on Kaggle (Settings → API → Create New Token) and save
   `kaggle.json` to `~/.kaggle/kaggle.json`.
2. Click **"Late Submission"** on the competition page and accept the rules.
   Without this, the download fails with a 403 error.
3. Run:
   ````bash
   mkdir -p data/raw/home-credit-default-risk
   uvx kaggle competitions download -c home-credit-default-risk -p data/raw/home-credit-default-risk
   unzip data/raw/home-credit-default-risk/home-credit-default-risk.zip -d data/raw/home-credit-default-risk
   ````

### Expected structure
````
data/
└── raw/
    └── home-credit-default-risk/
        ├── application_train.csv
        ├── application_test.csv
        ├── bureau.csv
        ├── bureau_balance.csv
        ├── previous_application.csv
        ├── POS_CASH_balance.csv
        ├── credit_card_balance.csv
        ├── installments_payments.csv
        └── HomeCredit_columns_description.csv

## Setup

```bash
uv sync
```
Then open `data_cleaning.ipynb` first, followed by `credit_project.ipynb`.
````
