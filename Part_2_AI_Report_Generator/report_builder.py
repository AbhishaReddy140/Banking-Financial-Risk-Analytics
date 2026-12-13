
from docx import Document
from docx.shared import Inches
from datetime import datetime
import os

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch


def format_value(value):
    """Format KPI values accurately."""

    if hasattr(value, "item"):
        value = value.item()

    if isinstance(value, (int, float)):
        return f"{value:,.2f}" if isinstance(value, float) else f"{value:,}"

    return str(value)


def create_word_report(
    kpi_data,
    ai_summary=None,
    output_folder="Generated_Reports",
    branch_analysis=None
):
    """Create a professional Word report."""

    os.makedirs(output_folder, exist_ok=True)

    document = Document()

    section = document.sections[0]
    section.top_margin = Inches(0.7)
    section.bottom_margin = Inches(0.7)

    title = document.add_heading(
        "BANKING FINANCIAL RISK ANALYTICS REPORT",
        level=0
    )
    title.alignment = 1

    document.add_paragraph(
        f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
    )

    # 1. Financial KPI Analysis
    document.add_heading("1. Financial KPI Analysis", level=1)

    table = document.add_table(rows=1, cols=2)
    table.style = "Table Grid"

    table.rows[0].cells[0].text = "Key Performance Indicator"
    table.rows[0].cells[1].text = "Verified Value"

    for cell in table.rows[0].cells:
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.bold = True

    for key, value in kpi_data.items():
        cells = table.add_row().cells
        cells[0].text = str(key)
        cells[1].text = format_value(value)

    # 2. Overall Banking Performance
    document.add_heading("2. Overall Banking Performance", level=1)

    document.add_paragraph(
        "The dataset contains customer, loan application and repayment "
        "records. The verified KPIs provide an overview of the size of "
        "the customer base, loan portfolio and repayment activity."
    )

    # 3. Branch-wise Loan Analysis
    document.add_heading("3. Branch-wise Loan Analysis", level=1)

    if branch_analysis is not None:

        branch_table = document.add_table(rows=1, cols=3)
        branch_table.style = "Table Grid"

        headers = [
            "Branch Name",
            "Total Loans",
            "Total Loan Amount"
        ]

        for i, header in enumerate(headers):
            branch_table.rows[0].cells[i].text = header

        for _, row in branch_analysis.iterrows():

            cells = branch_table.add_row().cells

            cells[0].text = str(row["Branch_Name"])
            cells[1].text = str(row["Total_Loans"])
            cells[2].text = format_value(row["Total_Loan_Amount"])

    else:
        document.add_paragraph(
            "Branch analysis is not available."
        )

    # 4. Loan Portfolio Observations
    document.add_heading("4. Loan Portfolio Observations", level=1)

    document.add_paragraph(
        "The loan portfolio includes the recorded loan applications "
        "and their associated loan amounts. Further analysis by loan "
        "type, branch and loan status can help identify portfolio "
        "distribution and areas requiring attention."
    )

    # 5. Repayment Performance
    document.add_heading("5. Repayment Performance", level=1)

    document.add_paragraph(
        "The repayment records show the amounts due and amounts paid. "
        "The unpaid repayment balance represents the remaining "
        "difference between amounts due and amounts paid, with "
        "negative differences excluded."
    )

    document.add_paragraph(
        "Loans with unpaid repayments past their due dates are counted "
        "as overdue loans. These figures can support further review "
        "of repayment delays and collection activity."
    )

    # 6. Potential Financial Risks
    document.add_heading("6. Potential Financial Risks", level=1)

    risks = [
        "Unpaid repayment balances require regular monitoring.",
        "Overdue loans may require follow-up and repayment review.",
        "Loan portfolio distribution should be reviewed to identify "
        "potential concentrations.",
        "Data quality and repayment records should be checked regularly."
    ]

    for risk in risks:
        document.add_paragraph(risk, style="List Bullet")

    # 7. Recommendations
    document.add_heading("7. Recommendations", level=1)

    recommendations = [
        "Monitor repayment balances and overdue loans regularly.",
        "Review repayment history to identify delayed payments.",
        "Analyse loans by type, branch and status to understand portfolio distribution.",
        "Follow up on overdue repayments using appropriate collection procedures.",
        "Maintain accurate and regularly updated financial records."
    ]

    for recommendation in recommendations:
        document.add_paragraph(
            recommendation,
            style="List Number"
        )

    document.add_paragraph(
        "Note: This report presents descriptive analysis of the "
        "available dataset. Further investigation is required before "
        "making conclusions about defaults, profitability or "
        "overall financial stability."
    )

    file_path = os.path.join(
        output_folder,
        "Banking_Financial_Risk_Report.docx"
    )

    document.save(file_path)

    return file_path


