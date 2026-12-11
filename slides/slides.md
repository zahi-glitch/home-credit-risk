---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-family: "Helvetica Neue", Arial, sans-serif;
    font-size: 28px;
    color: #191919;
    padding: 60px 70px;
  }
  h1 { color: #191919; font-size: 46px; margin-bottom: 0.3em; }
  h2 { color: #257de0; font-size: 26px; font-weight: normal; margin-top: 0; }
  strong { color: #257de0; }
  section.lead { background: #257de0; color: white; justify-content: center; }
  section.lead h1, section.lead h2, section.lead strong { color: white; }
  .titlebox { position: absolute; top: 55px; left: 70px; right: 70px; text-align: center; }
  section.title h1 { font-size: 50px; color: #257de0; }
  section.title h2 { margin-bottom: 0.2em; }
  section.title p { color: #191919; font-size: 24px; }
  .big { font-size: 80px; font-weight: bold; color: #257de0; line-height: 1; }
  .small { font-size: 20px; color: #191919; }
  .todo { background: #fff4d6; border-left: 6px solid #f2a600; padding: 10px 18px; font-size: 22px; }
  .columns { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: center; }
  table { font-size: 22px; }
  
    .metric-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 25px;
    margin: 12px 0;
  }

  .metric-card {
    background-color: #edf4fc;
    border-radius: 10px;
    padding: 12px;
    text-align: center;
  }

  .metric-card-risk {
    background-color: #fff0ed;
    border-radius: 10px;
    padding: 12px;
    text-align: center;
  }

  .metric-label {
    font-size: 18px;
    font-weight: bold;
    letter-spacing: 1px;
    color: #555555;
  }

  .metric-value {
    font-size: 50px;
    font-weight: bold;
    color: #257de0;
    line-height: 1.1;
  }

  .metric-value-risk {
    font-size: 50px;
    font-weight: bold;
    color: #d8665a;
    line-height: 1.1;
  }

  .metric-description {
    font-size: 18px;
    color: #333333;
  }

    .takeaway {
    background-color: #edf4fc;
    border-left: 5px solid #257de0;
    border-radius: 6px;
    padding: 10px 15px;
    font-size: 22px;
    text-align: center;
    margin-top: 8px;
  }

  .center {
    text-align: center;
  }

  .muted {
    font-size: 20px;
    color: #777777;
  }

  section.dummy-slide {
    padding: 40px 65px;
    justify-content: flex-start;
  }

  section.dummy-slide h1 {
    margin-bottom: 15px;
  }

  section.dummy-slide p {
    margin: 8px 0;
  }

    .cleaning-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 18px;
    align-items: stretch;
  }

  .cleaning-card {
    background-color: #edf4fc;
    border-radius: 10px;
    padding: 18px 22px;
    font-size: 22px;
    line-height: 1.3;
  }

  .cleaning-label {
    font-size: 23px;
    font-weight: bold;
    color: #191919;
    margin-bottom: 5px;
  }

  .cleaning-number {
    font-size: 42px;
    font-weight: bold;
    color: #257de0;
    line-height: 1.1;
    margin-bottom: 8px;
  }

  .cleaning-action {
    font-size: 20px;
    border-top: 1px solid #c5d8ed;
    padding-top: 8px;
    margin-top: 10px;
  }

  section.cleaning-slide {
    padding: 40px 65px;
    justify-content: flex-start;
  }

  section.cleaning-slide h1 {
    margin-bottom: 22px;
  }

    .evaluation-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
    margin: 12px 0;
  }

  .evaluation-card {
    background-color: #edf4fc;
    border-radius: 10px;
    padding: 16px 20px;
    font-size: 20px;
    line-height: 1.3;
  }

  .evaluation-title {
    font-size: 30px;
    font-weight: bold;
    color: #257de0;
    margin-bottom: 8px;
  }

  .evaluation-question {
    font-size: 22px;
    font-weight: bold;
    margin-bottom: 10px;
  }

  .evaluation-scale {
    border-top: 1px solid #c5d8ed;
    margin-top: 12px;
    padding-top: 8px;
    font-size: 20px;
  }

  .evaluation-number {
    font-size: 28px;
    font-weight: bold;
    color: #257de0;
  }

  .evaluation-note {
    font-size: 17px;
    color: #666666;
    margin-top: 10px;
  }

  .business-metric {
    background-color: #f5f5f5;
    border-left: 5px solid #257de0;
    border-radius: 8px;
    padding: 14px 20px;
    margin-top: 15px;
    font-size: 22px;
    line-height: 1.3;
  }

  .business-metric-title {
    font-size: 24px;
    font-weight: bold;
    color: #257de0;
    margin-bottom: 8px;
  }

  section.evaluation-slide {
    padding: 35px 65px;
    justify-content: flex-start;
  }

  section.evaluation-slide h1 {
    margin-bottom: 12px;
  }

---

<!-- _class: title -->
<!-- _paginate: false -->
<!-- _footer: "" -->

<!-- !
footer { color: #a6a6a6; }
footer: "Home Credit default risk · neuefische"
[bg](images/title_bg.jpg)
-->

<div class="titlebox">

# Who will struggle to pay back their loan?

## Predicting credit default risk at application time

<br>

Lamar Chidiac & Giulia Sebastiani

11 December 2026 · neuefische

</div>

<!--
Owner: Lamar
Duration: ~20 sec.
 Imagine you are a financial institution receiving
thousands of loan applications.

How can you identify which applicants are more likely
to experience repayment difficulties before granting
them a loan?

This is the question we investigated in our project.

![w:380](images/defaults_waffle.png)
--> 


---

# The business problem

<div class="columns">

<div>

Home Credit serves customers with **limited or no credit history**.

## The challenge

Assess credit risk before granting a loan.

## Our objective

Identify applicants who are more likely to
experience payment difficulties.

</div>
<div>

![w:530](images/class_imbalance.png)

</div>
</div>

<!--
Owner: Lamar
Duration: 40 seconds

Home Credit provides financial services to people
who often have limited or no traditional credit
history.

This makes assessing creditworthiness particularly
challenging.

In our dataset, approximately 8% of applicants
experienced payment difficulties.

Our objective is to identify these high-risk
applicants before granting a loan, while maintaining
access to credit for other customers.
-->

---

<!-- _class: dummy-slide -->

# Is 92% accuracy good enough?

<div class="center">

## Dummy classifier

Predict that **every applicant will repay their loan.**

<span class="muted">
No financial information. No credit scores. No risk assessment.
</span>

</div>

<div class="metric-grid">
  <div class="metric-card">
    <div class="metric-label">ACCURACY</div>
    <div class="metric-value">91.9%</div>
    <div class="metric-description">Correct predictions</div>
  </div>
  <div class="metric-card-risk">
    <div class="metric-label">RECALL</div>
    <div class="metric-value-risk">0%</div>
    <div class="metric-description">Defaulters identified</div>
  </div>
</div>

<div class="center">

![h:140](images/dummy_model.png)

</div>

<div class="takeaway">
  <b>High accuracy does not necessarily mean a useful model.</b>
</div>

<!--
Owner: Lamar
Duration: 40 seconds

Imagine I tell you that our first model achieves
almost 92% accuracy.

Would you consider it a good model?

The dummy classifier simply predicts that nobody
will default.

Although it achieves almost 92% accuracy,
it identifies none of the applicants who
experience payment difficulties.

This is why accuracy alone is misleading.
-->
---

<!-- _class: evaluation-slide -->

# Beyond accuracy: How do we measure success?

<div class="evaluation-grid">
  <div class="evaluation-card">

  <div class="evaluation-title">ROC-AUC</div>

  <div class="evaluation-question">
      Can we rank risky applicants correctly?
    </div>

  How often does the model rank a defaulter
  as riskier than a non-defaulter?

  <div class="evaluation-scale">

  <span class="evaluation-number">0.50</span>
      Coin flip

  <br>

  <span class="evaluation-number">1.00</span>
       Perfect ranking

  </div>

  <div class="evaluation-note">
      Official Kaggle competition metric
  </div>

  </div>

  <div class="evaluation-card">

  <div class="evaluation-title">PR-AUC / AP</div>

  <div class="evaluation-question">
      Can we identify defaulters effectively?
  </div>

  Find as many defaulters as possible
    while limiting false alarms.

  <div class="evaluation-scale">

  <span class="evaluation-number">0.08</span>
       Random baseline

  <br>

  <span class="evaluation-number">1.00</span>
       Perfect performance

  </div>

  <div class="evaluation-note">
      Particularly useful for imbalanced data
    </div>

  </div>

</div>

<div class="business-metric">

  <div class="business-metric-title">
    From model performance to business value
  </div>

  If we review the riskiest <b>X% of applicants</b>, what percentage of all defaulters can we identify?

</div>

<!--
Owner: Lamar
Duration: 50 seconds

Since accuracy alone is misleading, we use two
alternative evaluation metrics.

ROC-AUC measures how well we rank applicants
according to their risk.

If we randomly select one defaulter and one
non-defaulter, how often does the model assign
a higher risk score to the defaulter?
Ties count as half a success.

A score of 0.5 corresponds to random ranking,
while 1 represents perfect ranking.

Our second metric is Average Precision, which
focuses on identifying defaulters while limiting
false alarms.

Its random baseline is the default rate,
which is approximately 0.08 in our dataset.

Therefore, a relatively low-looking score can
still represent a substantial improvement.

Finally, we translate these statistical metrics
into a practical business question:

If Home Credit reviews only the riskiest X percent
of applicants, how many of all potential defaulters
can it identify?
-->
---

# What information do we have?

<div style="display:grid; grid-template-columns:repeat(3,1fr); text-align:center; margin-bottom:30px;">

<div>
<div class="big" style="font-size:60px;">307,511</div>
Loan applications
</div>

<div>
<div class="big" style="font-size:60px;">122</div>
Main table columns
</div>

<div>
<div class="big" style="font-size:60px;">3</div>
Selected tables
</div>

</div>

<div style="background:#257de0; color:white; padding:18px; border-radius:10px; text-align:center;">

<b>application_train</b><br>

<span style="font-size:22px;">
Income · Employment · External credit scores · TARGET
</span><br>

<span style="font-size:18px;">
Milestone 1 — Baseline
</span>

</div>

<div style="text-align:center; font-size:22px; padding:10px; color:#777;">
↓ &nbsp; Join on SK_ID_CURR &nbsp; ↓
</div>

<div class="columns">

<div style="background:#edf4fc; padding:18px; border-radius:10px; text-align:center;">

**bureau**

<span class="small">
Credit history at other institutions
</span>

<br>

<span class="small">Milestone 2</span>

</div>

<div style="background:#edf4fc; padding:18px; border-radius:10px; text-align:center;">

**previous_application**

<span class="small">
Previous Home Credit applications
</span>

<br>

<span class="small">Milestone 2</span>

</div>

</div>



<!--
Owner: Lamar
Duration: 45 seconds

Our main dataset contains over 307,000 loan
applications and 122 columns, including financial
information, demographic characteristics and
external credit scores.

For our baseline, we focused on application-level
information.

In the second milestone, we extended the analysis
by incorporating credit history from other financial
institutions and previous Home Credit applications.

TARGET = 1 indicates payment difficulties.
TARGET = 0 indicates no recorded payment difficulties.

The detailed monthly history tables were left
outside the scope of this project.
-->

---

<!-- _class: cleaning-slide -->

# What we found while cleaning

<div class="cleaning-grid">

  <div class="cleaning-card">
    <div class="cleaning-label">Employment anomaly</div>
    <div class="cleaning-number">18%</div>
    365,243 days of employment — approximately 1,000 years.
    <br>
    Almost all were pensioners.
    <div class="cleaning-action">
      → Replaced with missing values and added an anomaly flag.
    </div>
  </div>

  <div class="cleaning-card">
    <div class="cleaning-label">Extreme income</div>
    <div class="cleaning-number">117 million</div>
    An unusually high reported income.
    <br>
    Possible reporting error.
    <div class="cleaning-action">
      → Retained for now because its validity is uncertain.
    </div>
  </div>

  <div class="cleaning-card">
    <div class="cleaning-label">Unexpected categories</div>
    <div class="cleaning-number">4 rows</div>
    Gender recorded as XNA.
    <div class="cleaning-action">
      → Treated as missing values.
    </div>
  </div>

  <div class="cleaning-card">
    <div class="cleaning-label">Missing information</div>
    <div class="cleaning-number">Up to 70%</div>
    Missing values in building-related variables.
    <div class="cleaning-action">
      → Not selected for the baseline model.
    </div>
  </div>

</div>

<!--
Owner: Lamar
Duration: 50 seconds

Before building our models, we investigated the
quality of the data.

One of the most interesting findings was that 18%
of applicants had an employment duration equivalent
to approximately 1,000 years.

Almost all of these applicants were pensioners,
suggesting that this value was a placeholder.

We also identified an extreme income value of
117 million, unexpected gender categories, and
substantial missing information in building-related
variables.

Rather than automatically removing problematic
observations, we investigated them and decided
how to handle each case.
-->
---

# Which features distinguish risky applicants?

<div class="center">

![h:500](images/features.png)

</div>


<!--
Owner: Lamar
Duration: 40 seconds

We investigated the distributions of several
potential predictors, separating applicants
with and without payment difficulties.

For all three external credit scores, applicants
with payment difficulties tend to have lower scores.

However, the distributions overlap, meaning that
credit scores alone cannot perfectly distinguish
between the two groups.

We also investigated the credit-to-income ratio
to assess whether the size of the loan relative
to income provides additional predictive information.

This motivated us to investigate the relationship
between external credit scores and default rates
in more detail.
-->

---

# Lower credit scores are associated with higher default risk

<div style="text-align:center;">

![h:380](images/image.png)

</div>

<div style="display:flex; align-items:center; justify-content:center; gap:30px; background:#edf4fc; padding:15px; border-radius:8px;">

<div class="big" style="font-size:65px;">~11×</div>

<div style="font-size:25px;">
Higher default rate in the lowest credit score
group than in the highest.
</div>

</div>

<!--
Owner: Lamar
Duration: 60 seconds

One of our strongest findings during exploratory
data analysis was the relationship between external
credit scores and payment difficulties.

We calculated the average available external credit
score for each applicant and divided the applicants
into ten approximately equally sized groups.

The lowest-scoring group has a default rate of
approximately 23%, compared with only 2% in the
highest-scoring group.

The dashed line represents the overall default
rate of 8.1%.

This strong relationship suggests that external
credit scores are valuable predictors of default risk.

Applicants without any available external credit
score are excluded from the decile analysis.
-->
---

# Baseline: how good is good?

![h:390](images/auc_comparison.png)



Our baseline to beat: **logistic regression, AUC 0.741**

<!--
Owner: ___
~1 min.
We started by evaluating several simple approaches.

The dummy classifier achieves an AUC of 0.5,
which corresponds to random ranking.

Interestingly, the loan-to-income ratio achieves
an AUC of only 0.498.

Although we might expect applicants with larger
loans relative to their income to be riskier,
this variable alone provides almost no ranking
ability in our validation dataset.

Reversing the direction would give an AUC of
0.502, which is still essentially random.

In contrast, the average external credit score
achieves an AUC of 0.716.

By combining multiple features using logistic
regression, we improve the AUC to 0.741.

This establishes our baseline for the next milestone.
-->

---

# Does logistic regression improve risk prediction?

<div class="center">

![h:500](images/ROC_curve.png)

</div>




<!--
Owner: ___
~1 min.
Here we compare the ROC curves of our two
best-performing baseline approaches.

The dashed diagonal represents random ranking.

Both approaches perform substantially better
than random ranking.

The orange curve represents logistic regression
and the blue curve represents the average
external credit score.

The logistic regression curve lies above the
external score curve across most thresholds.

This means that, for a given false positive rate,
logistic regression can generally identify
a larger proportion of actual defaulters.

However, the improvement is relatively modest,
which highlights the predictive strength of
the external credit scores.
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
