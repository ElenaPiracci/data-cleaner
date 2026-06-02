"""

cli/clean.py

    
"""

import sys
from pathlib import Path

sys.path.insert(0, ".")

from config import parser
from core.file_io import load_file, save_file, build_output_path
from core.cleaner import clean
from log import get_logger

logger = get_logger(__name__)

def main():

    # Arguments entry
    parser.add_argument("--file", required=True, help="Path of the file to clean")
    parser.add_argument("--fill-missing", choices=["mean", "median", "zero"], help="Missing Values Strategy")
    parser.add_argument("--no-dedup", action="store_true", help="Skip duplicate removal")
    parser.add_argument("--mysql-mode", action="store_true", help="Optimized cleanup for MySQL import")

    args = parser.parse_args()

    try:
        
        logger.info(f"\n Loading: {args.file}")
        df = load_file(args.file)
        
        logger.info(f" {len(df)} rows x {len(df.columns)} columns")

        df_clean = clean(
            df,
            remove_dupes=not args.no_dedup,
            missing_strategy=args.fill_missing,
            mysql_mode=args.mysql_mode
        )

        output = build_output_path(args.file)
        save_file(df_clean, output)
        logger.info(f" File saved in: {output}\n")
        
    except Exception as e:
        logger.error(f" Critical error while running: {e} ")
        sys.exit(1)

if __name__ == "__main__":
    main()
    