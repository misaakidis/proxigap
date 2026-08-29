# THE PRIZE — ROUND 655 (2026-08-28): **A CORRECTION TO R654 (wrong ring)**, then the payoff — the HALF-CLIQUE mechanism (every collision contains a subgroup coset, whose sum is one ANF monomial `w^{h−2^i}`), and the MOD-4 KILL IN CLOSED FORM as a single `𝔽₂`-linear operator, killing 4/40/656 at `h = 8/16/32`

**Script:** `experiments/r655_kill.py` (assert-driven, 4 s, all sections pass). Corrects and then
extends R654. The mechanism question of this arc — *what would cause a collision when merging
children* — now has a combinatorial answer as well as an operator one, and they are the same answer.

---

## 0. THE CORRECTION — R654 measured the wrong ring `[owned]`

The prize's configuration at conductor `2h` is a **ternary vector of length `h`** in
`ℤ[ζ_{2h}] = ℤ[x]/(x^h+1)`. Pair-freeness is **spent** identifying that signed configuration with
its support: the support is an **arbitrary** `S ⊆ ℤ/h`, and pair-freeness is *not* an additional
hypothesis downstream. Mod 2 the signs vanish, so the Boolean phase is

> ### `S ⊆ ℤ/h` **arbitrary**, `e₃(S) = 0` in `R_h = 𝔽₂[x]/(x^h−1)`.

