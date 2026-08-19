# Decoding Capacity of Smooth Domains

LaTeX source. Structure:

- `main.tex` — preamble, title, abstract, bibliography hookup (biblatex/biber, `bib.bib`)
- `part1/part1.tex` — Part I: The Capacity (the domain-free layer)
- `bib.bib` — references

Build: `pdflatex main && biber main && pdflatex main && pdflatex main`.
The preamble uses `lmodern` (this machine has no metafont binary; bitmap CM
fonts fail to build on demand).

Sources of truth in the parent repository: design and audits in
`notes/PAPER_TITLES_20260819.md` and `notes/PAPER_PART1_CHAINS_20260819.md`;
the machine-checked statements in `terminal-lean/`. Parts II (smooth domains)
and III (Reed–Solomon at the Proximity Prize parameters) are not yet drafted.
