# Import tools for the dashboard, saved CSVs, and SQLite database.
import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st


# Find the project folder from this app.py file's location.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FOLDER = PROJECT_ROOT / "data"
PROCESSED_FOLDER = DATA_FOLDER / "processed"
DATABASE_PATH = DATA_FOLDER / "commercepulse.db"

# Point to the cancellation summaries created during Day 13.
OVERALL_PATH = (
    PROCESSED_FOLDER / "cancellation_overall_summary_provisional.csv"
)
PRODUCT_PATH = (
    PROCESSED_FOLDER / "cancellation_product_summary_provisional.csv"
)
COUNTRY_PATH = (
    PROCESSED_FOLDER / "cancellation_country_summary_provisional.csv"
)

# Set the dashboard page title and use a wide layout.
st.set_page_config(
    page_title="CommercePulse",
    page_icon="📊",
    layout="wide"
)


# Check that all required project files are available.
required_paths = [
    DATABASE_PATH,
    OVERALL_PATH,
    PRODUCT_PATH,
    COUNTRY_PATH
]
missing_paths = [path for path in required_paths if not path.is_file()]

# Stop with a helpful message if any input file is missing.
if missing_paths:
    st.error("These required project files were not found:")
    for path in missing_paths:
        st.write(str(path))
    st.stop()


# Load headline transaction measures from SQLite and cache the result.
@st.cache_data
def load_database_summary(database_path):
    # Open the database and calculate summary measures from transactions.
    with sqlite3.connect(database_path) as connection:
        summary = pd.read_sql_query(
            """
            SELECT
                COUNT(*) AS transaction_rows,
                COUNT(DISTINCT invoice) AS distinct_invoice_codes,
                COUNT(DISTINCT customer_id) AS identifiable_customers,
                MIN(invoice_date) AS first_invoice_date,
                MAX(invoice_date) AS last_invoice_date,
                SUM(line_value) AS net_recorded_line_value
            FROM transactions
            """,
            connection
        )

    # Return the one-row summary table.
    return summary


# Load a processed summary CSV and cache the result.
@st.cache_data
def load_summary_csv(file_path):
    # Read one processed summary file from the project.
    return pd.read_csv(file_path)


# Load database measures and the saved cancellation-analysis tables.
database_summary = load_database_summary(str(DATABASE_PATH)).iloc[0]
overall_summary = load_summary_csv(str(OVERALL_PATH))
product_summary = load_summary_csv(str(PRODUCT_PATH))
country_summary = load_summary_csv(str(COUNTRY_PATH))

# Find the overall cancellation-associated and positive merchandise rows.
cancellation_row = overall_summary.loc[
    overall_summary["row_group"] == "Cancellation-associated lines"
].iloc[0]

positive_merchandise_row = overall_summary.loc[
    overall_summary["row_group"] == "Positive merchandise lines"
].iloc[0]

# Calculate the descriptive value ratio used on the overview.
positive_merchandise_value = (
    positive_merchandise_row["absolute_recorded_line_value"]
)
cancellation_associated_value = (
    cancellation_row["absolute_recorded_line_value"]
)
overall_value_ratio = (
    cancellation_associated_value / positive_merchandise_value * 100
)

# Prepare navigation options in the sidebar.
st.sidebar.title("CommercePulse")
selected_page = st.sidebar.selectbox(
    "Choose a view",
    ["Overview", "Products", "Countries"]
)

# Show the dashboard title and accounting caution.
st.title("CommercePulse")
st.caption(
    "Retail transaction analysis. Recorded line values are not confirmed "
    "revenue; cancellation-associated values are not confirmed lost revenue."
)


# Display the overview page.
if selected_page == "Overview":
    st.header("Overview")

    # Show headline project measures in four dashboard cards.
    metric_columns = st.columns(4)
    metric_columns[0].metric(
        "Transaction rows",
        f"{int(database_summary['transaction_rows']):,}"
    )
    metric_columns[1].metric(
        "Identifiable customers",
        f"{int(database_summary['identifiable_customers']):,}"
    )
    metric_columns[2].metric(
        "Net recorded line value",
        f"£{database_summary['net_recorded_line_value']:,.2f}"
    )
    metric_columns[3].metric(
        "Cancellation-associated value",
        f"£{cancellation_associated_value:,.2f}"
    )

    # Show the date range covered by the transaction database.
    first_date = pd.to_datetime(
        database_summary["first_invoice_date"]
    ).strftime("%Y-%m-%d")
    last_date = pd.to_datetime(
        database_summary["last_invoice_date"]
    ).strftime("%Y-%m-%d")

    st.write(f"**Dataset period:** {first_date} to {last_date}")

    # Show the values used in the provisional comparison.
    st.subheader("Cancellation-associated value comparison")
    st.write(
        "Positive merchandise recorded value: "
        f"£{positive_merchandise_value:,.2f}"
    )
    st.write(
        "Cancellation-associated to positive merchandise value ratio: "
        f"{overall_value_ratio:.2f}%"
    )
    st.info(
        "This ratio is a screening measure based on the documented row "
        "filters. It is not a cancellation rate or confirmed lost revenue."
    )


