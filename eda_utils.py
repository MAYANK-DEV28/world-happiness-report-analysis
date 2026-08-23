"""
Reusable helper functions for the World Happiness Report EDA project.
Kept separate from the notebook so logic can be unit-tested and reused
(e.g. in future-analysis scripts) without copy-pasting cells.
"""

import pandas as pd


def missing_value_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Return count and percentage of missing values per column."""
    missing = df.isnull().sum()
    pct = (missing / len(df) * 100).round(2)
    summary = pd.DataFrame({"missing_count": missing, "missing_pct": pct})
    return summary[summary["missing_count"] > 0]


def iqr_outliers(series: pd.Series) -> pd.Series:
    """Return the subset of a numeric Series that falls outside 1.5*IQR bounds."""
    q1, q3 = series.quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    return series[(series < lower) | (series > upper)]


def top_bottom_n(df: pd.DataFrame, rank_col: str, name_col: str, value_col: str, n: int = 10):
    """Return (top_n, bottom_n) DataFrames sorted by rank_col."""
    top_n = df.nsmallest(n, rank_col)[[name_col, value_col]]
    bottom_n = df.nlargest(n, rank_col)[[name_col, value_col]]
    return top_n, bottom_n


def correlation_ranking(df: pd.DataFrame, target_col: str, feature_cols: list) -> pd.Series:
    """Return features ranked by absolute Pearson correlation with the target."""
    corr = df[[target_col] + feature_cols].corr()[target_col].drop(target_col)
    return corr.reindex(corr.abs().sort_values(ascending=False).index)
