
import pandas as pd

from src.restaurant_database import load_menus


# REQUIRED DATABASE FIELDS

NUTRITION_COLUMNS = [
    "Calories",
    "Total Fat (g)",
    "Saturated Fat (g)",
    "Protein (g)",
    "Carbohydrates (g)"
]


# CHECK FOR MISSING INFORMATION

def is_missing(value):

    if pd.isna(value):
        return True

    text = str(value).strip().lower()

    missing_phrases = [
        "not verified",
        "unverified",
        "not available",
        "unknown",
        "not provided",
        "not published"
    ]

    if text in ["", "nan", "none", "n/a", "tbd"]:
        return True

    return any(
        phrase in text
        for phrase in missing_phrases
    )


# AUDIT RESTAURANT DATABASE

def audit_restaurant_database():

    menus = load_menus().copy()

    menus["Missing Ingredients"] = (
        menus["Ingredients"].apply(is_missing)
    )

    menus["Missing Nutrition"] = (
        menus[NUTRITION_COLUMNS]
        .apply(lambda column: column.map(is_missing))
        .any(axis=1)
    )

    menus["Missing Source"] = (
        menus["Source"].apply(is_missing)
    )

    menus["Missing Verification Date"] = (
        menus["Last Verified"].apply(is_missing)
    )

    menus["Duplicate Entry"] = (
        menus.duplicated(
            subset=["Restaurant", "Menu Item"],
            keep=False
        )
    )

    quality_columns = [
        "Missing Ingredients",
        "Missing Nutrition",
        "Missing Source",
        "Missing Verification Date",
        "Duplicate Entry"
    ]

    menus["Issues Found"] = (
        menus[quality_columns].sum(axis=1)
    )

    menus["Completeness Score"] = (
        (1 - menus["Issues Found"] / len(quality_columns))
        * 100
    ).round(1)

    return menus


# OVERALL DATABASE SUMMARY

def get_quality_summary():

    audit = audit_restaurant_database()

    return {
        "total_items": len(audit),

        "total_restaurants": (
            audit["Restaurant"].nunique()
        ),

        "missing_ingredients": int(
            audit["Missing Ingredients"].sum()
        ),

        "missing_nutrition": int(
            audit["Missing Nutrition"].sum()
        ),

        "missing_sources": int(
            audit["Missing Source"].sum()
        ),

        "missing_verification_dates": int(
            audit["Missing Verification Date"].sum()
        ),

        "duplicate_entries": int(
            audit["Duplicate Entry"].sum()
        ),

        "complete_items": int(
            (audit["Issues Found"] == 0).sum()
        ),

        "completeness_score": round(
            audit["Completeness Score"].mean(), 1
        ) if not audit.empty else 0.0
    }


# QUALITY SUMMARY BY RESTAURANT

def get_restaurant_quality():

    audit = audit_restaurant_database()

    summary = audit.groupby("Restaurant").agg(

        Total_Items=("Menu Item", "size"),

        Missing_Ingredients=(
            "Missing Ingredients", "sum"
        ),

        Missing_Nutrition=(
            "Missing Nutrition", "sum"
        ),

        Missing_Sources=(
            "Missing Source", "sum"
        ),

        Missing_Verification=(
            "Missing Verification Date", "sum"
        ),

        Duplicate_Entries=(
            "Duplicate Entry", "sum"
        ),

        Completeness=(
            "Completeness Score", "mean"
        )
    ).reset_index()

    summary["Completeness"] = (
        summary["Completeness"].round(1)
    )

    return summary.sort_values(
        "Completeness",
        ascending=True
    )
