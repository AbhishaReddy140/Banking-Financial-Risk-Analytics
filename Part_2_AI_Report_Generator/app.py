
import streamlit as st

from validation import validate_excel, load_data
from analysis import (
    calculate_kpis,
    generate_insights,
    calculate_branch_analysis
)
from ai_report import (
    generate_ai_summary,
    answer_financial_question
)
from report_builder import (
    create_word_report,
    create_pdf_report
)


st.set_page_config(
    page_title="Banking Financial Risk Analytics",
    layout="wide"
)

st.title("BANKING FINANCIAL RISK ANALYTICS")
st.write("AI-Powered Financial Analysis and Report Generator")


uploaded_file = st.file_uploader(
    "Upload Banking Excel Workbook",
    type=["xlsx"]
)


if uploaded_file is not None:

    is_valid, message = validate_excel(uploaded_file)

    if is_valid:

        st.success(message)

        data = load_data(uploaded_file)

        st.header("Sheet Summary")

        for sheet_name, df in data.items():

            st.subheader(sheet_name)
            st.write(f"Total Records: {len(df)}")
            st.dataframe(df.head())

        # Financial KPIs
        st.header("Financial KPIs")

        kpis = calculate_kpis(data)
        branch_analysis = calculate_branch_analysis(data)

        for key, value in kpis.items():

            st.metric(
                key,
                f"{value:,.2f}" if isinstance(value, (int, float)) else value
            )

        # Branch Analysis
        st.header("Branch-wise Loan Analysis")
        st.dataframe(branch_analysis)

        st.divider()

        # Financial Insights
        st.header("Financial Insights and Recommendations")

        insights = generate_insights(data)

        for index, insight in enumerate(insights, start=1):
            st.write(f"{index}. {insight}")

        st.subheader("Management Recommendations")

        recommendations = [
            "Review rejected and pending loan applications.",
            "Monitor loan distribution across different loan types.",
            "Review loan activity at branches with high loan volumes.",
            "Investigate late, missed and partial repayments.",
            "Monitor the difference between total amounts due and paid."
        ]

        for index, recommendation in enumerate(recommendations, start=1):
            st.write(f"{index}. {recommendation}")

        st.divider()

        # AI Executive Summary
        st.header("AI Executive Summary")

        if st.button("Generate AI Executive Summary"):

            with st.spinner("AI is analyzing banking data..."):

                st.session_state.ai_summary = generate_ai_summary(kpis)

        if "ai_summary" in st.session_state:
            st.write(st.session_state.ai_summary)

        st.divider()

        # Financial Questions
        st.header("Ask a Financial Question")

        question = st.text_input(
            "Enter your question about the banking data"
        )

        if st.button("Get AI Answer"):

            if question.strip():

                with st.spinner("Generating answer..."):

                    answer = answer_financial_question(
                        question,
                        kpis
                    )

                st.write(answer)

            else:
                st.warning("Please enter a question.")

        st.divider()

        # Word Report
        st.header("Generate Word Report")

        if st.button("Create Word Report"):

            word_path = create_word_report(
                kpis,
                st.session_state.get("ai_summary"),
                branch_analysis=branch_analysis
            )

            with open(word_path, "rb") as file:

                st.download_button(
                    label="Download Word Report",
                    data=file,
                    file_name="Banking_Financial_Risk_Report.docx"
                )

        st.divider()

        # PDF Report
        st.header("Generate PDF Report")

        if st.button("Create PDF Report"):

            pdf_path = create_pdf_report(
                kpis,
                branch_analysis=branch_analysis
            )

            with open(pdf_path, "rb") as file:

                st.download_button(
                    label="Download PDF Report",
                    data=file,
                    file_name="Banking_Financial_Risk_Report.pdf"
                )

    else:
        st.error(message)
