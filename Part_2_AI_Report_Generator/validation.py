
import pandas as pd

REQUIRED_COLUMNS = {
    "Customer_Details": [
        "Customer_ID",
        "Branch_ID"
    ],

    "Loan_Applications": [
        "Loan_ID",
        "Customer_ID",
        "Loan_Amount",
        "Loan_Status",
        "Branch_ID"
    ],

    "Repayment_History": [
        "Repayment_ID",
        "Loan_ID",
        "Due_Date",
        "Amount_Due",
        "Amount_Paid"
    ],

    "Branch_Details": [
        "Branch_ID",
        "Branch_Name"
    ]
}


def validate_excel(uploaded_file):

    try:
        uploaded_file.seek(0)

        excel_file = pd.ExcelFile(uploaded_file)

        sheets = excel_file.sheet_names

        missing_sheets = [
            sheet for sheet in REQUIRED_COLUMNS
            if sheet not in sheets
        ]

        if missing_sheets:
            return False, f"Missing Sheets: {missing_sheets}"

        for sheet, required_columns in REQUIRED_COLUMNS.items():

            df = pd.read_excel(
                excel_file,
                sheet_name=sheet
            )

            if df.empty:
                return False, f"The sheet '{sheet}' is empty."

            missing_columns = [
                column for column in required_columns
                if column not in df.columns
            ]

            if missing_columns:
                return False, (
                    f"Missing columns in '{sheet}': "
                    f"{missing_columns}"
                )

        return True, "Validation Successful: All required sheets and columns are present."

    except Exception as error:
        return False, f"Unable to read Excel workbook: {error}"


def load_data(uploaded_file):

    uploaded_file.seek(0)

    data = {}

    for sheet in REQUIRED_COLUMNS:

        data[sheet] = pd.read_excel(
            uploaded_file,
            sheet_name=sheet
        )

    return data
