import pandas as pd
import numpy as np

def dataset_summary(df):
    numeric = df.select_dtypes(include=np.number)
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing": int(df.isna().sum().sum()),
        "duplicates": int(df.duplicated().sum()),
        "numeric_columns": len(numeric.columns),
        "categorical_columns": len(df.columns) - len(numeric.columns),
    }

def descriptive_statistics(df):
    if df.empty:
        return pd.DataFrame()
    return df.describe(include="all").transpose()

def missing_summary(df):
    result = pd.DataFrame({"Missing": df.isna().sum(), "Missing %": (df.isna().mean() * 100).round(2)})
    return result.sort_values("Missing", ascending=False)

def correlation_matrix(df):
    numeric = df.select_dtypes(include=np.number)
    if numeric.shape[1] < 2:
        raise ValueError("At least two numeric columns are required for correlation.")
    return numeric.corr(numeric_only=True)
