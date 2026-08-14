# M=32 audit and cross-field γ-matching — run 2026-08-14

Registered in `notes/FUNDAMENTALS_BRAINSTORM_20260814.md`. Scripts
`experiments/accident_spectrum_m32_20260814.py`,
`experiments/gamma_crossfield_20260814.py`. Data
`notes/data_accident_spectrum_m32.txt` / `.json`,
`notes/data_gamma_crossfield.txt`. Prize not proved.

---

## M=32 audit — C2 at a second cell, and the gap law

Catalogue: `3^{16} = 43,046,721` ternary vectors, 47,929 distinct `|Norm|`,
max `|Norm| = 2,311,094,272 = 2^{31.11}` (the crude `16^{16} = 2^{64}` bound
is not close: embeddings do not saturate). Exact-vs-float self-check: 0
mismatches. One zero vector, as the power basis predicts.

| pre-registered | result |
|---|---|
| **H1** specimen `262337` in the spectrum | **True.** `A = 8192 = 64·128`, matching laptop EXP3. |
| **H2** shallow gap: `P_max` within a small multiple of 262337 | **Refuted.** `P_max = 1,568,247,649 = 2^{30.547}`, ratio 5978. Also not deep (`2^{64}`). `P_max` tracks `max\|Norm\|`. |
| **H3** `A(p)` multiple of 64, matches `W−65536` | **Match 10/10.** Multiples of 64 at the sparse primes (262337, `P_max`); at small `p` the count is a multiple of 32, not 64 (gas, many overlapping orbits). |
| **H4** closure for `p > P_max` | **True**, and the control `1,568,247,937` has `A = 0`. |

**The gap law, measured.** M=16 was a hard cut: 11 primes, density 0 above
`2^{10}`. M=32 is a **decaying tail**, not a handful of impurities.

- Below crossover `p ≤ 2^{16}`: density **1.000** — every admissible prime
  divides some catalogue norm (this *is* the gas).
- Above crossover: 22,783 primes, density 0.997 at `2^{16}` down to 7 primes
  in `[2^{30}, 2^{31})` and **0** above `2^{31}`.
- Finiteness still holds (`P_max` finite, control empty). The impurity-band
  metaphor from M=16 does **not** scale as a tiny list. `P_max(M)` follows
  catalogue height (`~2^{31}` here, random-walk of 16 embeddings), not the
  crude `M^{φ(M)/2}` saturation bound.

Cell `(32,1)` is closed for all fields: `W = 65536` exactly for every
`p > 1,568,247,649` with `p ≡ 1 (mod 32)`.

---

## Cross-field γ-matching — C4

Same cell as E4: `n=16`, `k=2`, `t=11`. Pencils `(9,4)`, `(8,5)`, `(13,4)`.
Fields `97, 193, 577, 673` (all `≡ 1 (mod 96)`).

| pre-registered | result |
|---|---|
| **H_match** exponent sets equal up to `(ℤ/96ℤ)*` | **Partial.** `(13,4)`: True at all four fields, identical list `[0,6,…,90]`, `u=1`. `(9,4)` and `(8,5)`: True 97↔673 (`u ≡ 5 (mod 6)`), **False** at 193 and 577 — those γ have order `p−1`, not 96, so they are not in `μ_96`. |
| **H_pin** some `u ≡ 1 (mod 16)` | Same split: True for `(13,4)` everywhere and for `(9,4)`/`(8,5)` at 97↔673 (`u ∈ {17,65}`); False at 193/577 for the same reason. |
| **H_ratio** pairwise differences equal | Same split. |
| **H_harvest** hybrid matches | **False**, as registered. 24 vs 25 bad γ, Galois match empty. Halo is not catalogue-valued. |

**The statement that actually holds at every field**, including 193 (where the
`μ_96` encoding dies): nonzero skeleton bad γ form a **single `μ_16`-coset**
(all pairwise ratios land in `μ_16`).

- `(13,4)`: the coset is `μ_16` itself (contains 1). The same 16 domain points
  at every prime — strongest possible catalogue match.
- `(9,4)` and `(8,5)`: a nontrivial coset of `μ_16`, plus `γ = 0`. The
  representative depends on the field; 97 and 673 identify it through
  `Gal(ℚ(ζ_96)/ℚ(ζ_16))`.

C4's skeleton claim is **supported**: incidence γ's are values of a
field-independent cyclotomic list (a `μ_16`-coset). C5's harvest extension is
**not**.

---

## What this does not do

Neither run is the prize. The M=32 closure is one model cell `(W(32,1,p))`,
not a line of the code. The γ-match is at `n=16, k=2, t=11`, three skeleton
pencils. Transfer to `(j,h,level)` is still C3.
