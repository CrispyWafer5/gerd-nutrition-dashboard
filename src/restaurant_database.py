
from pathlib import Path

import pandas as pd
import streamlit as st

from src.menu_classifier import classify_restaurant_menu


# DATABASE LOCATION

BASE_DIR = Path(__file__).resolve().parent.parent

MENU_FILE = BASE_DIR / "data" / "restaurant_menus.xlsx"


# RESTAURANT CATEGORIES

RESTAURANTS = {

    "Fast Food": [
        "Chick-fil-A",
        "Raising Cane's",
        "Culver's",
        "McDonald's",
        "Whataburger"
    ],

    "Fast Casual": [
        "Chipotle",
        "CAVA",
        "Jersey Mike's",
        "Panda Express",
        "Jimmy John's",
        "Subway"
    ],

    "Sit-Down": [
        "Texas Roadhouse",
        "Outback Steakhouse",
        "Chili's",
        "Buffalo Wild Wings",
        "BJ's Restaurant",
        "Olive Garden",
        "LongHorn Steakhouse",
        "Miller's Ale House"
    ],

    "Coffee, Convenience & Pizza": [
        "Wawa",
        "Starbucks",
        "Dunkin'",
        "Publix Deli",
        "Domino's"
    ]
}


# DATABASE COLUMNS

MENU_COLUMNS = [
    "Restaurant",
    "Menu Item",
    "Menu Category",
    "Status",
    "Ingredients",
    "Potential Triggers",
    "Recommendation",
    "Order Modifications",
    "Serving Size",
    "Calories",
    "Total Fat (g)",
    "Saturated Fat (g)",
    "Protein (g)",
    "Carbohydrates (g)",
    "Source",
    "Last Verified"
]


# READ EXCEL DATABASE

@st.cache_data
def read_menu_file(last_modified):

    return pd.read_excel(MENU_FILE)


# LOAD ORIGINAL MENU DATABASE

def load_menus():

    if not MENU_FILE.exists():

        return pd.DataFrame(
            columns=MENU_COLUMNS
        )

    last_modified = MENU_FILE.stat().st_mtime_ns

    return read_menu_file(last_modified)


# GET RESTAURANT CATEGORIES

def get_restaurants():

    return RESTAURANTS


# GET ORIGINAL RESTAURANT MENU

def get_original_restaurant_menu(restaurant):

    menus = load_menus()

    return menus[
        menus["Restaurant"] == restaurant
    ].copy()


# GET PERSONALIZED RESTAURANT MENU

def get_restaurant_menu(restaurant):

    menu = get_original_restaurant_menu(
        restaurant
    )

    if menu.empty:

        return menu

    return classify_restaurant_menu(menu)


# GET RESTAURANT CLASSIFICATION COUNTS

def get_restaurant_counts(restaurant):

    menu = get_restaurant_menu(restaurant)

    return {
        "total": len(menu),

        "recommended": int(
            (menu["Status"] == "Recommended").sum()
        ),

        "conditional": int(
            (menu["Status"] == "Conditional").sum()
        ),

        "avoid": int(
            (menu["Status"] == "Avoid").sum()
        )
    }


# GET ALL PERSONALIZED MENUS

def get_all_personalized_menus():

    menus = load_menus()

    if menus.empty:

        return menus

    return classify_restaurant_menu(menus)
