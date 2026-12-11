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
  section.cover { background: linear-gradient(135deg, #2b86ea 0%, #1a5cb0 100%); color: white; justify-content: center; padding-left: 90px; }
  section.cover h1 { color: white; font-size: 56px; line-height: 1.15; margin-bottom: 0.4em; }
  section.cover h2 { color: #dbe9fb; font-size: 28px; font-weight: normal; }
  section.cover p { color: white; font-size: 24px; margin-top: 1.6em; padding-top: 0.8em; border-top: 2px solid rgba(255,255,255,0.45); display: inline-block; }
  .kpis { display: grid; grid-template-columns: 1fr 1fr; gap: 30px; margin-top: 30px; }
  .num { font-size: 64px; font-weight: bold; color: #257de0; line-height: 1; }
  .lbl { font-size: 20px; color: #444444; margin-top: 6px; }
  .sq { display: inline-block; width: 22px; height: 22px; border-radius: 5px; margin-right: 10px; vertical-align: -3px; }
  .legend p { margin: 0.35em 0; font-size: 26px; }
  .cards { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 26px; margin-top: 20px; }
  .card { background: #f2f7fd; border-top: 6px solid #257de0; border-radius: 8px; padding: 18px 22px; font-size: 23px; }
  .card ul { padding-left: 1.1em; margin: 0; }
  .card li { margin: 0.15em 0; }
  .card h3 { margin: 0 0 10px 0; font-size: 26px; color: #191919; }
  .final-takeaway { margin-top: 34px; font-size: 30px; }
  section.handover { background: linear-gradient(135deg, #2b86ea 0%, #1a5cb0 100%); color: white; justify-content: center; padding-left: 90px; }
  section.handover h1 { color: white; font-size: 52px; line-height: 1.2; margin: 0.2em 0 0.6em 0; }
  section.handover p { color: #dbe9fb; font-size: 26px; margin: 0.3em 0; }
  section.handover strong { color: white; }
  .part { font-size: 22px; letter-spacing: 3px; text-transform: uppercase; color: #dbe9fb; }

---

<!-- _class: cover -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Who will struggle to pay back their loan?

## Predicting credit default risk at application time

Lamar Chidiac & Giulia Sebastiani<br>11 December 2026 · neuefische

<!--
Owner: Lamar
Duration: ~20 sec.
Imagine you are a financial institution receiving
thousands of loan applications.

How can you identify which applicants are more likely
to experience repayment difficulties before granting
them a loan?

This is the question we investigated in our project.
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

<!-- _class: handover -->
<!-- _paginate: false -->

<div class="part">Part 2</div>

# Now we know who is risky.<br>What should the bank do?

So far: **who** might struggle to pay back
Next: a **better model**, and a **decision** the bank can use

<!--
Owner: Lamar → Giulia
~10 sec. Lamar: "So far we've seen who is risky. Giulia will now show how we made the model
better, and what the bank should actually do with it."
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
Owner: Giulia
~1 min. The history tables have many rows per client, so we summarised them to one row
per client (number of loans, share refused, unpaid debt...) and joined them on the client ID.
Each step helps: better model 0.741 → 0.758, credit history → 0.768.
Chart: clients refused often in the past default twice as often.
-->

---

# Final model vs. baseline

<div class="columns">
<div>

| model | AUC |
|---|---|
| logistic regression (baseline) | 0.741 |
| LightGBM, tuned | 0.756 |
| **final: + credit history** | **0.768** |

<div class="kpis">
<div><div class="num">35%</div><div class="lbl">of defaulters are in the riskiest 10% (baseline 32%)</div></div>
<div><div class="num">29%</div><div class="lbl">default rate in that group (average 8%)</div></div>
</div>

</div>
<div>

![w:560](images/capture_final.png)

</div>
</div>

<!--
Owner: Giulia
~1 min. Final model: LightGBM with Lamar's tuned settings, on the application form plus
the credit history. Each step adds a bit: 0.741 → 0.756 → 0.768.
Business view: sort applications by risk; the riskiest 10% contain 35% of all later
defaulters. In that group almost 1 in 3 defaults, vs. 1 in 12 on average.
Tuning itself didn't raise the AUC much; it mainly keeps the model from overfitting.
Better data (the credit history) gave the bigger jump.
-->

---

# What drives the risk score

![h:390](images/drivers.png)

The **external credit scores** matter most. From the credit history: getting **less than asked** before and **unpaid debt elsewhere** raise the risk.

<!--
Owner: Giulia
~45 sec. SHAP values: for each client, how much each feature pushed the score up or down.
Bar length = average push. Blue: higher value → safer. Orange: higher value → riskier.
If asked about "price of the goods" (safer) vs "loan amount" (riskier): at the same price,
a bigger loan means extra cash on top of the goods, and that's riskier.
This shows what the model relies on, not cause and effect.
-->

---

# The decision: who gets a closer look?

<div class="columns">
<div>

![w:400](images/decision_waffle.png)

</div>
<div class="legend">

Out of **100 applicants**, the bank checks the **12 riskiest** by hand:

<span class="sq" style="background:#f47230"></span>**3** defaulters caught

<span class="sq" style="background:#257de0"></span>**5** defaulters missed

<span class="sq" style="background:#9cc3ef"></span>**9** good clients checked

<div class="kpis">
<div><div class="num">40%</div><div class="lbl">of defaulters caught by checking 12%</div></div>
<div><div class="num">−19%</div><div class="lbl">total cost vs. checking nobody</div></div>
</div>

<span class="small">Assumption: a missed defaulter costs 5× a manual check.</span>

</div>
</div>

<!--
Owner: Giulia
~1.5 min. The model gives a risk score; the bank decides where to draw the line.
We don't know the real costs, so we assumed a missed defaulter costs 5 times as much as a
manual check. The cheapest line: check the riskiest 12%.
Each square is one applicant: orange = defaulters we catch, dark blue = defaulters we miss,
light blue = good clients we check for nothing.
Result: 40% of defaulters caught, total cost 19% lower than checking nobody.
If defaults cost more (10×), check more (~28%); if less (3×), check fewer (~5%).
-->

---

# Where the model fails

<div class="columns">
<div>

![w:520](images/missed_look_good.png)

</div>
<div>

- The defaulters we miss **look like good clients** on paper: almost the same external credit score
- Harder for **older clients**: aged 60+, only **15%** of defaulters caught (under 30: **52%**)
- That's a **limit of the data**, not of tuning

</div>
</div>

<!--
Owner: Giulia
~1 min. Error analysis at the 12% cut-off on the validation set.
The orange bar is the problem: missed defaulters have an average external score of 0.48,
almost the same as good clients (0.52). Caught defaulters are at 0.28.
So nothing in the application data warns us about them.
Older clients: their defaults are less predictable from this data (15% caught vs 52% for
under-30s). More data (e.g. payment history) would be the way to improve this.
-->

---

# Recommendation

<div class="cards">
<div class="card">

### 1. Check the riskiest 12%

Manual review catches about **40%** of defaulters at **19%** lower cost

</div>
<div class="card">

### 2. Check, don't reject

3 in 4 flagged clients still pay back: the model **supports** the decision, it doesn't make it

</div>
<div class="card">

### 3. Next steps

- Real cost figures from the bank
- Monthly payment history
- Combine models (LightGBM + CatBoost / XGBoost)
- Monitor the model over time

</div>
</div>

<div class="final-takeaway">

Checking **12%** of applications finds **40%** of the problem loans.

</div>

<!--
Owner: Giulia
~45 sec. Three things for the bank. End on the takeaway sentence.
On "combine models": top Kaggle solutions for this dataset averaged several model types
(LightGBM, CatBoost, XGBoost, a small neural network). It usually adds a little accuracy,
but makes the model harder to explain, so real costs and more data come first.
-->

---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Thank you! Questions?

github.com/zahi-glitch/home-credit-risk
