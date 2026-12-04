# Claims and evidence

| Claim | Evidence | Scope |
| --- | --- | --- |
| Dudeney gave a three-piece upper bound | [November 1913 answer](https://upload.wikimedia.org/wikisource/en/thumb/1/1c/The_Strand_Magazine_%28Volume_46%29.djvu/page618-1280px-The_Strand_Magazine_%28Volume_46%29.djvu.jpg), manuscript §1, [replay](verification/replay.py) | The exact pictured house |
| Two straight-edged pieces are impossible | Manuscript §2 | All relative plane isometries, disconnected polygonal pieces permitted |
| Two measurable pieces are impossible | Manuscript §3, disk-area and telescoping lemmas | Lebesgue-measurable pieces, both partitions modulo null sets |
| Two measurable pieces are impossible for the regular pentagon | Manuscript §4, [Kish](https://hexagonmath.org/2611.01467v1) for the earlier polygonal bound | Square target |
| Computational checks | [Exact replay](verification/replay.py) | Rotations, two exact tilings, sample signed sums and visualization data |
| Partial Lean verification | [Lean sources and scope](formalization/README.md) | Integer vanishing from the squared coefficient equation, indicator subtraction, and finite backward telescoping |
| Historical priority | [Priority comparison](audits/README.md) | No earlier proof of the exact house bound surfaced in the bounded search |

The [manuscript](paper/manuscript.pdf) contains the proofs. The replay checks concrete cases.
