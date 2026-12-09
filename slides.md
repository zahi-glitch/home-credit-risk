---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-family: "Helvetica Neue", Arial, sans-serif;
    font-size: 28px;
    color: #333333;
    background: #f7f8fa;
    border-top: 10px solid #257de0;
    padding: 60px 70px;
  }
  h1 { color: #191919; font-size: 46px; margin-bottom: 0.3em; }
  h2 { color: #257de0; font-size: 26px; font-weight: normal; margin-top: 0; }
  strong { color: #257de0; }
  section.lead { background: #257de0; color: white; justify-content: center; border-top: none; }
  section.lead h1, section.lead h2, section.lead strong { color: white; }
  .titlebox { position: absolute; top: 55px; left: 70px; right: 70px; text-align: center; }
  section.title h1 { font-size: 50px; color: #4a3424; }
  section.title h2 { margin-bottom: 0.2em; }
  section.title p { color: #666666; font-size: 24px; }
  .big { font-size: 80px; font-weight: bold; color: #257de0; line-height: 1; }
  .small { font-size: 20px; color: #666666; }
  .todo { background: #fff4d6; border-left: 6px solid #f2a600; padding: 10px 18px; font-size: 22px; }
  .columns { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: center; }
  table { font-size: 22px; }
  footer { color: #a6a6a6; }
footer: "Home Credit default risk · neuefische"
---

<!-- _class: title -->
<!-- _paginate: false -->
<!-- _footer: "" -->

<!-- ![bg](images/title_bg.jpg)
-->

<div class="titlebox">

# Who will struggle to pay back their loan?

*Predicting payment difficulties at the moment someone applies*

  11 December 2026  

 *Lamar Chidiac* · *Giulia Sebastiani* 

<!--
Owner: ___
~30 sec. Introduce the team and the question in one sentence.
-->

---

# The business problem

<div class="columns">
<div>

Home Credit lends money to people with **little or no credit history**.

The bank has to decide **at application time** who gets a closer look.

**8 in 100** clients later had payment difficulties.

</div>
<div>

![w:380](images/defaults_waffle.png)

</div>
</div>

<!--
Owner: ___
~1 min. Each square is a client, blue = payment difficulties (8.1%).
Our goal: find those blue squares before the money goes out.
-->

---

# The data

<div class="columns">
<div>

**307,511** loan applications, **122** columns
from the Kaggle competition "Home Credit Default Risk"

7 tables in total, we use **3**:

| table | what's in it |
|---|---|
| `application_train` | the application form (main table) |
| `bureau` | loans at other banks |
| `previous_application` | earlier applications with us |

</div>
<div class="small">

Skipped: the 4 monthly history tables (up to ~27 million rows).
Too big for our laptops and our time frame, and they mostly add detail to the two history tables we already use.

</div>
</div>

<!--
Owner: ___
~1 min. The history tables have many rows per client, so they get summarised
to one row per client before joining. That's milestone 2.
-->

---

# What we found while cleaning

- **18%** of rows had `DAYS_EMPLOYED = 365243`, roughly 1000 years of employment.
  Almost all of them are **pensioners** (55,352). → turned into "missing" + a flag
- One applicant reports an income of **117 million**. Probably a typo, kept for now
- 4 rows with gender `XNA` → missing
- Up to 70% missing in the building columns (apartment details nobody filled in)

<br>

<span class="small">Nothing in the cleaning learns from the data, so it is safe to run before the train/validation split.</span>

<!--
Owner: ___
~1 min. Pick one story and tell it well: the 365243 pensioners one is the best.
-->

---

# How we measure success

<div class="columns">
<div>

A "model" that says **nobody defaults** is right **92%** of the time
and catches **zero** defaulters.

So accuracy is useless here.

</div>
<div>

We use **ROC-AUC** instead:
pick one client who defaulted and one who didn't. How often does the model rate the defaulter as riskier?

0.5 = coin flip · 1.0 = perfect

</div>
</div>

<!--
Owner: ___
~1 min. This slide matters for the business audience: everything after it is in AUC
or in "share of defaulters caught".
-->

---

# Baseline: how good is good?

![h:390](images/auc_comparison.png)

Our baseline to beat: **logistic regression, AUC 0.741**

<!--
Owner: ___
~1 min. Loan-to-income alone is a coin flip. The external credit scores carry most
of the signal: the simple average already gets 0.716 without any machine learning.
The model adds a bit on top.
-->

---

# What this means for the bank

![h:390](images/capture.png)

Checking the **riskiest 10%** of applicants finds **32%** of all defaulters, **3×** more than random

<!--
Owner: ___
~1.5 min. Same effort (6,150 files out of 61,503), three times as many problem loans found.
In the riskiest 10%, about 1 in 4 defaults vs. 8% on average.
This doesn't mean "reject them all": most still pay back. The cut-off is a cost question.
-->

---

# Adding the credit history

<div class="columns">
<div>

**16 new features** from each applicant's history: loans elsewhere, unpaid debt, past refusals.

| model | AUC |
|---|---|
| logistic regression (baseline) | 0.741 |
| better model (LightGBM) | 0.758 |
| **+ credit history** | **0.768** |

Credit history makes up **20%** of what the model relies on.

</div>
<div>

![w:520](images/refusal_default_rate.png)

<span class="small">Refused in more than half of past applications → defaults **2× as often** (15.9% vs 7.1%)</span>

</div>
</div>

<!--
Owner: ___
~1 min. The history tables have many rows per client, so we summarised them to one row
per client (count of loans, share refused, debt ratio...) and joined them on the client ID.
Each step helps: better model +0.017 AUC, credit history +0.010 on top.
5 of the top 10 features are history features. Strongest new ones: got less than asked for
in earlier applications, share of debt elsewhere still unpaid, how recently they borrowed.
14% of applicants have no record at other banks; they default more often (10.1% vs 7.7%),
which is exactly Home Credit's "thin file" group.
-->

---

# Final model vs. baseline

<div class="todo">

**TODO after the final model:** AUC of the final model next to 0.741, and the updated
"riskiest 10% → X% caught" number. Regenerate the charts with `make_images.py`.

</div>

<!--
Owner: ___
~1.5 min.
-->

---

# Fairness: what we leave out

- Gender shows a signal in the data: women default less often than men
- That's a **correlation**, not a cause (job type, income type and age differ too)
- Using gender for credit decisions is restricted in the EU, so we **would not use it**

<div class="todo">

**TODO:** AUC with and without `CODE_GENDER`, so we can say how much we lose by leaving it out.

</div>

<!--
Owner: ___
~1 min.
-->

---

# Recommendation & next steps

<div class="todo">

**TODO for the final version:** 2 to 3 concrete recommendations for the bank, e.g.
which share of applications to send to manual review, and what we'd do with more time.

</div>

<!--
Owner: ___
~1 min. End with one sentence the audience should remember.
-->

---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Thank you! Questions?

github.com/zahi-glitch/home-credit-risk
