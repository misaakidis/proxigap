# LEAN HANDOFF — formalization targets from CHAIN.md, in priority order

**2026-08-20.** Prompt for a parallel Lean agent. The agent inventories the existing Lean itself;
this file says what is *mathematically frozen* and worth formalizing, what is not, and the traps.

---

## Mission

Formalize the stable spine of `CHAIN.md` (repo root — **the source of truth**; read it fully
first). Supporting sources, in trust order: `notes/PRIZE_PROOF_ROUND431_20260820.md` (derivations
for B27–B37), `LANDING_DIGITAL.md`, `LANDING.md` §2 (definitions, faithful to [ABF26]),
`paper-decoding-capacity/part1/part1.tex` (the domain-free layer in paper form). **Do not** import
claims from any other note without checking against CHAIN.md — the repo carries many superseded
files; CHAIN's reading rule ("a later statement always wins") governs, and
`notes/SYSTEMATIZATION_410_430.md` §3 lists what may never be quoted forward.

## Step 0 — inventory (do this before proving anything)

Explore `terminal-lean/`, `Proxigap/`, `Proxigap.lean`, `lakefile.toml`, `lean-toolchain`. Earlier
sessions machine-checked at least: the pigeonhole collapse (A13), grid antitonicity
(`exceeds_listSizeAt_of_le`, `exceeds_mcaBadCount_of_le`-style lemmas), and the T1 list attack.
Produce a status map **CHAIN item id → formalized / stated / absent**, write it to
`terminal-lean/STATUS.md`, commit it before starting new work.

## Ready targets (all `[P]`, stable, elementary), in priority order

1. **Part A core (A1–A8, A10–A14).** Grid dictionary, step functions, capacity-is-an-integer,
   monotonicity + one-rung, existence (`ε_mca(𝒞,0) = 1/|𝔽|`), span, subtraction (A6), certificate
   map as a partial function (A7), rank stratification (A10), collapse (A13). Much may exist —
   the inventory decides. Any linear code; no domain structure.
2. **A9, the locator dictionary.** RS over any domain `𝒟`, `Z_𝒟 = V_S·V_T`:
   `R_S(f)` = top `a` coefficients of `V_T·f̂ mod Z_𝒟`. Pure polynomial algebra; proof is three
   lines in CHAIN.
3. **B6, the binomial-line formula.** Witness ⟺ `e_j(T) = ⋯ = e_{j+a−2}(T) = 0`,
   `cert = (−1)^{j+a}e_{j+a−1}(T)`; follows from A9 by computing the convolution at monomials.
   (Already verified computationally at 7 parameter settings; the Lean proof is the symbolic
   version of that check.)
4. **B33, the move expansion.** Exact identity in any commutative ring:
   `∏_c((1+a_cz) − 2δ_ca_cz)` expanded over subsets gives
   `e_j(T^δ) = Σ_W (−2)^{|W|}(∏_W a_c)·e_{j−|W|}(T̂∖W)`. Formalize as the master identity; the
   mod-`2^r` blocks are corollaries. High value: everything digital sits on it.
5. **B25 balance identity** `Σ_{a∈T} a·e_{j−1}(T∖a) = j·e_j(T)` **and B35** (universal kernel,
   mod 2 in `𝔽₂[x]/(x^h+1)`).
6. **B34, the generator formula** mod 2: `Φ_C(α) = α·e_{j−1}(T̂∖α)`; the telescoping proof via
   `Ē = (1+αz)F`, `Ē_s = F_s + αF_{s−1}`.
7. **B10, the digital theorem.** Route: the ring hom `ℤ[x]/(x^h+1) → 𝔽₂`, `x ↦ 1` (exists since
   `Φ_n(1) = 2`); it sends `e_j(T) ↦ C(m,j)`; then Lucas (in Mathlib —
   `Mathlib/Combinatorics/Choose/Lucas` or nearby; verify the name) gives: `bits(j) ⊆ bits(m)` ⟹
   `ℱ_j = ∅`. Avoid formalizing valuations of `ℤ[ζ]` — the hom is enough.
8. **B27/B28, shell rigidity + tie telescoping.** Needs cyclotomic irreducibility over `ℚ`
   (Mathlib: `Polynomial.cyclotomic.irreducible`) and Newton's identities
   (`Mathlib/RingTheory/MvPolynomial/NewtonIdentities`).
9. **C6 instance arithmetic.** Exact `Nat` inequalities, e.g. `Nat.choose 256 129 > 256·2^128`
   and `Nat.choose 256 130 < 2^255`, `Nat.choose 128 63 < 2^127` — `norm_num`/`decide`-grade.
10. **B15/B16.** Antipodal family: `t=0 ⟺` all odd `e_j` vanish (char ≠ 2), count `C(h, m/2)`;
    the complementation `C(h, s/2) = C(h, m/2)` from `s/2 + m/2 = h`.

## Not targets

Anything tagged `[O]` or `[M]`: K1–K5, C7's budget (has a measured input), B21 (Newton valley —
hard, low current value), B23's measured law, C9–C13 beyond the pure integer inequalities above.

## Traps (each has bitten this repo)

- **Conventions.** `k`/dimension/degree differ across the papers — see LANDING.md §12. CHAIN uses
  the **T-form** (error support, `|T| = m`); `part2/part2.tex`'s `thm:realization` is the S-form
  of a *different* line family — do not mix them.
- **B9 is signless**: `e_j(T) = Σ_ν C(m−ν, j−ν)h_ν` with `φ_c = x^c − 1`. The `(−1)^ν` in
  `notes/CHAIN_PARAMETRIC.md` II.2 is **wrong** (banner at its head).
- **Scope tags.** `[P₀]` = characteristic zero only; do not state such items over `𝔽_p`.
- **Reserved symbols** (CHAIN Part 0): `t` = carry grade, `τ` = rate exponent, `a` = rung,
  `s = κ + a`, `m = n − s`, `h = n/2`.
- `ε_mca` is [ABF26] Def 4.3 in loss-free form — take the definition from `part1/part1.tex`
  verbatim.

## Environment and etiquette

- Builds can OOM (~15 GB RAM box): use **targeted imports**, never `import Mathlib`; keep files
  small. `lake` comes via elan on PATH. Other sessions may share this worktree: commit only Lean
  directories + `terminal-lean/STATUS.md`, never rewrite history, rebase carefully.
- Work statements-first: skeleton every target as `theorem`/`sorry` with a docstring citing its
  CHAIN id, then prove in priority order — a complete stated spine with partial proofs beats
  three finished lemmas and no map.
- Commit style: `LEAN: <what> -- CHAIN <ids>`; body says proved vs stated vs blocked and why.
- Final report: per-item status (proved / stated / blocked+reason), Mathlib gaps found, and any
  place the paper statement was ambiguous when formalized — those ambiguities are findings for
  CHAIN, report them, do not edit CHAIN.md or the notes yourself.
