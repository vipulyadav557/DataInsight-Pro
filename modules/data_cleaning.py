import pandas as pd

def fill_missing(df, method, selected_columns=None):
    out = df.copy()
    cols = selected_columns or list(out.columns)
    for col in cols:
        if col not in out.columns:
            continue
        if method == "mean":
            if pd.api.types.is_numeric_dtype(out[col]):
                out[col] = out[col].fillna(out[col].mean())
        elif method == "median":
            if pd.api.types.is_numeric_dtype(out[col]):
                out[col] = out[col].fillna(out[col].median())
        elif method == "mode":
            modes = out[col].mode(dropna=True)
            if not modes.empty:
                out[col] = out[col].fillna(modes.iloc[0])
        elif method == "zero":
            out[col] = out[col].fillna(0)
        elif method == "drop":
            out = out.dropna(subset=[col])
        else:
            raise ValueError("Unknown missing-value method.")
    return out

def remove_duplicates(df):
    return df.drop_duplicates().reset_index(drop=True)

def drop_column(df, column):
    if column not in df.columns:
        raise ValueError("Column not found.")
    return df.drop(columns=[column])

def rename_column(df, old, new):
    if old not in df.columns or not new.strip():
        raise ValueError("Choose an existing column and enter a new name.")
    if new in df.columns and new != old:
        raise ValueError("A column with that name already exists.")
    return df.rename(columns={old: new})

def convert_column(df, column, dtype):
    out = df.copy()
    if column not in out.columns:
        raise ValueError("Column not found.")
    if dtype == "numeric":
        out[column] = pd.to_numeric(out[column], errors="coerce")
    elif dtype == "text":
        out[column] = out[column].astype("string")
    elif dtype == "datetime":
        out[column] = pd.to_datetime(out[column], errors="coerce")
    return out
