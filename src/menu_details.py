
import pandas as pd
import streamlit as st


# FORMAT DATABASE VALUES

def format_value(value, unit=""):

    if pd.isna(value):

        return "Not available"

    if isinstance(value, (int, float)):

        return f"{value:g}{unit}"

    return str(value)


# DISPLAY DIETARY STATUS

def display_status(status):

    if status == "Recommended":

        st.success(
            "Recommended — provisionally lower-risk"
        )

    elif status == "Conditional":

        st.warning(
            "Conditional — review potential triggers"
        )

    elif status == "Avoid":

        st.error(
            "Avoid — dietary restrictions identified"
        )

    else:

        st.info("Classification unavailable")


# DISPLAY MENU ITEM DETAILS

def render_menu_details(menu):

    if menu.empty:

        return

    st.divider()

    st.subheader("Menu Item Details")

    selected_index = st.selectbox(

        "Select a menu item",

        options=menu.index.tolist(),

        format_func=lambda index: str(
            menu.loc[index, "Menu Item"]
        ),

        key="menu_item_details"
    )

    item = menu.loc[selected_index]

    st.header(item["Menu Item"])

    status = item.get(
        "Status", "Conditional"
    )

    display_status(status)

    # CLASSIFICATION INFORMATION

    st.subheader("Dietary Classification")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Original Classification",
            item.get("Original Status", status)
        )

    with col2:

        st.metric(
            "Personalized Rule Result",
            item.get("Personalized Status", status)
        )

    st.caption(
        "Personalized results reflect detected "
        "ingredients and do not override existing "
        "menu restrictions."
    )

    # INGREDIENT VERIFICATION

    verification = item.get(
        "Verification Status",
        "Incomplete ingredient information"
    )

    st.warning(
        f"Ingredient Verification: {verification}"
    )

    # NUTRITION INFORMATION

    st.divider()

    st.subheader("Nutrition Information")

    st.write(
        "**Serving Size:**",
        format_value(
            item.get("Serving Size")
        )
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Calories",
        format_value(
            item.get("Calories")
        )
    )

    col2.metric(
        "Total Fat",
        format_value(
            item.get("Total Fat (g)"), " g"
        )
    )

    col3.metric(
        "Saturated Fat",
        format_value(
            item.get("Saturated Fat (g)"), " g"
        )
    )

    col4, col5 = st.columns(2)

    col4.metric(
        "Protein",
        format_value(
            item.get("Protein (g)"), " g"
        )
    )

    col5.metric(
        "Carbohydrates",
        format_value(
            item.get("Carbohydrates (g)"), " g"
        )
    )

    # INGREDIENTS

    st.divider()

    st.subheader("Ingredients")

    st.write(
        format_value(
            item.get("Ingredients")
        )
    )

    # POTENTIAL TRIGGERS

    st.subheader("Potential GERD Triggers")

    st.write(
        format_value(
            item.get("Potential Triggers")
        )
    )

    # RECOMMENDATIONS

    st.subheader("Dietary Recommendation")

    st.write(
        format_value(
            item.get("Recommendation")
        )
    )

    # ORDER MODIFICATIONS

    st.subheader("Recommended Order Modifications")

    st.write(
        format_value(
            item.get("Order Modifications")
        )
    )

    # PERSONAL DIETARY INFORMATION

    st.divider()

    st.subheader("Personal Dietary Information")

    allowed = item.get(
        "Allowed Ingredients", ""
    )

    notes = item.get(
        "Personal Notes", ""
    )

    if pd.notna(allowed) and str(allowed).strip():

        st.success(
            f"Detected Allowed Ingredients: {allowed}"
        )

    else:

        st.caption(
            "No configured allowed ingredients "
            "were identified."
        )

    if pd.notna(notes) and str(notes).strip():

        st.info(notes)

    else:

        st.caption(
            "No additional personal dietary notes."
        )

    # DATA SOURCE

    st.divider()

    with st.expander("Data Source and Verification"):

        st.write(
            "**Source:**",
            format_value(
                item.get("Source")
            )
        )

        st.write(
            "**Last Verified:**",
            format_value(
                item.get("Last Verified")
            )
        )

        st.write(
            "**Verification Status:**",
            verification
        )

        st.caption(
            "Restaurant ingredients and nutrition "
            "information may change. Recommended "
            "classifications do not guarantee "
            "individual GERD tolerance."
        )
