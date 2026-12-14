# World Happiness Report — Exploratory Data Analysis

> **Status:** Framework complete and ready to run. This README documents the project's methodology and structure; the *findings* section will be filled in with real, evidence-based results after the notebook is run on the actual dataset (see **How to Run** below). Nothing in this document claims results that haven't actually been produced by the code.

> **Internship project** — completed as part of the **Virtual Internship at [Thiranex](https://www.thiranex.in/)**.  
> **Task 3 of 4 — Exploratory Data Analysis (EDA):** Analyze a dataset to uncover patterns and trends using statistical summaries and visualizations, identify correlations and key influencing factors, and present insights in a structured report.

## Project Overview

This project performs a systematic Exploratory Data Analysis on the World Happiness Report 2019 dataset — a global ranking of national happiness (self-reported life evaluation) alongside six factors commonly associated with wellbeing: GDP per capita, social support, healthy life expectancy, freedom to make life choices, generosity, and perceptions of corruption.

## Objective

- Understand the structure, quality, and distribution of the dataset
- Identify which factors are most strongly associated with national happiness scores
- Surface outlier countries and explain what makes them stand out
- Produce evidence-based, clearly-scoped findings — distinguishing strong findings from possible relationships worth further study, and stating the analysis's limitations explicitly

## Dataset Description

- **Source:** [World Happiness Report 2019](https://www.kaggle.com/datasets/unsdsn/world-happiness) (Sustainable Development Solutions Network, data from the Gallup World Poll)
- **Unit of observation:** one row per country (156 countries)
- **Target/outcome variable:** `Score` (happiness/life evaluation score, 0–10 scale)
- **Predictor features:** GDP per capita, Social support, Healthy life expectancy, Freedom to make life choices, Generosity, Perceptions of corruption

## Technologies Used

- Python 3
- pandas, NumPy — data manipulation
- Matplotlib, Seaborn — visualization
- SciPy — statistical tests
- scikit-learn — used only where it adds genuine analytical value (e.g. future predictive extensions)

## Project Structure

```text
world-happiness-report-analysis/
├── README.md
├── data/
│   └── README.md          # download instructions (raw CSV not committed)
├── notebooks/
│   └── EDA.ipynb           # full 16-section analysis notebook
├── src/
│   └── eda_utils.py        # reusable helper functions
├── visualizations/          # charts saved here when the notebook is run
├── requirements.txt
└── .gitignore
```

## Methodology

The notebook follows a structured 16-section flow: introduction and problem statement → dataset understanding → justified data cleaning → descriptive statistics → univariate analysis → bivariate/multivariate analysis → correlation analysis (explicitly separated from causation) → outlier analysis → key insights, tiered by evidence strength → conclusions, limitations, and future work.

Every cleaning decision, outlier judgment, and interpretive claim is documented in-notebook next to the code that produced it, rather than asserted separately.

## Major Findings

*To be completed after running the notebook on the real dataset.* The notebook's Section 13 ("Key Insights") is structured to hold: strong findings directly supported by the data, possible relationships that need further investigation, and stated limitations — filled in from actual output, not assumed in advance.

## Visualizations

The notebook generates and saves (to `visualizations/`):
- Histograms + KDE for each numeric feature and the target
- Box plots for outlier inspection
- Scatter plots of each feature against the happiness score
- Bar charts of the top 10 and bottom 10 happiest countries
- A correlation heatmap across all numeric variables

## How to Run

1. Clone this repository and `cd` into it.
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Download `2019.csv` from the [Kaggle dataset](https://www.kaggle.com/datasets/unsdsn/world-happiness) and place it at `data/2019.csv` (see `data/README.md`).
4. Launch Jupyter and run `notebooks/EDA.ipynb` top to bottom:
   ```bash
   jupyter notebook notebooks/EDA.ipynb
   ```

## Key Skills Demonstrated

- End-to-end EDA workflow design (structure, not just code)
- Justified, documented data cleaning (no blind drops or fills)
- Descriptive and inferential statistics interpretation
- Univariate, bivariate, and multivariate visualization design
- Correlation analysis with explicit correlation-vs-causation reasoning
- Outlier detection (IQR method) with case-by-case judgment
- Reusable, testable helper functions separated from notebook code
- Professional project structure and documentation suitable for a portfolio

## Future Improvements

- Merge multiple report years (2015–2023) for trend analysis over time
- Add regional grouping (available in earlier report years) for cross-region comparison
- Build a baseline regression model with train/test validation to quantify feature importance more rigorously
- Cluster countries by feature profile to identify happiness "archetypes"

## License / Attribution

Underlying data: Helliwell, J., Layard, R., & Sachs, J. (2019). *World Happiness Report 2019*. Sustainable Development Solutions Network. Data collected via the Gallup World Poll. This repository's code is available under the MIT License (add a `LICENSE` file if you'd like to formalize this).
