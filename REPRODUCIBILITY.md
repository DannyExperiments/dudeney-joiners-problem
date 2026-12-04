# Reproduce the checks

Run the following from the repository root with Python 3.

~~~sh
python3 -B verification/replay.py
python3 -B verification/verify_packet.py
python3 -B verification/verify_packet.py --pdf
~~~

The exact replay uses rational coordinates. It checks both quarter turns, the area and side relations, containment and disjoint interiors for each exact tiling, signed edge groups for three sample points, a pure reflection, and the explorer’s embedded coordinate data. These checks corroborate the examples. The manuscript gives the general lower-bound arguments.

The [PDF build instructions](paper/BUILD.md) cover the clean local source build. The offline explorer is tested as a single HTML file. [Visual guide](visual/README.md)

The partial Lean check reproduces the arithmetic in §2 and Lemma 2 using Lean 4.30.0. [Sources, axiom report and commands](formalization/README.md)
