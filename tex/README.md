# tex/ — paper build

Working title: *Arithmetic Self-Averaging and Proximity Gaps for Reed–Solomon Codes
over Smooth Domains*. Vocabulary/style contract: `../notes/CANON.md` §5 (one coined term
only — "arithmetic self-averaging"; academic plain style). Content sources are cited
in-line as `\todo{}` blocks pointing at specific files under `../notes/`.

## Structure

- `main.tex` — preamble, document skeleton (`\input`s everything below in order).
- `macros.tex` — canonical notation, mirrors `../notes/CANON.md` §3. Edit both together.
- `refs.bib` — bibliography (biblatex format).
- `sections/` — one file per section, numbered by intended order:
  - `00`–`01`: abstract, introduction.
  - `10`–`13`: **Part I**, arithmetic self-averaging (the system and its exact
    decomposition; where structure ends; the averaged picture; the conjecture).
  - `20`–`23`: **Part II**, proximity gaps for Reed–Solomon codes (list = fiber count;
    the capacity landscape; the unconditional dense-zone theorem; consequences for
    proof-system design).
  - `30`: discussion.
  - `90`: appendix (Lean-verified statements).

`\status{proved}` / `\status{measured}` / `\status{conjectured}` /
`\status{outlined}` / `\status{conditional}` tags every claim, matching
the corpus-wide convention. `\todo{...}` marks drafting placeholders and renders in red —
nothing ships silently un-drafted.

## Build

```
./build.sh              # build main.pdf
./build.sh clean        # remove generated files, keep main.pdf
./build.sh distclean    # remove generated files and main.pdf
```

`build.sh` runs the sequence below directly; run it by hand if you need to see or debug an
individual pass:

```
pdflatex main && biber main && pdflatex main && pdflatex main
```

Two passes of `pdflatex` after `biber` are needed to settle cross-references and the
bibliography simultaneously; a single extra pass sometimes suffices but two is safe.

## Environment quirks (read before "fixing" the preamble)

This machine's TeX Live install is minimal and **must not** be modified with `tlmgr`
(`tlmgr install` on a distro-managed TeX Live warns that it "will likely destroy the
[OS] TeX Live install" — heed that; use the OS package manager instead, with explicit
consent, if these are ever wanted):

- **No `amsthm`, `mathtools`, or `cleveref`.** `main.tex` defines theorem environments
  with plain kernel `\newtheorem` (no `\theoremstyle` distinctions) and a hand-rolled
  `proof` environment; `macros.tex` shims `\cref`/`\Cref`/`\crefrange` as plain `\ref`
  wrappers. The shimmed `\cref` does **not** print the environment name the way real
  cleveref does — write "Theorem~\cref{thm:foo}" explicitly, not just "\cref{thm:foo}".
  Installing `texlive-amsthm texlive-mathtools texlive-cleveref` (or the OS's collection
  package covering them) would let you delete these shims and use the real packages.
- **No `bibtex` binary at all** (only `biber`), so the bibliography uses **biblatex**,
  not natbib+bibtex — `\addbibresource`/`\printbibliography`, not
  `\bibliography`/`\bibliographystyle`. Plain `\cite{key}` still works.
- **No `mf` (Metafont) binary**, so any font needing on-the-fly bitmap generation
  (e.g. TS1-encoded Computer Modern, `tcrm*`) fails with "Metric (TFM) file not found."
  `lmodern` is loaded in the preamble specifically to avoid this — it ships outline
  (Type 1) fonts for every encoding CM would otherwise need Metafont to build. Don't
  remove it without checking a from-scratch build still succeeds.
