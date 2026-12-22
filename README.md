<img src="assets/icons/tizenforge.svg" alt="" width="96" height="96">

# tizenforge.github.io

> This document is AI-generated.

The website of TizenForge. It is static HTML, CSS and JavaScript, and it has no build step. GitHub Pages serves the files of the `main` branch.

Start a local preview:

```sh
python3 -m http.server 4187 --bind 127.0.0.1
```

Each local asset URL ends in `?v=` and a hash of the file, so that browsers load a changed file fresh. After you change an asset, `style.css` or `site.js`, update the hashes:

```sh
python3 scripts/stamp.py
```

`python3 scripts/stamp.py --check` changes nothing and fails when a hash is old.

The project cards are `details` elements in `index.html`. `site.js` opens them in a dialog. Without JavaScript, the page shows all cards, and each card opens in place.

The website is under the GNU General Public License v3.0 (GPL-3.0-only), see `LICENSE`. The icons and the logos come from the TizenForge brand files. The fonts are Geist and IBM Plex Mono, and their licenses are in `assets/fonts`.

The Android robot in the icon of the Android Translation Layer is reproduced or modified from work created and shared by Google and used according to terms described in the [Creative Commons 3.0 Attribution License](https://creativecommons.org/licenses/by/3.0/).

TizenForge is an independent project. Samsung, Google and The Linux Foundation do not make, approve or support it. Samsung is a trademark of Samsung Electronics Co., Ltd. Tizen is a trademark of The Linux Foundation. Android and Google Play are trademarks of Google LLC. Other names are trademarks of their owners.
