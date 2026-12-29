"""Every open choice of the build, one switch each, with its place in the paper (Blit 2020, Canadian Public Policy 46(S2)).

The full reasons are in log/frozen.txt and out/choices.tsv.
"""

# C1 Weights (page S197: counts by occupation and industry "from the 2016 Census Public Use Microdata File").
#    The public use file is on a site that refuses scripts; the stand-in is the 2016 Census count of workers by 4-digit NOC and
#    3-digit NAICS released by the Vancouver School of Economics team (column below, rows of the province code below).
WEIGHT_FILE = "vse/occ_4_digit_ind_3_digit.csv"
WEIGHT_COLUMN = "n_workers_weighted_round"
PROVINCE = "CA"  # C7: national rows only

# Proximity score by 4-digit NOC (page S196 to S197 and note 6: the Vancouver team's measures).
SCORE_FILE = "vse/occ_4_digit_job.csv"
SCORE_COLUMN = "proximity"

# C2 Occupation level of the proximity average (page S197: weighted average over "each occupation employed in that industry").
#    "noc4": 4-digit NOC weighted by the industry's own counts (frozen).
#    "group40": scores first averaged to the 40 groups of Table A.1 with national counts, then weighted by industry shares (diagnostic).
PROXIMITY_LEVEL = "noc4"

# C3 Reading of Table A.1 (page S202). The routine/non-routine column of each code is read from the article PDF at run time.
#    "layout_break": in the manual row, the groups typeset in the non-routine column after the six service groups (codes starting
#                    with 8 or 9) are read as routine (frozen; reasons in log/frozen.txt).
#    "as_typeset":   the columns exactly as typeset (diagnostic).
TABLE_A1_READING = "layout_break"
TABLE_A1_PAGE = 10           # zero-based page index of page S202 in the article PDF
TABLE_A1_COLUMN_SPLIT = 300  # pt: codes left of this are in the non-routine column, right of it in the routine column

# C5 Industry groups (Figure 3, 19 NAICS industries; the label "Finance, insurance, and management" joins NAICS 52 and 55).
INDUSTRY_GROUPS = {
    "11": "Agriculture, forestry, fishing and hunting",
    "21": "Mining, oil and gas",
    "22": "Utilities",
    "23": "Construction",
    "31": "Manufacturing", "32": "Manufacturing", "33": "Manufacturing",
    "41": "Wholesale trade",
    "44": "Retail trade", "45": "Retail trade",
    "48": "Transportation and warehousing", "49": "Transportation and warehousing",
    "51": "Information and cultural industries",
    "52": "Finance, insurance, and management", "55": "Finance, insurance, and management",
    "53": "Real estate",
    "54": "Professional, scientific and technical services",
    "56": "Administrative and support, waste management",
    "61": "Educational",
    "62": "Health care and social assistance",
    "71": "Arts, entertainment and recreation",
    "72": "Accommodation and food services",
    "81": "Other services",
    "91": "Public administration",
}
