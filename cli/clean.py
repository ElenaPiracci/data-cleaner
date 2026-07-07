# Questo file gestisce l'interfaccia da terminale (CLI)
# Permette di usare il programma scrivendo comandi nel terminale
# es. python3 cli/clean.py -- file dati.csv --fill-missing mean

import argparse
import sys
# Aggiunge la cartella principale al path così Python trova i moduli core 
sys.path.insert(0, ".")

from core.file_io import load_file, save_file, build_output_path
from core.cleaner import clean

# argparse è una libreria built-in di Python che gestisce gli argomenti 
# passati da terminale, tipo --file o --fill-missing
parser = argparse.ArgumentParser(
    description="Pulisce file CSV ed Excel"
)

# --file è obbligatorio (required=True), senza di esso il programma non parte
parser.add_argument("--file", required=True, help="Percorso del file da pulire")
# choiches limita i valori accentati solo a quelli nella lista
parser.add_argument("--fill-missing", choices=["mean", "median", "zero"], help="Strategia per i valori mancanti")
# action="store_true" significa che non ha un valore, basta scriverlo per attivarlo
# es. --no-dedup salta la rimozione dei duplicati
parser.add_argument("--no-dedup", action="store_true", help="Salta la rimozione dei duplicati")
# Attiva la modalità MySQL per pulire i file prima di importarli in MySQL
parser.add_argument("--mysql-mode", action="store_true", help="Pulizia ottimizzata per importazione in MySQL")

# parse_args() legge gli argomenti passati dal terminale e li salva in args
args = parser.parse_args()

print(f"\n Caricamento: {args.file}")
df = load_file(args.file)
print(f" {len(df)} righe x {len(df.columns)} colonne")

# Passa tutti gli argomenti alla funzione clean
# not args.no_dedup significa: se --no-dedup è stato scritto, remove_dupes=False
df_clean = clean(
    df,
    remove_dupes=not args.no_dedup,
    missing_strategy=args.fill_missing,
    mysql_mode=args.mysql_mode
)

# Costruisce automaticamente il percorso del file di output 
# es. "dati.csv" diventa "dati_cleaned.csv"
output = build_output_path(args.file)
save_file(df_clean, output)
print(f" File salvato in: {output}\n")