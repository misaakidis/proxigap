# THE PRIZE — ROUND 90: the character-sum derivation, and a target of standard shape
**2026-08-16.** R89 opened P-M1's route (ii) and named three unused inputs, the third being *"a
character sum over a multiplicative subgroup — Weil territory"*. Following it derives R87's law
from scratch, explains exactly why the moment method failed, and leaves a target that looks like
something the analytic-number-theory literature knows how to attack.
Script `experiments/prize_round90_character_20260816.py`.

> **THEOREM 90.1 (the exact character formula).** With `P_u(y) = Σ_{r=1}^q u_r y^r` and
> `z_i(u) = χ(P_u(α^i))`:
>
> > **`#{S ⊆ μ_n : |S| = s, p_r(S) = λ_r} = q^{−q} Σ_u χ(−⟨u,λ⟩)·e_s(z(u))`**
>
> — the band problem is the `s`-th coefficient of `∏_i(1 + T z_i(u))`. **Verified to `10^{−13}`**
> (floating-point exact) against exhaustive enumeration, every class, at two parameter sets.
>
> **LEMMA 90.2 (the conjugate pairing).** `α^{i+n/2} = −α^i`, so at `q=1`,
> **`z_{i+n/2} = \overline{z_i}`** — verified, **0 violations** over all nonzero `u`. Hence
> `∏_i(1+Tz_i) = ∏_{i<n/2}(1 + c_i T + T²)`, `c_i := 2\,\mathrm{Re}\,z_i`.
>
> **THEOREM 90.3 (the crystal is the phase-free term).** Expanding that product, the term taking
> `T²` from `s/2` factors and `c_iT` from **none** contributes
>
> > **`C(n/2, s/2)` — independent of `u`, carrying no phase, hence no cancellation** —
>
> and after `Σ_u` it lands entirely on `λ = 0`. **That is R87's crystal term, derived.** Every
> other term carries a product of `c_i`'s and does cancel; measured, the residual dies to
> **exactly zero**.
>
> **COROLLARY 90.4 (the target).** Square-root cancellation would give
> `max_λ ≲ √C(n,s) = 2^{125.82}` at the prize — **1.18 bits under `2^{127}`, i.e. it would close
> the `q=1` rung.** And the crystal `2^{124.15}` sits *below* that scale, so the obstruction is
> real but **sub-critical**: the pairing breaks the naive argument without breaking the answer.

---

## 1. The derivation

Expand the indicator of the band conditions in additive characters:

`#{S : |S|=s, p_r(S)=λ_r} = Σ_{|S|=s} ∏_r q^{−1}Σ_{u_r} χ(u_r(p_r(S)−λ_r))
 = q^{−q} Σ_u χ(−⟨u,λ⟩) Σ_{|S|=s} ∏_{i∈S} χ(P_u(α^i))`,

and the inner sum is `e_s` of the `n` roots of unity `z_i(u) = χ(P_u(α^i))`. ∎

**Verified**: at `(n,p) = (8,17)` and `(16,97)`, for `s ∈ {4,6,8}`, the formula reproduces **every**
class count with maximum error `2.6×10^{−13}`.

## 2. Why the moment method had to fail

`P_u(−y) = Σ_r u_r(−1)^r y^r`, so for **odd** `r` the exponent flips: at `q=1`,
`z_{i+n/2} = \overline{z_i}` exactly (0 violations measured). The product therefore factors over
**conjugate pairs**:

`∏_{i<n}(1+Tz_i) = ∏_{i<n/2}(1 + c_iT + T²)`, `c_i = z_i + \overline{z_i} ∈ [−2,2]` **real**.

Each factor contributes `1`, `c_iT`, or `T²`. Writing `2a+b = s` for the `T²`/`c_iT` split:

| term | phase | size | cancels? |
|---|---|---|---|
| `b = 0` (all `T²`) | **none** — `u`-independent | `C(n/2, s/2)` | **no** |
| `b ≥ 1` | `∏_{i∈B} c_i(u)` | varies | yes |

