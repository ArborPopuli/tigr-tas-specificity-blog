# Agent brief — publish the TIGR-Tas specificity note

You are given one folder: `tigr-tas-specificity-blog/`.

It contains a **technical note (blog post)** about guide specificity for TIGR-Tas
(a dual-spacer, PAM-free RNA-guided nuclease), a small Python calculator, five figures,
two data files, and citation/licence files.

Your job: verify it, polish it, and publish it as a GitHub Pages blog post / repo —
**without overclaiming**.

---

## What the note claims (keep this framing)

- It is a **technical note — not peer reviewed, no new experimental data**.
- The mismatch classes (18-position map) are **from Faure et al. 2025 (Science)**,
  re-used by Macedonska et al. 2026; cross-checked against Guan 2026, Zhou 2026, Cai 2026.
- The arithmetic is a **closed-form Poisson model for an i.i.d. (random) genome**.
- **0.336** = P(a random 18-mer has no active off-target in a 3 Gb genome) —
  an **upper bound**: repeats make the real number lower (the note says so).

## Non-negotiable editing rules

1. Keep the "Technical note — not peer reviewed; no new experimental data" banner.
2. Do **not** call the 18/18 position agreement a validation. Say
   "cross-study consistency" (the map encodes the same classes — it is by construction).
3. Never present 0.336 as a measured human-genome number — always "i.i.d.-genome baseline".
4. Do not add new biological claims, new numbers, or new citations without checking them.
5. Do not edit `data/*.json` or `src/*.py` values by hand; if a number disagrees with the
   text, fix the text (or report it).

## Steps

1. **Verify the numbers.** Run:
   ```bash
   pip install -r requirements.txt
   python src/tigr_specificity.py
   ```
   Check the printed values against the tables in `blog/index.md`
   (0.044 / 0.786 / 0.262 / 1.31; λ 1.09; P 0.336; E. coli 0.998; yeast 0.996).
   Fix the text if anything differs; report the diff.

2. **Check the figures.** All 5 are in `blog/assets/` and are linked with relative paths
   (`assets/fig1_...png`). Confirm they exist and render in your Markdown preview.

3. **Fact-check the citation details against the source pages.**
   - Faure et al., Science 388, eadv9789 (2025) — doi:10.1126/science.adv9789
   - Guan et al., bioRxiv 2026 — doi:10.64898/2026.08.11.744272
   - Zhou et al., NAR 54(14):gkag743 (2026) — doi:10.1093/nar/gkag743
   - Cai et al., bioRxiv 2026 — doi:10.64898/2026.07.30.739390
   - Macedonska et al., bioRxiv 2026 — doi:10.64898/2026.11.30.770296
   - Yang et al., Mol Cell 2026 — doi:10.1016/j.molcel.2026.02.017
   - Durrant et al., Nature 630:984–993 (2024) — doi:10.1038/s41586-024-07552-4

4. **Fill the placeholders.**
   - `CITATION.cff`: replace `TO-BE-FILLED` (authors, repository-code).
   - Licences: keep CC BY 4.0 (text/figures) and MIT (code); add your name/year if wanted.

5. **Make it a GitHub Pages post (optional but quick):**
   add `_config.yml` at the repo root with `theme: minima` and set Pages source to
   `blog/` (or copy `blog/` to `docs/`); or just publish `blog/index.md` as a README.

6. **Create the repo and publish.**
   ```bash
   cd tigr-tas-specificity-blog && git init && git add . && git commit -m "TIGR-Tas specificity note v0.1"
   git tag v0.1.0 && git push origin main --tags
   ```
   Make a GitHub **release** from the tag; (optional) archive on Zenodo → put the DOI
   into `CITATION.cff` and the README.

7. **Report back** a short changelog: numbers checked, files edited, DOI/URL, and any
   remaining caveat.

## Do NOT

- Do not add a "validated" claim, a "new finding" claim, or an experimental claim.
- Do not rewrite the tolerance map from memory.
- Do not delete the Limitations section.
