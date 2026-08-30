# SYNTHESIS — THE ENGINE (S039–S047): the prove-the-prize campaign, Waves 0–1, the one-fold chain, and the absorption step

**2026-08-30, S lane.** Consolidates nine rounds of the prove-the-prize campaign (plan:
`PRIZE_GRAPH.md`): S039 (wire audit) · S040 (`L_j` by Lucas) · S041 (audit integration,
four refutations) · S042 (h = 64, row parity law) · S043 (the one-fold chain — milestone
rethink) · S044 (γ-discharge) · S045 (the absorption attempt — three bands) · S046 (the
mechanism breakdown) · S047 (the engine lemma). Successor to `SYNTHESIS_THE_NORM_EQUATION`
(S035–S038). Every claim link-indexed; statuses the house scale.

---

## 1. THE HEADLINE

> ### **The open core of the prize is one lemma about one additive polynomial, and its hypotheses have no slack.** The exit theorem collapsed to one fold (`E(h)`: `fold(F) ∉ im A_{h/2}(πS)` — R670's own reading, recovered from downstream drift); the absorption step decomposed into the γ-lemma + three bands; the incidence operator revealed itself as `Ψ = e₂·id + e₁·Frob + σ₃` (Artin–Schreier type); and the irreducible engine is now: **for a set-shadow (`mult ≤ 2`), all-even on the sieve, phase-solvable (`Q′ ∈ im Ψ`), every odd-weight kernel vector `k` has `Rk ∉ im Ψ`** — equivalently, in the doubled-conductor chart, `Ψ̂(k̂) = w^H·Rk` exactly and the lifted operator's value is never `w^H` times another operator value. The lemma consumes exactly (T) and the phase — measured to fail without either (S047's isolation table) — one-more-carry as operator divisibility.

## 2. THE CHAIN AS IT NOW STANDS (six links, the open ones starred)

1. Grid + bridge `[P; Lean]` — the prize is a census of certificate values.
2. The attack `[P mod ★]`.
3. Safety(3) ⟸ `E(h)` at every conductor `[T-chain]`; `E` = the folded carry law costume;
   verified on 2716 states over four conductors incl. 2016 out-of-census at h = 64.
4. `E(h)` ⟺ (γ-lemma) ∧ (folded carry law), by `fold(γ) = γ′` `[T — S044]`; the carry law
   decomposes as `fold(Q) = Q₂′ + T₂(β) + Rβ` `[T — S045]`; the fiber structure reduces it to
   the two-point avoidance `[Q₂′+T₂(β₀)] ∉ {0, w_Z}` with `w_Z = [Rk]` forced nonzero by
   **the engine lemma*** on split fibers; remaining sub-opens: the engine lemma*, the
   γ-lemma* (L1), the pair-absorption derivation* (L2, measured 648/648), L4's first point*.
5. Unique decoding: completeness `[T]`; binding = the same `E` — one statement for the
   prize's safety half and Crystalline's binding.
6. The budget (O2) and per-prime edges (O3–O6): independent, per `PRIZE_GRAPH.md`, untouched.

## 3. WHAT WAS PROVED OR DERIVED THIS ARC

- **`L_j` derived by Lucas** (S040): `fold^j` is a ring surjection, so `L_j = im A_H(π_jS)`;
  the level-4 closed form is a 156-row profile table, all generators 2-periodic, member
  predictions exact.
- **`fold(γ) = γ′(πS)`** (S044 `[T]`, three lines + 700 members + 2462 random multisets).
- **The three-band decomposition** (S045 `[T]`): `fold(Q) = Q₂′ + T₂(β) + Rβ` via the digit
  meet rule; conjugation invariance `Δ(1⃗) ∈ im Ψ` `[P]`.
- **The operator in ring form** (S046 `[T]`): `A′ = Ψ = e₂ + e₁Frob + σ₃`; `1_H ∈ ker Ψ^T`
  on the sieve by Lucas.
