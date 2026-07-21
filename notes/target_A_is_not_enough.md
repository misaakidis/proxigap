# Target A would close fixed `m` — not the challenge. What is actually missing.

*2026-07-21. A correction to `RESIDUE_FINAL_FORM.md` §3 and `PROOF_STRATEGY.md` §3, which name
"bound `#(V ∩ H^r)` for `dim ≥ 2`" as the missing input. That is **necessary for fixed `m` and
nowhere near sufficient for the challenge**, because at challenge parameters the variety has
dimension `Θ(n)`. The sharper statement of what is missing follows from looking at where the
polynomial method actually succeeds.*

---

## 1. The dimension at challenge parameters

`V_{m,w}` has `dim = m − 1 − w` **[THM, Hilbert series verified]**. With `m = μn`, `w = γn`:

| `n` | `μ` | `γ` | `m` | `w` | **`dim V`** |
|---|---|---|---|---|---|
| `2^10` | 0.5 | 1/8 | 512 | 128 | **383** |
| `2^16` | 0.5 | 1/8 | 32 768 | 8 192 | **24 575** |
| `2^20` | 0.5 | 1/8 | 524 288 | 131 072 | **393 215** |
| `2^20` | 0.5 | 1/16 | 524 288 | 65 536 | **458 751** |

```
    dim V  =  (μ − γ)·n − 1  =  Θ(n) .
```

> **Target A asks for `dim ≥ 2`. The challenge needs `dim = Θ(n)`.** Solving Target A in full
> would close each *fixed* `m ≥ 5` and leave the challenge untouched — `m`-uniformity is not a
> further refinement of the same question, it is a different question.

This is the dimension-side view of what `sporadic_variety_m5_m6.md` found from the degree side
(the criterion `d² < (m−1)/2`, satisfied only at `m = 4`). Two independent routes to the same
verdict: **the variety encoding is capped at fixed small `m`.**

## 2. Where the polynomial method actually succeeds — few variables, high degree

The successful instances do **not** count points on high-dimensional varieties:

| method | encoding | variables | degree |
|---|---|---|---|
| Guruswami–Sudan list decoding | `Q(X,Y)` vanishing on received points, each close codeword a factor | **2** | `≈ √(kn)` — grows with `n` |
| GUV / Parvaresh–Vardy condenser | `Q(Y,Z_1,…,Z_m)`, collapsed to **univariate** `Q''(Z)` via `Z_i ↦ Z^{h^i}` | **1** after collapse | `h^m − 1` |
| Stepanov's method generally | auxiliary polynomial with prescribed high-order vanishing | **1–2** | large |
| **our (R7) variety** | points of `V_{m,w}` on `μ_n^{m−1}` | **`Θ(n)`** | `w!` |

> The polynomial method's habitat is **few variables of high degree**. Our variety formulation is
> **many variables of low degree** — the wrong encoding, which is why it caps at `m = 4` and why
> Target A, even if solved, does not scale.

## 3. So what is actually missing

Not a point-count theorem. **An encoding.**

> **Missing input (sharpened): an auxiliary-polynomial construction for (R★) in `O(1)` variables
> of controlled degree, such that each block-free `M` in a fibre forces a factor (or a root), so
> that a degree count bounds the fibre.**

Two things are known about why we do not have one:

- **The natural attempt reproduces Johnson.** All `σ_M` for `M` in a fibre divide `X^n − 1`, so
  one might bound the fibre by degree. But they are not coprime — `(R4)` gives
  `deg gcd(σ_M, σ_{M'}) ≤ m − w − 1` — and using only that is a **distance-only** argument, which
  we proved caps exactly at Johnson (`GV = Johnson`). The obvious low-variable encoding is
  therefore already spent.
- **GUV's encoding is unavailable to us.** Their collapse to univariate requires the
  Parvaresh–Vardy relation `f_i = f^{h^i}`, which RS definitionally lacks
  (`GUV_technique_dissected.md`). Frobenius does not substitute: `p_{pj} = p_j^p` holds, but
  `p ≈ n²` puts `pj` outside the window `j ≤ w = γn` for every `j`. The fold `p_{2j}(M) = p_j(M²)`
  relates `j` to `2j` but is domain-squaring, not a power map, so it yields no monomial-injective
  substitution.

## 4. Corrected statement of the residue's requirement

`RESIDUE_FINAL_FORM.md` §3 should be read as:

- **For fixed `m`:** the missing input is Target A (`dim ≥ 2` subgroup-grid counts, `[NOT FOUND]`).
  This closes each `m` separately and is a genuine, self-contained open problem.
- **For the challenge (`m = μn`):** Target A is **not** the missing input. The missing input is a
  low-variable, high-degree auxiliary-polynomial encoding of the block-free count — the analogue
  of what interpolation gives Guruswami–Sudan and what the PV relation gives GUV. **We do not have
  one, and the two obvious candidates are spent** (distance-only → Johnson; PV relation → absent
  from RS).

That is a more honest and more actionable statement than "solve a hard problem in arithmetic
geometry": it says the obstruction is representational, names the two encodings that fail, and
says what a working one would have to do.

## 5. Net

- `dim V = Θ(n)` at challenge parameters **[VERIFIED]** — Target A closes fixed `m` only.
- The variety route is capped at `m = 4`, now confirmed from the dimension side as well as the
  degree side.
- **The real missing input is an encoding, not a point count.** Few variables, high degree, each
  block-free fibre element forcing a factor.
- Both obvious encodings are exhausted: distance-only caps at Johnson (proved); the PV collapse
  needs a relation RS does not have (verified at source).
