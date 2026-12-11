# Choose an edition

These are the packages in the public source snapshot. The descriptions highlight differences you can test; they are not native screenshot captions. Click a version number for the implementation or specification. Copy an exact edition name into this command, and choose an output folder that does not yet exist.

```sh
python3 tools/folio.py demo --edition "Folio Gazette — Evening Edition" --out ../folio-sample-gazette
```

The two Gazette names, Bildregister and Studio 22 use an em dash; the Painted Page and Absolute names use a hyphen. The sample generator applies the edition and chooses dark appearance only for Absolute - Aperture. “Light”, “dark” and “mixed” below describe a composition, not a promise that both Obsidian appearance settings have distinct completed designs.

## Apple hardware and software

| Exact edition name | What to compare | Version |
| --- | --- | --- |
| Folio Aqua Millennium II | Bring up a search field and compare focus and selection against the pale reading surface. | [0.2.1](../src/apple/source/aqua-optics.css) |
| Folio Chromac II - Blueberry | A shorter upper rail, sharper pale reflection and cobalt lower edge. | [0.2.1](../src/apple/source/chromac-specs.json) |
| Folio Chromac II - Bondi Blue | A thick sea-green edge with diffuse cyan high at the left. | [0.2.1](../src/apple/source/chromac-specs.json) |
| Folio Chromac II - Grape | A low reflection in the purple shoulder and a broad violet foot. | [0.2.1](../src/apple/source/chromac-specs.json) |
| Folio Chromac II - Lime | A broad yellow-green shoulder transmits light into a thin olive edge. | [0.2.1](../src/apple/source/chromac-specs.json) |
| Folio Chromac II - Strawberry | A compact rosy highlight, dense raspberry edge and cream-grey front. | [0.2.1](../src/apple/source/chromac-specs.json) |
| Folio Chromac II - Tangerine | A honey highlight turns orange at the surface and brown at the return. | [0.2.1](../src/apple/source/chromac-specs.json) |
| Folio Graphite II | A dark instrument strip against paper, without the colours of Chromac. Compare the ribbon and the selected tab. | [0.2.2](../src/apple/source/graphite-mechanism.css) |
| Folio Titanium Deck | A light industrial-hardware study. Compare its deck with Graphite’s instrument strip; it is not a reconstruction of a brushed-metal software window. | [0.1.0](../src/standalone/Folio%20Titanium%20Deck/theme.css) |

## The painted page

| Exact edition name | What to compare | Version |
| --- | --- | --- |
| Folio Gotham 87 - Night Windows | Dark: sparse amber highlights and a serif heading on a deep green-black field. Try an unillustrated paragraph first. | [0.2.1](../src/painted/source/night.css) |
| Folio Gotham 87 - Rain Ledger | Mixed: cream paper and serif headings between blue-green sidebars. Compare a caption with the surrounding frame. | [0.2.1](../src/painted/source/rain.css) |
| Folio Gotham 87 - Street Level | Light: salmon navigation meets a cool, pale text column. Open a sidebar and inspect the boundary between the two surfaces. | [0.2.1](../src/painted/source/street.css) |
| Folio Varley 86 - Afterimage | Dark: look for the pale caption against a black-violet page, rather than a brightly coloured margin. | [0.2.1](../src/painted/source/afterimage.css) |
| Folio Varley 86 - Broadcast | Light: a pale yellow page among grey type, with occasional islands of black. Compare a serif heading with an ordinary paragraph. | [0.2.2](../src/painted/source/broadcast.css) |
| Folio Varley 86 - Signal Cut | Mixed: a blue frame cuts into cool paper; yellow is a small locating mark, not the background. Compare the outline and an unselected heading. | [0.2.1](../src/painted/source/signal.css) |

## Ink and paper

| Exact edition name | What to compare | Version |
| --- | --- | --- |
| Folio Gazette — Evening Edition | An editorial reading surface. Compare the headline, a short note and the dense table in the sample. | [0.2.0](../src/standalone/Folio%20Gazette%20%E2%80%94%20Evening%20Edition/theme.css) |
| Folio Neue Grafik — Bildregister | An asymmetric plate-and-caption register. The optional grafik-grid page class enables the grid; plain notes do not impose it. | [0.2.0](../src/standalone/Folio%20Neue%20Grafik%20%E2%80%94%20Bildregister/theme.css) |
| Folio Typescript — Studio 22 | An editing surface with a carriage and ribbon. Compare a focused editor with the facing document; Chinese body text is not a typewriter specimen. | [0.2.0](../src/standalone/Folio%20Typescript%20%E2%80%94%20Studio%2022/theme.css) |
| Folio Gazette — Column Measure | Optional Gazette study: narrow the note pane below 560 px while leaving the window wide. The headline responds to the width of that pane. | [0.2.1](../src/ink/measure.css) |

## Pure form

| Exact edition name | What to compare | Version |
| --- | --- | --- |
| Folio Absolute - Aperture | Dark: three close surface values separate paper, frame and raised controls. The demo generator automatically selects dark appearance. | [0.2.0](../src/pure/src/nocturne.css) |
| Folio Absolute - Interval | Light: a dark active tab marks a position against pale paper; the entire toolbar does not have to go dark. | [0.2.0](../src/pure/src/interval.css) |
| Folio Absolute - Value Scale | Achromatic: mid-light paper, dark text and small white accents. Compare the currently addressed object with its neighbours. | [0.2.1](../src/pure/src/register.css) |
| Folio Klein | Light: ultramarine belongs to the surrounding workspace rather than the paper. Open both sidebars, then close them and compare the colour areas. | [0.2.1](../src/standalone/Folio%20Klein/theme.css) |

The version link opens the source used for that edition. Exact CSS and manifest fingerprints live in the [catalogue](../catalogue.json).
