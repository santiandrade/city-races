# City Races website

Static site of [City Races](https://play.google.com/store/apps/details?id=com.histeriagamedev.cityraces), served at https://santiandrade.github.io/city-races/ by GitHub Pages.

- `texts.md`: store texts in the five languages; the short text of each scene is in `build.py`. `python build.py` writes the pages from both; do not edit the `index.html` files by hand.
- Bar, colours, buttons, scenes (`scroll.js`) and footer are the ones of https://histeriagamedev.com/ (repository `histeriagamedev/histeriagamedev.github.io`): change both.
- `videos.py`: cuts the background videos from the trailer's takes.
- `images.py`: exports the images from the game's marketing folder.
- `app-ads.txt`: authorized ad sellers (AdMob and Unity Ads). Crawlers only read it at the root of the domain, so the copy that counts is the one in the `santiandrade.github.io` repository: change both. Unity's list is in Unity Dashboard › Unity Ads Monetization › Organization settings; check it monthly.
