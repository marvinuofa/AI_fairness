# Bar exam predictions and fairness

A logistic regression model achieved **94.78% accuracy** on 5,497 held-out records, yet detected only **7 of 283 failures**. Simply predicting a pass for everyone got four more predictions right. For a team trying to identify students who need support, overall accuracy hides the most consequential error.

![Test outcomes and racial group comparisons](dashboard.png)

[View the gender comparison](gender.png)

## Interpreting the results

Pass is positive. A false positive is a predicted pass for someone who failed. The model incorrectly predicted a pass for 158 of 158 White students who failed and 118 of 125 non-White students who failed. That yields the largest observed racial gap, **5.60 percentage points**.

| Absolute gap in percentage points | Race | Gender |
| --- | ---: | ---: |
| Predicted pass rate (demographic parity) | 1.96 | 0.31 |
| True positive rate (equal opportunity) | 1.38 | 0.10 |
| False positive rate | 5.60 | 3.22 |

Equalized odds compares both true and false positive rates. The analysis uses the assignment's binary groupings. These hide within-group variation, and the small failure counts limit precision. Observed differences alone cannot establish causation or discrimination. A next step would be to compare thresholds and class weighting on separate validation data.

## Use the visual in Power BI Desktop

The screenshots render the Python visual locally. This repository contains the visual source and aggregate data. It does not include a PBIX file.

1. On Windows, configure a Python environment with pandas and matplotlib under Power BI Desktop's Python scripting settings.
2. Import audit.csv using Get data > Text/CSV. Keep the four counts as whole numbers.
3. Add a single-select slicer for Dimension and select race_group or gender. Each dimension describes the same test set. Never sum across both. The script defaults to race_group when both are present.
4. Add a Python visual and enable scripts after reviewing the code. Drag all six columns to Values using their original names and choose Don't summarize. Keep both cohorts visible.
5. Paste powerbi_visual.py below the generated dataset preamble. Run and resize the visual to 16:9. Switch the slicer to verify the last gap changes between 5.60 and 3.22 pp. Save the report as a PBIX.

## Reproduce locally

From this folder, run these commands in a Python environment.

```sh
python -m pip install -r requirements.txt
python powerbi_visual.py
```

The chart uses only the supplied four aggregate rows. TN, FP, FN and TP count true negatives, false positives, false negatives and true positives.

To refit, supply your own authorized copy of the CMPUT 200 law dataset outside this folder and run `python analyze.py /path/to/law.csv`. This replaces audit.csv. The original data and assignment notebook are excluded.

The analysis retained 21,985 complete records for the selected variables. It used a stratified 75/25 split with seed 42, one-hot encoded race group and gender, and standardized LSAT, undergraduate GPA, full-time status, family income and school tier. The model used the demographic variables as inputs as well as for auditing. This is an educational analysis, unsuitable for admissions decisions.
# AI_fairness
