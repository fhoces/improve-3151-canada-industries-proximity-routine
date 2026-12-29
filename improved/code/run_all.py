"""Figure 3 of Blit (2020): average physical proximity and fraction of workers in routine occupations for 19 Canadian industries.

Usage: python3 -I code/run_all.py <inputs folder> [<out folder>]
  <inputs folder> holds vse/occ_4_digit_job.csv, vse/occ_4_digit_ind_3_digit.csv (Vancouver School of Economics COVID risk tool
  repository) and paper/article.pdf (the published article, for Table A.1). <out folder> defaults to out/ beside code/.
Settings and their places in the paper: code/settings.py. After the build, test/checks.py (if present) compares with Figure 3.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import pandas as pd  # noqa: E402

import settings as S  # noqa: E402
from table_a1 import read_table_a1  # noqa: E402


def need(path):
    if not os.path.exists(path):
        sys.exit(f"missing input: {path} (see inputs/SOURCES.tsv for where to get it)")
    return path


def group_of(noc4):
    """2-digit group of Table A.1 for a 4-digit NOC code stored without leading zeros."""
    two = f"{int(noc4):04d}"[:2]
    if two in ("01", "02", "03", "04", "05"):
        return "01-05"
    if two in ("07", "08", "09"):
        return "07-09"
    return two


def build(inputs, out, proximity_level=None, table_reading=None, verbose=True):
    proximity_level = proximity_level or S.PROXIMITY_LEVEL
    table_reading = table_reading or S.TABLE_A1_READING
    os.makedirs(out, exist_ok=True)

    counts = pd.read_csv(need(os.path.join(inputs, S.WEIGHT_FILE)))
    scores = pd.read_csv(need(os.path.join(inputs, S.SCORE_FILE)))
    routine = read_table_a1(need(os.path.join(inputs, "paper", "article.pdf")), table_reading)

    n_all = len(counts)
    counts = counts[counts["province"] == S.PROVINCE].copy()
    counts = counts.rename(columns={S.WEIGHT_COLUMN: "n"})
    total_ca = counts["n"].sum()

    # industries
    counts["naics2"] = counts["ind_3_digit"].astype(int).astype(str).str[:2]
    bad = sorted(set(counts["naics2"]) - set(S.INDUSTRY_GROUPS))
    if bad:
        sys.exit(f"NAICS codes outside the 19 groups: {bad}")
    counts["industry"] = counts["naics2"].map(S.INDUSTRY_GROUPS)

    # occupations: group of Table A.1 and routine flag
    counts["group"] = counts["occ_4_digit"].map(group_of)
    missing_groups = sorted(set(counts["group"]) - set(routine))
    if missing_groups:
        sys.exit(f"occupation groups not in Table A.1: {missing_groups}")
    counts["routine"] = counts["group"].map(routine)

    # proximity scores (one per 4-digit NOC)
    if scores["occ_4_digit"].duplicated().any():
        sys.exit("duplicate occupations in the score file")
    sc = scores[["occ_4_digit", S.SCORE_COLUMN]].rename(columns={S.SCORE_COLUMN: "prox"})
    counts = counts.merge(sc, on="occ_4_digit", how="left", validate="many_to_one")

    if proximity_level == "group40":
        # diagnostic: national count-weighted mean of the 4-digit scores within each 40-group, used for every industry
        nat = counts.dropna(subset=["prox"]).groupby("group").apply(
            lambda d: (d["n"] * d["prox"]).sum() / d["n"].sum(), include_groups=False)
        counts["prox"] = counts["group"].map(nat)
    elif proximity_level != "noc4":
        sys.exit(f"unknown PROXIMITY_LEVEL {proximity_level}")

    # dropped from the proximity average (no score)
    nos = counts[counts["prox"].isna()]
    dropped = nos.groupby(["occ_4_digit", "industry"], as_index=False)["n"].sum()

    rows = []
    for ind, d in counts.groupby("industry"):
        w = d.dropna(subset=["prox"])
        rows.append({
            "industry": ind,
            "x_routine_share": d.loc[d["routine"], "n"].sum() / d["n"].sum(),
            "y_proximity": (w["n"] * w["prox"]).sum() / w["n"].sum(),
            "workers": int(d["n"].sum()),
            "workers_without_score": int(d["n"].sum() - w["n"].sum()),
        })
    res = pd.DataFrame(rows).sort_values("industry")
    if len(res) != 19:
        sys.exit(f"expected 19 industries, got {len(res)}")
    if res["workers"].sum() != total_ca:
        sys.exit("workers lost between the file and the industries")

    res.to_csv(os.path.join(out, "industry_points.tsv"), sep="\t", index=False, float_format="%.4f")
    dropped.to_csv(os.path.join(out, "dropped_occupations.tsv"), sep="\t", index=False)
    pd.Series(routine, name="routine").rename_axis("group").to_csv(os.path.join(out, "table_a1_read.tsv"), sep="\t")
    with open(os.path.join(out, "coverage.txt"), "w") as f:
        f.write(f"rows in count file (all provinces): {n_all}\n")
        f.write(f"rows kept ({S.PROVINCE}): {len(counts)}\n")
        f.write(f"workers ({S.PROVINCE}): {int(total_ca)}\n")
        f.write(f"occupations ({S.PROVINCE}): {counts['occ_4_digit'].nunique()}\n")
        f.write(f"occupations without a proximity score: {sorted(nos['occ_4_digit'].unique().tolist())}\n")
        f.write(f"workers without a proximity score: {int(nos['n'].sum())} "
                f"({nos['n'].sum() / total_ca:.4%} of all)\n")
        f.write(f"proximity level: {proximity_level}; Table A.1 reading: {table_reading}\n")
        f.write(f"routine groups: {sorted(k for k, v in routine.items() if v)}\n")
    if verbose:
        print(res.to_string(index=False, float_format=lambda v: f"{v:.4f}"))
    return res


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    inputs = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(HERE), "out")
    build(inputs, out)
    checks = os.path.join(os.path.dirname(HERE), "test", "checks.py")
    if os.path.exists(checks):
        subprocess.run([sys.executable, "-I", checks, inputs, out], check=True)


if __name__ == "__main__":
    main()
