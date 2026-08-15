# BRAINSTORM — packing, the sphere-field, and holes, after R83–R85
**2026-08-16.** The user's three-word brief. What makes it worth running *now* rather than last
session is that R85 changed the geometry: the frontier of the prize's attack side stopped being a
question about Hamming space of dimension `2^20` and became a question about **a lattice of rank
128**. Packing language is no longer a metaphor for this problem; it is the problem.

---

## 1. There are two packings, and the small one now controls the frontier

| | **Packing A — Hamming** | **Packing B — the ternary lattice** |
|---|---|---|
| ambient | `𝔽^n`, `n = 2^20`, `\|𝔽\| ≈ 2^255` | `ℤ^{s/2}`, `s/2 = 128` |
| the spheres | balls of radius `t` around codewords | translates of `L_p = {d : Σd_iζ^i ≡ 0 mod p}` |
| the ball that matters | `t` near `n−k` | the **ternary cube** `{−1,0,1}^{128}` |
| packing regime | `t ≤ 1−√ρ` (Johnson): balls disjoint, lists constant | `λ_∞(L_p) ≥ 2`: cube meets `L_p` only at 0 |
| covering regime | `t ≥ ` Elias/GV: balls fill, lists `q^{Ω(n)}` | `3^{s/2} > p`: cube must contain lattice points |
| the prize's `δ*` | **strictly between** | **strictly between** |

**R85's reduction is a dimension collapse from `2^20` to `128`**, and it is exact, not asymptotic:
`α_S = Σ_{i∈S} ζ^i` depends only on `d(S) ∈ {−1,0,1}^{n/2}` because `ζ^{n/2} = −1`, and the fibre
over `d` is exactly `C(n/2 − z, (r−z)/2)`. Everything the attack needs about `2^{251.6}` subsets is
carried by `3^{128} = 2^{202.9}` ternary vectors.

The two regimes even have the *same shape*: "count / volume ≥ 1". Hamming: `C(n,t)/q^{n−k−t} ≥ 1`
is GV (`t_GV = 520176` at `ρ=1/2`, `b=255`). Lattice: `3^{s/2}/p ≥ 1` is the ternary threshold
(`s < 2log₃ p = 321.8`). **Both are first moments, and the corpus has now validated both** — the
orbit law to `obs/pred = 1.17` (R84), the ternary law to **1–2% over three decades of `p`** at
`n=64` (R85 §C).

## 2. The sphere-field, made concrete

The user's older triple — *balls (geometry), fields (algebra), resolution (information)* — has an
instantiation now, and the three turn out to be three parameters of **one** object:

