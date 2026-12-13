# Banking Financial Risk Analytics

## Project Overview

The Banking Financial Risk Analytics project analyses banking customer, loan application and repayment data using Python, Excel, Power BI and AI-powered reporting.

The project provides financial KPIs, repayment analysis, an interactive dashboard and automated Word and PDF report generation.

## Project Objectives

- Analyse customer and loan information.
- Calculate important banking financial KPIs.
- Monitor unpaid repayment balances and overdue loans.
- Generate AI-powered financial summaries.
- Answer financial questions using a local AI model.
- Generate professional Word and PDF reports.

## Technologies Used

- Python 3.12
- Pandas
- NumPy
- Excel
- Power BI
- Streamlit
- Ollama
- Qwen 2.5 (3B)
- python-docx
- ReportLab
- Matplotlib

## Project Structure

```text
Banking-Financial-Risk-Analytics/
│
├── Documentation/
├── Excel/
├── Generated_Reports/
├── Part_2_AI_Report_Generator/
│   ├── app.py
│   ├── validation.py
│   ├── analysis.py
│   ├── ai_report.py
│   ├── report_builder.py
│   ├── test_analysis.py
│   └── requirements.txt
│
├── PowerBI/
├── Python/
├── .gitignore
└── README.md
```

## Part 1: Banking Data Analysis

- Banking data generation and preparation.
- Excel data cleaning and validation.
- Customer, loan, repayment and branch analysis.
- Financial KPI calculations.
- Banking Financial Risk Analytics dashboard in Power BI.

## Part 2: AI-Powered Financial Analysis and Report Generator

The Streamlit application provides:

1. Excel workbook upload and validation.
2. Banking sheet summaries.
3. Financial KPI calculations.
4. AI executive summary generation.
5. Natural-language financial question answering.
6. Word report generation.
7. PDF report generation.

## Financial KPIs

The application calculates:

- Total Customers
- Total Loans
- Total Loan Amount
- Total Repayment Received
- Unpaid Repayment Balance
- Overdue Loans

## Installation and Setup

### 1. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install project dependencies

```powershell
python -m pip install -r .\Part_2_AI_Report_Generator\requirements.txt
```

### 3. Install and prepare the local AI model

Install Ollama and download the Qwen model:

```powershell
ollama pull qwen2.5:3b
```

### 4. Run the Streamlit application

From the main project directory:

```powershell
python -m streamlit run .\Part_2_AI_Report_Generator\app.py
```

Open the local URL displayed in the terminal.

Upload the final banking Excel workbook to begin the analysis.

## Automated Testing

Run the KPI unit tests:

```powershell
python -m unittest discover -s .\Part_2_AI_Report_Generator -p "test_*.py" -v
```

The five automated KPI tests have passed successfully.

## Generated Reports

The application generates:

- Banking_Financial_Risk_Report.docx
- Banking_Financial_Risk_Report.pdf

Both reports contain verified financial KPIs, banking observations, potential financial risks, recommendations and a descriptive-analysis note.

## Important Note

This project presents descriptive analysis of the available banking dataset. Further investigation is required before making conclusions about defaults, profitability or overall financial stability.

## Conclusion

The Banking Financial Risk Analytics project demonstrates how Python, Excel, Power BI and local AI tools can be integrated to analyse banking data, monitor financial indicators and generate professional analytical reports.
## Power BI Dashboard Pages

The Power BI dashboard includes three analytical pages:

1. Executive Financial Overview
2. Loan Portfolio Analysis
3. Repayment and Risk Analysis

These pages help monitor banking performance, loan distribution and repayment risks.
