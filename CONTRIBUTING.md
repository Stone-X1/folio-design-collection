# Taking over Folio

1. Run `python3 tools/folio.py check` before changing anything. Then choose one edition and a visual or functional outcome.
2. **Apple:** edit `src/apple/source/`. The eight prior designs in `src/apple/base/` are pinned build inputs, not current install choices. This explicit baseline removes the former dependency on a private Git tag.
3. **Painted Page:** edit `src/painted/source/palettes.json`, an individual composition or the common CSS. **Absolute:** edit `src/pure/src/`. Their original generators are small Python files. **Klein, the main Ink & Paper editions, Titanium Deck:** edit their actual CSS and manifests under `src/standalone/`. **Column Measure:** use the CSS overlay and manifest in `src/ink/`. Never edit generated ZIPs.
4. For an intentional visual change, bump the edition version in the owning source or generator. Use the refresh command below for each affected entry, review the resulting diff and verify the compiled CSS in a test vault. Shared-rule changes can intentionally affect several entries. Never refresh all locks simply to silence a test.
   
       python3 tools/folio.py relock --edition "Folio Aqua Millennium II"
       python3 tools/folio.py check
       python3 tools/folio.py build

5. Use the demo command from the README with a **fresh destination**. Compare the same fictional note in Default and the edition. Check Reading, Live Preview, multi-line selection, keyboard focus, formula size, overflow, actual menus, sidebar and pointer interactions. Record OS/app version, window size, CSS hash, observations and gaps. Do not share screenshots containing a personal filename, path, account, sidebar or other vault.
6. Keep a focused Git commit per edition/fix; update CHANGELOG and tag deliberate releases. The tree is ready for ordinary source control and has no remote configuration or private history.

The package builder uses stored entries with fixed timestamps and explicit file permissions, so its ZIP digests do not depend on compressor versions. The code has no runtime dependency on Git.

Run `python3 -B tools/test_handoff.py` for the release checks, including rejection of an existing demo destination, validation of the maths-note link and SVG, and the dark-mode Aperture fixture. The read-only GitHub workflow runs the same tests when a maintainer chooses to host this project; the workflow itself has not been executed on GitHub in this local preflight.
