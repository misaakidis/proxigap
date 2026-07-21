# The residue, final form (end of 2026-07-21)

*The sharpest current statement of what remains to be proved, after a session that discharged
every stratum with algebraic structure. Supersedes the working statements scattered through
today's notes; `THE_RESIDUE.md` remains the full catalogue of formulations and exclusions.*

---

## 1. The statement

Let `n = 2^v`, `p ≡ 1 (mod n)`, `μ_n ≤ 𝔽_p^×`, `w = γn`, and `d₀` = least power of two exceeding
`w`. Partition `μ_n` into the `B = n/d₀ ≈ 1/(2γ)` cosets of `μ_{d₀}` — equivalently, into the `B`
binomial factors of `X^n − 1 = ∏_{j<B}(X^{d₀} − c_j)`.

> **(R★)** For every `z`, and **uniformly in `m`**,
> ```
>     #{ M ⊆ μ_n : |M| = m,  σ_M has no binomial factor X^{d₀} − c,  E_w(M) = z }  ≤  poly(n)
> ```
> at `γ ≍ 1/log n`.

Three things have been folded in, each proved today:

- **Monotonicity** (`Λ_max(m,w+1) ≤ Λ_max(m,w)`) collapses the open window `(1/log n, 1/8)` to its
  **low endpoint**. It is a single-threshold problem, not a range.
- **Core-invisibility + the seed formula** discharge every configuration containing a full block:
  such `M` split as `σ_M = (binomials) × σ_S`, the binomial part is invisible to `E_w`, and the
  stratum of seed size `s` contributes `≤ n^s·Λ₀` — polynomial for `s = O(1)`, with
  `Λ₀ = C(B, m/d₀) = O(1)` at constant gap. **Only the block-free stratum survives.**
- **Complement duality** fixes the hard point at `m = n/2` (its self-dual fixed point), which is
  where `N_sp` is measured to peak.

## 2. What (R★) is, in words

`σ_M` having no binomial factor means `M` contains no full `μ_{d₀}`-coset — no coset symmetry, no
torsion component, no subgroup translate. **Full blocks are exactly the algebraically
distinguished configurations**: they are simultaneously the cosets, the binomial factors, the
torsion points, the Donoho–Stark extremisers, and the objects Lam–Leung classifies. Every piece of
structure this problem has, lives on them.

> **(R★) asks for a bound on the stratum from which all algebraic structure has been removed.**

That is why the counting-generic diagnosis is close to tautological, and why the exclusions
arrived from six independent fields: methods exploiting coset, torsion, Galois, spectral, or
binomial structure cannot touch a stratum *defined* by their absence.

## 3. What proving it requires

The surviving technique is the **polynomial method** — the only one that neither averages (the
question is extremal), nor seeks structure (there is none), nor reduces to a smaller instance
(every such reduction reproduces the trivial count). Its concrete missing input:

> **Bound `#(V ∩ H^r)` for an absolutely irreducible `V` of dimension `d ≥ 2` over a
> multiplicative-subgroup grid `H^r`, uniformly in the coefficients of `V`.**

Status: **[NOT FOUND]**, confirmed by external sweep (lit sweep #30 Target A). The curve case
`d = 1` is known (García–Voloch, Corvaja–Zannier, Makarychev–Vyugin, Konyagin–Shparlinski–Vyugin);
nothing upgrades it to `d ≥ 2`.

> **⚠ CORRECTED (`target_A_is_not_enough.md`).** Target A closes each **fixed `m`** and does
> **not** reach the challenge: at `m = μn`, `w = γn` the variety has
> `dim = (μ−γ)n − 1 = Θ(n)` (e.g. **393 215** at `n = 2^20, μ=1/2, γ=1/8`) **[VERIFIED]**, and no
> point-counting technology addresses dimension growing linearly in `n`. The variety encoding is
> capped at `m = 4` — confirmed from the dimension side here and from the degree side by the
> `d² < (m−1)/2` criterion.
>
> **The real missing input is an *encoding*, not a point count.** Where the polynomial method
> succeeds it uses **few variables of high degree** — Guruswami–Sudan interpolates `Q(X,Y)` in 2
> variables of degree `≈√(kn)`; GUV collapse to a *univariate* `Q''` via `Z_i ↦ Z^{h^i}`. Our
> variety formulation is `Θ(n)` variables of degree `w!` — the wrong shape. What is needed is an
> auxiliary polynomial in `O(1)` variables of controlled degree in which each block-free fibre
> element forces a factor. **Both obvious candidates are spent:** distance-only encodings cap
> exactly at Johnson (proved, GV = Johnson), and GUV's collapse needs the Parvaresh–Vardy relation
> `f_i = f^{h^i}` that RS definitionally lacks.

And by the **A/B duality**, this is a single wall, not two: our conditions
`p_1 = ⋯ = p_w = 0` are homogeneous, so dehomogenising to reach a curve (where counts exist) is
exactly the `μ_n`-scaling quotient — which trades `dim ≥ 2` for **higher degree**, and the
available curve bounds degrade with degree. One cannot take the drop in dimension without paying
the degree.

**Uniformity in `m` is untouched by all of this** and remains the binding difficulty. Every route
that closed did so at fixed small `m`, or by an argument whose loss scales with `m`.

## 4. Both challenges

| | LIST (word level) | MCA (line level) |
|---|---|---|
| IT object | **seedless lossless condensing** — worst case, no exceptional set | **seeded extraction** — `ε*` bad seeds permitted |
| status | **(R★)** — open | own ladder (B1–B10), real Lean coverage |

`LIST ⟹ MCA` and not conversely (a lossless condenser is a zero-error extractor). Externally,
BCIKS Thm 1.9 certifies the direction: *proximity gaps stop at the list-decoding radius*, so
attacking `Λ_max` is forced rather than chosen. **Proving (R★) is what closes the programme;
MCA follows, loosely.**

## 5. External calibration, as of today

- **(R★) is strictly stronger than Diamond–Gruen's salvaged Conjecture 5.1** — their amendment
  bounds the relative shortfall `η = γ` below by a constant, i.e. covers only the constant-`γ`
  (easy) end, which by monotonicity follows from our endpoint.
- **The unrestricted capacity conjecture is now false** (Diamond–Gruen), at `ρ, γ = o(n^{−1/2})`.
  Four disproofs now exist (KKH, Kambiré/TR25-169 Thm 7.1, rs-mca, Diamond–Gruen); **all four sit
  at boundaries, none inside our window** — consistent with our own entropy prediction
  `γ_c = H(μ)/(2 log₂ n)`.
- **(R★) is a sharper form of an open question in pseudorandomness**: whether the RS condenser is
  lossless rather than the `(1−α)`-lossy that GUV prove. Their lossless construction needs the
  Parvaresh–Vardy relation `f_i = f^{h^i}`, which RS definitionally lacks.

## 6. One-sentence answer

> **Bound, uniformly in `m` and at gap `γ ≍ 1/log n`, the number of `m`-subsets of `μ_{2^v}` whose
> locator polynomial has no binomial factor and whose first `w` power sums take a prescribed
> value — a count with no algebraic structure left in it, for which the two known algebraic
> encodings are both provably capped, and a third is missing.**

**The two capped encodings, for the record.** The problem admits a *local* view (agreement
positions — Guruswami–Sudan interpolates there, and caps exactly at Johnson) and a *global* view
(the `w` symmetric-function constraints — the variety formulation, capped at `m = 4` by both
dimension and degree). Both are available, both are exhausted, and they are the same problem seen
through the locator correspondence. What is missing is a third encoding: `O(1)` variables, high
degree, each block-free fibre element forcing a factor.
