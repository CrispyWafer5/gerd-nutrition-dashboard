
import streamlit as st

from src.food_database import (
    load_foods,
    get_food_counts
)


st.set_page_config(
    page_title="GERD Nutrition Dashboard",
    page_icon="🥗",
    layout="wide"
)


st.title("GERD Nutrition Dashboard")

st.caption(
    "Personal Nutrition and Dietary Management"
)


foods = load_foods()
counts = get_food_counts()


col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Foods", counts["total"])
col2.metric("Recommended", counts["recommended"])
col3.metric("Conditional", counts["conditional"])
col4.metric("Avoid", counts["avoid"])


st.divider()

st.subheader("Food Search")

search = st.text_input(
    "Search for a food",
    placeholder="Chicken, Doritos, salmon, ketchup..."
)


col1, col2 = st.columns(2)

categories = [
    "All Categories",
    *sorted(foods["Category"].dropna().unique())
]

with col1:
    category = st.selectbox(
        "Food Category",
        categories
    )

with col2:
    status = st.selectbox(
        "Dietary Status",
        [
            "All Foods",
            "Recommended",
            "Conditional",
            "Avoid"
        ]
    )


filtered = foods.copy()

if search:
    filtered = filtered[
        filtered["Food"].str.contains(
            search,
            case=False,
            na=False,
            regex=False
        )
    ]

if category != "All Categories":
    filtered = filtered[
        filtered["Category"] == category
    ]

if status != "All Foods":
    filtered = filtered[
        filtered["Status"] == status
    ]


def color_status(value):
    colors = {
        "Recommended": "#15803d",
        "Conditional": "#b45309",
        "Avoid": "#b91c1c"
    }

    color = colors.get(value, "#808080")

    return (
        f"background-color: {color}; "
        "color: white; font-weight: bold;"
    )


st.subheader("Food Database")

st.caption(f"{len(filtered)} foods found")

if filtered.empty:
    st.info("No foods found in the database.")
else:
    display_columns = [
        "Food",
        "Category",
        "Status",
        "Potential Triggers",
        "Recommendation"
    ]

    st.dataframe(
        filtered[display_columns].style.map(
            color_status,
            subset=["Status"]
        ),
        use_container_width=True,
        hide_index=True
    )


st.divider()

st.caption(
    "Dietary classifications are general guidance "
    "and personal preferences, not medical advice "
    "or guarantees of food tolerance."
)
