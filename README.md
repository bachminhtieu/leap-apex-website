# LEAP APEX website

Static site for leap-apex.com. Netlify publishes the `site/` folder.

- `site/`: the pages. English at the root (`index.html`, `rights.html`, `interiors.html`, `private-collection.html`), Vietnamese in `vi/`, Chinese in `zh/`. `netlify.toml` redirects the older Chinese addresses.
- `site/stats.json`: the figures on the homepage. `titles` is the size of the watch list, `markets` is the number of source markets it covers, and `asOf` is the month, as `YYYY-MM`. The monthly update replaces only this file.
- `source/`: the text and styles the pages are built from. Edit these, not the HTML, then run `python3 source/build.py`.

The chat codes (`site/qr-*.svg`) hold the same links as `CHAT` in `source/build.py`. Change both together. The call numbers, one per business, are `PHONE` in the same file.

The enquiry form is a Netlify form named `enquiry`. Keep its field names the same on every page.

The Private Collection page has its own form, `private-collection`, and draws its rooms with `source/collection.js`. English text in that file is also the key for the Vietnamese and Chinese text in `collection-vi.js` and `collection-zh.js`, so change them together. Room images are in `site/rooms/`, two per room (`name.jpg`, `name-2.jpg`).

Reference photos (`site/ref-*.jpg`) are by Cheng Shi Song, from Pexels.
