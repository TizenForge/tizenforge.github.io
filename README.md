<img src="assets/icons/tizenforge.svg" alt="" width="96" height="96">

# tizenforge.github.io

> This document is AI-generated.

This site uses static HTML, CSS and local assets. It runs without JavaScript.

Edit the page sources in `pages/`. The shared layout is in `pages/layout.html`. The tool introductions use `pages/intro.inc`. The redirect in `setup.html` stands alone.

Rebuild after editing the sources, stylesheet or assets. Start a local preview with Python 3.

```sh
python3 scripts/build.py
python3 -m http.server 4191 --bind 127.0.0.1
```

The build adds content hashes to local asset URLs. Run `python3 scripts/build.py --check` to detect stale pages without changing files.

The website uses the GNU General Public License v3.0 (GPL-3.0-only). See `LICENSE`. The icons and logos come from the TizenForge brand files. The licenses for Lexend Deca and IBM Plex Mono are in `assets/fonts`.

The Android robot in the icon of the Android Translation Layer is reproduced or modified from work created and shared by Google and used according to terms described in the [Creative Commons 3.0 Attribution License](https://creativecommons.org/licenses/by/3.0/).

TizenForge is an independent project. Samsung, Google and The Linux Foundation do not make, approve or support it. Samsung is a trademark of Samsung Electronics Co., Ltd. Tizen is a trademark of The Linux Foundation. Android and Google Play are trademarks of Google LLC. Other names are trademarks of their owners.