def create_pdf_report(
    kpi_data,
    ai_summary=None,
    output_folder="Generated_Reports",
    branch_analysis=None
):
    """Create a professional PDF report."""

    os.makedirs(output_folder, exist_ok=True)

    file_path = os.path.join(
        output_folder,
        "Banking_Financial_Risk_Report.pdf"
    )

    document = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch
    )

    styles = getSampleStyleSheet()
    story = []

    # Report title
    story.append(Paragraph(
        "BANKING FINANCIAL RISK ANALYTICS REPORT",
        styles["Title"]
    ))

    story.append(Spacer(1, 12))

    story.append(Paragraph(
        f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
        styles["BodyText"]
    ))

    story.append(Spacer(1, 12))

    # 1. Financial KPI Analysis
    story.append(Paragraph(
        "1. Financial KPI Analysis",
        styles["Heading1"]
    ))

    table_data = [
        ["Key Performance Indicator", "Verified Value"]
    ]

    for key, value in kpi_data.items():
        table_data.append([
            str(key),
            format_value(value)
        ])

    kpi_table = Table(
        table_data,
        repeatRows=1,
        colWidths=[4.8 * inch, 2.0 * inch]
    )

    kpi_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 6),
    ]))

    story.append(kpi_table)
    story.append(Spacer(1, 12))

    # 2. Overall Banking Performance
    story.append(Paragraph(
        "2. Overall Banking Performance",
        styles["Heading1"]
    ))

    story.append(Paragraph(
        "The dataset contains customer, loan application and repayment "
        "records. The verified KPIs provide an overview of the customer "
        "base, loan portfolio and repayment activity.",
        styles["BodyText"]
    ))

    story.append(Spacer(1, 10))

    # 3. Branch-wise Loan Analysis
    story.append(Paragraph(
        "3. Branch-wise Loan Analysis",
        styles["Heading1"]
    ))

    if branch_analysis is not None:

        branch_data = [
            ["Branch Name", "Total Loans", "Total Loan Amount"]
        ]

        for _, row in branch_analysis.iterrows():

            branch_data.append([
                str(row["Branch_Name"]),
                str(row["Total_Loans"]),
                format_value(row["Total_Loan_Amount"])
            ])

        branch_table = Table(
            branch_data,
            repeatRows=1,
            colWidths=[
                2.1 * inch,
                1.0 * inch,
                3.7 * inch
            ]
        )

        branch_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 5),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]))

        story.append(branch_table)

    else:
        story.append(Paragraph(
            "Branch analysis is not available.",
            styles["BodyText"]
        ))

    story.append(Spacer(1, 12))

    # 4. Loan Portfolio Observations
    story.append(Paragraph(
        "4. Loan Portfolio Observations",
        styles["Heading1"]
    ))

    story.append(Paragraph(
        "The loan portfolio includes the recorded loan applications "
        "and their associated loan amounts. Further analysis by loan "
        "type, branch and loan status can help identify portfolio "
        "distribution and areas requiring attention.",
        styles["BodyText"]
    ))

    story.append(Spacer(1, 10))

    # 5. Repayment Performance
    story.append(Paragraph(
        "5. Repayment Performance",
        styles["Heading1"]
    ))

    story.append(Paragraph(
        "The repayment records show amounts due and amounts paid. "
        "The unpaid repayment balance represents the remaining "
        "difference between these amounts, with negative differences "
        "excluded. Loans with unpaid repayments past their due dates "
        "are counted as overdue loans.",
        styles["BodyText"]
    ))

    story.append(Spacer(1, 10))

    # 6. Potential Financial Risks
    story.append(Paragraph(
        "6. Potential Financial Risks",
        styles["Heading1"]
    ))

    risks = [
        "Unpaid repayment balances require regular monitoring.",
        "Overdue loans may require follow-up and repayment review.",
        "Loan portfolio distribution should be reviewed.",
        "Data quality and repayment records should be checked regularly."
    ]

    for risk in risks:
        story.append(Paragraph(
            "• " + risk,
            styles["BodyText"]
        ))

    story.append(Spacer(1, 10))

    # 7. Recommendations
    story.append(Paragraph(
        "7. Recommendations",
        styles["Heading1"]
    ))

    recommendations = [
        "Monitor repayment balances and overdue loans regularly.",
        "Review repayment history to identify delayed payments.",
        "Analyse loans by type, branch and status to understand portfolio distribution.",
        "Follow up on overdue repayments using appropriate collection procedures.",
        "Maintain accurate and regularly updated financial records."
    ]

    for number, recommendation in enumerate(recommendations, start=1):
        story.append(Paragraph(
            f"{number}. {recommendation}",
            styles["BodyText"]
        ))

    story.append(Spacer(1, 12))

    # Report limitation
    story.append(Paragraph(
        "Note: This report presents descriptive analysis of the available "
        "dataset. Further investigation is required before making "
        "conclusions about defaults, profitability or overall financial "
        "stability.",
        styles["Italic"]
    ))

    document.build(story)

    return file_path
