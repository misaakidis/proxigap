# Decoding Capacity of Smooth Domains

LaTeX source for the paper. Structure:

- `main.tex` — preamble, title, abstract, bibliography hookup (`bib.bib`, BibTeX/alpha)
- `part1/part1.tex` — the opening domain-free layer (grid semantics, certificate map,
  stratification, collapse, counting forms, census theorem)
- `part2/part2.tex` — the smooth-domain layer (2-adic filtration, torsion orbits and
  equidistribution, ternary-generic fields, subset-sum counting forms, binomial lines
  and the ladder, reflection and peeling families, smooth-domain census theorem with
  the capacity upper bounds)
- `bib.bib` — references

Build: `pdflatex main && bibtex main && pdflatex main && pdflatex main`.
The preamble uses `lmodern` (this machine has no metafont binary; bitmap CM
fonts fail to build on demand).

Sources of truth in the parent repository: design and audits in
`notes/PAPER_TITLES_20260819.md` and `notes/PAPER_PART1_CHAINS_20260819.md`;
the corresponding machine-checked statements live in `terminal-lean/` (not
cited in the paper for now). The instantiation sections
(evaluating the ladder at the challenge parameters, all rates) are not yet drafted.
