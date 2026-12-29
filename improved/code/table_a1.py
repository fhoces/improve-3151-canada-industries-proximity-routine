"""Read Table A.1 of the article (page S202) from the PDF: for each 2-digit NOC group, routine (True) or non-routine (False).

The column of each code is taken from its position on the page. The reading of the manual row is a switch (code/settings.py, C3).
"""
import re
import sys

import fitz  # PyMuPDF

import settings as S

CODE = re.compile(r"^(\d\d)(?:[–-](\d\d))?$")


def read_table_a1(pdf, reading):
    page = fitz.open(pdf)[S.TABLE_A1_PAGE]
    words = page.get_text("words")
    heads = {w[4]: w[1] for w in words if w[4] in ("Cognitive", "Manual") and w[0] < 90}
    if set(heads) != {"Cognitive", "Manual"}:
        sys.exit("Table A.1 not found on the expected page")
    out, manual_left = {}, []
    for x0, y0, _x1, _y1, text, *_ in words:
        if y0 < heads["Cognitive"] - 1 or x0 < 90:
            continue
        if text == "Source:":
            break
        m = CODE.match(text)
        if not m:
            continue
        # a code starts a line of the table only if it is the first word of its column on that line
        left = x0 < S.TABLE_A1_COLUMN_SPLIT
        if not any(abs(x0 - c) < 2 for c in (95.2, 331.5)):
            continue
        group = text.replace("–", "-")
        out[group] = not left
        if left and y0 >= heads["Manual"] - 1:
            manual_left.append(group)
    if len(out) != 40:
        sys.exit(f"Table A.1: expected 40 groups, read {len(out)}")
    if reading == "layout_break":
        for g in manual_left:
            if g[0] in "89":
                out[g] = True
    elif reading != "as_typeset":
        sys.exit(f"unknown TABLE_A1_READING {reading}")
    return out
