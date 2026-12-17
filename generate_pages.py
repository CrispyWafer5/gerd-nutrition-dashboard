
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
PAGES_DIR = BASE_DIR / "pages"

PAGES_DIR.mkdir(exist_ok=True)

categories = [
    ("01_Meats_and_Proteins", "Meats & Proteins", "🥩"),
    ("02_Seafood", "Seafood", "🐟"),
    ("03_Vegetables", "Vegetables", "🥦"),
    ("04_Fruits", "Fruits", "🍎"),
    ("05_Grains_and_Carbs", "Grains & Carbs", "🍚"),
    ("06_Snacks_and_Chips", "Snacks & Chips", "🥨"),
    ("07_Dairy", "Dairy", "🥛"),
    ("08_Soups_and_Broths", "Soups & Broths", "🍲"),
    ("09_Sauces_and_Condiments", "Sauces & Condiments", "🥫"),
    ("10_Seasonings", "Seasonings", "🧂"),
    ("11_Drinks", "Drinks", "🥤"),
    ("12_Nuts_and_Legumes", "Nuts & Legumes", "🥜"),
    ("13_Desserts_and_Sweets", "Desserts & Sweets", "🍪"),
    ("14_Supplements", "Supplements", "💪"),
    ("15_Meals", "Meals & Restaurants", "🍽️"),
]

foods = pd.read_excel(BASE_DIR / "data" / "foods.xlsx")
actual_categories = set(foods["Category"].dropna())

for filename, category, icon in categories:

    if category not in actual_categories:
        print(f"Category not found: {category}")
        continue

    file_path = PAGES_DIR / f"{filename}.py"

    if file_path.exists():
        print(f"Already exists: {filename}.py")
        continue

    code = (
        "from src.category_page import render_category\n\n"
        f'render_category("{category}", "{icon}")\n'
    )

    file_path.write_text(code, encoding="utf-8")

    print(f"Created: {filename}.py")

print("\nPage generation complete!")
