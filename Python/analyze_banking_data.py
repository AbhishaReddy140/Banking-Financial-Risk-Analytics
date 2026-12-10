
import pandas as pd
import numpy as np
import os

# -----------------------------------------
# 1. FIND THE PROJECT AND EXCEL FILE
# -----------------------------------------

project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

excel_file = os.path.join(
    project_folder,
    "Excel",
    "Banking_Risk_Analysis_Final.xlsx"
)

print("=" * 55)
print("BANKING FINANCIAL RISK ANALYTICS")
print("=" * 55)

if not os.path.exists(excel_file):
    print("Excel file not found. Check the file location.")
    raise SystemExit

print("\nCorrected Excel file found successfully!")

# -----------------------------------------
# 2. LOAD ALL FOUR EXCEL SHEETS
# -----------------------------------------

customers = pd.read_excel(excel_file, sheet_name="Customer_Details")
loans = pd.read_excel(excel_file, sheet_name="Loan_Applications")
repayments = pd.read_excel(excel_file, sheet_name="Repayment_History")
branches = pd.read_excel(excel_file, sheet_name="Branch_Details")

print("\nAll four sheets loaded successfully!")

# -----------------------------------------
# 3. DATASET INFORMATION
# -----------------------------------------

datasets = {
    "Customers": customers,
    "Loans": loans,
    "Repayments": repayments,
    "Branches": branches
}

print("\nDATASET INFORMATION")

for name, data in datasets.items():
    print(f"\n{name}")
    print("Total Records:", len(data))
    print("Total Columns:", len(data.columns))
    print("Duplicate Rows:", data.duplicated().sum())
    print("Missing Cells:", data.isnull().sum().sum())

# -----------------------------------------
# 4. FINANCIAL SUMMARY
# -----------------------------------------

loans["Loan_Amount"] = pd.to_numeric(
    loans["Loan_Amount"], errors="coerce"
)

loans["EMI_Amount"] = pd.to_numeric(
    loans["EMI_Amount"], errors="coerce"
)

repayments["Amount_Due"] = pd.to_numeric(
    repayments["Amount_Due"], errors="coerce"
)

repayments["Amount_Paid"] = pd.to_numeric(
    repayments["Amount_Paid"], errors="coerce"
)

total_customers = len(customers)
total_loans = len(loans)
total_branches = len(branches)
total_repayments = len(repayments)

total_loan_amount = loans["Loan_Amount"].sum()
average_loan_amount = loans["Loan_Amount"].mean()

total_amount_due = repayments["Amount_Due"].sum()
total_amount_paid = repayments["Amount_Paid"].sum()

collection_rate = (
    total_amount_paid / total_amount_due * 100
    if total_amount_due > 0 else 0
)

print("\nFINANCIAL SUMMARY")
print("Total Customers:", total_customers)
print("Total Loan Applications:", total_loans)
print("Total Branches:", total_branches)
print("Total Repayment Records:", total_repayments)
print("Total Loan Amount:", round(total_loan_amount, 2))
print("Average Loan Amount:", round(average_loan_amount, 2))
print("Total Amount Due:", round(total_amount_due, 2))
print("Total Amount Paid:", round(total_amount_paid, 2))
print("Repayment Collection Rate:", round(collection_rate, 2), "%")

# -----------------------------------------
# 5. LOAN STATUS ANALYSIS
# -----------------------------------------

loan_status_summary = loans["Loan_Status"].value_counts()

print("\nLOAN STATUS ANALYSIS")
print(loan_status_summary)

# -----------------------------------------
# 6. LOAN TYPE ANALYSIS
# -----------------------------------------

loan_type_summary = loans.groupby("Loan_Type").agg(
    Number_of_Loans=("Loan_ID", "count"),
    Total_Loan_Amount=("Loan_Amount", "sum"),
    Average_Loan_Amount=("Loan_Amount", "mean")
).round(2)

print("\nLOAN TYPE ANALYSIS")
print(loan_type_summary)

# -----------------------------------------
# 7. REPAYMENT STATUS ANALYSIS
# -----------------------------------------

repayment_status_summary = repayments["Payment_Status"].value_counts()

print("\nREPAYMENT STATUS ANALYSIS")
print(repayment_status_summary)

# -----------------------------------------
# 8. BRANCH-WISE LOAN ANALYSIS
# -----------------------------------------

branch_summary = loans.groupby("Branch_ID").agg(
    Number_of_Loans=("Loan_ID", "count"),
    Total_Loan_Amount=("Loan_Amount", "sum")
).round(2)

print("\nBRANCH-WISE LOAN ANALYSIS")
print(branch_summary)

# -----------------------------------------
# 9. CUSTOMER INCOME ANALYSIS
# -----------------------------------------

customers["Monthly_Income"] = pd.to_numeric(
    customers["Monthly_Income"], errors="coerce"
)

average_income = customers["Monthly_Income"].mean()
highest_income = customers["Monthly_Income"].max()

print("\nCUSTOMER INCOME ANALYSIS")
print("Average Monthly Income:", round(average_income, 2))
print("Highest Monthly Income:", round(highest_income, 2))

# -----------------------------------------
# 10. CREATE EXCEL SUMMARY REPORT
# -----------------------------------------

summary = pd.DataFrame({
    "Metric": [
        "Total Customers",
        "Total Loan Applications",
        "Total Branches",
        "Total Repayment Records",
        "Total Loan Amount",
        "Average Loan Amount",
        "Total Amount Due",
        "Total Amount Paid",
        "Repayment Collection Rate (%)"
    ],
    "Value": [
        total_customers,
        total_loans,
        total_branches,
        total_repayments,
        round(total_loan_amount, 2),
        round(average_loan_amount, 2),
        round(total_amount_due, 2),
        round(total_amount_paid, 2),
        round(collection_rate, 2)
    ]
})

output_file = os.path.join(
    project_folder,
    "Excel",
    "Banking_Risk_Analysis_Python_Summary.xlsx"
)

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Financial_Summary", index=False)
    loan_status_summary.rename("Number_of_Loans").to_excel(
        writer, sheet_name="Loan_Status"
    )
    loan_type_summary.to_excel(writer, sheet_name="Loan_Type")
    repayment_status_summary.rename("Number_of_Repayments").to_excel(
        writer, sheet_name="Repayment_Status"
    )
    branch_summary.to_excel(writer, sheet_name="Branch_Analysis")

print("\n" + "=" * 55)
print("BANKING RISK ANALYSIS COMPLETED SUCCESSFULLY!")
print("Summary report saved at:")
print(output_file)
print("=" * 55)

print("\n--- CUSTOMER DUPLICATE RECORDS ---")
print(customers[customers.duplicated(keep=False)])

print("\n--- CUSTOMER MISSING VALUES ---")
print(customers[customers.isnull().any(axis=1)])

print("\n--- LOAN MISSING VALUES ---")
print(loans[loans.isnull().any(axis=1)])

print("\n--- UNIQUE LOAN STATUSES ---")
print(loans["Loan_Status"].unique())

print("\n--- UNIQUE REPAYMENT STATUSES ---")
print(repayments["Payment_Status"].unique())

