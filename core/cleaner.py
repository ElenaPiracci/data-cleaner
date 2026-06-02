"""

core/cleaner.py

Universal cleaner:

- UTILS -> structure fix
- CHAR HANDLING
- DB-CLEAN 
- MAIN CLEAN -> logical function
- HELPERS -> support function
    
"""

import pandas as pd
import re
import unicodedata
from functools import partial
from log import get_logger

logger = get_logger(__name__)

# =============== UTILS ===============

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    
    before = len(df)
    df = df.drop_duplicates()
    removed = before - len(df)
    
    logger.info(f" Duplicates removed: {removed}")
    return df

def drop_empty_rows(df: pd.DataFrame) -> pd.DataFrame:
    
    before = len(df)
    df = df.dropna(how="all")
    removed = before - len(df)
    
    logger.info(f" Empty rows removed: {removed}")
    return df

def drop_empty_cols(df: pd.DataFrame) -> pd.DataFrame:
    
    before = len(df.columns)
    df = df.dropna(axis=1, how="all")
    removed = before - len(df.columns)

    logger.info(f" Empty columns removed: {removed}")
    return df

def strip_whitespace(df: pd.DataFrame) -> pd.DataFrame:

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].apply(clean_string)

    logger.info(f" White spaces removed from text columns ")
    return df
    
def normalize_headers(df: pd.DataFrame) -> pd.DataFrame:
    
    new_cols = {}
    
    for col in df.columns:
        new_name = col.strip().lower()

        # Space & dashes -> underscore
        new_name = re.sub(r"[\s\-]+", "_", new_name)
        
        # Everything that isn't letters, numbers, and underscores -> removed
        new_name = re.sub(r"[^\w]", "", new_name)
        new_cols[col] = new_name
        
    df.columns = [new_cols[col] for col in df.columns]
    logger.info(f" Renamed columns: {new_cols}")
    return df

def fill_missing(df: pd.DataFrame, strategy: str) -> pd.DataFrame:
    """
    Fill missing value in numeric columns based on strategy 
    """
    
    numeric_cols = df.select_dtypes(include="number").columns
    
    strategies = {
        "mean" : df[numeric_cols].mean(),
        "median" : df[numeric_cols].median(),
        "zero" : 0
    }
    
    if strategy not in strategies:
        raise ValueError(f" Strategy {strategy} not valid ")
    
    df[numeric_cols] = df[numeric_cols].fillna(strategies[strategy])
    
    logger.info(f" Empty values managed with strategy: {strategy}")
    return df

# =============== CHAR HANDLING ===============

def remove_accents(df: pd.DataFrame) -> pd.DataFrame:
    
    df = apply_transformation(df, strip_accents)
    logger.info(" Accents removed ")  
    
    return df

def remove_special_chars(df: pd.DataFrame) -> pd.DataFrame:
    
    df = apply_transformation(df, remove_specials)
    logger.info(" Special chars removed ")  
    
    return df

def remove_newlines(df: pd.DataFrame) -> pd.DataFrame:
    
    df = apply_transformation(df, clean_whitespace_chars)
    logger.info(" Newlines & tab removed ")
    
    return df

# =============== DB-CLEAN ===============

def clean_column_for_mysql(df: pd.DataFrame) -> pd.DataFrame:
    
    new_cols = []
    seen = {}
    
    for col in df.columns:
        new_name = unicodedata.normalize("NFKD", str(col)).encode("ascii", "ignore").decode("ascii")
        new_name = new_name.strip().lower()
        new_name = re.sub(r"[\s\-]+", "_", new_name)
        new_name = re.sub(r"[^\w]", "", new_name)
        
        # Case: the name already exists -> adds a counter
        original_name = new_name
        count = 1
        while new_name in seen:
            new_name = f"{original_name}_{count}"
            count += 1
            
        seen[new_name] = True
        new_cols.append(new_name)
         
    df.columns = new_cols
    logger.info(f" MySQL-compatible column names: {new_cols}")
    
    return df

# =============== MAIN CLEAN ===============

def clean(df: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """
    Modular cleaning pipeline.
    e.g.: clean(df, remove_dupes=True, missing_strategy="mean")
    """
    
    # pipeline configurations
    pipeline = []
    
    if kwargs.get("remove_dupes", True):    pipeline.append(remove_duplicates)
    if kwargs.get("empty_rows", True):      pipeline.append(drop_empty_rows)
    if kwargs.get("empty_cols", True):      pipeline.append(drop_empty_cols)
    if kwargs.get("strip", True):           pipeline.append(strip_whitespace)

    # Logical management
    if kwargs.get("mysql_mode", False):
        pipeline.extend([remove_accents, remove_special_chars, remove_newlines, clean_column_for_mysql])
    elif kwargs.get("headers", True):
        pipeline.append(normalize_headers)
        
    if kwargs.get("missing_strategy"):
        strategy = kwargs.get("missing_strategy")
        pipeline.append(partial(fill_missing, strategy=strategy))

    # executes
    logger.info(" Starting the cleanup pipeline... ")
    for step in pipeline:
        df = step(df)
        
    logger.info(" Cleaning completed successfully ")
    return df

# =============== HELPERS ===============

def clean_string(value: str) -> str:
    """
    Helper function to clean single cell
    """
    if isinstance(value, str):
        return value.strip()
    return value

def strip_accents(text: str) -> str:
    
    normalized = unicodedata.normalize("NFKD", text)
    return normalized.encode("ascii", "ignore").decode("ascii")

def remove_specials(text: str) -> str:
    """
    Removes quotation marks & backslashes
    """
    return re.sub(r"[\"'\\]", "", text)

def clean_whitespace_chars(text: str) -> str:
    
    return re.sub(r"[\n\r\t]", " ", text)

def apply_transformation(df: pd.DataFrame, func: callable) -> pd.DataFrame:
    """
    higher-order function that applies a transform to object columns
    """
    df = df.copy()
    str_cols = df.select_dtypes(include="object").columns
    
    for col in str_cols:
        
        df[col] = df[col].astype(str).apply(func)
    
    return df

