# Python Data Cleaning & Financial Automation

A Python automation script that automates the process of cleaning transactional data, generating high-level financial metrics, and producing executive-level visual insights.

## Features

- **Data Cleaning:** Automatically removes duplicate records and strips unnecessary whitespace from string values.
- **Financial Aggregation:** Computes the grand totals for both purchase costs and overall profits.
- **Executive Summaries:** Groups data to find the top 5 most profitable products and exports the results into structured summaries.
- **Data Visualization:** Generates and saves a polished, high-resolution bar chart showing the profits of best-selling products.

## How It Works

1. **Input:** The script reads raw transaction data from an Excel workbook (`cleaned_file.xlsx`).
2. **Processing:** It uses `pandas` and `numpy` to handle data transformations, aggregation, and formatting.
3. **Outputs:** 
   - `final_cleaned_transactions.csv` (The fully cleaned dataset)
   - `executive_financial_summary.csv` (A high-level report featuring grand totals and top product metrics)
   - `Best_Selling_Products.png` (A publication-ready bar chart)

## Technologies Used

- **Python**
- **Pandas**
- **NumPy**
- **Matplotlib**
- **Seaborn**

## Requirements

To run this script locally, install the necessary dependencies:

```bash
pip install numpy pandas matplotlib seaborn openpyxl
