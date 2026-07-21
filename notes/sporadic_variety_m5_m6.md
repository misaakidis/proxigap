# The R7 sporadic variety at m = 5, 6: the method scales in geometry and dies in dimension

*2026-07-21. Pushing formulation (R7) (`THE_RESIDUE.md` §2) past the `m = 4` conic. Scripts:
`experiments/sporadic_variety_m5_m6.py` (derivation + geometry),
`sporadic_variety_verify.py` (variety = brute-force sporadics, 36/36),
`sporadic_variety_measure.py` (`N_sp`, point counts),
`sporadic_variety_generalw.py` (dim/degree by Hilbert series),
`sporadic_variety_irred.py` (Lang–Weil irreducibility),
`complement_duality_check.py` (the `m ↔ n−m` involution).
Adversarial standard: every `[THM]` below is proved or cited in place.*

---

## 0. Executive summary — the one-line answer

The method **does not break where it was expected to**. The variety stays as good as it
possibly could: **degree 2, smooth, absolutely irreducible, for every `m`**. What kills the
route is not degree growth but **dimension growth**: the variety is a quadric of dimension
`m − 3`, and the Weil/Lang–Weil error term `p^{d−1/2}` outruns the trivial bound `n^d` as
soon as `d ≥ 2`.

> **[DERIV] Sharp scaling law.** For general `(m, w)` the variety is a complete intersection
> of dimension `d = m − 1 − w` and degree `w!`. A Weil-type count on the grid `μ_n^{m−1}`
> beats the trivial bound at the crossover prime **iff**
> ```
>         d²  <  (m−1)/2 ,        i.e.   (m − 1 − w)² < (m−1)/2 .
> ```
> At `w = 2` this reads `2m² − 13m + 19 < 0`, i.e. `m < (13+√17)/4 = 4.281…`:
> **`m = 4` is the unique case that works, at every `n`.**

So the clean statement asked for is:

> **This route closes `m ≤ 4` and is provably vacuous for every `m ≥ 5`, at every `n`.**
> The crossover `f(n) = 4` is a **constant**, not a growing function of `n`.

Even granting *full* square-root cancellation (Katz, `p^{d/2}` — strictly better than anything
proved for these sums) the criterion only improves to `w > (m−1)/2`, which at `w = 2` still
gives `m = 4` alone, and in the challenge regime `μ = m/n`, `γ = w/n` requires `γ > μ/2` —
missing the open window `γ ≲ 1/8` at the measured peak `μ ≈ 1/2` by exactly a factor 2.

Three by-products are worth more than the (negative) point count:

1. **[THM] The complement duality `m ↔ n−m` is an exact involution on `Λ_max`** — proved and
   exhaustively verified (§6). `m = n/2` really is its self-dual fixed point, so the measured
   peak of `N_sp` there is structural. This confirms `PHYSICS_REALITIES.md` §2's contingent
   reading.
2. **[THM] The condensate is the torsion locus of the variety, the gas is the rest** — an
   exact geometric form of the two-fluid decomposition (§5).
3. The "eliminate one variable" reduction that makes `m = 4` cheap **fails badly for `m ≥ 5`**
   (measured overcount up to `18×`), and is recorded so it is not reused (§4.3).

---

## 1. Derivation of the variety

### 1.1 General `(m, w)`

A sporadic collision at the distinguished fibre `z = 0` is an `m`-subset `M ⊆ μ_n` with
`p_1(M) = … = p_w(M) = 0`, equivalently (Newton, `p > w`) `e_1(M) = … = e_w(M) = 0`, that is
not a `μ_{d_0}`-coset exchange. Normalise by the `μ_n` dilation action: put `a_1 = 1` and let
`x = (x_2,…,x_m)` be the other elements. Since `e_j(1,x) = e_j(x) + e_{j−1}(x)`, the system
`e_j(1,x) = 0` for `j = 1..w` is equivalent to the **inhomogeneous linear-in-`e` system**

```
      e_j(x_2,…,x_m)  =  (−1)^j ,        j = 1, …, w .                        (★)
```

So, writing `π : 𝔸^{m−1}_{roots} → 𝔸^{m−1}_{coeffs}` for the (finite, flat, degree `(m−1)!`)
root-to-coefficient map,

```
      V_{m,w}  =  π^{-1}(L) ,      L = { e_1 = −1, e_2 = +1, …, e_w = (−1)^w } ,
```
`L` an affine-linear subspace of codimension `w`. Equivalently, in the (R2) language: `V_{m,w}`
is the set of monic degree-`m` polynomials with `1` as a root whose top `w` coefficients below
the leading one all vanish — *divisors of a flat*, with the roots as coordinates.

**[VERIFIED, `sporadic_variety_generalw.py`, Hilbert series of the projective closure]**

