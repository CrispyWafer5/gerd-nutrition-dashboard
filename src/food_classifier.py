
import re

from src.dietary_rules import (
    AVOID_INGREDIENTS,
    CONDITIONAL_INGREDIENTS,
    INGREDIENT_NOTES
)

from src.settings_manager import load_settings


# NORMALIZE TEXT

def normalize_text(value):

    if value is None:
        return ""

    text = str(value).strip().lower()

    if text in [
        "",
        "nan",
        "none",
        "unknown",
        "not available",
        "unverified",
        "<na>"
    ]:
        return ""

    return text


# CHECK INGREDIENT MATCHES

def contains_ingredient(text, ingredient):

    text = normalize_text(text)
    ingredient = normalize_text(ingredient)

    if not ingredient:
        return False

    pattern = (
        r"\b"
        + re.escape(ingredient)
        + r"(?:s|es)?\b"
    )

    return bool(re.search(pattern, text))


# MAIN CLASSIFICATION ENGINE

def classify_food(
    food_name,
    ingredients="",
    beef_fat_percent=None,
    yogurt_fat_percent=None,
    ingredients_verified=False,
    settings=None
):

    # LOAD PERSONAL DIETARY SETTINGS

    if settings is None:

        settings = load_settings()

    ingredient_rules = settings["ingredients"]

    limits = settings["limits"]

    # NORMALIZE FOOD INFORMATION

    food_name = normalize_text(food_name)

    ingredients = normalize_text(ingredients)

    combined_text = f"{food_name} {ingredients}"

    allowed = []
    avoid = []
    conditional = []
    notes = []

    # APPLY PERSONAL INGREDIENT RULES

    for ingredient, status in ingredient_rules.items():

        if not contains_ingredient(
            combined_text,
            ingredient
        ):

            continue

        if status == "Allowed":

            allowed.append(ingredient)

        elif status == "Avoid":

            reason = AVOID_INGREDIENTS.get(
                ingredient,
                "Personal dietary restriction"
            )

            avoid.append(
                f"{ingredient.title()}: {reason}"
            )

        elif status == "Conditional":

            reason = CONDITIONAL_INGREDIENTS.get(
                ingredient,
                "Personal dietary consideration"
            )

            conditional.append(
                f"{ingredient.title()}: {reason}"
            )

    # CHECK BEEF FAT PERCENTAGE

    if contains_ingredient(combined_text, "beef"):

        beef_limit = limits["beef_fat_percent"]

        if beef_fat_percent is None:

            conditional.append(
                "Beef fat percentage is unknown"
            )

        elif beef_fat_percent >= beef_limit:

            avoid.append(
                f"Beef contains {beef_limit}% fat or more"
            )

    # CHECK YOGURT FAT PERCENTAGE

    if contains_ingredient(combined_text, "yogurt"):

        yogurt_limit = limits["yogurt_fat_percent"]

        if yogurt_fat_percent is None:

            conditional.append(
                "Yogurt fat percentage is unknown"
            )

        elif yogurt_fat_percent > yogurt_limit:

            avoid.append(
                f"Yogurt contains more than "
                f"{yogurt_limit}% fat"
            )

    # ADD PERSONAL INGREDIENT NOTES

    for ingredient, note in INGREDIENT_NOTES.items():

        if contains_ingredient(
            combined_text,
            ingredient
        ):

            if ingredient_rules.get(ingredient) != "Avoid":

                notes.append(
                    f"{ingredient.title()}: {note}"
                )

    # CHECK INGREDIENT VERIFICATION

    if not ingredients or not ingredients_verified:

        conditional.append(
            "Complete ingredients have not been verified"
        )

    # REMOVE DUPLICATE RESULTS

    allowed = list(dict.fromkeys(allowed))

    avoid = list(dict.fromkeys(avoid))

    conditional = list(dict.fromkeys(conditional))

    notes = list(dict.fromkeys(notes))

    # DETERMINE FINAL CLASSIFICATION

    if avoid:

        status = "Avoid"

        recommendation = (
            "Contains ingredients restricted by "
            "your personal dietary rules."
        )

    elif conditional:

        status = "Conditional"

        recommendation = (
            "Review the identified concerns "
            "before consuming."
        )

    else:

        status = "Recommended"

        recommendation = (
            "No configured dietary triggers detected. "
            "Individual tolerance may vary."
        )

    # RETURN CLASSIFICATION RESULTS

    return {
        "Food": food_name.title(),
        "Status": status,
        "Allowed Ingredients": allowed,
        "Avoid Triggers": avoid,
        "Conditional Triggers": conditional,
        "Notes": notes,
        "Recommendation": recommendation
    }
