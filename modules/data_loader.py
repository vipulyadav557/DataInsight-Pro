from pathlib import Path
import pandas as pd

SUPPORTED = {".csv", ".xlsx", ".xls", ".json"}

def load_dataset(path):
    path = Path(path)
    if path.suffix.lower() not in SUPPORTED:
        raise ValueError("Supported formats: CSV, XLSX, XLS and JSON.")
    if path.suffix.lower() == ".csv":
        try:
            return pd.read_csv(path)
        except UnicodeDecodeError:
            return pd.read_csv(path, encoding="latin-1")
    if path.suffix.lower() in {".xlsx", ".xls"}:
        return pd.read_excel(path)
    return pd.read_json(path)
