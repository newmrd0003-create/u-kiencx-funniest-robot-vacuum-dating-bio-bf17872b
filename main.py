"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one original dating-app bio line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text, 1-160 characters, not only whitespace, single line.
Stdlib only, no network, no secrets.
"""

import os

LINE = "Swipe right if you want a partner who cleans up after you, eats your crumbs, and dies dramatically under the couch at 3% battery."


def main():
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what the judge reads must be byte-identical to LINE.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()
