"""Diagnostics after the frozen result (log/frozen.txt, D2 and D3). They do not carry the level.
Usage: python3 -I test/diagnostics.py <inputs folder> <out folder>"""
import os, sys, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "code")); sys.path.insert(0, HERE)
import run_all, checks
inputs, out = sys.argv[1], sys.argv[2]
for name, kw in {"D2_group40": dict(proximity_level="group40"), "D3_as_typeset": dict(table_reading="as_typeset")}.items():
    d = os.path.join(out, "diagnostics", name)
    run_all.build(inputs, d, verbose=False, **kw)
    with contextlib.redirect_stdout(io.StringIO()):
        ok = checks.main(inputs, d)
    print(name, [l for l in open(os.path.join(d, "checks.txt")).read().splitlines() if l.startswith("x inside")][0], "| main:", "MATCH" if ok else "MISS")
