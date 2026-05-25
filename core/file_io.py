import pandas as pd
from pathlib import Path

SUPPORTED_EXTENSIONS = {".csv", ".xlsx", ".xls"}

def load_file(path: str):
    p = Path(path)
    ext = p.suffix.lower()

    if not p.exists():
        raise FileNotFoundError(f"File non trovato: {path}")
    if ext not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Formato no supportato: '{ext}'")
    if ext == ".csv":
        return pd.read_csv(path)
    else:
        return pd.read_excel(path)
    

def save_file(df, path: str):
    p = Path(path)
    ext = p.suffix.lower()

    if ext == ".csv":
        df.to_csv(path, index=False)
    elif ext in (".xlsx", ".xls"):
        df.to_excel(path, index=False)
    else:
        raise ValueError(f"Formato di output non supportato: '{ext}'")
    
def build_output_path(input_path: str):
    p = Path(input_path)
    return str(p.parent / f"{p.stem}_cleaned{p.suffix}")