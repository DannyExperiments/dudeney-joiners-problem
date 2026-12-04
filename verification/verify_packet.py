"""Check the frozen source tree, or just its PDF and manuscript sources."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
PAPER = {"paper/manuscript.pdf", "paper/manuscript.tex", "paper/references.bib"}


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--pdf", action="store_true", help="Check the frozen PDF and the source it was built from")
    args = cli.parse_args()
    rows = dict(line.split("  ", 1)[::-1] for line in (ROOT/"SHA256SUMS.txt").read_text().splitlines())
    names = PAPER if args.pdf else set(rows)
    if not PAPER <= set(rows):
        cli.error("The manifest must cover the PDF, TeX, and bibliography")
    for name in sorted(names):
        path = ROOT / name
        if ROOT not in path.resolve().parents or path.is_symlink():
            cli.error(f"Invalid manifest entry {name}")
        if sha256(path.read_bytes()).hexdigest() != rows[name]:
            cli.error(f"SHA-256 mismatch for {name}")
    if args.pdf:
        pdf = (ROOT/"paper/manuscript.pdf").read_bytes()
        tail = re.search(rb"startxref\s+(\d+)\s+%%EOF\s*\Z", pdf)
        offset = int(tail[1]) if tail else -1
        trailer = pdf[offset:offset+512] if 0 < offset < len(pdf) else b""
        xref_table = trailer.startswith(b"xref")
        xref_stream = re.match(rb"\d+\s+\d+\s+obj\b", trailer) and re.search(rb"/Type\s*/XRef\b", trailer)
        if not (pdf.startswith(b"%PDF-") and (xref_table or xref_stream)):
            cli.error("The committed manuscript does not have the expected PDF structure")
        print("PASS PDF artifact, TeX source, and bibliography")
    else:
        print(f"PASS {len(names)} artifact hashes")


if __name__ == "__main__":
    main()
