# Improvement report: Automation and reallocation in Canada, Figure 3

| | |
|---|---|
| Study | Automation and Reallocation: Will COVID-19 Usher in the Future of Work? |
| Authors | Joel Blit, 2020 |
| Version used | Journal article, Canadian Public Policy 46(S2), S192-S202, https://doi.org/10.3138/cpp.2020-065 |
| Census score before | 2 of 6: method described in detail (a public score of physical closeness at work and the share of workers in routine jobs, both averaged by industry with census data); no code or data published |
| Census score after | 5 of 6: Figure 3 rebuilt from public files; under the 10 percent match rule the form fixed in advance matches on all 38 coordinates (largest gap 6.7 percent; notes of 29 and 30 December 2026 below); all 19 industries also fall within 4 percent of the figure on both axes when closeness is first averaged to the 40 occupation groups of the paper; mark "weights from the 2016 Census counts released by the Vancouver School of Economics team, not the public use file the paper names". The form fixed in advance (closeness averaged over 4-digit occupations) missed on 6 of 19 industries under the rule of 4 percent in force when this was written; under the rule of 10 percent in force since 29 December 2026 all its 38 coordinates match (largest gap 6.7 percent) |
| Date | 29 December 2026 |
| Done by | Claude Opus 5.5, under the census project's improvement protocol |
| Cost | 5.87 dollars at API list prices: 3.17 for the searches, the code and its checks and 2.70 for the second check and this repository |

## 1. Summary
The paper places 19 Canadian industries by the closeness of their workers to other people at work and by their share of workers in routine occupations (Figure 3), and reads the industries most open to automation off the upper right of the chart. No code or data were published. This improvement rebuilds both coordinates of all 19 industries from public files: the routine share matches the figure for every industry, and the closeness score matches for every industry when it is averaged first to the paper's 40 occupation groups, a form named in advance as an alternative but run after the form fixed in advance had missed.

