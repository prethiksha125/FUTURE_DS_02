
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------------------
# 1. CREATE OUTPUT FOLDER
# -----------------------------------------

os.makedirs("Output", exist_ok=True)

sns.set_theme(style="whitegrid")

# -----------------------------------------
# 2. LOAD DATASET
# -----------------------------------------

file_path = os.path.join(
    "Dataset",
    "WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

df = pd.read_csv(file_path)

print("\n========== DATASET INFORMATION ==========")
print("Dataset Shape:", df.shape)
print("\nFirst Five Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

# -----------------------------------------
# 3. DATA CLEANING
# -----------------------------------------

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

df["TotalCharges"] = df["TotalCharges"].fillna(
    df["TotalCharges"].median()
)

df.drop_duplicates(inplace=True)

df["SeniorCitizen"] = df["SeniorCitizen"].map(
    {0: "No", 1: "Yes"}
)

# -----------------------------------------
# 4. CUSTOMER METRICS
# -----------------------------------------

total_customers = len(df)

churned_customers = (
    df["Churn"] == "Yes"
).sum()

retained_customers = (
    df["Churn"] == "No"
).sum()

churn_rate = (
    churned_customers / total_customers
) * 100

retention_rate = (
    retained_customers / total_customers
) * 100

average_tenure = df["tenure"].mean()

average_monthly_charges = df["MonthlyCharges"].mean()

print("\n========== CUSTOMER METRICS ==========")
print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print("Retained Customers:", retained_customers)
print("Churn Rate:", round(churn_rate, 2), "%")
print("Retention Rate:", round(retention_rate, 2), "%")
print("Average Tenure:", round(average_tenure, 2), "months")
print("Average Monthly Charges:",
      round(average_monthly_charges, 2))

# -----------------------------------------
# 5. TENURE GROUP ANALYSIS
# -----------------------------------------

df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=[
        "0-12 Months",
        "13-24 Months",
        "25-48 Months",
        "49-72 Months"
    ]
)

tenure_analysis = df.groupby(
    "TenureGroup",
    observed=False
).agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
).reset_index()

tenure_analysis["Churn_Rate"] = (
    tenure_analysis["Churned_Customers"]
    / tenure_analysis["Total_Customers"]
) * 100

print("\n========== TENURE ANALYSIS ==========")
print(tenure_analysis)

tenure_analysis.to_csv(
    "Output/tenure_analysis.csv",
    index=False
)

# -----------------------------------------
# 6. CONTRACT ANALYSIS
# -----------------------------------------

contract_analysis = df.groupby(
    "Contract"
).agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
).reset_index()

contract_analysis["Churn_Rate"] = (
    contract_analysis["Churned_Customers"]
    / contract_analysis["Total_Customers"]
) * 100

print("\n========== CONTRACT ANALYSIS ==========")
print(contract_analysis)

contract_analysis.to_csv(
    "Output/contract_analysis.csv",
    index=False
)

# -----------------------------------------
# 7. PAYMENT METHOD ANALYSIS
# -----------------------------------------

payment_analysis = df.groupby(
    "PaymentMethod"
).agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
).reset_index()

payment_analysis["Churn_Rate"] = (
    payment_analysis["Churned_Customers"]
    / payment_analysis["Total_Customers"]
) * 100

print("\n========== PAYMENT METHOD ANALYSIS ==========")
print(payment_analysis)

payment_analysis.to_csv(
    "Output/payment_analysis.csv",
    index=False
)

# -----------------------------------------
# 8. INTERNET SERVICE ANALYSIS
# -----------------------------------------

internet_analysis = df.groupby(
    "InternetService"
).agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
).reset_index()

internet_analysis["Churn_Rate"] = (
    internet_analysis["Churned_Customers"]
    / internet_analysis["Total_Customers"]
) * 100

print("\n========== INTERNET SERVICE ANALYSIS ==========")
print(internet_analysis)

internet_analysis.to_csv(
    "Output/internet_analysis.csv",
    index=False
)

# -----------------------------------------
# 9. GENDER ANALYSIS
# -----------------------------------------

