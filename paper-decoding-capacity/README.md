# Decoding Capacity of Smooth Domains

LaTeX source for the paper. Structure:

- `main.tex` — preamble, title, abstract, bibliography hookup (`bib.bib`, BibTeX/alpha)
- `part1/part1.tex` — the opening domain-free layer (grid semantics, certificate map,
  stratification, collapse, counting forms, census theorem)
- `bib.bib` — references

Build: `pdflatex main && bibtex main && pdflatex main && pdflatex main`.
The preamble uses `lmodern` (this machine has no metafont binary; bitmap CM
fonts fail to build on demand).

Sources of truth in the parent repository: design and audits in
`notes/PAPER_TITLES_20260819.md` and `notes/PAPER_PART1_CHAINS_20260819.md`;
the corresponding machine-checked statements live in `terminal-lean/` (not
cited in the paper for now). The smooth-domain and instantiation sections
(all challenge rates ρ ∈ {1/2, 1/4, 1/8, 1/16}) are not yet drafted.
