# PRCE-002 Snack Analysis (PySpark)

Compares the nutritional profiles of **McDonald's** and **Starbucks** menu items using **PySpark** to determine which brand offers healthier options overall.

## Project Structure

```text
PRCE-002_Snack_Analysis_Project/
├── data/
│   ├── menu.xlsx / menu.csv
│   ├── starbucks-menu-nutrition-food.xlsx / .csv
│   └── starbucks_drinkMenu_expanded.xlsx / .csv
├── reports/
│   ├── PRCE-002_Snack_Analysis_Report.pdf
│   └── PRCE-002_Challenges_Faced_Report.pdf
├── 01_convert_to_csv.py
├── 02_snack_analysis.py
├── PRCE-002_Snack_Analysis.ipynb
├── avg_calories_chart.png
├── requirements.txt
└── README.md
```

*(Note: `01_convert_to_csv.py` and `02_snack_analysis.py` are standalone script equivalents of the cells inside `PRCE-002_Snack_Analysis.ipynb`.)*

## Prerequisites

- Python 3.9+
- Java 11 or 17 (required by PySpark)

## Setup & Run in VS Code

1. Open the `PRCE-002_Snack_Analysis_Project` folder in VS Code.

2. Place these three original dataset files inside the `data/` folder:
   - `menu.xlsx`
   - `starbucks-menu-nutrition-food.xlsx`
   - `starbucks_drinkMenu_expanded.xlsx`
   *(Note: `starbucks-menu-nutrition-drinks.xlsx` is excluded because it is redundant and contains missing placeholder values.)*

3. Open a terminal in VS Code and set up your environment:

   ```bash
   # Create & activate virtual environment
   python3 -m venv .venv
   # macOS/Linux:
   source .venv/bin/activate
   # Windows:
   .venv\Scripts\activate

   # Install dependencies
   python3 -m pip install -r requirements.txt ipykernel
   ```

4. Run the analysis:

   **Option A — Jupyter Notebook (Recommended):**
   - Open `PRCE-002_Snack_Analysis.ipynb` in VS Code.
   - Select your `.venv` Python kernel in the top-right corner.
   - Click **Run All**.

   **Option B — Standalone Python Scripts:**
   ```bash
   # Step 1: Convert raw Excel files to CSV
   python3 01_convert_to_csv.py

   # Step 2: Run PySpark analysis and generate the chart
   python3 02_snack_analysis.py
   ```

## Outputs

- **Notebook / Terminal Output:** Brand comparison summary table and Top 10 healthiest items per dataset.
- **Chart:** `avg_calories_chart.png` (Average Calories Comparison: McDonald's vs. Starbucks).
- **Reports (`reports/`):**
  - `PRCE-002_Snack_Analysis_Report.pdf`
  - `PRCE-002_Challenges_Faced_Report.pdf`