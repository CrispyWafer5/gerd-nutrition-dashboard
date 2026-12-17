
import pandas as pd

from src.food_classifier import (
    classify_food,
    normalize_text,
    contains_ingredient
)

from src.settings_manager import load_settings


STATUS_PRIORITY = {
    "Recommended": 0,
    "Conditional": 1,
    "Avoid": 2
}


# CHECK CLASSIFICATION PRIORITY

def get_stricter_status(original, personalized):

    if original not in STATUS_PRIORITY:
        original = "Conditional"

    if personalized not in STATUS_PRIORITY:
        personalized = "Conditional"

    if STATUS_PRIORITY[personalized] > STATUS_PRIORITY[original]:

        return personalized

    return original


# COMBINE TEXT WITHOUT DUPLICATES

def combine_text(*values):

    results = []

    for value in values:

        text = normalize_text(value)

        if text and text not in results:

            results.append(text)

    return "; ".join(results)


# CHECK INGREDIENT AVAILABILITY

def has_ingredient_information(ingredients):

    ingredients = normalize_text(ingredients)

    unavailable_phrases = [
        "not verified",
        "unverified",
        "not available",
        "unknown",
        "not provided",
        "not published"
    ]

    if not ingredients:

        return False

    return not any(
        phrase in ingredients
        for phrase in unavailable_phrases
    )


# CLASSIFY INDIVIDUAL MENU ITEM

def classify_menu_item(row, settings=None):

    if settings is None:

        settings = load_settings()

    food_name = row.get("Menu Item", "")

    ingredients = row.get("Ingredients", "")

    original_status = row.get(
        "Status", "Conditional"
    )

    if original_status not in STATUS_PRIORITY:

        original_status = "Conditional"

    original_triggers = row.get(
        "Potential Triggers", ""
    )

    original_recommendation = row.get(
        "Recommendation", ""
    )

    ingredient_information = (
        has_ingredient_information(ingredients)
    )

    # DO NOT ANALYZE PLACEHOLDER TEXT

    if not ingredient_information:

        ingredients = ""

    # APPLY PERSONAL DIETARY RULES

    result = classify_food(
        food_name=food_name,
        ingredients=ingredients,
        ingredients_verified=False,
        settings=settings
    )

    avoid_triggers = result["Avoid Triggers"]

    conditional_triggers = [
        trigger
        for trigger in result["Conditional Triggers"]
        if trigger !=
        "Complete ingredients have not been verified"
    ]

    # SEPARATE VERIFICATION FROM DIETARY STATUS

    if avoid_triggers:

        personalized_status = "Avoid"

    elif conditional_triggers:

        personalized_status = "Conditional"

    else:

        personalized_status = "Recommended"

    # PRESERVE EXISTING DIETARY WARNINGS

    final_status = get_stricter_status(
        original_status,
        personalized_status
    )

    # INGREDIENT VERIFICATION STATUS

    if ingredient_information:

        verification_status = (
            "Ingredients listed - verification pending"
        )

    else:

        verification_status = (
            "Incomplete ingredient information"
        )

    # COMBINE DIETARY TRIGGERS

    final_triggers = combine_text(
        original_triggers,
        *avoid_triggers,
        *conditional_triggers
    )

    # PERSONALIZED RECOMMENDATION

    if final_status == "Avoid":

        personalized_recommendation = (
            "Avoid under current dietary rules "
            "or existing menu restrictions."
        )

    elif final_status == "Conditional":

        personalized_recommendation = (
            "Review potential triggers and "
            "order modifications."
        )

    else:

        personalized_recommendation = (
            "Provisionally lower-risk based on "
            "available information."
        )

    final_recommendation = combine_text(
        original_recommendation,
        personalized_recommendation
    )

    # RETURN UPDATED CLASSIFICATION

    return {
        "Original Status": original_status,

        "Personalized Status": personalized_status,

        "Status": final_status,

        "Verification Status": verification_status,

        "Potential Triggers": final_triggers,

        "Recommendation": final_recommendation,

        "Allowed Ingredients": ", ".join(
            result["Allowed Ingredients"]
        ),

        "Personal Notes": "; ".join(
            result["Notes"]
        )
    }


# CLASSIFY ENTIRE RESTAURANT MENU

def classify_restaurant_menu(menu):

    if menu.empty:

        return menu.copy()

    settings = load_settings()

    updated_menu = menu.copy()

    results = []

    for _, row in updated_menu.iterrows():

        result = classify_menu_item(
            row,
            settings=settings
        )

        results.append(result)

    classifications = pd.DataFrame(
        results,
        index=updated_menu.index
    )

    for column in classifications.columns:

        updated_menu[column] = classifications[column]

    return updated_menu
