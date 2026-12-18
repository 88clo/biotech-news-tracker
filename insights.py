# -*- coding: utf-8 -*-
"""Curated, analyst-authored indication insights (the "hybrid" tier).

Keyed by "Area > Indication" (the same label the mobile By-indication view shows).
Each value is a 2-3 sentence read written for an investor/developer: it leads with
the UNDERAPPRECIATED signal (what is quietly de-risking, or a lesson the crowd is
missing) and the WHITE SPACE (where the ceiling of current approaches leaves room
to build a better drug). <b>...</b> marks programs/companies; <em>...</em> adds
light emphasis. These are deliberately opinionated; the deterministic heuristic in
the page handles every indication without a curated entry.

Refresh these when the underlying programs move materially.
"""

INSIGHTS = {
 "Metabolic > Obesity":
  "The GLP-1/GIP/glucagon incretin axis is validated and commoditizing \u2014 the bar is now "
  "beating tirzepatide, not placebo, which is why <b>survodutide</b> (13% weight loss) and the "
  "muscle-sparing myostatin bets (<b>Regeneron</b> trevogrumab, <b>Roche</b> emugrobart) were "
  "abandoned. The underappreciated signal is <b>amylin</b> as the next validated axis "
  "(<b>Zealand/Roche</b> petrelintide, <b>Lilly</b> eloralintide) and oral small molecules "
  "(<b>orforglipron</b>, <b>aleniglipron</b>) chasing injectable-level efficacy. White space for a "
  "better drug: durable weight-loss <em>maintenance</em> (a graveyard so far), lean-mass "
  "preservation without the failed myostatin route, and the under-contested rare genetic/"
  "hypothalamic obesity niche (MC4R, Bardet-Biedl).",

 "Cancer > NSCLC":
  "EGFR is the crowded battleground, but the signal to watch is the <b>PD-1\u00d7VEGF</b> bispecific "
  "(<b>Summit/Akeso</b> ivonescimab) \u2014 strong PFS (HR 0.70) and a $2B AZ bet \u2014 paired with "
  "its cautionary lesson: the FDA CRL'd it for China-heavy evidence, so the real white space is "
  "Western confirmatory data behind these China-originated assets. ADCs are the other validated "
  "wave (TROP2 <b>sac-TMT</b>, EGFR\u00d7HER3 <b>iza-bren</b>, EGFR\u00d7cMET), concentrated in the "
  "post-TKI resistance setting where a better drug can still win.",

 "Neuro > Alzheimer's":
  "Symptomatic and device plays keep failing (<b>Lilly</b> mevidalen, <b>AriBio</b> AR1001, "
  "<b>Cognito</b> 40 Hz, <b>Priavoid</b> amyloid-oligomer), so the de-risking signal has quietly "
  "shifted to <b>tau</b> knockdown \u2014 <b>Biogen/Ionis</b> diranersen (38% CDR-SB slowing) and "
  "<b>Arrowhead</b> ARO-MAPT (73% CSF tau) show real target engagement. With blood pTau assays now "
  "cleared for primary care, the white space is disease-modifying tau therapy delivered <em>earlier</em>, "
  "and an oral or peripheral route (vs intrathecal ASO) is the open prize.",

 "Metabolic > Diabetes":
  "Incretins are commoditizing (<b>Lilly</b> tirzepatide ~$15B; insulin now facing biosimilars like "
  "<b>Civica</b>'s), so differentiation is migrating to oral dosing (<b>orforglipron</b> beating "
  "insulin in ACHIEVE-4) and hard CV/renal outcomes (<b>Mounjaro</b>'s MACE claim). The "
  "underappreciated white space sits in the adjacencies incretins don't address \u2014 residual lipid "
  "risk (ANGPTL4 <b>MAR001</b> for sHTG) and rare hyperinsulinism \u2014 where a better drug faces "
  "far less competition.",

 "Cancer > Breast cancer":
  "HR+/HER2- is well-served (<b>Roche</b> giredestrant SERD approved, <b>Novartis</b> Kisqali CDK4/6), "
  "so the signal is the next resistance node: <b>CDK2/4</b> inhibition for CDK4/6-resistant disease "
  "(<b>Iambic</b> IAM-C1) and brain-penetrant HER2 for CNS metastasis (<b>Iambic</b> IAM1363). "
  "AI-designed chemistry is the underappreciated platform angle here. White space: CDK4/6-refractory "
  "HR+ and CNS-active HER2 \u2014 both acknowledged gaps where current agents fall short.",

 "Cardio > Cardiomyopathy":
  "Two mechanisms are validated \u2014 TTR silencing for ATTR-CM (<b>Alnylam</b> Amvuttra, 28% mortality "
  "cut) and cardiac myosin inhibition for HCM (<b>Cytokinetics</b> aficamten) \u2014 but the modality "
  "lesson is sharp: within ATTR, siRNA and the oral stabilizer (<b>BridgeBio</b> Attruby) won while the "
  "ASO failed (<b>AZ/Ionis</b> Wainua missed CARDIO-TTRansform) and one-shot CRISPR hit liver tox "
  "(<b>Intellia</b> nex-z). The white space is a <em>durable</em> TTR knockdown (annual or one-time) that "
  "solves the tox, plus myosin inhibitors expanding into non-obstructive HCM.",

 "Immuno > Lupus / lupus nephritis":
  "B-cell depletion is now validated in SLE (<b>Roche</b> Gazyva approved; <b>BMS</b> Sotyktu TYK2 "
  "positive), and the field is racing toward CD19 cell therapy \u2014 but the lesson is a safety ceiling: "
  "<b>Novartis</b> tied 3 CAR-T trial deaths to immunosuppression and multiple programs paused. The "
  "underappreciated, safer signal is off-the-shelf B-cell engagers and in-vivo CD19 (mRNA/TCE, "
  "<b>Abogen/Novartis</b>) plus dual BAFF/APRIL (<b>RemeGen</b> TACI). White space: a durable, outpatient "
  "B-cell reset without CAR-T toxicity \u2014 especially in lupus nephritis.",

 "Cancer > Melanoma":
  "The validated frontier is combination immunotherapy added to PD-1: <b>Moderna/Merck</b>'s personalized "
  "neoantigen mRNA vaccine (intismeran, Ph3) and <b>Replimune</b>'s intratumoral oncolytic (approved "
  "post-PD-1). Off-the-shelf vaccines are the underappreciated contrarian bet (<b>IO Biotech</b> Cylembio) "
  "against the personalized-mRNA orthodoxy. White space: PD-1-refractory disease and the neoadjuvant/"
  "adjuvant resected settings, where durable relapse prevention is still unmet.",

 "Cardio > Atherosclerosis / lipids":
  "The big de-risking lesson is that Lp(a) \u2014 the ~20% of patients statins and PCSK9 can't touch \u2014 "
  "just got harder: <b>Novartis/Ionis</b> pelacarsen (ASO) <em>failed</em> Lp(a)HORIZON, reopening the "
  "question for the siRNA and oral Lp(a) entrants behind it. PCSK9 is validated and going oral (<b>Merck</b> "
  "Lipfendra) and long-acting siRNA (<b>Novartis</b> Leqvio, ORION-4). White space: an Lp(a) lowerer that "
  "actually moves outcomes, and residual inflammatory risk (IL-6, <b>Novartis</b> pacibekitug) \u2014 both "
  "large, statin-unaddressed pools.",

 "Cancer > Multiple myeloma":
  "BCMA is fully validated and crowding (<b>J&amp;J</b> Tecvayli, <b>Legend</b> Carvykti), so the signal is "
  "multi-specific redirection \u2014 BCMA\u00d7GPRC5D\u00d7CD3 trispecifics (<b>J&amp;J</b> ramantamig, 100% "
  "ORR in 1L) and dual-target CAR-T (BCMA\u00d7TACI) built to pre-empt antigen escape. The underappreciated "
  "re-entry is oral CELMoD degraders (<b>BMS</b> Zenbexus). White space: moving T-cell engagers into "
  "1L/transplant-eligible disease and durable off-the-shelf options as <b>Sanofi</b> exits oncology.",

 "Cancer > Prostate cancer":
  "PSMA radioligand therapy is the validated growth engine (<b>Novartis</b> Pluvicto expanding into mHSPC; "
  "<b>Lantheus</b>/Curium consolidating imaging) \u2014 but dosing is capped by marrow/kidney exposure, which "
  "is the white space: higher-activity or better-tolerated RLT and dose-intensification. The underappreciated "
  "clinical signal is targeted combinations in mCRPC (<b>Kairos</b> CD105 ENV-105, 17.7 vs 2.0 mo PFS). Note "
  "the ADC graveyard here (CD46, CD228) \u2014 antigen selection, not the modality, is the lesson.",

 "Skin > Atopic dermatitis":
  "IL-4/13 is validated, but the oral-vs-biologic contest is the real signal: <b>Kymera</b>'s oral STAT6 "
  "degrader KT-621 (72% EASI, near-biologic efficacy) is the standout, threatening injectable dominance. The "
  "lesson from the graveyard is target discipline \u2014 TSLP (<b>Aclaris</b>), OX40L (<b>AbCellera</b>, "
  "<b>ImageneBio</b> hold) and KIT (<b>Celldex</b>) all failed or stalled. White space: an oral that matches "
  "dupilumab, and bispecifics (IL-13\u00d7TSLP, IL-13\u00d7IL-18) for the dupilumab-inadequate segment.",

 "Cancer > Pancreatic cancer":
  "RAS is finally druggable and that's the validated breakout \u2014 <b>Revolution</b>'s multi-selective "
  "RAS(ON) daraxonrasib reached approval, with G12D-specific entrants (<b>Verastem</b> VS-7375, 41% ORR; "
  "<b>SciBrunch</b> molecular glue) close behind. But the lesson is that broad pan-RAS is riskier "
  "(<b>Erasca</b> ERAS-0015 discontinued) and non-RAS adjuncts keep failing (<b>Arcus</b> CD73 futility). "
  "White space: 1L RAS combinations and the resistance/durability problem \u2014 single-agent RAS inhibition "
  "won't hold.",

 "Cancer > Lymphoma":
  "CD20\u00d7CD3 bispecifics are the validated engine moving into earlier lines \u2014 <b>AbbVie/Genmab</b> "
  "Epkinly (EPCORE DLBCL-2, 0.49 PFS HR vs R-CHOP) is the signal, though its 1L filing slipped for a scan "
  "re-read. Oral degraders are the underappreciated angle (BCL6 <b>Treeline</b>), alongside BTK franchises "
  "extending into 1L (<b>BeOne</b> Brukinsa, MCL). White space: fixed-duration, outpatient bispecific regimens "
  "in newly-diagnosed DLBCL that can displace R-CHOP.",

 "Psych > Depression / TRD":
  "Psychedelics are the validated, advancing axis \u2014 multiple 5-HT2A agonists posting double-digit MADRS "
  "separations (<b>Helus</b> HLP003, <b>AbbVie/Gilgamesh</b> bretisilocin, <b>Lilly/Atai</b> DMT) with "
  "<b>Compass</b> psilocybin filing. The differentiated, underappreciated bet is non-hallucinogenic "
  "neuroplastogens (<b>Delix</b> zalsupindole) that could decouple efficacy from supervised dosing. White "
  "space: a rapid-acting antidepressant without the in-clinic administration and reversibility concerns now "
  "dogging devices/BCI and ketamine formulations.",

 "Cancer > Bladder cancer":
  "Intravesical delivery is the validated platform wave in NMIBC \u2014 gene therapy (<b>enGene</b> EG-70), "
  "oncolytic virus (<b>CG Oncology</b> cretostimogene) and drug-eluting systems (<b>J&amp;J</b> TAR-200, "
  "<b>ImmunityBio</b> Anktiva) are all converging on BCG-unresponsive disease. The signal is that durable, "
  "surgery-sparing local therapy is where the race has concentrated. White space: BCG-naive and "
  "intermediate-risk disease (earlier lines), plus neoadjuvant ADC+IO in muscle-invasive disease "
  "(<b>AZ</b> Padcev+Imfinzi).",

 "Cancer > Solid tumors (various)":
  "This is where novel targets get their first read, and the signal is conditionally-active biologics \u2014 "
  "dual-masked T-cell engagers (<b>Vir</b> PRO-XTEN, Gilead-backed) and tumor-selective ADCs (Nectin-4 "
  "<b>Mabwell</b>, 5T4, CDH6) \u2014 built to widen the therapeutic window that sank earlier TCEs and ADCs. "
  "White space: the GDF-15 axis for the immunosuppression/cachexia barrier (<b>CatalYm</b> visugromab) and "
  "ctDNA-guided dosing, both targeting why solid-tumor immunotherapy underperforms.",

 "Eye > Geographic atrophy (dry AMD)":
  "Geographic atrophy is defined by its ceiling: the approved complement inhibitors (<b>Apellis</b> "
  "Syfovre/C3, <b>Astellas</b> Izervay/C5) only slow lesion growth modestly, with no demonstrated vision "
  "benefit and real intraocular-inflammation risk \u2014 so the bar has moved from beating placebo to beating "
  "complement, which is exactly what sank <b>Aviceda</b>'s SIGLEC agonist (no difference vs avacincaptad). "
  "The underappreciated lesson: anatomic lesion-slowing is a commoditized, possibly dead-end endpoint. White "
  "space for a better drug: a <em>functional/vision</em> endpoint rather than lesion area, durable or "
  "one-time delivery (gene therapy for sustained complement modulation), and non-complement mechanisms "
  "(neuroprotection, mitochondrial rescue) that address why photoreceptors actually die.",

 "Eye > Wet AMD (nAMD)":
  "Wet AMD is a mature anti-VEGF franchise where the whole game is now <em>durability</em>, not efficacy \u2014 "
  "every entrant has to match aflibercept on vision while stretching the dosing interval. The signal: "
  "sustained-release and bispecific approaches are delivering (<b>Kodiak</b> Zenkuda non-inferior with 54% of "
  "patients on 6-monthly dosing; <b>Ollin/Innovent</b>'s VEGF\u00d7Ang2 drew a $2.2B <b>J&amp;J</b> buyout), "
  "while straight TKI inserts stumble on the non-inferiority bar (<b>EyePoint</b> Duravyu missed). White space: "
  "true 6-month-plus durability with a clean safety profile, and VEGF-independent mechanisms for the roughly "
  "half of patients who respond incompletely to anti-VEGF.",

 "Infectious > Measles":
  "This isn't a drug-development race \u2014 it's a policy-risk signal: the US lost measles-elimination status, "
  "kindergarten exemptions hit record highs, and federal action (the MMR-split executive order) is amplifying "
  "hesitancy. For developers the read-through is a widening, politically-contested vaccine-confidence gap. The "
  "white space is less a new antigen than durable confidence-and-access infrastructure; near-term, resurgent "
  "demand for established MMR is offset by distribution and reimbursement headwinds.",
}
