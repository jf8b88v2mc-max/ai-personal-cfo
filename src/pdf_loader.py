import io
import re

import pandas as pd
import pdfplumber


TRANSACTION_PATTERN = re.compile(
    r"^(\d{1,2}\s+[A-Za-z]{3}\s+\d{4})\s+(.+?)\s+(-?\s*\$[\d,]+\.\d{2})$"
)


def extract_pdf_text(uploaded_file) -> str:
    """Extract text from an uploaded text-based PDF."""

    pdf_bytes = uploaded_file.getvalue()
    pages = []

    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            text = page.extract_text()

            if text:
                pages.append(text)

    return "\n".join(pages)


def parse_pdf_transactions(uploaded_file) -> pd.DataFrame:
    """Parse transaction lines from a Commonwealth Bank statement."""

    text = extract_pdf_text(uploaded_file)
    transactions = []

    for raw_line in text.splitlines():
        line = " ".join(raw_line.split())
        match = TRANSACTION_PATTERN.match(line)

        if not match:
            continue

        date_text, description, amount_text = match.groups()

        amount = float(
            amount_text
            .replace("$", "")
            .replace(",", "")
            .replace(" ", "")
        )

        transactions.append(
            {
                "Date": pd.to_datetime(
                    date_text,
                    format="%d %b %Y",
                ),
                "Description": description.strip(),
                "Amount": amount,
            }
        )

    return pd.DataFrame(transactions)