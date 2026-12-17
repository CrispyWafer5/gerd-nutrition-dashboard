
from pathlib import Path
import requests


BASE_DIR = Path(__file__).resolve().parent
LOGO_DIR = BASE_DIR / "assets" / "restaurants"

LOGO_DIR.mkdir(parents=True, exist_ok=True)


RESTAURANTS = {
    "chick_fil_a": "chick-fil-a.com",
    "raising_canes": "raisingcanes.com",
    "culvers": "culvers.com",
    "mcdonalds": "mcdonalds.com",
    "whataburger": "whataburger.com",
    "chipotle": "chipotle.com",
    "cava": "cava.com",
    "jersey_mikes": "jerseymikes.com",
    "panda_express": "pandaexpress.com",
    "jimmy_johns": "jimmyjohns.com",
    "subway": "subway.com",
    "texas_roadhouse": "texasroadhouse.com",
    "outback_steakhouse": "outback.com",
    "chilis": "chilis.com",
    "buffalo_wild_wings": "buffalowildwings.com",
    "bjs_restaurant": "bjsrestaurants.com",
    "olive_garden": "olivegarden.com",
    "longhorn_steakhouse": "longhornsteakhouse.com",
    "millers_ale_house": "millersalehouse.com",
    "wawa": "wawa.com",
    "starbucks": "starbucks.com",
    "dunkin": "dunkindonuts.com",
    "publix_deli": "publix.com",
    "dominos": "dominos.com"
}


downloaded = 0
skipped = 0
failed = 0


for filename, domain in RESTAURANTS.items():

    file_path = LOGO_DIR / f"{filename}.png"

    if file_path.exists():

        print(f"Already exists: {filename}.png")
        skipped += 1
        continue

    url = (
        "https://www.google.com/s2/favicons"
        f"?domain={domain}&sz=256"
    )

    try:

        response = requests.get(url, timeout=20)

        response.raise_for_status()

        if not response.content.startswith(
            b"\x89PNG\r\n\x1a\n"
        ):
            raise ValueError("Invalid PNG image")

        file_path.write_bytes(response.content)

        print(f"Downloaded: {filename}.png")

        downloaded += 1

    except Exception as error:

        print(f"Failed: {filename} - {error}")

        failed += 1


print("\nDownload Summary")
print("-------------------------")
print(f"Downloaded: {downloaded}")
print(f"Already existed: {skipped}")
print(f"Failed: {failed}")
print(f"Total restaurants: {len(RESTAURANTS)}")
