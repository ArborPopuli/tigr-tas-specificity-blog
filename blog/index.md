---
layout: post
title: "A design-rule sketch for TIGR-Tas guides: what the published mismatch data say about specificity"
date: 2026-12-20
tags: [TIGR-Tas, CRISPR, off-target, guide design, notes]
---

> **Technical note — not peer reviewed, no new experimental data.**
> A design-rule explainer plus a small calculator. The mismatch classes are taken from
> the published classification (Faure et al. 2025); the arithmetic is mine.
> If you want a one-line summary: *re-encode the published mismatch classes, compute the
> Poisson baseline, write down the rules, and be explicit about what is not measured.*

## TL;DR

- **TIGR-Tas** (Faure et al., *Science* 2025) is a ~300–400 aa RNA-guided nuclease with a
  **two-spacer guide and no PAM**. The community rule for guide design is only
  "no perfect off-target; ≥2 mismatches".
- The published single-mismatch data say **only 6 of 18 target positions tolerate a
  single mismatch** (1, 2, 8, 10, 17, 18), **2 positions give a nickase** (7, 12), and the
  rest are dead. So the "≥2 mismatch" rule is safe but blunt: the risk is concentrated.
- Under the **i.i.d.-genome Poisson baseline** the expected number of *active* off-targets per guide is
  **λ = 25·G·4⁻¹⁸** → in a 3 Gb genome λ ≈ 1.09, **P(clean guide) ≈ 0.336** (0.998 in
  *E. coli*, 0.996 in yeast). PAM-free + ~1/3 clean ⇒ **~28 clean guides per 100 bp**.
  **0.336 is an i.i.d.-genome baseline / optimistic upper bound, not a measured human-genome number.**
- **Caveat that matters:** this is the i.i.d.-genome baseline (an optimistic upper bound).
  In a real GC-rich human window, duplicated 18-mers were ~3000× more frequent than the
  random model predicts — so repeats, not base composition, set the real ceiling.

## The question

TIGR-Tas uses a 36-nt tigRNA carrying **two 9-nt spacers** (spacer A and spacer B) that
pair with **opposite strands** of an 18-nt target. It needs **no PAM/TAM** and cuts with
**8-nt 3′ overhangs**; each strand is cut 3′ of the base paired to spacer base 5 (the
"C‑5 rule"). The papers say plainly that *"tigRNA design lacks well-defined
sequence-activity rules"* (Cai et al. 2026) and that only "≥2 mismatches is fine" is
available as guidance. This note is a small attempt to make that guidance quantitative.

## 1. The mismatch map (from the published data)

Eighteen positions, 1–9 = spacer A half, 10–18 = spacer B half. Single-mismatch classes:

| class | positions (1-based) | meaning |
|---|---|---|
| **tolerated** | 1, 2, 8, 10, 17, 18 | single mismatch still cleaves |
| **nickase** | 7, 12 | single mismatch → nicks only |
| **dead** | 3, 4, 5, 6, 9, 11, 13, 14, 15, 16 | single mismatch abolishes cleavage |

The seed is the 2 nt 3′ of each cut → **5–6 and 14–15**.

![TIGR-Tas single-mismatch classes](assets/fig1_tolerance_classes.png)

The classes are the **Faure et al. 2025 experimental classification**, re-used by
Macedonska et al. 2026. Three other studies independently show the same structure:

- **Guan et al. 2026** (SpTasH kinetics, 8-nt spacers): only MM2 and MM8 tolerated;
  **spacer A engages first** (biphasic 14.4 → 0.5 min⁻¹).
- **Zhou et al. 2026** (SpTasH, *NAR*): 5′-most position tolerated; position 5 → nickase.
- **Cai et al. 2026** (ParTasR in yeast): only edge positions tolerate a single mismatch;
  double-edge mismatches abolish editing.

Two fine points:

- **Near mirror-symmetry.** Tolerated on spacer A: {1, 2, 8}; on spacer B: {10, 17, 18}.
  A literal mirror of A would be {11, 17, 18} — the only difference is 10 vs 11.
  So the *equilibrium* tolerance map is nearly symmetric, even though the *kinetics*
  (Guan) are asymmetric. The asymmetry is a kinetic, not equilibrium, statement.
- **"18/18 agreement" is not a validation.** If you encode the classes and compare to
  the same classes you get 18/18 by construction. The real evidence is cross-study
  consistency (the three bullets above), not a fitted-vs-held-out test.

## 2. Expected off-targets (closed form)

