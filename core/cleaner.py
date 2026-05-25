import pandas as pd
import re

def remove_duplicates(df):
    before = len(df)
    df = df.drop_duplicates()
    removed = before - len(df)
    print(f" Duplicati rimossi: {removed}")
    return df

def drop_empy_rows(df):
    before = len(df)
    df = df.dropna(how="all")
    removed = before - len(df)
    print(f" Righe vuote rimosse: {removed}")
    return df

def drop_empty_cols(df):
    empty_cols = [col for col in df.columns if df[col].isna().all()]
    df = df.drop(columns = empty_cols)
    print(f" Colonne vuote rimosse: {empty_cols}")
    return df

def strip_whitespace(df):
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].map(lambda x: x .strip() if isinstance(x, str) else x)
        print(f" Spazi bianchi rimossi dalle colonne di testo")
        return df
    
def normalize_headers(df):
    new_cols = {}
    for col in df.columns:
        new_name = col.strip().lower()
        new_name = re.sub(r"[\s\-]+", "_", new_name)
        new_name = re.sub(r"[^\w]", "", new_name)
        new_cols[col] = new_name
    df.columns = [new_cols[col] for col in df.columns]
    print(f" Colonne rinominate: {new_cols}")
    return df

def fill_missing(df, strategy):
    numeric_cols = df.select_dtypes(include="number").columns

    if strategy == "mean":
        df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
    elif strategy == "median":
        df[numeric_cols] = df[numeric_cols].filla(df[numeric_cols].median())
    elif strategy == "zero":
        df[numeric_cols] = df[numeric_cols].fillna(0)
    
    print(f" Valori mancanti gestiti con strategia: {strategy}")
    return df

import unicodedata

def remove_accents(df):
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].map(lambda x:
                              unicodedata.normalize("NFKD", x)
                              .encode("ascii","ignore")
                              .decode("ascii") if isinstance(x, str) else x
                              )
    print(" Lettere accentate rimosse")
    return df    

def remove_special_chars(df):
    for col in df.select_dtypes(include = "object").columns:
        df[col] = df[col].map(lambda x:
                              re.sub(r"[\"\'\\]","", x) if isinstance(x, str) else x
                              )
    print(" Caratteri speciali rimossi")
    return df

def remove_newlines(df):
    for col in df.select_dtypes( include = "object").columns:
        df[col] = df[col].map(lambda x:
                              re.sub(r"[\n\r\t]", " ", x) if isinstance(x, str) else x
                              )
    print(" Newline e tabulazioni rimossi con successo")
    return df

def clean_column_for_mysql(df):
    new_cols = {}
    for col in df.columns:
        new_name = unicodedata.normalize("NFKD", str(col))
        new_name = new_name.encode("ascii", "ignore").decode("ascii")
        new_name = new_name.strip().lower()
        new_name = re.sub(r"[\s\-]+", "_", new_name)
        new_name = re.sub(r"[^\w]", "", new_name)
        new_cols[col] = new_name
    df.columns = [new_cols[col] for col in df.columns]
    print(f" Nomi colonne compatibili con MySQL: {new_cols}")
    return df

def clean(df, remove_dupes=True, empty_rows=True, empty_cols=True, strip=True, headers=True, missing_strategy=None, mysql_mode=False):
    print("\n Pulizia dei dati in corso...")

    if remove_dupes:
        df = remove_duplicates(df)
    if empty_rows:
        df = drop_empy_rows(df)
    if empty_cols:
        df = drop_empty_cols(df)
    if strip:
        df = strip_whitespace(df)
    if mysql_mode:
        df = remove_accents(df)
        df = remove_special_chars(df)
        df = remove_newlines(df)
        df = clean_column_for_mysql(df)
    elif headers:
        df = normalize_headers(df)
    if missing_strategy:
        df = fill_missing(df, missing_strategy)

    print("Pulizia completata!\n")
    return df