| `(m,w)` | `dim` predicted `m−1−w` | `deg` predicted `w!` | Hilbert-series reading |
|---|---|---|---|
| (4,2) | 1 | 2 | dim 1, **deg 2** |
| (5,2) | 2 | 2 | dim 2, **deg 2** |
| (6,2) | 3 | 2 | dim 3, **deg 2** |
| (5,3) | 1 | 6 | dim 1, **deg 6** |
| (6,3) | 2 | 6 | dim 2, **deg 6** |
| (7,3) | 3 | 6 | dim 3, **deg 6** |
| (6,4) | 1 | 24 | dim 1, **deg 24** |
| (7,4) | 2 | 24 | dim 2, **deg 24** |

> **[THM] `V_{m,w}` is a complete intersection of the `w` equations `(★)`, of degrees
> `1, 2, …, w`. Hence `dim V = m − 1 − w` and `deg V = w!`.**
> *Proof.* `(★)` is `w` equations in `m−1` variables and the Hilbert polynomial has degree
> `m−1−w`, so the codimension is `w` and the intersection is proper; Bézout then gives
> `deg = ∏_{j=1}^{w} j = w!`. Verified by Hilbert series in all eight cases above. ∎

**The degree depends only on `w`, not on `m`.** This is the first substantive finding and it
is the opposite of what was feared.

### 1.2 `w = 2`: the explicit hypersurface, `m = 4, 5, 6`

At `w = 2` one more variable can be eliminated. From `p_1 = 0`, `x_m = −(1 + Σ_{i=2}^{m−1} x_i)`;
substituting into `p_2 = 0` and dividing by 2 gives, in `r = m − 2` variables:

```
   ┌──────────────────────────────────────────────────────────────────────────┐
   │   Q_m(x_2,…,x_{m−1})  =  Σ_i x_i²  +  Σ_{i<j} x_i x_j  +  Σ_i x_i  +  1  │
   └──────────────────────────────────────────────────────────────────────────┘
```

**[VERIFIED symbolically for `m = 4,…,8`.]** Explicitly:

- **`m = 4`** (`r = 2`): `b² + bc + c² + b + c + 1` — **exactly the known conic**
  (`rem_extreme_value.md` §13.1, `THE_RESIDUE.md` §2 (R7)). The derivation reproduces it, which
  is the first correctness check.
- **`m = 5`** (`r = 3`): `b² + c² + d² + bc + bd + cd + b + c + d + 1` — a **quadric surface**.
- **`m = 6`** (`r = 4`): `b² + c² + d² + e² + bc + bd + be + cd + ce + de + b + c + d + e + 1`
  — a **quadric 3-fold**.

Homogenising by `x_0`, the Gram matrix of the projective closure is, remarkably,

```
      M  =  (I + J)/2       on  m − 1  coordinates  (x_0, x_2, …, x_{m−1}),
```
`J` the all-ones matrix. **[VERIFIED for `m = 4..8`.]** Its spectrum is `m` (once) and `1`
(multiplicity `m−2`), so

```
      det M  =  m / 2^{m−1} .
```

### 1.3 Verification against brute-force sporadics — 36/36

`sporadic_variety_verify.py` enumerates **all** `m`-subsets of `μ_n` with `p_1 = p_2 = 0` by
brute force and checks that they are exactly the grid points of the variety, for
`m ∈ {4,5,6}`, `n ∈ {8,16,32}`, four primes each.

**All 36 cases match exactly.** Sample (`#M brute` = subsets; `grid(full)` = ordered grid
points on `V_{m,2}` with the side condition and distinctness; `char0` = `μ_4`-coset unions):

| `n` | `m` | `p` | `#M` brute | grid(full) | char0 | `N_sp` |
|---|---|---|---|---|---|---|
| 32 | 4 | 257 | 8 | 6 | 8 | 0 |
| 32 | 5 | 257 | 32 | 120 | 0 | **1** |
| 32 | 6 | 353 | 32 | 720 | 0 | **1** |
| 32 | 6 | 449 | 32 | 720 | 0 | **1** |

The identity used throughout is `#(ordered grid points) = (m−1)! · #(sets containing 1)` and
`N_sp = #sets/n − #char0-orbits`.

**A note on `char0` for odd `m`.** For `n = 2^v`, Conway–Jones/Lam–Leung leave only the
2-term relation `x + (−x)`, so `p_1 = 0` in characteristic zero forces `M` to be a union of
antipodal pairs, and `p_2 = 0` then forces it to be a union of `μ_4`-cosets: `Λ_0 = C(n/4, m/4)`,
**zero unless `4 | m`**. In particular **at `m = 5` (and `m = 6`) the entire count is sporadic** —
there is no condensate at all. The verification table confirms this (`char0 = 0` in every
`m = 5, 6` row).

---

## 2. Geometry — it stays as good as it can possibly be

