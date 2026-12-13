
import pandas as pd


def calculate_kpis(data):

    customers_df = data["Customer_Details"]
    loans_df = data["Loan_Applications"]
    repayment_df = data["Repayment_History"]

    total_customers = customers_df["Customer_ID"].nunique()

    total_loans = loans_df["Loan_ID"].nunique()

    total_loan_amount = loans_df["Loan_Amount"].sum()

    total_repayment = repayment_df["Amount_Paid"].sum()

    unpaid_balance = (
        repayment_df["Amount_Due"] - repayment_df["Amount_Paid"]
    ).clip(lower=0).sum()

    repayment_df["Due_Date"] = pd.to_datetime(
        repayment_df["Due_Date"],
        errors="coerce"
    )

    today = pd.Timestamp.today().normalize()

    overdue_loans = repayment_df[
        (repayment_df["Due_Date"] < today)
        &
        (repayment_df["Amount_Paid"] < repayment_df["Amount_Due"])
    ]["Loan_ID"].nunique()

    return {
        "Total Customers": total_customers,
        "Total Loans": total_loans,
        "Total Loan Amount": total_loan_amount,
        "Total Repayment Received": total_repayment,
        "Unpaid Repayment Balance": unpaid_balance,
        "Overdue Loans": overdue_loans
    }
def generate_insights(data):

    loans_df = data["Loan_Applications"]
    repayment_df = data["Repayment_History"]

    insights = []

    # 1. Loan status summary
    status_counts = loans_df["Loan_Status"].value_counts()

    for status, count in status_counts.items():
        insights.append(
            f"{status} loans: {count}"
        )

    # 2. Loan type summary
    type_counts = loans_df["Loan_Type"].value_counts()

    for loan_type, count in type_counts.items():
        insights.append(
            f"{loan_type} loans: {count}"
        )

    # 3. Branch with the highest number of loans
    branch_counts = loans_df["Branch_ID"].value_counts()

    top_branch = branch_counts.idxmax()

    insights.append(
        f"Branch {top_branch} has the highest number "
        f"of loans: {branch_counts.max()}"
    )

    # 4. Repayment status summary
    repayment_status = repayment_df["Payment_Status"].value_counts()

    for status, count in repayment_status.items():
        insights.append(
            f"{status} repayments: {count}"
        )

    # 5. Repayment amount comparison
    total_due = repayment_df["Amount_Due"].sum()
    total_paid = repayment_df["Amount_Paid"].sum()

    insights.append(
        f"Total amount due: {total_due:,.2f}; "
        f"total amount paid: {total_paid:,.2f}"
    )

    return insights

def calculate_branch_analysis(data):

    branches_df = data["Branch_Details"]
    loans_df = data["Loan_Applications"]

    branch_summary = loans_df.groupby("Branch_ID").agg(
        Total_Loans=("Loan_ID", "nunique"),
        Total_Loan_Amount=("Loan_Amount", "sum")
    ).reset_index()

    branch_summary = branches_df.merge(
        branch_summary,
        on="Branch_ID",
        how="left"
    )

    branch_summary["Total_Loans"] = (
        branch_summary["Total_Loans"].fillna(0).astype(int)
    )

    branch_summary["Total_Loan_Amount"] = (
        branch_summary["Total_Loan_Amount"].fillna(0)
    )

    return branch_summary