# THE PRIZE, RIGOROUSLY — ROUND 36: re-anchored on LANDING.md — what transfers, and the line-decoding measurement
**2026-08-15.** Instruction: the corpus may be outdated or wrong; the correct definitions are in
`LANDING.md`. Re-read in full and checked against Rounds 15–35.

> **Four results.**
> 1. **Three independent confirmations** that this thread's machinery is the literature's, arrived at
>    from the other side: the season's entropy floor **is** `[DG25]` Lemma 4.20 + Elias, and its
>    corrected `t*/n = 0.49608` at rate 1/2 **equals LANDING §4's Elias radius `0.4961` to four
>    decimals**; the model's `t+1` term **is** Lemma 4.16's linear floor; Round 16's quotient family
>    **is** `[KKH26]` Corollary C.7, including the `r = ρs+1` window LANDING flags in its arithmetic
>    remark.
> 2. **The exact bridge, in the published literature.** `[KKH26]`'s **`(G,r,q)`-useful family**
>    (LANDING Def C.3: `r`-subsets with the first `q` elementary symmetric functions pinned) **is**
>    the corpus's band-vanishing PTE object, by Newton. So Rounds 31–35 classify *useful families* —
>    i.e. they bear on the **list-decoding challenge**, not on MCA directly.
> 3. **Which half is open, corrected.** LANDING §5.2/§9: `[BCHKS25]` Thm 1.9's gloss is that
>    *"improved bounds on the list-decoding radius of RS codes is a prerequisite for any new
>    proximity gaps results beyond the Johnson radius."* The attack half beyond the Elias radius is
>    **done** (`[DG25]`, `[CS25]`); the open half is **safety**, and it is gated on a list bound for
>    smooth domains. **Rounds 31–35 land exactly on that gate.**
> 4. **The community's named route, measured and found saturated.** Line decodability
>    (LANDING §6.1 Thm 4.22 / Def 4.21, `[GG25]`) tested directly on extremal pairs: the witness
>    locators have interpolation degree `d_min = B−1` — **maximal, in 6 of 6 cells**. The extremal
>    pairs are maximally non-affine tracers.

**The prize is not proved.** `HANDOFF.md` untouched per instruction.

---

## 1. Re-anchoring: which object each round was working on

`LANDING.md` is the published picture; the corpus is this repository's own research and carries its
own vocabulary. Sorting the season by which of the two grand challenges it touches:

| rounds | object worked on | which challenge |
|---|---|---|
| 15–30 | `B = #{γ : f₁+γf₂ is (S,δ)-close, the line is not}` | **exactly** LANDING Def 4.3 — `ε_mca = B/\|𝔽\|`. **The MCA challenge.** |
| 31–35 | band-vanishing PTE pairs, crystals, sporadics | the corpus's `Λ_max`; by §2 below, **the list challenge** |

That distinction was not stated sharply before this round, and it matters: the crystallography thread
is not a detour from the prize, but it is not the MCA half either.

## 2. The bridge is in the literature, and it is exact

LANDING §5.3, restating `[KKH26]` via `[ABF26]` App. C:

> **Definition C.3.** A family `F` of `r`-subsets of `G` is **`(G,r,q)`-useful** if its members'
> first `q` elementary symmetric functions are pinned to common values `λ₁,…,λ_q`.
> **Lemma C.5.** Then `|Λ(RS[𝔽,ℒ,k], 1−r/s, f)| ≥ |F|` for the explicit word `f`.

By Newton's identities, equal elementary symmetric functions `e₁..e_q` ⟺ equal power sums `p₁..p_q`.
So:

> **A `(G,r,q)`-useful family is exactly a set of `r`-subsets that are pairwise band-vanishing PTE
> pairs at band `q`** — the corpus's `MILE.PTE`, and the object of Rounds 31–35. **The list size is
> bounded below by the largest useful family**, so classifying band-vanishing configurations *is*
> the list-decoding lower-bound machinery, in the published formulation.

Consequences, now visible:

