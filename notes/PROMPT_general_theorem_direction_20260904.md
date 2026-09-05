> **Superseded (2026-09-05).** Targets T1 and T2 below were refuted in O026 §§71–72 (Teichmüller avoidance fails at `h = 32`, the 3-adic unit law at `h = 64`), and safety(3) was then proved by a different route in §§77–79 (PR 10). Kept as the record of the direction that was handed off.

# Prompt — the general theorem direction (3-adic unit law / Teichmüller avoidance)

You are continuing a mathematical research campaign in the repository `misaakidis/proxigap` toward the safety half
("safety(3)") of the EF Proximity Prize (ePrint 2026/680). Work on the branch you are given; never force-push, never rewrite
history, pull before commit/push, run `git config core.hooksPath .githooks`. Commit only after the harness you touched passes.
Every note section you write ends with the sentence **"Safety(3) is not proved; the prize is not proved."** unless you have
actually proved it, in which case say exactly what is proved and what the harness asserts.

## Orientation (read first, in this order)
1. `SYNTHESIS_SESSION_O026_54_70_20260904.md` — the state of the art and the five closing targets. Your job is targets 1, 5 and 2.
2. `notes/PRIZE_PROOF_O026_20260902.md` §§57, 61, 65–70 — the pair equations, the prime-choice principle, the quarter-fold, the
   leaf lemma, the corner theorem, the deep branch at 3, Teichmüller avoidance. §59 for the chain, §60 for the reverse direction.
3. `SAFETY.md` §0–§1½ for the object and conventions (wrap sign, level orientation, transform direction — three documented hazards).
4. Harnesses to reuse, all in `experiments/`: `o026bh_teichmuller_avoidance.py` (the predicates and the `inP3`/`inP3sq` tests),
   `o026bf_corner_law.py` (leaf coordinates and leaf-triple terms over `ℤ[ζ₈]`), `o026be_mass6_three_adic.py`,
   `o026bc_quarter_fold.py`, `o026ba_prime_choice.py`, `o026az_reverse_direction.py` (exact arithmetic in `ℤ[x]/(x^h+1)`).
   `o026_radial_escape.py` gives `phase_shadows(h)` (censuses `h ≤ 32`) and `e3_words`. Reading rule: a later statement wins.

## The objects
Conductor `2h`, `h = 2^m ≥ 8`, `ζ = ζ_{2h}`. A pair-free ternary configuration is a set `T ⊆ ℤ/2h` with no two elements `h` apart;
its points are `ζ^t`. Phase: `e₃(T) ≡ 0 (mod 2)`. Safety(3) says `e₃(T) ≠ 0` for every such `T` with `|T| ≥ 3`.
`𝔭₃` is a prime of `ℤ[ζ]` above 3, residue field `𝔽_q`, `q = 3^{h/2}`, in which `μ_{2h}` is the whole 2-Sylow subgroup and
`ζ ↦ ζ³` is the Frobenius. Over `𝔽₃`, `x^h + 1 = (x^{h/2} + x^{h/4} − 1)(x^{h/2} − x^{h/4} − 1)`, so `f ∈ 𝔭₃` iff the quarter blocks
`Q_i` of its coefficient vector satisfy `Q₀ + Q₂ − Q₃ ≡ 0 ≡ Q₁ − Q₂ − Q₃ (mod 3)`.
The Frobenius carry at 3 of a sum of roots of unity `G = Σ x_j` is `w(G) := (G³ − σ₃G)/3 = e₁e₂ − e₃` of the summands, and
`G^q ≡ G + 3σ₃⁻¹(w(G)) (mod 9)`, so `w(G) ∈ 𝔭₃ ⟺ G^q ≡ G (mod 𝔭₃²) ⟺ G` is a Teichmüller representative.
`ℤ[ζ]` is free over `ℤ[ζ₈]` on `ζ^j`, `j < h/4`; `e₃(T) = Σ_j ζ^j C_j` with `C_j ∈ ℤ[ζ₈]` the leaf coordinates; phase ⟺ all `C_j` even.

## What is proved
- Prime-choice principle [T]: an exact zero is a phase word lying in every prime ideal, so **safety(3) follows if no phase word has
  `e₃ ∈ 𝔭₃`**. This is the theorem you are trying to prove.
- Measured, exhaustive: all 156,160 phase words at `h = 16` have `e₁, …, e₅ ∉ 𝔭₃` (24 zeros expected each); at 7, 17, 31, 97
  zeros come at the random rate. The prime 3 is special.
- Leaf lemma: pair-free subsets of `μ₈` of size 1, 2, 4 have all `e_k` units at 3; size 3 can vanish. No phase shadow has a
  quarter-orbit of size 3 (censuses `h ≤ 32`).
