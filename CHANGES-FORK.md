# Changes in this fork

Date: 2026-12-05

Fork: `vurado22/heatmap-custom-color`, based on Review Heatmap v1.0.1 by Glutanimate.

| File | Change |
| --- | --- |
| `config.py` | Added the `custom_color` and `custom_streak` configuration keys and the `custom` theme value; added a modification notice. |
| `renderer.py` | Injects the generated custom-theme CSS into the rendered heatmap/statistics markup; the render cache key now includes the selected colour; added a modification notice. |
| `web_content.py` | Ships the generated custom-theme CSS with the web content; added a modification notice. |
| `gui/options.py` | New "Custom" theme entry, colour-picker button and streak-recolour checkbox in the tools dialog; added a modification notice. |
| `custom_color.py` | **New file.** Colour normalisation, the 10-step colour ramp and the CSS builders for the heatmap cells and the statistics numbers; AGPL header added. |
| `manifest.json` | Renamed to "Heatmap Custom Color", new package name, homepage, fork author and version `1.0.1+custom1`; `ankiweb_id` emptied. |

Default colour stays `#8cc665`, so the out-of-the-box look is unchanged.
