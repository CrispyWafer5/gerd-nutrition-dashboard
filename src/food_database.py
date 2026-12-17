
from pathlib import Path

import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
FOOD_FILE = DATA_DIR / "foods.xlsx"


@st.cache_data
def load_foods():
    if not FOOD_FILE.exists():
        return pd.DataFrame(columns=[
            "Food",
            "Category",
            "Subcategory",
            "Status",
            "Potential Triggers",
            "Recommendation",
            "Personal Trigger",
            "Serving Size",
            "Calories",
            "Total Fat (g)",
            "Protein (g)",
            "Carbohydrates (g)",
            "Source"
        ])

    return pd.read_excel(FOOD_FILE)


def search_foods(query):
    foods = load_foods()

    return foods[
        foods["Food"].str.contains(
            query,
            case=False,
            na=False,
            regex=False
        )
    ]


def get_category(category):
    foods = load_foods()

    return foods[foods["Category"] == category]


def get_status(status):
    foods = load_foods()

    return foods[foods["Status"] == status]


def get_food_counts():
    foods = load_foods()

    return {
        "total": len(foods),
        "recommended": len(
            foods[foods["Status"] == "Recommended"]
        ),
        "conditional": len(
            foods[foods["Status"] == "Conditional"]
        ),
        "avoid": len(
            foods[foods["Status"] == "Avoid"]
        )
    }
