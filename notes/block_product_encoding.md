# The block-product encoding: an exact `O(1)`-variable form of (R★)

*2026-07-21. Constructs the low-variable encoding that `target_A_is_not_enough.md` identified as
the missing input. The within-block syndrome map is **injective on proper subsets** (verified
5/5), which makes a block-product reformulation of the block-free count **exact, with no
multiplicative loss** (verified 4/4, counts up to 324). This replaces a `Θ(n)`-variable
formulation with a `B = 1/(2γ)`-variable one. It is a change of form, not yet a bound.*

---

## 1. The enabling fact: within-block injectivity

Within one block (a `μ_{d₀}`-coset), the syndrome map `S ↦ (p_1(S),…,p_w(S))` has **exactly one
collision**, and it is core-invisibility itself:

```
    ∅   and   the full block      both map to   (0,…,0) .
```

**[VERIFIED 5/5]** (`n = 16,32,64`; `w = 2,3`; several primes): the maximum within-block fibre
count is `2`, attained only at that pair. Consequently:

> **On proper (non-full) subsets, the within-block syndrome map is injective.**

Since *block-free* means every block's subset is proper, the map
`(S_0,…,S_{B−1}) ↦ (y_0,…,y_{B−1})` is **injective on the entire block-free stratum**.

## 2. The reformulation, exact

Block `j` is `g^j · block_0` with `block_0 = μ_{d₀}`, and `p_i(g^jS) = g^{ij}p_i(S)`. Writing
`D_c` for the diagonal scaling `(y_1,…,y_w) ↦ (c y_1, c² y_2, …, c^w y_w)`:

> **[THM, verified]**
> ```
>   #{ block-free M : |M| = m,  E_w(M) = z }
>       =  #{ (y^{(0)},…,y^{(B−1)}) ∈ Y_0^B  :  Σ_j D_{g^j}(y^{(j)}) = z,  Σ_j |y^{(j)}| = m }
> ```
> where `Y_0` = the set of (size, syndrome) pairs of **proper** subsets of `μ_{d₀}`,
> `|Y_0| = 2^{d₀} − 1`, and `B = n/d₀ ≈ 1/(2γ)`.

**[VERIFIED 4/4, every fibre]** at `(n,w,p,m) = (16,2,97,6), (16,2,97,8), (32,2,193,6),
(32,2,193,8)` — maxima `5, 5, 64, 324` agreeing exactly, and *all* fibres matching, not merely
the maximum.

## 3. Why this is the encoding that was missing

| | old (R7) variety form | **new block-product form** |
|---|---|---|
| variables | `Θ(n)` (e.g. 393 215 at `n=2^20`) | **`B = 1/(2γ)`** — `O(1)` at constant gap, `O(log n)` at the window's low end |
| constraint | `w` polynomial equations of degree `1..w` | **one linear condition** `Σ_j D_{g^j}(y^{(j)}) = z`, plus a size condition |
| the sets | a variety of degree `w!` | **`B` explicit diagonal scalings of a single set `Y_0`** |
| loss | — | **none — the reformulation is a bijection** |

`target_A_is_not_enough.md` §3 asked for "an auxiliary-polynomial construction for (R★) in `O(1)`
variables of controlled degree". This supplies the `O(1)`-variable *form*: the residue is now the
representation function of a `B`-fold sumset of explicitly scaled copies of one set, cut by a
hyperplane.

## 4. What it does not do — stated plainly

**It is a bijection, so the count is unchanged.** `∏_j |Y_j| ≈ 2^n` against `p^w` targets gives
the same uniform prediction `A` as before; at `(n,m,p) = (32,8,193)` the measured max is `324`
against `A = 282`, i.e. still tracking the density heuristic. **No bound has been obtained.**

**The remaining problem is the residue in new clothes:** bound the representation function of a
`B`-fold restricted sumset. Note the corpus's earlier closure of "restricted sumsets" was a
*direction* mismatch — those tools bound support from below, and we need max from above. That
objection does **not** apply here (this *is* the max), but neither do the tools; the sumset
literature's max-representation results are exactly what lit sweep #30 Target D recorded as
`[NOT FOUND]`.

**Honest status:** a change of form with a proved exactness statement, and the first encoding in
this corpus with `O(1)` variables. Whether the form admits a bound is untested.

## 5. What to try next on it

Two concrete things this form makes askable that the variety form did not:

1. **`B = 2`.** At `γ` near `1/4`, `B = 2` and the question becomes
   `max_z |Y_0 ∩ D_{g}^{-1}(z − Y_0)|` — a **single intersection of two explicit sets**, one a
   diagonal rescaling of the other. That is a finite, checkable question at moderate `d₀`, and
   any bound there is a genuine data point on whether the form has purchase.
2. **The structure of `Y_0`.** `Y_0` is the syndrome image of proper subsets of `μ_{d₀}` with
   `d₀ ≈ 2w` — i.e. our own problem at gap `γ_0 = w/d₀ ≥ 1/2`, far past Johnson. So `Y_0` is a set
   about which we can prove things unconditionally, unlike the objects in every previous
   encoding. Characterising `Y_0` (its size is exactly `2^{d₀}−1`, its additive structure is not
   known) is the natural next step.
