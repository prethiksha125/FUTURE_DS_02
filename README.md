
# Customer Retention & Churn Analysis

Future Interns – Data Science & Analytics Internship | Task 2

PROJECT OVERVIEW

Customer Retention & Churn Analysis is a data analytics project focused on understanding customer behaviour, identifying churn patterns, and analysing factors associated with customer retention.

The project uses the Telco Customer Churn dataset to examine customer tenure, contract types, payment methods, internet services, and monthly charges.

The main objective is to transform customer data into meaningful insights that can help businesses understand customer churn and develop effective retention strategies.

OBJECTIVES

- Analyse customer churn and retention rates.
- Identify customer segments with higher churn.
- Examine customer tenure and lifetime patterns.
- Analyse churn across different contract types.
- Understand the relationship between payment methods and churn.
- Explore internet service and monthly charge patterns.
- Develop recommendations to improve customer retention.

DATASET

Dataset Name: Telco Customer Churn

Source: Kaggle

Dataset Link: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

The dataset contains customer information such as:

- Customer ID
- Gender
- Senior Citizen Status
- Partner and Dependents
- Tenure
- Phone and Internet Services
- Contract Type
- Payment Method
- Monthly Charges
- Total Charges
- Churn Status

TOOLS AND TECHNOLOGIES

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Microsoft Power BI
- Visual Studio Code
- GitHub

DATA CLEANING AND PREPROCESSING

The following data preparation activities were performed:

- Loaded and inspected the customer dataset.
- Examined missing values and duplicate records.
- Converted TotalCharges into numeric format.
- Handled missing TotalCharges values.
- Removed duplicate records.
- Created tenure-based customer groups.
- Prepared cleaned data for further analysis.

ANALYSIS PERFORMED

1. Customer Churn Analysis

Calculated the total number of customers, churned customers, retained customers, churn rate, and retention rate.

2. Tenure Analysis

Grouped customers according to their tenure to understand customer lifetime patterns and churn across different tenure groups.

3. Contract Analysis

Examined customer churn across month-to-month, one-year, and two-year contracts.

4. Payment Method Analysis

Analysed customer churn across different payment methods.

5. Internet Service Analysis

Compared customer churn across DSL, Fiber Optic, and No Internet Service categories.

6. Gender Analysis

Examined customer distribution and churn patterns based on gender.

7. Monthly Charges Analysis

Compared monthly charges between churned and retained customers.

8. Customer Segmentation

Categorised customers based on churn status and tenure groups to support further analysis.

DATA VISUALIZATIONS

The project includes the following visualizations:

- Customer Churn Distribution
- Customer Churn by Contract Type
- Customer Churn by Tenure Group
- Customer Churn by Payment Method
- Customer Churn by Internet Service
- Monthly Charges by Churn Status
- Customer Tenure Distribution
- Customer Churn by Senior Citizen Status

POWER BI DASHBOARD

An interactive Power BI dashboard was developed to present the customer churn and retention analysis.

The dashboard includes:

- Total Customers
- Churned Customers
- Retained Customers
- Churn Rate
- Retention Rate
- Average Customer Tenure

It also includes visualizations for contract types, tenure groups, payment methods, internet services, and customer behaviour.

DASHBOARD PREVIEW

![Customer Retention and Churn Analysis Dashboard](Screenshots/PowerBI_Dashboard.png)

Power BI Dashboard File: Output/Customer_Churn_Dashboard.pbix

KEY INSIGHTS

The analysis helps explore:

- Overall customer churn and retention patterns.
- Customer groups with higher churn rates.
- Differences in churn across contract types.
- Customer lifetime and tenure patterns.
- Churn distribution across payment methods.
- Differences in monthly charges between churned and retained customers.
- Customer behaviour across internet service categories.

BUSINESS RECOMMENDATIONS

Based on the analysis, the following strategies can be considered:

1. Encourage customers to choose long-term contracts through suitable benefits and incentives.
2. Improve customer engagement and support during the initial months of subscription.
3. Review pricing and service experiences among customers with higher monthly charges.
4. Strengthen customer support and service quality.
5. Develop targeted retention programmes for customer segments showing higher churn.
6. Regularly monitor churn patterns to identify potential retention challenges.

HOW TO RUN THE PROJECT

Step 1: Clone the Repository

git clone https://github.com/prethiksha125/FUTURE_DS_02.git

Step 2: Navigate to the Project Folder

cd FUTURE_DS_02

Step 3: Install Required Libraries

pip install -r requirements.txt

Step 4: Run the Python Program

python churn_analysis.py

The cleaned dataset, analysis results, and visualizations will be generated inside the Output folder.

Step 5: Open the Power BI Dashboard

Open Customer_Churn_Dashboard.pbix using Microsoft Power BI Desktop.

PROJECT OUTCOME

This project demonstrates the application of Python-based data analysis and Power BI visualization to understand customer behaviour and retention patterns.

It provides an interactive way to explore customer churn, identify important customer segments, and develop data-driven business recommendations.

INTERNSHIP DETAILS

Organization: Future Interns

Domain: Data Science & Analytics

Task: Task 2 – Customer Retention & Churn Analysis

Project Status: Completed

Developed as part of the Future Interns Data Science & Analytics Internship.
