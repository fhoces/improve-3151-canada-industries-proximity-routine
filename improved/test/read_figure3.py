"""Read the 19 markers of Figure 3 (page S198 of the article PDF) into data units.

The figure is vector art. Each marker is a filled circle drawn with four curves; its centre is mapped to data units with the
axis tick marks of the same drawing. Names come from the label printed beside each marker (labels are drawn as outlines, so
they were matched by eye on a rendering of the page and are listed here in the order of the markers from bottom to top).

Usage: python3 read_figure3.py <article.pdf> <out.tsv>
"""
import sys

import fitz  # PyMuPDF

PAGE = 6  # zero-based index of page S198
X0, X1 = 206.82, 424.02  # x ticks 0 and 1.0 (pt)
Y0, Y1 = 218.88, 71.88   # y ticks 3.0 and 4.0 (pt)
FIG_BOTTOM = 230.0       # Figure 4 lies below this

# Names by marker, from the lowest marker on the page to the highest (matched by eye to the label beside each marker).
NAMES_BOTTOM_TO_TOP = [
    "Agriculture, forestry, fishing and hunting",
    "Professional, scientific and technical services",
    "Finance, insurance, and management",
    "Real estate",
    "Mining, oil and gas",
    "Utilities",
    "Transportation and warehousing",
    "Information and cultural industries",
    "Wholesale trade",
    "Public administration",
    "Manufacturing",
    "Administrative and support, waste management",
    "Arts, entertainment and recreation",
    "Construction",
    "Other services",
    "Retail trade",
    "Accommodation and food services",
    "Educational",
    "Health care and social assistance",
]


def main(pdf, out):
    page = fitz.open(pdf)[PAGE]
    pts = set()
    for g in page.get_drawings():
        r = g["rect"]
        if r.y1 > FIG_BOTTOM or len(g["items"]) != 4 or g["items"][0][0] != "c":
            continue
        pts.add((round((r.x0 + r.x1) / 2, 2), round((r.y0 + r.y1) / 2, 2)))
    pts = sorted(pts, key=lambda t: -t[1])
    # one marker is drawn twice with a 0.01 pt offset; merge markers closer than 0.1 pt
    merged = []
    for p in pts:
        if not merged or abs(merged[-1][0] - p[0]) > 0.1 or abs(merged[-1][1] - p[1]) > 0.1:
            merged.append(p)
    if len(merged) != 19:
        sys.exit(f"expected 19 markers, found {len(merged)}")
    with open(out, "w") as f:
        f.write("industry\tx_routine_share\ty_proximity\tx_pt\ty_pt\n")
        for name, (cx, cy) in zip(NAMES_BOTTOM_TO_TOP, merged):
            x = (cx - X0) / (X1 - X0)
            y = 3 + (Y0 - cy) / (Y0 - Y1)
            f.write(f"{name}\t{x:.4f}\t{y:.4f}\t{cx}\t{cy}\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
