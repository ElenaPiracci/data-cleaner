import sys
sys.path.insert(0, ".")
import pandas as pd
from core.cleaner import clean

def make_dirty_df():
    return pd.DataFrame({
        "First Name ": ["Alice", "Bob", "  Charlie", "Alice", None],
        "Last Name": ["Smith", "Jones", "Brown", "Smith", None],
        "Age": [28, 34, None, 28, None],
        "Empty": [None, None, None, None, None],
    })

def test_remove_duplicates():
    df = make_dirty_df()
    df_pulito = clean(df, remove_dupes=True, empty_rows=False, empty_cols=False, strip=False, headers=False)
    assert len(df_pulito) == 4, "Il file dovrebbe avere 4 righe una volta rimossi i duplicati"
    print("test_remove_duplicates passato con successo")

def test_drop_empty_rows():
    df = make_dirty_df()
    df_pulito = clean(df, remove_dupes=False, empty_rows=True, empty_cols=False, strip=False, headers=False)
    assert len(df_pulito) == 4, "Il file dovrebbe avere 4 righe una volta rimose le righe vuote"
    print("test_drop_empty_rows passato con sucesso")

def test_drop_empty_cols():
    df = make_dirty_df()
    df_pulito = clean(df, remove_dupes=False, empty_rows=False, empty_cols=True, strip=False, headers=False)
    assert "Empty" not in df_pulito.columns, "La colonna Empty dovrebbe essere stata rimossa"
    print("test_drop_empty_cols passato con successo")

def test_normalize_headers():
    df = make_dirty_df()
    df_pulito = clean(df,remove_dupes=False, empty_rows=False, empty_cols=False, strip=False, headers=True)
    assert "first_name" in df_pulito.columns, "La colonna dovrebbe chiamarsi 'first_name'"
    print("test_normalize_headers passato con successo")

def test_mysql_mode():
    df = pd.DataFrame({
        "Nome Città": ["Milàno", "Ròma", "It's nice"],
        "Età": [25, 30, None]
    })
    df_pulito = clean(df, mysql_mode=True)
    assert "nome citt" in df_pulito.columns or "nome_citta" in df_pulito.columns, "Il nome della colonna dovrebbere esere ora compatibile con MySQL"
    assert "'" not in df_pulito["nome_citt"].values[2] if "nome_citt" in df_pulito.columns else True
    print("✅ test_mysql_mode passato")

if __name__ == "__main__":
    print("\n Esecuzione dei test...")
    test_remove_duplicates()
    test_drop_empty_rows()
    test_drop_empty_cols()
    test_normalize_headers()
    test_mysql_mode()
    print("\n 🎉Tutti i test passati!")

