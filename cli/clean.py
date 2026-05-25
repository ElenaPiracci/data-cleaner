import argparse
import sys
sys.path.insert(0, ".")

from core.file_io import load_file, save_file, build_output_path
from core.cleaner import clean

parser = argparse.ArgumentParser(
    description="Pulisce file CSV ed Excel"
)

parser.add_argument("--file", required=True, help="Percorso del file da pulire")
parser.add_argument("--fill-missing", choices=["mean", "median", "zero"], help="Strategia per i valori mancanti")
parser.add_argument("--no-dedup", action="store_true", help="Salta la rimozione dei duplicati")
parser.add_argument("--mysql-mode", action="store_true", help="Pulizia ottimizzata per importazione in MySQL")

args = parser.parse_args()

print(f"\n Caricamento: {args.file}")
df = load_file(args.file)
print(f" {len(df)} righe x {len(df.columns)} colonne")

df_clean = clean(
    df,
    remove_dupes=not args.no_dedup,
    missing_strategy=args.fill_missing,
    mysql_mode=args.mysql_mode
)

output = build_output_path(args.file)
save_file(df_clean, output)
print(f" File salvato in: {output}\n")