# THE PRIMITIVE `W(S,D)` — one lemma, attacked directly
**2026-08-13.** Theorem H reduced the whole prize to a single function; this round attacks it head
on. Results: **four proved lemmas** (two floors, one exact criterion at the critical support size,
one flatness identity), **one proved barrier** (no moment / Littlewood–Offord method can reach the
strip — with the exact place it stalls), **one structural theorem** (the odd channel has no
crystals, so half the "one lemma" needs no structured correction), the **complete W-landscape**
over all 2^16 supports in four instances, and — the round's main result — the primitive
**completely solved at `N = 16`, `D = {1}`, simultaneously for every prime**, including a
height-threshold rigidity theorem and a measured curve showing the accidental mass falling to
**1.7% of annealed**. Code `experiments/primitive_W_20260813.py`,
`experiments/primitive_W_fourier_20260813.py`, `experiments/primitive_W_catalogue_20260813.py`;
data `notes/data_primitive_W*.txt`. HANDOFF untouched per instruction.

---

## 1. Normal form: Littlewood–Offord on the moment curve

> `W(S,D) = #{η ∈ {±1}^S : Σ_{c∈S} η_c x_c^k = 0 in 𝔽_p for every k ∈ D}`.

Set `v_c = (x_c^k)_{k∈D} ∈ 𝔽_p^r`, `r = |D|`, `s = |S|`. Then `W` is the number of `±1` signings
of the vector set `{v_c}` that sum to zero — a **Littlewood–Offord concentration problem** whose
direction set is a piece of the **moment curve** `{(x, x², …, x^r)}` sampled at roots of unity.
By Theorem H the prize's whole count is built from this one function: `N(n,h) = Σ_I W_odd(I)·W_even(J)`.

## 2. The floors — proved

> **W1 (Vandermonde floor).** `W(S,D) = 0` whenever `s ≤ r`, for `D = {1..r}` and for
> `D = {1,3,…,2r−1}` (the latter provided `S` contains no antipodal pair).
> *Proof.* The `s` columns `v_c` are independent: the `s × s` minor on rows `1..s` is
> `Πx_c · Vandermonde(x_c)`, resp. on rows `1,3,…,2s−1` is `Πx_c · Vandermonde(x_c²)`, both
> nonzero. So the kernel is `0`, which is not a `±1` vector. ∎

> **W2 (critical support).** If `s = r+1` then `W ∈ {0,2}`, and `W = 2` **iff** the kernel
> generator is `±1`-proportional, i.e. iff
> `x_c·Π_{c'≠c}(x_c − x_{c'})` (consecutive `D`), resp. `x_c·Π_{c'≠c}(x_c² − x_{c'}²)` (odd `D`),
> **is the same for all `c` up to sign**.
> *Proof.* Rank `r` ⟹ `ker` is a line `𝔽_p·λ`; `W = #{t : tλ ∈ {±1}^S}`, which is 2 or 0. The
> generator is `λ_c = (x_cΠ_{c'≠c}(x_c−x_{c'}))^{-1}` by the divided-difference identity
> `Σ_c x_c^m/Π_{c'≠c}(x_c−x_{c'}) = h_{m−s+1}`, `= 0` for `m < s−1`; for odd `D` the same
> identity in `y = x²` applies to the vector `(η_c x_c)`. ∎

**Verified exhaustively** against brute force on **83,856 supports** — `N ∈ {16,32,64}`,
`p ∈ {97,193,12289}`, `r = 1,2,3`, both demand types, supports drawn both from class reps and from
all of `μ_N` — with **zero disagreements**. The positive instances are illuminating: at `r = 1`
they are exactly the antipodal pairs `{x,−x}`, and at `r = 3` exactly the `μ_4`-cosets
`{x,ix,−x,−ix}` (4 of them in `μ_16`, 8 in `μ_32`). **At the critical support size the criterion
picks out precisely the minimal crystals.**

## 3. Frequency space: flatness, and positivity ⟺ crystal

With `u_S(ξ) = Π_{c∈S}2cos(2π⟨ξ,v_c⟩/p)`, orthogonality gives the exact identity

> `W(S,D) = p^{−r} Σ_{ξ∈𝔽_p^r} u_S(ξ)`, with `u_S(0) = 2^s` (the annealed term).

**So `W` is an average of `u` over frequencies, and everything but `ξ = 0` must cancel.** Two
proved facts about that sum:

> **W4 (finite Mahler flatness).** For `D = {1}` and any `S ⊆ μ_N ⊂ 𝔽_p^×`,
> `Π_{ξ∈𝔽_p}|u_S(ξ)| = 2^{s}` exactly, so the **geometric mean of `|u|` over frequencies is
> `2^{s/p}` → 1**.
> *Proof.* For `gcd(x,p) = 1`, `Π_{ξ}2cos(2πξx/p) = Π_{t}2cos(2πt/p) = Π_{z^p=1}(1+z) = 2` for odd
> `p`; multiply over `c ∈ S`. ∎
> Measured at `p = 786433`: mean `log₂|u| = 0.0000` (`= s/p`) with sd `5.2–10.5` bits, for
> `s = 16,24,32`. **The bulk of `u` is `2^{O(√s)}`, not `2^{Θ(s)}` — the Mahler-measure-zero
> mechanism, as an exact finite identity.**