> **The `b=0` term is exactly the antipodal crystal, and it is the unique term with no `u`
> dependence.** Summing `q^{−q}Σ_u χ(−⟨u,λ⟩)·C(n/2,s/2) = C(n/2,s/2)·[λ=0]` puts all of it on
> `λ = 0`. **R87's law, derived from the character side.**

This is also, finally, the reason R88's second moment failed: `E` was dominated by "same-`d`" pairs,
and `d` is the ternary vector — the same antipodal pairing, seen in the primal.

**Measured** (`n=16, s=8`; the `b=0` floor is `C(8,4) = 70`):

| `p` | 17 | 97 | 193 | 257 | 673 | 3313 | 65537 |
|---|---|---|---|---|---|---|---|
| max class | 758 | 198 | 102 | **70** | **70** | **70** | **70** |
| residual `= b>0` | 688 | 128 | 32 | **0** | **0** | **0** | **0** |

The `b>0` terms cancel *exactly* from `p = 257` upward. The crystal is a floor at every `p`, as it
must be — the antipodal sets are genuine solutions.

## 3. The convergence of all three routes

| route | round | terminus |
|---|---|---|
| moments (weighted and unweighted) | P-M1, R88 | the ternary vector `d` |
| the transposition | R86 | one-body bound needing the group structure |
| duality (MacWilliams/Krawtchouk) | R89, R90 | the conjugate pairing `z_{i+n/2} = \bar z_i` |

> **Three independent routes terminate at the same object, and R90 says why: they are all
> `ζ^{n/2} = −1`.** That is not a coincidence to be worked around — it is the theorem's content.

## 4. The target, and why its shape is encouraging

> **Open (90-A).** For `p` above the exceptional threshold, prove square-root cancellation for
> `Σ_u χ(−⟨u,λ⟩)·[e_s(z(u)) − C(n/2,s/2)]`, i.e. that the `b ≥ 1` part of the expansion exhibits
> the cancellation its phases suggest.

Three reasons this is the right thing to aim at:

1. **It suffices.** `√C(256,130) = 2^{125.82}` against `ε*|𝔽| = 2^{127}` — **1.18 bits of margin**,
   and it would close the `q=1` rung, hence (with R83's ceiling) pin `δ* ≤ 0.4921875` exactly
   against coset-structured attacks.
2. **It is consistent with the truth.** The crystal `C(128,65) = 2^{124.15}` is *below*
   `√C(n,s) = 2^{125.82}` — by `√(πn/8)`-type factors in general. **The pairing breaks the naive
   argument without breaking the answer**, which is exactly the situation in which a sharper
   argument exists.
3. **It has standard shape.** `Σ_i z_i(u)^m = Σ_{x∈μ_n} χ(m·P_u(x))` is a character sum of a
   polynomial over a **multiplicative subgroup** — the setting of Weil, and where the subgroup is
   small, of Stepanov's elementary method and the Bourgain–Chang–Konyagin sum-product bounds. The
   corpus already carries Stepanov material (`stepanov_cube.md`,
   `lit_sweep12_Stepanov_E_collision.md`) that was developed for a different purpose.

## 5. Fences

Theorem 90.1 is an elementary Fourier expansion; the verification is exhaustive but at `n ≤ 16`
and `q = 1` only, and uses floating-point complex arithmetic (errors `≤ 2.6×10^{−13}`, so exact at
this size, but **not** exact rational arithmetic as R89's was). Lemma 90.2 is proved for `q = 1`;
for `q > 1` only the **odd** part of `P_u` flips sign, so the pairing is partial — that is R85's
odd/even split and it is *not* re-derived here. Theorem 90.3's identification of the `b=0` term is
exact; the claim that all `b ≥ 1` terms cancel is **measured, not proved** — that is precisely
Open 90-A. §2's table is one `(n,s)` at seven primes. §4's "1.18 bits of margin" assumes the
square-root heuristic with **no constant**, and any realistic Weil-type bound carries constants and
`log` factors that could consume it. **Open 90-A is not proved, and the prize is not proved.**