- **The crystals are the published construction.** A coset of `μ_{d₀}` has all `p_r = 0` for `r ≤ w`,
  so any set of cosets is useful — which is Corollary C.6 (all `r`-subsets, `q = 0`) and Corollary
  C.7 (antipodal pairs, `q = 1`). Theorem R-X (R32 §2) classifies the *symmetric* useful families
  completely; Theorem R-F (R31 §5) says the *asymmetric* ones exist only at finitely many primes.
- **The sporadics are what would beat KKH.** A non-block useful family larger than `C(s,r)` would
  improve the published list-size lower bound. R31 §5's finite line spectrum says at fixed `(n,w,a)`
  they exist only below `P(n,w,a)`; R34 says they are structureless by every probe built.
- **`Λ_max` is the list size.** The corpus's central quantity is `|Λ|`'s combinatorial core, so
  `MILE.NO.COUNTING`, `SPORADIC.COLLAPSE.IS.CAPACITY` and R31 §8b's deficit table are all statements
  about the **list challenge**, which LANDING §9 Thm 5.2 names as the prerequisite for the MCA half.

## 3. Three confirmations, arrived at independently

**(a) The entropy floor is `[DG25]` Lemma 4.20 + Elias.** LANDING §6.2:
`ε_ca(𝒞,δ) ≥ ((q−1)/q)·Pr_{u←𝔽ⁿ}[Δ(u,𝒞) ≤ δ]`, and Corollary 3.8 gives that probability as
`Vol_q(δ,n)/q^{n−k}`. The season's floor `C(n,t)·q^{1−σ}` is the same quantity. Checking the
corrected thresholds of Round 16 against LANDING §4's Elias radii at `log₂|𝔽| = 255`:

| rate | season `t*/n` | LANDING Elias radius | reading |
|---|---|---|---|
| 1/2 | **0.49608** | **0.4961** | **equal to four decimals** |
| 1/4 | 0.74610 | 0.7468 | season below by `7·10^{−4}` |
| 1/8 | 0.87109 | 0.8728 | season below by `1.7·10^{−3}` |
| 1/16 | 0.93555 | 0.9362 | season below by `6.5·10^{−4}` |

The agreement at rate 1/2 and the *deficits at the other three* are exactly Round 16's headline: the
entropy floor binds at rate 1/2, and the quotient/KKH family pushes the threshold **below** the Elias
radius at rates 1/4, 1/8, 1/16. Two derivations, one number.

**(b) The `t+1` term is Lemma 4.16.** LANDING §6.2: `ε_mca(𝒞,δ) ≥ min(⌊δn⌋/|𝔽|, 1)` for every linear
code at every `δ ∈ (0,δ_min)`. That is the five-term model's "localized" term, which Round 25 had to
restore after a bug produced spurious ratios. It is a published theorem, not a heuristic.

**(c) Round 16's construction is Corollary C.7.** LANDING's arithmetic remark: *"when `ρs ∈ ℕ` and
`k = ρn` exactly (as at the prize rates), C.6's window forces `r = ρs`, i.e. radius exactly `1−ρ` —
the trivial regime; sub-capacity families at exact prize rates arise from **C.7's** wider window
(`r = ρs+1`)."* Round 16 instantiated `r = k/m + 1` — the same `+1`, found by evaluating the
construction at the prize's own parameters rather than by reading the remark.

## 4. The named route, measured

LANDING §6.1 Thm 4.22 (`[GG25]` Thm 3.5), which `[ABF26]` names as *a concrete route into the grand
MCA challenge*: if `𝒞` is `(δ,α,(n+1)/|𝔽|)`-line-decodable — any codeword-valued `γ ↦ U(γ)` tracing
the line's decodings with probability `α` must be affine in `γ` with probability `≥ β` — then
`ε_mca(𝒞,δ) ≤ α`.

**A structural observation first.** On a *fixed* agreement set `S`, `U(γ) = Interp_S(f₁|_S) + γ·Interp_S(f₂|_S)`
is affine in `γ` for free. And if one `S` served two distinct bad `γ`, linearity would make the whole
line `(S,δ)`-close, so that `γ` would not be bad. **Hence each bad `γ` has its own `S`** — Round 15's
exclusion, restated — **and an affine tracer can cover only one bad `γ` at a time.** All the content
of line decodability is therefore in how `S_γ` moves with `γ`.

