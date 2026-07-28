# Customer Churn Analysis

## Project Overview

This project analyzes customer churn in a telecommunications company to identify
patterns and factors that influence customer retention and customer loss.

The project combines Python for data cleaning and exploratory analysis with
Power BI for interactive dashboard development.

## Objectives

- Understand customer churn patterns
- Identify factors associated with customer churn
- Compare churn across different customer groups
- Analyze contract and payment method behavior
- Examine the relationship between monthly charges and churn
- Build an interactive dashboard for business insights

## Dataset

The dataset contains information about telecommunications customers, including:

- Customer demographics
- Contract type
- Internet service
- Payment method
- Tenure
- Monthly charges
- Total charges
- Churn status

The dataset contains 7,043 customer records and 21 columns.

## Data Cleaning

Python was used to:

- Load the dataset using Pandas
- Inspect data types
- Identify missing values
- Convert `TotalCharges` to numeric format
- Handle missing values
- Save a cleaned version of the dataset

## Tools & Technologies

- Python
- Pandas
- NumPy
- Power BI
- DAX
- Git & GitHub

## Power BI Dashboard

The dashboard includes:

- Total Customers
- Churned Customers
- Active Customers
- Average Monthly Charges
- Churn Rate
- Customer Churn by Contract Type
- Customer Churn by Payment Method
- Customer Churn by Internet Service
- Customer Churn by Gender
- Customer Churn by Senior Citizen Status
- Average Monthly Charges by Churn

## Key Insight

The overall customer churn rate is approximately **26.58%**.

The dashboard allows users to interactively explore churn patterns across
different customer characteristics and services.

## Dashboard Preview

![Customer Churn Dashboard](images/dashboard.png)

## Project Structure

```text
Customer-Churn-Analysis/~~~~
│
├── data/
├── images/
├── churn_analysis.py
├── customer_churn_cleaned.csv
├── Customer_Churn_Dashboard.pbix
├── README.md
└── requirements.txt