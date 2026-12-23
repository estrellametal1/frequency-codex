# Frequency Codex — Coverage Matrix (master directive §20)

**Date:** 2026-12-22 (America/Chicago) | Create-only governance artifact. Status vocabulary per directive §20: Unstarted / Indexed / Partially researched / Substantially researched / Source-verified / Cross-referenced / Experimentally supported.

| Domain (directive §20) | Codex coverage | Status |
|---|---|---|
| Elements | 118 elements: atomic weights (1C), nuclear ground states (1B), spectral lines Z=1–99 (1), element properties (1E/1G), optical constants (1I/1Q/1S/1U/1V/1W), X/γ cross sections Z=1–100 (1D) | Source-verified (gaps: Fm–Og spectral lines = Tier-D A1/A2 dead ends registered) |
| Isotopes | Nuclear ground states 118 (1B); isotope-resolved abundances 286 records (2C); isotope masses cross-checked vs NIST Atomic Weights pages (2E/A9: 6 points, max 3.42e-9 u) | Partially researched (isotope-resolved entries exist; per-isotope level data not yet a dedicated wave) |
| Material classes | Metals/ceramics/glasses/polymers/composites/rocks/minerals via 1J/1K/1R/1N/1O; engineering materials 1K; second-source carriers 2C/2D/2G/2H; material identity crosswalk (2I: element + compound pairs); material passports (§16 exemplars) | Substantially researched |
| Phases of matter | Taxonomy registered; solids strong; gases via formula-6 + Ar data (1V); liquids partial (refractiveindex liquids); plasmas/quantum phases Unstarted | Partially researched |
| Physical forces | EM covered end-to-end by bands; gravity/strong/weak Unstarted (antigravity branch registry prerequisite) | Partially researched |
| Fields | EM spectrum bands built; magnetic ordering/susceptibility (1G); dielectric condition axis (1F/1P) | Substantially researched |
| Frequency domains | ELF→gamma registry vocabulary + data waves per band (1I THz, 1L mmWave, 1M EUV/X, 1Q/1S/1U/1V optical, 1W n2) | Substantially researched |
| Wave phenomena | Acoustic/elastic built (1J/1K/1T/1X/1Y/1Z); seismic/phonons/acoustic metamaterials Unstarted | Partially researched |
| Energy conversion mechanisms | Unstarted — registered (directive branch: Power Generation) | Unstarted |
| Spectroscopic methods | NMR/IR/Raman via workbook sheets (1N/1O); atomic lines (1); xraydb edges/lines (1M); Rostock temperature-resolved FTIR condition-axis (2F, 77,148 points 10-60C); HITRAN/molecular databases Unstarted | Partially researched |
| Material interactions (interaction matrix) | Crosswalk + condition axes built; full interaction matrix = future capability | Partially researched |
| Mathematical models / equations (directive §12) | `FC_EQUATION_LIBRARY_20261222.md`: constants, frequency-wavelength relations, band boundaries, nine dispersion-family conventions with worked examples, epsilon time-convention, exact conversions, rock-physics relations, sigma=2 r_e lambda f2 cross-check relation; schema v1.1.0 consolidation doc (`FC_SCHEMA_V11_CONSOLIDATION_20261222.md`) | Substantially researched (library + consolidation exist; owner sign-off pending) |
| Experimental techniques | Provenance records per source; technique-level indexing Unstarted | Indexed |
| Engineering applications | Unstarted — branch work (AEGIS/Glass Slate/WPT) gated on owner direction; records indexed | Unstarted |

## Reading notes

- "Source-verified" = cells carry SHA-pinned source custody + validation receipt; "Cross-referenced" = independent second extraction reconciled (Ono 1K cross-check lane); "Experimentally supported" = values trace to measured experimental deposits (most wave B/C material cells qualify at source level).
- Completeness is evaluated by scientific coverage + source quality + depth, not file count (directive §20).
- Gaps are explicit Tier-D records in `FC_GAPS_AND_OPEN_ITEMS_REGISTER_20261222.md`, never silent drops.

## Integrity & correction events (2026-12-22)

- **Identity layer**: crosswalk v2/v3 (element + workbook name links), v4 alias map (78 multi-ID classes), v5.2 unified identity equivalence (526 groups); composition links kept separate from identity.
- **C42**: n2-shelf measurand relabel (351 cells in 1S; 1W already correct).
- **C43/C44/C45**: ingest-suspect class (75,721 n-flags after over-flag correction reverting 589,641 physical extinction cells); 1Q/1S scoping bug (106,068 mis-mapped cells dropped); mis-classification incident (C45) with Wave 2P recovery (4,063 k-only cells re-ingested with corrected column mapping).
- **C44-closure**: nk-mapping verified against source rows — 1,298 points, 0 mismatches.
- **C46**: transient corrupted-line episode (3 lines) — rescan clean, cause unidentified, recorded.
- **Passports/stats regenerated post-cleanup** (4,095 canonical materials; top-50 view alias-merged).

## Cross-reference lane results (2026-12-22)

- **Wave 1M (xraydb Chantler f1/f2, 274,230 cells) vs Wave 1D (NIST XCOM SRD 8 photoelectric)**: 15 sample points (Fe/Cu/Mo/Ag/Pb × 10/30/100 keV), relative differences −3.33%..+0.70% (median ≈ −1%) — inter-compilation variability between two independent evaluations. Wave 1M status upgraded to **Cross-referenced** (sample-point validation; sampling only, not full-grid reconciliation). Artifact: `FC_PHASE2_XCHECK_1M_VS_XCOM_20261222/`.
- **Waves 2B/2C/2D/2G/2H second-source lanes**: TN 2312 magnetic table (2B, 52 cells) cross-checked vs 1G ordering cells (exact Sm/Ho/Tm-Néel matches; Cr conflict traced to source-side Wikidata error, C35 closed); sweaver2112 carrier fields (2C/2D, 4,512 cells) with reference-confirmed units; datahub second-source cross-checks (2H, 1,129 cells, 450 unit-normalized deltas, 124 genuine inter-source spreads); phase-transition second sources (2G, 282 cells). Disagreements preserved per directive §17, never averaged.
- **Query layer**: SQLite index REBUILT (flat streaming, 25.9 s; 3,050,694 cells / 35 wave files; indexes on measurand/material_id/domain/freq). A12 closed.