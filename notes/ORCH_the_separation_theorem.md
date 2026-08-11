# THE SEPARATION THEOREM: the criterion was not luck — it is forced, and the proof closes cell (3,1)
# at every rung. **Theorem 36: for `a ≡ 6 (mod 8)`, every non-lift `A` has `v_λ(σ_3) > v_λ(σ_1)` while
# `v_λ(σ_2) = v_λ(σ_4) = 0`, so `W_{3,1} = σ_3σ_2 − σ_4σ_1` has a strict ultrametric minimum and cannot
# vanish.** The mechanism is two lines: Newton gives `3σ_3 = p_3 − σ_1³ + 3σ_1σ_2`, Theorem 25 gives
# `p_3 = τ_3(σ_1)`, and since `τ_3(λ)` is an associate of `λ` and every unit is `≡ 1 (mod λ)`, the
# leading layers of `p_3` and `3σ_1σ_2` are *both* `λ^s` — **they always cancel, to `2λ^s`, which has
# valuation `s + u/2`.** The measured `127 008 / 127 008` separations with zero ties at `u = 16, 32`
# are this identity, not a coincidence. **At `a = 6` this closes the last open cell: with duality,
# all five `i−k=2` cells are now proved at every rung, so maximality is complete at `a = 6`.**
# **Also: the binary-domain question has a hard structural answer — `|𝔽_{2^m}^*| = 2^m − 1` is odd, so
# smooth 2-power multiplicative cosets DO NOT EXIST in binary fields.** The prize's domain requirement
# silently forces odd characteristic; binary-field FRI must use 𝔽₂-affine subspaces, and there the
# antipodal involution `x ↦ −x` becomes `x ↦ x + w` and the fold `x ↦ x²` becomes `x ↦ x² + wx`, with
# **the same lift criterion** (`A` is `w`-closed ⟺ `∏(x+α)` is a polynomial in `x² + wx`).
#
# **BIT-GAIN 0.0000.** No bound moves. One cell closes at every rung; one rung-family completes.

*Round output. **[P]** proved, **[M]** measured this round. §6 lists what is not claimed.*

---

## 1. Two symmetries, proved rather than measured **[P] [M]**

**Translation equivariance.** `σ_j(A + c) = ζ^{jc}σ_j(A)`, hence
`W_{3,1}(A+c) = ζ^{5c}·W_{3,1}(A)` — so `v_λ(W)` is exactly translation-invariant. Verified on 200
random `(A,c)` at `u = 32` **[M]**. The previous round listed this as an agent measurement; it is a
one-line theorem, and it is what makes the `u = 32` sweep tractable (quotient by fixing `0 ∈ A`).

**Galois invariance.** `τ_t(λ) = 1 − ζ^t = λ·(1 + ζ + … + ζ^{t−1})`, and the second factor is
`≡ t ≡ 1 (mod λ)` for odd `t`, hence a unit. So `τ_t(λ)` is an associate of `λ` and `v_λ ∘ τ_t = v_λ`.
This is used twice below.

## 2. The `u = 32` test: the criterion holds without exception **[M]**

The separation criterion is: if `v(σ_3)+v(σ_2) ≠ v(σ_4)+v(σ_1)` then `W_{3,1} ≠ 0`, by ultrametricity
(a difference of two terms of distinct valuation attains the smaller).

| population | subsets | separated | ties |
|---|---|---|---|
| `u = 16, a = 6`, antipodal-free, exhaustive | 1 792 | **1 792** | 0 |
| `u = 32, a = 4`, antipodal-free, exhaustive | 29 120 | **29 120** | 0 |
| `u = 32, a = 6`, antipodal-free, translation-reduced, exhaustive | 96 096 | **96 096** | 0 |

**127 008 subsets, zero ties.** A criterion that tied even occasionally would be useless; that it
never ties is the signal that something is forcing it. §3 says what.

## 3. Theorem 36 — the separation is an identity **[P] [M]**

**Theorem 36.** Let `a ≡ 6 (mod 8)` — equivalently `a` even with `C(a,2)` and `C(a,4)` odd, i.e. bits
0,1,2 of `a` are `0,1,1`. Then for every `A` with `|A| = a` that is **not** an antipodal lift:
> `v_λ(σ_2) = v_λ(σ_4) = 0`, `v_λ(σ_1) = s` with `1 ≤ s ≤ u/2 − 1`, and **`v_λ(σ_3) ≥ s + 1`**.
> Consequently `v_λ(σ_3σ_2) > v_λ(σ_4σ_1) = s`, so `v_λ(W_{3,1}) = s` and **`W_{3,1} ≠ 0`**.

