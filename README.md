# Sales Data Exploratory Data Analysis (EDA)

## Project Overview
This project focuses on performing Exploratory Data Analysis (EDA) on an Online Retail dataset to understand sales patterns, customer behaviour, product performance, and country-wise sales.

The main objective is to analyze the dataset, identify useful business insights, and visualize important sales trends.

## Dataset Information
- Dataset: Online Retail
- Original Records: 541,909
- Original Columns: 8
- Dataset Format: Excel (.xlsx)

## Technologies Used
- Python
- Pandas
- Matplotlib

## Data Cleaning
The following data-cleaning activities were performed:

- Identified and removed 5,268 duplicate records.
- Checked missing values in Description and CustomerID columns.
- Retained missing values where the remaining transaction information was useful.
- Identified negative Quantity and UnitPrice records for further analysis.
- Created a new Sales column using Quantity × UnitPrice.
- Created a Month column from InvoiceDate.

After removing duplicate records:
- Total Records: 536,641
- Total Columns: 10
- Remaining Duplicate Records: 0

## Exploratory Data Analysis
The following analyses were performed:

1. Monthly Sales Analysis
2. Country-wise Sales Analysis
3. Top 10 Best-Selling Products Analysis
4. Top 10 Customers by Sales
5. Cancelled Orders Analysis
6. Missing Values Analysis
7. Negative Quantity and UnitPrice Analysis

## Data Visualization
The following charts were created using Matplotlib:

- Monthly Sales After Cleaning
- Top 10 Countries by Sales After Cleaning
- Top 10 Best-Selling Products After Cleaning
- Top 10 Customers by Sales After Cleaning

## Key Business Insights
- November 2011 recorded the highest monthly sales.
- The United Kingdom generated the highest country-wise sales.
- WORLD WAR 2 GLIDERS ASSTD DESIGNS had the highest net quantity among products.
- Customer ID 14646 recorded the highest sales among identified customers.
- A total of 3,836 unique cancelled invoices were identified.
- CustomerID contained 135,037 missing values after duplicate removal.

**Note:** December 2011 data is incomplete because the dataset contains records only up to December 9, 2011. Product quantities represent net quantities, including negative transactions. Customer analysis excludes records with missing CustomerID.

## Project Structure
```text
CodeAlpha_Sales_Analysis/
│
├── sales_analysis.py
├── Online Retail.xlsx
└── README.md
```

## How to Run the Project

1. Install Python on your system.
2. Install the required libraries:

```bash
pip install pandas matplotlib openpyxl
```

3. Keep `Online Retail.xlsx` in the project folder.
4. Run the Python file:

```bash
python sales_analysis.py
```

## Conclusion
This project helped analyze retail sales data through data cleaning, exploratory analysis, and visualization. The results provide useful insights into monthly sales trends, country-wise performance, product quantities, customer sales, and cancelled transactions.