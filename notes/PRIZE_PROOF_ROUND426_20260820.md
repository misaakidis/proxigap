# PRIZE ROUND 426 — the fold ladder

**One line.** `416-A` is rung 1 of a `k−1`-rung ladder of mod-2 conditions, one per level of the
2-adic tower; the Kummer mask collapses the crystal pencil's entire expansion to a **single term**;
and `j = 63` is the last pencil the ladder can reach, with reciprocity covering the rest exactly.

Continues R425. Analytic/symbolic only — no experiments were run for this round.

---

## Part 0 — the question that opened the round

> *Do you see easier proofs for `ε_pg`, `ε_ca`, `ε_mca` with the digital framing?*

Answer: the three split by place, and only one of them is digital.

### 426-A — Blindness lemma

The 𝔮-adic data of the domain (`ℤ[ζ_n]` at the prime above 2) contains no `p`. Any conclusion drawn
purely there is invariant under changing the field. But all three ε's are `≥ 1/|𝔽|` for every RS
code — take `u ∈ 𝒞` and `v` at distance `> δ`; then `z = 0` is the only good point on the line, and
correlated agreement fails. A `p`-free argument can conclude only `ε ≤ 1` or `ε = 0`, and `ε = 0` is
false.

> **No purely digital proof of any ε bound exists.** Digital arguments produce the *numerator* of
> `ε ≤ L/|𝔽|` and never the denominator.

This is not a defect. It is the reason the dichotomy theorem (R413) has the shape it has.

### 426-B — ε_ca *is* a pigeonhole; the census is the proof

**Lemma.** Let `ℓ(z) = u + zv` and `G = {z : δ(ℓ(z), 𝒞) ≤ δ}`. If distinct `z₁, z₂ ∈ G` have the
same maximal agreement set `S`, then correlated agreement holds on `S`.

*Proof.* On `S`, `u + z₁v = P₁` and `u + z₂v = P₂` pointwise. Subtract:

    v|_S = ((P₁ − P₂)/(z₁ − z₂))|_S ,    u|_S = (P₁ − z₁(P₁ − P₂)/(z₁ − z₂))|_S

both restrictions of polynomials of degree `< κ`. ∎

No size condition on `S`, no Johnson, no field size. Hence

    ε_ca ≤ L(n, κ, δ)/|𝔽| ,    L = #{ S achievable as a maximal agreement set }

and `L` is the count of **solvable windows** — the object R406's spectral-gap criterion
characterises. The campaign's census route is not one strategy among several; **it is the
pigeonhole, and the census constant is `L`.**

