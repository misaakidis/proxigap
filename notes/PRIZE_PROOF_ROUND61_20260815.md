# THE PRIZE, RIGOROUSLY — ROUND 61: the energies *are* Gaussian, the band folds, and the crystal is the fold's fixed point
**2026-08-15.** Instruction: *we do have Gaussian energies*; what is going on in the band; get
inspiration to prove. The claim is right, it is provable in one line, and proving it exposes the
structure the whole season has been circling.

> **1. "Gaussian energies" = MDS = `k`-wise independence.** For `𝒞 = RS[𝔽,ℒ,k]` and **any** received
> word `f`, evaluation at any `k` points is a bijection `𝒞 → 𝔽^k`, so the disagreement indicators
> `1[c(x) ≠ f(x)]` are **`k`-wise independent** Bernoulli`(1−1/q)` and the energy `d(f,c)` matches
> `Binomial(n, 1−1/q)` **exactly in its first `k` moments**: `E_c[C(A(c),j)] = C(n,j)q^{−j}` with no
> error term for every `j ≤ k`. *Verified 20/20, and it fails at `j = k+1`.*
>
> **2. And that is exactly the ceiling.** The best bound obtainable from that structure alone is
> `|Λ| ≤ C(n,k)/C((1−δ)n,k)` — pure double counting — worth a radius of `δ = O(1/n)`.
> **Gaussianity is not the missing input; it is the MDS content, and it is already spent.**
>
> **3. What is going on in the band: it folds, and the fold squares the agreement rate.**
> `c(x) = c₀(x²) + x·c₁(x²)` halves both `n` and `k`, and `y = x²` is an agreement of the folded
> pair **iff both preimages `±x` are agreements of `c`** (verified exactly, 11 600 checks). So
> **`α → α²`** — verified — and a codeword stays pinned only while `α > ρ`.
>
> **4. The crystal is the fold map's FIXED POINT.** A coset `c·μ_d` is closed under negation, so
> *both* preimages of every folded point lie in it: it folds to `c²·μ_{d/2}` of the **same density**.
> **`α → α` instead of `α → α²`.** Measured: cosets hold `0.003906` for four folds while random sets
> of density `0.5` collapse `0.501 → 0.251 → 0.060 → 0.0035 → 0`. Mix them and the random part dies
> while the coset survives. **That is what the entire crystallography arc was computing.**
>
> **5. One ladder.** Surviving `t` folds ⟺ `(1−δ)^t ≥ ρ` ⟺ **`δ ≤ 1 − ρ^{1/t}`**, and `t` is
> simultaneously the fold depth and the moment order of R59 §5. `t=1` is **capacity**, `t=2` is
> **Johnson**, `t=3` is the published **`1−ρ^{1/3}`** row — reproduced exactly at all four rates.
> **The radius decreases in `t`**: Johnson is the smallest order that controls anything, and every
> higher one is worse. **The only room between Johnson and capacity is a fractional `t ∈ (1,2)`.**

---

## 1. Theorem R-G — the energies are Gaussian, and "Gaussian" means MDS

**Statement.** Let `𝒞 = RS[𝔽,ℒ,k]`, `|𝔽| = q`, and let `f ∈ 𝔽^ℒ` be arbitrary. For `c` uniform on
`𝒞`, the indicators `X_x := 1[c(x) ≠ f(x)]` are **`k`-wise independent** Bernoulli`(1−1/q)`.

*Proof.* For any `k` distinct points `x_1,…,x_k`, the evaluation map `c ↦ (c(x_1),…,c(x_k))` is a
bijection `𝒞 → 𝔽^k` (a polynomial of degree `< k` is determined by, and free on, `k` values). So
`(c(x_1),…,c(x_k))` is **uniform** on `𝔽^k`, hence the `X_{x_i}` are independent. ∎

**Corollary (the exact moment identity).** With `A(c) := #{x : c(x) = f(x)}`, for every `j ≤ k`

> **`E_c[C(A(c), j)] = C(n,j)·q^{−j}`,  exactly, for every `f`.**

Equivalently the energy distribution matches `Binomial(n,1−1/q)` in its first `k` moments. Verified
by exhaustive enumeration over the whole code at `(p,n,k) = (5,4,2), (7,6,2), (7,6,3), (11,5,2),
(13,12,2), (5,4,3)`: **exact for every `j ≤ k`, and it breaks at `j = k+1` — 20/20 cells.**

> **So the assertion is right and sharp: the code's energy landscape is a Gaussian (binomial) field,
> and "Gaussian" is precisely the MDS property.** This answers R60 §8's own fence — the GREM
> analogy's energies are not merely analogous, they are exactly binomial to order `k`.

## 2. Theorem R-G′ — and that is exactly the ceiling

