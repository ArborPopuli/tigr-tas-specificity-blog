# tigr-tas-specificity-blog

A technical note (blog post) + a small calculator:

**"A design-rule sketch for TIGR-Tas guides: what the published mismatch data say about specificity"**

> Technical note — not peer reviewed, no new experimental data.
> Mismatch classes are from Faure et al. 2025 (Science); arithmetic is mine.

**Code: MIT; text & figures: CC BY 4.0.**

## Read

- `blog/index.md` — the post (with figures in `blog/assets/`).

## Files

```
blog/index.md                    the post
blog/assets/fig1..fig5.png       five figures
src/tigr_specificity.py          calculator: class map, expected off-targets, P(clean)
data/tolerance_classes.json      the 18-position mismatch class map
data/empirical_results.json      real-sequence spot checks (phiX, E. coli, human)
CITATION.cff                     citation metadata
LICENSE-CC-BY-4.0.txt            text + figures
LICENSE-MIT.txt                  code
requirements.txt                 numpy
AGENT_PROMPT.md                  instructions for an agent continuing this work
```

## Run

```bash
pip install -r requirements.txt
python src/tigr_specificity.py
```

Expected output (excerpt):

```
tolerated: (1, 2, 8, 10, 17, 18)
nickase  : (7, 12)
dead     : (3, 4, 5, 6, 9, 11, 13, 14, 15, 16)

human: G=3.00e+09  lambda=1.09  P(clean)=0.336
   E[perfect  ] = 0.04366
   E[tolerated] = 0.7858
   E[nickase  ] = 0.2619
   E[dead     ] = 1.309
```

## Key numbers (i.i.d.-genome baseline — an upper bound)

| genome | λ (active) | P(clean guide) |
|---|---:|---:|
| E. coli 4.6 Mb | 0.0017 | 0.998 |
| yeast 12 Mb | 0.0044 | 0.996 |
| human 3 Gb | 1.09 | **0.336** |

Repeat caveat: in a 6 kb GC-rich human window, duplicated 18-mers were ~3,000×
more frequent than the random model predicts — filter on uniqueness first.

## Publish as a GitHub Pages blog

This repo is configured for GitHub Pages with `theme: minima`; set **Settings → Pages →
Build and deployment → Source = main / (root)**. The post is `blog/index.md`
(with figures in `blog/assets/`), and `blog/index.html` provides the Jekyll wrapper.

## DOI / citation

A Zenodo archive DOI, when assigned, will be recorded here and in `CITATION.cff`.
Until then, cite v0.1.0 via the repository URL (see `CITATION.cff`).
