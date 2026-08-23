# PRIZE ROUND 464 — the Pascal rule per rate, the Sierpinski branch structure, and the census as a carry count

**2026-08-23. Analytical + confirming computation** (one long run pending, §5). Answers the
per-rate Pascal/Sierpinski question and pins the CA reading of the census.

---

## 1. The Pascal rule, per rate `[P + M]`

With `m = n − κ − a = 2^k − 2^{k−τ} − 2^b` (rate `ρ = 2^{−τ}`, rung `a = 2^b`), the binary form is
`(1^{τ−1})\,0\,(1^{k−τ−b−1})\,(0^b)`, so the **zero-bits of `m`** are exactly

> the **wall** — bit `k−τ`, the rate's own position — and the **rung's trailing zeros**, bits
> `0…b−1`.

Since the family is empty iff `C(m,j)` is odd iff `bits(j) ⊆ bits(m)` (item 23):

> ### alive ⟺ `j` hits a zero-bit ⟺ **`j` has the wall bit set, or `j ≢ 0 (mod 2^b)`**
> ### dead fraction `= 2^{popcount(m)}/(m+1) = 1/(2^{b+1}(1−ρ))`

| rate | dead fraction (rung 2) | structure of the alive set |
|---|---|---|
| **1/2** | **1/2** | a single parity class (`j` odd) — the wall sits above `j`'s range, so only the trailing-zero condition acts |
| 1/4 | **1/3** | a **union** of two conditions (wall-bit OR odd) — a two-scale pattern |
| 1/8 | 2/7 ≈ 0.286 | same union, wall one bit lower |
| 1/16 | 4/15 ≈ 0.267 | same |

`[M]` verified exactly: at rate 1/2 the alive pencils are precisely the odd `j` (`n = 32…256`); at
rate 1/4 the rule predicts the alive set exactly (31, 63, 127 at `n = 64, 128, 256`) and the set is
*not* a parity class. **The digital kill is strongest exactly at rate `1/2`** — half the pencils
die and the survivors form a clean parity class — which is a third independent reason rate `1/2` is
canonical (alongside the cell group being the centre, C18, and the collapse binding, C12).

## 2. The Sierpinski branch structure `[P + M]`

Pascal mod 2 obeys `C(2a,2b) ≡ C(2a+1,2b) ≡ C(2a+1,2b+1) ≡ C(a,b)` and `C(2a,2b+1) ≡ 0`
`[M` verified`]`. Since emptiness *is* oddness, the fourth quadrant — **`m` even, `j` odd** — is the
one branch that **never dies**, and the other three halve the question:

> **the answer point sits on the gasket's free branch.** Rate `1/2` makes `m` even and the alive
> pencils odd, so at every level the family is nonempty and the census nontrivial: the aliveness
> recursion is exactly the gasket's 3-branch renormalisation.

## 3. The census counts carries `[P]`

The tree's XOR layer is multiplication by `(1+x^{2^b})` — **Rule 60 at scale `2^b`**, whose
space-time diagram from a seed is Pascal mod 2, the Sierpinski gasket — and its composite over all
levels is the all-ones vector (R460), i.e. **rank 1**: the linear part collapses everything to total
parity. Therefore

> ### all of the census's size comes from the AND (carry) layer: **the census is a count of carry patterns**,

with **Kummer's theorem** (`v₂(C(a,b))` = the number of carries in `b + (a−b)`) as the dictionary
between carries and the valuations in the Newton polygon. Confirmed shape: at `m = 14`, `j = 7`,
`v₂(C(m−ν, j−ν))` for `ν = 0…7` is `3,2,3,1,3,2,3,0` — the **ruler sequence**, i.e.
`ℓ − v₂(j−ν)` with `ℓ = 3`: the polygon is a Sierpinski staircase, exactly as item 21 states.

*So the three faces of the gasket in this problem are: which pencils live (§1–§2), how deep the
polygon runs (§3), and what the linear CA collapses (rank 1).*

## 4. Consequence for the open term

The wide strata are exactly the configurations with **many carries** (large XOR weight ⟹ many sum
bits ⟹ carries propagate further). So the open term is a **carry-pattern count on the gasket**, and
the tools it admits are the gasket's own: Kummer/Lucas digit conditions and the 3-branch
renormalisation — not estimates (items 15, 15′).

## 5. `J_8(32,15) = 66{,}581{,}060` `[M, exact]` — and the law it fixes

Computed exactly (leaf count matched `C(32,15) = 565{,}722{,}720`; 3m50s). The root-side telescope
is now four links long, and four points fit a clean law:

| `M` | `J_i(M,p)` | crystal `C(M,p)` | `J/X` | `2^M/(2M)` | ratio to fit |
|---|---|---|---|---|---|
| 4 | 4 | 4 | 1.0000 | 2 | 2.00 |
| 8 | 20 | 56 | 0.3571 | 16 | 1.25 |
| 16 | 2004 | 11,440 | 0.1752 | 2048 | 0.979 |
| 32 | **66,581,060** | 565,722,720 | **0.1177** | 67,108,864 | **0.992** |

> ### `J(M) ≈ 2^M/(2M)` — within 2% at `M = 16, 32`; hence `J/\text{crystal} ≈ \sqrt{π/(2M)}/2 = 0.63/\sqrt M`.

**So the minimal-stratum image is a `1/\sqrt M` fraction of the crystal** — it keeps shrinking
(17.5% → 11.8%), and shrinks forever rather than converging. The minimal stratum is therefore *not*
the source of R453's drift.

**The drift question, reduced to a bounded target.** At the instance the minimal stratum lives at
`M = n/2 = 128`, giving `0.0554 × 2^{124.15} = 2^{119.98}`. Against the allowance `2^{127}`:

> ### the **non-minimal strata** may contribute at most a factor `2^{7.0}`.

Measured non-minimal weight (total/minimal): `1.80 = 2^{0.85}` at `n = 16`, `7.93 = 2^{2.99}` at
`n = 32`. If that keeps growing at `+2.14` bits per doubling it reaches `2^{11.6}` at `n = 256` and
**rung 2 fails**; if it saturates near `2^{3–4}` **rung 2 holds**. Either way the question is now a
*bounded* one — "is the non-minimal weight below 128×?" — rather than an asymptotic, and it is the
same wide-stratum term as R457.

## Fences

§1 and §2 are proved and verified exactly. §3's rank-1 statement and the ruler-sequence identity
are proved; "the census counts carries" is their consequence, stated as a framing not a bound.
§5 is pending. **The prize is not proved.**
