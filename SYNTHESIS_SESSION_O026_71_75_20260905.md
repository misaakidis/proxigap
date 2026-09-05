# SYNTHESIS — O026 §§71–76 (2026-09-05): two refutations at the prime 3, one stratum proved, and an archimedean instrument

Covers `notes/PRIZE_PROOF_O026_20260902.md` §§71–76 and harnesses `experiments/o026bi…o026bm` (all pass). Companion to
`SYNTHESIS_SESSION_O026_54_70_20260904.md`, whose §4 targets 1 and 5 are **refuted here**. Reading rule of the corpus: a later
statement wins. **Safety(3) is not proved; the prize is not proved.**

## 0. In one sentence

The two conjectures that carried the 3-adic route are false — a quarter-lift *can* be Teichmüller (first at `h = 32`) and a phase
word *can* have `e₃ ∈ 𝔭₃` (first at `h = 64`) — but the same identity, read over `ℤ` instead of mod `𝔭₃`, **proves safety(3) on
the whole full-like stratum at every conductor**, and the archimedean side of the Newton eigenvector equation, previously written
off as trivial, yields safety at rung 2, a flatness bound on any exact zero, and the mass-6 floor.

## 1. The two refutations

| | §70(d) "Teichmüller avoidance" | §61(c) the 3-adic unit law (`e₃` clause) |
|---|---|---|
| statement | a quarter-lift of `n ≥ 2` points is never Teichmüller mod `𝔭₃²` | every phase word has `e₃ ∉ 𝔭₃` |
| supported by | exhaustive `h ≤ 16` (0 of 390,592) | exhaustive `h ≤ 16` (0 of 156,160) |
| **status** | **`[X]` false at `h = 32`** (§71) | **`[X]` false at `h = 64`** (§72) |
| first counterexample | `\{0,1,2,3,6,8,27,37,42,45,46,57,60\} ⊆ ℤ/64`, `n = 13` | a 62-point pair-free phase word at `h = 64`, shadow `ℤ/64 ∖ \{17,49\}` |
| why the census missed it | a quarter-lift at `h = 16` has `n ≤ 8` | the census at `h = 32` holds mass `≤ 30`; the witness has mass 62 |
| now exhaustively true to | `h = 16` (2048 counterexamples at 32, two free orbits, none phase) | `h = 32` (all 20,645,233,664 phase words) |

The moral, twice over: **an exhaustive census is evidence for a conjecture only up to the mass it can hold.** Both refutations
were invisible to the census that supported them for exactly that reason. Any successor conjecture in this corpus should be
stated together with the mass its evidence reaches.

What the refutations cost: §66(a)'s "the kill target has a unit leaf at 3" as a law; targets 1 and 5 of the §54–70 synthesis;
§71(c)'s phase-restricted repair; and **the prime-choice route at the prime 3** (`\bar{𝔭}₃` too, by `σ₋₁`), which had been the
one route to safety(3) with no strata. Safety(3) itself is untouched — both witnesses have `e₃ ≠ 0`.

## 2. What was gained

- **§73 `[P]`: safety(3) on the full-like stratum, at every conductor.** For `p₂(U) = 0`, Newton gives
  `3e₃(U) = σ₃(e₁U) + e₁(U)³/2`, and with `e₁(U) = (1+i)G` the factor cancels: `e₃(U) = 0 ⟺ σ₃(G) = G³ ⟺ w(G) = 0` **over `ℤ`**.
  But `σ₃(G) = G³` forces `G^{3^{h/2}−1} = 1`, i.e. `G` a root of unity, while a quarter-lift of `n ≥ 2` points has exactly `n`
  non-zero coordinates in the basis `\{ζ^u\}_{u<h}`. Three lines, unconditional in `h`, covering non-phase words too — for the
  stratum §§46–47 close at 2 with a born-bound computation.
- **§71(g) `[P]`: the two-leaf and three-leaf theorems.** A quarter-lift occupying at most three residue classes mod `h/4` is
  never Teichmüller, at every conductor (a finite `𝔽₉` check plus an induction through the halving criterion). At `h = 32` the
  counterexamples need `≥ 7` of the 8 leaves.
- **§76 `[P]`: a Fourier density bound.** Running §75's growth argument at both `⟨3⟩`-orbits and reading Parseval twice:
  an exact zero satisfies `(|T| − 2)² ≤ (9h/4)·δ`, where `δ` is the number of shadow points whose antipode is missing. `δ = 0`
  is §73. It proves safety(3) for 56% of the `h = 32` phase shadows and for **every mixed member of the constructible `h = 64`
  families** (3808 of 3808) — where the corpus had the born bound as `[M]`. Vacuous on the shallow stratum, so G1, G2 survive.
