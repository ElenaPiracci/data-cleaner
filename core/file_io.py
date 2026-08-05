# questo file gestisce il caricamento e il salvataggio dei file CSV ed Excel 

import pandas as pd
from pathlib import Path

# Lista dei formati di file supportati dal programma
SUPPORTED_EXTENSIONS = {".csv", ".xlsx", ".xls"}

def load_file(path: str):
    # Path() trasforma la stringa del percorso in un oggetto che ci permette
    # di estrarre informazioni come l'estensione del file 
    p = Path(path)

    # .suffix prende l'estensione del file (es. ".csv") e .lower() la mette in minuscolo
    # così ".CSV" e ".csv" vengono trattati allo stesso modo
    ext = p.suffix.lower()

    # Verifica che il file esista sul disco
    if not p.exists():
        raise FileNotFoundError(f"File non trovato: {path}")
    
    # Verifica che il formato del file sia tra queli supportati
    if ext not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Formato no supportato: '{ext}'")
    
    # Se è un CSV lo legge con Pandas
    if ext == ".csv":
        for enc in ("utf-8", "latin-1", "cp1252"):
            try:
                return pd.read_csv(path, on_bad_lines="skip", encoding=enc)
            except UnicodeDecodeError:
                continue
            raise ValueError("Impossibile leggere il file. Prova a salvarlo come UTF-8")
    

def save_file(df, path: str):
    p = Path(path)
    ext = p.suffix.lower()

# Salva il dataframe come CSV
# index=False significa che non salviamo la colonna con i numeri di riga 
# che Pandas aggiunge automaticamente
    if ext == ".csv":
        df.to_csv(path, index=False)
    # Salva il dataframe come Excel
    elif ext in (".xlsx", ".xls"):
        df.to_excel(path, index=False)
    else:
        raise ValueError(f"Formato di output non supportato: '{ext}'")
    
def build_output_path(input_path: str):
    p = Path(input_path)
    # Costruisce automaticamente il nome del file di output
    # aggiungendo "_cleaned" prima dell'estensione 
    # es. "dati.csv" diventa "dati_cleaned.csv" nella stessa cartella
    return str(p.parent / f"{p.stem}_cleaned{p.suffix}")