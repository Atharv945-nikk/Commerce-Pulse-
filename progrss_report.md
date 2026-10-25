# CommercePulse Progress Report

## Day 1 — Project Setup and Dataset Preview

### Completed
- Set up the project folder at `E:\CommercePulse`.
- Created and selected the `myvenv` Python environment in VS Code.
- Added project packages to `requirements.txt` and installed them.
- Downloaded the Online Retail II dataset to the `data` folder.
- Connected the project folder to GitHub and configured `.gitignore`.
- Opened `data_cleaning.ipynb` and previewed the first five dataset rows.

### Initial observations
The preview includes invoice, product code, description, quantity, invoice date, price, customer ID, and country.

### Next session
Continue EDA by checking the workbook sheets, dataset size, column types, missing values, duplicates, and unusual values.   


## Day 2 — Data Audit (October 24, 2026)

### Completed
- Loaded both yearly sheets from Online Retail II and combined them for inspection.
- Checked the date range, missing values, exact duplicate rows, and unusual transaction values.
- Kept the original dataset unchanged; no rows have been removed or edited.

### Audit findings
- Dataset size: **1,067,371 rows and 8 columns**.
- Date range: **December 1, 2009 to December 9, 2011**; no blank or unparseable invoice dates.
- Missing values: **Customer ID — 243,007 (22.77%)**; **Description — 4,382 (0.41%)**; none in the other columns.
- Exact duplicate rows: **34,335 (3.22%)**. Counted for review; not removed.
- Quantity: **22,950 negative**, **0 zero**, and **1,044,421 positive** rows.
- Price: **6,202 zero** and **5 negative** rows.
- Quantity ranges from **−80,995 to 80,995**. Price ranges from **−53,594.36 to 38,970**.
- Most C-prefixed invoice rows have negative quantities (**19,493 of 19,494**), but **3,457 negative-quantity rows do not have a C prefix**.
- Examples of unusual records include “Adjust bad debt,” “Manual,” “Bank Charges,” “AMAZON FEE,” “lost,” and “damages.” These need context b    efore cleaning decisions are made.

### Next session
Begin data cleaning using the audit findings. Document each decision and preserve the raw dataset.



## Day 3 — Initial Data Cleaning (October 25, 2026)

### Completed
- Created `df_clean` as a separate copy of the full dataset.
- Removed 34,335 exact duplicate rows; 1,033,036 rows remain.
- Filled 2,974 missing descriptions using a single consistent description for the same StockCode; 1,301 descriptions remain missing.
- Converted InvoiceDate to datetime and identifier columns to suitable types.
- Kept rows with missing Customer IDs and unusual quantities or prices for later analysis.
- Saved the cleaned copy to `data/processed/online_retail_II_cleaned.csv.gz` (13.95 MB).

### Cleaning note
The original Excel dataset was not changed. This is an initial conservative cleaned version; any further filtering will depend on the EDA and documented analysis rules.a