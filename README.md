<img src="assets/icons/tizenforge.svg" alt="" width="96" height="96">

# TizenForge website

[Visit the website](https://tizenforge.github.io/) · [Get the command-line tool](https://github.com/TizenForge/tizenforge) · [Check compatibility](https://github.com/TizenForge/tizenforge/blob/main/docs/compatibility.md)

The site shows how to add Android apps to a Samsung TV, choose a Home app and undo the changes. Each tool has its own guide. The site uses static HTML, CSS and local assets. It runs without JavaScript.

![The TizenForge home page artwork shows Android apps in the Launcher library on a TV at dusk.](assets/social.jpg)

## Preview a change

Edit the sources in [pages/](pages/). The build uses [layout.html](pages/layout.html) for the shared navigation and [intro.inc](pages/intro.inc) for the tool introductions. It writes the HTML at the top level and updates asset hashes.

```sh
python3 scripts/build.py
python3 -m http.server 4191 --bind 127.0.0.1
```

Open [the local preview](http://127.0.0.1:4191/). Run `python3 scripts/build.py --check` to detect stale pages without changing files.

## Review a guide

- Describe the result first. Put root requirements, changes to the TV and the removal link near the installation steps.
- Compare the commands with the CLI version that readers can download. State clearly when a feature requires a development build.
- Use a 16:9 screen with example data. Supply both 800 and 1600 pixel WebP files in [assets/tv/](assets/tv/) and describe what the screen shows. Keep personal addresses, account details and keys out of images.
- Check keyboard navigation, 200% zoom, dark and light mode and the 320 pixel layout. Keep the installation and removal links working without JavaScript.

## License and credits

> This document is AI-generated.

The website uses the GNU General Public License v3.0 (GPL-3.0-only). See `LICENSE`. The icons and logos come from the TizenForge brand files. The licenses for Lexend Deca and IBM Plex Mono are in `assets/fonts`.

The Android robot in the icon of the Android Translation Layer is reproduced or modified from work created and shared by Google and used according to terms described in the [Creative Commons 3.0 Attribution License](https://creativecommons.org/licenses/by/3.0/).

TizenForge is an independent project. Samsung, Google and The Linux Foundation do not make, approve or support it. Samsung is a trademark of Samsung Electronics Co., Ltd. Tizen is a trademark of The Linux Foundation. Android and Google Play are trademarks of Google LLC. Other names are trademarks of their owners.
