
import pandas as pd
from pathlib import Path

# Project directory
project_path = Path(__file__).resolve().parent.parent

# Input and output folders
dataset_path = project_path / "Dataset"

files = ["matches", "deliveries"]

for filename in files:

    excel_file = dataset_path / f"{filename}.xlsx"
    csv_file = dataset_path / f"{filename}.csv"

    print(f"Converting {filename}...")

    df = pd.read_excel(excel_file, engine="openpyxl")

    df.to_csv(csv_file, index=False)

    print(f"Completed: {csv_file.name}")
    print(f"Rows: {len(df)}")
    print("-" * 40)

print("All conversions completed!")
