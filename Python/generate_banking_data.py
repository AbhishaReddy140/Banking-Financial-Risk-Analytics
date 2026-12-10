
import pandas as pd
import numpy as np
import random
from pathlib import Path

# Set random seed for reproducible data
random.seed(42)
np.random.seed(42)

# Project folders
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
EXCEL_FOLDER = PROJECT_FOLDER / "Excel"
DOC_FOLDER = PROJECT_FOLDER / "Documentation"

EXCEL_FOLDER.mkdir(exist_ok=True)
DOC_FOLDER.mkdir(exist_ok=True)

# --------------------------------
# 1. BRANCH DETAILS - 20 RECORDS
# --------------------------------

cities = [
    "Hyderabad", "Mumbai", "Delhi", "Bangalore",
    "Chennai", "Pune", "Kolkata", "Jaipur",
    "Ahmedabad", "Kochi", "Vijayawada", "Nagpur",
    "Lucknow", "Bhopal", "Surat", "Mysore",
    "Coimbatore", "Visakhapatnam", "Indore", "Patna"
]

regions = [
    "South", "West", "North", "South", "South",
    "West", "East", "North", "West", "South",
    "South", "West", "North", "Central", "West",
    "South", "South", "South", "Central", "East"
]

branches = pd.DataFrame({
    "Branch_ID": [f"BR{i:03d}" for i in range(1, 21)],
    "Branch_Name": [f"Bank Branch {i}" for i in range(1, 21)],
    "City": cities,
    "Region": regions
})

# --------------------------------
# 2. CUSTOMER DETAILS - 500 RECORDS
# --------------------------------

first_names = [
    "Rahul", "Priya", "Amit", "Sneha", "Arjun",
    "Neha", "Kiran", "Ananya", "Vikram", "Pooja",
    "Ravi", "Meera", "Sanjay", "Divya", "Rohan"
]

last_names = [
    "Sharma", "Reddy", "Patel", "Kumar", "Verma",
    "Singh", "Gupta", "Rao", "Nair", "Das"
]

employment_types = [
    "Salaried", "Self-Employed", "Business", "Retired"
]

customers = []

for i in range(1, 501):
    branch_number = random.randint(1, 20)

    customers.append({
        "Customer_ID": f"CUST{i:04d}",
        "Customer_Name": random.choice(first_names) + " " + random.choice(last_names),
        "Age": random.randint(21, 70),
        "Employment_Type": random.choice(employment_types),
        "Monthly_Income": random.randint(18000, 250000),
        "City": cities[branch_number - 1],
        "Branch_ID": f"BR{branch_number:03d}"
    })

customers = pd.DataFrame(customers)

# --------------------------------
# 3. LOAN APPLICATIONS - 700 RECORDS
# --------------------------------

loan_types = ["Personal", "Home", "Vehicle"]
loan_statuses = ["Approved", "Rejected", "Pending"]

loans = []

for i in range(1, 701):
    branch_number = random.randint(1, 20)
    loan_type = random.choice(loan_types)

    if loan_type == "Personal":
        amount = random.randint(50000, 1000000)
        interest = round(random.uniform(9, 18), 2)
        tenure = random.choice([12, 24, 36, 48, 60])
    elif loan_type == "Home":
        amount = random.randint(1000000, 8000000)
        interest = round(random.uniform(7, 11), 2)
        tenure = random.choice([120, 180, 240, 300])
    else:
        amount = random.randint(300000, 2000000)
        interest = round(random.uniform(8, 14), 2)
        tenure = random.choice([36, 48, 60, 72, 84])

    loans.append({
        "Loan_ID": f"LOAN{i:04d}",
        "Customer_ID": f"CUST{random.randint(1, 500):04d}",
        "Loan_Type": loan_type,
        "Loan_Amount": amount,
        "Interest_Rate": interest,
        "Loan_Tenure_Months": tenure,
        "EMI_Amount": round(
            amount * (interest / 1200) /
            (1 - (1 + interest / 1200) ** (-tenure)), 2
        ),
        "Application_Date": (
            pd.Timestamp("2023-01-01") +
            pd.Timedelta(days=random.randint(0, 1095))
        ),
        "Loan_Status": random.choice(loan_statuses),
        "Branch_ID": f"BR{branch_number:03d}"
    })

loans = pd.DataFrame(loans)

# --------------------------------
# 4. REPAYMENT HISTORY - 3000 RECORDS
# --------------------------------

repayments = []