- **Spine = Fix(conjugation) = the growth law's `2⁰` stratum** (S046 `[T]` + exact, 264/264).
- **The identity `Ψ̂(k̂) = w^H·Rk`** and the absorption equivalence (S047 `[T]`).
- Plus S039's Ψ-backlog discharge (with the gain-formula correction) and the Ψ = A
  identification closing the audit's defect.

## 4. THE MEASURED LAWS AWAITING DERIVATION

- **The generalized exchange law** (376/376 shadows): `γ′ ≠ 0 ⟺ ker Ψ even-only ⟺ 1⃗ ∈
  rowspace(Ψ)` — the count digit and kernel parity are dual faces.
- **The engine lemma** (§1; 3104 exhaustive off-census odd vectors + 130,160 census-side,
  zero violations at the exact hypotheses).
- **The fiber structure** (S045): ≤ 2 classes per fiber, split by top-bit parity, 0 never
  attained, split ⟺ `γ′ = 0`; pair layer absorbs 648/648.
- **The set-land wall** (S046): pair-freeness = the legality wall for kernel moves; the
  fiber parity law is set-land-only.
- The row parity law (S042): ledger-row minima always at `j ≡ 1 (mod 4)` (mechanism
  candidates: ORCH Thm 41 Newton parity; Lucas on the sieve — scope-match owed).

## 5. WHAT DIED, AND HOW (the arc's corrections ledger)

Eleven guesses killed, each by a membership or enumeration check, all owned in-round: the
kernel-window joint (circular); ruler-deep = spine and spine ⊆ bottom-exit (membership);
the 4320/Barnes–Wall prediction (2049; structural 2-power argument); mass-6 = depth-1
(disjoint); the row-realization kill(3) repair (zero kill-safe rows — the row parity law);
the doubled-cell absorption guess; the snake identification `δ = [R·]`; the δ-avoidance law
(**a basis-sampling artifact — method rule banked: enumerate kernels, never sample bases for
universal claims**); the kernel-wide parity law (set-land only); the uniform certificate
(`ρ ≡ 1`, 18/376); the trace lemma (`ρ+1⃗ ∈ rowspace`, 92/376). Counts are never
identifications; only sets are — the rule fired seven times in one day and cost nothing,
because every check was cheap and every kill narrowed the truth.

## 6. THE MECHANISM, IN THE DIRECTIVE'S VOCABULARY

Digit 0 is Pascal per node — invertible, the decode, completeness. Digit 1 is one meet per
node; the phase hands every level a solved equation (`A′β = Q′` — the member's own digits pay
its carries); the kill is the one carry past the last digit, and folding relocates the debt
without discharging it (`Ψ̂k̂ = w^H·Rk` — the debt is the deep quotient). Pair-freeness is
the set-land wall deciding which kernel moves are legal; the phase and (T) are exactly the
hypotheses under which the middle band detects every odd move. The ultrametric is the ruler
(`v(τ^d−1) = 2^{v₂(d)}` — steps are quantized), the antichain is Lucas (per-node
invertibility), the boolean ring is the ledger the meets are written in. **Safety is
conservation of digits against carries, enforced by a parity-detecting pairing between the
two kernels of one additive polynomial.**

## 7. OPEN, IN ORDER OF LEVERAGE

1. **The engine lemma** — the bottom of the flow (`Ψ → σ₃+1`, orbit arithmetic) + the tower
   step (recursion `[T]`, contraction, ruler; fence: track `mult ≤ 2` through the wall).
2. **The exchange duality** (γ-lemma's route: `γ′ ≠ 0 ⟺ 1⃗ ∈ im Ψ^T` via the adjoint).
3. **L2's derivation** (band algebra, started in-transcript) and **L4's first point**
   (`[Q₂′+T₂] ≠ 0` — against the tower).
4. The budget and per-prime edges (O2–O6) — independent lanes, unstarted this arc.

**Safety(3) is not proved; the prize is not proved. The distance is one engine lemma whose
hypotheses match the theorem's exactly, plus three derivations of measured-clean laws.**
