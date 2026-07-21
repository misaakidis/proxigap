# Entropy, the FRI fold, and what it means for design — the explanation

*2026-07-21. A self-contained account of what entropy *is* in this problem, why it leaks into
list size, how that leak maps onto FRI's folding, and the design consequences. Written after the
round-2 corrections, so nothing rests on the withdrawn "freezing transition" or the `γ`↔BCS pun.
Companion to `FRI_TRANSFER.md` (the bit accounting) and `seed_formula_lattice_gas.md` (the
lemma).*

---

## 1. The accounting: list size is an entropy deficit

Normalise the fibre distribution: `p_z = G(z)/C(n,m)`. Then `Λ_max = C(n,m)·max_z p_z`, so

```
    log₂ Λ_max  =  log₂ C(n,m)  −  H_∞           (H_∞ = min-entropy of the syndrome distribution)
```

**The list size is the configuration entropy that the syndrome fails to absorb.** Three
quantities:

| quantity | size | meaning |
|---|---|---|
| input entropy | `log₂C(n,m) ≈ n·H(μ)` | which `m`-subset was chosen |
| syndrome capacity | `w·log₂ p` | how much the map `E_w` could in principle record |
| **leak** | `log₂Λ_max` | what the syndrome cannot distinguish → the list |

**The key point, and it is easy to miss:** in the challenge regime `A = C(n,m)/p^w ≲ 1`, so
`n·H(μ) ≲ w·log₂p` — **the syndrome space is more than large enough**. A perfectly mixing map
would give `Λ_max = A = O(1)`. This is *not* a pigeonhole problem. The failure is **structural
blindness**, not lack of room.

Concretely at `n = 2^20`, `ρ = 1/2`, `γ = 1/32`: about `1.05×10⁶` bits go in, the syndrome has
`≈1.3×10⁶` bits of room, and `16` bits leak. A sliver of the total — and exactly the sliver that
costs security.

## 2. Why entropy leaks: core-invisibility

The leak has a proved mechanism. With `d₀` = least power of two exceeding `w`, partition `μ_n`
into `B = n/d₀` cosets of `μ_{d₀}`.

> **Core-invisibility lemma [THM].** A full `μ_{d₀}`-coset has `p_j = 0` for every `j = 1..w`.
> Its DFT lives only on frequencies that are multiples of `d₀`, and `0 < j ≤ w < d₀`.

So **filling a block contributes nothing to the syndrome.** Choosing *which* `m/d₀` of the `B`
blocks to fill is `log₂C(B, m/d₀) ≈ B·H(μ)` bits of input entropy that the syndrome map is
structurally incapable of seeing. Those bits have nowhere to go but into the list:

```
    Λ₀  =  C(B, m/d₀)  =  2^{B·H(μ)} ,      B = 1/(2γ)  →  log₂Λ₀ ≈ H(μ)/(2γ) .
```

This is the *entire* content of the condensate, and it is why `Λ₀` is computable in closed form
and Lean-verified: the invisible directions are exactly identified.

**The residue, restated as one question:**

> **Is core-invisibility the only blindness?**
> The condensate is entropy invisible for a *proved structural reason*. The gas is entropy that
> fails to mix for *no identified reason*. The open problem is whether the unexplained part is
> small (`poly`).

## 3. The transfer to the FRI fold — two exact correspondences

### 3.1 The blocks *are* the folding fibres

FRI folds `D → D²` each round; our fold `a ↦ a²` is the same map. After `r` rounds the domain has
`n/2^r` points, and each point is the image of a `μ_{2^r}`-coset. Setting `2^r = d₀`:

> **A `μ_{d₀}`-coset is precisely a fibre of the FRI folding map at depth `r = log₂ d₀`, and
> `B = n/d₀` is the size of the folded domain at that depth.**

So core-invisibility says: **FRI folding destroys exactly the information the syndrome could not
see anyway.** That is a coherence statement — folding is not throwing away anything the verifier
needed — and simultaneously the explanation of the condensate: that entropy has to go somewhere,
and where it goes is list size.

Depth accounting: `d₀ ≈ 2γn`, so the block scale is reached after `log₂ n − log₂ B` rounds. With
`B = 1/(2γ) = O(1)` at constant gap, **the condensate appears only in the final `log₂B = O(1)`
rounds**, when the domain has collapsed to a handful of points. Every earlier round is governed
by the gas — the open part.

