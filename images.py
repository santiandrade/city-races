"""Exports the web images from the game's marketing folder: python images.py <Unity-CityRaces/Marketing>"""
import sys
from pathlib import Path
from PIL import Image

SOURCE = Path(sys.argv[1])
OUT = Path(__file__).parent / "assets"


def save(image, name, width, quality=80):
    height = round(image.height * width / image.width)
    image.resize((width, height), Image.LANCZOS).save(OUT / name, quality=quality, method=6)


for city in ("tokyo", "newyork", "buenosaires", "london", "paris", "barcelona"):
    image = Image.open(SOURCE / f"Steam/KeyArt/{city}.jpg")
    save(image, f"city-{city}.webp", 640, 76)

save(Image.open(SOURCE / "Steam/KeyArt/taxi.png"), "taxi-car.webp", 1100, 86)
save(Image.open(SOURCE / "Steam/CityRacesLogo.png"), "logo.webp", 1000, 88)
Image.open(SOURCE / "GooglePlay/feature_graphic.png").convert("RGB").save(OUT / "share.jpg", quality=88)
icon = Image.open(SOURCE / "GooglePlay/icon.png").convert("RGB")
icon.resize((192, 192), Image.LANCZOS).save(OUT / "icon.png")
