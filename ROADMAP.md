# Biotech News Tracker — roadmap & future-proofing notes

Running notes on scaling, performance, and ideas. Update as things ship.

## Done

- **Lazy column rendering** — the desktop carousel builds only the focused week ±2 up
  front; other weeks are lightweight header placeholders that hydrate on navigation
  (all columns build when an indication is pinned). Positioning is index×width math, so
  placeholders don't disturb layout. Initial DOM dropped ~22.8k → ~8.3k nodes at 15 weeks.
- **Data splitting (inline recent + background archive)** — the hosted build (`--split`)
  inlines only the 4 most recent weeks, so first paint is instant and ~constant regardless
  of archive size. Older weeks ship in `data/archive.json` and stream in the background
  right after first paint. Cross-week views (overview, Signals, search) wait for the
  archive; older columns hydrate on navigation. Shell ~740KB today and it stops growing
  with weeks (only a tiny per-week meta entry is added).
- **Graceful archive failure** — if `data/archive.json` can't be fetched, recent weeks keep
  working and Signals/Search show a one-line message instead of retrying forever.
- **Self-contained build kept** — `biotech_tracker.html` is still fully inlined (works
  offline, nothing to fetch) for download/sharing. CI builds both via `.github/workflows/build.yml`.
- **Cross-week aggregations guarded** against not-yet-loaded weeks.

## Performance reference points (15 weeks)

- Self-contained HTML: ~1.6 MB. Split shell: ~740 KB + `archive.json` ~840 KB.
- First paint: ~0.3–0.5 s. Initial DOM after lazy render: ~8.3k nodes.
- The two scaling axes: **DOM build** (fixed by lazy columns) and **download/parse** (fixed
  for first paint by data splitting; total archive still grows but loads in the background).

## Ideas not yet done (roughly in priority order)

1. **Parser resilience** — make a single malformed/empty weekly `.docx` skip itself instead
   of risking the whole build. Matters more as uploads accumulate. Low risk, high value.
2. **Per-week archive files** — split `archive.json` into one file per week
   (`data/week-<id>.json`). Lets the browser cache unchanged weeks across deploys, so each
   new week only downloads *that* week. Natural once the archive is large (~50+ weeks).
3. **Only fetch weeks the user actually opens** — true constant *total* download, but
   conflicts with cross-week features (overview, Signals, search) which need all weeks.
   Would require precomputing cross-week aggregates server-side (in the parser) and shipping
   them in a small manifest so those views don't need every week's full story data.
4. **Build-time size check** — warn in CI if the shell HTML creeps past a threshold (e.g.
   > 1 MB), so inlining doesn't silently regress.
5. **Precomputed per-week counts in `meta`** — so placeholder column headers can show story
   counts before their data loads (currently they show "…" until hydrated).
6. **Virtualize very long columns / detail lists** — only matters if a single week ever has
   hundreds of stories.
7. **Service worker for offline + instant repeat loads** — previously removed because it
   caused load failures; revisit only with a carefully tested cache-then-revalidate setup.
8. **Date-range / "load older" control** — let the user bound how far back to load, as a
   product-level lever on top of the technical lazy loading.

## Investor-lens taste (for reference when recalibrating)

- **The lens is for a VENTURE investor.** "compelling" and "differentiated" require a
  venture-stage asset: NOT big pharma / large-cap (`_BIG_PHARMA_RX`, checked on the lead
  company, not a partner named in the headline) and NOT already approved/marketed. Big-pharma
  and approved assets can still be **build-better targets** (the incumbent to beat).
- Priority when a story fits more than one: **compelling > differentiated > build-better**
  (easiest → hardest to underwrite).
- A failed/neg program is never "differentiated" (but can be build-better if it showed real
  efficacy and stumbled on a solvable flaw).
- Build-better now also fires on **unmet need** ("no approved therapy" → open white space).
- Differentiation names the novelty ("Novel: molecular glue"); crowded modalities are pruned
  (ex-vivo base/prime-edited cell therapy, me-too intravitreal complement) — revisit the
  `_DIFF_SPECIFIC_RX` list as fields mature.
- Known gaps the auto-rules miss: rare-disease assets whose efficacy is a knockdown %, not a
  curated endpoint (e.g. FSHD/DM1 siRNAs), tox/tolerability flaws stated only in prose, and
  "is the data good enough / is this company too big now" judgments. These go in the manual
  override list.
