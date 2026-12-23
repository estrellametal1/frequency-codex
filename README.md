<p align="center">
  <img src="assets/frequency-codex-banner.jpg" alt="Frequency Codex — 2,948,807 Validated Property Cells" width="100%">
</p>

# Frequency Codex

An exhaustive, source-verified dataset of material, atomic, nuclear, optical, acoustic, and field-frequency properties — organized as a periodic-table-style grid of property cells, waves of ingestion, and a governed integrity record.

**Compiled by Aaron Q. Dees** (DNAi — Deus Nexus Ai · EMP Software). Free, non-commercial, educational/research use. See [ATTRIBUTIONS.md](ATTRIBUTIONS.md) for the source-by-source license ledger and attributions.

---

## Corpus Overview

![Corpus Scale, Ingestion Waves & Material Coverage](assets/frequency-codex-waves-chart.png)

- **2,948,807 validated property cells** across **41 ingestion waves** (`Wave 1` → `Wave 2P`), **4,173 material IDs / 4,095 canonical materials**, **885 distinct measurands**, 14 domains (`~3.02 GB` uncompressed NDJSON / `~85.5 MB` compressed in [`waves/`](waves/)).
- **Domains:** optical constants (full `refractiveindex.info` tree + all nine validated dispersion families + nonlinear `n2`), atomic/nuclear (lines, weights, ground states, isotope abundances), X/γ photon cross sections (NIST XCOM), EUV/soft-X form factors (`xraydb` Chantler/FFAST), acoustic/elastic (rocks, engineering metals, granite forced-oscillation), condition axes (T/P/fluid), element properties, phase transitions, and compositions.
- **Identity layer:** material alias/crosswalk maps joining slug variants and cross-space IDs into canonical merged views.
- **Governance:** coverage matrix, equation library, schema consolidation doc, top-50 material passports, and integrity register (`C1–C46` with closures and corrections).

## Periodic Table Data Density (`118 / 118` Elements)

![118-Element Periodic Table Data Density Map](assets/frequency-codex-periodic-table.png)

## How to Query

All 41 ingestion waves are committed as compressed `.zip` NDJSON archives (one JSON cell per line) inside [`waves/`](waves/). The included zero-dependency [`streaming_query.py`](streaming_query.py) streams directly from those `.zip` archives with no manual unzipping required:

```bash
# Scan the full corpus for Vickers hardness measurements
python streaming_query.py --measurand vickers_hardness_MPa --limit 10

# Filter optical records for Silicon
python streaming_query.py --material main-Si --domain optical --limit 5

# Inspect a specific element in a specific wave
python streaming_query.py --material ELMREF-Pt --wave 1B --limit 10

# Emit matching cells as NDJSON lines
python streaming_query.py --measurand brinell --json --limit 3

# Verify total cell count across all 41 wave archives
python streaming_query.py --count-only
```

You can also point `--root` at extracted `FC_PHASE2_WAVE*/cells_*.ndjson` folders. Each cell carries `material_id`, `domain`, `measurand`, `band_id`, `freq_low_Hz` / `freq_high_Hz` / `wavelength_nm`, `condition_id`, `value` (`reported`, `reported_unit`, `usable`, `usable_unit`, `conversion_note`), `evidence` (`tier`, `source`, `sha256`), `status`, and `provenance`. A SQLite index rebuild is environment-blocked and deferred; the wave NDJSON files are the source of truth.

## Repository Layout

| Path | Description |
|---|---|
| [`waves/`](waves/) | All 41 SHA-pinned ingestion waves compressed as `.zip` NDJSON bundles |
| [`streaming_query.py`](streaming_query.py) | Portable, zero-dependency streaming query CLI (reads `waves/*.zip` directly) |
| [`PACKAGE_MANIFEST.json`](PACKAGE_MANIFEST.json) | File inventory with byte counts and SHA-256 checksums |
| [`COMPLETION_RECORD.md`](COMPLETION_RECORD.md) | Program completion record, final verified counts, and integrity closures |
| [`COVERAGE_MATRIX.md`](COVERAGE_MATRIX.md) | Domain-by-domain coverage matrix and cross-reference results |
| [`EQUATION_LIBRARY.md`](EQUATION_LIBRARY.md) | Constants, dispersion families, unit conversions, and validation relations |
| [`MATERIAL_PASSPORTS_TOP50.md`](MATERIAL_PASSPORTS_TOP50.md) | Alias-merged material passports for the 50 densest canonical materials |
| [`SCHEMA_V11_CONSOLIDATION.md`](SCHEMA_V11_CONSOLIDATION.md) | Cell schema inventory and v1.1.0 consolidation specification |
| [`ATTRIBUTIONS.md`](ATTRIBUTIONS.md) | Source-by-source license ledger, attributions, and non-commercial notice |
| [`assets/`](assets/) | Hero banner, spectrum artwork, emblem, and data-generated infographics |

## Packaging & Release

Uncompressed wave NDJSON files range up to ~937 MB (exceeding GitHub's 100 MB per-file limit). All 41 waves are packaged cleanly as compressed `.zip` archives in [`waves/`](waves/) (`~85.5 MB` total — largest single archive is ~25.8 MB), so the full dataset can be cloned or downloaded straight from the repository. A tagged **`v1.0.0`** Release captures this verified publication snapshot for permanent citation.

## Verification

Every wave carries a SHA-pinned validation receipt; cross-checks (NIST TN 2312, XCOM vs `xraydb`, NIST isotope masses, and 1,298-point `n`/`k` mapping verification with 0 mismatches) are recorded in the integrity register (`C1–C46`). Corrections are logged explicitly — never silent.

---

<p align="center">
  <img src="assets/frequency-codex-spectrum.jpg" alt="Frequency Codex — Acoustic to Gamma Spectrum" width="100%">
</p>

## License & Credit

See [ATTRIBUTIONS.md](ATTRIBUTIONS.md) for the complete source-by-source ledger. Sources span CC0 / public-domain, CC BY 4.0, CC BY-SA 4.0, MIT, U.S. Government works, NIST public access (flagged), and CC BY-NC (non-commercial — satisfied by this free, non-commercial release).

- **Compilation & curation:** Aaron Q. Dees (DNAi — Deus Nexus Ai · EMP Software)
- **Publishing entity:** EMP Software
- **Citation:** *Dees, A.Q. (2026). Frequency Codex: an exhaustive, source-verified dataset of material, atomic, nuclear, optical, acoustic, and field-frequency properties [Computer software/dataset]. GitHub: https://github.com/estrellametal1/frequency-codex*
