
import streamlit as st

from src.restaurant_database import (
    get_restaurants,
    get_restaurant_menu,
    get_restaurant_counts,
    read_menu_file
)

from src.category_page import color_status
from src.menu_details import render_menu_details
from src.restaurant_logos import get_restaurant_logo


st.set_page_config(
    page_title="Restaurant Explorer",
    page_icon="🍽️",
    layout="wide"
)


if "selected_restaurant" not in st.session_state:
    st.session_state.selected_restaurant = None


restaurants = get_restaurants()


# DATABASE REFRESH BUTTON

with st.sidebar:

    st.divider()

    if st.button(
        "🔄 Refresh Restaurant Database",
        use_container_width=True
    ):

        read_menu_file.clear()
        st.rerun()


# RESTAURANT SELECTION PAGE

if st.session_state.selected_restaurant is None:

    st.title("🍽️ Restaurant Explorer")

    st.caption(
        "Explore restaurant menus and personalized "
        "dietary recommendations."
    )

    total_restaurants = sum(
        len(group) for group in restaurants.values()
    )

    st.metric("Total Restaurants", total_restaurants)

    search = st.text_input(
        "Search Restaurants",
        placeholder="Chick-fil-A, Chipotle, Subway..."
    )

    st.divider()

    for category, names in restaurants.items():

        filtered_names = [
            name for name in names
            if search.lower() in name.lower()
        ]

        if not filtered_names:
            continue

        st.subheader(category)

        columns = st.columns(4)

        for index, restaurant in enumerate(filtered_names):

            with columns[index % 4]:

                with st.container(border=True):

                    # RESTAURANT LOGO

                    logo = get_restaurant_logo(restaurant)

                    if logo:

                        left, center, right = st.columns(
                            [1, 2, 1]
                        )

                        with center:
                            st.image(logo, width=90)

                    st.markdown(f"**{restaurant}**")

                    counts = get_restaurant_counts(
                        restaurant
                    )

                    if counts["total"] > 0:

                        st.caption(
                            f'{counts["total"]} menu items'
                        )

                        st.markdown(
                            f'🟢 {counts["recommended"]} '
                            f'🟡 {counts["conditional"]} '
                            f'🔴 {counts["avoid"]}'
                        )

                    else:

                        st.caption("Menu coming soon")

                    if st.button(
                        "View Menu",
                        key=f"restaurant_{restaurant}",
                        use_container_width=True
                    ):

                        st.session_state.selected_restaurant = (
                            restaurant
                        )

                        st.rerun()

        st.divider()


# INDIVIDUAL RESTAURANT MENU PAGE

else:

    restaurant = st.session_state.selected_restaurant

    if st.button("← Back to Restaurants"):

        st.session_state.selected_restaurant = None

        st.rerun()

    # RESTAURANT HEADER

    logo = get_restaurant_logo(restaurant)

    if logo:

        logo_col, title_col = st.columns([1, 8])

        with logo_col:

            st.image(logo, width=100)

        with title_col:

            st.title(restaurant)

    else:

        st.title(restaurant)

    st.caption(
        "Menu items, dietary classifications "
        "and recommended order modifications."
    )

    menu = get_restaurant_menu(restaurant)

    counts = get_restaurant_counts(restaurant)

    # RESTAURANT STATISTICS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Menu Items", counts["total"])
    col2.metric("Recommended", counts["recommended"])
    col3.metric("Conditional", counts["conditional"])
    col4.metric("Avoid", counts["avoid"])

    st.divider()

    if menu.empty:

        st.info(
            "This restaurant's menu has not "
            "been imported yet."
        )

    else:

        # MENU SEARCH

        search = st.text_input(
            "Search Menu",
            placeholder="Chicken, sandwich, fries..."
        )

        col1, col2 = st.columns(2)

        with col1:

            categories = [
                "All Categories",
                *sorted(
                    menu["Menu Category"].dropna().unique()
                )
            ]

            category = st.selectbox(
                "Menu Category",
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

        filtered = menu.copy()

        # SEARCH FILTER

        if search:

            filtered = filtered[
                filtered["Menu Item"].str.contains(
                    search,
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        # CATEGORY FILTER

        if category != "All Categories":

            filtered = filtered[
                filtered["Menu Category"] == category
            ]

        # DIETARY STATUS FILTER

        if status != "All Foods":

            filtered = filtered[
                filtered["Status"] == status
            ]

        # MENU RECOMMENDATIONS

        st.subheader("Menu Recommendations")

        st.caption(f"{len(filtered)} menu items found")

        display_columns = [
            "Menu Item",
            "Menu Category",
            "Status",
            "Potential Triggers",
            "Recommendation",
            "Order Modifications"
        ]

        if filtered.empty:

            st.info("No matching menu items found.")

        else:

            # RESTAURANT MENU TABLE

            st.dataframe(
                filtered[display_columns].style.map(
                    color_status,
                    subset=["Status"]
                ),
                use_container_width=True,
                hide_index=True,
                height=600
            )

            # INDIVIDUAL MENU ITEM DETAILS

            render_menu_details(filtered)

    st.divider()

    st.caption(
        "Restaurant ingredients and preparation methods "
        "may change. Dietary ratings are provisional "
        "and do not guarantee individual tolerance."
    )
