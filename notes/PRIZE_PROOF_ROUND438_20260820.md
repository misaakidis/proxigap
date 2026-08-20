# PRIZE ROUND 438 — M4 attacked: the collision dichotomy, the horizon reversal, and the complement-inversion law (why the deep strata are exact)

**2026-08-20. Analytical** (one corrected experiment backgrounded, task `b3g6zbu10`; its verdicts
to be read off when it lands — nothing below depends on it). This round works M4 (the collision
law, B46) symbolically. Three proved reductions and a worked base case; M4-deep is now a finite
explicit computation plus known machinery.

---

## 1. The collision dichotomy `[P]` — subtraction applied to the collision

A certificate collision `(T, T′)` at pencil `j` means one member word `w_γ = x^{s−1+j} + γx^κ`
has witnesses on both complements: `w_γ ≡ c₁` off `T`, `≡ c₂` off `T′`.

- **(i) Same codeword** (`c₁ = c₂`): one codeword with *excess agreement* — a rung-`(2+ε)` event;
  its fibre is all `m`-supersets of the true disagreement set: **whole-orbit-unit
  multiplicities**, counted by higher-rung families (which die faster digitally, B10).
- **(ii) Two codewords:** `d = c₁ − c₂ ≠ 0` vanishes off `T ∪ T′`, so (MDS)
  **`|T ∩ T′| ≤ m − 3`**; and writing `ŵ − ĉᵢ = V_{Sᵢ}·gᵢ` (`deg gᵢ = j−1`), the **key equation**
  `V_{S₁}g₁ ≡ V_{S₂}g₂ (mod x^κ)` holds — two solutions of the key equation beyond the
  unique-decoding radius. *(Correction to the first in-chat form: the division is by the witness
  locator `V_S`, not `V_T`; the `g`'s have degree `j−1`.)*

## 2. The horizon reversal `[P]` — B6 from the horizon in two lines (R7)

Reversal is multiplicative and `V_SV_T = x^n−1` gives `V_S*V_T* ≡ 1 (mod x^n)`: **the two
locators are mutual inverses at the horizon**, with `V_T* = Ẽ_T = Σ(−1)^ie_i x^i` the locator
stream. Reversing the division `ŵ = V_Sg + ĉ` (`ŵ* = 1 + γx^{j+1}`; the `ĉ` term sits beyond
`x^{j+1}`):

> `g* ≡ (1+γx^{j+1})·Ẽ_T (mod x^{j+2})`, `deg g* ≤ j−1` — and the two overflow coefficients are
> **exactly the witness theory**: `[x^j]`: the family condition `e_j(T) = 0`; `[x^{j+1}]`: the
> certificate `γ = (−1)^je_{j+1}(T)`; whence **`g* = [Ẽ_T]_{<j}`**, the truncated stream.

**The key equation is then *equivalent* to the collision** (direct check: the difference
telescopes to the tied coefficients) — no extra linear content, exactly as the vacuity theorems
demand: the arithmetic (torsion, digits) must decide M4, not linear algebra. The value of the
identification is the classical name — M4 = the structure of key-equation solutions at capacity,
the Euclid/Padé ladder being the tree — and the dichotomy's clean split.

## 3. The complement-inversion law `[P]` — anchor transport dissolves at depth

Deep stratum ⟺ the address set `A ⊆ ℤ/h` is large ⟺ its complement `B = ℤ/h ∖ A` is **small**.
Mod 2, `Ẽ_A·Ẽ_B = Ẽ_{ℤ/h} ≡ 1 + z^h`, so for `i < h`:

> ### `e_i(A) ≡ h_i(B) (mod 2)` — the deep stream is the inverse of its small complement's stream.

`h_i(B)` for small `B` is **anchored**: every index is explicit in `~|B|` parameters. The
mid-index tie — the anchor-transport obstruction that has blocked K1/K6 all along — *dissolves*
at depth, which is exactly where R437 measured M4 to hold perfectly. R7's slogan realized: **the
deep configuration is its complement seen from the horizon.**

## 4. Base cases, worked

- **`|B| = 1`** `[P]`: `e_j(A) ≡ x^{jb} ≠ 0` — no family members at all. (And with both indices:
  `jb ≡ jb′`, `(j+1)b ≡ (j+1)b′`, one of `j, j+1` odd hence invertible mod the 2-power `h` ⟹
  `b = b′` — injectivity on the nose.)
- **`|B| = 2`**, `B = {b₁,b₂}`, `d = b₁−b₂` `[worked; classification route]`:
  `h_j(B)` is an **arithmetic progression of `j+1` monomials with step `d`** in `𝔽₂[ℤ/h]`.
  *Membership* (`e_j ≡ 0` mod 2): the AP must cover with even multiplicity — at the crystal
  pencil (`j+1 = 2^ℓ`) this forces `v₂(d) ≥ k − ℓ`: **the two missing addresses must be
  2-adically deep neighbours** — even the emptiness/population of the deepest strata is a
  tree-depth condition on the complement (consistent with the measured empty `t = 7` at
  `n = 32`). *Collisions*: equality of two AP parity-indicators — dilated-interval combinatorics
  in `ℤ/2^{k−1}`, classified by the Lucas/ord calculus (B36); equality forces `(b, d)` up to the
  index symmetries, with a finite list of degenerate wraps — and the wraps are deeper-family
  events, matching the data's whole-orbit-unit multiplicities.

## 5. M4's digit architecture

```
digit 1 (mod 2):   cert tie ⟹ complement-stream tie ⟹ AP/interval identities
                   ⟹ shifts only, plus listed wraps (= deeper events)          [base worked]
digit ≥ 2 (mod 4): sign ties = kernel of the CERTIFICATE generators
                   α_c·e_j(T̂∖α_c) — the kernel law one index up; same
                   B34/B38/B42 machinery                                        [machinery exists]
shallow strata:    fold until deep (B31 width contraction); the fold's fibres
                   are B45 bookkeeping                                          [structure proved]
```

The renormalization proof of M4 now has: a proved base mechanism (complement inversion), worked
smallest cases, explicit equations for the next case, and named machinery for the sign digits.

## 6. The dichotomy, measured `[M]` (experiment `prize_round438_collision_dichotomy.py`, landed
mid-round)

On 400 sampled multi-orbit collision classes at `n = 32`, `j* = 7` (one cross-orbit pair each;
147 with the exact same-codeword test in `ℤ[ζ_32]`, zero witness self-check failures):

- `|T∩T′| = 13 > m−3` pairs: **same-codeword, 2/2** — exactly as subtraction forces.
- `|T∩T′| ≤ 11 = m−3` pairs: **two-codeword, 145/145** — the dichotomy is sharp in both
  directions.
- **No dihedral pairs anywhere (400/400)**: the collision multiplicities are *not* reflections —
  they are genuine two-codeword key-equation coincidences (excess-agreement events are rare,
  2/147). §4's AP/interval classification is aimed at exactly the right object.

## 7. Owed

(i) Complete the `|B| = 2` AP-identity classification (finite, Lucas-flavored) and `|B| = 3`;
(ii) the certificate-generator kernel (index `j+1` analogue of B34/B38 — should be verbatim);
(iii) compose fold-until-deep with the base (the M4 induction proper).

## Fences

§1–§3 are proved (short derivations; §2's equivalence statement is a *negative* result about
linear content, in the spirit of A15–A18). §4's `|B|=1` is proved; `|B|=2` membership is proved,
its collision classification is a route with explicit finite equations. §5 is architecture.
**The prize is not proved.**
