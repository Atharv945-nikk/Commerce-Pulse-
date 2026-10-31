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


Day 4 — Initial Exploratory Data Analysis (October 26, 2026)
Completed
- Loaded the cleaned dataset into the EDA notebook: 1,033,036 rows and 8 columns.
- Reviewed monthly recorded line value and created a monthly trend chart.
- Explored product, country, and customer patterns.
- Kept the cleaned dataset unchanged during EDA.
Preliminary findings
- Monthly recorded line value was highest in November 2010 (£1,416,697.20) and November 2011 (£1,456,145.80). December 2011 is partial; the dataset ends on December 9.
- In the provisional product view, Regency Cakestand 3 Tier had the highest net recorded line value (£314,045.02), followed by White Hanging Heart T-Light Holder (£248,159.10) and Party Bunting (£147,079.73).
- In the provisional country view, the United Kingdom had the most transaction lines (945,126) and the highest net recorded line value (approximately £16.16 million).
- In the provisional merchandise view, the top 10 identified customers represented 16.31% of customer-attributed net recorded line value.
- Two inspected cancellation pairs offset exactly: StockCode 23166 (£77,183.60 and −£77,183.60) and StockCode 23843 (£168,469.60 and −£168,469.60).



## Day 5 — EDA Validation (October 27, 2026)

### Completed
- Recalculated the monthly recorded line value ranking, including a check that excluded partial December 2011.
- Rechecked the top product ranking using signed quantities and values, excluding the known postage and adjustment stock codes.
- Checked two very large positive and negative quantity pairs to see how they netted.
- Recalculated country shares and the top 10 customers’ share among customers with an ID.

### Validated results
- **Monthly pattern:** November 2011 ranked first at **£1,456,145.80**, followed by November 2010 at **£1,416,697.20**. Excluding partial December 2011 did not change the top five months.
- **Product ranking:** Regency Cakestand 3 Tier (StockCode 22423) ranked first in the provisional merchandise view, with **£314,045.02** net recorded line value.
- **Reversal examples:** StockCodes **23166** and **23843** each had a large positive row and an equal negative row. Each pair netted to **zero quantity and £0 recorded line value**.
- **Country pattern:** The United Kingdom represented **85.37%** of net recorded line value in the provisional merchandise view.
- **Customer concentration:** The top 10 identifiable customers accounted for **16.31%** of identifiable-customer net recorded line value: **£2,668,893.11 of £16,363,133.78**.

### Interpretation and limitations
- “Recorded line value” means **Quantity × Price**. It is not confirmed revenue.
- Product, country, and customer comparisons excluded nine known postage or adjustment stock codes and retained negative rows so reversals could offset positive rows.
- About **24.37%** of UK transaction lines have no Customer ID. Customer results therefore describe identifiable records only.
- The monthly peaks are descriptive results; they do not prove sales growth or seasonality.

### Next
The initial EDA and its planned validation are complete. Keep these definitions and caveats with the findings when presenting the analysis.

process report 







9:59 PM






## Day 6 — SQL Setup (October 28, 2026)

### Completed
- Created 03_sql_and_business_analysis.ipynb in the notebooks folder.
- Loaded the cleaned dataset from data\online_retail_II_cleaned.csv.
- Created the SQLite database data\commercepulse.db and loaded the data into a table named transactions.
- Confirmed that the table contains 1,033,036 rows and nine columns.
- Checked the table schema and displayed a sample of the saved records.
- Added line_value, calculated as Quantity × Price. This is recorded line value, not confirmed revenue.
### Schema notes
- Invoice and stock codes are stored as text.
- Quantity and Customer ID are integers; missing Customer IDs remain NULL.
- Invoice dates are timestamps.
- Price and line value are real numbers.
### Next session
Write and run at least five SQL queries to answer business questions supported by the dataset. Save the queries in sql\business_questions.sql.


Day 7 — SQL Business Analysis (October 30, 2026)

Completed
- Ran five SQL queries against the SQLite transactions table.
- Saved the queries in sql\business_question.sql and saved the work in notebooks\03_sql_and_business_analysis.ipynb.
Query results
- Monthly values: November 2011 had the highest recorded line value: £1,456,145.80. December 2011 is partial because the dataset ends on December 9.
- Products: Regency Cakestand 3 Tier ranked first in the provisional merchandise view at £314,045.02 net recorded line value. Negative rows were retained; known postage and adjustment codes were excluded.
- Countries: The United Kingdom ranked first at £16,159,571.52 net recorded line value in the same provisional view.
- Customer invoice-code proxy: 4,255 of 5,881 customers with at least one non-C-prefixed invoice code had more than one such code (72.35%). This does not confirm repeat purchases.
- C-prefixed invoice lines: The United Kingdom had the most (16,291 of 948,321 lines; 1.72%). Higher shares in countries such as the USA and Japan came from much smaller row counts.

Interpretation notes
- line_value is quantity × price and is reported as recorded line value, not confirmed revenue.
- C-prefixed line share is not a confirmed cancellation rate; some negative-quantity rows have no C prefix.
- Invoice codes are not the same as completed purchases.

Next session
Create customer-level features for the next phase, including recency, frequency, and monetary value with clear definitions.
## Day 8 — Customer Features and Provisional RFM Scoring (October 31, 2026)

### Completed
- Built a customer-level feature table from the cleaned transaction data, using December 10, 2011 as the reference date (one day after the final invoice date).
- Calculated each customer’s last qualifying activity date and recency in days.
- Created a provisional frequency measure by counting non-C invoice codes, and a provisional monetary measure by summing positive recorded line values.
- Checked the feature table and assigned quintile scores from 1 to 5 for Recency, Frequency, and Monetary value. Higher scores represent more recent activity, greater invoice-code frequency, or higher positive recorded value.
- Scored 5,853 customers. Each R, F, and M score group contained approximately 1,170 customers.
- Saved the customer feature table to `data/processed/customer_features_provisional.csv` and the scored table to `data/processed/customer_rfm_scores_provisional.csv`.

### Notes and limitations
- Frequency is a proxy based on non-C invoice codes, not confirmed completed orders.
- Monetary value is the sum of positive recorded line values and does not net linked cancellation rows; it should not be described as final customer spend.
- Treat the RFM scores and any segments based on them as provisional until cancellation handling and validation are complete.
