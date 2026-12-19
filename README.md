# Folio — The Design Collection

*An Anthology of Visual Languages* · Independent reading and writing themes for Obsidian.

The same note can sit on the pale face of a translucent computer, in the close-set columns of a newspaper, or inside a nearly colourless register. Folio changes the relationship between the page and the surrounding workspace, not the text of the note. Each edition is an ordinary Obsidian theme: a manifest and CSS, with no plugin required.

**[Choose an edition](docs/editions.md)** · [Source and versions](catalogue.json) · [Contributing](CONTRIBUTING.md)

## See Folio in Obsidian

[![Folio Aqua Millennium II running in Obsidian on macOS](https://github.com/Stone-X1/folio-design-collection/releases/download/masterworks-preview.1/folio-aqua.png)](https://github.com/Stone-X1/folio-design-collection/releases/download/masterworks-preview.1/folio-aqua.png)

Folio Aqua Millennium II, captured in Obsidian 1.15.1 Reading view using the fictional sample vault. [Open full-size image](https://github.com/Stone-X1/folio-design-collection/releases/download/masterworks-preview.1/folio-aqua.png).

## Try it in five minutes

You need Git, Python 3.9 or later, and [Obsidian](https://obsidian.md/download). No community plugins, accounts or existing notes are needed.

```sh
git clone https://github.com/Stone-X1/folio-design-collection.git
cd folio-design-collection
python3 tools/folio.py demo --edition "Folio Aqua Millennium II" --out ../folio-sample-aqua
```

In Obsidian, select **Open folder as vault**, then choose `folio-sample-aqua`. The builder has already selected the edition for this vault. Open **Start Here**, then **The folded sheet**. Try three things:

1. **Compare reading and editing.** Switch between Reading view and Live Preview on the same page; look at the Chinese passage, displayed equation and wide table.
2. **Resize the page.** Open the outline and drag the sidebar boundary in and out. Watch how the writing column and table respond.
3. **Compare another edition.** Run the demo generator again with `--edition "Folio Graphite II" --out ../folio-sample-graphite` and open the new vault. Both vaults use identical notes.

This is a live, fictional [Obsidian demo](demo/Folio%20Sample), not a mock-up. The [geometric plate](demo/Folio%20Sample/Plates/Margin%20study.svg) is part of the demo note, not a screenshot. If the demo output folder already exists, choose another path; the generator won't overwrite it.

## Install an edition in another vault

Run from the cloned repository:

```sh
python3 tools/folio.py check
python3 tools/folio.py build
```

`check` reproduces each ZIP twice and reopens it to verify the contents. `build` writes the ZIPs and `SHA256SUMS` to `dist/`.

1. Pick an edition from the [edition guide](docs/editions.md) and extract that ZIP. It contains a folder named for the edition, with `manifest.json`, `theme.css` and a license notice.
2. Copy **the extracted folder itself** into `.obsidian/themes/` in an Obsidian vault. For example, the CSS file for Aqua ends up at `.obsidian/themes/Folio Aqua Millennium II/theme.css`. Start with a test vault if you're unsure. In Finder, press **Command–Shift–.** to reveal `.obsidian`.
3. In Obsidian, go to **Settings → Appearance** and select the edition. To revert, select **Default** or your previous theme. Back up any same-named theme directory before replacing it.

These are manually installable themes, not listings in Obsidian's Community Themes browser. For reproducible builds, check out the same Git commit as the build you're comparing.

## What can I build from this checkout?

The public **Masterworks** snapshot builds 21 editions and two optional studies. These are installable from source; the count is not a count of themes tested in native Obsidian. The [edition guide](docs/editions.md) distinguishes the siblings, including the six Chromac materials, and links to the specific styles that make each one different. Later design trials are not included simply because they share a name. To identify the exact edition behind a preview or bug report, [compare its installed files with this catalogue](docs/check-an-edition.md).

For maintainers: [which source to edit and how to update a lock](CONTRIBUTING.md), [release notes](CHANGELOG.md), [provenance](PROVENANCE.md), [MIT licence](LICENSE). Hashes attest to the packaged files, not artistic approval or native compatibility. Physical keyboard and IME input, selection seams, native menus, plugin interactions and platform font rendering still need review on the intended setup.
