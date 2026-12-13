import unittest
import pandas as pd

from analysis import calculate_kpis


class TestBankingKPIs(unittest.TestCase):

    def setUp(self):

        self.data = {
            "Customer_Details": pd.DataFrame({
                "Customer_ID": ["C001", "C002", "C001"]
            }),

            "Loan_Applications": pd.DataFrame({
                "Loan_ID": ["L001", "L002"],
                "Loan_Amount": [100000, 200000]
            }),

            "Repayment_History": pd.DataFrame({
                "Loan_ID": ["L001", "L001"],
                "Due_Date": ["2024-01-01", "2024-02-01"],
                "Amount_Due": [1000, 1000],
                "Amount_Paid": [1000, 500]
            })
        }

    def test_total_customers(self):
        result = calculate_kpis(self.data)
        self.assertEqual(result["Total Customers"], 2)

    def test_total_loans(self):
        result = calculate_kpis(self.data)
        self.assertEqual(result["Total Loans"], 2)

    def test_total_loan_amount(self):
        result = calculate_kpis(self.data)
        self.assertEqual(result["Total Loan Amount"], 300000)

    def test_total_repayment(self):
        result = calculate_kpis(self.data)
        self.assertEqual(result["Total Repayment Received"], 1500)

    def test_unpaid_balance(self):
        result = calculate_kpis(self.data)
        self.assertEqual(result["Unpaid Repayment Balance"], 500)


if __name__ == "__main__":
    unittest.main()