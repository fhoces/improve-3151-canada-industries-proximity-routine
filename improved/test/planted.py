"""Planted errors T1 to T5 (log/frozen.txt). Each is applied to a copy of code/ in a temporary folder, run in both the frozen form
(4-digit) and the diagnostic form D2 (40 groups), and must be caught: the run stops, the total check fails, or fewer coordinates lie
inside the band than in the clean run of the same form.
Usage: python3 -I test/planted.py <inputs folder>"""
import io, contextlib, os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
inputs = os.path.abspath(sys.argv[1])
PLANTS = {
    "T1 unweighted proximity mean": ("run_all.py", '(w["n"] * w["prox"]).sum() / w["n"].sum()', 'w["prox"].mean()'),
    "T2 group key from unpadded code": ("run_all.py", 'f"{int(noc4):04d}"[:2]', 'str(int(noc4))[:2]'),
    "T3 all provinces kept": ("run_all.py", 'counts[counts["province"] == S.PROVINCE]', 'counts[counts["province"].notna()]'),
    "T4 NAICS 55 left out": ("settings.py", '"55": "Finance, insurance, and management",', ''),
    "T5 Table A.1 as typeset": ("settings.py", 'TABLE_A1_READING = "layout_break"', 'TABLE_A1_READING = "as_typeset"'),
    "T6 NAICS 49 put in retail (added by the second check)": ("settings.py", '"49": "Transportation and warehousing"', '"49": "Retail trade"'),
}
def run(code_dir, level):
    out = tempfile.mkdtemp()
    s = open(os.path.join(code_dir, "settings.py")).read().replace('PROXIMITY_LEVEL = "noc4"', f'PROXIMITY_LEVEL = "{level}"')
    open(os.path.join(code_dir, "settings.py"), "w").write(s)
    r = subprocess.run([sys.executable, "-I", os.path.join(code_dir, "run_all.py"), inputs, out], capture_output=True, text=True)
    if r.returncode != 0 and not os.path.exists(os.path.join(out, "checks.txt")):
        return "stopped: " + (r.stderr.strip().splitlines() or ["?"])[-1][:90]
    t = open(os.path.join(out, "checks.txt")).read()
    tot = [l for l in t.splitlines() if l.startswith("workers in")][0].split(": ")[-1]
    band = [l for l in t.splitlines() if l.startswith("x inside")][0]
    part = [l for l in t.splitlines() if l.startswith("NAICS sectors")][0].split(": ")[-1]
    return f"total {tot}; sectors {part}; {band}"
def copy():
    d = tempfile.mkdtemp(); shutil.copytree(os.path.join(ROOT, "code"), os.path.join(d, "code")); shutil.copytree(HERE, os.path.join(d, "test"))
    return os.path.join(d, "code")
lines = []
for level in ("noc4", "group40"):
    clean = run(copy(), level); lines.append(f"[{level}] clean: {clean}")
    for name, (f, a, b) in PLANTS.items():
        c = copy(); p = os.path.join(c, f); s = open(p).read()
        assert a in s, (name, a); open(p, "w").write(s.replace(a, b))
        res = run(c, level)
        caught = res != clean
        lines.append(f"[{level}] {name}: {res} -> {'caught' if caught else 'NOT CAUGHT'}")
print("\n".join(lines))
