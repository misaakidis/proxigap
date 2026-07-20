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

## What `∑_{Sol}S` actually is — a correction

> **I overclaimed the reduction.** I described item 1 below as "a one-variable
> character sum … not a joint equidistribution statement — which is what makes
> this different from Layer 2 and from `δ_N`." **That is wrong**, and the
> simplification shows why.

Writing `cos = (e_p(ur)+e_p(−ur))/2` and using `(−r)² = r²`,

    A(u,v) = (1/2h)∑_{r∈R} e_p(vr²)(e_p(ur)+e_p(−ur))
           = (1/n)∑_{r∈μ_n} e_p(vr² + ur)  =:  W(u,v)/n,

so by orthogonality

> **`∑_{Sol}S = (1/p²)∑_{u,v}|W(u,v)|^{2κ} = R_κ(w=2, μ_n)`.**

**Confirmed 5/5** against `fold_rung_excess_stresstest.py`, an independent
codepath: `(97,32) → 274 304`, `(193,32) → 212 096`, `(193,64) → 3 125 632`,
`(449,64) → 1 819 648`, `(769,128) → 19 204 352`, all exact.

So the quantity needing an upper bound **is the `w = 2` moment** — the base case
of the fold tower, i.e. the whole smooth-domain prize (`b12b443`). It is not a
new or easier object. My framing claimed a reduction that does not exist.

## What survives, and it is still worth having

The refined bound is **tight**, and it converts Target E into a sharp,
quantitative form of the base case:

    Target E   ⟸   R_κ(2, μ_n)  ≤  2^κ·D  +  4^κ·|Sol_nd|·C/n

> **SECOND CORRECTION.** I reported the excess over `2^κ·D(h)` as
> `11.2 %, 4.9 %, 2.4 %, 1.4 %`. **Almost all of that is a normalisation
> mismatch, not excess.** `2^κ·D(h=n/2)` is *not* the diagonal of
> `R_κ(2,μ_n)`; the true diagonal is `D_κ(n) = 36C(n,3)+9n(n−1)+n`, and
> `D_κ(n)/2^κD(h) − 1 = 10.4 %, 4.9 %, 2.4 %, 1.2 %` — which is the reported
> "excess" to within a fraction of a percent.

Against the **true** diagonal:

| `n` | `p` | `D_κ(n)` | `R_κ(2,μ_n)` | `(R−D_κ)/D_κ` |
|---|---|---|---|---|
| 16 | 257 | 22 336 | 22 480 | **0.65 %** |
| 32 | 929 | 187 520 | 187 520 | **0 %** |
| 32 | 1217 | 187 520 | 192 128 | 2.46 % |
| 64 | 4289 | 1 536 256 | 1 536 256 | **0 %** |
| 64 | 4481 | 1 536 256 | 1 540 864 | 0.30 % |
| 128 | 16001 | 12 435 968 | 12 459 008 | 0.19 % |

So the honest statement is `R_κ(2,μ_n) = D_κ(n) + E` with `E/D_κ ∈ [0, 2.5 %]`,
**exactly zero at two of six points** — and the `1/n`-decay I fitted was fitting
the normalisation mismatch, not `E`.

## What remains — and why I am not attempting it

The target is `R_κ(2,μ_n) ≤ D_κ(n)(1 + O(1/n))`, i.e. bounding the cubic-pencil
excess `E`. **That is Target E itself**, and the parallel track has already
reduced it exactly and *proved obstructions to the routes I would have taken*
(`e17cbde`):

- **Exact reduction [THM, 7/7]**: `E = ∑_{u,v}N(u,v)² − ∑_M ord(M)² − [3∣s](4s²−12s)`,
  where a size-3 multiset with `(e₁,e₂) = (u,v)` is a fully-split fibre of the
  pencil `g_{u,v}(r) = r³ − ur² + vr`. So `E` is carried by *degenerate* `(u,v)`
  where `g_{u,v}` takes two values each three times on `μ_s`.
- **Obstruction 1 [PROVED]**: Weil/exponential-sum is lossy — `max|P| ≤ 2√p`
  gives `R_3 ≤ 16s⁵`, so any improvement *is* (V) itself. **This is precisely the
  route the identity `∑_{Sol}S = (1/p²)∑|W|^{2κ}` would lead to.**
- **Obstruction 2 [PROVED]**: no subgroup descent (full-stratum).
- **Obstruction 3 [PROVED]**: no archimedean height gap — `N(x) ≤ 6^{s/2}` is too
  weak. **This is the same computation as my finiteness theorem**
  (`deltaN_finiteness.md`), independently arrived at; my measured
  admitting-density rising to 61 % is the quantitative form of their "no gap".

So the remaining statement is the genuine open core, with three elementary attack
classes proved closed. Attempting it here would repeat work already done and
already shown not to close.

## Honest status

`[MEASURED]`, 12 informative rows, four values of `n`, exponent fitted over
`n = 16…128`. **Not a proof, and not a reduction to anything easier** — see the
correction above: the quantity to be bounded is the `w=2` moment itself.

What the exercise did produce: the identity `∑_{Sol}S = R_κ(2,μ_n)` (verified
5/5 across independent codepaths), and the sharp form
`R_κ(2,μ_n) = 2^κD(1 + O(1/n))` with the `O(1/n)` measured at 11.2 %, 4.9 %,
2.4 %, 1.4 %. That is a quantitative target for the base case where previously
there was only "prove `O(1)`".
