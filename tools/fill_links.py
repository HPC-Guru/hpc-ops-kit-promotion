#!/usr/bin/env python3
"""Fill the Amazon placeholders in the launch materials.

Usage:
  python3 tools/fill_links.py GK_PAPERBACK=https://www.amazon.com/dp/XXXXXXXXXX \
      GK_KINDLE=https://www.amazon.com/dp/YYYYYYYYYY ...

Keys: GK_PAPERBACK GK_HARDCOVER GK_KINDLE PB_PAPERBACK PB_HARDCOVER PB_KINDLE
Only links of the form https://www.amazon.com/dp/<10 characters> are accepted.
Prints any tokens still unfilled afterwards.
"""
import pathlib
import re
import sys

KEYS = {"GK_PAPERBACK", "GK_HARDCOVER", "GK_KINDLE",
        "PB_PAPERBACK", "PB_HARDCOVER", "PB_KINDLE"}
URL = re.compile(r"^https://www\.amazon\.com/dp/[A-Z0-9]{10}$")
ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGETS = ["announcements", "ads"]


def main(args):
    links = {}
    for arg in args:
        key, _, url = arg.partition("=")
        key = key.upper()
        if key not in KEYS:
            sys.exit(f"Unknown key {key!r}. Use one of: {', '.join(sorted(KEYS))}")
        if not URL.match(url):
            sys.exit(f"{key}: expected https://www.amazon.com/dp/<ASIN>, got {url!r}")
        links[key] = url
    if not links:
        sys.exit(__doc__)

    files = [p for d in TARGETS for p in (ROOT / d).rglob("*.md")]
    for path in files:
        text = path.read_text()
        new = text
        for key, url in links.items():
            new = new.replace("{{AMAZON_" + key + "}}", url)
        if new != text:
            path.write_text(new)
            print(f"updated {path.relative_to(ROOT)}")

    left = sorted({m for p in files for m in re.findall(r"\{\{AMAZON_[A-Z_]+\}\}", p.read_text())})
    if left:
        print("Still unfilled:", ", ".join(left))
    else:
        print("All Amazon tokens filled.")
    print("Reminder: replace the 'In Amazon's review' lines in README.md with the live links.")


if __name__ == "__main__":
    main(sys.argv[1:])
