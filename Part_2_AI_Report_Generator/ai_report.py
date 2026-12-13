
import ollama


def generate_ai_summary(kpi_data):

    prompt = f"""
You are a professional banking financial risk analyst.

Verified banking KPIs:
{kpi_data}

IMPORTANT:
- Do not write any numbers, percentages, dates, amounts, or numerical claims in the report.
- Do not calculate, estimate, convert, or modify numbers.
- Do not invent percentages, currencies, trends, or financial facts.
- Do not claim repayment performance is improving or declining.
- Do not describe the entire loan portfolio as overdue.
- Discuss only risks directly supported by the available KPIs.
- Do not assume loan concentration, borrower defaults, economic causes, or regulatory consequences.
- Do not recommend legal action or claim that the bank's performance is improving or declining.
- Refer readers to the verified KPI table for exact figures.

Write a professional report using these sections:

1. Overall Banking Performance
2. Loan Portfolio Observations
3. Repayment Performance
4. Potential Financial Risks
5. Recommendations

Use clear, simple professional language.
"""

    try:
        response = ollama.chat(
            model="qwen2.5:3b",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response["message"]["content"]

    except Exception as error:
        return f"AI summary could not be generated: {error}"


def answer_financial_question(question, kpi_data):

    prompt = f"""
You are a banking financial analysis assistant.

Verified banking KPIs:
{kpi_data}

User question:
{question}

Rules:
- Use only the supplied KPI information.
- Preserve numerical values exactly if you mention them.
- Never invent currencies, figures, or percentages.
- Do not guess missing information.
- If the answer is unavailable, explain that.

Give a clear and concise answer.
"""

    try:
        response = ollama.chat(
            model="qwen2.5:3b",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response["message"]["content"]

    except Exception as error:
        return f"Answer could not be generated: {error}"