approved_loans = loans[
    loans["Loan_Status"] == "Approved"
]

for i in range(1, 3001):
    loan = approved_loans.iloc[random.randint(0, len(approved_loans) - 1)]

    due_date = pd.Timestamp("2024-01-01") + pd.Timedelta(
        days=random.randint(0, 900)
    )

    payment_status = random.choice([
        "Paid", "Paid", "Paid", "Late", "Partial", "Missed"
    ])

    if payment_status == "Paid":
        amount_paid = loan["EMI_Amount"]
        payment_date = due_date + pd.Timedelta(days=random.randint(-3, 0))

    elif payment_status == "Late":
        amount_paid = loan["EMI_Amount"]
        payment_date = due_date + pd.Timedelta(days=random.randint(1, 75))

    elif payment_status == "Partial":
        amount_paid = round(
            loan["EMI_Amount"] * random.uniform(0.2, 0.8), 2
        )
        payment_date = due_date + pd.Timedelta(days=random.randint(0, 30))

    else:
        amount_paid = 0
        payment_date = pd.NaT

    repayments.append({
        "Repayment_ID": f"REP{i:05d}",
        "Loan_ID": loan["Loan_ID"],
        "Due_Date": due_date,
        "Payment_Date": payment_date,
        "Amount_Due": loan["EMI_Amount"],
        "Amount_Paid": amount_paid,
        "Payment_Status": payment_status
    })

repayments = pd.DataFrame(repayments)

# --------------------------------
# 5. INTRODUCE DATA QUALITY ISSUES
# --------------------------------

# Duplicate customer record
customers = pd.concat(
    [customers, customers.iloc[[0]]],
    ignore_index=True
)

# Missing customer information
customers.loc[5, "Monthly_Income"] = np.nan
customers.loc[10, "City"] = np.nan

# Invalid age and unusual income
customers.loc[15, "Age"] = 150
customers.loc[20, "Monthly_Income"] = 9999999

# Inconsistent employment labels
customers.loc[25, "Employment_Type"] = "self employed"

# Inconsistent loan status
loans.loc[5, "Loan_Status"] = "approved"
loans.loc[10, "Loan_Status"] = "PENDING"

# Missing loan information
loans.loc[15, "Interest_Rate"] = np.nan

# Inconsistent repayment status
repayments.loc[5, "Payment_Status"] = "paid"
repayments.loc[10, "Payment_Status"] = "PARTIAL"

# Missing repayment amount
repayments.loc[15, "Amount_Paid"] = np.nan

# Inconsistent date formats
repayments["Due_Date"] = repayments["Due_Date"].astype(str)
repayments["Due_Date"] = repayments["Due_Date"].astype(object)

repayments.loc[20, "Due_Date"] = pd.Timestamp(
    "2024-02-15"
).strftime("%d/%m/%Y")

# --------------------------------
# 6. EXPORT EXCEL WORKBOOK
# --------------------------------

output_file = EXCEL_FOLDER / "Banking_Risk_Analysis_Raw.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    customers.to_excel(
        writer, sheet_name="Customer_Details", index=False
    )
    loans.to_excel(
        writer, sheet_name="Loan_Applications", index=False
    )
    repayments.to_excel(
        writer, sheet_name="Repayment_History", index=False
    )
    branches.to_excel(
        writer, sheet_name="Branch_Details", index=False
    )

# --------------------------------
# 7. SAVE DATA QUALITY ISSUE LOG
# --------------------------------

issue_log = """
BANKING RISK ANALYTICS - DATA QUALITY ISSUE LOG

1. Customer_Details:
   - One duplicate customer record.
   - Missing monthly income.
   - Missing city.
   - Invalid age of 150.
   - Unusually high monthly income.
   - Inconsistent employment type label.

2. Loan_Applications:
   - Inconsistent loan status labels.
   - Missing interest rate.

3. Repayment_History:
   - Inconsistent payment status labels.
   - Missing amount paid.
   - Inconsistent due date format.

All records are fictional and generated for training.
"""

with open(DOC_FOLDER / "Data_Quality_Issues.txt", "w") as file:
    file.write(issue_log)

print("BANKING RISK ANALYTICS DATA GENERATION COMPLETED!")
print("-----------------------------------------------")
print("Customer records:", len(customers))
print("Loan records:", len(loans))
print("Repayment records:", len(repayments))
print("Branch records:", len(branches))
print("-----------------------------------------------")
print("Raw Excel file saved at:", output_file)
print("Data quality issue log saved in Documentation.")
