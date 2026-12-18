# Basket Indexer — v4 (Clickable Tree Generator)

Version 4 of the Basket Indexer series (`escuiduniverse/basket-indexer-4`), extending the v3 Python static generator with clickable file links.

## What's New vs. v3
- **Clickable file links:** Wraps filenames in `<a class="file-link">` pointing to paths relative to the scanned root.
- **Safe URL encoding:** Uses `urllib.parse.quote` per path segment (`encode_rel_href`) so spaces and special characters still resolve in browsers.
- **Link hover styling:** Adds underline-on-hover styling (`#0b57d0`) while keeping extension badges intact.

## How to Use
1. Run `make_tree.py` on your current directory:
   ```bash
   python make_tree.py
   ```
   Or target a specific folder:
   ```bash
    python make_tree.py "C:\path\to\folder"
   ```
   Then open the generated index.html in your browser.

### How Version 4 Works

* **Relative Link Encoding (`encode_rel_href`):** Splits a file's `relative_to(root_path)` path into segments, URL-encodes each segment with `quote`, joins them with `/`, and HTML-escapes the final `href` attribute.
  
* **Recursive Root Tracking (`render_dir`):** Passes `root_path` down through every subdirectory so deeply nested files still compute accurate relative links from the generated `index.html`.
  
* **Existing v3 Foundation:** Retains `os.scandir`, `follow_symlinks=False`, `NO ACCESS` handling for `PermissionError`, case-insensitive sorting (folders first), `index.html` exclusion, and the embedded `<details>`/`<summary>` stylesheet.

### Quick Caveats Before You Use It
* **Browser security on `file://`:** Opening `index.html` directly from disk lets you navigate to many documents and media files, though browsers may block or download certain script/HTML types depending on local policy.
  
* **Same v3 output caveats:** Running it inside a folder that already has an `index.html` overwrites that file, and the `#fff` mask on `ul.tree ul li:last-child::after` still assumes a light background.
