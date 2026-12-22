# LEAP APEX website

Static site for leap-apex.com. Netlify publishes the `site/` folder.

- `site/`: the pages. English: `index.html` (shared home page), `rights.html`, `interiors.html`. Chinese: `zh.html`, `rights-zh.html`, `interiors-zh.html`.
- `site/stats.json`: the figures on the homepage. `titles` is the size of the watch list, `markets` is the number of source markets it covers, and `asOf` is the month, as `YYYY-MM`. The monthly update replaces only this file.
- `source/`: the text and styles the pages are built from. Edit these, not the HTML, then run `python3 source/build.py`.

The chat codes (`site/qr-*.svg`) hold the same links as `CHAT` in `source/build.py`. Change both together.

Reference photos (`site/ref-*.jpg`) are by Cheng Shi Song, from Pexels.
