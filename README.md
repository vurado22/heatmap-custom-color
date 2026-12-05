# Heatmap Custom Color

A fork of the Review Heatmap add-on for Anki that adds a user-configurable colour for the activity heatmap and the streak statistics.

> Based on the Anki add-on [Review Heatmap](https://github.com/glutanimate/review-heatmap/) by Glutanimate. [Click here to support Glutanimate's work](https://glutanimate.com/support-my-work/).

## Preview

![Heatmap, options dialog and colour picker using a custom violet colour](screenshots/custom-color-overview.png)

Left: the add-on options with the colour scheme set to Custom and the colour button showing the picked value. Centre: the yearly heatmap and the statistics numbers painted with that colour. Right: the colour picker with the resulting HTML value `#c480ff`.

## Changes in this fork

- New module `custom_color.py`: turns one chosen colour into a 10-step scale and builds the CSS for both the heatmap cells and the statistics numbers.
- New theme **"Custom"** in the add-on options next to the built-in themes.
- In the tools dialog: a colour picker button and a checkbox **"Colour the streak statistics numbers in this colour"**.
- Two new configuration keys: `custom_color` and `custom_streak`.
- The render cache now takes the selected colour into account, so changing the colour refreshes the heatmap immediately.
- The default colour `#8cc665` reproduces the original look of the add-on.
- Every modified file carries an explicit modification notice comment in its header (AGPL v3, section 5).

## Install

Unpack the `heatmap_custom_color` directory into your Anki `addons21` folder (or install the packaged `.zip`/`.apkg` as an add-on), then restart Anki.

## Usage

1. Open **Tools -> Review Heatmap Options...**
2. Click the **"Custom colour: ..."** button.
3. Pick a colour; the theme switches to **Custom** automatically.
4. Press **OK**. Restart Anki if the heatmap does not refresh on its own.

## Compatibility

- Tested with Anki 26.5.0 (Python 3.13).
- Based on Review Heatmap v1.0.1.

## License

This program is free software: you can redistribute it and/or modify it under the terms of the **GNU Affero General Public License, version 3**, with the **Additional Terms** pursuant to **Section 7** of the AGPL. The full licence text, including those additional terms, is shipped in `LICENSE.txt` and must be distributed in its entirety together with this program.

- Icons: see `LICENSES_ICONS.txt` (Twemoji).
- `d3.js` v3.5.17 (BSD licence, (c) Mike Bostock) - see `consts.py`.

The names "Glutanimate" and "Review Heatmap" are trademarks of their respective owner and are used here only to preserve attribution.

## Source

https://github.com/vurado22/heatmap-custom-color
