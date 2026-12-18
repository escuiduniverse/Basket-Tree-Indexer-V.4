import html
import os
import sys
from pathlib import Path
from urllib.parse import quote

HTML_HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Directory Tree</title>
  <style>
    body { font-family: Arial, sans-serif; padding: 36px; font-size: 15px; color: #222; }
    ul.tree, ul.tree ul { list-style: none; margin: 0; padding: 0; }
    ul.tree ul { margin-left: 10px; padding-left: 24px; border-left: 2px solid #666; }
    ul.tree li { position: relative; padding: 5px 0; }
    ul.tree ul li::before {
      content: ""; position: absolute; top: 16px; left: -24px;
      width: 19px; height: 2px; background-color: #666;
    }
    ul.tree ul li:last-child::after {
      content: ""; position: absolute; top: 18px; left: -26px;
      bottom: 0; width: 4px; background-color: #fff;
    }
    summary {
      cursor: pointer; list-style: none; display: inline-flex;
      align-items: center; font-weight: bold; user-select: none;
    }
    summary::-webkit-details-marker { display: none; }
    summary::before {
      content: "+"; display: inline-flex; justify-content: center; align-items: center;
      width: 18px; height: 18px; margin-right: 8px; border: 1px solid #555;
      background-color: #f4f4f4; font-family: monospace; font-size: 14px;
    }
    details[open] > summary::before { content: "-"; }
    ul.tree ul li:has(> details)::before { width: 10px; }
    a.file-link {
      color: #0b57d0; text-decoration: none;
    }
    a.file-link:hover {
      text-decoration: underline;
    }
    .ext {
      font-size: 11px; color: #666; background: #f0f0f0;
      padding: 1px 6px; border-radius: 3px; margin-left: 6px;
    }
  </style>
</head>
<body>
"""

HTML_TAIL = """
</body>
</html>
"""


def encode_rel_href(rel_path: Path) -> str:
    # Convert Windows backslashes to forward slashes and URI-encode each segment
    return "/".join(quote(part) for part in rel_path.parts)


def render_dir(
    dir_path: Path,
    root_path: Path,
    is_root: bool = False,
    skip_name: str = "index.html",
) -> str:
    entries = []
    try:
        entries = list(os.scandir(dir_path))
    except PermissionError:
        return f"<li>{html.escape(dir_path.name)} <span class='ext'>NO ACCESS</span></li>"

    dirs = sorted(
        [e for e in entries if e.is_dir(follow_symlinks=False)],
        key=lambda e: e.name.lower(),
    )
    files = sorted(
        [e for e in entries if e.is_file(follow_symlinks=False) and e.name != skip_name],
        key=lambda e: e.name.lower(),
    )

    ul_class = ' class="tree"' if is_root else ""
    open_attr = " open" if is_root else ""
    label = html.escape(dir_path.name or str(dir_path))

    parts = [f"<ul{ul_class}><li><details{open_attr}><summary>{label}</summary><ul>"]

    for d in dirs:
        parts.append(
            render_dir(Path(d.path), root_path=root_path, is_root=False, skip_name=skip_name)
        )

    for f in files:
        file_path = Path(f.path)
        rel_href = html.escape(encode_rel_href(file_path.relative_to(root_path)))
        ext = file_path.suffix.lstrip(".").upper() or "FILE"
        parts.append(
            f"<li><a class='file-link' href='{rel_href}'>{html.escape(f.name)}</a>"
            f"<span class='ext'>{html.escape(ext)}</span></li>"
        )

    parts.append("</ul></details></li></ul>")
    return "".join(parts)


def main():
    target = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
    output_file = target / "index.html"
    tree_html = render_dir(target, root_path=target, is_root=True, skip_name=output_file.name)
    output_file.write_text(HTML_HEAD + tree_html + HTML_TAIL, encoding="utf-8")
    print(f"Generated: {output_file}")


if __name__ == "__main__":
    main()