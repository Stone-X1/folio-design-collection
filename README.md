# Folio — The Design Collection

**An Anthology of Visual Languages** · Independent reading and writing environments for Obsidian. This source edition covers **Phase II (Masterworks): 21 theme editions and two optional studies.** Each install is ordinary CSS and a manifest, not a plugin. Earlier studies and private project history are not needed to build it.

## Try Folio without touching your notes

You need Python 3.9+; for the native preview, install Obsidian separately. No package installation, network access or community plugin is required for these commands:

    python3 tools/folio.py check
    python3 tools/folio.py demo --edition "Folio Aqua Millennium II" --out ../folio-sample-aqua

In Obsidian choose **Open folder as vault** and pick the newly generated folder. Open **Start Here**. Follow the link to the Chinese maths page; compare Reading and Live Preview, expand the outline, then narrow the centre pane. Each demonstration uses a **new, nonexistent destination**. The two notes and geometric plate are purpose-written fictional material, not a personal vault. There are no screenshots in this release tree.

## Build and install

    python3 tools/folio.py build

In `dist/` are 23 installable ZIPs and `SHA256SUMS`. Every ZIP contains a single theme folder with `manifest.json`, `theme.css` and its MIT notice. To install manually, extract that theme folder to a **test vault's** `.obsidian/themes/`, then select the matching name in Appearance. To revert, select Default or a previously installed theme. Do not overwrite an existing same-name theme without saving it first.

## Which edition?

- **Aqua Millennium II** sets a pale page against glass controls. **Graphite II** turns the outer ribbon into a dark instrument strip. Six **Chromac II** variants have separate material recipes. **Titanium Deck** is an optional study, not a historical reconstruction of Graphite software.
- **Varley 86 / Gotham 87** offer six compositions. Compare the relation between paper and the perimeter rather than looking for a character illustration. Procedural grain is off by default.
- **Gazette, Neue Grafik, Typescript** explore newspaper hierarchy, an asymmetric image register, and a machine-writing surface. **Column Measure** is the optional narrow-column alternative to Evening Edition.
- **Absolute** uses relative brightness rather than ornament; Interval, Aperture and Value Scale are separate treatments. **Klein** gives the blue field to the surrounding space. The demo generator opens Aperture in dark mode. Unsupported inverse appearances are not separate finished designs.

Find exact names, versions and the locked implementation digests in [catalogue.json](catalogue.json). See [Taking over Folio](CONTRIBUTING.md), the [changelog](CHANGELOG.md) and [source and rights notes](PROVENANCE.md). The [MIT license](LICENSE) covers this project's original code and associated documentation, not external references, branding or the host app.

**Verification:** Every CSS file and manifest reproduced here matches the previously inspected theme fingerprint. The ZIPs are built twice and reopened by the check. The new demo is a generated sample, not proof of a new native test. Physical key/mouse and IME behaviour, OS menus, all selection edges, third-party plugins and cross-platform font rendering are not asserted to pass.