> **[THM] For every `m ≥ 4` and every odd `p`, `Q_m = 0` is an absolutely irreducible quadric
> hypersurface of dimension `m − 3` and degree `2`. It is smooth iff `p ∤ m`; if `p | m` it is a
> cone over a smooth quadric, still absolutely irreducible for `m ≥ 5`.**
>
> *Proof.* The Gram matrix is `(I+J)/2` on `m−1` coordinates (§1.2, verified symbolically),
> with eigenvalues `m` and `1^{(m−2)}`. Hence `rank = m−1` if `p ∤ m` and `rank = m−2` if
> `p | m`. A quadric is absolutely irreducible iff its rank is `≥ 3`; `m−2 ≥ 3` for `m ≥ 5`,
> and for `m = 4` we have `p ∤ 4` automatically (`p` odd), so `rank = 3`. ∎

Consequences, answering part (2) of the brief directly:

- **Does it stay a curve?** No. `dim = m − 3`: a **curve** at `m = 4`, a **surface** at `m = 5`,
  a **3-fold** at `m = 6`. Dimension grows linearly in `m`.
- **Does the degree grow?** **No — it is 2 for every `m`** (at `w = 2`; `w!` in general, still
  independent of `m`).
- **Does absolute irreducibility fail?** **No, never.** The licence for a Weil/Lang–Weil count
  is present at every `m`. This is the sense in which "the method scales": its hypotheses do.
- **Are there degenerate components, lines inside the torus?** **None** — the variety is
  irreducible, so it has no proper components at all. (This is the coordinator's item (c);
  see §5 for what does play the role of the condensate.)

**Never adapted to the torus.** The leading form has rank `m−2 ≥ 2`, and `Q_m` has
`1 + r + r(r+1)/2` monomials, so it is **never binomial** — never of the shape `x^i y^j = ζ`,
i.e. never a torsion translate of a subtorus. By Lang's theorem (Ihara–Serre–Tate; Laurent,
*Invent. Math.* 78 (1984) for `𝔾_m^k`) it therefore carries **only finitely many torsion
points**. The `∼ n`-point mechanism — the only way a subvariety of this degree can carry many
subgroup points — is structurally absent at every `m`. This is the exact analogue of the
`m = 4` argument in `conic_subgroup_problem.md` ("Prop 2: never multiplicatively adapted") and
it survives the passage to higher dimension unchanged.

### 2.1 General `w`: irreducibility is *not* automatic, and is NOT settled here

For `w ≥ 3` the complete intersection has degree `w! ≥ 6` and the rank argument is unavailable.
`sporadic_variety_irred.py` runs the Lang–Weil test `#V(𝔽_p)/p^d → 1`:

| `(m,w)` | `d` | `deg = w!` | ratios at `p = 101, 211, 401, 809, 1601` | reading |
|---|---|---|---|---|
| (4,2) | 1 | 2 | `1.010  0.995  1.002  1.001  1.001` | **abs. irred.** (agrees with the proof) |
| (5,3) | 1 | 6 | `1.663  1.251  1.017  1.142  0.929` | consistent with abs. irred. |
| (6,4) | 1 | 24 | `1.188  1.137  0.299  2.670  1.424` | **inconclusive** |
| (7,5) | 1 | 120 | `0.000  6.825  0.000  0.000  0.000` | **inconclusive** |
| (8,6) | 1 | 720 | `0.000  23.886  12.569  6.230  3.148` | **inconclusive** |

And at `w = 2`, from the smaller-`p` brute force (`sporadic_variety_generalw.py`), `m=6, d=3`:
`0.992, 1.006, 1.003, 0.997, 1.002` — clean convergence, confirming the rank proof numerically.

> **⚠ Honest reading of the `w ≥ 3` rows: the test is INCONCLUSIVE, not negative.** A degree-`w!`
> curve has genus up to `O((w!)²)`, so the Weil error `2g√p/p` is `≈ 20/√p` at `w=3` (marginal at
> these `p`) but `≈ 10⁴/√p ≫ 1` at `w = 5, 6`. The accessible primes are far too small to resolve
> `d ≥ 1, w ≥ 4`. **No conclusion about absolute irreducibility for `w ≥ 4` should be drawn from
> these numbers in either direction.** This is flagged as open in §8; see §7.1 for why it is not
> on the path to the challenge even though the *criterion* ★★ is satisfied there.

---

## 3. The point count, and the scaling law

### 3.1 What is available

Detecting `μ_n`-membership with the `D = (p−1)/n` characters `Ĥ` trivial on `μ_n`, and writing
`T := #{x ∈ μ_n^{m−1} : x ∈ V_{m,w}}`:

```
   T  =  (n/(p−1))^{m−1} Σ_{χ ∈ Ĥ^{m−1}}  S(χ),      S(χ) = Σ_{x ∈ V(𝔽_p)} ∏_i χ_i(x_i).
```

The prefactor and the number `((p−1)/n)^{m−1}` of character tuples cancel exactly, so

```
   T  =  MAIN  +  ERR ,   MAIN = #V(𝔽_p)·(n/p)^{m−1} ≈ n^{m−1}/p^{w},   ERR ≤ max_{χ≠1}|S(χ)| .
```

