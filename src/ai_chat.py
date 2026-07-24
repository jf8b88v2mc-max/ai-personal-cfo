import os

import pandas as pd
from openai import OpenAI


def answer_with_ai(
    question: str,
    summary: dict,
    budget_comparison: pd.DataFrame,
    largest_expenses: pd.DataFrame,
) -> str:
    """Answer a financial question using the OpenAI API."""

    if not os.getenv("OPENAI_API_KEY"):
        return "The OPENAI_API_KEY environment variable has not been set."

    client = OpenAI()

    budget_text = budget_comparison.to_string(
        index=False,
    )

    expenses_text = largest_expenses.to_string(
        index=False,
    )

    prompt = f"""
You are a careful personal finance assistant.

Answer the user's question using only the financial data supplied below.
Do not invent figures.
Explain any assumptions.
Keep the answer concise and practical.

Financial summary:
{summary}

Budget versus actual:
{budget_text}

Largest expenses:
{expenses_text}

User question:
{question}
"""

    try:
        response = client.responses.create(
            model="gpt-5-mini",
            input=prompt,
        )

        return response.output_text

    except Exception as error:
        return f"Unable to generate an AI response: {error}"