For a random 18-mer in an i.i.d. genome of size G, a class occurs at rate
(count of positions)·3·4⁻¹⁸ (perfect: 4⁻¹⁸):

| class | rate | human 3 Gb | yeast 12 Mb | *E. coli* 4.6 Mb |
|---|---:|---:|---:|---:|
| perfect (0 mm) | 1·4⁻¹⁸ | 0.044 | 1.7e-4 | 6.7e-5 |
| 1 mm, tolerated (6 pos) | 18·4⁻¹⁸ | 0.786 | 0.0031 | 0.0012 |
| 1 mm, nickase (2 pos) | 6·4⁻¹⁸ | 0.262 | 0.0010 | 0.0004 |
| 1 mm, dead (10 pos) | 30·4⁻¹⁸ | 1.31 | 0.0052 | 0.0020 |
| **λ (active)** | **25·4⁻¹⁸·G** | **1.09** | **0.0044** | **0.0017** |
| **P(clean)** = e^(−λ) | | **0.336** | **0.996** | **0.998** |

![Expected off-targets by class](assets/fig2_offtarget_classes.png)

![P(clean guide) vs genome size](assets/fig3_pclean_curve.png)

## 3. Design rules (R1–R6)

1. **R1 — perfect match.** Reject any guide whose 18-mer has >1 genomic occurrence
   (E ≈ 0.044 extra sites per guide in 3 Gb, before repeats).
2. **R2 — tolerated single mismatch.** Reject a guide if a 1-mm off-target sits at a
   *tolerated* position (E ≈ 0.79 per guide in human — the dominant active class).
3. **R3 — dead positions.** A single mismatch in a *dead* position (incl. seed 5–6, 14–15)
   is predicted inactive. The field rule "≥2 mismatches" is therefore **sufficient but
   conservative**.
4. **R4 — nickase class.** A single mismatch at **7 or 12** is predicted to give a
   **nickase** (E ≈ 0.26 per guide). A nick is not a DSB, but it is a lesion; avoid
   off-targets at these positions too. This class is not separated by the "≥2 mm" rule.
5. **R5 — poly-T.** Avoid ≥4 consecutive T in the 36-nt tigRNA (Pol III terminator; the
   one empirical design criterion Cai et al. 2026 enforced).
6. **R6 — asymmetry (hypothesis).** If you can choose, put the more conserved half-site on
   spacer A: it is the first to engage (Guan 2026). Untested.

## 4. Design space

PAM-free means every position in a window is a candidate 18-mer site. With
the i.i.d.-genome baseline P(clean) = 0.336 for a 3 Gb genome (upper bound; real genomes are lower):

| target window | candidate 18-mer positions | expected clean TIGR-Tas sites |
|---|---:|---:|
| 100 bp | 83 | ~28 |
| 300 bp | 283 | ~95 |
| 1 kb | 983 | ~330 |

A Cas9 (NGG) library needs ~1/16 of positions → ~5 protospacers per 100 bp.
So PAM-free buys roughly **16× more candidate positions** (and ~28 clean ones per 100 bp
after the filter).

![Design space](assets/fig4_design_space.png)

## 5. What breaks the random-genome number: repeats

The 0.336 assumes i.i.d. bases. Spot checks on real sequences (fetched from NCBI):

| sequence | length | GC | duplicated 18-mers | random-model prediction |
|---|---:|---:|---:|---:|
| phiX174 (NC_001422.1) | 5,386 bp | 44.8% | 0 | ~0 |
| *E. coli* K-12 window | 6,648 bp | 52.0% | 0 | ~0 |
| human chr1 window | 6,000 bp | 64.7% | **45 (0.8%)** | 0.00026 |

![Repeats: observed vs random model](assets/fig5_repeat_excess.png)

In a GC-rich human window the duplicated-18-mer rate is **~3,000× the random prediction**.
A simple repeat correction, `E[perfect] ≈ G·4⁻¹⁸·(1 + (c−1)f)` (f = fraction of the genome
in c-copy 18-mer repeats), reaches 1 at about f = 0.5 with c = 50, or f = 0.2 with c = 10.
**Practical rule: any guide whose 18-mer occurs twice is already dead — uniqueness
filtering is doing the heavy lifting; the model is the optimistic bound.**

## 6. Same grammar, three scales

Every dual-spacer guide is two RNA segments (a, b) pairing opposite strands over a core
overlap c: site length = a + b − c.