**Measured.** Encode `S_γ` by its locator `Λ_γ(X) = ∏_{i∉S_γ}(X−x_i) ∈ 𝔽_q^{t+1}` and compute, per
coefficient, the degree of the unique interpolant through the bad `γ`'s. `d_min` is the maximum:

| `q` | `n` | `k` | `σ` | `t` | `B` | **`d_min`** | `B−1` | `d/(B−1)` |
|---|---|---|---|---|---|---|---|---|
| 97 | 16 | 4 | 2 | 10 | 79 | **78** | 78 | **1.000** |
| 97 | 16 | 6 | 2 | 8 | 89 | **88** | 88 | **1.000** |
| 193 | 16 | 4 | 2 | 10 | 84 | **83** | 83 | **1.000** |
| 97 | 16 | 8 | 2 | 6 | 73 | **72** | 72 | **1.000** |
| 97 | 16 | 4 | 3 | 9 | 21 | **20** | 20 | **1.000** |
| 193 | 16 | 6 | 3 | 7 | 16 | **15** | 15 | **1.000** |

> **`d_min = B−1` in 6 of 6 cells — the maximum possible.** The witness locators are in general
> position as a function of `γ`: there is no algebraic selection of any degree below the trivial one.

This settles, on measurement, the strongest form of the route: **an extremal pair exhibits a tracer
that is maximally non-affine**, so line-decodability at the relevant `α` cannot be obtained by
exhibiting structure in the witnesses — it would have to be proved by excluding such pairs some other
way. It also retires Round 23's `W3` and Round 24's `T5` on their own terms rather than by the proxy
(fold-alignment) that Round 25 used: those were the same route, and the direct measurement is
`d/(B−1) = 1.000`.

## 5. What LANDING says the remaining routes are

Taking the document's own list (§11 "Named routes the community itself has put forward"):

| route | LANDING ref | status here |
|---|---|---|
| **line decoding** | §6.1 Thm 4.22, `[CGHLL26]` App. A | **measured saturated**, §4 |
| **derandomising the random-domain capacity results** | §6.1 Thm 4.15 `[GG25]`, open direction §7.6 | untouched — and it is the only route whose *positive* half is already proved for a different domain |
| **interleaving tightness** (is Lemma 2.10 tight?) | §2.2, §7.3 | untouched; `ε_mca` is interleaving-invariant (Thm 4.7) so this bears on the list side |
| **the entropy-form conjectures** | §7.2, `[CS25]` Conj 3 | **this is the conjectured answer**: `δ*` = the Elias radius. §3(a) says the season's numbers already sit there |
| **list bounds for smooth domains** | §9 Thm 5.2's gloss | **the gate.** Rounds 31–35 are machinery for exactly this |

Two readings worth stating plainly.

- **The prize's open half is safety, not attack.** LANDING §11: beyond Johnson there is *no safety
  theorem*, and no attack below `≈ capacity − Θ(1/log n)`. The season has been building attack-side
  machinery (constructions, counts, thresholds) — which is the half the literature already has.
- **"Solving" requires both sides at `ε* = 2^{−128}`**, and the conjectured `δ*` is the Elias radius.
  §3(a) shows this thread's independently-derived thresholds agree with it at rate 1/2 and fall
  *below* it at the other three, by the quotient family. **If the entropy-form conjecture is right,
  the season's table is already the correct answer at rate 1/2 — what is missing is the proof of the
  upper bound, and that is gated on smooth-domain list bounds.**

## 6. Fences

§2's identification uses Newton's identities and LANDING's quoted Def C.3 / Lemma C.5; it is an
identification of objects, and no new bound follows from it here. §3(a)'s Elias radii are LANDING's
own arithmetic at `log₂|𝔽| = 255`; the season's `t*` values are Round 16's, and the comparison is
arithmetic, not a re-derivation of either. §4's measurement is over the argmax pair returned by a
bounded adversarial search at each cell, so `B` is a lower bound on the true maximum and `d_min` is
the degree for **that** pair; it does not prove that no pair has low-degree witnesses, only that the
extremal ones found do not. Six cells, all `n = 16` or smaller. The structural observation that each
bad `γ` has its own `S` is proved above and is Round 15's exclusion. **The prize is not proved.**