> **W5 (positivity ⟺ crystal).** If every `k ∈ D` is odd (so `v_{−x} = −v_x`) and `S = −S`, then
> frequencies pair as `2cos θ · 2cos(−θ) = (2cos θ)²`, so **`u_S ≥ 0` pointwise**: there is *no
> cancellation at all*, and `W` equals its own triangle bound.
> Measured: crystal supports (`S = −S`, and `μ_4`-coset unions) have **0 negative frequencies out
> of 786,433** and `W/triangle = 1.000000` exactly at `s = 16, 24, 32`; generic supports have
> ≈ half the frequencies negative and `W/triangle` = 0.000, 0.065, 0.760.

**This is the cleanest statement of the difficulty the program has:** structure *is* positivity,
and the strip is the question of how much cancellation a support without symmetry must have.
(Registered negative: the triangle bound `Σ|u|/p^r` is a valid certificate — `< 1` would prove
`W = 0` — but at `s = 20–28`, `p = 786433` it sits at `124–1160` against truths of `0–360`. It
never fired in 18 trials.)

## 4. The barrier — proved

> **W3 (moment bound, and why it cannot suffice).** For every `m ≥ 1`,
> `W(S,D) ≤ 𝓔_m(S)^{1/2m}`, where
> `𝓔_m(S) = Σ_{b∈[−m,m]^S, Σ b_c v_c = 0} Π_c C(2m, m−b_c)`
> is a weighted Vinogradov/PTE count for the direction set.
> *Proof.* `W = 2^s p^{−r}Σ_ξ g`, `g = Πcos`; Hölder with exponents `(2m, 2m/(2m−1))`; expand
> `cos^{2m}` and sum over `ξ` to get `Σ_ξ g^{2m} = p^r 2^{−2ms}𝓔_m`; the powers of `p` and `2`
> cancel exactly. ∎
> **But `𝓔_m ≥ C(2m,m)^s` always** (the `b = 0` diagonal), so the bound is never better than
> `C(2m,m)^{s/2m}`, minimised at `m = 1`: **every such bound floors at `W ≤ 2^{s/2}`.**

The strip needs `W ≈ 2^s/p^r`, exponentially smaller. So: **no moment, `L^p`, or
Littlewood–Offord-type argument can reach the strip** — those methods are controlled by the
diagonal, which is the same size as the crystal's own contribution. Verified numerically: `W² ≤ 𝓔_1`
holds for all 65,536 supports in each instance, and `𝓔_1 = 2^s` *exactly* for 37,361 of them at
`(D,p) = ({1,2},97)` — the diagonal is the whole bound. The saving the prize needs is arithmetic,
not analytic.

## 5. The odd channel has no crystals — proved

> Every `μ_d`-invariant subset of `μ_n` (`d ≥ 2`, `d | 2^b`) contains `−1` in its symmetry group,
> hence is antipodally symmetric, hence has **empty imbalance**. So all crystals live at `σ = 0`,
> and **`W_odd(I, ·)` for `I ≠ ∅` has no symmetry source whatsoever: every one of its solutions is
> accidental.**

Consequence for the one lemma: **D1 (the odd/imbalance channel) needs no structured correction —
its target is the pure annealed bound.** Only D2 (the even channel) carries crystals, and there
they are exactly the `μ_d`-coset unions. This is confirmed by the landscape: in the odd-channel
instance no translation-symmetric support is the argmax at *any* support size, and structured
supports carry only 2.01% of the mass.

## 6. The complete landscape: does excess imply structure?

`W(S)` computed **exactly for all 2^16 supports** in four instances (sum rule
`Σ_{|S|=s}W = #{ternary dark vectors with s nonzeros}` confirmed independently in every case):

| instance | regime | argmax structure | total mass vs annealed | structured share |
|---|---|---|---|---|
| `μ_16`, `D={1}`, `p=97` | supplied | `S = −S` at **every even `s`** | 443,841 vs 443,781 (**1.0001**) | 1.9% |
| `μ_16`, `D={1}`, `p=12289` | starved | `S = −S` at every even `s` | 7,073 vs 3,503 (**2.02**) | **92.8%** |
| `μ_16`, `D={1,2}`, `p=97` | starved | `μ_4`-cosets top the excess table (1176×) | 4,369 vs 4,575 (0.955) | 4.8% |
| `μ_32` classes, `D={1,3}`, `p=97` | starved, **odd channel** | **none — amorphous everywhere** | 4,833 vs 4,575 (1.056) | 2.0% |

**Verdict on the pre-registered test.** In the starved regime the answer is yes and sharp: at
`p = 12289` **every support with `W ≥ 4` is translation-symmetric**, and the entire non-crystalline
mass is 512 out of 7,073 — sitting *below* its own annealed expectation (3,502). Per-support
"excess ratios" of 10²–10³ do occur on amorphous supports, but they are **quantization, not mass**:
`W` is even, so a single accidental solution reads as a huge ratio against an annealed value of
`10^{−3}`. Aggregated per support size, no amorphous cell exceeds annealed by more than ~1.4×.

