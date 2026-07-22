import pandas as pd

CATEGORY_RULES = {
    "Groceries": [
        "WOOLWORTHS",
        "COLES",
        "ALDI",
        "IGA"
    ],

    "Transport": [
        "UBER",
        "SHELL",
        "BP"
    ],

    "Utilities": [
        "AGL",
        "ORIGIN"
    ],

    "Travel": [
        "QANTAS",
        "AIRBNB BOOKING"
    ],

    "Property Maintenance": [
        "BUNNINGS"
    ],

    "Income": [
        "AIRBNB PAYOUT",
        "RENTAL INCOME"
    ]
}


def assign_category(description):

    description = description.upper()

    for category, keywords in CATEGORY_RULES.items():

        for keyword in keywords:

            if keyword in description:
                return category

    return "Other"


def categorise_transactions(df):

    df = df.copy()

    df["Category"] = df["Description"].apply(assign_category)

    return df