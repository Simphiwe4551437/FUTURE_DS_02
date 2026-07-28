import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Replace blank spaces in TotalCharges with NaN
df["TotalCharges"] = df["TotalCharges"].replace(" ", pd.NA)

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

# Check missing values
print("\nMissing Values After Cleaning")
print(df.isnull().sum())

# Remove rows with missing TotalCharges
df.dropna(inplace=True)

# Confirm data types
print("\nUpdated Data Types")
print(df.dtypes)

print("\nDataset Shape:", df.shape)

# ==========================
# Business KPIs
# ==========================

total_customers = len(df)
churned_customers = len(df[df["Churn"] == "Yes"])
active_customers = len(df[df["Churn"] == "No"])

churn_rate = (churned_customers / total_customers) * 100
retention_rate = (active_customers / total_customers) * 100

avg_monthly_charge = df["MonthlyCharges"].mean()
avg_total_charge = df["TotalCharges"].mean()
avg_tenure = df["tenure"].mean()

print("\n========== BUSINESS KPIs ==========")
print(f"Total Customers      : {total_customers}")
print(f"Active Customers     : {active_customers}")
print(f"Churned Customers    : {churned_customers}")
print(f"Churn Rate           : {churn_rate:.2f}%")
print(f"Retention Rate       : {retention_rate:.2f}%")
print(f"Average Monthly Fee  : ${avg_monthly_charge:.2f}")
print(f"Average Total Charges: ${avg_total_charge:.2f}")
print(f"Average Tenure       : {avg_tenure:.2f} months")

# ==========================
# Churn Distribution
# ==========================

import os

# Create images folder if it doesn't exist
os.makedirs("images", exist_ok=True)

churn_counts = df["Churn"].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(
    churn_counts,
    labels=churn_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Customer Churn Distribution")
plt.savefig("images/churn_distribution.png", dpi=300, bbox_inches="tight")
plt.show()

# ==========================
# Churn by Contract
# ==========================

contract_churn = pd.crosstab(df["Contract"], df["Churn"])

contract_churn.plot(kind="bar", figsize=(8, 5))

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.legend(title="Churn")

plt.tight_layout()
plt.savefig("images/churn_by_contract.png", dpi=300)
plt.show()

# ==========================
# Churn by Internet Service
# ==========================

internet_churn = pd.crosstab(df["InternetService"], df["Churn"])

internet_churn.plot(kind="bar", figsize=(8, 5))

plt.title("Customer Churn by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.legend(title="Churn")

plt.tight_layout()
plt.savefig("images/churn_by_internet_service.png", dpi=300)
plt.show()

# ==========================
# Churn by Payment Method
# ==========================

payment_churn = pd.crosstab(df["PaymentMethod"], df["Churn"])

payment_churn.plot(kind="bar", figsize=(10,5))

plt.title("Customer Churn by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Customers")
plt.xticks(rotation=20, ha="right")

plt.tight_layout()
plt.savefig("images/churn_by_payment_method.png", dpi=300)
plt.show()

# ==========================
# Churn by Gender
# ==========================

gender_churn = pd.crosstab(df["gender"], df["Churn"])

gender_churn.plot(kind="bar", figsize=(6,5))

plt.title("Customer Churn by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("images/churn_by_gender.png", dpi=300)
plt.show()

# ==========================
# Churn by Senior Citizen
# ==========================

senior_churn = pd.crosstab(df["SeniorCitizen"], df["Churn"])

senior_churn.index = ["Not Senior", "Senior"]

senior_churn.plot(kind="bar", figsize=(6,5))

plt.title("Customer Churn by Senior Citizen")
plt.xlabel("Customer Type")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("images/churn_by_senior_citizen.png", dpi=300)
plt.show()

# ==========================
# Average Monthly Charges
# ==========================

monthly_charge = df.groupby("Churn")["MonthlyCharges"].mean()

monthly_charge.plot(kind="bar", figsize=(6,5))

plt.title("Average Monthly Charges by Churn")
plt.xlabel("Customer Status")
plt.ylabel("Average Monthly Charges ($)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("images/monthly_charges_by_churn.png", dpi=300)
plt.show()

# ==========================
# Customer Tenure Distribution
# ==========================

plt.figure(figsize=(8,5))

plt.hist(df["tenure"], bins=20)

plt.title("Customer Tenure Distribution")
plt.xlabel("Tenure (Months)")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("images/customer_tenure_distribution.png", dpi=300)
plt.show()

# ==========================
# Churn Rate by Internet Service
# ==========================

internet_rate = (
    pd.crosstab(df["InternetService"], df["Churn"], normalize="index") * 100
)

internet_rate["Yes"].plot(kind="bar", figsize=(7,5))

plt.title("Churn Rate by Internet Service")
plt.ylabel("Churn Rate (%)")
plt.xlabel("Internet Service")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("images/churn_rate_by_internet_service.png", dpi=300)
plt.show()

# ==========================
# Churn Rate by Contract
# ==========================

contract_rate = (
    pd.crosstab(df["Contract"], df["Churn"], normalize="index") * 100
)

contract_rate["Yes"].plot(kind="bar", figsize=(7,5))

plt.title("Churn Rate by Contract")
plt.ylabel("Churn Rate (%)")
plt.xlabel("Contract Type")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("images/churn_rate_by_contract.png", dpi=300)
plt.show()

# ==========================
# Churn Rate by Contract Type
# ==========================

contract_summary = (
    df.groupby("Contract")["Churn"]
      .apply(lambda x: (x == "Yes").mean() * 100)
      .sort_values(ascending=False)
)

print("\n========== CHURN RATE BY CONTRACT ==========")
print(contract_summary.round(2))

# ==========================
# Churn Rate by Payment Method
# ==========================

payment_summary = (
    df.groupby("PaymentMethod")["Churn"]
      .apply(lambda x: (x == "Yes").mean() * 100)
      .sort_values(ascending=False)
)

print("\n========== CHURN RATE BY PAYMENT METHOD ==========")
print(payment_summary.round(2))

# ==========================
# Churn Rate by Internet Service
# ==========================

internet_summary = (
    df.groupby("InternetService")["Churn"]
      .apply(lambda x: (x == "Yes").mean() * 100)
      .sort_values(ascending=False)
)

print("\n========== CHURN RATE BY INTERNET SERVICE ==========")
print(internet_summary.round(2))

# ==========================
# Customer Lifetime
# ==========================

lifetime = df.groupby("Churn")["tenure"].mean()

print("\n========== AVERAGE TENURE ==========")
print(lifetime.round(2))

# ==========================
# Monthly Charges
# ==========================

charges = df.groupby("Churn")["MonthlyCharges"].mean()

print("\n========== MONTHLY CHARGES ==========")
print(charges.round(2))

# ==========================
# Revenue by Churn Status
# ==========================

revenue = df.groupby("Churn")["TotalCharges"].sum()

print("\n========== TOTAL REVENUE ==========")
print(revenue.round(2))

# ==========================
# Save Cleaned Dataset
# ==========================

df.to_excel("customer_churn_cleaned.xlsx", index=False)

print("Cleaned dataset saved successfully.")