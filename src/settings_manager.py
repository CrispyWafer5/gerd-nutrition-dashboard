
import json
from pathlib import Path
from copy import deepcopy

from src.dietary_rules import (
    ALLOWED_INGREDIENTS,
    AVOID_INGREDIENTS,
    CONDITIONAL_INGREDIENTS,
    PERSONAL_LIMITS
)


RULES_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "personal_rules.json"
)


def get_default_settings():

    ingredients = {}

    for ingredient in ALLOWED_INGREDIENTS:

        ingredients[ingredient] = "Allowed"

    for ingredient in CONDITIONAL_INGREDIENTS:

        ingredients[ingredient] = "Conditional"

    for ingredient in AVOID_INGREDIENTS:

        ingredients[ingredient] = "Avoid"

    return {
        "ingredients": ingredients,
        "limits": deepcopy(PERSONAL_LIMITS)
    }


def load_settings():

    defaults = get_default_settings()

    if not RULES_FILE.exists():
        return defaults

    with open(RULES_FILE, "r", encoding="utf-8") as file:

        settings = json.load(file)

    if not settings:
        return defaults

    return {
        "ingredients": settings.get(
            "ingredients",
            defaults["ingredients"]
        ),
        "limits": {
            **defaults["limits"],
            **settings.get("limits", {})
        }
    }


def save_settings(settings):

    RULES_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    temporary_file = RULES_FILE.with_suffix(".tmp")

    with open(
        temporary_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            settings,
            file,
            indent=4,
            ensure_ascii=False
        )

    temporary_file.replace(RULES_FILE)


def reset_settings():

    settings = get_default_settings()

    save_settings(settings)

    return settings
