import pandas as pd
from pathlib import Path

# Locate the project and Dataset folder
project_path = Path(__file__).resolve().parent.parent
dataset_path = project_path / "Dataset"

# Convert both Excel files into CSV files
for filename in ["matches", "deliveries"]:

    excel_file = dataset_path / f"{filename}.xlsx"
    csv_file = dataset_path / f"{filename}.csv"

    print(f"Converting {filename}.xlsx...")

    df = pd.read_excel(excel_file, engine="openpyxl")
    df.to_csv(csv_file, index=False)

    print(f"Successfully created {filename}.csv")
    print(f"Total rows: {len(df)}")
    print("-" * 40)

print("All conversions completed!")