gender_analysis = df.groupby(
    "gender"
).agg(
    Total_Customers=("customerID", "count"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
).reset_index()

gender_analysis["Churn_Rate"] = (
    gender_analysis["Churned_Customers"]
    / gender_analysis["Total_Customers"]
) * 100

print("\n========== GENDER ANALYSIS ==========")
print(gender_analysis)

gender_analysis.to_csv(
    "Output/gender_analysis.csv",
    index=False
)

# -----------------------------------------
# 10. MONTHLY CHARGES ANALYSIS
# -----------------------------------------

charges_analysis = df.groupby(
    "Churn"
)["MonthlyCharges"].mean().reset_index()

print("\n========== MONTHLY CHARGES ANALYSIS ==========")
print(charges_analysis)

charges_analysis.to_csv(
    "Output/monthly_charges_analysis.csv",
    index=False
)

# -----------------------------------------
# 11. CUSTOMER SEGMENTATION
# -----------------------------------------

df["CustomerStatus"] = np.where(
    df["Churn"] == "Yes",
    "Churned",
    "Retained"
)

df.to_csv(
    "Output/cleaned_customer_data.csv",
    index=False
)

# -----------------------------------------
# 12. CHART 1: CHURN DISTRIBUTION
# -----------------------------------------

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="Churn"
)

plt.title("Customer Churn Distribution")
plt.xlabel("Churn Status")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("Output/churn_distribution.png")
plt.close()

# -----------------------------------------
# 13. CHART 2: CHURN BY CONTRACT
# -----------------------------------------

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Contract",
    hue="Churn"
)

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("Output/churn_by_contract.png")
plt.close()

# -----------------------------------------
# 14. CHART 3: CHURN BY TENURE
# -----------------------------------------

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="TenureGroup",
    hue="Churn"
)

plt.title("Customer Churn by Tenure Group")
plt.xlabel("Tenure Group")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("Output/churn_by_tenure.png")
plt.close()

# -----------------------------------------
# 15. CHART 4: CHURN BY PAYMENT METHOD
# -----------------------------------------

plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="PaymentMethod",
    hue="Churn"
)

plt.title("Customer Churn by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Customers")
plt.xticks(rotation=20)

plt.tight_layout()
plt.savefig("Output/churn_by_payment.png")
plt.close()

# -----------------------------------------
# 16. CHART 5: CHURN BY INTERNET SERVICE
# -----------------------------------------

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="InternetService",
    hue="Churn"
)

plt.title("Customer Churn by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("Output/churn_by_internet.png")
plt.close()

# -----------------------------------------
# 17. CHART 6: MONTHLY CHARGES BY CHURN
# -----------------------------------------

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Churn",
    y="MonthlyCharges"
)

plt.title("Monthly Charges by Churn Status")
plt.xlabel("Churn Status")
plt.ylabel("Monthly Charges")

plt.tight_layout()
plt.savefig("Output/monthly_charges_by_churn.png")
plt.close()

# -----------------------------------------
# 18. CHART 7: CUSTOMER TENURE DISTRIBUTION
# -----------------------------------------

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="tenure",
    hue="Churn",
    bins=20,
    multiple="stack"
)

plt.title("Customer Tenure Distribution")
plt.xlabel("Tenure (Months)")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("Output/customer_tenure_distribution.png")
plt.close()

# -----------------------------------------
# 19. CHART 8: CHURN BY SENIOR CITIZEN
# -----------------------------------------

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="SeniorCitizen",
    hue="Churn"
)

plt.title("Customer Churn by Senior Citizen Status")
plt.xlabel("Senior Citizen")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("Output/churn_by_senior_citizen.png")
plt.close()

# -----------------------------------------
# 20. SAVE SUMMARY
# -----------------------------------------

summary = pd.DataFrame({
    "Metric": [
        "Total Customers",
        "Churned Customers",
        "Retained Customers",
        "Churn Rate (%)",
        "Retention Rate (%)",
        "Average Tenure (Months)",
        "Average Monthly Charges"
    ],
    "Value": [
        total_customers,
        churned_customers,
        retained_customers,
        round(churn_rate, 2),
        round(retention_rate, 2),
        round(average_tenure, 2),
        round(average_monthly_charges, 2)
    ]
})

summary.to_csv(
    "Output/customer_summary.csv",
    index=False
)

# -----------------------------------------
# 21. FINAL MESSAGE
# -----------------------------------------

print("\n========== ANALYSIS COMPLETED ==========")
print("All analysis files saved in Output folder.")
print("All charts generated successfully.")
print("Customer churn analysis completed!")