> **`L_p^{(s)} := {d ∈ ℤ^{s/2} : Σ_{i<s/2} d_i ζ^i ≡ 0 mod p}`**
>
> - **resolution `s`** (R83's coset-closure level) sets the **rank**, `s/2`;
> - **the field** sets the **determinant**, `det L_p^{(s)} = p`;
> - **the ball** is fixed and combinatorial: the **ternary cube**.
>
> and the prize's question at the frontier is one line: **does the cube meet the lattice off the
> origin?**

That is a genuinely satisfying collapse: the "information-holography" intuition the user was
reaching for is just *the determinant is the field size and the rank is the resolution*. Bits of
field buy lattice sparsity; bits of resolution buy lattice room. The attack lives where the two
cross.

**And they cross exactly once at the prize's parameters.** At `ρ = 1/2`, `|𝔽| ≈ 2^255`:

| bound | direction | value |
|---|---|---|
| R83 resolution ceiling (`Σ_{i>ρs}C(s,i) ≥ ε*\|𝔽\|`) | `s` from **below** | `s ≥ 256` |
| R85 ternary threshold (`3^{s/2} > p` for extras to exist) | `s` from **above** | `s > 321.8` |
| radius is `1−ρ−(q+2)/s`, so larger `s` is **worse** | | optimum at the **smallest** admissible `s` |

`s` is a power of two, so **`s = 256` is the only place an attack can sit**, and there the ladder
stops at `q = 0`: the crystal family `C(128,65) = 2^{124.15}` falls **2.85 bits** short of `2^{127}`,
and extras that would supply a `q=1` family need `3^{128} = 2^{202.9} > 2^{255}` — **false by 52
bits**. Hence

> **`δ* ≤ 1 − ρ − 2/256 = 0.4921875` is pinned from *both* sides against coset-structured attacks:
> R83's ceiling stops it descending, R85's threshold stops it deepening.**

And the KKH gap is uniform: `2n/s = 8192` coordinates below capacity **at every one of the four
rates** (`s = 256`). Against the counting gap `s*` (`4113 / 3358 / 2261 / 1409`) that is a ratio of
`1.99 / 2.44 / 3.62 / 5.81` — **exactly 2 at `ρ = 1/2` and only there.** Suggestive of the fold's
factor two, but it does not survive the other rates, so it is a coincidence at `ρ=1/2` until shown
otherwise. Recorded so it is not banked.

## 3. Holes — the other half of the attack

Every proximity-gap attack in the literature is the same geometric gadget:

> **a chord of the packing whose one endpoint sits in a hole.** `u₀` is list-rich (its ball is
> crowded); `u₁` is a **deep hole** (`Δ(u₁,𝒞) ≥ δ*−1/s`, so no ball contains it); the line between
> them sweeps `≥ p/(2n)` crowded balls.

The hole is not decoration — it is what makes the *mutual* half of MCA fail. Kill the hole and the
attack degenerates. So there are two independent ways to cap the attack side, and the corpus has
been working only one of them:

1. **cap the crowding** — list sizes, the band, the crystal. R83–R85, and 2.85 bits from done at
   `s=256`.
2. **cap the holes** — the covering radius of `RS[μ_n,k]`, and the classification of deep holes.
   **Standing corpus result** (`notes/deep_hole_counterexample_attempt.md`, judged): a **single**
   deep hole `1/(x−a)`, `a ∉ μ_n`, provably **collapses** — the `(x−a)`-twist is a Hamming isometry
   and every bad-`z` witness lands in `RS_{<k+1}`, so `|Γ| ≤ |Λ(RS_{<k+1},·)|`. **Engineered
   *combinations* of deep holes are formally OPEN**, with no counterexample found (`m ≥ 2` un-scales
   to a non-standard dimension-`(k+1)` code, so the low-degree theorem mis-applies).

> **The open item under the "holes" heading is exactly: does the single-pole collapse lemma extend
> to `m ≥ 2` poles?** KKH's `u₁ = 1/(x^m − z^m)` is an `m`-pole hole with the poles at the `m`-th
> roots of `z^m` — i.e. **a coset of `μ_m`**. So KKH's hole is a *crystal* hole, not a generic one.
> That is a new observation and it is the natural bridge: **run R85's ternary reduction on the
> pole set rather than the agreement set.** The poles of `u₁` form a `μ_m`-coset; the ternary
> vector of a coset is `0`; the collapse lemma's obstruction may be exactly the same
> `L_p ∩ cube = {0}` criterion.

That is the single most promising unrun idea in this brainstorm, and it is cheap to test at
`n ≤ 64`.

## 4. What to import from sphere packing — and what not to

**Import.**
- **Theta functions / heat kernel.** `#(L_p ∩ cube)` is a theta-series coefficient, and
  `ORCH_the_kkh_correction.md` W2 already flagged *"`Θ*` IS a heat kernel"* as **"the most promising
  re-technique of a banked dead end in the session"** — but had no target. **R85 gives it one**:
  bound the number of ternary points of a rank-128 determinant-`p` lattice. Parabolic Harnack /
  Li–Yau / log-Sobolev bound exactly this, and they are insensitive to the `p`-vs-`‖x‖²` scale
  mismatch that killed Cartwright–Field by 504 bits.
- **Minkowski / Gaussian heuristic as a sanity rail.** Gaussian gives `λ₁ ≈ √(m/2πe)·p^{1/m} ≈ 10.9`
  at `m=128, p=2^255`, against `‖ternary‖₂ ≤ 11.3` — *marginal in `ℓ₂`*, which is why the correct
  count is the `ℓ_∞`/first-moment one (`3^{128}/p = 2^{−52}`) and not a norm comparison. Worth
  stating because the `ℓ₂` reading would have said "short vectors exist" and been misleading.
- **The norm certificate (R85 §D, proved).** `Σ_k|σ_k(α)|² = (n/2)‖d‖₀` exactly (cross terms cancel
  because `Σ_{k odd}ω^{km} = (n − n/2)[m=0]` for `|m| < n/2`), so AM–GM gives
  `|N(α)| ≤ z^{n/4} ≤ (n/2)^{n/4}`. **`p > (n/2)^{n/4}` ⟹ no ternary vector, rigorously.** At
  `n=256` that is `2^{448}`, which `2^{255}` misses by 193 bits — but it beats KKH's own
  `p > n^{n/2} = 2^{1024}` certificate by **576 bits**, and it is *sharp enough to be checked*:
  every exceptional prime found is far below it (largest `881` at `n=16` against `4096`; largest
  `5,153` at `n=32` against `2^{32}`).

**Do not import.**
- **Delsarte/LP and Kabatiansky–Levenshtein.** The corpus already spent a round here:
  `CHARACTER.PSD.DEAD.EIGENVECTOR` — the PSD relaxation has a dead eigenvector and returns Johnson,
  which is R59's R-T all over again (*the complete metric/tensegrity SDP dual value is exactly
  Johnson*). **Any purely metric convex relaxation returns Johnson.** That is now a theorem of the
  programme, and it disqualifies LP bounds a priori.
- **Viazovska-style magic functions.** Dimensions 8 and 24 are special; 128 is not, and the
  construction needs a modular form tied to the specific lattice. No route.

## 5. Ranked, from this brainstorm

1. **Run the ternary reduction on the POLE set** (§3): does the single-pole collapse lemma extend to
   `μ_m`-coset poles, i.e. is KKH's hole structurally the crystal? Cheap at `n ≤ 64`.
2. **Theta/heat-kernel bound on `#(L_p ∩ cube)`** (§4): the banked W2 technique, now with a target.
   A rigorous bound below `2^{127}` at `(m,p) = (128, 2^{255})` **closes the attack side at `ρ=1/2`.**
3. **Sharpen the norm certificate** from `(n/2)^{n/4} = 2^{448}` toward `2^{255}`: the AM–GM step is
   lossy (it assumes all `|σ_k(α)|` equal). A Hadamard/Mahler-measure or Bombieri-norm refinement
   would need only 193 bits to make the whole thing unconditional.
4. **Check whether `gap_KKH = 2·s*` is real** (§2) — it holds only at `ρ=1/2` so far.
5. Infinite budget (`t → ∞` queries): Lemma 6.6's `(1−δ)^t` term vanishes and soundness is *exactly*
   `ε_mca + |Λ(𝒞^{≡2},δ)|/|𝔽|` — the two grand challenges and nothing else. **Deferred by request.**

**Fences.** §2's "only place an attack can sit" is a statement about **coset-structured** attacks
only (R83's scope), and the `q`-ladder's index bookkeeping carries R83 §4's one-index ambiguity.
§3's bridge (KKH's hole is a `μ_m`-coset) is an observation, **untested**. §4's certificate is
proved; its sufficiency at the prize's field is **not** met. **Nothing here proves safety. The
prize is not proved.**
