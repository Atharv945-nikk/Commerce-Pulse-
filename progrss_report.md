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

## Day 9 — Provisional RFM Customer Groups (November 14, 2026)

### Completed
- Loaded the saved provisional RFM score table and confirmed it contained 5,853 customers and 11 columns.
- Grouped customers using explicit rules based on Recency, Frequency, and Monetary scores: Champions, Loyal / frequent, Potential loyalists, At risk, Hibernating, and Other.
- Compared group sizes, average recency, average frequency proxy, average positive recorded value, and each group’s share of total positive recorded value.
- Saved the customer-level table with group labels to `data/processed/customer_rfm_segments_provisional.csv`.
- Saved the group summary to `data/processed/customer_rfm_segment_summary_provisional.csv`.

### Findings
- Hibernating was the largest group by customer count: 1,512 customers (25.83%), with average recency of about 457 days.
- Champions included 1,279 customers (21.85%) and had average recency of about 20 days.
- Champions accounted for £11,610,472.46, or 67.97% of the total positive recorded value in the provisional customer table.
- Loyal / frequent customers accounted for 10.77% of positive recorded value; At risk customers accounted for 9.34%.

### Notes and limitations
- Group labels describe score patterns and do not confirm loyalty, churn, or future behavior.
- Frequency is based on non-C invoice-code counts, not confirmed completed order counts.
- Monetary values sum positive recorded line values and do not net linked cancellation rows. They are not final net spend or confirmed revenue.
- The groups and value shares should be reviewed after cancellation handling and feature validation.

## Day 10 — Retention Model Feasibility (November 14, 2026)

### Completed
- Checked whether the transaction data supports a provisional 90-day recorded-inactivity outcome.
- Used the same purchase-like rule as the earlier customer features: identifiable customer, non-C invoice, positive quantity and price, and exclusion of known special stock codes.
- Confirmed the qualifying view covers December 1, 2009 to December 9, 2011, with 776,854 transaction lines, 5,853 identifiable customers, and 36,610 distinct invoice codes.
- Built 16 month-end customer snapshots with at least 180 days of prior history and a complete 90-day follow-up window, producing 66,741 customer snapshot rows.
- Defined the provisional label: 1 means no qualifying purchase-like activity was recorded in the 90 days after the snapshot; 0 means activity was recorded.
- Checked a chronological split: training contains 41,674 rows across 11 dates through March 31, 2011; testing contains 15,360 rows across June 30 to August 31, 2011. April 30 and May 31 were left out as a 90-day gap.

### Feasibility results and limitations
- The no-activity label share was 57.92% in training and 61.78% in testing, so the test period has a similar but somewhat higher share.
- The data supports an exploratory baseline, but only 16 snapshot dates are available, and customers may appear in multiple snapshots.
- The label measures recorded inactivity in this dataset, not permanent churn.
- Customer ID must not be used as a model feature. Model inputs must use information available on or before each snapshot date.

### Next session
Compare a simple majority-class baseline with an interpretable model using only snapshot-safe customer features, then evaluate performance on the later test period.

## Day 11 — Inactivity Baseline and Logistic Regression (November 14, 2026)

### Completed
- Used the Day 10 chronological split and modeled the provisional 90-day recorded-inactivity label (1 = no qualifying purchase-like activity in the following 90 days).
- Kept customer ID and snapshot date out of the model inputs. Used recency, invoice-code frequency proxy, and positive recorded value; log-transformed the frequency and value features and scaled the inputs for logistic regression.
- Compared a majority-class baseline with logistic regression on the later test snapshots.
- Reviewed logistic regression coefficients to understand the direction of feature associations.

### Test results
- Majority-class baseline: accuracy 0.618, inactivity precision 0.618, inactivity recall 1.000, inactivity F1 0.764, ROC-AUC 0.500.
- Logistic regression: accuracy 0.744, inactivity precision 0.774, inactivity recall 0.825, inactivity F1 0.799, ROC-AUC 0.802.
- Logistic regression correctly identified 7,833 of 9,489 test snapshots labeled with no activity. It missed 1,656 such snapshots and flagged 2,283 activity-observed snapshots as inactive.

