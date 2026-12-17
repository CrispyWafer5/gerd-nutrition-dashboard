
import streamlit as st

from src.food_database import get_category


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


def render_category(category, icon):

    st.set_page_config(
        page_title=f"{category} | GERD Dashboard",
        page_icon=icon,
        layout="wide"
    )

    st.title(f"{icon} {category}")

    st.caption(
        "Explore dietary recommendations, potential "
        "triggers and preparation guidelines."
    )

    foods = get_category(category)

    recommended = foods[
        foods["Status"] == "Recommended"
    ]

    conditional = foods[
        foods["Status"] == "Conditional"
    ]

    avoid = foods[
        foods["Status"] == "Avoid"
    ]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Foods", len(foods))
    col2.metric("Recommended", len(recommended))
    col3.metric("Conditional", len(conditional))
    col4.metric("Avoid", len(avoid))

    st.divider()

    col1, col2 = st.columns([2, 1])

    with col1:
        search = st.text_input(
            "Search Foods",
            placeholder=f"Search {category.lower()}..."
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

    subcategories = [
        "All Subcategories",
        *sorted(
            foods["Subcategory"].dropna().unique()
        )
    ]

    subcategory = st.selectbox(
        "Subcategory",
        subcategories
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

    if status != "All Foods":
        filtered = filtered[
            filtered["Status"] == status
        ]

    if subcategory != "All Subcategories":
        filtered = filtered[
            filtered["Subcategory"] == subcategory
        ]

    st.divider()

    st.subheader("Food Recommendations")

    st.caption(f"{len(filtered)} foods found")

    if filtered.empty:
        st.info("No matching foods found.")

    else:
        display_columns = [
            "Food",
            "Subcategory",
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
            hide_index=True,
            height=600
        )

    st.divider()

    st.caption(
        "Dietary classifications are provisional "
        "guidelines, not guarantees of food tolerance. "
        "Follow your healthcare provider's advice."
    )
