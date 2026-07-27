# `Ψ_m` to the hard point `m = n/2`: exact by meet-in-the-middle — and at `w = 2` it is **the pigeonhole floor**, to within 1 %

*2026-07-27. Direct enumeration dies at `n = 32` (`C(32,16) = 6.0×10⁸`); the blocks split cleanly, so
a 2-D FFT convolution over `F_p × F_p` gives the whole profile exactly, at six scales. The headline
is a **correction to my own framing one message earlier**: I was about to read the growth of `Ψ_m` as
bearing on `(R★)`. It does not. The growth is **forced by counting**, and `(R★)` is not at `w = 2`.
What the measurement does give is a clean quantitative no-go.*

---

## 1. Method, and why it is exact

`Ψ_m = max_z #{block-free m-subsets of μ_n with syndrome (e₁, p₂)}` (`w = 2`; blocks = the `n/4`
cosets of `μ_4`).

**The blocks split cleanly.** Partition `μ_n` into two halves, each a *union of whole blocks*; then
"contains a full block" is a per-half condition and

```text
      Ψ_m  =  max_z  Σ_k ( H_A[k] ⋆ H_B[m−k] )(z) ,
```

a convolution over the syndrome group, by a `p × p` real FFT. Only `2^{n/2}` subsets to enumerate.

`[TWO INDEPENDENT EXACTNESS CHECKS]`
- every `Ψ_m`, `m ⩽ 9`, matches the direct enumeration of `psi_growth_in_m.py` — `OK` at `m = 3…9`;
- the totals reproduce `15^{n/4}` **exactly** (`15⁴, 15⁸, 15¹⁰` at `n = 16, 32, 40`), since block-free
  ⟺ at most 3 from each of the `n/4` blocks.

---

## 2. `[MEASURED]` the profile, six scales

`n = 32`, `p = 1153`, `m = 0…24` (support ends at `3n/4 = 24` exactly):

```text
      1, 1, 1, 1, 2, 5, 7, 12, 32, 49, 87, 135, 224, 284, 341, 372, 355, 297, 218, 142, 96, 37, 18, 8, 3
```

| `n` | odd part | `p` | `Ψ(n/2)` | **pigeonhole floor** `N_bf(n/2)/p²` | **`Ψ/floor`** | peak `Ψ` | at `m` |
|---|---|---|---|---|---|---|---|
| 16 | 1 | 257 | 2 | 0.16 | **12.12** | 3 | 6 |
| 20 | 5 | 401 | 6 | 0.90 | **6.64** | 6 | 10 |
| 28 | 7 | 953 | 58 | 29.95 | **1.94** | 58 | 14 |
| 32 | 1 | 1153 | 355 | 284.36 | **1.25** | 372 | 15 |
| 40 | 5 | 1601 | 31 613 | 29 087.75 | **1.09** | 34 572 | 19 |
| 44 | 11 | 2069 | 248 518 | 246 496.38 | **1.01** | 272 191 | 21 |

**Three exact structural facts.** Support is exactly `m ⩽ 3n/4` (at most 3 per block) — the whole
large-`m` tail is empty by definition. `Ψ` peaks at `m = n/2` or `n/2 − 1`, confirming the corpus's
identification of the hard point on the nose. Prime-to-prime variation is ~15 % (`n = 32`: `372` vs
`441` at `p = 1217`), so `Ψ` is not a hot-prime phenomenon.

---

## 3. `[THE CORRECTION]` the growth is pigeonhole-forced, and `(R★)` is not at `w = 2`

One message earlier I wrote that `Ψ_m = 1,2,5,7,12,32,49` "if geometric would bear directly on
`(R★)`'s *uniformly in `m`*". **Both halves of that are wrong.**

**(a) The growth is forced by counting.** There are `15^{n/4}` block-free subsets and only `p² ≍ n⁴`
syndromes, so `Ψ_max ⩾ 15^{n/4}/((n+1)p²)` — exponential, unconditionally, with no structure
involved. And the measurement shows the bound is **attained**:

