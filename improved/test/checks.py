"""Compare the 19 industry points of the build with the reading of Figure 3 (test/figure3_reading.tsv) and write out/checks.txt.

Match rule (log/frozen.txt): "Band alone": each coordinate within 4 percent of the reading; the main output matches when all 38 do.
Side check: the five industries the text names, against a descriptive rule fitted to the reading (x >= 0.55 and y >= 3.2).
Usage: python3 -I test/checks.py <inputs folder> <out folder>
"""
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
BAND = 0.04
NAMED_FIVE = ["Retail trade", "Construction", "Manufacturing", "Wholesale trade", "Transportation and warehousing"]
X_MIN, Y_MIN = 0.55, 3.2


def compare(points, reading):
    m = reading.merge(points, on="industry", suffixes=("_fig", "_ours"), validate="one_to_one")
    if len(m) != 19:
        raise SystemExit(f"industries do not match the figure: {len(m)} of 19 merged")
    for a in ("x_routine_share", "y_proximity"):
        m[f"{a}_gap"] = (m[f"{a}_ours"] - m[f"{a}_fig"]) / m[f"{a}_fig"]
        m[f"{a}_ok"] = m[f"{a}_gap"].abs() <= BAND
    return m


# NAICS 2017 sectors that Figure 3 joins into one point (31-33, 44-45, 48-49 by the NAICS standard; 52 with 55 by the label
# "Finance, insurance, and management"); every other 2-digit sector stands alone. Added by the second check (29 December 2026):
# a sector moved to another group (NAICS 49 in retail) kept all 38 coordinates inside the band.
JOINED = [{"31", "32", "33"}, {"44", "45"}, {"48", "49"}, {"52", "55"}]


def partition_ok():
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), "code"))
    import settings as S
    groups = {}
    for code, label in S.INDUSTRY_GROUPS.items():
        groups.setdefault(label, set()).add(code)
    return all(len(g) == 1 or g in JOINED for g in groups.values()) and len(groups) == 19


def main(inputs, out):
    reading = pd.read_csv(os.path.join(HERE, "figure3_reading.tsv"), sep="\t")
    points = pd.read_csv(os.path.join(out, "industry_points.tsv"), sep="\t")
    m = compare(points, reading)
    raw = pd.read_csv(os.path.join(inputs, "vse", "occ_4_digit_ind_3_digit.csv"))
    ca_total = int(raw.loc[raw.province == "CA", "n_workers_weighted_round"].sum())
    built_total = int(points["workers"].sum())
    total_ok = ca_total == built_total
    lines = ["Checks of the build against Figure 3 (reading of the vector drawing; band alone, 4 percent)", ""]
    lines.append(f"{'industry':48s} {'x fig':>7s} {'x ours':>7s} {'gap':>7s} {'':4s} {'y fig':>7s} {'y ours':>7s} {'gap':>7s}")
    for _, r in m.iterrows():
        lines.append(
            f"{r.industry:48s} {r.x_routine_share_fig:7.4f} {r.x_routine_share_ours:7.4f} {r.x_routine_share_gap:+7.1%} "
            f"{'pass' if r.x_routine_share_ok else 'FAIL':4s} {r.y_proximity_fig:7.4f} {r.y_proximity_ours:7.4f} "
            f"{r.y_proximity_gap:+7.1%} {'pass' if r.y_proximity_ok else 'FAIL'}")
    nx, ny = int(m.x_routine_share_ok.sum()), int(m.y_proximity_ok.sum())
    part_ok = partition_ok()
    main_ok = nx == 19 and ny == 19 and total_ok and part_ok
    lines += ["", f"workers in the 19 industries {built_total} against the Canada rows of the count file {ca_total}: "
              f"{'pass' if total_ok else 'FAIL'}"]
    lines += [f"NAICS sectors joined only as in Figure 3 (31-33, 44-45, 48-49, 52 with 55): {'pass' if part_ok else 'FAIL'}"]
    lines += [f"x inside the band: {nx} of 19; y inside the band: {ny} of 19",
              f"MAIN OUTPUT (all 38 coordinates inside the band): {'MATCH' if main_ok else 'MISS'}", ""]

    sel_fig = set(m.loc[(m.x_routine_share_fig >= X_MIN) & (m.y_proximity_fig >= Y_MIN), "industry"])
    sel_ours = set(m.loc[(m.x_routine_share_ours >= X_MIN) & (m.y_proximity_ours >= Y_MIN), "industry"])
    lines.append(f"Side check, descriptive rule x >= {X_MIN} and y >= {Y_MIN} (fitted to the reading, not the author's):")
    lines.append(f"  on the reading: {'the five named' if sel_fig == set(NAMED_FIVE) else sorted(sel_fig)}")
    lines.append(f"  on our points:  {'the five named: pass' if sel_ours == set(NAMED_FIVE) else 'FAIL ' + str(sorted(sel_ours))}")
    m["rx_fig"] = m.x_routine_share_fig.rank(ascending=False).astype(int)
    m["rx_ours"] = m.x_routine_share_ours.rank(ascending=False).astype(int)
    m["ry_fig"] = m.y_proximity_fig.rank(ascending=False).astype(int)
    m["ry_ours"] = m.y_proximity_ours.rank(ascending=False).astype(int)
    lines.append("  rank of the five named among 19 (1 = highest): routine share figure/ours, proximity figure/ours")
    for n in NAMED_FIVE:
        r = m[m.industry == n].iloc[0]
        lines.append(f"    {n:34s} {r.rx_fig:2d}/{r.rx_ours:2d}   {r.ry_fig:2d}/{r.ry_ours:2d}")
    cx = m[["x_routine_share_fig", "x_routine_share_ours"]].corr(method="spearman").iloc[0, 1]
    cy = m[["y_proximity_fig", "y_proximity_ours"]].corr(method="spearman").iloc[0, 1]
    lines.append(f"  rank correlation over the 19, figure against ours: x {cx:.3f}, y {cy:.3f}")
    text = "\n".join(lines) + "\n"
    open(os.path.join(out, "checks.txt"), "w").write(text)
    print(text)
    return main_ok


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
