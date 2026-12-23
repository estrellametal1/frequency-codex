# Frequency Codex — Attributions & License Ledger

**Compiled and prepared by:** Aaron Q. Dees (DNAi — Deus Nexus Ai · EMP Software) — compilation, schema design, ingestion, verification, and curation.
**Publishing entity:** EMP Software (DBA of the software company; DNAi — Deus Nexus Ai is the parent project).
**Release posture:** free, non-commercial, educational/research use. No charging, no sale. Attribution to all source creators below.
**Date:** 2026-12-23.

## Source-by-source ledger

| Source | License / status | Use in Codex | Attribution / notice |
|---|---|---|---|
| refractiveindex.info database (Polyanskiy, Scientific Data 11:94, 2024) | CC0 1.0 (public-domain dedication, verified in tree) | optical constants n/k/n2, full tree | Cite Polyanskiy 2024 + database URL; no permission required |
| NIST Handbook atomic spectral lines; CIAAW atomic weights; IAEA nuclear data; NIST XCOM SRD 8 | U.S. Government works / standard-reference public data | spectral lines, weights, nuclear ground states, X/γ cross sections | Cite source publication; U.S. Gov works not copyright-restricted |
| NIST data.nist.gov mds2-3042/3560/3555 | NIST public access (deposit terms not an open license) | mmWave dielectric measurements | Cite NIST deposit IDs; **redistribution terms unconfirmed — flagged; inclusion here is attribution-based, non-commercial, with deposit citation** |
| xraydb 4.6.2 (+ bundled Chantler/FFAST data, LLNL lineage) | MIT (package); bundled data attribution | EUV/soft-X f1/f2, edges, lines | Retain MIT copyright notice; cite Chantler/FFAST lineage |
| Wikidata (element properties) | CC0 1.0 | element properties | Cite Wikidata; CC0 |
| PubChem (electronegativity) | U.S. Government PD | electronegativity | Cite PubChem |
| Bowserinator periodic-table JSON | CC BY-SA 4.0 | electronegativity cross-check | Attribution + share-alike on derivatives of its content |
| sweaver2112 periodic-table JSON | MIT | element properties | Retain MIT notice; cite carrier |
| Zenodo 17034393 (Tomas/Benavente/Martinez-Ibanez/Garrido 2025) | CC BY 4.0 | rock vp/vs + 20 property workbooks | Attribution + DOI |
| Zenodo 14182650 (Popoola et al. 2024) + JGR paper 10.1029/2024JB030977 | dataset CC BY 4.0; **paper CC BY-NC (non-commercial only)** | granite ultrasonics + forced-oscillation | Attribution + DOI + **non-commercial notice** (release is non-commercial ✓) |
| MDPI Applied Sciences 10(7):2230 (Ono 2020) | CC BY 4.0 | engineering acoustic/elastic tables | Attribution + DOI |
| Zenodo 6980231 (Valgardur) / 10510999 (Grimsel, Barbosa et al.) | CC BY 4.0 | Icelandic rocks / Grimsel waveforms | Attribution + DOIs |
| DTS Frequency Codex workbook v0.18 (owner-staged, STAGED_NOT_RELEASED) | Owner-controlled internal lineage | workbook-derived cells (1F/1F2/1H) | **Underlying workbook remains unreleased; cell-level provenance retained; not redistributed as a workbook** |
| R106/R132/R258 staged SQLite/QA lineage | Owner-controlled STAGED_NOT_RELEASED | derived cells + cross-checks | Same as above: cells retained with provenance; staged artifacts not redistributed |

## Compilation credit

**Aaron Q. Dees** — conception, schema design (grid schema freeze v1.0.0), source acquisition, ingestion pipelines, verification/cross-check program, integrity corrections, and curation of the Frequency Codex (2024–2026 program). Cite as: *Dees, A.Q. (2026). Frequency Codex: an exhaustive, source-verified dataset of material, atomic, nuclear, optical, acoustic, and field-frequency properties [Computer software/dataset]. GitHub: https://github.com/estrellametal1/frequency-codex*

## Non-commercial statement

This release is free and non-commercial: no charging, no sale, no paywall. CC BY-NC content (Popoola paper lineage) is included under its non-commercial term, which this release satisfies. CC BY-SA content (Bowserinator) carries share-alike on its derivatives. MIT sources retain their notices. U.S. Government works carry no copyright restriction.

## Fair-use note (honest framing)

This release is **license-compliant attribution-based redistribution**, not fair use. Fair use is a fallback for quoted excerpts, not the basis for a compiled database; the licenses above plus attribution plus the non-commercial stance are what make redistribution clean.