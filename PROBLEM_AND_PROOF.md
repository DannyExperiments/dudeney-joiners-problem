# The question and the lower bound

Dudeney’s October 1913 problem asks how few pieces can reshape the depicted board into a square with no loss of material. The figure supplies a centered triangular roof with a full-width base. Its area is one quarter of the square body’s. With the positions normalized as in the paper, the house is the convex hull of $(-1,0),(1,0),(1,2),(0,3),(-1,2)$. [Original p. 472](https://upload.wikimedia.org/wikisource/en/thumb/1/1c/The_Strand_Magazine_%28Volume_46%29.djvu/page490-1280px-The_Strand_Magazine_%28Volume_46%29.djvu.jpg)

The minimum is three, both for polygonal pieces and for Lebesgue-measurable pieces with reassembly up to area zero. Pieces may be disconnected and may be turned over.

1. Dudeney’s two cuts and two quarter turns prove the upper bound. The target square has side $\sqrt5$.
2. In a two-piece rearrangement one piece may be held fixed. If the other motion fixes a point, signed edge-length sums at positive distances from that point must match. Since the source lengths belong to $\mathbb Q(\sqrt2)$, each signed square count would vanish. The signed support distances of opposite square edges sum to $\sqrt5$ per pair, giving the contradiction.
3. An odd function of the outward normals forces a motion without fixed points to be a horizontal glide. The jump sizes of the folded horizontal widths force its axis onto the house base. The square has chords longer than the house’s maximum folded width there.
4. Equal disk areas recover the edge sums for measurable pieces in the fixed-point case. For drifting motions, the indicator equations telescope to a finite sum of polygon indicators, yielding polygonal representatives.

The same two reductions yield a measurable-piece lower bound for a regular pentagon with a square target. The exact hypotheses and proof are in the [manuscript](paper/manuscript.pdf).