Because each `k`-subset `K ⊆ ℒ` carries **exactly one** codeword agreeing with `f` on `K`,

> `Σ_{c ∈ Λ} C(A(c), k) ≤ #{(c,K) : c agrees with f on K} = C(n,k)`,

and every `c ∈ Λ(δ,f)` has `A(c) ≥ (1−δ)n`, so

> **`|Λ(𝒞,δ,f)| ≤ C(n,k) / C((1−δ)n, k)`.**

The `j`-th-moment version for `j < k` is strictly worse (it pays `q^{k−j}`), so this is the best the
whole family gives. Evaluated at `n = 2^20`:

| `ρ` | bound `≤ 2^127` only for | unique decoding | Johnson |
|---|---|---|---|
| 1/2 | `δ ≤ 1.21×10⁻⁴` | 0.2500 | 0.2929 |
| 1/4 | `δ ≤ 2.92×10⁻⁴` | 0.3750 | 0.5000 |
| 1/8 | `δ ≤ 6.29×10⁻⁴` | 0.4375 | 0.6465 |
| 1/16 | `δ ≤ 1.30×10⁻³` | 0.4688 | 0.7500 |

> **A radius of order `1/n`. Gaussianity alone is worth almost nothing** — which is the useful news:
> it says the missing input is not distributional. It is whatever makes RS more than *some*
> `k`-wise independent family of `q^k` words.

## 3. What is going on in the band: it folds, and the fold squares the agreement rate

`c(x) = c₀(x²) + x·c₁(x²)` splits a degree-`<k` codeword on `μ_n` into two degree-`<k/2` codewords
on `μ_{n/2}` — **the rate is preserved**. And for `y = x²` with preimages `±x`:

> `c(x) = f(x)` **and** `c(−x) = f(−x)`  ⟺  `c₀(y) = (f(x)+f(−x))/2` **and**
> `c₁(y) = (f(x)−f(−x))/(2x)`,

i.e. **agreement at both preimages ⟺ agreement of the interleaved pair `(c₀,c₁)`** — which is
LANDING Def 2.9's error model for `𝒞^{≡2}` verbatim (*"a position is an error if any row
disagrees"*). Verified exactly at `(p,n,k) = (17,16,4), (17,16,8), (41,8,4), (97,32,4)`: **all
11 600 checks match.**

For a generic agreement set of density `α`, both preimages land in it with probability `α²`, so

> **`α_{j+1} = α_j²`** — measured at `n = 2^18`: `0.5 → 0.2500 → 0.06252 → 0.00421` against
> `α², α⁴, α⁸ = 0.25, 0.0625, 0.0039`.

**So the fold tower is a branching random walk of depth `log₂n = 20`, the code splits at every node,
the level agreements are the increments, FRI is that walk, and MCA is the statement that its levels
are consistent.** R60's GREM hierarchy is not an analogy — it is the fold.

## 4. The crystal is the fold map's fixed point

A coset `c·μ_d` with `d` even contains `−1 = ζ_d^{d/2}`, hence is closed under negation: **both**
preimages of every folded point lie in it. It folds to `c²·μ_{d/2}` inside `μ_{n/2}`, of density
`(d/2)/(n/2) = d/n` — **unchanged**.

> **`α → α` for cosets; `α → α²` for everything else.**

| set (`n = 2^16`) | `α₀` | `α₁` | `α₂` | `α₃` | `α₄` |
|---|---|---|---|---|---|
| **coset `μ_256`** | 0.003906 | 0.003906 | 0.003906 | 0.003906 | **0.003906** |
| **coset `μ_1024`** | 0.015625 | 0.015625 | 0.015625 | 0.015625 | **0.015625** |
| random, `α = 0.50` | 0.501038 | 0.250763 | 0.060242 | 0.003540 | **0** |
| random, `α = 0.25` | 0.250153 | 0.062866 | 0.004089 | 0 | **0** |
| `μ_256 ∪ random(0.25)` | 0.254120 | 0.066589 | 0.007996 | 0.004028 | **0.003906** — the random part dies, the coset survives |

**This is the unification the season was missing.** The extremal members of the list are exactly the
**fold-invariant** agreement sets; the crystallography arc's band-vanishing cosets *are* those sets;
and Theorem R-C — *"in characteristic zero the neutral sets are exactly the `2^{n/d₀}−1` coset
unions"* — is precisely the classification of the fold map's fixed points. **R31–R58 was computing
the right object all along.** Its mod-`p` residue (R-C′, `w+3 ≤ s ≤ d₀−1`, with R50/R51's sporadic
witnesses) is exactly the statement *"are there fold-invariant agreement sets that are not cosets?"*

## 5. One ladder: `δ ≤ 1 − ρ^{1/t}`