- **Match the treatment setting before any cross-trial comparison** (the heuristic can't, so
  it's an override-judgment check). A later-line / post-failure monotherapy ORR is NOT
  comparable to a frontline or combination ORR, even for the same disease and number. Examples:
  Solu's STX-0712 38% ORR is post-HMA CMML MONOTHERAPY, which looks weak only if wrongly
  benchmarked against frontline HMAs (~40% ORR incl. HI; true CR in CMML is only ~16-21%).
  Line alone is not the axis: Faron AND Taran both have post-HMA data too — Faron's 63-80%
  post-HMA ORR is bexmarilimab + azacitidine COMBINATION and mostly MDS (not CMML); Taran's
  headline PREACH-M is treatment-naive + aza + RAS/CBL-selected (its only post-HMA MONOtherapy
  read is an older single-agent Ph1 with modest responses). So the apples-to-apples question —
  post-HMA CMML monotherapy — has no clean competitor, and combos posting higher ORRs doesn't
  make Solu worse. Always hold line, monotherapy-vs-combo, disease, biomarker selection, AND
  endpoint (CR vs ORR-incl-HI) constant before comparing.
- An **atypical safety signal for the modality** is a red flag worth weighting (e.g. CRS from a
  targeted cytotoxic like Solu's CCR2 depletor — CRS is expected from T-cell engagers, not ADCs/
  cytotoxics — so it signals an on-target cytokine liability that caps "compelling").
- **Enumerate the distinct axes of build-better** before deciding the wedge is closed: mechanism,
  population, safety/market expansion, formulation. An incumbent owning the obvious axis doesn't
  foreclose orthogonal ones. E.g. Rhythm/AZ own oral+weekly MC4R within rare-genetic obesity, but
  variant-correctors (reach misfolded-MC4R patients agonists can't — cf. Congruence) and CV-clean
  biased agonists (open *common* obesity — cf. Superluminal) are untouched. A big-pharma
  validation/M&A event is worth an opportunity tag when a specific, nameable, UNOWNED axis remains.
- **Can't tag novelty you can't name.** A black-box "novel target" + a biobucks headline (Corellia)
  is a validation rumor, not a differentiated bet — "differentiated" needs a nameable mechanism.
- **Relative % without absolutes is a yellow flag** (QurAlis "50% slower decline"; worse in ALS),
  and a biomarker lead is undercut when a peer failed despite it (Entrada 39% splicing vs Avidity,
  which failed its trial at 16%). A top crossover leading a round (RA in Sana) is a soft signal,
  not a thesis — weight the mechanism.
- **Manual overrides** (`vc_overrides.py`): a list of `{match, type, why}` that pins a specific
  story's lens tag over the heuristic (type=None suppresses). Match on a unique drug/program
  name. Use it for the calls the heuristic can't make (high-valuation public cos, modest-but-
  interesting data, build-better reframes of big-pharma assets). Seeded from Dec W2–W4 feedback.
- Also non-venture now: big-pharma partner in a deal headline is ignored (we check the lead
  company), reverse-merger / IPO / SPAC headlines (already public), and BeOne/BeiGene, Lundbeck.
- Open follow-up: W2 has duplicated stories (Otsuka/Ionis ulefnersen, Inventiva lanifibranor)
  from the source digest — cleanest fix is a corrected re-upload (as done for W3), since the
  two copies are near-duplicates with slightly different wording (not exact-match dedupable).
- **Compelling** = strong, de-risked efficacy (beat active comparator, standout readout,
  stat-sig p-value — read from the whole story incl. detail bullets).
- **Differentiated** = a novel mechanism/route/format, even if data is unclear.
- **Build-better** = you'd have to build a new drug to capture it: a blockbuster market with
  an incumbent gap, OR a pioneer that showed breakthrough efficacy but stumbled on a
  *solvable* flaw (safety/selectivity/tolerability/convenience/durability/resistance) — a
  setback is fine, the stumble is the opening.
- Excluded from all tags: dead/retreating programs, pure financing/sales headlines,
  diagnostics. The red font in the source `.docx` is the authoritative negative signal
  (from Dec 2026 W2 on), OR'd with the heuristic detector.
