# Which edition am I looking at?

Two builds can share a display name and still contain different CSS. Before attaching a screenshot to a bug report or treating a design review as evidence, identify the files that Obsidian is set to use.

1. From the checkout root, generate the fictional Aqua demo as described in the [README](../README.md). No personal vault is needed.
2. Run the check below from the **same checkout**. The path is the demo folder, not an edition name.

```sh
python3 - ../folio-sample-aqua <<'PY'
import hashlib, json, sys
from pathlib import Path

config = Path(sys.argv[1]) / ".obsidian"
selected = json.loads((config / "appearance.json").read_text())["cssTheme"]
index = {entry["name"]: entry for entry in json.loads(Path("catalogue.json").read_text())}
if selected not in index:
    sys.exit("The configured edition is not in this checkout's catalogue.")
entry = index[selected]
folder = config / "themes" / selected
for name, key in [("manifest.json", "manifestSHA"), ("theme.css", "cssSHA")]:
    if hashlib.sha256((folder / name).read_bytes()).hexdigest() != entry[key]:
        sys.exit(f"{name} differs from the catalogue; do not label this as a test of the indexed build.")
print(f"Configured files match: {selected} {entry['version']} ({entry['cssSHA'][:12]})")
PY
```

A match identifies the configured files on disk. It cannot tell whether an already-open window has reloaded them, whether a CSS snippet is overriding them, or whether the result looks right.

For a native comparison, open only the fictional vault. In the same window, switch between Reading and Live Preview, expand one nested folder, follow a heading in Outline, and open Settings. Note the appearance mode, OS, Obsidian version and which of those actions you actually checked. Distinguish a menu you opened with the keyboard from a focus colour you merely saw. Publish only synthetic content; check both sidebars and window chrome for private names.

Label an image **native Obsidian** only if it came from that application; use **browser preview** for a browser rendering. A reproducible package with no visual check is **build-checked**, not **visually reviewed**. Results from a similarly named development candidate do not carry over.