## 7. The primitive solved completely at `N = 16`, `D = {1}` — for every prime at once

Because `y_{j+8} = −y_j`, a (support, sign) pair is a ternary `u ∈ {0,±1}^{16}` and the demand
depends only on the difference `w_j = u_j − u_{j+8} ∈ {−2..2}`, `j = 0..7`, with multiplicity
`m(w_j) = 3,2,1` for `|w_j| = 0,1,2`. Hence

> `Σ_S W(S,{1}) = Σ_{w : Σ_j w_j y_j = 0} Π_j m(w_j)`, with `w = 0` contributing exactly
> `3^8 = 6561` — **that is the crystal**, and every other contribution needs `p | α_w`,
> `α_w = Σ_j w_j ζ_16^j`.

Since `1,ζ,…,ζ^7` is a ℤ-basis, `α_w = 0` only for `w = 0`: **there is no char-0 accident**, and
the entire accidental population is the `p`-divisibility statistics of a **fixed catalogue of
`5^8 = 390,625` algebraic integers of bounded height**. Computed: norms range `1 … 614,656 = 2^{19.23}`.

> **Height-threshold rigidity [computed, exact].** For every prime `p ≡ 1 mod 16` with
> `p > 614,656`, `W(S,{1})` equals the crystal count for **every** support `S`. No accidental
> solution exists at all.

**The accidental-mass curve.** Exact totals `T(p)` (matching the independent landscape run at
`p = 97` and `p = 12289` to the unit), and the norm-divisibility estimator over all 2,229 primes
`≡ 1 mod 16` below `2·10^5`:

| `p` band | 16–99 | 100–299 | 300–999 | 1k–3k | 3k–10k | 10k–30k | 30k–100k | 100k–200k |
|---|---|---|---|---|---|---|---|---|
| accidental / annealed | 0.83 | 0.98 | 0.94 | 0.87 | **0.64** | **0.375** | **0.115** | **0.017** |

**The annealed model is conservative in the starved regime, and increasingly so** — by a factor 60
at `p ~ 10^5`. Only 522 of 2,229 primes carry any accident at all.

**The mechanism, measured.** A prime can only be carried by a catalogue member of norm `≥ p`, and
those members carry the *least* combinatorial multiplicity: mean multiplicity falls from 837 at
norm `~2^0` to 1.8 at norm `~2^{19}`, with `corr(log₂ Norm, log₂ multiplicity) = −0.61`. **Energy
up, entropy down — the free-energy trade-off of `FREE_ENERGY_DEFECTS`, here as an exact finite
identity rather than a functional.** That anticorrelation, not the flat `1/p`, is the true accident
rate.

**And the program's excess prime is identified exactly.** At `p = 12289` the accidental mass is
carried by **16 catalogue members, all with `|w|`-profile `(1,1,1,1,1,2,2,2)` and norm exactly
12289** — i.e. `α_w` generates a prime above `p`. Their multiplicity sum is 512, and their support
size is `5·1 + 3·2 = 11`, reproducing the landscape's otherwise-mysterious `|S| = 11, W = 2` family
from a completely independent computation.

## 8. Where this leaves the attack

1. **The one lemma is now halved and sharpened.** D1 (odd channel) has no crystals: target = pure
   annealed. D2 (even channel) = annealed + `μ_d`-coset unions. Both are statements about `W`.
2. **Two whole method-classes are ruled out**, with the exact stalling point: absolute values give
   nothing, moments floor at `2^{s/2}`. The needed saving is arithmetic.
3. **The right formulation of the remaining problem is arithmetic-statistical, not classificatory:**
   *how often does a large prime divide a value of a bounded-height norm form?* At `N = 16` the
   answer is computed exactly and is **below** the annealed rate everywhere it matters. Proving a
   version of that inequality at prize scale — "accidental mass ≤ annealed" — is now the sharpest
   statement of the strip's open half, and it is a statement about heights and multiplicities, both
   of which the program can already bound separately.
4. **The scaling is honest and bad for the threshold, fine for the shape.** At general `N` the
   catalogue is `5^{N/2}` with norms `≤ N^{N/2}`, so the rigidity threshold `p > N^{N/2}` is
   `2^{19·2^{18}}` at prize scale — useless. The *structure* (crystal + finite bounded-height
   accident catalogue) is exact at every scale; only the constant is out of reach.

**Fences.** W1, W2, W3, W4, W5 and §5 are proved as stated and independently verified numerically;
W2's odd-demand form assumes `S` has no antipodal pair. The height-threshold rigidity at `N = 16`
is a finite computation (norms via complex products, rounding error `1.5·10^{−9}`, so the integer
values are certain); it is a theorem about `N = 16`, not about the prize. The accidental-mass curve
is exact for the listed primes and estimator-based (Galois-averaged, validated exactly at five
primes) for the sweep. Everything in §6 is `N = 16/32` census data. Nothing here bounds the strip:
the conditional lemmas D1/D2 remain open, and the strip remains open. HANDOFF untouched per
instruction.
