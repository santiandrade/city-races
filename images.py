"""Exports the web images from the game's marketing folder: python images.py <Unity-CityRaces/Marketing>

trailer-*.webp and fleet-*.webp are frames of the Google Play trailer (1:18.6 and 1:28, the latter without its caption).
"""
import sys
from pathlib import Path
from PIL import Image

SOURCE = Path(sys.argv[1])
OUT = Path(__file__).parent / "assets"


def save(image, name, width, quality=80):
    height = round(image.height * width / image.width)
    image.resize((width, height), Image.LANCZOS).save(OUT / name, quality=quality, method=6)


for shot, name in {
    "01_taxi_pickup_mexico_city": "taxi", "02_landmark_visit_istanbul": "landmark", "03_night_new_york": "night",
    "04_city_cruise_rio": "cruise", "05_storm_buenos_aires": "storm",
}.items():
    image = Image.open(SOURCE / f"GooglePlay/Screenshots/{shot}.jpg")
    save(image, f"{name}-1600.webp", 1600)
    save(image, f"{name}-800.webp", 800)

for city in ("tokyo", "newyork", "buenosaires", "london", "paris", "barcelona"):
    image = Image.open(SOURCE / f"Steam/KeyArt/{city}.jpg")
    save(image, f"city-{city}.webp", 640, 76)

save(Image.open(SOURCE / "Steam/KeyArt/taxi.png"), "taxi-car.webp", 1100, 86)
save(Image.open(SOURCE / "Steam/CityRacesLogo.png"), "logo.webp", 1000, 88)
Image.open(SOURCE / "GooglePlay/feature_graphic.png").convert("RGB").save(OUT / "share.jpg", quality=88)
icon = Image.open(SOURCE / "GooglePlay/icon.png").convert("RGB")
icon.resize((192, 192), Image.LANCZOS).save(OUT / "icon.png")
