import pandas as pd
from modules.data_analysis import dataset_summary, missing_summary, correlation_matrix

def test_summary():
    df = pd.DataFrame({"a":[1,2,None,2], "b":[2,4,6,4]})
    s = dataset_summary(df)
    assert s["rows"] == 4 and s["columns"] == 2 and s["missing"] == 1 and s["duplicates"] == 1

def test_missing_summary():
    df = pd.DataFrame({"a":[1,None], "b":[2,3]})
    assert missing_summary(df).loc["a","Missing"] == 1

def test_corr():
    df = pd.DataFrame({"a":[1,2,3], "b":[2,4,6]})
    assert correlation_matrix(df).loc["a","b"] > .99