- Corner theorem: a leaf coordinate with a single leaf-triple term is `ι^{carry}` times a product of leaf symmetric functions,
  hence a 3-unit; the law holds on every word of mass 6 and 10.
- Deep branch (`p₂(S) = 0`, i.e. support `S = π⁻¹(S̄)`, phase iff `c(e₁(S̄)) = 0`): `e₁(S) = (1+i)G` for a quarter-lift `G` of `S̄`,
  `(1+i)^{q−1} ≡ −2 (mod 9)`, and `e₃(S) ∈ 𝔭₃ ⟺ w(G) ∈ 𝔭₃ ⟺ e₃(G) ≡ e₁(G)e₂(G) (mod 𝔭₃)`. Proved for `|S̄| ≤ 3` via
  `w = x₁x₂(x₁+x₂)` and `w = (x₁+x₂)(x₁+x₃)(x₂+x₃)`; exhaustive at `h = 16` (0 of 390,592 quarter-lifts).
- The halving law: `w(G_e + ζG_o) = w(G_e) + ζ³w(G_o) + ζG_e²G_o + ζ²G_eG_o²`; with `{1, ζ}` a basis over `𝔽₃(ζ²)`, `w(G) ∈ 𝔭₃` iff
  both `w(G_e) ≡ −ζ²G_eG_o²` and `ζ²w(G_o) ≡ −G_e²G_o`.

## Your targets, in order
**T1 — Teichmüller avoidance.** Prove: a sum `G` of `n ≥ 2` roots of unity of `μ_{2h}` with pairwise distinct residues mod `h/2`
is never Teichmüller mod `𝔭₃²` (equivalently `e₃(G) ≢ e₁(G)e₂(G) (mod 𝔭₃)`). Start from the halving law and look for an invariant of
`ρ(G) = w̄(G)/Ḡ³` or of the pair `(Ḡ, w̄(G))` along the address tree; for `n = 2`, `ρ = (c^{1/2} + c^{−1/2})^{−2}` with `c = x₁/x₂`.
Try: (i) a product formula for `w` beyond `n = 3` (it is `∏_{j<k}(x_j + x_k)` for `n = 3`; test whether `w` is a product of
`x_j + x_k` factors times a 3-unit in general — compute `w` for `n = 4, 5` symbolically in `ℤ[x_1..x_n]` and factor); (ii) the norm
`N_{𝔽_q/𝔽₉}(w̄)` or the trace to `𝔽₉`, which the quarter-fold makes computable; (iii) the Galois orbit under `⟨3⟩` (Frobenius fixes the
statement) and under `⟨5⟩`, `−1` (which swap `𝔭₃` and its conjugate).
**T2 — the general unit-leaf theorem.** Prove that for every phase word some leaf coordinate `C_j` of `e₃` over `ℤ[ζ₈]` is `2 ×`
(unit at 3). Idea: grade the leaf-triple terms of `C_j` by their 2-adic valuation (`v(e₁) = 3, v(e₂) = 2, v(e₃) = 3` for a full leaf;
`v(e₁) = 2` for an antipodal-pair leaf; `0` for a singleton) and show the minimal-valuation term is unique and a 3-unit, or that the
terms of equal valuation combine to a 3-unit. Measure first on the `h = 16` census (`o026bf_corner_law.py` has the term decomposition):
for each unit leaf, which term(s) carry the unit.
**T3 — the shallow stratum at 3.** The shallow members are a pair `{r, r+d}` of odd difference plus `(n/16)·(ℤ/16 ∖ Z)`. Their `e₁`
carries the norm-2 factor `1 + ζ^d`. Exhibit a leaf coordinate of `e₃` of the form `2 ×` (3-unit) as §67 did for the antipodal pair;
`o026as_pair_quarter_affine.py`'s `family(n)` produces the members at `h = 64`. If T3 succeeds, G1 is bypassed.

## Working rules
- Work symbolically on the smallest object first (`h = 8, 16`, one leaf, two leaves), derive closed forms, then measure only what has
  no closed form; every claim you bank gets a harness assertion and a status tag (`[P]` proved, `[M]` measured, `[finite]`, `[C]` open).
- Own every retraction in the text; do not delete refuted claims, mark them `[X]` with the correction.
- Bank progress as new sections §71, §72, … of `notes/PRIZE_PROOF_O026_20260902.md` (before `## AUDIT`, with an audit row) and one bullet
  in `THE_BOOLEAN_CHART.md` §16; if you prove any of T1–T3, also update `SAFETY.md` §7 and `SAFETY_CHAIN.md` §9 cross-lane blocks.
- Use Opus-class reasoning for derivations and Sonnet-class agents only for repository or literature scanning; reuse agents rather
  than spawning new ones.
- Never include model identifiers in repository artifacts. Do not open pull requests unless asked.
