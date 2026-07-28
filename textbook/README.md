# textbook/ — the Proxigap companion

A self-contained LaTeX textbook that teaches the mathematics behind this
repository from first principles: coding theory, information theory, finite-field
geometry, the cryptographic proximity-gap machinery, and the statistical-mechanics
metaphors (quenched/annealed, condensate/gas, crystals/monodromy) the research
notes use for the open frontier. It is a *teaching* document, distinct from the
research paper in `../tex/` (which argues a specific technical thesis for
publication); this book is the on-ramp a newcomer reads first.

## Structure

- `main.tex` — preamble, front matter, `\input`s every chapter in reading order.
- `macros.tex` — notation (independent of `../tex/macros.tex`, which carries the
  research paper's exponential-sum notation for the $w=2$ monodromy computation;
  this book uses more classical coding-theory notation, introduced in prose).
- `refs.bib` — bibliography (biblatex format; overlaps `../tex/refs.bib` on the
  shared entries, adds classical textbook references it needs and the paper
  does not: Shannon, Reed–Solomon, Singleton, Johnson, list-decoding history,
  solid-state physics, spin-glass theory).
- `chapters/` — one file per chapter, numbered by reading order; five parts:
  1. **Coding theory foundations** (01–05): codes, Reed–Solomon, list decoding,
     the Johnson bound, derived from scratch.
  2. **Information theory** (06–07): entropy, list-decoding capacity, the bracket
     that brackets the open problem.
  3. **Geometry over finite fields** (08–09): characters, roots of unity, smooth
     domains, the folding map, lines.
  4. **Proximity gaps and protocols** (10–12): the 680 definitions (CA/MCA),
     how this feeds FRI/STIR/WHIR-style protocols, the Lean certification method.
  5. **Physics on the frontier** (13–16): quenched/annealed, condensate/gas,
     crystals/monodromy, and an honestly-hedged tour of the open state of the art.
- `appendices/` — `A-glossary.tex` (680 terminology map, mirrors `../map_680.md`),
  `B-lean-library.tex` (guide to `../Proxigap/*.lean`).

Every claim resting on this repository's own research (as opposed to
classical, decades-old theorems) is tagged `\status{proved}` /
`\status{measured}` / `\status{conjectured}` / `\status{audited}` (same
convention as `../tex/`, see `../notes/CANON.md`), so a reader can tell a
textbook derivation from a repository finding from an open question at a
glance. Parts I and III are entirely ordinary, untagged classical
mathematics; Part II tags the one place (the "reserve" and the KKH
necessity result, \S7.5) where it leans on the repository's own framing and
an external published result rather than a self-contained derivation; Parts
IV and V are tagged throughout.

## Build

```sh
./build.sh              # build main.pdf
./build.sh clean        # remove generated files, keep main.pdf
./build.sh distclean    # remove generated files and main.pdf
```

Runs `pdflatex main && biber main && pdflatex main && pdflatex main` — two
passes after `biber` settle cross-references and the bibliography together.

**This textbook was authored in a sandbox with no TeX installation at all**
(no `pdflatex`, `biber`, or `kpsewhich` on `PATH`) — it could not be
compiled or proof-built while being written. It was written by hand to the
same conventions `../tex/main.tex` already builds under successfully
elsewhere (see `../tex/README.md`), plus one addition: **this book uses
`tikz`** for its figures (roots-of-unity diagrams, the folding map, the
Johnson/capacity bracket, protocol pipelines, condensate/gas cartoons),
which `../tex/` does not use. `tikz` ships in the `texlive-pictures`
collection, which a very minimal TeX Live profile (the kind missing
`amsthm`/`mathtools`/`cleveref`, as `../tex/README.md` documents) may also
lack. If `./build.sh` fails on a missing `tikz.sty`:

```sh
sudo dnf install texlive-pgf texlive-pictures   # or your distro's equivalent
```

**Before trusting any page number, theorem number, or figure placement**,
build it once and skim the PDF — a hand-authored, never-compiled LaTeX
document of this length (18 chapter/appendix files) is likely to have at
least one typo (an unbalanced brace, a stray `\label`, a `tabular` column
mismatch) that only a real compiler will surface. Fix forward from the
first error `pdflatex` reports; do not skip chapters to work around one.

## Relationship to the research material

This book is deliberately conservative about the open frontier: Parts I–III
are settled classical mathematics (Reed–Solomon codes were introduced in
1960; the Johnson bound in 1962; Shannon's capacity theory in 1948) and are
stated as ordinary theorems. Part IV states the 680 definitions and results
exactly as `../map_680.md` and `../README.md` record them, with the same
proved/open status. Part V is explicitly a *reading* of the research notes
under `../notes/` — condensate counts, monodromy computations, and the
quenched/annealed framing are presented as the live, unresolved research
program they are, not as settled theory. Where this book's Part V summarizes
a specific note, it says which one, so a reader who wants the full technical
detail (and the caveats a textbook necessarily compresses away) knows where
to go next — start with `../STATE.md` and `../cover_note.md`.