| system | a | b | c | site | space 4^L |
|---|---:|---:|---:|---:|---:|
| FRIDGE (phage, 5-nt guides) | 5 | 5 | 2 | 8 bp | 6.6e4 |
| IS110 / IS621 bridge RNA | 8 | 4 | 2 | ~10 bp | 1.1e6 |
| TIGR-Tas SpTIGR | 8 | 8 | 0 | 16 bp | 4.3e9 |
| **TIGR-Tas TasR/TasH** | 9 | 9 | 0 | **18 bp** | **6.9e10** |
| Cas9 (reference) | 20 | — | — | 20 nt + PAM | 1.1e12 |

Same expected-count formula applies at every scale.

## 7. What is new here, and what is not

**Not new:** the mismatch classes (Faure 2025), the C‑5 rule, the no-PAM property,
the "≥2 mismatches" rule (Cai 2026), the off-target arithmetic (textbook).

**Possibly useful:**
- writing the class map down as a position-resolved table and computing the
  **class-resolved** expected off-target numbers (tolerated vs nickase vs dead);
- the **nickase off-target class** (7, 12) as a design concern the simple rule misses;
- the **i.i.d.-genome baseline P(clean) ≈ 0.336** (an upper bound, not a measured human value) and the 16× candidate-position comparison;
- highlighting that the **repeat excess** (3,000×) swamps the base-level model.

## 8. Reproduce

```bash
python - <<'PY'
from src.tigr_specificity import p_clean_guide, expected_offtargets
for G in (4.6e6, 1.2e7, 3e9):
    print(G, p_clean_guide(G))
print(expected_offtargets(3e9, "tolerated"))
PY
```

Files: `src/tigr_specificity.py` (model), `data/tolerance_classes.json` (the map),
`data/empirical_results.json` (spot-check numbers), `blog/assets/*.png` (figures).
Needs only numpy.

## 9. Limitations (read before citing)

- The tolerance map is a **class-level summary of published data** (Faure 2025),
  not a fitted energetic model; it inherits whatever the paper's assays could resolve.
  Studies disagree in detail (e.g. MM1 fidelity differs between Zhou 2026 and Guan 2026).
- The Poisson model assumes i.i.d. bases. It ignores **repeats, GC, chromatin,
  methylation, mismatch repair**. 0.336 is an **upper bound** on P(clean).
- The "18/18" agreement is **by construction**, not a held-out validation.
- No whole-genome scan was run here (offline sandbox); the genome-scale numbers are
  analytic + 6 kb spot checks.
- **No experimental validation.** Anyone with a TIGR-Tas assay could test the
  nickase-class prediction (mismatch at 7 or 12 → nick) and the tolerated-position list.

## References

1. Faure G, Saito M, Wilkinson ME, et al. **TIGR-Tas: a family of modular RNA-guided
   DNA-targeting systems in prokaryotes and their viruses**. *Science* 388, eadv9789 (2025).
   doi:10.1126/science.adv9789
2. Guan K, Appleby NM, Shelley G, et al. **Asymmetric DNA targeting by RNA-guided
   TIGR-Tas systems.** bioRxiv (2026). doi:10.64898/2026.08.11.744272
3. Zhou R, Zhan Y, Sun Y, et al. **Molecular basis of single-mismatch-induced
   nuclease-to-nickase conversion in TIGR–TasH**. *Nucleic Acids Research* 54(14):gkag743
   (2026). doi:10.1093/nar/gkag743
4. Cai Z, Sang Y, Xu L, et al. **Multiplex genome engineering in yeast using the
   TIGR-Tas system.** bioRxiv (2026). doi:10.64898/2026.07.30.739390
5. Macedońska Z, Pindi C, Ahsan M, Palermo G, Wieczór M. **Sequential assembly,
   hybridization, and product release in the archaeal RNA-guided DNA nuclease TasR.**
   bioRxiv (2026). doi:10.64898/2026.11.30.770296
6. Yang J, Wang T, Liu Z, et al. **Molecular basis for dual-spacer-guided target
   cleavage by the TIGR-TasH system**. *Molecular Cell* (2026).
   doi:10.1016/j.molcel.2026.02.017
7. Durrant MG, Perry NT, Pai JJ, et al. **Bridge RNAs direct programmable recombination
   of target and donor DNA.** *Nature* 630, 984–993 (2024). doi:10.1038/s41586-024-07552-4

## Cite this note

See `CITATION.cff`. If no DOI is assigned yet, cite as:
`ArborPopuli (2026). "A design-rule sketch for TIGR-Tas guides". GitHub: ArborPopuli/tigr-tas-specificity-blog, v0.1.0.`

Text and figures: CC BY 4.0. Code: MIT.