A codeword on the level-`j` domain is pinned only while its agreement density exceeds the rate, so
the walk survives `t = 2^j` folds iff `(1−δ)^t ≥ ρ`, i.e. `δ ≤ 1 − ρ^{1/t}`. **The same exponent `t`
is R59 §5's moment order**, whose threshold was `(1−δ)^t > ρ`. Computed:

| `t` | name | `ρ=1/2` | `ρ=1/4` | `ρ=1/8` | `ρ=1/16` |
|---|---|---|---|---|---|
| **1** | capacity / annealed / 1st moment | 0.500000 | 0.750000 | 0.875000 | 0.937500 |
| **2** | **Johnson** — 2nd moment, one fold | 0.292893 | 0.500000 | 0.646447 | 0.750000 |
| **3** | the published `1−ρ^{1/3}` row | 0.206299 | 0.370039 | 0.500000 | 0.603150 |
| 4 | two folds | 0.159104 | 0.292893 | 0.405396 | 0.500000 |

Rows 1, 2, 3 reproduce LANDING §4's *capacity*, *Johnson* and *"1.5 Johnson"* rows **exactly at all
four rates**. So:

> **The moment ladder, the fold tower and the published radii table are one parameter.** The radius
> **decreases** in `t`. `t=1` is the annealed count with no correlation control; `t=2` is the
> smallest order that controls anything, and is therefore the best provable radius; every `t > 2` is
> strictly worse. **That is why everything stops at `1−√ρ`**, and it is a fifth independent
> derivation of that fact (after R59's SDP duality, the moment ladder, and the `1−√(1−δ)` identity).

## 6. Why the prize is stated for MCA

| | one fold costs |
|---|---|
| plain agreement | `α → α²` (§3; LANDING Def 2.9) |
| **MCA** | **nothing**: `ε_mca(𝒞^{≡t}, δ) = ε_mca(𝒞, δ)` exactly — LANDING Thm 4.7 [Jo26] |

> **The fold costs a square in the metric world and is free in the MCA world.** That is the
> structural reason MCA can hold past Johnson while every metric argument is pinned at `t = 2`, and
> it is why the prize is stated for MCA rather than for proximity. **The prize asks for the bound
> that survives the fold without paying the square.**

## 7. The inspiration to prove

**The target is a fractional order.** The ladder is `1 − ρ^{1/t}` and the only room between Johnson
(`t=2`) and capacity (`t=1`) is `t ∈ (1,2)`. At `ρ = 1/2`: `t = 1.6` gives `0.3516` (+0.059 over
Johnson), `t = 1.2` gives `0.4388` (+0.146), `t = 1.05` gives `0.4832`. **A fractional moment order
is exactly the Aizenman–Molchanov device** that rescues Anderson localisation when the second moment
diverges, and R60 §7 ranked it third from the physics survey; it now has an exact target and an
exact meaning — **a fractional number of folds.**

**And the safety half has a clean equivalent statement.** By §4:

> **Safety ⟺ no agreement set of density `≥ 1−δ` stays fold-invariant past the level where its
> density falls below `ρ` ⟺ the fold-invariant agreement sets are exactly the coset unions.**

That is Theorem R-C in characteristic zero, and its mod-`p` form is the open residue. **So the two
live routes are now one question asked two ways**: close R-C mod `p` on `w+3 ≤ s ≤ d₀−1`, or find a
fractional-order moment. The first is arithmetic and finite; the second is analytic.

## 8. Fences

§1 is proved and the identity is verified exhaustively over the whole code at six small cells; the
proof is elementary and uses only MDS. §2 is proved by double counting and is exact; the claim that
`j<k` is worse is arithmetic, and the claim that this is the *best from the whole family* is
restricted to bounds of the stated binomial-moment form — it does not cover bounds using more than
`k`-wise independence. §3's fold identity is proved and verified; the law `α → α²` is a **generic**
statement (verified on random sets), not a theorem about every agreement set — §4 is precisely its
failure mode. §4's coset computation is exact (a coset contains `−1` and folds to a coset); the
identification of R-C's fixed points with the fold's is a restatement, not a new theorem. §5's
survival criterion `(1−δ)^t ≥ ρ` is the heuristic "a codeword is pinned while `α > ρ`" and is
**not** a proof of the corresponding radii — what is checked is that the resulting formula
reproduces three published rows exactly, which is evidence that the parametrisation is right, not
that the rows follow from it. §6 quotes [Jo26] Thm 4.7 as recorded in LANDING; the primary source
was not read this round. §7's fractional-order target is a *target*: no fractional-moment argument
is carried out here, and there is no guarantee the ladder's formula extends below `t = 2`.
**The prize is not proved.**
