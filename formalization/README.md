# Partial Lean formalization

Two parts of the manuscript’s arithmetic compile in Lean 4.30.0 with its bundled libraries.

| Theorem | Step checked |
| --- | --- |
| `Joiners.signedSquareCountZero` | §2. The integer equation $5k^2=4a^2+2b^2$ forces the signed square-edge count $k$ to vanish. The proof checks the residues modulo 5 and then descends on $\lvert k\rvert$. |
| `Joiners.indicator_difference` | Lemma 2. Subtracting the source and target partition identities gives the difference of the two moving-piece indicators. |
| `Joiners.backward_telescoping` | Lemma 2. The sum along the backward orbit from \(0\) through \(N\), with terminal value zero at \(N+1\), gives the initial indicator with the sign in the paper. |

The manuscript supplies the reduction from the radical equality, the geometric invariance, the uniform cutoff, and the measure-theoretic steps. The main three-piece minimum and the regular-pentagon theorem are proved in the paper. [Lean sources](lean/) · [Axiom report](lean/AXIOMS.txt) · [Manuscript](../paper/manuscript.pdf)

With Lean 4.30.0 already installed, run from the repository root:

~~~sh
lean --version
(cd formalization/lean && lean Arithmetic.lean && lean Joiners.lean)
~~~

The printed axiom dependencies are the Lean standard axioms `propext`, `Quot.sound`, and, for the integer descent, `Classical.choice`. Both sources compile with fresh output paths and use the bundled libraries.
