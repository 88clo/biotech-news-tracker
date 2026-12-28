# Manual investor-lens overrides.
#
# The heuristic classifier can't make every call a venture investor would (e.g. "is this
# BCL6 ORR good enough", "this company is public now at a high valuation", "the efficacy is
# a knockdown %, not a curated endpoint"). This list lets us pin a specific story's lens tag
# by hand; it wins over the heuristic.
#
# Each entry:
#   match : a distinctive substring that must appear in the story headline (case-insensitive).
#           Use a unique drug name / program code / company so it matches exactly one story.
#   type  : "compelling" | "differentiated" | "opportunity" | None  (None suppresses any tag)
#   why   : the one-line summary shown under the story (for build-better, say HOW to build).
#
# First matching entry wins. Keep match strings unique to avoid catching the wrong story.

VC_OVERRIDES = [
    # --- Dec 2026 W2 ---
    {"match": "Enara",       "type": "differentiated", "why": "Novel: pan-tumor TCE, complete regressions in preclinical models"},
    {"match": "Epicrispr",   "type": "differentiated", "why": "Novel: epigenetic DUX4 silencing (watch for differentiated FSHD efficacy)"},
    {"match": "Treeline",    "type": "opportunity",    "why": "Build-better: a stronger BCL6 degrader (ORR modest; now public / high-value)"},
    {"match": "Epkinly",     "type": "opportunity",    "why": "Build-better: strong ORR/PFS but no OS benefit yet"},
    {"match": "claseprubart","type": "opportunity",    "why": "Build-better: MMN data looks interesting (Dianthus already ~$6B)"},
    {"match": "bocunebart",  "type": "opportunity",    "why": "Build-better: bocunebart looks weak yet blockbuster sales expected"},

    # --- Dec 2026 W3 ---
    {"match": "SRP-1001",    "type": "opportunity",    "why": "Build-better: improve on the DUX4 siRNA's shortcomings"},
    {"match": "SRP-1003",    "type": "opportunity",    "why": "Build-better: splicing repair lagged knockdown \u2014 room to improve"},
    {"match": "azetukalner", "type": "opportunity",    "why": "Build-better: efficacy shown but discontinuation/tolerability to improve"},

    # --- Suppressions (reviewed, judged not a venture-lens highlight) ---
    # Orzeyful (oveporexton): Takeda, approved blockbuster; orexin agonism is validated
    # but the space is crowded (Takeda's own TAK-360/495, Alkermes, Centessa) -- not this story.
    {"match": "Orzeyful",    "type": None,             "why": ""},
    # cemdisiran (Livsayis): Regeneron/Alnylam, approved; C5 is a crowded/validated target,
    # not venture white space.
    {"match": "cemdisiran",  "type": None,             "why": ""},
]


# ---------------------------------------------------------------------------
# Within-week duplicate merges.
# The source digests occasionally list the same story twice with slightly
# different wording. Each entry keeps the FIRST matching story within a given
# week+view, rewrites its headline to the merged "best of both" text, and drops
# the remaining copies. Match on a distinctive drug/program token.
# ---------------------------------------------------------------------------
DEDUP_MERGE = [
    {"key": "ulefnersen",
     "title": "Otsuka/Ionis intrathecal FUS-targeted ASO ulefnersen for FUS-ALS: "
              "Ph3 FUSION showed HR 0.28 vs pbo on death, permanent ventilation, "
              "rescue, or progression withdrawal through W72 (~M17)"},
    {"key": "lanifibranor",
     "title": "Inventiva oral pan-PPAR agonist lanifibranor for F2/F3 MASH: "
              "Ph3 NATiV3 topline delayed past 4Q26 after liver biopsy reads "
              "\u201ccannot be reliably interpreted\u201d; timing update expected 1Q27"},
]
