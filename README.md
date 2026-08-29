# Automated Data Cleaning & Reporting

## 📌 Project Overview

This project demonstrates an automated data cleaning and reporting workflow using Python.

The workflow processes a messy sales dataset, identifies and fixes common data-quality issues, generates analytical summaries, and produces visual reports automatically.

## 🎯 Objectives

- Clean and preprocess raw sales data
- Handle missing values
- Remove duplicate records
- Standardize inconsistent categorical values
- Validate numerical data
- Generate automated summary reports
- Create business-focused visualizations
- Export clean, analysis-ready data

## 🛠️ Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib

## 📊 Dataset

The dataset contains sales-related information including:

- Customer Name
- City
- Gender
- Product Category
- Order Date
- Number of Orders
- Sales
- Customer Rating

The original dataset intentionally contains common data-quality problems such as missing values, duplicate records, and inconsistent categorical formatting.

## 🔄 Data Cleaning Process

The automated workflow performs the following steps:

1. Loads the raw dataset
2. Standardizes column names
3. Cleans text fields
4. Standardizes city, gender, and category values
5. Converts columns to appropriate data types
6. Handles missing values using median/mode imputation
7. Removes duplicate records
8. Validates numerical values
9. Creates additional analytical fields
10. Exports the cleaned dataset

## 📈 Automated Reporting

The workflow automatically generates:

- Total Sales
- Total Orders
- Average Rating
- Average Sales per Order
- Top Performing Category
- Top Performing City

## 📊 Visualizations

The project generates the following visual reports:

- Sales by Product Category
- Sales by City
- Sales Trend Over Time
- Customer Rating Distribution

## 💡 Key Results

After cleaning the dataset:

- **Total Sales:** ₹4,569,632.21
- **Total Orders:** 2,744
- **Average Rating:** 3.47
- **Top Category:** Clothing
- **Top City:** Mumbai
- **Average Sales per Order:** ₹2,918.03
- **Duplicate Records Removed:** 12

## 📁 Project Structure

```text
automated-data-cleaning-reporting/
│
├── data/
│   ├── messy_sales_reporting_dataset.csv
│   ├── cleaned_sales_data.csv
│   └── automated_summary_report.csv
│
├── notebooks/
│   └── automated_reporting.py
│
├── visuals/
│   ├── sales_by_category.png
│   ├── sales_by_city.png
│   ├── sales_trend.png
│   └── rating_distribution.png
│
├── README.md
└── requirements.txt

🚀 How to Run

Install the required libraries:

pip install -r requirements.txt

Navigate to the notebooks folder:

cd notebooks

Run the automation script:

python automated_reporting.py

The cleaned dataset, summary report, and visualizations will be generated automatically.

📌 Business Value

Automated data cleaning and reporting reduces repetitive manual work, improves data quality, and enables faster access to business insights.

This workflow can be adapted for recurring sales, customer, financial, or operational reporting processes.

⚠️ Disclaimer

The dataset used in this project is synthetic and created for educational and portfolio purposes.