### 3.2 FRI's randomness `β` is exactly the visible/invisible mixer

FRI's fold is not only the domain map: given verifier randomness `β`,

```
    f'(y)  =  even(f)(y)  +  β · odd(f)(y) ,        y = x² ,
```
splitting `f` into its even and odd parts under `x ↦ −x`. Our proved fold bijection is
`M ↔ (M², d)` with `d` the **signed fibre-difference**. These line up exactly:

| FRI | ours |
|---|---|
| even part of `f` | `M²` (the folded set) — even power sums descend verbatim, `p_{2j}(M) = p_j(M²)` |
| odd part of `f` | `d` — odd power sums become moments of `d` on a **half-window** of odd frequencies |
| the challenge `β` | the weight mixing the two sectors |

> **The verifier's folding randomness `β` is the knob that mixes the syndrome-visible (even)
> sector against the syndrome-invisible (odd) sector.** Randomness is doing precisely the job
> the deterministic syndrome cannot: exposing the odd sector.

*(Structural correspondence, not a re-derivation of FRI soundness — which additionally requires
proximity preservation under folding, a separate statement.)*

## 4. What it means for FRI design

**1. There is an optimal proximity parameter, and it is not "as close to capacity as possible."**
The condensate tax `H(ρ+γ)/(2γ)` bits is subtracted from security, so
`t(γ) = (λ + H(ρ+γ)/(2γ))/log₂(1/(ρ+γ))` has an interior minimum — `γ ≈ 1/26…1/38` (i.e. `δ`
about 0.015–0.04 short of capacity), tax ≈ 12 bits, remarkably stable across rates. Pushing
past it *costs* queries. Details and caveats in `FRI_TRANSFER.md` §5.

**2. The realizable capacity saving is ≈1.6×, not 2×.** The factor 2 is the correct ceiling;
the condensate pre-spends part of it.

**3. Soundness decomposes by folding round.** The last `O(1)` rounds are governed by the
condensate — fully classified, Lean-verified, `O(1)` degrees of freedom. All earlier rounds are
governed by the gas, which is the open residue. Any effort to sharpen FRI's per-round analysis
should be aimed at the bulk rounds; the tail is understood.

**4. The 2-power domain is the *source* of the condensate — and the alternatives we tested are
worse.** The blocks exist because `μ_n` has a `μ_{d₀}` subgroup tower; that is the same
2-smoothness that makes the FFT work (`THE_ROOT.md`). Circle domains (Mersenne31) evade the
Frobenius degeneracy but pay for it: measured effective gap `γ/2` and condensate roughly
*squared* (`circle_domain_frobenius.md`). **Domain choice does not remove the tax.**

**5. Do not attempt the capacity gap with a second-moment argument.** The minimum informative
moment order is `k* ≈ log₂ N_max ≈ log₂ n` and it *grows* with the domain, so Cauchy–Schwarz /
large-sieve methods fall further behind as deployments scale.

**6. Open, and speculative — folding arity.** FRI may fold with arity `2^a`. The block scale `d₀`
is set by `w = γn`, independent of `a`, so the gas→condensate crossover sits at round
`log₂(d₀)/a`. Whether choosing `a` so the cumulative collapse *aligns* with `d₀` (exposing the
condensate at a round boundary rather than splitting it across rounds) has any soundness
consequence is **not analysed here** and would need work. Flagged as a question, not a finding.

## 5. One-paragraph summary

The syndrome map has ample room to distinguish every `m`-subset; it fails because it is
structurally blind in identified directions. Filling a `μ_{d₀}`-coset changes nothing the
syndrome records, so the `B·H(μ)` bits choosing which blocks to fill become list size, and list
size is subtracted bit-for-bit from security. Those cosets are exactly the fibres of FRI's
folding map, so folding destroys precisely the invisible entropy — coherent, and the origin of
the condensate. FRI's challenge `β` mixes the visible (even) and invisible (odd) sectors, which
is what the verifier's randomness is *for*. The unavoidable tax scales as `1/γ`, which makes
maximal aggression toward capacity self-defeating and puts the optimum a computable distance
short of it. What remains open is whether this identified blindness is the only blindness.
