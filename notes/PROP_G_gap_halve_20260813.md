# Proposition G — the gap halves under squaring
**2026-08-13.** Next elementary identity on the last line of
`PROOFCHAIN_elementary`. Experiment: `experiments/gap_halve_20260813.py`.
This is not the antipodal fold of §1 (that involution is spent: `gcd(P,P(−x))=1`).
It is the *next* involution, on the squared roots.

---

## The identity  **[ELEM]**

Let `P ∈ 𝔽_p[x]` be monic, `P | x^n−1`, `n=2^b`, `gcd(P(x), P(−x))=1`, and
`e_1(P)=⋯=e_h(P)=0`. Write `s = deg P` and `A ⊂ μ_n` for the roots. No antipodes,
so `a ↦ a^2` is injective on `A`. Define the monic `G` by

```text
    P(x) P(−x)  =  (−1)^s G(x^2).
```

Then:

1. `G | y^{n/2}−1`, `deg G = s`, `G` squarefree.
2. `p_k(G) = p_{2k}(A)` for every `k`.
3. Hence `e_1(G)=⋯=e_{⌊h/2⌋}(G)=0` (Newton, `char > h`).

*Proof.* (1) `(a^2)^{n/2}=a^n=1`; injectivity gives the degree. (2) the roots of
`G` are `{a^2 : a∈A}`. (3) `p_1(A)=⋯=p_h(A)=0` includes the even moments
`p_2,p_4,…,p_{2⌊h/2⌋}`. □

Coefficient form, without roots: `P(x)=x^s+f(x)` with `deg f ≤ s−h−1`, so
`P(x)P(−x)=(−1)^s x^{2s} +` terms of degree `≤ 2s−h−1`. Only even degrees appear,
and the coefficients of `y^{s−1},…,y^{s−⌊h/2⌋}` in `G` vanish.

This is the even-frequency half of the gap, pushed forward along Kummer `x ↦ x^2`.
It is *not* the fold identity of `FoldIdentity.lean` (that identity is the even
*branch*, `G(y)=K(y^2)`, used in (E) below).

---

## U′ on `G`: three branches  **[ELEM]**

`G` is a gap-`⌊h/2⌋` divisor of `y^{n/2}−1`. Proposition U′ applies:

| branch | meaning on `A` | gap / degree |
|---|---|---|
| **(U)** `gcd(G(y),G(−y))=1` | no two of `A` differ by a 4th root of unity | gap halves, degree stays |
| **(E)** `G(y)=K(y^2)` | `A` is a union of order-4 pairs `{a, ia}` (not 4-cycles: `−a∉A`) | degree halves; odd moments of `G` automatic; `p_{2j}(G)=2 p_j(K)`, so `K` has gap `⌊h/4⌋` |
| **(M)** mixed | some order-4 pairs and an unpaired `G_U` | `e_1` transfers to `G_U`; higher gap mixes with the paired part |

**(U) iterated `r=⌊log₂ h⌋` times** forces `s ≤ n/2^r ≈ n/h`. At `r_E`,
`n·H₂(δ)=h·log₂ p` (`SBpp` §1), so `n/h = log₂ p / H₂(δ) < 256` at the prize
(`p<2^{256}`, `δ≈1/2`). Minimum weight is `h+1 ≈ 4113` at `n=2^{20}`, `ρ=1/2`.
`s ≤ 255 < h+1`. Empty. Residual cannot stay unpaired down the 2-tower for
`log₂ h` steps.

**(E) iterated** is Theorem A: each even step is a crystal fold, gap and degree
both divide by 2, until the gap is consumed at `M=2^{⌈log₂(h+1)⌉}`.

**(M) is the remaining cell.** The antipodal fold mixed in exactly this way at
level 1, and only `e_1` survived on `P_U`. Here the same mixing happens at the
first 2-level `r` where doubling collides but does not take the whole set.

---

## Census at `n=16`  (`gap_halve_20260813.py`)

`G`-gap holds on every fully unpaired residual (0 failures). Most of what the
previous census called “residual” still has antipodal pairs; the true `P=P_U`
cell is smaller (`384/3600` at `(17,1)`, `32/208` at `(17,2)`).

On that cell, U′ on `G`:

```
 p    h  P=P_U   G unp / even / mix     |G unp|         |G even|        |G mix|
 17   1    384    32 / 32 / 320        3:16 4:16       6:16 8:16       3–7 bulk
 17   2     32     0 / 32 / 0          —               6:16 8:16       —
 97   1     64     0 /  0 / 64         —               —               4–7
193   1     32     0 /  0 / 32         —               —               5–6
```

- **(U) at `h=1`:** 32 locators, degrees 3 and 4. Degree 3 is GV; degree 4 has
  excess 3, inside D3. At `p≥97`, (U) is empty.
- **(E) at `h=2`:** the entire `P=P_U` cell. Inherited gap `⌊2/2⌋=1` is automatic
  on an even `G`, so `K` on `μ_4` has gap 0. No further descent. 32 solutions,
  degrees 6 and 8, lifts of 3- and 4-subsets of `μ_4`.
- **(M) at `h=1`:** the bulk (320 at `p=17`; *all* of the cell at `p=97,193`).
  `G` has no gap (`⌊1/2⌋=0`), so `G_U` is unconstrained by U′. This is why `h=1`
  accidentals are large: the first squaring inherits nothing.
- **(M) at `h=2`:** empty at `n=16`. `G` has `e_1=0`, mixed would force
  `deg G_U≥3` with `e_1(G_U)=0`; it does not occur in this cell.

Collision depth: almost everything collides at `r=2` (order 4). The 32 (U) at
`(17,1)` collide at `r=3`. Nobody is injective for `⌊log₂ h⌋` steps except the
vacuous `h=2, r*=1` case (unpaired at level 1 is the hypothesis).

---

## What this does to the last line

The previous last line was “minimal unpaired `P_U`, deg `≥4`, large excess”.
After G:

```text
  unpaired P, gap h
    ──G──►   G on μ_{n/2}, deg = deg P, gap ⌊h/2⌋           [ELEM]
    ──U′──►  (U) recurse until r = log₂ h  →  empty on the strip
             (E) crystal fold                →  Theorem A
             (M) mixed at the first collision
                 G = H(y^2) G_U, deg G_U ≥ 3, e₁(G_U)=0,
                 higher gap mixed                             [OPEN]
```

The open cell is **mixed at some 2-level `r < log₂ h`**, not “large unpaired
degree”. Folding `P` against `P(−x)` a second time is still forbidden (`gcd=1`).
Folding the *square* against its own antipodes is the next identity, and it
leaves mixed as the only residual branch.

Do not claim mixed is empty for large `h` from the `n=16, h=2` zero. That cell
is small. The prize is a bound on mixed locators, with the convolution of the
paired part into the higher `e_k` as the remaining identity.
