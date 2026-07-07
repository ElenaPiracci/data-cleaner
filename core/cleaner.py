# Questo file contiene tutta la logica di pulizia dei dati
# Ogni funzione si occupa di un tipo specifico di pulizia 

import pandas as pd
import re

def remove_duplicates(df):
    # Conta le righe prima della pulizia
    before = len(df)
    # drop_duplicates() rimuove le righe identiche mantenendo la prima occorrenza
    df = df.drop_duplicates()
    # Calcola quante righe sono state rimosse
    removed = before - len(df)
    print(f" Duplicati rimossi: {removed}")
    return df

def drop_empy_rows(df):
    before = len(df)
    # dropna(how="all") elimina solo le righe vuote dove TUTTI i valori sono vuoti
    # se manca solo una valore in una riga, la riga viene tenuta
    df = df.dropna(how="all")
    removed = before - len(df)
    print(f" Righe vuote rimosse: {removed}")
    return df

def drop_empty_cols(df):
    # Crea una lista delle colonne dove TUTTI i valori sono vuoti (NaN)
    # isna() restituisce True per ogni valore vuoto, .all() verifica che siano tutti vuoti
    empty_cols = [col for col in df.columns if df[col].isna().all()]
    df = df.drop(columns = empty_cols)
    print(f" Colonne vuote rimosse: {empty_cols}")
    return df

def strip_whitespace(df):
    # select_dytypes(include="object") seleziona solo le colonne di testo
    # così non tocchiamo numeri o date
    for col in df.select_dtypes(include="object").columns:
        # map() applica una funzione a ogni cella della colonna 
        # lambda applica .strip() solo se la cella contiene una stringa
        # .strip() rimuove gli spazi all'inizio e alla fine del testo
        df[col] = df[col].map(lambda x: x .strip() if isinstance(x, str) else x)
        print(f" Spazi bianchi rimossi dalle colonne di testo")
        return df
    
def normalize_headers(df):
    new_cols = {}
    for col in df.columns:
        # .strip() rimuove spazi, .lower() mette tutto in minuscolo
        new_name = col.strip().lower()
        # re.sub sostituisce spazi e trattini con underscore _
        # es. "First Name" diventa "first_name"
        new_name = re.sub(r"[\s\-]+", "_", new_name)
        # Rimuove tutti i caratteri speciali come $, (, ), @
        new_name = re.sub(r"[^\w]", "", new_name)
        new_cols[col] = new_name
    df.columns = [new_cols[col] for col in df.columns]
    print(f" Colonne rinominate: {new_cols}")
    return df

def fill_missing(df, strategy):
    # Seleziona solo le colonne numeriche 
    # non ha senso calcolare la media di una colonna di testo
    numeric_cols = df.select_dtypes(include="number").columns

    if strategy == "mean":
        # Sostituisce i valori vuoti con la media di ogni colonna 
        df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
    elif strategy == "median":
        # Sostituisce i valori vuoti con la mediana di ogni colonna 
        df[numeric_cols] = df[numeric_cols].filla(df[numeric_cols].median())
    elif strategy == "zero":
        # Sostituisce i valori vuoti con 0 
        df[numeric_cols] = df[numeric_cols].fillna(0)
    
    print(f" Valori mancanti gestiti con strategia: {strategy}")
    return df

import unicodedata

def remove_accents(df):
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].map(lambda x:
        # normalize("NFKD") scompone i caratteri accentati nella lettera base + accento separato
        # encode("ascii", "ignore") butta via la parte dell'accento
        # decode("ascii") riconverte in stringa normale
        # es. "à" diventa "a", "è" diventa "e"                      
                              unicodedata.normalize("NFKD", x)
                              .encode("ascii","ignore")
                              .decode("ascii") if isinstance(x, str) else x
                              )
    print(" Lettere accentate rimosse")
    return df    

def remove_special_chars(df):
    for col in df.select_dtypes(include = "object").columns:
        df[col] = df[col].map(lambda x:
        # Rimuove apostrofi ', virgolette " e backslash \"
        # sono i tre caratteri che più frequentemente rompono le query SQL                      
                              re.sub(r"[\"\'\\]","", x) if isinstance(x, str) else x
                              )
    print(" Caratteri speciali rimossi")
    return df

def remove_newlines(df):
    for col in df.select_dtypes( include = "object").columns:
        df[col] = df[col].map(lambda x:
        # \n è il newline, \r è il ritorno a capo tipico di Windows
        # \t è la tabulazione
        # li sostituiamo con uno spazio cos' il testo rimane leggibile                      
                              re.sub(r"[\n\r\t]", " ", x) if isinstance(x, str) else x
                              )
    print(" Newline e tabulazioni rimossi con successo")
    return df

def clean_column_for_mysql(df):
    new_cols = {}
    for col in df.columns:
        # Rimuove prima gli accenti dai nomi delle colonne
        new_name = unicodedata.normalize("NFKD", str(col))
        new_name = new_name.encode("ascii", "ignore").decode("ascii")
        # Poi applica la stessa pulizia di normalize_headers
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
        # Se mysql_mode è True esegue tutte le pulizie specifiche per MySQL
        # altrimenti esegue solo la normalizzazione base dei nomi delle colonne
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


