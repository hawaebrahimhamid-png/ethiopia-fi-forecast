import pandas as pd


def test_pandas_installed():
    df = pd.DataFrame({"value": [1, 2, 3]})
    
    assert len(df) == 3
