# The refined bound clears Target E numerically — and it is not circular

*2026-07-20. Follows `targetE_crude_bound.md`, which showed that dropping the
whole diagonal overshoots Target E's requirement by `n^{1/3}`, and identified what
a refinement must recover. **The named refinement works**, with margin that grows.
This is a measurement, not a proof, and §4 says exactly what remains.*

---

## The refinement

For a **diagonal** pair (`t'` a permutation of `t`) the completion `ε' = ε`
always matches, giving exactly `2^κ` trivial completions. So

    ∑_{diag} S  =  2^κ·D  +  (accidental diagonal),      D = ∑_c m_c²,

where `D` is the ordered diagonal-pair count — pure combinatorics, no arithmetic:

    D = 36·C(h,3) + 9h(h−1) + h        (κ = 3)

*(reproduces the measured `2528` at `h=8` and `22336` at `h=16` exactly).*

Hence the **refined bound**, subtracting only that explicit leading term:

    LO  ≤  ( ∑_{Sol} S − 2^κ·D ) / (4^κ·|Sol_nd|)

`∑_{Sol}S` is exactly character-computable; `2^κD` is combinatorial. **No
difference of two near-equal character sums**, so §17's circularity does not
apply.

## Result on the critical line `s ≈ √p`

Three primes nearest `n²` per `n` (`experiments/targetE_refined_bound.py`):

| `n` | `2^κD` | `∑_{Sol}S` | residual | `C` crude | **`C` refined** |
|---|---|---|---|---|---|
| 16 | 20 224 | 22 336–22 480 | 2 112–2 256 | 2.15–2.17 | **0.204, 0.204, 0.218** |
| 32 | 178 688 | 187 520–192 128 | 8 832–13 440 | 2.61–3.09 | **0.123, 0.142, 0.216** |
| 64 | 1 500 160 | 1 536 256–1 540 864 | 36 096–40 704 | 3.56–4.22 | **0.084, 0.112, 0.098** |
| 128 | 12 290 048 | 12 445 184–12 486 656 | 155 136–196 608 | 4.24–4.43 | **0.067, 0.053, 0.060** |

Means: `0.2087 → 0.1603 → 0.0980 → 0.0600`; ratios `0.77, 0.61, 0.61`.

    fitted slope  log C / log n  =  −0.599        ⟹   C_refined ≍ n^{−0.6}

> **The refined bound gives `LO ≲ n^{−1.6}`. Target E needs `LO ≤ C/n = n^{−1}`.
> It clears the requirement, with margin growing like `n^{−0.6}`.**

Compare: the crude bound *grew* as `n^{+1/3}` and fell short. Subtracting one
explicit combinatorial term flips the exponent by `≈ 0.93`.

## What the residual actually measures

`residual = ∑_{Sol}S − 2^κD = (accidental diagonal) + ∑_{Sol,nd}S`, and at these
points `∑_{Sol,nd}S` is `0` or tiny (the finiteness phenomenon of
`deltaN_finiteness.md`). **So the residual is essentially the accidental
diagonal.** The bound is valid — `residual ≥ ∑_{Sol,nd}S` always — and the
content of the measurement is: *the accidental diagonal is itself small enough
that using it as an upper bound still clears `n^{−1}`.* That is a real statement,
and it is the one being tested; it is not a measurement of `LO` itself.

## What remains, to make this a proof

The bound is now a chain of two explicit quantities, so a proof needs:

1. **An upper bound on `∑_{Sol}S = h^{2κ}(4^κ/p²)∑_{u,v}|A(u,v)|^{2κ}`** matching
   the measured values — a Weil/Deligne-type estimate on
   `A(u,v) = E_{r∈R}[cos(2πur/p)e_p(vr²)]`, which is a one-variable character sum
   over a transversal with a quadratic phase.
2. **A lower bound on `|Sol_nd|`** — a counting statement about the even system,
   no arithmetic subtlety expected.
3. Confirmation of the `n^{−0.6}` trend at `n = 256, 512` on non-Fermat primes.

Item 1 is the substance. It is a **single-sum** estimate, not a joint
equidistribution or mixing statement — which is what makes this different from
Layer 2 and from `δ_N`.

## Honest status

`[MEASURED]`, 12 informative rows, four values of `n`, exponent fitted over
`n = 16…128`. **Not a proof.** But the reduction is clean: Target E now follows
from one character-sum upper bound plus one counting lower bound, with `n^{0.6}`
of slack — where three days ago the same core required a sharp annealed-level
statement by a route since shown circular.