Below Johnson this is the wrong tool: classical proofs there use a degree argument in `z` (the good
set lies in a resultant's vanishing locus), and 𝔮-adic sparsity cannot reach it, since `z` ranges
over `𝔽` and Newton polygons at 𝔮 do not transport. **Digital is not easier where classical works;
it is available where classical is not.** At capacity `L/|𝔽|` is the only bound in existence.

### 426-C — ε_mca is the natively digital one

CA is *existence* (some common `S`); MCA is *rigidity* (the maximal agreement set is common to the
family, which is what makes the error composable down the tower). Existence wants counting; rigidity
wants an ultrametric. `416-A` is already an `ε = 0` proof on half the strata, at capacity, with no
field size — something Johnson can never produce for anything.

### 426-H — correction to an earlier item

`ℱ_j = ℱ_{m−j}` **as sets** (419-A) means reciprocity is not an involution on configurations; it
identifies two levels of one family. An earlier draft of this round proposed an orbit-space halving
of the census on that basis. Withdrawn. What reciprocity actually says:

> For each configuration `T`, the **vanishing pattern** `V(T) = { j : e_j(T) = 0 }` is symmetric
> under `j ↦ m − j`, and by 416-A contains no even `j`. Since `m ≡ 2 (mod 4)`, the map preserves
> `j mod 4` — the trichotomy is reciprocity-stable: pinned pairs with pinned, free with free.

The replacement is better, and it is Part 2.

---

## Part 1 — the condition without 𝔮

### 426-I — 416-A is Lam–Leung, and Lam–Leung is stronger

`e_j(T)` is a sum of exactly `C(m,j)` roots of unity of order `n = 2^k`. Lam–Leung: a vanishing sum
of `n`-th roots has term count in `ℕp₁ + … + ℕp_r` over primes dividing `n`. Only `p = 2` divides,
so the count is even. **That is 416-A, with a classical name**; the 𝔮-adic proof is Lam–Leung's own.

The prime-power structure theorem gives the whole relation module: at `n = 2^k` every vanishing sum
decomposes into **antipodal pairs**. So the condition is an exact equality of counting functions.
With `σ(A) = Σ_{c∈A} c` and `N_s(T,j) = #{A ⊆ T : |A| = j, σ(A) ≡ s (mod n)}`:

    e_j(T) = 0   ⟺   N_s(T,j) = N_{s+n/2}(T,j)   for every s ∈ ℤ/n
                 ⟺   Φ_n(x) = x^{n/2} + 1  divides the level-j mask polynomial Σ_s N_s x^s.

`n/2` exact equations, not one bit. R402's "pair-free support" is this, stated without 𝔮.

### 426-M — literature the campaign has not connected

The condition is `Φ_n(x) | A(x)` for bounded-coefficient `A` at `n = 2^k` — the subject of
**prime-power tiling rigidity**: Newman (1977) for `ℤ_{p^k}`, Coven–Meyerowitz (T1)/(T2), Sands. At
prime-power order these give *complete* classifications, and the structures are all "standard", built
by a sequence of digit choices — exactly the ladder shape of 426-J. Lam–Leung is in the repo's
concept list; Newman/CM are not. **The Keystone's classification of de-cohering strata may be an
instance of a solved problem wearing a different name.**

---

## Part 2 — the fold ladder

### 426-J — every level of the tower gives a condition

Write the mask as `ẽ_j = (x^{n/2} + 1)·g(x)`. Evaluate at `η = ζ^{n/2^a}`, of order `2^a < n`. Then
`η^{n/2} = 1`, so `ẽ_j(η) = 2·g(η)`. And `η^c` is the image of `ζ^c` after `t = k − a` folds, since
the fold is `x ↦ x²`. Therefore:

> **Ladder theorem.** If `T` de-coheres at level `j` on `μ_n`, then for every `t ≥ 1`
>
>     e_j( π^t T )  ≡  0   (mod 2)     in  ℤ[ζ_{n/2^t}] ,
>     equivalently   v_{λ_a}( e_j^{(η)}(T) )  ≥  2^{a−1} ,    a = k − t .

Level-uniformity down the fold tower, **derived rather than assumed** — the exact lemma the opening
audit was told to hunt for, and it comes out true and free.

Bottom rung `a = 1`: `η = −1`, `∏(1 + (−1)^c z) = (1+z)^q(1−z)^p ≡ (1+z)^m (mod 2)`, so
`e_j ≡ C(m,j)`. **Rung 1 is exactly 416-A.**

Rung `a = 2`: `η = i`, `v_{1−i}(2) = 2`, two digits, constraining `T`'s addresses mod 4. **That is
418-E**, and it is why 418-E's conclusion was a statement mod 4.

Rungs `3 … k−1`: never touched before this round.

### 426-O — the expansion, with all denominators removed

Do **not** use `log/exp`: `v(2) = 2^{a−1}` is large, so `S_ν/ν` has negative valuation and the
exponential series does not converge 𝔮-adically. This is the wild ramification. Use the integral
form (418-A). With `θ = z/(1+z)`, `w_c := 1 − η^c`:

    1 + η^c z = (1+z)(1 − θ w_c)
    P(z) = (1+z)^m ∏_c (1 − θ w_c)^{m_c} = (1+z)^m Σ_ν (−1)^ν h_ν θ^ν ,   h_ν := e_ν({w_c})

    e_j = [z^j] P(z) = Σ_{ν ≤ j} (−1)^ν h_ν · C(m − ν, j − ν) .

**Address-digit law, confirmed at rung 3.** `v_{λ_a}(w_c) = 2^{v₂(c)}` for `v₂(c) < a`, and `w_c = 0`
for `2^a | c`. So the valuation of a cell's contribution is its **lowbit** — 418-E's
`ord_u(x^c − 1) = lowbit(c)`, now verified in `ℤ[ζ_8]` with the same form. Hence

    v(h_ν) ≥ ν    whenever  M₁ := #{c ∈ T : c odd}  ≥ ν,

with the leading `λ^ν`-coefficient `≡ C(M₁, ν) (mod 2)` (odd addresses are units).

### 426-P — the Kummer mask collapses the sum

Set `c_ν := C(m−ν, j−ν)` and `ε_ν := c_ν mod 2`. Since `v(2) = 2^{a−1}` is beyond every digit we are
reading, **an even `c_ν` deletes its term entirely.** Kummer, with `d := j − ν`:

    ε_ν = 1   ⟺   bits(j − ν) ∩ bits(m − j) = ∅   ⟺   d ⊆ ¬(m − j)     [mask m−j FIXED in ν]

> **The surviving terms are indexed by a subcube.** `d` ranges over the submasks of the complement
> of `m − j`. The term `d = 0` (i.e. `ν = j`, coefficient `C(m−j, 0) = 1`) is always present.

    e_j(T)  ≡  Σ_{ d ⊆ ¬(m−j), d ≤ j }  (−1)^{j−d} h_{j−d}(T)     (mod 2)

Number of surviving terms `≈ 2^{β}`, `β` = free bits. **The pencil with the largest mask popcount has
the fewest terms.** That is an inversion: the pencil that is hardest by census is simplest by
expansion.

### 426-Q — the crystal pencil has exactly one term

At the prize instance `n = 256`, `m = 126`, `j = 63`: `m − j = 63 = 2⁶ − 1`, popcount 6, so
`d ⊆ ¬63` forces `d ≡ 0 (mod 64)`, and `d ≤ j = 63` leaves `d = 0` alone.

    e_63(T)  ≡  ± h_63(T)   (mod 2).

Verification of the trichotomy against this machinery, at `m = 126`:

| class of `j` | `ε₀` | `ε₁` | `ε₂` | `ε₃` | first live term |
|---|---|---|---|---|---|
| `j` even | **1** | — | — | — | `ν = 0`: forces `C(m,j)` odd ⟹ `ℱ_j = ∅` (416-A) |
| `j ≡ 1 (4)` | 0 | 1 | 0 | — | `ν = 1`: `ε₁·M₁ ≡ 0 (mod 2)` — **exactly 418-E** |
| `j ≡ 3 (4)` | 0 | 0 | 0 | maybe | `ν = 3` at the earliest ⟹ `v(e_j) ≥ 3` for free |

The `ε₂ = 0` entry in the `j ≡ 1 (4)` row explains why 418-E's `[u²]` digit carried no `h₂` term:
`j − 2 ≡ 3 (mod 4)` sets bits 0,1, which meet `bits(m−j)`. Not an omission — a cancellation.

### 426-R — which rung bites, for which pencil

Condition at rung `a` is `v(e_j) ≥ 2^{a−1}`; the surviving expansion has `v ≥ v(h_j) ≥ j` when
`M₁ ≥ j`. So:

> **Pencil `j` is unconditioned by every rung with `2^{a−1} ≤ j`, and first meets a nontrivial
> condition at rung `a = ⌊log₂ j⌋ + 2`.**

At `n = 256` the ladder has `k − 1 = 7` rungs. For `j = 63`: `2^{a−1} ≤ 63` for `a ≤ 6`, so
**rungs 1–6 pass automatically and rung 7 — the last one — is the only one that bites**, with

    v(h_63) ≥ 64   requires   C(M₁, 63) ≡ 0 (mod 2)   ⟺   M₁ ≢ 63 (mod 64) .

This *derives* 426-K's pattern-matched claim: `j = 2^{k−2} − 1` is the unique level `≤ m` with
maximal trailing ones, hence the deepest survivor, hence the last the ladder reaches.

### 426-S — reciprocity is what makes the ladder's range sufficient

A condition exists only when some rung has `2^{a−1} > j`, i.e. `j < 2^{k−2} = 64`. So pencils
`j ∈ [64, 126]` get **nothing** from the ladder. But `j ≥ 64 ⟹ m − j ≤ 62 < 64`, and 419-A gives
`ℱ_j = ℱ_{m−j}`.

> **Ladder + reciprocity cover every level exactly, with `j = 63` the unique self-paired point where
> both are tight.** Reciprocity is not decorative; it is the half of the argument that reaches the
> upper pencils.

---

## Part 3 — accounting

### 426-L — the 2.85 bits are the ladder's rung count

Rung `a` lives in `ℤ[ζ_{2^a}]/2`, of rank `2^{a−1}`. Total mod-2 conditions across the tower:

    Σ_{a=1}^{k−1} 2^{a−1} = 2^{k−1} − 1 = n/2 − 1 = 127     at n = 256.

Census exponent (R424's `X(n, ½)`):

    X = log₂ C(n/2, n/4 − 1) = n/2 − ½·log₂(π n/4) + o(1) = 124.15 .

    (n/2 − 1) − X  =  ½·log₂(π n/4) − 1  =  2.826 + 0.022  =  2.85 bits.

**Exactly the quoted margin.** And `127` has a second, independent derivation: `A = log₂|𝔽| − 128 =
255 − 128 = 127`, the field's bit budget against `ε* = 2⁻¹²⁸`. Two unrelated readings of one number;
R424's octave theorem is presumably why they must agree — field size and domain size locked one
octave apart.

If that identification holds the margin is a formula, not a number to defend:

    margin(n) = ½·log₂(π n/4) − 1  ~  ½ log₂ n .

Small because the ladder has `log₂ n` rungs while the census has `n/2` bits, and those balance to
within a logarithm. Nothing to spare, by construction.

### 426-T — the honest deduction from Part 2

426-L assumes the rungs are independent. **Part 2 shows they are not, and badly so.** The `ε`-mask
zeroes almost every digit: at the crystal pencil, six of seven rungs are vacuous and the seventh
yields *one* congruence, `M₁ ≢ 63 (mod 64)` — worth `log₂(64/63) ≈ 0.023` bits, not 64.

> The `n/2 − 1` count in 426-L is an upper bound on available conditions, not a count of effective
> ones. The 2.85-bit coincidence is now **more** striking and **less** load-bearing: it says the
> resource exists, not that this ladder extracts it.

The gap between `127` available and `≈ 0` extracted at `j = 63` is the Keystone, restated.

---

## What is proved here

* **426-A** blindness — proved (elementary counterexample).
* **426-B** pigeonhole CA — proved, two lines, unconditional.
* **426-I** condition `⟺ Φ_n | mask` — proved (Lam–Leung prime-power structure).
* **426-J** ladder theorem — proved.
* **426-O** address-digit law at rung 3 — proved; leading coefficient `C(M₁,ν)`.
* **426-P** subcube index set — proved (Kummer).
* **426-Q** `e_63 ≡ ± h_63 (mod 2)` — proved; reproduces 416-A and 418-E as rows of one table.
* **426-R/S** rung-`j` matching and reciprocity closure — proved.

## What is not

* **426-L**'s independence assumption — false as stated (426-T).
* **426-M**'s literature identification — a pointer, unverified.
* The `127 = n/2 − 1 = log₂|𝔽| − 128` coincidence — observed, not derived.

## Next, analytically

The crystal pencil's condition is now a single object, `h_63 = e_63({w_c})`. Its `λ`-adic valuation
is the whole question, and `v(h_63) ≥ 64` is a statement about **63 units and their symmetric
function** — not a census. Compute `v(h_j)` beyond its leading term: the next coefficients are
`e_ν` of the *second* digits of the addresses, and the tower of conditions on those is the natural
continuation. If `v(h_63)` is forced to stay at exactly 63 for all but a thin locus of `T`, the
crystal pencil empties and the margin question disappears.
