"""

tests/test_cleaner.py

"""

import sys
sys.path.insert(0, ".")
import pandas as pd
from core.cleaner import clean

def make_dirty_df() -> pd.DataFrame:
    return pd.DataFrame({
        "First Name ": ["Alice", "Bob", "  Charlie", "Alice", None],
        "Last Name": ["Smith", "Jones", "Brown", "Smith", None],
        "Age": [28, 34, None, 28, None],
        "Empty": [None, None, None, None, None],
    })

def test_remove_duplicates():
    df = make_dirty_df()
    df_clean = clean(df, remove_dupes=True, empty_rows=False, empty_cols=False, strip=False, headers=False)
    assert len(df_clean) == 4, "The dataframe should have 4 rows once duplicates are removed"
    print("test_remove_duplicates passed")

def test_drop_empty_rows():
    df = make_dirty_df()
    df_clean = clean(df, remove_dupes=False, empty_rows=True, empty_cols=False, strip=False, headers=False)
    assert len(df_clean) == 4, "The dataframe should have 4 rows once empty rows are removed"
    print("test_drop_empty_rows passed")

def test_drop_empty_cols():
    df = make_dirty_df()
    df_clean = clean(df, remove_dupes=False, empty_rows=False, empty_cols=True, strip=False, headers=False)
    assert "Empty" not in df_clean.columns, "The 'Empty' column should have been removed"
    print("test_drop_empty_cols passed")

def test_normalize_headers():
    df = make_dirty_df()
    df_clean = clean(df, remove_dupes=False, empty_rows=False, empty_cols=False, strip=False, headers=True)
    assert "first_name" in df_clean.columns, "The column should be named 'first_name'"
    print("test_normalize_headers passed")

def test_mysql_mode():
    df = pd.DataFrame({
        "City Nàmes": ["Milàno", "Ròma", "It's nice"],
        "Ages": [25, 30, None]
    })
    df_clean = clean(df, mysql_mode=True)
    assert "city_names" in df_clean.columns, "The column name should now be MySQL-compatible"
    assert "'" not in df_clean["city_names"].values[2], "Special chars should have been removed"
    print("test_mysql_mode passed")

def test_fill_missing():
    df = make_dirty_df()
    df_clean = clean(df, remove_dupes=False, empty_rows=False, empty_cols=False, strip=False, headers=False, missing_strategy="zero")
    assert df_clean["Age"].isna().sum() == 0, "Missing values in 'Age' should have been filled"
    assert 0 in df_clean["Age"].values, "With the 'zero' strategy missing values should become 0"
    print("test_fill_missing passed")

if __name__ == "__main__":
    print("\n Running tests...")
    test_remove_duplicates()
    test_drop_empty_rows()
    test_drop_empty_cols()
    test_normalize_headers()
    test_mysql_mode()
    test_fill_missing()
    print("\nAll tests passed!")
