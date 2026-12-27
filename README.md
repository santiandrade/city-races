# City Races website

Static site of [City Races](https://play.google.com/store/apps/details?id=com.histeriagamedev.cityraces), served at https://santiandrade.github.io/city-races/ by GitHub Pages.

- `texts.md`: store texts in the five languages. `python build.py` writes the pages from it; do not edit the `index.html` files by hand.
- `images.py`: exports the images from the game's marketing folder.
- `app-ads.txt`: authorized ad sellers (AdMob and Unity Ads). Crawlers only read it at the root of the domain, so the copy that counts is the one in the `santiandrade.github.io` repository: change both. Unity's list is in Unity Dashboard › Unity Ads Monetization › Organization settings; check it monthly.
