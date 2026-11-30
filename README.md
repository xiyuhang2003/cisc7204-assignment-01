# CISC7204 Assignment 01 · Regression in Python

**Xi Yuhang · Data Science and Data Visualization**

This portfolio entry covers the two Module 06 projects. The housing analysis
uses property characteristics to estimate sale price. The insurance analysis
compares how smoking status and other recorded predictors relate to medical
insurance charges.

- [Executed Jupyter notebook](regression-results.ipynb) — inspect the data
  preparation, fitted models, tables, plots, and evaluation splits.
- [Housing results figure](figures/housing-holdout.png) ·
  [Insurance charges figure](figures/insurance-charges.png)

| Project | Model comparison | Evaluation | R² |
|---|---|---|---|
| Housing | Living area only → eleven predictors | Fit on all rows | 0.4929 → 0.6577 |
| Housing | Linear ridge → second-order ridge | Same 15% hold-out | 0.6479 → 0.7003 |
| Insurance | Smoking status only → six predictors | Fit on all rows | 0.6222 → 0.7504 |
| Insurance | Ridge with six predictors | 20% hold-out | 0.6761 |

![Held-out housing model scores](figures/housing-holdout.png)

The fit-on-all-rows scores describe the observed data. The two hold-outs check
prediction on withheld rows from the same datasets. The original exercises
fill missing values before splitting, and the insurance model treats
numeric category codes as predictors. Both choices limit what the reported
scores say about generalization. The figures are descriptive.

## Reproduce the notebook

Use Python 3.12 and start from the repository root.

```sh
python -m pip install -r requirements.txt
python fetch_data.py
jupyter lab regression-results.ipynb
```

Run all notebook cells in order. The download script retrieves the
[housing dataset](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/FinalModule_Coursera/data/kc_house_data_NaN.csv)
and [insurance dataset](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-Coursera/medical_insurance_dataset.csv)
from IBM Skills Network. The notebook is a portfolio reproduction of selected
coursework, prepared and verified with Codex assistance. The original
assignment documents and supporting submissions are in UMMoodle.

[Back to my data science portfolio](https://xiyuhang2003.github.io/data-science-portfolio/)
