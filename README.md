# Three pieces are necessary in Dudeney’s Joiner’s Problem

[![Evidence verification](https://github.com/DannyExperiments/dudeney-joiners-problem/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/dudeney-joiners-problem/actions/workflows/verify.yml)
[![PDF and source checks](https://github.com/DannyExperiments/dudeney-joiners-problem/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/dudeney-joiners-problem/actions/workflows/pdf.yml)
[![Exact geometry replay](https://github.com/DannyExperiments/dudeney-joiners-problem/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/dudeney-joiners-problem/actions/workflows/replay.yml)
[![Partial Lean check](https://github.com/DannyExperiments/dudeney-joiners-problem/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/dudeney-joiners-problem/actions/workflows/lean.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24831125.svg)](https://doi.org/10.5281/zenodo.24831125)

**Answer.** Dudeney’s 1913 house requires exactly **three pieces** to form a square. The lower bound allows reflections and disconnected pieces. It also holds for arbitrary Lebesgue-measurable pieces when partitions are taken up to sets of area zero.

[Paper (PDF)](paper/manuscript.pdf) · [TeX source](paper/manuscript.tex) · [Problem and proof sketch](PROBLEM_AND_PROOF.md) · [Offline explorer](visual/guide.html) · [Reproduce](REPRODUCIBILITY.md) · [Citation](CITATION.cff) · [Licenses](LICENSE_STATUS.md)

![The two triangles rotate about the lower right corner and roof apex to form a square with the fixed central piece.](visual/preview.gif)

## The construction

Give the square body side 2 and place its lower edge between $U=(-1,0)$ and $V=(1,0)$. The roof apex is $R=(0,3)$. Cut from the midpoint $A=(-1,1)$ to $V$ and $R$. Rotate the lower triangle clockwise about $V$ and the roof triangle counterclockwise about $R$, by $90^\circ$ each. The other piece stays fixed. In the resulting square the two side vectors from $A$ are $(2,-1)$ and $(1,2)$, both of length $\sqrt5$ and with dot product zero. [Dudeney’s question](https://upload.wikimedia.org/wikisource/en/thumb/1/1c/The_Strand_Magazine_%28Volume_46%29.djvu/page490-1280px-The_Strand_Magazine_%28Volume_46%29.djvu.jpg) · [Dudeney’s answer](https://upload.wikimedia.org/wikisource/en/thumb/1/1c/The_Strand_Magazine_%28Volume_46%29.djvu/page618-1280px-The_Strand_Magazine_%28Volume_46%29.djvu.jpg)

## Why two pieces cannot work

Keep the first piece fixed by normalizing both placements. If the relative motion fixes a point, group the boundary lengths by their unsigned distance from that point and give each length its outward sign. Internal straight edges cancel. The square contributes multiples of $\sqrt5$ and the house contributes integer combinations of $2$ and $\sqrt2$. Equality would force the square’s signed edge count to vanish at every positive distance, which is impossible. Translations and glides are handled by a signed normal sum and a comparison of folded horizontal widths.

For measurable pieces, equal disk areas recover the signed edge sums in the fixed-point case. With a nonzero translation or glide, finite telescoping gives polygonal representatives. The paper also rules out two measurable pieces for the separate regular-pentagon-to-square problem. Kish already established that pentagon lower bound for polygonal pieces with any rectangular target. [Kish’s preprint](https://hexagonmath.org/2611.01467v1)

## Verification

The proof is analytic. The exact replay checks the coordinates and example boundary sums. Lean checks the integer vanishing step in the fixed-point argument and the finite backward-orbit identity in Lemma 2. Historical priority remains provisional, and specialist review is pending. [Partial Lean formalization](formalization/README.md) · [Audit and priority notes](audits/README.md) · [What each check covers](CLAIMS_EVIDENCE_MATRIX.md)

Download the single-file explorer from GitHub using **Download raw file**, then open it in a browser. The construction can be paused or scrubbed, and the obstruction view lets you move the glide axis.

## Cite this work

DannyExperiments (2026), *Three pieces are necessary in Dudeney’s Joiner’s Problem*, v1.0.0. [Version DOI](https://doi.org/10.5281/zenodo.24831125) · [All versions](https://doi.org/10.5281/zenodo.24831124) · [GitHub release](https://github.com/DannyExperiments/dudeney-joiners-problem/releases/tag/v1.0.0)
