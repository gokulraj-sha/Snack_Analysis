import pandas as pd
from pathlib import Path

data_dir = Path("data")

excel_files = [
    "menu.xlsx",
    "starbucks_drinkMenu_expanded.xlsx",
    "starbucks-menu-nutrition-food.xlsx",
]

for file in excel_files:
    excel_path = data_dir / file
    if excel_path.exists():
        df = pd.read_excel(excel_path)
        csv_file = data_dir / f"{excel_path.stem}.csv"
        df.to_csv(csv_file, index=False)
        print(f"Converted: {file} → {csv_file.name}")
    else:
        print(f"Skipped (not found): {file}")