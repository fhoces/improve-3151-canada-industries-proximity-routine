# Improvement of "Automation and Reallocation: Will COVID-19 Usher in the Future of Work?" (Blit)

Canadian Public Policy 46(S2), S192-S202, 2020. https://doi.org/10.3138/cpp.2020-065

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the economy: Python code, written from the paper
by the census project, that rebuilds both coordinates of the 19 industries of Figure 3 (the share of workers in routine occupations and the
average physical proximity score) from public files, and compares them with the figure. Everything is in `improved/`. It holds none of the
author's materials and no input data.

## Where to get the original materials

- **The paper**: https://doi.org/10.3138/cpp.2020-065 (University of Toronto Press). Place it as `improved/inputs/paper/article.pdf`; the code
  reads Table A.1 and the test reads Figure 3 from it. The author published no code and no data. Section 2 of the report lists the places searched.
- **Proximity scores and census counts** (public, MIT licence): the repository of the Vancouver School of Economics COVID risk tool,
  https://github.com/pbaylis/vse-risk-tool, commit c4f4066bb2dfe3c302612613502453f1a0c2e32c. Place these two files in `improved/inputs/vse/`:

      https://raw.githubusercontent.com/pbaylis/vse-risk-tool/c4f4066bb2dfe3c302612613502453f1a0c2e32c/data/input/occ_4_digit_job.csv
      https://raw.githubusercontent.com/pbaylis/vse-risk-tool/c4f4066bb2dfe3c302612613502453f1a0c2e32c/data/input/occ_4_digit_ind_3_digit.csv

  Sizes and checksums are in `improved/inputs/SOURCES.tsv`.
- **The file the paper names for the counts**: the 2016 Census Public Use Microdata File, individuals (Statistics Canada, catalogue 98M0001X),
  https://www150.statcan.gc.ca/n1/en/catalogue/98M0001X. It was not used: the site refuses scripts. The Vancouver team's census counts stand in for it.

## Running

Python 3 with pandas and PyMuPDF. From `improved/`, with the inputs in place:

    python3 -I code/run_all.py inputs           # the 19 points and the checks against Figure 3
    python3 -I test/diagnostics.py inputs out   # the 40-group form and Table A.1 as typeset
    python3 -I test/planted.py inputs           # planted errors, each must be caught
