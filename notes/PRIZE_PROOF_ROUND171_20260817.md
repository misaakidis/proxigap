# THE PRIZE — ROUND 171: the elementary connections — proximity gaps on the smooth domain are *arc geometry*; **Theorem 171-A** (a sharp gap with the optimal constant `t+1`, from MDS alone); and the exact reason every elementary route stops where it does

**2026-08-17.** The most interesting elementary connections, and one new theorem they produce.

## 1. The frame: two facts generate everything

On a smooth domain `L = μ_n`, index coordinates by `i ∈ ℤ/n` via `x = αⁱ`. Then:

- **RS`[μ_n,k]` is a cyclic code** — `f(αx)` has the same degree as `f`, so the cyclic shift is a
  code automorphism. In Fourier terms RS is the **band-limited** functions: `ĉ_j = 0` for
  `j ≥ k`. The syndrome is the high-frequency block of the DFT,
  `s_j(u) = Σ_x u(x)x^{−j}`, `j = k…n−1`, `m = n−k` values.
- **The syndrome map is linear**, so *a line of words is a line of syndromes*. And the syndrome
  of a single error `a·e_y` is
  `a·y^{−k}·v(w)`, `w = y^{−1}`, `v(w) = (1,w,…,w^{m−1})` — **a point of the moment curve**.

Hence: *`u` is `t`-close to RS ⟺ `s(u)` is a sum of `t` points of the moment curve*, and

> **MDS = "any `m` distinct points `v(w)` are linearly independent" = the moment curve is an ARC.**
> Equivalently, the parity-check matrix has maximal **spark** `m+1` — every Vandermonde minor is
> nonzero.

Everything below is these two facts.

## 2. Theorem 171-A — a sharp proximity gap with the optimal constant, proved from MDS

> ### If `3t ≤ n−k`, then for every line of words `u₀ + z·u₁`: either **every** point is `t`-close to RS, or **at most `t+1`** are.
> Sharper: at most `τ/(τ−t)`, where `τ = |S₁ ∪ S₂| ≤ 2t` is the union of the error supports of
> any two `t`-close points (`τ ≤ t` is the fully-close branch).

**Proof.** Two `t`-close points span the line, so every `s(z)` lies in `span{v(w) : w ∈ T}`,
`T = S₁∪S₂`, `τ = |T| ≤ 2t ≤ m`; by the arc property that representation is *unique*, so
`s(z) = Σ_{w∈T} a_w(z)·v(w)` with each `a_w` **affine in `z`**. If some `s(z)` were also a sum of
`≤ t` curve points off `T`, subtracting gives a vanishing combination of `≤ τ+t ≤ 3t ≤ m`
distinct curve points — impossible for an arc. So `z` is `t`-close **iff at least `τ−t` of the
`a_w` vanish at `z`**. Each `a_w` is a nonzero affine function, hence vanishes at most once, so
the total number of vanishings is `≤ τ` and `#{t\text{-close }z}·(τ−t) ≤ τ`. ∎

Two lines of algebra, no bivariate polynomials, no Johnson bound. **Optimality:** `τ = t+1` with
distinct roots gives exactly `t+1` close points, so the constant cannot be improved.

**Verified** (`experiments/prize_round171_arcbound_20260817.py`, and independently at word level
with exact distances in `prize_round171_arcgap_20260817.py`) at
`(n,k) = (16,8),(32,16),(64,32),(256,128)`, `t = 1…6`, 4000 random lines each: the bound and the
refined `τ/(τ−t)` hold in every case, `t+1` is attained, and random lines (which have `τ = 2t`)
give exactly `2` — matching `τ/(τ−t) = 2` on the nose.

**Range:** `3t ≤ n−k ⟺ δ ≤ (1−ρ)/3 = 1/6` at `ρ = 1/2`. The relative gap is
`ε = (δn+1)/|𝔽|`, *better* than the classical `n/|𝔽|` in this range.

## 3. Why every elementary route stops where it does — and they all stop for one reason

In the spark language the three classical arguments are one family:

| argument | condition | reach | what it controls |
|---|---|---|---|
| pairwise intersection: `\|S∩S'\| ≥ (1−2δ)n > k` | `2t < spark` | `δ < (1−ρ)/2` | **pairs** of error patterns |
| Bézout on `σ_t(RNC)` (degree `C(m−t,t)`) | `2t−1 < m` | `δ < (1−ρ)/2` | **pairs**, weaker constant |
| **Thm 171-A** (arc + affine roots) | `3t ≤ spark−1` | `δ ≤ (1−ρ)/3` | **triples**, optimal constant |