*Proof.* By Theorem 19's map `φ`, `v_λ(σ_j) = 0 ⟺ C(a,j)` is odd; the hypothesis gives
`v(σ_2) = v(σ_4) = 0` and `v(σ_1) ≥ 1` (as `a` is even). `A` not a lift gives `σ_1 ≠ 0`, so
`s := v(σ_1)` is finite, and `s ≤ u/2 − 1` by Corollary 35.1.

Newton's identity `p_3 = σ_1³ − 3σ_1σ_2 + 3σ_3` rearranges to
> `3σ_3 = p_3 − σ_1³ + 3σ_1σ_2`.

Now evaluate each term modulo `λ^{s+1}`. Write `σ_1 = λ^s·υ` with `υ` a unit; every unit is `≡ 1
(mod λ)` because the residue field is `𝔽₂`, so `σ_1 ≡ λ^s`.
- `p_3 = τ_3(σ_1)` (Theorem 25's identity, since `3` is a unit mod `2^κ`). By §1, `τ_3(λ) = λw` with
  `w` a unit, and `τ_3` acts trivially on the residue field `𝔽₂`. So `p_3 = λ^s·w^s·τ_3(υ) ≡ λ^s`.
- `3σ_1σ_2 ≡ 1·λ^s·1 = λ^s`, since `3 ≡ 1 (mod λ)` and `σ_2` is a unit.
- `σ_1³` has valuation `3s > s`, so `σ_1³ ≡ 0 (mod λ^{s+1})` because `s ≥ 1`.

Hence `3σ_3 ≡ λ^s + λ^s = 2λ^s (mod λ^{s+1})`, and `v_λ(2λ^s) = u/2 + s > s`. So
`v_λ(3σ_3) ≥ s+1`, and `v_λ(3) = 0`, giving `v_λ(σ_3) ≥ s+1`. □

**The content in one sentence:** `p_3` is a Galois twist of `σ_1` and therefore has *the same leading
layer*; the Newton correction `3σ_1σ_2` has the same leading layer too; and over `𝔽₂` two equal
leading layers cancel. The separation is not a coincidence of the data — it is `1 + 1 = 0`.

**Verification [M].** Zero violations of `v(σ_2)=v(σ_4)=0`, of `v(σ_3) > v(σ_1)`, and zero
`W_{3,1} = 0`, over: all non-lift `A` at `u = 16, a = 6` (3 974 exhaustive, then 492 sampled), and
500 sampled at `u = 32, a = 6`.

**The hypothesis is necessary, not cosmetic [M].** Exhaustively at `u = 16`, counting non-lifts with
`v(σ_3) ≤ v(σ_1)` and with `W_{3,1} = 0`:

| `a` | `a mod 8` | hypothesis | `v(σ_3) ≤ v(σ_1)` | `W_{3,1} = 0` |
|---|---|---|---|---|
| 3 | 3 | no | 560 / 560 | 0 |
| 4 | 4 | no | 1792 / 1792 | 0 |
| 5 | 5 | no | 0 | 0 |
| **6** | **6** | **yes** | **0** | **0** |
| 7 | 7 | no | 11440 / 11440 | **272** |
| 8 | 0 | no | 12800 / 12800 | **320** |

At `a = 7, 8` the cell is genuinely dirty — non-lift subsets *do* satisfy `W_{3,1} = 0`. So the
hypothesis is doing real work on the conclusion, not only on the proof. (It is sufficient, not
necessary: `a = 5` has no violations despite failing it. I am not claiming the converse.)

**Corollary 36.1 — maximality is complete at `a = 6`, at every rung.** The five `i−k=2` cells:

| cell | closed by |
|---|---|
| (2,0) | Theorem 25 (Galois) |
| **(3,1)** | **Theorem 36 — this round** |
| (4,2) | duality `k ↦ a−k−3` applied to (3,1) |
| (5,3) | duality applied to (2,0) |
| (6,4) | Theorem 26 (`W = σ_aσ_{a−1}`) |

**Corollary 36.2 — the prize shape qualifies.** `a = u/2 − 2 = 126 = 1111110₂`, and `126 ≡ 6 (mod 8)`.
So Theorem 36 applies at the prize rung — closing cells `k = 1` and its dual `k = a−4 = 122`. Together
with Theorems 25/26 and duality that is **5 of the 125 cells** at `a = 126`. Honest accounting: at
`a = 6` the five cells are all of them; at `a = 126` they are the two ends plus one interior pair.

## 4. The binary domain — a structural obstruction, and the right analogue **[P]**

**The obstruction.** `|𝔽_{2^m}^*| = 2^m − 1` is **odd**. So the only multiplicative subgroup of
2-power order in a binary field is trivial, and **a smooth 2-power multiplicative coset does not
exist there at all.** The prize's domain requirement therefore silently restricts to odd
characteristic. This is worth stating plainly because it answers "does our machinery transfer to
binary-field STARKs" with: not by transfer — by translation.

**The translation.** Binary-field FRI (Binius/BaseFold-style) uses `𝔽₂`-**affine subspaces** with
subspace-polynomial folding. The dictionary is exact:

| multiplicative, `μ_{2^κ}` | additive, `V ⊆ 𝔽_{2^m}`, `dim V = κ` |
|---|---|
| `ζ^i` | `v ∈ V` |
| antipodal map `x ↦ −x = ζ^{u/2}x` | `x ↦ x + w`, `w` the distinguished nonzero vector |
| fold `x ↦ x²` | fold `x ↦ x² + wx` (the `𝔽₂`-linearized subspace polynomial of `{0,w}`) |
| lift `A = B ⊔ (−B)` | `A = B ⊔ (B + w)` |

**And the lift criterion is the same theorem.** If `A = B ⊔ (B+w)` then
`∏_{α∈A}(x+α) = ∏_{β∈B}(x+β)(x+β+w) = ∏_{β∈B}\big((x²+wx) + (β²+wβ)\big) = P(x²+wx)`;
conversely, if `∏_{α∈A}(x+α) = P(x²+wx)` then the root set is stable under `x ↦ x+w`, since
`x²+wx` is. So: **`A` is `w`-closed ⟺ its annihilator polynomial factors through the fold** — which
is exactly the multiplicative statement "`σ(t)` is even ⟺ `A` is antipodally closed" that Theorem 28's
descent rests on. The descent, the paired/defect split, and the fold tower all have additive avatars.

**What does *not* transfer, and this is the honest limit:** the λ-adic machinery. In the
multiplicative case the arithmetic lives in `ℤ[ζ_{2^κ}]`, a characteristic-zero ring with a single
ramified prime, and *that* is what gives Theorems 19, 25, 34, 35, 36. In a binary field everything is
already in characteristic 2 and there is no char-0 skeleton to descend from — the "accident" channel
is not a channel, it is the whole story. So the combinatorial half of this program translates and the
arithmetic half does not. I flag that rather than papering over it.

## 5. Coding-theoretic reading **[P-shape]**

Two placements worth banking, both consequences of what is already proved rather than new claims.

**The pin family is a constant-weight code with one `ℤ/u` checksum.** The level-1 family is
`{B ⊆ ℤ/u : |B| = b, Σ_{i∈B} i ≡ c (mod u)}` — the product pin `∏B = ζ^{T(B)}` is precisely a single
checksum on the support indices. Its size is `C(u,b)/u` **exactly** (tower theorem), i.e. the checksum
equidistributes perfectly. In coding language the extremal list is a *shortened constant-weight code
defined by one modular parity check*, and maximality is the statement that no other single algebraic
condition has a larger fibre.

**The fold is FRI's fold, and the tower theorem is FRI's round structure.** `x ↦ x²` on `μ_{2^κ}` is
the FRI folding map; the tower theorem's "level 2 at rung `u` = level 1 at rung `u/2`" says the
round-to-round structure is *self-similar and non-compounding*, which is the same shape as FRI's
round-by-round soundness. And `ORCH_the_proof_from_the_book.md`'s one-extra-point architecture is, in
FRI terms, the statement that soundness at `δ*` is governed by the marginal cost of a single extra
agreement — which is where a proximity-gap bound would have to bite.

I am **not** claiming an improvement to any FRI soundness bound. These are placements of proved
objects into the standard vocabulary, so the next reader can see where the program would connect.

## 6. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, every ledger row unchanged.

**Proved [P]:** translation equivariance and Galois invariance of `v_λ` (§1); **Theorem 36** and
Corollaries 36.1–36.2; the binary-field obstruction (`2^m − 1` odd) and the additive lift criterion
(§4).

**Measured [M]:** the 127 008-subset separation sweep with zero ties; the zero-violation checks of
Theorem 36 at `u = 16, 32`; the necessity table of §3.

**Not claimed:**
- **the `i−k=2` cells with `2 ≤ k ≤ a−5`** — still open, and at `a = 126` that is 120 of 125 cells.
  Theorem 36 closes an interior pair, not the interior;
- that `a ≡ 6 (mod 8)` is necessary for the *conclusion* (`a = 5` satisfies it without the
  hypothesis) — only that it is necessary for *this proof*, and that the conclusion genuinely fails
  at `a = 7, 8`;
- any binary-field result: §4 gives a dictionary and an obstruction, no theorem about binary FRI;
- any improvement to FRI soundness or to `ε_mca`; §5 is vocabulary, not a bound;
- the `u = 32, a = 14` case (level-2 shape at that rung), which exhausted memory and did not run.

**Method note.** The right move was refusing to accept 127 008 clean data points as an answer. A
criterion that never ties is either a theorem or a bug; asking which produced a two-line proof, and
the proof then closed a cell that the data alone could only have made plausible at two rungs.
