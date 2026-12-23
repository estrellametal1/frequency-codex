# Frequency Codex

An exhaustive, source-verified dataset of material, atomic, nuclear, optical, acoustic, and field-frequency properties — organized as a periodic-table-style grid of property cells, waves of ingestion, and a governed integrity record.

**Compiled by Aaron Q. Dees** (Decoding the System / Deus OS research program). Free, non-commercial, educational/research use. See `FC_RELEASE_ATTRIBUTIONS_20261223.md` for the source-by-source license ledger and attributions.

## What's inside

- **2,948,807 validated property cells** across **41 ingestion waves**, **4,173 material ids / 4,095 canonical materials**, **885 measurands**, 14 domains.
- Domains: optical constants (full refractiveindex.info tree + all nine validated dispersion families + n2), atomic/nuclear (lines, weights, ground states, isotope abundances), X/γ cross sections (XCOM), EUV/soft-X (xraydb Chantler/FFAST), acoustic/elastic (rocks, engineering metals, granite forced-oscillation), condition axes (T/P/fluid), element properties, phase transitions, compositions.
- Identity layer: material alias/crosswalk maps joining slug variants and cross-space ids; canonical merged views.
- Governance: coverage matrix, equation library, schema consolidation doc, material passports, integrity register (C1–C46 with closures and corrections).

## How to query

Wave files are NDJSON (one cell per line). A streaming query fallback (`streaming_query.py`, predicate evaluation over all wave files) is verified; a SQLite index rebuild is environment-blocked and deferred. Each cell carries: material_id, domain, measurand, band, freq/wavelength, condition_id, value (reported + usable + units + conversion note), evidence (tier, source, sha256), status, provenance.

## Repository size strategy (GitHub)

Wave NDJSON files range up to ~260 MB (single-file GitHub limit is 100 MB). Packaging options, decided at release time: (a) split each oversized wave file into <100 MB parts with a manifest of part SHAs; (b) publish zipped wave bundles as GitHub Releases (up to 2 GB per asset); (c) Git LFS for wave files. Recommended: (b) Releases for bulk waves + repo holds governance docs, licenses, queries, and small waves.

## Verification

Every wave carries a SHA-pinned validation receipt; cross-checks (NIST TN 2312, XCOM vs xraydb, NIST isotope masses, nk-mapping verification) are recorded in the integrity register. Corrections are recorded, never silent.

## License & credit

See `FC_RELEASE_ATTRIBUTIONS_20261223.md`. Sources: CC0/public-domain, CC BY 4.0, CC BY-SA 4.0, MIT, U.S. Government works, NIST public access (flagged), CC BY-NC (non-commercial — satisfied by this release). Compilation credit: Aaron Q. Dees.