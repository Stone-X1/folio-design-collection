# Folio — The Design Collection

*An Anthology of Visual Languages* · Independent reading and writing themes for Obsidian.

The same note can sit on the pale face of a translucent computer, in the close-set columns of a newspaper, or inside a nearly colourless register. Folio changes the relationship between the page and the surrounding workspace, not the text of the note. Each edition is an ordinary Obsidian theme: a manifest and CSS, with no plugin required.

**[Choose an edition](docs/editions.md)** · [Source and versions](catalogue.json) · [Contributing](CONTRIBUTING.md)

## Open a sample, not your own vault

From the root of this checkout, with Python 3.9+ and Obsidian installed separately:

```sh
python3 tools/folio.py demo --edition "Folio Aqua Millennium II" --out ../folio-sample-aqua
```

In Obsidian choose **Open folder as vault** and select the new folder. Read *Start Here*, then follow *The folded sheet* to a Chinese passage, a displayed formula and a wide table. Open the outline beside it. Switch from Reading to Live Preview and drag the divider: the column, the formula and the table make better points of comparison than a splash screen. To try another edition, use its exact name from the guide and a new output folder.

The [sample vault](demo/Folio%20Sample) is fictional. Its single geometric [plate](demo/Folio%20Sample/Plates/Margin%20study.svg) is an illustration **inside** a note, not a screenshot of the theme. This public tree has no native screenshot gallery. The demo runs in your copy of Obsidian; the build checks below do not render the interface.

## Install a single edition

```sh
python3 tools/folio.py check
python3 tools/folio.py build
```

The first command reproduces and reopens every package twice. The second writes one ZIP per edition and a SHA-256 list to `dist/`. Extract just the theme folder you want under a test vault's `.obsidian/themes/`; select its full name in **Settings → Appearance**. To revert, select **Default** or your former theme. Keep a copy before replacing an existing theme with the same name.

## What can I build from this checkout?

The public **Masterworks** snapshot builds 21 editions and two optional studies. These are installable from source; the count is not a count of themes tested in native Obsidian. The [edition guide](docs/editions.md) distinguishes the siblings, including the six Chromac materials, and links to the specific styles that make each one different. Later design trials are not included simply because they share a name. To identify the exact edition behind a preview or bug report, [compare its installed files with this catalogue](docs/check-an-edition.md).

For maintainers: [which source to edit and how to update a lock](CONTRIBUTING.md), [release notes](CHANGELOG.md), [provenance](PROVENANCE.md), [MIT licence](LICENSE). Hashes attest to the packaged files, not artistic approval or native compatibility. Physical keyboard and IME input, selection seams, native menus, plugin interactions and platform font rendering still need review on the intended setup.
