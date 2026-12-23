# Frequency Codex — Program Completion Record

**Date:** 2026-12-23 (UTC) | **Status:** CREATE-ONLY corpus complete to source availability; **release and location UNDETERMINED** (owner hint: "probably github and facebook" — a venue hint, not a release authorization).

## Verified final state (2026-12-23 verification pass)

- **2,948,807 validated cells** — file sum equals manifest total exactly; **0 unparseable lines** across all 41 wave cells files.
- **41 waves** (1 → 2P), **4,173 material ids / 4,095 canonical materials** (alias-merged), **885 distinct measurands**, 14 domains.
- Manifest rev 52 → this record adds rev 53. Query index: sqlite rebuild environment-blocked (5 failure signatures); **streaming query fallback verified** (`streaming_query.py`); wave NDJSON files are source of truth.

## Program shape

- **Elements/isotopes:** weights (CIAAW 118), nuclear ground states (1B), isotope-resolved abundances (2C, 286 records), isotope masses cross-checked vs NIST (2E/A9, 6 points, max 3.42e-9 u).
- **Optical constants:** refractiveindex.info full tree (tabulated + all nine dispersion families validated 9/9 vs reference expectations + n2 shelf), THz/mmWave/EUV/X-ray bands, xraydb Chantler/FFAST (cross-referenced vs XCOM, 15 points).
- **Acoustic/elastic/condition axes:** rock vp/vs + pressure/temperature conditions (Zenodo deposits, Rostock FTIR 10–60 °C), engineering metals (Ono), Popoola granite forced-oscillation (dry + saturated + paper tables).
- **Element properties:** electronegativity, magnetism, thermal expansion, superconducting, resistivity/conductivity, moduli, hardness (Vickers MPa confirmed; Brinell 59 rows resolved by band-rule + literature + cross-scale tie-break), phase transitions, compositions (published glasses N-BK7/BOROFLOAT 33).
- **Identity layer:** crosswalk v2/v3/v4/v5.2 (element pairs, workbook names, alias map 78 classes, unified equivalence 526 groups); composition links kept separate from identity.
- **Governance:** coverage matrix (§20 vocabulary), equation library (§12), schema v1.1.0 consolidation doc, material passports (§16, top-50 canonical), branch recovery index (AEGIS/Glass Slate/Tesla/Antigravity — index-only, originals untouched).

## Integrity record (register C1–C46 + closures)

Over-flag corrections (589,641 physical extinction cells reverted), scoping-bug remediation (106,068 mis-mapped cells dropped; Wave 2P restored 4,063 k-only cells with corrected column mapping), nk-mapping verification (1,298 points, 0 mismatches), transient corrupted-line episodes (C46, rescan-clean), Wikidata source-side error (Ag boiling point = melting point; flagged, not corrected), literature unit inconsistencies documented (Brinell MPa/kgf; ChemReference mislabels).

## Release posture (per outbound-correspondence gate)

1. **Release gate:** transmission requires an explicit owner release in-session ("Release"/"send it"). Preparation ends at a send-ready package plus pre-send checklist. **"Probably github and facebook" is recorded as a venue hint, not a release.**
2. **Publication gates open before any release:**
   - Phase 4 license audit items: NIST public-access redistribution terms unconfirmed; **CC BY-NC content (Popoola paper) is non-commercial only** — segregation or exclusion required; CC BY attribution strings not yet emitted; xraydb bundled-data (Chantler/FFAST LLNL lineage) attribution pending; **staged owner lineage (R106/R132/R258 STAGED_NOT_RELEASED) must be excluded from any public package**.
   - Schema v1.1.0 owner sign-off pending (consolidation doc written).
   - Venue-specific: a GitHub package = cells + licenses + attribution + README; a Facebook post = announcement/summary, not a dataset dump. Either needs the license cleanup pass first.
3. **On owner release:** run the license cleanup pass (NC-content segregation, attribution strings, staged-lineage exclusion), package per venue, present the pre-send checklist, then transmit only on explicit release and read back per gate.

## Remaining owner-gated / externally blocked

1. Popoola E_att_*/nu_* semantics (author clarification).
2. Proprietary-glass compositions; workbook names needing composition data.
3. Schema v1.1.0 sign-off; release decision + venue (github/facebook hinted, undetermined).
4. Branch feature work (AEGIS / Glass Slate) when directed.