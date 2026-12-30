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
#   why   : a PRACTICAL one-liner (shown under the story):
#            - build-better  -> name the single most impactful improvement to build.
#            - compelling    -> lead with the one stat that shows best-in-class potential.
#            - differentiated-> the feature that MATTERS (prefer a real efficacy/subgroup/
#              patient-benefit signal over a buzzword like "AI-designed", which alone means little).
#
# First matching entry wins. Keep match strings unique to avoid catching the wrong story.

VC_OVERRIDES = [
    # --- Dec 2026 W2 ---
    {"match": "Enara",       "type": "differentiated", "why": "Pan-tumor TCE with complete regressions preclinically (real efficacy, not just a format claim)"},
    {"match": "Epicrispr",   "type": "differentiated", "why": "Silences the DUX4 driver epigenetically (no DNA cut) \u2014 FSHD efficacy readout pending"},
    {"match": "Treeline",    "type": "opportunity",    "why": "Build better: a deeper-responding BCL6 degrader \u2014 Treeline's ORR is modest and it's now public/high-value"},
    {"match": "Epkinly",     "type": "opportunity",    "why": "Build better: match the ORR/PFS but deliver the OS benefit Epkinly hasn't shown"},
    {"match": "claseprubart","type": "opportunity",    "why": "Build better: active-C1s works in MMN but Dianthus is ~$6B \u2014 room for a cheaper/more-selective entrant"},
    {"match": "bocunebart",  "type": "opportunity",    "why": "Build better: a more effective PACAP-pathway drug \u2014 bocunebart looks weak yet blockbuster demand is there"},

    # --- Dec 2026 W3 ---
    {"match": "SRP-1001",    "type": "opportunity",    "why": "Build better: a DUX4 siRNA with deeper, durable knockdown \u2014 Sarepta's shortfall is the opening"},
    {"match": "SRP-1003",    "type": "opportunity",    "why": "Build better: a DMPK drug where splicing repair matches the knockdown (Sarepta's lagged)"},
    {"match": "azetukalner", "type": "opportunity",    "why": "Build better: a better-tolerated Kv7 opener \u2014 efficacy is shown but discontinuation/tolerability drag"},

    # --- Dec W3/W4 review + cross-week consistency ---
    # ivonescimab beat Keytruda, but Summit/Akeso are large-cap public -- same logic as
    # Dianthus: rich data past venture entry -> build-better, not compelling.
    {"match": "ivonescimab", "type": "opportunity",
     "why": "Validated PD-1\u00d7VEGF but Summit/Akeso past venture entry \u2014 build a better/next-gen one"},
    # Label fixes (mechanism was mislabeled by the generic matcher):
    {"match": "CovalentAI",  "type": "differentiated", "why": "Covalent KRAS G12C hitting both on+off states (vs off-state-only sotorasib/adagrasib)"},
    {"match": "Puhe",        "type": "differentiated", "why": "Pan-RAS(ON) molecular glue \u2014 hits RAS variants single-allele inhibitors miss"},
    # Reviewed data calls (Dec W3/W4):
    {"match": "IM-1021",     "type": "differentiated", "why": "Novel: ROR1 ADC, cleaner TOP1 payload than loncastuximab's PBD (16% CRR caps it)"},
    {"match": "TN-201",      "type": "differentiated", "why": "Novel: one-time AAV correction of MYBPC3 HCM \u2014 white space vs symptom drugs"},
    {"match": "STX-0712",    "type": "differentiated", "why": "Novel: CCR2 CyTac monocyte depletor; 38% monotherapy ORR in post-HMA CMML (aza-combos run higher, not same-regimen); atypical CRS a flag"},
    {"match": "CLN-978",     "type": "opportunity",    "why": "Build-better: off-the-shelf CD19xCD3 drives autoimmune remission; Gr3 neurotox/CRS is the fixable flaw"},
    {"match": "QRL-201",     "type": "differentiated", "why": "Novel: STMN2-restoring splicing ASO (50% slowing is relative, absolutes undisclosed)"},
    {"match": "SC451",       "type": "differentiated", "why": "Novel: hypoimmune (HLA-KO/CD47) islets aiming for immunosuppression-free T1D; no efficacy yet"},
    {"match": "VX-670",      "type": "differentiated", "why": "Novel: cell-penetrating EEV oligo delivery; best-in-class 39% splicing correction, no function data yet"},
    {"match": "DMR-001",     "type": "differentiated", "why": "Novel: mutant-CALR antibody; venture-stage play on a target big pharma is now validating"},
    {"match": "AB-6725",     "type": "differentiated", "why": "TSLPxIL-33 bispecific \u2014 may reach the low-eosinophil COPD current biologics miss; GSK/Clement $1.4B validated the space"},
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

    # --- Per-week review: Aug 2026 W1 ---
    # Just-IPO'd / commercial-event fast-followers whose "better version" is already built & public.
    {"match": "BH-30643",     "type": None,            "why": ""},  # BlossomHill 4th-gen EGFR, just IPO'd, crowded resistance niche
    {"match": "daraxonrasib", "type": None,            "why": ""},  # Revolution large-cap; this story is an opex-guidance event
    {"match": "LTG-001",      "type": None,            "why": ""},  # Latigo Nav1.8, just IPO'd, me-too behind approved Journavx
    {"match": "levosimendan", "type": None,            "why": ""},  # Tenax: Ph3 LEVEL failed 6MWD (Aug W2) -> suppress both weeks

    # --- Per-week review: Aug 2026 W2 ---
    {"match": "divesiran",   "type": "compelling",    "why": "88% hematocrit-control response in phlebotomy-dependent PV (TMPRSS6->hepcidin iron restriction)"},
    {"match": "DT120",       "type": "compelling",    "why": "6-pt pbo-adj HAM-A (43% vs 16% response) Ph3 GAD; novel single-session psychedelic"},
    {"match": "ABCL635",     "type": "opportunity",    "why": "Build better: antibody NK3R (monthly SC, no liver-tox signal) fixes fezolinetant's liver-tox warning + daily dosing"},
    {"match": "IDP-001",     "type": "differentiated", "why": "Proximity/dual-antigen conditional bispecific ADC -- tumor-selectivity for a wider therapeutic index (pre-data)"},
    {"match": "Vykat",       "type": "opportunity",    "why": "Build better: Vykat missed its DESTINY primary (weak controlled efficacy) + 7-death post-marketing signal -- a safer, truly-efficacious PWS drug wins"},
    {"match": "SION-719",    "type": "opportunity",    "why": "Build better: NBD1 is the genetically-validated, highest-value CF target (~$5B); SION-719 too weak (1 vs 10mM) -- a more potent stabilizer is the prize"},
    {"match": "Hemab",       "type": "differentiated", "why": "First-ever SC prophylaxis for Glanzmann (sutacimig): >50% Ph2 bleed reduction, Ph3-bound -- white space"},
    {"match": "engasertib",  "type": "differentiated", "why": "First targeted therapy for HHT (only off-label Avastin today) -- normalizes AKT-driven vascular malformations"},

    # --- Per-week review: Aug 2026 W3 ---
    {"match": "Orpathys",    "type": None,             "why": ""},  # AZ/HUTCHMED big-pharma positive Ph3 in crowded MET-resistance -- competitor, not venture
    {"match": "eloralintide","type": None,             "why": ""},  # Lilly big-pharma, amylin crowded -- competitor positive data, not venture
    {"match": "ENV-308",     "type": "differentiated", "why": "Novel Lac-Phe/CNDP2 exercise-mimetic appetite pathway (distinct from GLP-1/amylin); HV Ph1 tolerability + leptin drop, no wt-loss data yet"},
    {"match": "Revtorpyk",   "type": "opportunity",    "why": "Build better: standout 0.24 HR in PIK3CA-WT white space, but pan-PI3K/mTOR tox is the flaw -- a cleaner version wins"},
    {"match": "V940",        "type": "opportunity",    "why": "Build better: 0.51 RFS HR validates personalized neoantigen vaccine -- off-the-shelf vs the per-patient manufacturing burden is the opening"},

    # --- Per-week review: Aug 2026 W4 ---
    {"match": "intismeran",  "type": "opportunity",    "why": "Build better: 0.51 RFS / 0.41 DMFS HR validates it -- off-the-shelf vs the per-patient manufacturing burden is the opening"},
    {"match": "CTX310",      "type": "opportunity",    "why": "Build better: one-time in-vivo ANGPTL3 edit (79% knockdown) vs chronic antibody -- in-vivo lipid editing is a live venture space"},
    {"match": "GB-0895",     "type": "differentiated", "why": "Long-acting TSLP: Q6M dosing (98-day t1/2 vs Tezspire's ~21) is the leap; biomarker-only so far"},
    {"match": "opakalim",    "type": None,             "why": ""},  # Biohaven large-cap; the cleaner Kv7 build-better is already built & licensed ($400M SK)
    {"match": "AusperBio",   "type": "compelling",     "why": "30% functional cure at W72 as HBV monotherapy -- a standout in the field's holy-grail endpoint (China Ph2a, needs confirmation)"},
    {"match": "OVX836",      "type": "differentiated", "why": "Novel conserved-NP/T-cell flu approach toward cross-strain protection (immunogenicity only so far)"},
    # novel platforms / paths-to-new-drugs worth watching (user-flagged)
    {"match": "DUPAC",        "type": "differentiated", "why": "Novel: next-gen ADC payloads active in TOPO1-resistant tumors (the wave after DXd/Dato resistance)"},
    {"match": "BL1332",       "type": "differentiated", "why": "Novel: ocular-restricted TRPV1 blocker -- local delivery sidesteps the systemic hyperthermia that killed the class, for underserved ocular surface pain"},
    {"match": "Outer platform","type": "differentiated","why": "Novel platform: human skin kept alive ex vivo + AI to screen compounds -- a new path to dermatology actives"},
    {"match": "ProFound",     "type": "differentiated", "why": "Novel initiative: expanded-proteome AI to find causal preeclampsia targets beyond sFlt-1 (delivery is the only cure today)"},

    # --- Per-week review: Sep 2026 W1 ---
    # cuts (big-pharma winning/failed, me-too)
    {"match": "CERVINO",      "type": None,             "why": ""},  # AbbVie BCMA TCE: big-pharma, saturated MM-TCE class
    {"match": "pelacarsen",   "type": None,             "why": ""},  # Novartis/Ionis: FAILED Lp(a)HORIZON primary
    {"match": "AZD5462",      "type": None,             "why": ""},  # AZ relaxin: big-pharma positive Ph2, already oral
    {"match": "Teva IL-15",   "type": None,             "why": ""},  # big-pharma, modest celiac data
    {"match": "bofanglutide", "type": None,             "why": ""},  # me-too GLP-1 (China/Menarini), crowded
    # autoimmune CAR-T safety setbacks -> build-better (safer off-the-shelf B-cell depletion, cf. Cullinan)
    {"match": "rap-cel",      "type": "opportunity",    "why": "Build better: autoimmune CD19 CAR-T works (SRI-4 in all 18) but 3 deaths from IEC-HS is the safety wedge -> a safer off-the-shelf approach wins"},
    {"match": "zola-cel",     "type": "opportunity",    "why": "Build better: autoimmune CD19 CAR-T efficacy is there but inflammatory/IEC-HS events are the wedge -> safer off-the-shelf B-cell depletion"},
    {"match": "MER511",       "type": "differentiated", "why": "Novel: degrades the pathogenic TSHR autoantibodies driving Graves/TED (vs symptomatic care); Lilly acquired"},
    # additions (user-flagged)
    {"match": "HMPL-A830",    "type": "differentiated", "why": "Novel: EGFR ADC carrying a KRAS-inhibitor payload (targeted-therapy payload, not cytotoxic); no efficacy data yet"},
    {"match": "Pluvicto",     "type": "opportunity",    "why": "Build better: RLT is dose-limited by off-target tox -- more tumor-specific delivery (better targeting/alpha-emitters) could dose higher"},
    {"match": "SIM0660",      "type": "differentiated", "why": "Novel: dual-antigen CD79a x CD19 TCE (vs single-antigen CD20 TCEs) -- less antigen escape; B-NHL + autoimmune"},
    {"match": "AGX101",       "type": "differentiated", "why": "Novel: TM4SF1 target + nuclear-delivered ADC payload (two novelties); venture-stage"},
    {"match": "NeuShen",      "type": "differentiated", "why": "Novel: selective M4 PAM (non-D2 antipsychotic, post-Cobenfy wave) + non-hallucinogenic 5-HT2A; venture, pre-efficacy"},
    {"match": "apazunersen",  "type": "opportunity",    "why": "Build better: UBE3A-ATS unsilencing is validated (Ionis 97% symptom improvement) but apazunersen missed the hard cognitive endpoint -- a better Angelman ASO (Oak Hill rugonersen) is the opening"},
    {"match": "Superluminal", "type": "differentiated", "why": "Novel: oral biased MC4R agonist -- the CV-clean broad-obesity play vs Rhythm's injectable Imcivree; venture-stage"},
    {"match": "EGEN-2784",    "type": "differentiated", "why": "Novel: 10-edit CRISPR pig-kidney xenotransplant for the organ shortage (3/5 MGH recipients); frontier platform"},
    {"match": "ELA026",       "type": "differentiated", "why": "Novel: SIRPa antibody, first targeted therapy for secondary HLH -- a deadly hyperinflammatory white space"},
    {"match": "FLUm3HA",      "type": "opportunity",    "why": "Build better: HA+NA dual-antigen broadens flu protection vs HA-only (Moderna paused its NA program) -- the next-gen flu lesson"},
    {"match": "psilocybin for CIPN", "type": "differentiated", "why": "Novel: 5-HT2A agonism prevents CIPN by preserving axonal mitochondria (vs symptomatic duloxetine); striking preclinical durability, academic-stage"},
    {"match": "Clozapine for pediatric", "type": "opportunity", "why": "Build better: clozapine's unmatched TRS efficacy is gated by agranulocytosis/metabolic tox + monitoring -- a 'clean clozapine' is a long-sought opening"},
    {"match": "CD228V",      "type": "opportunity",    "why": "Build better: melanoma-selective CD228/melanotransferrin -- Pfizer's cytotoxic ADC failed, but an immune-payload (e.g. IL-12) ADC could turn the target into an immune-activating approach"},

    # --- Per-week review: Sep 2026 W5 ---
    {"match": "prula-cel",   "type": "differentiated", "why": "Novel: allogeneic off-the-shelf gamma-delta CD20 CAR-T -- single outpatient dose, no >Gr2 CRS, 50% complete renal response in LN (the safer autoimmune CAR-T the field needs)"},
    {"match": "ai3Bio",      "type": "differentiated", "why": "Novel: selectively depletes pathogenic Th17 cells (CD161-targeted LNP -> cGAS-STING apoptosis)"},
    {"match": "petrelintide","type": None,             "why": ""},  # Roche-partnered, crowded amylin class -- competitor, not venture
    {"match": "AMT-130",     "type": "differentiated", "why": "Novel: AAV HTT-lowering gene therapy -- first-ever disease-modifying signal in Huntington's (44% cUHDRS slowing vs external control; small/non-randomized)"},
    {"match": "SPR2015",     "type": "differentiated", "why": "Novel: oral molecular glue vs KRAS G12D(ON) (vs the covalent/IV crowd); Merck-licensed $2.1B"},
    {"match": "brelovitug",  "type": "differentiated", "why": "Novel: HBsAg antibody for chronic HDV -- 56% virologic response in a near-empty white space (only bulevirtide in EU)"},
    {"match": "ABO2203",     "type": "differentiated", "why": "Novel: LNP-delivered mRNA-encoded CD19xCD3 TCE for autoimmune -- in-vivo TCE twist on B-cell depletion (Novartis-partnered)"},
    {"match": "elismetrep",  "type": "differentiated", "why": "Novel target: oral TRPM8 blocker, mechanistically distinct from CGRP/5-HT1F/triptans. Bet is a new shot for CGRP-refractory migraine, NOT efficacy -- Ph2b 18% 2h pain-free vs 9% pbo sits below gepants (~21% vs 11%); watch Ph3 for refractory benefit"},

    # --- Per-week review: Oct 2026 W1 ---
    {"match": "IAM1363",     "type": "differentiated", "why": "Brain-penetrant + HER2-selective TKI (spares EGFR -> avoids the diarrhea/rash that caps dual HER2/EGFR inhibitors), CNS-active where tucatinib is limited; efficacy readout pending (IPO-stage)"},
    {"match": "Rina-S",      "type": "opportunity",    "why": "FRalpha topo1 ADC, 46% ORR / 9.5mo PFS in PROC -- topo1 payload sidesteps Elahere's ocular toxicity (the real axis); flags a hot FRalpha-ADC space, though Genmab/large-cap owns this asset"},
    {"match": "Cylembio",    "type": "opportunity",    "why": "Off-the-shelf IDO/PD-L1 peptide vaccine added to Keytruda in 1L melanoma -- the opening vs personalized neoantigen vaccines (V940) is no per-patient manufacturing; needs the Ph3 OS to land"},
    {"match": "cabotegravir + NNRTI", "type": None,    "why": ""},  # big-pharma LA-HIV (ViiV); no clean venture opening -- generic auto 'resistance gap' was filler
    {"match": "ENV-105",     "type": "differentiated", "why": "Novel: CD105/endoglin antibody targets the AR-resistance pathway -- Ph2 interim 17.7 vs 2.0mo PFS added to apalutamide in mCRPC (striking, but interim and small)"},
    {"match": "lixudebart",  "type": "differentiated", "why": "Novel: CLDN1 antibody binds the fibrosis-exposed epitope (shielded in healthy tight junctions) -> organ-agnostic antifibrotic; Ph2 eGFR/proteinuria gains, CSL $355M upfront"},
    {"match": "taladegib",   "type": "differentiated", "why": "Hedgehog-pathway inhibitor showing ppFVC *improvement* (+207mL vs -56mL decline) in IPF where Ofev/Esbriet only slow decline -- the feature that matters if Ph3 confirms"},
    {"match": "Mogenry",     "type": "differentiated", "why": "Mutation-agnostic optogenetic gene therapy for RP (opsin in surviving bipolar cells) -- 17-letter BCVA gain vs 3 sham, durable to 4yrs; works regardless of causative mutation"},
    {"match": "sasineprocel","type": "differentiated", "why": "Autologous iPSC-derived dopaminergic neurons -- no immunosuppression (vs allogeneic grafts); Ph1/2a 15-pt MDS-UPDRS III gain + 2.3hr more ON time"},
    {"match": "solengepras", "type": "differentiated", "why": "Novel non-dopaminergic target (GPR6 inverse agonist) for PD motor fluctuations -- Ph3 +1.6 vs 1.0hr ON time; brakes the indirect pathway without directly stimulating dopamine receptors"},
    {"match": "BBT001",      "type": "differentiated", "why": "IL4Ra x IL31 bispecific -- adds itch control to the Dupixent axis + half-life extension for less-frequent dosing; Ph1 64% pbo-adj EASI-75 at W6 (IV, biologic-naive)"},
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
