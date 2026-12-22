import pandas as pd
from modules.data_cleaning import remove_duplicates, fill_missing, rename_column

def test_cleaning():
    df = pd.DataFrame({"a":[1,1,None]})
    assert len(remove_duplicates(df)) == 2
    assert fill_missing(df,"zero")["a"].isna().sum() == 0
    assert "value" in rename_column(df,"a","value").columns