## 2. What the authors published
The article, with its method, Table A.1 (the routine or non-routine group of 40 occupation groups) and the figures. No code or data. The census project looked on 25 December 2026 (the author's site and CV, university pages, GitHub, Zenodo, Borealis, Hugging Face, two web searches) and found no package; OSF and Harvard Dataverse refused the script. On 29 December 2026 the author's research page, two GitHub repository searches and a DataCite search found nothing new.

## 3. What was improved
`code/` computes, for each of the 19 industry groups of Figure 3, the share of workers in routine occupations and the employment-weighted average physical proximity score. It reads the closeness score of each 4-digit occupation and the 2016 Census count of workers by 4-digit occupation and 3-digit industry from the public repository of the Vancouver School of Economics COVID risk tool, the team whose measures the paper uses. It reads the routine or non-routine column of each occupation group from Table A.1 in the article PDF at run time. Every open choice is a named switch in `code/settings.py`.

`test/` holds the reading of Figure 3 (the article's figure is vector art; each marker's centre is converted to data units with the axis ticks of the same drawing), the comparison with the build, five planted errors, and the diagnostics.

## 4. How it was checked
- Rule fixed before any result: each coordinate within 4 percent of the figure (the target is read off a figure, so the band alone decides); the output matches when all 38 coordinates do.
- Form fixed in advance (closeness averaged over 4-digit occupations, weighted by each industry's own counts): routine share inside the band for 19 of 19 industries (largest gap 3.5 percent, accommodation and food services), with the same order as the figure; closeness inside the band for 13 of 19. Outside: agriculture (-6.7 percent), professional services (-4.1), wholesale trade (-4.4), administrative and support (-5.6), arts (+5.1), accommodation and food (+6.0). A miss.
- Form named in advance as a diagnostic (closeness first averaged to the 40 occupation groups of Table A.1 with national counts, then weighted by each industry's shares of those groups): all 38 coordinates inside the band; closeness within 0.5 percent of the figure for 16 of 19 industries, largest gap mining (+1.8 percent). Its closeness runs from 3.03 to 3.95, as in the figure (3.04 to 3.95), where the fixed form runs from 2.84 to 4.01, which is what one would see if the author's count file carried occupations at that level; the paper does not say. It was run after the miss, so the level carries the mark "form chosen after the miss".
- Table A.1 exactly as typeset (natural resource and manufacturing groups in the non-routine column): routine share inside the band for 7 of 19 industries only. The build reads those groups as routine (section 6).
- Side check on the five industries the text names (retail, construction, manufacturing, wholesale, transportation): on the routine axis they hold the same ranks as in the figure. The text states no rule, so a rule was fitted to the figure for a description (routine share at least 0.55 and closeness at least 3.2): on the 40-group form it also takes in mining, whose closeness is 1.8 percent above the figure and crosses 3.2.
- The total of workers in the 19 industries equals the total of the Canada rows of the count file.
- Six planted errors (unweighted mean, wrong occupation key, all provinces kept, one industry code left out, Table A.1 as typeset, one industry code moved to another group) were each caught, in both forms. The sixth was added by the second check: NAICS 49 moved into retail trade first kept all 38 coordinates inside the band, so a check that the NAICS sectors are joined only as in Figure 3 was added to `test/checks.py`.
- A run from a clean copy gave identical outputs.
- Second check by a new agent (29 December 2026): its own code, written from the paper and the frozen note before it opened ours, and its own reading of the figure's vector markers gave the same 19 points to three decimals on both axes, in both forms and under Table A.1 as typeset. The 19 routine shares of Figure 4 sit at the same positions as those of Figure 3, as they must. Six further planted errors (a wrong industry key, a dropped occupation group, routine share counted over occupations instead of workers, scores merged one code off, an unweighted group mean, one routine group read as non-routine) all failed the checks once the sector check above was added. The file times show the 40-group form written in the frozen note before the first run.

## 5. What it does not do
It does not use the file the paper names for the counts, the 2016 Census Public Use Microdata File: the Statistics Canada site refuses scripts. It uses the census counts the Vancouver team released, from the same census. It does not rebuild Figure 4 (face-to-face discussions) or the paper's first result (recessions and routine employment from the Labour Force Survey). It does not show which occupation level the author used; the match of the 40-group form is consistent with that level.

## 6. Choices the paper does not state
- Counts by occupation and industry: the Vancouver team's 2016 Census counts in place of the public use file (switch `WEIGHT_FILE`).
- Occupation level of the closeness average: 4-digit (fixed in advance, misses) or the 40 groups (matches) (switch `PROXIMITY_LEVEL`).
- Table A.1: as typeset, the manual row puts the natural resource, processing and manufacturing groups in the non-routine column. The paper says its groups follow Cortes and others (2014), where production and similar occupations are routine manual, and the text counts manufacturing among industries with many routine tasks. The build reads the column break as a layout break: the six service groups are non-routine manual, the rest of the manual row routine (switch `TABLE_A1_READING`). Under the table as typeset, manufacturing's routine share would be 0.32, while the text counts manufacturing among the upper-right industries. For the natural resource groups (82, 84, 86) the text gives no direct support: their reading rests on the majority rule of note 3 and on the figure. The figure had been seen before this choice was made. With the 40-group form and the table as typeset, 26 of 38 coordinates fall inside the band (proximity does not depend on this reading).
- Three occupations have no closeness score (legislators and the two armed forces groups, 0.31 percent of workers, mostly public administration): left out of the closeness average only.
- Industry groups: 2-digit NAICS, with finance and insurance joined to management of companies, as the figure's label does.
- Details: `out/choices.tsv` and the frozen note in `log/`.

## 7. How to get the data
- Closeness scores and census counts: public repository github.com/pbaylis/vse-risk-tool, commit c4f4066, files data/input/occ_4_digit_job.csv and data/input/occ_4_digit_ind_3_digit.csv (about 1.3 MB together); fetched by script on 29 December 2026. The closeness column is the same in the commit of 31 May 2020. The team's data dictionary names the census as the source of the counts, and the team's paper on the tool (Baylis and others, NBER Working Paper 27881) describes it as the 2016 Census of Population; the team does not state the universe of workers further. The repository carries the MIT licence.
- Table A.1: from the published article (PDF from the publisher), placed as inputs/paper/article.pdf.
- Not obtained: the 2016 Census Public Use Microdata File, individuals (Statistics Canada, catalogue 98M0001X); its site asks for a browser check.
The repository holds no data.

## 8. How to run it
Python 3 with pandas and PyMuPDF. From the folder `improved/`, put the two files of the Vancouver repository named in section 7 in `inputs/vse/` and the article in `inputs/paper/article.pdf`, then run:

- `python3 -I code/run_all.py inputs`: writes `out/industry_points.tsv` and the other files of `out/`, and through `test/checks.py` writes `out/checks.txt`.
- `python3 -I test/diagnostics.py inputs out`: runs the 40-group form and Table A.1 as typeset, in `out/diagnostics/`.
- `python3 -I test/planted.py inputs`: runs the six planted errors in both forms (its output is kept in `out/planted.txt`).
- `python3 -I test/read_figure3.py inputs/paper/article.pdf test/figure3_reading.tsv`: reads Figure 3 again from the article.

## 9. Files
- `improved/code/`: `run_all.py` (the whole chain), `table_a1.py` (reads Table A.1 from the article), `settings.py` (every open choice, with its place in the paper).
- `improved/test/`: the reading of Figure 3 and its script, the checks, the diagnostics and the planted errors.
- `improved/out/`: the 19 points of each form, the checks, coverage, occupations without a score, the planted errors and the choices.
- `improved/log/frozen.txt`: the note fixed before any result was computed.
- `improved/inputs/SOURCES.tsv`: where each input comes from, with its size and checksum.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 5 of 6, does not change. Under this rule the form fixed in advance matches on its own: every coordinate lies within 10 percent of the figure (largest gap 6.7 percent, agriculture). The level is 5 under either form.

## Note of 30 December 2026: the mark "form chosen after the miss" dropped

On 30 December 2026 the project lead dropped the mark "form chosen after the miss" for this study. Under the match rule in force since 29 December 2026 (within 10 percent of the printed number, same direction) the form fixed in advance, closeness averaged over four-digit occupations, matches on its own: all 38 coordinates lie within 10 percent of the figure (largest gap 6.7 percent, agriculture). The level rests on that form. The form with closeness first averaged to the 40 occupation groups, run after the earlier miss, stays on record as a diagnostic (largest gap 1.8 percent). The mark on the reading of Table A.1 chosen after the figure was seen stays. The level, 5 of 6, does not change.
