"""

sample_data/creates_sample.py

Generates a small dirty CSV file used to try out the cleaner.

"""

import pandas as pd
from pathlib import Path

OUTPUT_PATH = Path(__file__).parent / "sample_dirty.csv"

data = {
    "First Name ": ["Alicè", "Bòb", "  Charlié", "Alicè", None],
    "Last Name": ["Smith", "Jonès", "Brøwn", "Smith", None],
    "Age": [28, 34, None, 28, None],
    "Empty Col": [None, None, None, None, None],
}

def main():
    df = pd.DataFrame(data)
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Sample file created: {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
