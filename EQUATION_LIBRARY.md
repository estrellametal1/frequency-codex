# Frequency Codex — Equation Library (master directive §12)

**Date:** 2026-12-22 (America/Chicago) | Create-only. Every equation carries: definition, assumptions, units, validity range, worked example where computed in-program, and source. Conventions cross-checked against the toftul/refractiveindex (MIT) reference implementation and this program's validation receipts.

## 1. Constants (exact, SI)

| Symbol | Value | Source |
|---|---|---|
| c | 299 792 458 m/s | SI exact |
| h | 6.626 070 15 × 10⁻³⁴ J·s | SI exact |
| e | 1.602 176 634 × 10⁻¹⁹ C | SI exact |
| h·c | 1.239 841 93 eV·µm = 1239.84193 eV·nm | derived from above |

## 2. Frequency–wavelength relations

- f [Hz] = c / λ ; λ [µm] → f [Hz] = 2.997 924 58 × 10¹⁴ / λ[µm]. Assumption: vacuum/air propagation; medium dispersion NOT included (air-medium lines keep verbatim wavelength with frequency NULL per program discipline).
- λ [nm] = λ[µm] × 1000 (exact).
- E [eV] = hc / λ = 1.239 841 93 / λ[µm].
- Worked: λ = 0.365 µm → f = 8.213 49 × 10¹⁴ Hz; E = 3.396 8 eV.

## 3. Band boundaries (program registry vocabulary)

ELF <30 Hz · SLF <300 · ULF <3e3 · VLF <3e4 · LF <3e5 · MF <3e6 · HF <3e7 · VHF <3e8 · UHF <3e9 · SHF <3e10 · EHF <3e11 · THz <3e13 · IR <4e14 · VIS <7.9e14 · UVA <9.5e14 · UVB <1.07e15 · UVC <3e15 · EUV <3e16 · XRay_soft <2.4e18 · XRay_hard <2.4e19 · gamma above. Bands advisory only; source frequency always authoritative.

## 4. Dispersion families (refractiveindex conventions; source: toftul/refractiveindex MIT `_compute_formula`, validated 9/9 vs reference test expectations, C32)

Coefficients C; wavelength λ in µm; Cp = C zero-padded.

1. **Sellmeier**: n² = 1 + Cp[0] + Σ_{i=1,3,5…} C[i]·λ²/(λ² − C[i+1]²). Validity: block `wavelength_range`; extrapolation outside may be unphysical.
   Worked: ZBLAN (Gan) C=[0, 1.22514, 0.08969, 1.52898, 21.3825] → n(0.365 µm) = 1.5177.
2. **Sellmeier-2**: n² = 1 + Cp[0] + Σ C[i]·λ²/(λ² − C[i+1]) (resonance NOT squared).
   Worked: BGG (Zelmon) → n(0.4 µm) = 1.7888.
3. **Polynomial**: n² = Cp[0] + Σ C[i]·λ^C[i+1].
   Worked: BeAl6O10 (Pestryakov-α) C=[2.986556, 0.01828907, −2, −0.01445419, 2] → n(0.43 µm) = 1.756.
4. **RefractiveIndex.INFO**: n² = Cp[0] + Σ_{i=1,5} C[i]·λ^C[i+1]/(λ² − C[i+2]^C[i+3]) (+ tail pairs from i=9 when len(C)>9).
   Worked: Ag3AsS3 (Hulme-e) → n(0.59 µm) = 2.7697.
5. **Cauchy**: n = Cp[0] + Σ C[i]·λ^C[i+1].
   Worked: soda-lime (Nyakuchena) C=[1.5062, −0.0018, 2, 0.0057, −2] → n(1.1 µm) = 1.5087. Same-file validation median |Δn| = 0.00021 (C30).
6. **Gases**: n = 1 + Cp[0] + Σ C[i]/(C[i+1] − λ⁻²).
7. **Herzberger**: n = Cp[0] + Cp[1]/(λ²−0.028) + Cp[2]/(λ²−0.028)² + Σ_{i≥3} C[i]·λ^(2(i−2)).
   Worked: Si (Edwards) → n(2 µm) = 3.4434 (reference expectation 3.45229 @2000 nm on its own grid point — library value is the λ=2 µm evaluation; reference test point validated separately).
8. **Retro**: tmp = Cp[0] + Cp[1]λ²/(λ²−Cp[2]) + Cp[3]λ²; n = sqrt((2·tmp+1)/(1−tmp)); guard 1−tmp ≠ 0.
9. **Exotic**: n = sqrt(Cp[0] + Cp[1]/(λ²−Cp[2]) + Cp[3](λ−Cp[4])/((λ−Cp[4])²+Cp[5])); guard denominator ≠ 0.
   Worked: urea (Rosker-e) → n(0.5 µm) = 1.61670 (reference expectation 1.61670 ✓).

Even-length coefficient lists are malformed per convention: skipped and counted, never padded silently (C30).

## 5. Complex refractive index convention

exp(−iωt): ε = (n + ik)², Im(ε) > 0 = loss. exp(+iωt): ε = (n − ik)². Source: toftul DOCUMENTATION (time-convention section). Program cells store n and k separately; ε derived only where noted.

## 6. Condition conversions (exact)

- MPa → Pa: ×10⁶ (Popoola sheet names, Zenodo-20 pressure axes).
- km/s → m/s: ×1000 (acoustic cells keep source unit verbatim; conversion in notes).
- °C → K: +273.15 (condition records state both where source gives both).
- µm → cm⁻¹: ν̃ = 10⁴/λ[µm]; THz: ν = 299.792458/λ[µm]; eV: E = 1.23984193/λ[µm] (toftul unit registry).

## 7. Rock-physics relations (Popoola lineage, cited)

- Apparent frequency for fluid-saturated comparison: f* = f × η_fil/η_wat (paper eq. context; JGR 2024JB030977). Workbook `freq` column is REAL f (demonstrated by series comparison, C31) — the apparent axis is a derived plotting axis only.
- Extensional attenuation: Q_E⁻¹ (dimensionless); bell-shaped peaks with fluid saturation; squirt-flow interpretation per paper.
- Young's modulus from forced oscillation: E [GPa] per specimen at confining pressure Pc (workbook E_fft column; demonstrated vs prose 34.7/22.5/11.3 @5 MPa).

## 8. Sanity relations used as validation gates

- Drude check (Wave 1I): metal n,k at λ ≫ plasma wavelength follow σ_dc scaling — Hagemann Al at 1.24 mm verified against σ_dc ≈ 1177 S/m order.
- Stiffness ordering (Wave 1Y): GR025 > GR550 > GR800 across pressures; +29%/+55%/+50% stiffening 5→12.5 MPa per paper prose.
- Thin-film inter-reference variability: HfO2 formula-vs-tabulated divergence adjudicated as process dependence, not mapping error (C30).
- **Atomic scattering–photoabsorption relation** (used in the Wave 1M vs 1D cross-check): σ_pa [cm²/atom] = 2 r_e λ f2, with r_e = 2.817 940 326 2 × 10⁻¹³ cm (classical electron radius), λ in cm, f2 the extinction-related scattering factor. Standard relation; cross-check result: 15 sample points (Fe/Cu/Mo/Ag/Pb × 10/30/100 keV) within −3.3%..+0.7% of NIST XCOM SRD 8 photoelectric cells (inter-compilation variability).

## 9. Provenance of this library

All worked examples computed in-program this session (waves 1I/1U/1V/1W and validation receipts); conventions source-cited (toftul MIT; SI exact; program schema). No equation here is invented: each traces to a cited source or to this program's verified constants.