Unique decoding is the *pair* spark condition; the sharp gap above is the *triple* spark
condition. Each order of the argument buys a sharper constant over a shorter range. **The prize
sits at `δ = 1−ρ−3/n = 125/256`, three times past the triple condition — it is the `∞`-order
version**, which is exactly the campaign's 144-B (all collision moments collapse to the pairwise
one) seen from the elementary side. The precise failure point of §2 is nameable: *the first `t`
at which three sparse error patterns stop having a unique joint representation.*

## 4. What the smooth domain actually costs: a transitive abelian automorphism group

RS on `μ_n` is cyclic, so `Aut ⊇ ℤ/n` acts transitively on coordinates; RS on a generic
`n`-subset has (generically) no such symmetry. **Extremal configurations for any counting problem
over a symmetric object are orbits of subgroups** — so the attack ladder is indexed by the
**subgroup lattice of `ℤ/n`**, which for `n = 2^8` is a *chain*
`1 < μ_2 < μ_4 < … < μ_256`. This is the campaign's measured ladder (`t = d+1` for `d | n`,
family `C(n/d,(ρn+d)/d)`) given its elementary reason.

The Fourier face of the same fact: on `ℤ/2^k` the only available uncertainty principle is the
weak **Donoho–Stark product** bound `|supp f|·|supp f̂| ≥ n`, whose equality cases are exactly the
**subgroup-coset indicators**; on `ℤ/p` one has Tao's **sum** bound `|supp f|+|supp f̂| ≥ p+1` and
there are no subgroups, hence no extremals. (MDS itself is safe on every `n` — a *consecutive*
band gives a sum-type bound by Vandermonde. The weakness shows up only for the general-support
questions, which is where lists and gaps live.) **So the crystal is the equality case of the
uncertainty principle on `ℤ/2^k`,** and the campaign's measurement that odd-`n` domains look
generic is the statement that odd `n` has no `μ_2` to be extremal on.

## 5. The distance from capacity is the order of the stabiliser

Every additive inequality on `ℤ/n` pays a deficit equal to the order of the relevant stabiliser
subgroup (Kneser: `|A+B| ≥ |A|+|B|−|H|`). Here the field size cuts the subgroup chain off
immediately — the ladder is available only for `d ≤ n/log₂(ε*|𝔽|) = 2.016`, i.e. only the trivial
subgroup and `μ_2 = {±1}`. So the *only* stabiliser in play is the involution, `|H| = 2`, and

> `δ*_list = 1−ρ−2/n = 126/256` (agreement `k+|H|`), and
> `δ*_mca = 1−ρ−3/n = 125/256` (one further point, R142's second pinned symmetric function).

**The "one rung" is Kneser's `|H|`, and it is 2 because the field is only `2^255` — a larger
field would open `d = 4` and cost another rung.** *(Structural match, not a derivation — see
fences.)*

## 6. FRI is Littlewood–Paley on `ℤ/2^k`

The fold acts on frequencies by `e ↦ ⌊e/2⌋` with a `β^{e mod 2}` twist (R149's bit-drop law), so
the FRI tower **is the dyadic frequency filtration**: each round takes the Haar block, `RS[n,n/2]`
maps to `RS[n/2,n/4]`, and "the fold recursion is exact" is the exactness of that filtration
(Maschke; 2 invertible). The soundness question is the classical Littlewood–Paley one — whether
the dyadic blocks can conspire — which is why the campaign's fold analysis was lossless and the
residual difficulty sits entirely in the arithmetic of the domain, not the protocol.

## 7. The ledger

The smooth domain **buys**: the fold (a Littlewood–Paley filtration), the DFT (a cyclic code),
maximal dispersion for Littlewood–Offord (R167), the Fekete/equilibrium optimum of the fold's
Julia set (R170), and a Chebyshev-optimal involution quotient (R170). It **costs**: a transitive
abelian automorphism group whose subgroup chain is the extremal locus of every elementary
inequality available. **Proximity gaps on the smooth domain are precisely the accounting of that
trade, and the bill is `|H| = 2` points of agreement.**

## Fences

§2 is **proved and verified** — the proof is complete and elementary; the verification is exact
(word-level exact distances at `n=8,16`; syndrome-level exact counts at `n` up to 256, 4000 lines
per cell). Its range `δ ≤ (1−ρ)/3` is far below the prize's `δ = 125/256`; **it moves no prize
bound.** §1 and §3–§4's structural statements (cyclic code, arc = spark = MDS, Donoho–Stark
extremals, Tao's bound) are standard; the "ladder = subgroup lattice" reading is the campaign's
measured ladder re-derived qualitatively, not a new proof. §5 is a **structural match**: the
numbers `k+2` and `k+3` agree with `|H| = 2` plus R142's pinning, but no derivation here produces
the prize's answer from Kneser — treat it as an organising principle. §6 restates R149/R140.
**No bound moved. The prize is not proved.**
