
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
LOGO_DIR = BASE_DIR / "assets" / "restaurants"


RESTAURANT_LOGOS = {
    "Chick-fil-A": "chick_fil_a.png",
    "Raising Cane's": "raising_canes.png",
    "Culver's": "culvers.png",
    "McDonald's": "mcdonalds.png",
    "Whataburger": "whataburger.png",
    "Chipotle": "chipotle.png",
    "CAVA": "cava.png",
    "Jersey Mike's": "jersey_mikes.png",
    "Panda Express": "panda_express.png",
    "Jimmy John's": "jimmy_johns.png",
    "Subway": "subway.png",
    "Texas Roadhouse": "texas_roadhouse.png",
    "Outback Steakhouse": "outback_steakhouse.png",
    "Chili's": "chilis.png",
    "Buffalo Wild Wings": "buffalo_wild_wings.png",
    "BJ's Restaurant": "bjs_restaurant.png",
    "Olive Garden": "olive_garden.png",
    "LongHorn Steakhouse": "longhorn_steakhouse.png",
    "Miller's Ale House": "millers_ale_house.png",
    "Wawa": "wawa.png",
    "Starbucks": "starbucks.png",
    "Dunkin'": "dunkin.png",
    "Publix Deli": "publix_deli.png",
    "Domino's": "dominos.png"
}


def get_restaurant_logo(restaurant):

    filename = RESTAURANT_LOGOS.get(restaurant)

    if filename is None:
        return None

    logo_path = LOGO_DIR / filename

    if logo_path.exists():
        return str(logo_path)

    return None