# Display the product investigation page.
elif selected_page == "Products":
    st.header("Product investigation")
    st.write(
        "Compare cancellation-associated value with positive recorded "
        "merchandise value by stock code."
    )

    # Let the viewer choose which product measure to compare.
    product_metric_labels = {
        "Cancellation-associated value (£)": "cancellation_associated_value",
        "Positive recorded value (£)": "positive_recorded_value",
        "Value ratio (%)": "value_ratio_percent"
    }
    selected_product_metric = st.selectbox(
        "Rank products by",
        list(product_metric_labels.keys())
    )
    product_metric = product_metric_labels[selected_product_metric]

    # Set a minimum line threshold for ratio rankings only.
    minimum_product_lines = st.number_input(
        "Minimum positive lines (for ratio ranking)",
        min_value=0,
        value=100,
        step=25,
        help="This threshold applies only when ranking by value ratio."
    )

    # Apply the line threshold only to ratio rankings.
    if product_metric == "value_ratio_percent":
        filtered_products = product_summary[
            product_summary["positive_merchandise_lines"]
            >= minimum_product_lines
        ].copy()
    else:
        # Keep all stock codes for absolute-value rankings.
        filtered_products = product_summary.copy()

    # Hide rows with no value for the selected measure.
    filtered_products = filtered_products.dropna(
        subset=[product_metric]
    )

    # For cancellation measures, show only codes with cancellation lines.
    if product_metric in [
        "cancellation_associated_value",
        "value_ratio_percent"
    ]:
        filtered_products = filtered_products[
            filtered_products["cancellation_lines"] > 0
        ]

    # Select the 10 highest-ranked stock codes for the chosen measure.
    top_products = (
        filtered_products
        .sort_values(product_metric, ascending=False)
        .head(10)
    )

    if top_products.empty:
        st.warning("No product codes meet the selected filters.")
    else:
        # Draw a chart for the selected product measure.
        product_chart = top_products.set_index("stock_code")[
            product_metric
        ]
        st.bar_chart(product_chart)

        # Show the data behind the product chart.
        st.dataframe(
            top_products[
                [
                    "stock_code",
                    "description",
                    "cancellation_lines",
                    "cancellation_associated_value",
                    "positive_merchandise_lines",
                    "positive_recorded_value",
                    "value_ratio_percent"
                ]
            ].reset_index(drop=True)
        )

    st.caption(
        "Ratios compare associated value with positive recorded value; "
        "they do not indicate confirmed cancellation rates."
    )


# Display the country investigation page.
else:
    st.header("Country investigation")
    st.write(
        "Compare cancellation-associated value with positive recorded "
        "merchandise value by country."
    )

    # Let the viewer choose which country measure to compare.
    country_metric_labels = {
        "Cancellation-associated value (£)": "cancellation_associated_value",
        "Positive recorded value (£)": "positive_recorded_value",
        "Value ratio (%)": "value_ratio_percent"
    }
    selected_country_metric = st.selectbox(
        "Rank countries by",
        list(country_metric_labels.keys())
    )
    country_metric = country_metric_labels[selected_country_metric]

    # Set a minimum line threshold for ratio rankings only.
    minimum_country_lines = st.number_input(
        "Minimum positive lines (for ratio ranking)",
        min_value=0,
        value=100,
        step=25,
        help="This threshold applies only when ranking by value ratio."
    )

    # Apply the line threshold only to ratio rankings.
    if country_metric == "value_ratio_percent":
        filtered_countries = country_summary[
            country_summary["positive_merchandise_lines"]
            >= minimum_country_lines
        ].copy()
    else:
        # Keep all countries for absolute-value rankings.
        filtered_countries = country_summary.copy()

    # Hide rows with no value for the selected measure.
    filtered_countries = filtered_countries.dropna(
        subset=[country_metric]
    )

    # For cancellation measures, show only countries with cancellation lines.
    if country_metric in [
        "cancellation_associated_value",
        "value_ratio_percent"
    ]:
        filtered_countries = filtered_countries[
            filtered_countries["cancellation_lines"] > 0
        ]

    # Select the 10 highest-ranked countries for the chosen measure.
    top_countries = (
        filtered_countries
        .sort_values(country_metric, ascending=False)
        .head(10)
    )

    if top_countries.empty:
        st.warning("No countries meet the selected filters.")
    else:
        # Draw a chart for the selected country measure.
        country_chart = top_countries.set_index("country")[
            country_metric
        ]
        st.bar_chart(country_chart)

        # Show the data behind the country chart.
        st.dataframe(
            top_countries[
                [
                    "country",
                    "cancellation_lines",
                    "cancellation_associated_value",
                    "positive_merchandise_lines",
                    "positive_recorded_value",
                    "value_ratio_percent"
                ]
            ].reset_index(drop=True)
        )

    st.caption(
        "Ratios compare associated value with positive recorded value; "
        "they do not indicate confirmed cancellation rates."
    )