- **§75 `[P]`: the archimedean instrument.** `(1/h)Σ_τ|e₁|_τ² = |T|` exactly; hence `e₂(T) ≠ 0` for `|T| ≥ 2` (**safety at rung
  2**); a second proof of §73 (`2M ≥ M³` at the maximising embedding); the **flatness bound** `‖e₁‖_∞² ≤ 3|T| + 2` on any exact
  zero, which excludes 85% of configurations at `h = 64` and tightens with the conductor; and **both halves of an exact zero have
  size `≥ 3`**, which is where the mass-6 floor comes from. §60(c)'s "archimedean bounds are trivial on the `⟨3⟩`-orbit" is retired.

## 3. New machinery (all `[P]`, all reusable)

- **The `𝔽₉` leaf collapse** (§71(d)): `1 + ι^b ∈ μ₈` for odd `b`, so mod 3 a two-point leaf sums to a root of unity and
  `w(T) ≡ w(T*) + Σ_{j} ε_j ζ^{3τ_j}` with `ε_j ∈ \{ι, ι³\}` — the doubled leaves are one root of unity and one label bit each.
- **The normal form** (§71(e)): instances are `(α, κ)` with `α ∈ 𝔽_{3^{h/2}}^×` free and `κ_j ∈ \{0, ι, ι³\}` on `\mathrm{supp}(α)`;
  `w ∈ 𝔭₃` becomes a mod-3 counting statement on the 3-fold sumset of the leaf set in `ℤ/(h/4)`.
- **Two meet-in-the-middles.** Over the **lift** (§71(f)): `w(T) ∈ 𝔭₃` iff `w(T_e) = −y a_e a_o²` and `w(T_o) = −y^{−1}a_e²a_o`,
  so level `2Q` is exhaustible from level-`Q` data — this is how `h = 32` was classified. Over the **sign word** (§72(d)):
  `e₃(T) ∈ 𝔭₃` iff both brackets of the mod-3 pair equations vanish, so all `2^{|S|}` words of a shadow are decided from
  `2^{|S_e|} + 2^{|S_o|}` half-words — this is how `h ≤ 32` was exhausted (46 s) and `2.19·10^{11}` more words at `h = 64`.
- **The sieve** (§71(h), §73(d), §74(b′)): `e₃ = 0 ⟹ e₃ ∈ 𝔭₃`, so a 3-adic non-vanishing statement **cuts the candidates** for
  an integral one. At `h ≤ 32` the sieve's residue is empty, which *is* a proof of safety(3) there; on the full-like stratum the
  residue is the Teichmüller quarter-lifts, and §73 empties it at every conductor.

## 4. Where the chain stands (§74)

Safety(3) ⟸ the born bound on mixed members ⟸ deep stratum `[P]` + **G1** + **G2**, all at the prime 2 — unchanged, except that
the full-like part of the deep stratum now has a second, independent proof. The one 3-adic statement that survives is

> **every phase word with `p₂ ≠ 0` has `e₃ ∉ 𝔭₃`** — which with §73 would give safety(3) with no strata,

exhaustively true at `h ≤ 32` (all strata); at `h = 64` it passes its one direct test off the full-like stratum — all
16,777,216 sign words of the 1024 mass-14 mixed members of the pair + quarter-turn family (the **shallow stratum**) have
`e₃ ∉ 𝔭₃`, so **safety(3) holds on all of them**. Elsewhere at `h = 64` it is untested. It is a **target**, not a belief.
The decisive missing object is a **phase-shadow census at `h = 64`**: `O016`'s generator needs `2^{32}` half-words there, and
§74(d) proposes the two-level meet-in-the-middle (split each half again by parity, so `(e₁,e₂,e₃)(A)` is an explicit function of
the six symmetric functions of two `2^{16}` tables) that would build it. With that census, the born bound, `d*` and the 3-adic
conjecture all become exhaustive at `h = 64`.

## 5. Harness index (all pass)

`o026bi_teichmuller_refuted.py` (§71, ~25 s) · `o026bj_three_adic_refuted.py` (§72, ~10 min; `FAST=1` for `h ≤ 16`) ·
`o026bk_fulllike_safety.py` (§73, ~2 min) · `o026bl_archimedean.py` (§75, ~1 min) · `o026bm_fourier_density.py` (§76, ~1 min).

**Safety(3) is not proved; the prize is not proved.**
