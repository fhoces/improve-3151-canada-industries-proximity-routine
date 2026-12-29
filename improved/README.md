# The improvement's files

What this code does, how it was checked and what it leaves out: see [../IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

- `code/run_all.py <inputs folder> [<out folder>]` builds the 19 industry points of Figure 3 and runs `test/checks.py`.
- `code/settings.py` holds every open choice, each with its place in the paper.
- `test/` holds the reading of Figure 3, the checks, the diagnostics and the planted errors. `out/` holds our results.
- `log/frozen.txt` is the note fixed before any result was computed.
- `inputs/SOURCES.tsv` lists the inputs. The inputs themselves are not in the repository: see the top README.
