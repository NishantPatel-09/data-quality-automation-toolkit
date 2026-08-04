import pandas as pd
from exporter import export_clean_dataset,export_invalid_rows

def test_export_clean(tmp_path):
    df=pd.DataFrame({"A":[1]})
    p=export_clean_dataset(df,"clean.csv",output_dir=tmp_path)
    assert p.exists()

def test_export_invalid(tmp_path):
    df=pd.DataFrame({"A":[1]})
    p=export_invalid_rows(df,output_dir=tmp_path)
    assert p.exists()
