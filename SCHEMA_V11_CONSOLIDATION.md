# Frequency Codex — Schema v1.1.0 Consolidation (C16)

**Date:** 2026-12-22 (America/Chicago) | **Status:** CREATE-ONLY governance doc. **Honesty note:** the original C1–C10 proposal list lived in compacted session history; this consolidation is reconstructed from observable artifacts (wave cells, receipts, register lessons, index schema) and marks reconstructed items as such.

## Cell schema v1.0.0 (in force, all 35 waves)

`cell_id, schema_version, material_id, element_symbols, domain, measurand, band_id, freq_low_Hz, freq_high_Hz, wavelength_nm, condition_id, value{reported, reported_unit, usable, usable_unit, conversion_note, uncertainty, tolerance, limits}, evidence{tier, evidence_class, exact_definitional, source_id, source_url, source_sha256, workbook_locator, dataset_id}, status, provenance_notes`

## Vocabularies in force

- **tier**: A (exact/defining), B (compiled/published), C (derived), D (gap registration).
- **status**: compiled; compiled_derived; compiled_exact; compiled_derived_flagged_xcheck_divergence; compiled_flagged_source_conflict; compiled_flagged (in-cell notes).
- **domain** (14 in corpus): optical, acoustic, electromagnetic, nuclear, material_properties, constants, dielectric, magnetic, thermal, mechanical, chemical, structural, catalytic, biological (as observed in index).
- **condition record**: condition_id, material_id, T_K, P_Pa, Pp_Pa, optical_path_cm, resolution_cm_inverse, scans, baseline_correction, same_aliquot_documented, caveat, state_evidence.

## Conventions introduced by Waves 2B–2I (consolidated here)

1. **Multi-reference second-source records**: same measurand from a second source kept as separate cells with per-cell cross-check delta notes (2G/2H); disagreements preserved, never averaged (directive §17).
2. **Unit-normalization discipline**: cross-check deltas computed in a common unit frame; lineage unit frames recorded (J/mol vs eV; kg/m³ vs g/cm³) — the 2H catch.
3. **Categorical verbatim**: string values carried with `usable: null` and `reported_unit: "categorical (source verbatim)"` (2C/2D/2H).
4. **Isotope identifiers**: isotope-resolved entries carry the verbatim isotope label in provenance (2C).
5. **Material identity crosswalk (2I)**: element-level ELMREF-* ↔ REFIDX-* pairs as a first-class artifact enabling cross-domain joins; compound/workbook-level crosswalk registered as future work (composition parsing).
6. **Query index schema**: cells(wave, material_id, domain, measurand, band, freq pair, wavelength, condition_id, value_usable, unit, reported, tier, status, provenance) + waves(file, count, sha); flat-streaming rebuild procedure documented (A12).
7. **Exact defining constants**: tier A cells with `exact_definitional: true` and BIPM reference (2E/A10).

## v1.1.0 proposed changes (consolidated)

- Unify material identity across spaces via the crosswalk artifact (join keys typed: element symbol where applicable).
- Normalize the flag/limits vocabulary into a closed enum (current: xcheck_divergence, source_conflict, free-text notes).
- Make unit-frame metadata explicit per cell (source unit frame vs normalized frame).
- Promote the crosswalk and index schemas into the schema document itself.

## Open

- Compound-level and workbook-material crosswalk (composition parsing).
- C16 remains OPEN until owner sign-off on v1.1.0 (publication gate).