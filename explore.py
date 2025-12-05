import pandas as pd
import os

data_folder = "data"

print("Scanning data folder...\n")
for file in sorted(os.listdir(data_folder)):
    if file.endswith(".csv"):
        path = os.path.join(data_folder, file)
        df = pd.read_csv(path, nrows=5)
        rows = len(pd.read_csv(path, usecols=[0]))  # fast row count
        print(f"{file:<35} → {rows:,} rows × {len(df.columns)} cols")
        print("   Columns:", list(df.columns)[:10], "..." if len(df.columns) > 10 else "")
        print()