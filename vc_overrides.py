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

    # --- Dec W3/W4 review + cross-week consistency ---
    # ivonescimab beat Keytruda, but Summit/Akeso are large-cap public -- same logic as
    # Dianthus: rich data past venture entry -> build-better, not compelling.
    {"match": "ivonescimab", "type": "opportunity",
     "why": "Validated PD-1\u00d7VEGF but Summit/Akeso past venture entry \u2014 build a better/next-gen one"},
    # Label fixes (mechanism was mislabeled by the generic matcher):
    {"match": "CovalentAI",  "type": "differentiated", "why": "Novel: covalent KRAS G12C (on + off state)"},
    {"match": "Puhe",        "type": "differentiated", "why": "Novel: pan-RAS(ON) molecular glue (+ STAT6 degrader)"},
    # Reviewed data calls (Dec W3/W4):
    {"match": "IM-1021",     "type": "differentiated", "why": "Novel: ROR1 ADC, cleaner TOP1 payload than loncastuximab's PBD (16% CRR caps it)"},
    {"match": "TN-201",      "type": "differentiated", "why": "Novel: one-time AAV correction of MYBPC3 HCM \u2014 white space vs symptom drugs"},
    {"match": "STX-0712",    "type": "differentiated", "why": "Novel: CCR2 CyTac monocyte depletor; 38% monotherapy ORR in post-HMA CMML (aza-combos run higher, not same-regimen); atypical CRS a flag"},
    {"match": "CLN-978",     "type": "opportunity",    "why": "Build-better: off-the-shelf CD19xCD3 drives autoimmune remission; Gr3 neurotox/CRS is the fixable flaw"},
    {"match": "QRL-201",     "type": "differentiated", "why": "Novel: STMN2-restoring splicing ASO (50% slowing is relative, absolutes undisclosed)"},
    {"match": "SC451",       "type": "differentiated", "why": "Novel: hypoimmune (HLA-KO/CD47) islets aiming for immunosuppression-free T1D; no efficacy yet"},
    {"match": "VX-670",      "type": "differentiated", "why": "Novel: cell-penetrating EEV oligo delivery; best-in-class 39% splicing correction, no function data yet"},
    {"match": "DMR-001",     "type": "differentiated", "why": "Novel: mutant-CALR antibody; venture-stage play on a target big pharma is now validating"},
    {"match": "AB-6725",     "type": "differentiated", "why": "Novel: long-acting TSLPxIL-33 bispecific; space validated by GSK/Clement $1.4B deal the same week"},
    {"match": "Imcivree",    "type": "opportunity",    "why": "Build-better: MC4R validated ($10.1B AZ); oral/weekly owned, but variant-correctors and CV-clean biased agonists for broad obesity stay open"},

    # --- Suppressions (reviewed, judged not a venture-lens highlight) ---
    # Orzeyful (oveporexton): Takeda, approved blockbuster; orexin agonism is validated
    # but the space is crowded (Takeda's own TAK-360/495, Alkermes, Centessa) -- not this story.
    {"match": "Orzeyful",    "type": None,             "why": ""},
    # cemdisiran (Livsayis): Regeneron/Alnylam, approved; C5 is a crowded/validated target,
    # not venture white space.
    {"match": "cemdisiran",  "type": None,             "why": ""},
    # risto-cel: Beam, ~$3-4B public (past venture entry); base-edited SCD hard to
    # differentiate from Vertex/CRISPR Casgevy.
    {"match": "risto-cel",   "type": None,             "why": ""},
    # remibrutinib (Rhapsido): Novartis, approved/late-stage big-pharma BTK -- not venture.
    {"match": "remibrutinib", "type": None,            "why": ""},
    # bulumtatug fuvedotin (Mabwell 9MW2821): same-target/same-payload Nectin-4 MMAE me-too
    # vs Padcev, never tested head-to-head, CP301 excludes prior Nectin-4/MMAE ADC -> no
    # post-Padcev data. China-centric; not a US venture-lens highlight.
    {"match": "bulumtatug",  "type": None,            "why": ""},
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