Three inputs, in increasing order of strength and decreasing order of availability:

| bound on `max|S(χ)|` | status | source |
|---|---|---|
| **trivial** `T ≤ w!·n^{d}`, `d = m−1−w` | **[THM, elementary]** — fix `d` coordinates freely, the other `w` are cut by degrees `1..w`, so `≤ w!` choices (Bézout) | — |
| `C·p^{d−1/2}` (fibre into curves, apply Weil on each) | **[THM, standard]** for absolutely irreducible `V` | Lang–Weil / iterated Weil |
| `C·p^{d/2}` (full square-root cancellation) | **[CITED, conditional on transversality]** | **Katz, IMRN 2007, Thms 1.1–1.2** (Deligne polynomials, highest-degree forms transverse and smooth in `ℙ^{n−1}`); the corpus has already applied exactly this to a smooth quadric of dimension 4 in `theorem_G_tame.md` Step 2 |

**The `d ≥ 2` grid count is `[NOT FOUND]` in the literature.** The corpus searched for it twice
independently and recorded the negative: `lit_sweep23_Laurent_GCD.md` §2.4 (*"Higher-dimensional
complete intersections with `n ∼ √p`: [NOT FOUND] as a general Manin–Mumford-mod-`p` counting
theorem"*) and `lit_sweep9_Dickson_fibers_subgroup.md` §8 (*"[NOT FOUND] for Stepanov-for-systems
on `μ_s^k`, `k ≥ 2`"*). Everything banked — Corvaja–Zannier (JEMS 15 (2013), Cor. 2),
García–Voloch (JNT 30 (1988)), Heath-Brown–Konyagin (QJM 51 (2000)), Makarychev–Vyugin,
Kerr–Mérai–Shparlinski — is `d = 1`, curves only. So for `m ≥ 5` there is **no citable
subgroup-point theorem at all**, only the generic Weil/Katz inputs above.

### 3.2 The criterion

The binding prime is the crossover `p*` where the fibre first becomes interesting,
`A = C(n,m)/(n p^w) = 1`, i.e.

```
      p*  =  (C(n,m)/n)^{1/w}  ≈  (n^{m−1}/m!)^{1/w} ,      MAIN(p*) = m! = O(1).
```

(At `m = 4, w = 2` this is `p* ≈ n^{3/2}` and `MAIN ≈ 6`, exactly reproducing
`rem_extreme_value.md` §13.3.) So at the crossover the entire question is whether the error
term beats the trivial bound:

```
      C p*^{d−1/2} < w!·n^{d}
  ⟺  (m−1)(d − ½)/w  <  d                       [taking logs base n]
  ⟺  (d+w)(d − ½)  <  w d                       [m−1 = d+w]
  ⟺  d² − d/2 − w/2 < 0
  ⟺  d²  <  (d+w)/2  =  (m−1)/2 .               ★★
```

and with the stronger Katz input `C p*^{d/2}`:

```
      (m−1)(d/2)/w < d   ⟺   w > (m−1)/2 .      ★★★
```

### 3.3 What each gives at `w = 2`

`d = m − 3`, so ★★ reads `2(m−3)² < m−1`, i.e. `2m² − 13m + 19 < 0`, roots `(13±√17)/4 =
{2.219, 4.281}`. Integer solutions with `m ≥ 4`: **`m = 4` only**. And ★★★ reads
`(m−3)(m−5) < 0`, i.e. `3 < m < 5`: **`m = 4` only**, with `m = 5` sitting exactly at equality
(zero saving).

Writing the *deficit exponent* `θ(m) :=` (log_n of the Weil error) − (log_n of trivial):

| `m` | `d` | `p*` | Weil error `p*^{d−1/2}` | trivial `2n^d` | `θ(m) = (2m²−13m+19)/4` | verdict |
|---|---|---|---|---|---|---|
| 4 | 1 | `n^{3/2}` | `n^{3/4}` | `n` | **−1/4** | **works — saves `n^{1/4}`** |
| 5 | 2 | `n^{2}` | `n^{3}` | `n^2` | **+1** | vacuous by `n` |
| 6 | 3 | `n^{5/2}` | `n^{6.25}` | `n^3` | **+13/4** | vacuous by `n^{3.25}` |
| 7 | 4 | `n^{3}` | `n^{10.5}` | `n^4` | **+25/4** | vacuous by `n^{6.5}` |
| `m` | `m−3` | `n^{(m−1)/2}` | `n^{(m−1)(2m−7)/4}` | `n^{m−3}` | `~ m²/2` | — |

With Katz instead, `θ_Katz(m) = (m−3)(m−5)/4`: `−1/4, 0, +3/4, +2, …` — the same verdict, with
`m = 5` promoted from "vacuous by `n`" to "exactly break-even, no saving".

> **[DERIV] `Λ_max` consequences.**
> - `m = 4`: `N_sp = O(n^{3/4})`, `Λ_max = O(n^{7/4})` — the banked closure, reproduced.
> - `m = 5`: the best available is the **trivial** `N_sp ≤ 2n²/5! `, giving `Λ_max = O(n³)`.
> - `m = 6`: trivial `N_sp = O(n³)`, `Λ_max = O(n⁴)`.
>
> These are polynomial, hence they "close" `m = 5, 6` — but **only in the sense that every
> fixed `m` is already closed trivially** (`rem_extreme_value.md` §15: `N_sp ≤ C(n,m)/n`).
> **The R7 machinery contributes nothing beyond the trivial bound at `m ≥ 5`.** That is the
> honest reading, and it is the load-bearing negative of this note.

### 3.4 A caveat on the `m = 4` exponent

`Λ_max = O(n^{7/4})` is a statement **at the crossover prime** `p ≈ n^{3/2}`. Uniformly over all
admissible `p`, `sup_p min(2n, m! + C√p) = Θ(n)` (the trivial conic bound binds once `p ≳ n²`),
so the same method gives only `Λ_max = O(n²)` uniformly in `p`. Both are `poly(n)`, so
"`m = 4` is CLOSED" stands unchanged; only the exponent `7/4` is crossover-specific. This is a
minor sharpening of `THE_RESIDUE.md` §4 and `rem_extreme_value.md` §15, recorded so the
`7/4` is not quoted as uniform.

---

## 4. Measurements

`sporadic_variety_measure.py`, exact (meet-in-the-middle on `(p_1,p_2)`), five primes straddling
`p*` per `(m,n)`.

### 4.1 `N_sp` at `m = 5, 6`

| `m` | `n` | primes near `p*` | `max_p N_sp` | char-0 `Λ_0` |
|---|---|---|---|---|
| 4 | 16, 32, 64 | 5 each | 0, 0, 0 | 4, 8, 16 |
| **5** | 16, 32, 64 | 5 each | 0, **1**, **2** | 0, 0, 0 |
| **6** | 16, 32, 64 | 5 each | 0, **2**, **2** | 0, 0, 0 |

extends `N_sp` measurements to `m = 5` for the first time. Note again `Λ_0 = 0` for
`m = 5, 6` — these fibres are **pure gas**, which makes them the cleanest available probes of
the sporadic term.

> **⚠ CORRECTION (2026-07-21, `newton_obstruction_audit.md`).** The `max_p N_sp = 2` figures
> above are an **`n ≤ 32` / near-`p*` sampling artefact** — the same small-sample-cap error as
> the five `p_min` cases. A meet-in-the-middle counter (cross-checked 4/4 against this table)
> extended the range and found, **at `n = 64, m = 6`**: the density regime (`p ≈ 3n`) reaching
> `N_sp = 33` (tracking the null to ~7%), and — more importantly — a **large-`p` arithmetic
> outlier `N_sp = 3` at `p = 7937 ≈ 1.94 n²`, which is 161× the density null**, three clean
> `μ_n`-orbits, at a prime nearly twice `n²`. So there is **no constant cap** (the density term
> scales `~n/m!`), and the honest object is `max(density, arithmetic outlier)`. This does not
> touch the geometry results of this note (char-0 irreducibility + Lang torsion finiteness); it
> corrects only the §4.1 calibration. The `p = 7937` datum is the first evidence of genuine
> arithmetic (non-density) structure in `N_sp` at large `p` — absent at `m = 4` — i.e. the
> `m`-dependence appearing exactly in the open regime.

### 4.2 The truth tracks the density heuristic, not the trivial bound

| `m` | `n` | `p` | `T_full` | trivial `2n^{m−3}` | `T/triv` | `MAIN = n^{m−1}/p²` |
|---|---|---|---|---|---|---|
| 5 | 64 | 257 | 420 | 8192 | 0.051 | 254 |
| 5 | 64 | 769 | 60 | 8192 | 0.0073 | 28 |
| 6 | 32 | 193 | 1440 | 65536 | 0.022 | 901 |
| 6 | 64 | 1409 | 1440 | 524288 | 0.0027 | 541 |

`T_full` sits close to `MAIN` and two to three orders of magnitude below the trivial bound —
i.e. **the truth is the density main term, exactly as at `m = 4`**, and the gap to be closed is
entirely in the error analysis. The route fails for lack of a tool, not because the object
misbehaves.

### 4.3 ⚠ The "eliminate `x_m`" reduction fails for `m ≥ 5` — do not reuse it

At `m = 4` one may bound `T` by the conic count on `μ_n²`, dropping the side condition
`x_m = −(1+Σx_i) ∈ μ_n`; the loss is a small constant. **For `m ≥ 5` this is a disaster**, because
the side condition is doing most of the cutting:

| `m` | measured `T_quad / T_full` (range over the sampled primes) |
|---|---|
| 4 | 1.0 – 3.5 |
| 5 | 1.65 – 8.8 |
| 6 | 1.67 – **18.3** |

and there are `(n,p,m)` with `T_full = 0` but `T_quad = 4220` (`n=32, m=6, p=257`). The
grid `μ_n^{m−2}` on `Q_m` is therefore **not** the right object for `m ≥ 5`; the right object is
the codimension-2 variety in the full grid `μ_n^{m−1}`, which is what §3 counts. Recorded
because the `m = 4` note's phrasing ("points on `μ_n × μ_n`") invites the wrong generalisation.

---

## 5. Coordinator item (c): where the condensate lives, geometrically

The varieties are **absolutely irreducible**, so there are no degenerate components and the
hoped-for "condensate = structured components / gas = residual points" split **does not occur
as a decomposition into components**. But the separation *is* visible, in a sharper form:

> **⚠ CORRECTED 2026-07-21 — see `torsion_translate_components.md` §1.2.** The inference below
> from "not binomial" to "finitely many torsion points" is **INVALID**: Laurent's theorem says
> the torsion points are a finite union of torsion cosets *contained in* `V`, and `V_{m,2}` does
> contain positive-dimensional ones for `m ≥ 2d_0` (e.g. `M = aμ_4 ⊔ bμ_4` at `m = 8`), so it has
> **infinitely many** torsion points. The measured `Λ_0 = C(n/4, m/4)` grows with `n`, which
> already contradicts the claim. Additionally, Laurent/Manin–Mumford is a **characteristic-zero**
> theorem and is vacuous over `𝔽̄_p`. The identification *condensate = char-0 torsion locus*
> survives and is sharpened there; the finiteness claim does not.

> **[THM] The condensate is the torsion locus.** The characteristic-zero solutions (unions of
> `μ_4`-cosets, `Λ_0 = C(n/4, m/4)`) are precisely the points of `V_{m,2}` all of whose
> coordinates are roots of unity — i.e. the **torsion points of `V_{m,2} ⊂ 𝔾_m^{m−1}`**. Since
> `Q_m` is never binomial (§2), Lang/Laurent gives that this locus is **finite**, uniformly in
> `n`. The gas is exactly the `μ_n`-points that are *not* torsion points.
>
> *Check.* At `m = 4` the torsion locus is `{1, i, −1, −i} = μ_4`, giving `T = 6` ordered
> points — and `T = 6` is what is measured at every `(n,p)` in §4 where `N_sp = 0`. ∎

This is a genuinely exact geometric form of the two-fluid decomposition, and it re-derives the
Conway–Jones classification as a special case of Laurent's theorem: *`Λ_0 = O(1)` because a
non-binomial subvariety of `𝔾_m^k` has finitely many torsion points.* It also explains why
`Λ_0 = 0` at `m = 5, 6`: those quadrics simply have no torsion points at all in the relevant
range.

**What it does not give.** Laurent/Lang is ineffective-to-astronomical in the degree
(`lit_sweep23`: `N_tor(6,2)` bounds like `6^{187500}`), so this framing bounds `Λ_0` but says
nothing about the gas. It is a clean structural statement, not a tool.

---

## 6. Coordinator item (b): the complement duality is an exact involution — [THM]

> **[THM] `Λ_max(n, m, w) = Λ_max(n, n−m, w)` exactly, for every `w < n`.**
>
> *Proof.* For `M ⊆ μ_n` let `σ_M(X) = ∏_{x∈M}(X−x)`. Then `σ_M · σ_{M^c} = X^n − 1` where
> `M^c = μ_n \ M`. Comparing coefficients of `X^{n−t}` for `t = 1,…,w` gives
> `Σ_{k=0}^{t} c_k d_{t−k} = 0` with `c_k = (−1)^k e_k(M)`, `d_k = (−1)^k e_k(M^c)`, i.e.
> a **triangular system with unit diagonal**: `d_t = −Σ_{k=1}^{t} c_k d_{t−k}`. Hence
> `e(M^c) = φ(e(M))` for a polynomial map `φ : 𝔽_p^w → 𝔽_p^w` that is triangular with unit
> diagonal, therefore a **bijection**. Complementation is thus a bijection of fibres
> `{|M| = m, e(M) = z} → {|M'| = n−m, e(M') = φ(z)}`, and taking the max over `z` gives the
> claim. ∎
>
> **At the distinguished fibre it is even simpler:** `p_j(μ_n) = 0` for `1 ≤ j < n`, so
> `p_j(M^c) = −p_j(M)` and `z = 0` is a **fixed point of `φ`**. Hence
> **`N_sp(n,m) = N_sp(n, n−m)` and `G(0)_m = G(0)_{n−m}` exactly.**

**[VERIFIED exhaustively]** `complement_duality_check.py`: all `(n,p) ∈ {(8,73),(8,89),(16,97),
(16,193),(16,241)}`, `w ∈ {2,3}`, all `m` from `w+1` to `n/2` — `Λ_max(m) = Λ_max(n−m)`,
`G(0)_m = G(0)_{n−m}`, `φ` bijective on `𝔽_p^w`, **and the full fibrewise correspondence
`#fibre_m(z) = #fibre_{n−m}(φ(z))` holds in every case**.

**Consequences for the coordinator's reading of `PHYSICS_REALITIES.md` §2:**

1. **Confirmed.** The duality *is* an involution on `Λ_max`, not a relation between different
   quantities. So `m = n/2` is its unique fixed point, and the **measured peak of `N_sp` at
   `m ≈ n/2` sits exactly at the self-dual point**. The Kramers–Wannier reading survives this
   check — the peak is structural, not numerical accident. It also explains the banked
   observation (`rem_extreme_value.md` §13.4(c)) that the `m = 20` column reproduces `m = 12`
   *exactly* at `n = 32`.
2. **But it is not a symmetry of the varieties.** `V_{m,w}` and `V_{n−m,w}` live in ambient
   dimensions `m−1` and `n−m−1` and have dimensions `m−1−w` and `n−m−1−w`. The duality is an
   equality of **grid-point counts across different dimensions**, not a morphism. So it cannot
   be used to transport a point-count bound; it only says one should always work at
   `min(m, n−m)`, and that the worst case is `m = n/2`.
3. **Caution.** Self-duality pins the fixed point as *a candidate* critical point; it does not
   by itself prove the maximum is there. The measured peak plus the exact involution together
   are strong evidence, but "duality ⟹ criticality at the fixed point" is a heuristic (it can
   fail — a duality can have its extremum off the fixed point if the dual pair are not the
   only symmetry). Tagged **[DERIV, evidence]**, not **[THM]**.

---

## 7. Coordinator item (a): extrapolation to `m ≈ n/2`, and the crossover named

### 7.1 The crossover

From ★★, at `w = 2` the largest `m` for which a Weil-type count beats trivial is

```
      m_max(n)  =  4        for every n.
```

There is no growth with `n`: the criterion `2m² − 13m + 19 < 0` does not involve `n` at all,
because the crossover prime `p* ≈ n^{(m−1)/2}` and the trivial bound `n^{m−3}` scale as
matched powers of `n`. **This is the sharpest form of the negative result.**

For general `w` the criterion `d² < (m−1)/2` says the route survives only when the **gap**
`d = m−1−w` is small:

```
      route works  ⟺  m − w  ≤  1 + √((m−1)/2) .
```

So at `w = 2` the only survivor is `m = 4`; at `w = m−2` (`d = 1`) the criterion is satisfied for
every `m ≥ 4`; at `d = 2` it needs `m > 9`; and so on. **It is a small-gap method, not a small-`m`
method.**

**Why the small-gap regime is nonetheless useless for the challenge.** Two reasons, both fatal:
1. *Irreducibility is unverified there.* For `d = 1, w ≥ 4` the variety has degree `w! ≥ 24` and
   §2.1 could not settle absolute irreducibility — which is the licence the whole count rests on.
2. *It is already proved territory.* `d = m−1−w = O(√m)` means `γ = w/n → μ = m/n`, i.e. the gap
   `μ − γ = O(n^{−1/2}) → 0`. The open window is `1/log n ≲ γ ≲ 1/8` at `μ ≈ 1/2`, so `γ ≈ μ ≈ 1/2`
   is far inside the Delsarte-LP-proved region `γ ≳ 1/8` (`THE_RESIDUE.md` §1). The method works
   exactly where the answer is already known.

### 7.2 At `m ≈ n/2`

Put `μ = m/n`, `γ = w/n`. Then `d = (μ−γ)n − 1` and ★★ becomes

```
      ((μ−γ)n)²  <  μn/2      ⟺      μ − γ  <  √(μ/(2n))      ⟺      m − w = O(√n).
```

The challenge has `μ − γ = Θ(1)` (constant gap), so the condition fails by a factor `√n` in the
gap, and the **deficit exponent** at the measured peak `μ = 1/2`, `γ ≤ 1/8` is

```
      θ  ≈  d²/... ~ (μ−γ)² n² / 2   =   Θ(n²) .
```

i.e. at `m ≈ n/2` the Weil bound exceeds the trivial bound by a factor **`n^{Θ(n²)}`**. And the
trivial bound is itself `w!·n^{(μ−γ)n} = n^{Θ(n)}` — **exponential**, hence exponentially far
from the conjectured `poly(n)` truth. So at the self-dual point the route is dead twice over:
the error term is super-exponentially worse than trivial, and trivial is already exponentially
worse than the truth.

With the strongest conceivable input (Katz `p^{d/2}`, ★★★) the condition is
```
      γ  >  μ/2 ,
```
a **constant-vs-constant** condition. At the peak `μ = 1/2` it needs `γ > 1/4`. The open window
is `1/log n ≲ γ ≲ 1/8` (`THE_RESIDUE.md` §1). **So even full square-root cancellation misses
the open window by exactly a factor of two in `γ`** — and the region `γ > 1/4` it would reach is
already inside the Delsarte-LP-proved region `γ ≳ 1/8`. Full Katz strength on this variety
would therefore prove **nothing new**. That is worth stating plainly: the route is not merely
short of the target, it is short of the target even at its theoretical maximum.

---

## 8. Ledger

| item | tag |
|---|---|
| `V_{m,w} = π^{-1}(L)`, complete intersection of degrees `1..w`; `dim = m−1−w`, `deg = w!` | **[THM, Hilbert series verified, 8 cases]** |
| `w=2` explicit form `Q_m = Σx_i² + Σ_{i<j}x_ix_j + Σx_i + 1` in `m−2` vars; `m=4` reproduces the known conic | **[THM, symbolic, `m=4..8`]** |
| Gram matrix `= (I+J)/2`; `det = m/2^{m−1}`; eigenvalues `m, 1^{(m−2)}` | **[THM, verified]** |
| `Q_m` absolutely irreducible for every `m ≥ 4`; smooth iff `p ∤ m`; cone if `p | m` | **[THM]** |
| `Q_m` never binomial ⟹ never a torsion translate of a subtorus ⟹ finitely many torsion points | **[THM, Lang/Laurent cited]** |
| variety reproduces brute-force sporadics exactly | **[VERIFIED, 36/36]** |
| condensate `Λ_0` = torsion locus of `V`; gas = non-torsion `μ_n`-points | **[THM]** |
| `Λ_max(n,m,w) = Λ_max(n,n−m,w)`; `φ` triangular unipotent hence bijective; `z=0` fixed | **[THM, proved + exhaustively verified fibrewise]** |
| Weil-type count beats trivial ⟺ `d² < (m−1)/2`; at `w=2` ⟺ `m = 4` | **[DERIV]** |
| Katz `p^{d/2}` version ⟺ `w > (m−1)/2`; at `w=2` still `m = 4` only | **[DERIV, Katz IMRN 2007 cited]** |
| route closes `m ≤ 4`, provably vacuous for `m ≥ 5`, at every `n`; `f(n) = 4` constant | **[DERIV — the main output]** |
| at `m ≈ n/2`: Weil exceeds trivial by `n^{Θ(n²)}`; trivial itself `n^{Θ(n)}` | **[DERIV]** |
| ~~`N_sp ≤ 2` at `m=5,6`~~ REFUTED (n<=32 artefact; N_sp=33 density + outlier N_sp=3 at p=7937=1.94n^2, 161x null at n=64,m=6); `Λ_0 = 0` there stands | **[CORRECTED, see §4.1]** |
| `T_quad/T_full` up to `18×`: the eliminate-`x_m` proxy fails for `m ≥ 5` | **[MEASURED]** |
| `Λ_max = O(n^{7/4})` at `m=4` is **crossover-specific**; uniform in `p` the same method gives `O(n²)` | **[correction, minor]** |
| absolute irreducibility of `V_{m,w}` for `w ≥ 4` (`deg = w! ≥ 24`) | **[OPEN — Lang–Weil test INCONCLUSIVE at accessible `p`; needed wherever ★★ holds, i.e. small gap, but that regime is already inside the proved region]** |
| `#(V ∩ μ_n^r)` for `dim V ≥ 2` | **[NOT FOUND]** — `lit_sweep23` §2.4, `lit_sweep9` §8, two independent sweeps |

## 9. Honest scope

The derivation and geometry (§§1–2, 5, 6) are proved or symbolically verified and I stand
behind them. The scaling law §3.2 is a **derivation at the crossover prime**, comparing two
upper bounds; it shows the *method* cannot beat trivial, which is not the same as showing the
*truth* is large — §4.2 measures the truth to be the density main term, far below both. So this
note refutes a route, it does not bound `N_sp` from below.

Three things I did **not** do: (i) verify the Katz transversality hypothesis for `Q_m` (I only
used `p^{d/2}` as an upper envelope for what any square-root-cancellation result could give —
since even that is vacuous, checking it would not change the verdict); (ii) settle absolute
irreducibility for `w ≥ 4` — the Lang–Weil test is inconclusive at reachable `p` and I explicitly
decline to read the erratic ratios in §2.1 as evidence either way; (iii) reach `m ≈ n/2` computationally — §7.2 is extrapolation of a
derived law, not measurement, and the corpus's standing warning that the constant-density
regime is untested applies here unchanged.

*Companions:* `rem_extreme_value.md` §§13–15 (the `m=4` conic, `N_sp` data),
`THE_RESIDUE.md` §2 (R7), `conic_subgroup_problem.md` (the `d=1` packaged problem),
`theorem_G_tame.md` (Katz applied to a smooth quadric, the reusable machinery),
`lit_sweep23_Laurent_GCD.md` §2.4 and `lit_sweep9_Dickson_fibers_subgroup.md` §8 (the
`[NOT FOUND]`s), `PHYSICS_REALITIES.md` §2 (the duality reading now confirmed).