### Coefficient interpretation and limitations
- Recency had a positive coefficient (0.464; odds ratio 1.590 per standard-deviation increase), associated with higher odds of the inactivity label.
- Frequency proxy had a negative coefficient (-0.549; odds ratio 0.577); positive recorded value also had a negative coefficient (-0.299; odds ratio 0.742). Higher values of these features were associated with lower odds of the inactivity label, holding the other inputs constant.
- Coefficients describe model associations, not causal effects or probability changes.
- Results are preliminary: the label is recorded inactivity rather than confirmed churn, only three snapshot dates are in the test period, and customers appear in multiple snapshots. Frequency and monetary inputs are proxies and cancellation rows have not been reconciled.

### Next session
Continue evaluating the model by reviewing performance across the test snapshots and checking its errors and limitations before deciding whether to retain it in the project.

## Day 12 — Model Evaluation and Error Review (November 15, 2026)

### Completed
- Evaluated logistic regression separately on each of the three test snapshot dates.
- Reviewed examples of false alerts (predicted inactivity, but activity was observed) and missed inactivity cases (no activity observed, but the model predicted activity).
- Recorded the performance pattern and limitations in `notebooks/05_retention_model.ipynb`.

### Test-period results by snapshot
- June 30, 2011: accuracy 0.761; ROC-AUC 0.816.
- July 31, 2011: accuracy 0.750; ROC-AUC 0.811.
- August 31, 2011: accuracy 0.721; ROC-AUC 0.791.
- Performance was fairly consistent across these dates, with the lowest metrics on the August snapshot.

### Error review and limitations
- Some false alerts were customers with long gaps since their last recorded activity who returned during the next 90 days. Long recency alone does not guarantee continued inactivity.
- Some missed inactivity cases had high historical frequency or value but no qualifying activity in the following 90 days. Strong history does not guarantee near-term activity.
- The same customer appears in multiple monthly snapshots, so snapshot rows are not independent or unique people.
- The outcome remains a recorded-inactivity proxy, not confirmed churn. Evaluation covers only three test dates, and cancellation handling has not been reconciled.

### Next session
Begin cancellation analysis with a clear definition of the numerator, denominator, and cancellation-associated value; avoid describing the estimated amount as confirmed lost revenue.

## Day 13 — Cancellation-Associated Analysis (November 15, 2026)

### Completed
- Audited invoice prefix and quantity-sign patterns in the cleaned SQLite transactions table.
- Defined cancellation-associated lines provisionally as C-prefixed invoice rows with negative quantities. The audit found 19,103 such lines; the single C-prefixed positive-quantity row and non-C negative-quantity rows were not treated as cancellation-associated under this definition.
- For merchandise comparisons, required positive prices and excluded 17 known postage, adjustment, fee, sample, commission, gift, or unclear stock codes. The source transaction table was not changed.
- Compared cancellation-associated absolute recorded line value with positive merchandise recorded value overall and by product code and country.
- Saved provisional outputs: `data/processed/cancellation_overall_summary_provisional.csv`, `data/processed/cancellation_product_summary_provisional.csv`, and `data/processed/cancellation_country_summary_provisional.csv`.

### Findings
- After the merchandise filters, the comparison contained 17,926 cancellation-associated lines with £716,808.03 absolute recorded value and 1,003,650 positive merchandise lines with £19,658,722.81 positive recorded value.
- Cancellation-associated value divided by positive merchandise recorded value was 3.65% under these filters. This is a descriptive value ratio, not a cancellation rate or confirmed lost revenue.
- Product codes 23843 (Paper Craft, Little Birdie) and 23166 (Medium Ceramic Top Storage Jar) ranked highest by associated value at £168,469.60 and £77,479.64 respectively. These include very large reversal records reviewed earlier and should be investigated in context.
- The United Kingdom had the largest associated amount (£632,343.90), alongside by far the largest transaction base. The USA had the highest displayed country value ratio (26.27%) on a much smaller base (£2,080.32 associated value versus £7,920.01 positive value across 404 positive lines). Spain's displayed ratio was 13.25%.

### Notes and limitations
- C-prefixed negative-quantity lines are a documented proxy based on observed invoice conventions. They have not been matched one-to-one to original purchases.
- Associated values are not proof of lost revenue. Ratios can be unusually high when positive comparison value is small or when large reversals occur.
- Special and unclear stock codes were excluded only from merchandise comparisons and remain in the source data for separate treatment.

### Next session
Begin the dashboard overview and product/country views using saved, verified analysis outputs and clearly displayed metric definitions.