> ### `Ψ(n/2) / floor` `= 12.12 → 6.64 → 1.94 → 1.25 → 1.09 → 1.01` across `n = 16, 20, 28, 32, 40, 44`
> — monotone to `1`, across **three different odd parts**.
>
> **At `w = 2` the syndrome map equidistributes on block-free `m`-subsets at `m = Θ(n)`.**
> `Ψ_m` is the trivial average, to within 1 %.

**(b) `(R★)` is not at `w = 2`.** In `(R★)`, `d₀` is the least power of two exceeding `w` and
`B = n/d₀ ≈ 1/(2γ)`; at `γ ≍ 1/log n` that is `d₀ ≈ 2n/log n`, so **`w` grows like `n/log n`**. The
syndrome space is then `p^w ≈ 2^{4n}`, vastly larger than the `2^n` subsets, the generic count is
`≪ 1`, and `poly(n)` is a meaningful claim. **My `w = 2` object is the Conj:SA syndrome, not the C1
syndrome, and it says nothing about `(R★)`.**

`[NOTHING IS REFUTED — and I nearly claimed otherwise]` This is the second time this session that a
model of mine was corrected by my own follow-up measurement, and the third time the correct unit or
parameter was the whole issue. The pattern is worth more than the individual results.

---

## 4. `[WHAT IT DOES GIVE — a quantitative no-go]`

> ### At `w = 2` and `m = Θ(n)`, `Ψ_m = (1 + o(1))·N_bf(m)/p²`. The `w = 2` syndrome carries
> **no information whatsoever** about which block-free `m`-subsets occur.

So any route to `Λ_max` that goes through the `w = 2` syndrome dies **by pigeonhole** at `m = Θ(n)`,
and the measurement says exactly how fast the information vanishes: the excess over trivial falls
`12× → 1.01×` between `n = 16` and `n = 44`.

This is an independent, quantitative confirmation — from the `w` side rather than the `m` side — of
why C1 needs `w = Θ(n/log n)`. It also sharpens `GAP.SA.TO.C1`: it is not merely that `Exc` is `ℓ²`
and `Λ_max` is `ℓ^∞`; **at `m = Θ(n)` the `w = 2` syndrome is saturated, so even the `ℓ^∞` version of
the `w = 2` statement is vacuous.**

`[AND IT PRICES THE CAP THEOREM]` The `m`-uniform shape cap of
`the_cap_transports_in_m_as_a_reformulation.md` is a `w = 2` statement. It is exact, and it is
reformulation number ten — but §3 above shows the object it reformulates is *information-free* at
`m = Θ(n)`. So the cap should be carried forward to growing `w`, or not at all.

---

## 5. Status

| item | tag |
|---|---|
| meet-in-the-middle over `F_p × F_p` works because **blocks split cleanly**; only `2^{n/2}` subsets | **[THM]** |
| exact: matches direct enumeration at `m ⩽ 9`; totals reproduce `15^{n/4}` at every `n` | **[VERIFIED ×2]** |
| **full `Ψ_m` profile to `m = n`, six scales `n = 16, 20, 28, 32, 40, 44`** | **[MEASURED]** |
| support exactly `m ⩽ 3n/4`; peak at `m = n/2` or `n/2−1` — **the hard point confirmed** | **[THM + MEASURED]** |
| prime-to-prime variation ≈ 15 % — not a hot-prime phenomenon | **[MEASURED]** |
| **`[CORRECTS MY PREVIOUS MESSAGE]` the exponential growth is pigeonhole-forced, not structural** | **[CORRECTION]** |
| **`Ψ(n/2)/floor = 12.12 → 6.64 → 1.94 → 1.25 → 1.09 → 1.01`, monotone to 1, three odd parts** | **[MEASURED — the finding]** |
| **`(R★)` has `w ≈ 2n/log n`, not `w = 2`** — my object was the Conj:SA syndrome | **[CORRECTION]** |
| ⟹ **at `w = 2`, `m = Θ(n)`, the syndrome is saturated: any route through it dies by pigeonhole** | **[DERIV — the no-go]** |
| ⟹ sharpens `GAP.SA.TO.C1`: even the `ℓ^∞` form of the `w = 2` statement is vacuous at `m = Θ(n)` | **[DERIV]** |
| ⟹ the `m`-uniform shape cap must be carried to growing `w`, or it is priced at zero | **[NEXT]** |
