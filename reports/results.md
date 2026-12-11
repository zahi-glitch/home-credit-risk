# Results

307,511 applicants, 8.1% defaults. Validation set: 61,503 applicants.

## Models (validation set)

```
                                        roc_auc  pr_auc
rule: external scores                     0.716   0.192
logistic regression (baseline)            0.741   0.226
LightGBM, application only                0.758   0.246
LightGBM + credit history                 0.769   0.261
final: tuned LightGBM + credit history    0.768   0.262
```

Final model train AUC 0.807 (gap 0.039).

## Business view: riskiest X% -> share of all defaulters caught (%)

```
     logistic regression (baseline)  final: tuned LightGBM + credit history
5%                             19.0                                    22.0
10%                            32.0                                    35.0
20%                            49.0                                    54.0
30%                            62.0                                    67.0
```

Default rate in the riskiest 10%: 28.6% (average 8.1%).

## Cut-off (cost of a missed defaulter vs. a manual check)

```
            share_checked_%  defaulters_caught_%  default_rate_in_checked_%  cost_saving_%  threshold
cost ratio                                                                                           
3                     4.793               21.490                     36.194          8.862      0.259
5                    11.983               40.242                     27.110         18.602      0.164
10                   28.351               65.418                     18.627         36.840      0.089
```

At 5x: {'defaulters_caught': 1998, 'defaulters_missed': 2967, 'good_checked': 5372, 'good_passed': 51166}

## Error analysis at the cut-off

Average external credit score:

```
                   average external credit score
good clients                               0.520
missed defaulters                          0.480
caught defaulters                          0.275
```

### AGE_GROUP

```
       applicants  default_rate_%  caught_%  checked_%    auc
<30        8866.0          11.302    52.295     22.479  0.746
30-39     16490.0           9.576    46.865     15.979  0.776
40-49     15282.0           7.571    37.165     10.679  0.767
50-59     13610.0           6.370    28.720      6.605  0.753
60+        7255.0           4.962    15.278      2.908  0.716
```

### NAME_INCOME_TYPE

```
                      applicants  default_rate_%  caught_%  checked_%    auc
Commercial associate     14344.0           7.055    36.067     10.583  0.763
Pensioner                11228.0           5.495    19.611      3.910  0.730
State servant             4185.0           5.376    31.111      6.691  0.781
Working                  31731.0           9.789    46.330     16.164  0.765
```

### NAME_CONTRACT_TYPE

```
                 applicants  default_rate_%  caught_%  checked_%    auc
Cash loans          55672.0           8.351    41.837     12.737  0.768
Revolving loans      5831.0           5.419    16.772      4.785  0.758
```

### NAME_EDUCATION_TYPE

```
                               applicants  default_rate_%  caught_%  checked_%    auc
Higher education                  15061.0           5.199    25.287      5.239  0.764
Incomplete higher                  1988.0           7.897    35.669     12.123  0.752
Lower secondary                     791.0          10.367    52.439     17.952  0.756
Secondary / secondary special     43623.0           9.037    43.151     14.197  0.763
```

### CREDIT_HISTORY

```
                   applicants  default_rate_%  caught_%  checked_%    auc
has bureau record     52727.0           7.728    39.018     11.146  0.771
no bureau record       8776.0          10.141    45.843     17.012  0.743
```

## What drives the score (SHAP)

```
           feature                       plain  mean_abs_shap        direction
      EXT_SOURCE_2     external credit score 2          0.312   higher → safer
      EXT_SOURCE_3     external credit score 3          0.300   higher → safer
      EXT_SOURCE_1     external credit score 1          0.163   higher → safer
   AMT_GOODS_PRICE          price of the goods          0.141   higher → safer
 PREV_GOT_VS_ASKED  got less than asked before          0.105 higher → riskier
        AMT_CREDIT                 loan amount          0.098 higher → riskier
     DAYS_EMPLOYED        years in current job          0.097   higher → safer
    BUR_DEBT_RATIO unpaid share of other loans          0.096 higher → riskier
 ORGANIZATION_TYPE               employer type          0.089              NaN
PREV_REFUSED_SHARE      share of past refusals          0.071 higher → riskier
```

## Calibration

```
        predicted_pct  actual_pct
decile                           
1                 1.4         1.1
2                 2.2         2.1
3                 2.9         2.5
4                 3.6         3.0
5                 4.5         4.7
6                 5.7         6.1
7                 7.4         7.1
8                 9.9        10.7
9                14.5        14.8
10               28.4        28.6
```
