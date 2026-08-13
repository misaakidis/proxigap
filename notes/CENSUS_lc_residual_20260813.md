# CENSUS — Games-Chan, unpaired size, Stickelberger leftover
**2026-08-13.** Experiment: `experiments/lc_residual_20260813.py`. Domain `n = 16`.
Cells `(p,h) ∈ {(17,1),(17,2),(97,1),(97,2),(193,1),(641,1)}`. Exhaustive: every
`A ⊂ μ_n` with `Φ_h(A) = 0`, split crystal (`μ_M`-coset unions, `M = 2^{⌈log₂(h+1)⌉}`)
vs residual. Three measurements from `INSPIRE_five_fields`.

---

## Headline

| prediction | at `n = 16` |
|---|---|
| **GC.** residual ⇒ `LC_2 ≥ n/2` | **holds on every residual** (vacuous when residual is empty) |
| **St.** leftover of `d₁(A)` after stripping `p` is a power of 2 | **false** — leftover is another split prime of the same `n` |
| **Pol.** residual unpaired size is `o(n)` | **false at this scale** — `s/n = Θ(1)`, median `≈ 0.25`; as `p` grows, `s/n` *increases* until residual vanishes |

Proposition U′ is confirmed: no residual with unpaired size `1` or `2`. Smallest `s` is `3`.

---

## Table

```
 p    h  M     N  cryst   res   GC≥n/2   s hist                    St leftover     LC₂ min/med
 17   1  2  3855    255  3600  3600/3600  3:1024 4:1280 5:768 …8:16  yes=3568 no=32   9/16
 17   2  4   223     15   208   208/208   3:96 4:64 6:32 8:16       yes=208  no=0    9/15
 97   1  2   735    255   480   480/480   4:256 5:128 6:64 7:32     yes=448  no=32  14/15
 97   2  4    15     15     0   —         —                        —               —
193   1  2   447    255   192   192/192   5:128 6:64               yes=192  no=0   14/16
641   1  2   255    255     0   —         —                        —               —
```

Crystal counts match Theorem A: `h=1 ⇒ M=2 ⇒ 2^{n/M}−1 = 255`; `h=2 ⇒ M=4 ⇒ 15`.
At `p = 641` (and at `p = 97`, `h = 2`) residual is empty — only crystals. Height /
GV regime.

---

## Stickelberger: leftover is the *other* split prime

The 32 failures at `(17,1)` and the 32 at `(97,1)` are the same integer family:

```text
    d₁(A)  =  1649  =  17 × 97.
```

At `p = 17` the leftover is `97`; at `p = 97` the leftover is `17`. All 32 are
rotations of a weight-`7` 7-set and a weight-`9` 9-set, `s = 7`, `LC_2 = 16` (full
binary complexity). Example:

```text
    A = {0,1,3,4,5,7,10} ⊂ ℤ/16,   |A| = 7,   d₁ = 1649.
```

This is PFREE on the residual: vanishing at a split prime does not force the rest of
the norm to be a power of 2. The rest is another prize-admissible prime `q ≡ 1 (mod n)`.
Identity 4 / Chebotarev already named this — one integer configuration, two fibres.

`targetE_stickelberger_route.md` killed Stickelberger valuations for the *annealed*
excess (`𝔭`-adic unit). This census kills the residual-side hope that “leftover of
`𝒩(Â(1))` is 2-smooth”. Do not retry.

---

## Polarisation: more folded than random, still linear in `n`

Unpaired fraction among residual:

| `(p,h)` | min `s/n` | med | max |
|---|---|---|---|
| `(17,1)` | 0.188 (`s=3`) | 0.250 | 0.500 |
| `(17,2)` | 0.188 | 0.250 | 0.500 |
| `(97,1)` | 0.250 | 0.250 | 0.438 |
| `(193,1)` | 0.312 | 0.312 | 0.375 |

A random weight-`n/2` set has unpaired fraction `≈ 1/2`. Residual is *more* folded
(median `1/4`). That is the opposite of “supported on unpolarised `o(n)` bits”.

Worse for the polarisation finish: as `p` grows toward the prize, min `s/n` **rises**
(`0.188 → 0.250 → 0.312`) until residual is empty. Large `p` kills small-`s` residual
first (degree 3 / height). What survives into the strip is medium-to-large unpaired
size, not a vanishing unpolarised set. Polarisation-then-D3 does not match the
fibres.

`n = 16` cannot see a true `o(n)` asymptotic, but the trend with `p` is already the
wrong direction.

---

## Games-Chan / Lemma GC

Every residual at every cell has `LC_2 ≥ n/2 = 8`. In fact the minimum is strictly
larger: `9` at `p = 17`, `14` at `p = 97` and `p = 193`. As `p` grows, residual
`LC_2` drifts toward `n` (full complexity) until residual vanishes.

This is Proposition U′ plus Games-Chan: unpaired at the first fold ⇒ `LC_2 ≥ n/2`.
Empirically sharp enough to keep, and already elementary.

Lemma LC of `INSPIRE` §7, stated as emptiness, is **false** at `n = 16`: thousands
of sequences satisfy `LC_2 ≥ n/2` and `LC_p ≤ n−h`. Stated as `n^{O(1)}` count it
is not tested (`3600` vs `16^3 = 4096` is compatible with a cubic). The prize is a
count, not emptiness.

---

## What this does to the elementary chain

The last line of `PROOFCHAIN_elementary` stays:

```text
    minimal P_U, deg ≥ 4, large excess, gcd(P_U(x), P_U(−x)) = 1, gap h.
```

- Stickelberger is not a next move.
- Polarisation is not a next move (not at this scale, and the `p`-trend is wrong).
- Games-Chan is already Proposition U′; keep it as a name, not a new lemma.
- Degree 3 (`s = 3`) is the 1024-cell at `(17,1)`; closed by GV as in the chain.

The remaining cell is still a lacunary recurrence of period `n`. The census says it
is populated, that its support is a positive fraction of `μ_n`, and that its
discriminant is divisible by more than one split prime.
