# MixerCraft website

The source of **https://mixercraft.github.io**: the home page, documentation, tutorials, controller and plugin
lists, screenshots and changelog for [MixerCraft](https://github.com/MixerCraft/MixerCraft).

## What updates by itself

The site is rebuilt when this repository changes and every hour. Each build reads the other repositories:

| On the site | Comes from |
|---|---|
| Version number and download links | The newest version tag in MixerCraft |
| Changelog, and "New in" on the download page | `CHANGELOG.md` in MixerCraft (released versions only) |
| Features page | The **Features** section of MixerCraft's `README.md` |
| Controllers, their pictures and their number | MixerCraft-Profiles |
| Plugins and a page for each | The packages in MixerCraft-Plugins |
| Write a plugin, plugin screens, compatibility, development guide, credits | `docs/` in MixerCraft |
| Build from source | The section of that name in MixerCraft's `README.md` |
| Share a profile, share a plugin | `README.md` in MixerCraft-Profiles, `CONTRIBUTING.md` in MixerCraft-Plugins |
| Licence | `LICENSE` in MixerCraft |

To rebuild straight away, such as after a release, open **Actions › Publish the website › Run workflow**. The
download links also look for a newer release when someone opens the page, so they are never behind.

GitHub pauses the hourly schedule after 60 days without a change to this repository. **Actions** then shows a button
to switch it back on.

## When a page needs a look

Each build compares the buttons and settings named in **bold** in `content/` with the program. If one has been renamed
or removed, the run on the **Actions** page lists the page to edit. The site is still published. Bold text that is not a
name from the program goes in `content/other-names.json`.

## What to edit here

| To change | Edit |
|---|---|
| A documentation page | `content/docs/<page>.md` |
| A tutorial | `content/tutorials/<page>.md` |
| The order of pages, or to list a new one | `content/nav.json` |
| The home, download and not-found pages | `templates/` |
| The header and footer | `templates/base.html` |
| The screenshots page | `content/screenshots.json` |
| The Ko-fi link, and which picture goes with a feature or plugin | `site.json` |
| Colours and layout | `assets/site.css` |

A page starts with its title and description:

```
---
title: The mixer
description: What a channel can control, and every part of a channel strip.
---
```

The rest is Markdown. A screenshot is written `![What it shows](shot:mixer "An optional caption")`, which uses
`assets/shots/mixer.webp`. To replace a screenshot, upload a new file with the same name.

`{{version}}`, `{{zip}}`, `{{app}}`, `{{github}}`, `{{kofi}}`, `{{controllers}}` and `{{plugins}}` are filled in when
the site is built.

## Setting it up

1. In **Settings › Pages › Build and deployment**, set **Source** to **GitHub Actions**.
2. Run **Actions › Publish the website**, or push a change.

## Building it on your computer

You need Python 3.9 or newer and Git. The three repositories have to be cloned into one folder, with MixerCraft's
tags.

```sh
pip install -r requirements.txt
python build.py --sources .. --out site
python -m http.server --directory site
```

Then open http://localhost:8000. The build stops if a link inside the site leads nowhere.

## Licence

[MIT](LICENSE). The fonts in `assets/fonts` are Archivo and IBM Plex Mono, under the SIL Open Font Licence. Pictures of
controllers belong to MixerCraft-Profiles.