Banked counts **4 / 40 / 656** at `h = 8 / 16 / 32` (R584; R590 §1; R650/R651's "40"; SYNTHESIS
§IV's 656) — all three reproduced below. R654 §11 instead imposed pair-freeness *again*, inside
`R_n` rather than the faithful component, and so measured an emptier object. Retracted:

- **R654 §11** ("zero rung-3 collisions over all pair-free configurations at conductor 32") — wrong
  ring; the true conductor-32 Boolean phase has **656** members, computed below.
- **R654 §10** (the depth cap "pair-free ⟹ `v ≤ m/2−1`") — the *ring fact*
  `v(g) ≥ m/2 ⟺ supp(g)` antipodally closed is correct and kept, but its corollary is unavailable:
  the children of a node are arbitrary subsets.
- **R654 §12's** "rung 2 never dies — B152 in one line" — same defect. Mod 2 rung 2 *can* die
  (`Q₂ = αβ` vanishes when `α` is the socle and `v(β) ≥ 1`); B152 is a char-0 statement and was not
  re-derived.
- **R654 §6's** "pair-free among them: 0" — a vacuous remark about the wrong constraint. The **40**
  in that section is right, and is exactly B166's row.

**Everything algebraic in R654 survives unchanged** and is re-verified here: the merge law, the
parity form `e_j(T) = P_j² + xQ_j²`, node injectivity, the digit interleave, `Λ = D(e₁)`, the
`K`-factorisation, the resonance, the size laws, R590's family, the flat-corner contrast. What was
wrong was the *hypothesis set*, not the algebra. **Methodological note:** R654's own tripwire
(reconstruct-and-retest) caught a symptom — 288 "collisions" of mass ≤ 2 — but I read that as a
missing filter and not as a wrong object. The tripwire that would have caught it is the one this
round used first: *check a banked count before interpreting a new one.*

## 1. THE CENSUS, AND THE MERGE VALIDATED AT SCALE `[M]`

Brute force at `h = 8, 16` gives **4** and **40**, matching the banked numbers and matching the
merge exactly (identical sets). Then the merge alone, joining on the bracket pair at half
conductor, returns **656** at `h = 32` in **3 seconds** — the `2^32` sweep avoided. R654's machinery
is therefore correct and useful; only its §§10–12 hypothesis was not.

## 2. THE MERGE OVER `ℤ` — node injectivity in char 0, and THE FACTOR 8 `[P + verified]`

`ℤ[ζ_{2h}] = ℤ[ζ_h] ⊕ x·ℤ[ζ_h]` (free, basis `1, x`, `y := x²`), so the parity split gives

> ### `e_j(T) = P_j + x·Q_j` over `ℤ`, hence `e_j(T) = 0 ⟺ P_j = Q_j = 0` — **node injectivity in characteristic zero**, R593 §1 exactly, with `P₃ = e₃(A) + y·e₁(A)e₂(B)`, `Q₃ = e₂(A)e₁(B) + y·e₃(B)` (R593 §2's bracket pair).

The defect operator lifts: **`Λ(S) := e₁e₂ − 3e₃ = e₁p₂ − p₃ = U·sq(S) − σ₃(U)`** (`sq(S) = Σ_s x^{2s}`,
sign-free) — R654's `D = cube + σ₃` is its mod-2 shadow, and this is the campaign's *norm* object.
Over `ℤ` the single carry of R654 §3 splits into **two**:

> `3P₃ = α·K_E − Λ(A)`, `3Q₃ = β·K_O − y·Λ(B)`, with `K_E = e₂(A) + 3y·e₂(B)`, `K_O = 3e₂(A) + y·e₂(B)`.

Eliminating `e₂` produces the round's 2-adic marker:

> ### `β·Λ(A) − 3y·α·Λ(B) = −8·α β·e₂(A)`   and   `3β·Λ(A) − y·α·Λ(B) = +8y·α β·e₂(B)`.
> **A collision forces an 8 into the twisted cross-defect.** Mod 2 both degenerate to R654's
> resonance `β·D(α) = y·α·D(β)`; the *content* of the kill is the two further binary digits.

## 3. THE MOD-4 KILL, IN CLOSED FORM `[P + exhaustive at h = 8, 16, 32]`

Write `ε_s = 1 − 2δ_s`. Then `ε_iε_jε_k ≡ 1 − 2(δ_i+δ_j+δ_k) (mod 4)`, so
`e₃(U) ≡ E₀ − 2Σ_s δ_s·x^s e₂(S∖s) (mod 4)`; and `e₂(S∖s) = e₂ + x^se₁ + x^{2s}` mod 2, so with
`d := Σ_{s∈D} x^s` (using `Σδ_s x^{2s} = d²` and `Σδ_s x^{3s} = σ₃(d)`):

> ### `e₃(U) ≡ 0 (mod 4)` for some sign word `⟺` `Ψ(d) = F` for some `d ∈ V_S := span_{𝔽₂}{x^s : s ∈ S}`,
> ### where `Ψ(d) := σ₃(d) + e₁(S)·d² + e₂(S)·d` is **`𝔽₂`-LINEAR** (`d ↦ d²` and `σ₃` are additive) and `F := (e₃(S)_ℤ / 2) mod 2`.

So the entire sign phase at rung 3 is **one linear-algebra question about one additive operator** —
R590 §3's "the sign phase opens linearly", now with `Ψ` in closed form and no unknown carry vector.
Measured:

> ### `h = 8`: **4/4** killed. `h = 16`: **40/40**. `h = 32`: **656/656**. Zero survivors, at every conductor tested — B166/B167's rows, **without ever enumerating a sign word.**

(Equivalently `Ψ(x^s) = e₃(S) + Σ_{i≥4}e_i(S)x^{−(i−3)s}`, and in the Boolean phase `e₃ ≡ 0`, so the
row space is spanned by the higher elementary symmetric functions shifted along `S`.)

## 4. THE HALF-CLIQUE MECHANISM — the combinatorial answer `[P + M]`

> ### **FLATNESS LEMMA `[P]`.** For a coset `C = c + H` of `H = 2^iℤ/h`, `|H| = q`: the triple-sums of `H` are equidistributed (translation by `u ∈ H` shifts a triple-sum by `3u`, and `3` is a unit, so `H` acts transitively), hence
> ### `e₃(C) = [\tfrac{(q−1)(q−2)}{6} \bmod 2]·x^{3c}·(\text{coset sum})`, and **the coset sum is exactly the single ANF monomial `w^{h−2^i}`** — one socle-side digit `[verified h = 8, 16, 32]`.

A **clique** (coset of a subgroup) is therefore the canonical *flat* object: its whole contribution
to `e₃` is one deep ANF monomial. And:

> ### **EVERY collision contains a clique.** `h = 8`: all 4 contain a half-clique. `h = 16`: all 40 (32 at `i=1`, 8 at `i=2`). `h = 32`: **all 656** (192 at `i=1`, 384 at `i=2`, 80 at `i=3`). **Zero** members contain no subgroup coset.

The cancellation, layer by layer, on the classical family (half clique `HC` + a pair `{u,v}` of the
other class, `h = 16`):

| layer | value |
|---|---|
| 3 from `HC` | the coset sum `w^{h−2}` |
| 2 from `HC`, 1 from the pair | `(x^u + x^v)·e₂(HC)` = **0** |
| 1 from `HC`, 2 from the pair | `x^{u+v}·(coset sum)` = the coset sum (translation by an even shift fixes it) |
| 3 from the pair | 0 |

**FLAT + FLAT = 0.** And the classical side condition `u ≡ v (mod 4)` is precisely what kills the
mixed `2+1` layer: it is the **depth budget** `v(x^u+x^v) + v(e₂(HC)) ≥ h`. This is the same
inequality R654 §7 derived as `v(e₂(A)) ≥ m − v(β)` — the combinatorial and operator readings
coincide.

> ### **THE MECHANISM, in one sentence.** *The move that causes a collision is: take half the group.* A clique is flat, so it contributes exactly one socle-side ANF monomial; a second piece, deep enough to annihilate the clique's `e₂`, reproduces the same monomial through the mixed layer; the two flat layers cancel. In merge coordinates this is the same event R654 §6 called depth-purchase — the clique's indicator **is** the socle element `w^{m−1}`, the fixed point of the defect operator.

## 5. Open, in order

1. **The classification.** *Every collision contains a clique* is now measured to `h = 32` and
   unproven. Proving it (with the flatness lemma as the generating direction) would close R590's
   open converse `⊆` and reduce the Boolean phase to an explicit family at every conductor.
2. **The kill, uniformly.** Safety(3) at every conductor `⟺` `F ∉ Ψ(V_S)` for every Boolean
   survivor. `Ψ` is one additive operator; what is needed is a **uniform certificate** — an
   `𝔽₂`-functional vanishing on `Ψ(V_S)` but not on `F`, chosen by a rule valid at all `h`. On the
   classified family this should be readable off §4's layer table.
3. Then `1 + 2` is safety(3) unconditionally, and the odd records follow the R646–R649 pattern.
4. The factor-8 identity of §2 as the char-0 form of the same kill (the mod-8 layer is where rungs
   beyond 3 will need it).

**The prize is not proved.** This round supplies: the corrected object, the merge validated at
scale, the kill as one linear operator (verified exhaustively at three conductors), and the
mechanism — half-cliques, flat layers, and one depth budget.
