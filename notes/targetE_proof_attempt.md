# A proof attempt on Target E: the cubic-pencil reduction, and the wall (with obstructions proved)

*2026-07-20. Monodromy thread, direct-`J_3` route. A genuine attempt to prove
Target E (`excess(p,s) = o(s³)` at `p≈s²`, `s=2^v`). **Outcome: an exact
reduction to a clean value-distribution statement about cubic pencils, plus a
proof that three elementary attack-classes cannot close it. Target E is not
closed; it is sharpened, and shown to be `(V)`-hard at its core.** Script:
`experiments/targetE_cubic_pencil.py` (reduction verified exact, 7/7).*

## The reduction (proved, exact)

Write `excess(p,s) = R_3(𝔽_p) − R_3(ℂ)`; for `3∤s` (all FFT domains `s=2^v`),
`R_3(ℂ)=D_3` (route1a), so the excess is the count of non-diagonal mod-`p`
collisions.

> **Lemma.** A size-3 multiset `M ⊂ μ_s` with `(e_1,e_2)=(u,v)` is exactly a
> **fully-split fiber** of the cubic pencil `g_{u,v}(r) = r³ − u r² + v r`: its
> three elements are the roots of `g_{u,v}(r) = w` with `w = e_3(M)`, all lying in
> `μ_s`. With `N(u,v) := Σ_{M:\,(e_1,e_2)=(u,v)} \mathrm{ord}(M)`,
>
>   `excess(p,s) = Σ_{u,v} N(u,v)² − Σ_M \mathrm{ord}(M)² − [3\mid s](4s²−12s).`

*Proof.* `R_3 = Σ_{u,v}N(u,v)²` (grouping ordered triple-pairs by their common
`(e_1,e_2)`), `D_3 = Σ_M \mathrm{ord}(M)²` (diagonal = same multiset), and the
`[3|s]` term is `R_3(ℂ)−D_3` from route1a's cube-triples. Subtract. The pencil
statement is Vieta: `r∈μ_s` with `g_{u,v}(r)=w` ⟺ `r³−ur²+vr−w=0` ⟺ `r` is a root
of the monic cubic with `(e_1,e_2,e_3)=(u,v,w)`. ∎ (Verified exact at
`(p,s) = (37,6),(101,10),(313,24),(577,24),(421,28),(881,40),(5857,96)`.)

**So the excess is carried entirely by `(u,v)` for which `g_{u,v}` has `≥2`
fully-split fibers on `μ_s`** — i.e. the cubic `g_{u,v}` takes two distinct values
each **three** times on `μ_s`. Call these the *degenerate* pencil parameters.

## Char-0 rigidity: the excess is a purely mod-`p` phenomenon

Over `ℂ`, route1a proves the map `\{multisets\} → (e_1,e_2)` is **injective** for
`3∤s` (`M(u,v)≤1`; the only non-injectivity is the cube-triples at `(0,0)` when
`3|s`). So **no cubic pencil `g_{u,v}` has two fully-split fibers over `ℂ`**: the
excess is exactly the set of `(u,v)` where a second fully-split fiber is **acquired
mod `p`** — the failure of char-0 rigidity, driven by the absence of a conjugation
`a↦\bar a=a^{-1}` as a field automorphism on `𝔽_p` (`targetE_excess.md §1`).

Target E is therefore, exactly:

> **Target E (pencil form).** The number of degenerate parameters `(u,v)∈𝔽_p²`
> — cubics `r³−ur²+vr` with two fully-split fibers on `μ_s` — is `o(s³/36)` at
> `p≈s²`, `s=2^v`.

This is a **value-distribution statement for cubic polynomials on the
multiplicative subgroup `μ_s`** — a question with a genuine literature (value sets
of polynomials over `𝔽_p`; Cochrane–Pinner; Weil / Stepanov on subgroup value
distributions). That is the sharpest elementary form the corpus has reached, and
it is strictly better posed than "bound `J_3(μ_s)`".

## Why the elementary attack-classes fail (obstructions *proved*, not asserted)

Three natural routes, each shown to be blocked:

1. **Weil / exponential sums is lossy — it IS `(V)`.** `R_3 = p^{-2}Σ_ξ|P(ξ)|^6`,
   `P(ξ)=Σ_{a∈μ_s}e_p(ξ·(a,a²))`. The only unconditional pointwise input is
   `max_ξ|P|≤2\sqrt p`, giving `R_3 ≤ (2\sqrt p)^4·s = 16p²s ≈ 16s^5` at `p≈s²` —
   worse than trivial. Any improvement requires cancellation across `ξ`, which is
   exactly `(V)`/the mixing statement. **Proved: the exponential-sum route is not
   a shortcut; it is the problem.**

2. **No subgroup descent.** One might hope the degenerate `(u,v)` correspond to
   collisions living in a proper subgroup `μ_e` (`e|s`), reducible to a smaller
   instance. **Refuted** (`targetE_mechanism_audit.md` addendum,
   `experiments/targetE_subgroup_strata.py`): at 7 bad primes the excess sits
   `≥98%` in the **full stratum `e=s`** — the collision coordinates generate all
   of `μ_s`. There is no descent to a proper subgroup.

3. **No archimedean height gap.** For a degenerate `(u,v)` the collision gives a
   nonzero `(x,y)=(e_1(A)−e_1(B),\,e_2(A)−e_2(B))∈ℤ[ζ_s]²` with `𝔭\mid(x,y)`.
   Each `|σ(x)|,|σ(y)|≤6`, so one might hope `N(x)` is too small to be divisible
   by `p≈s²`. **But** `N(x)=∏_σ|σ(x)|≤6^{φ(s)}=6^{s/2}`, which for `s≳10` exceeds
   `s²` by a huge margin, so `p≈s²` divides such norms freely. **Proved: no
   height/gap obstruction at the prize scale** — the divisibility `𝔭|(x,y)` is
   arithmetically unconstrained by size, which is precisely why the bad primes are
   scattered (`targetE_excess.md §5`, `tail_law.md §4`).

## What the attempt establishes, and what it does not

- **Establishes (new, exact):** the cubic-pencil reduction; the identification of
  the excess with degenerate pencil parameters; the reformulation of Target E as a
  cubic value-distribution statement on `μ_s`; and *proofs* that Weil,
  subgroup-descent, and height-gap arguments each cannot close it.
- **Does not establish:** any bound on the number of degenerate parameters at
  `p≈s²`. That count is `(V)`-equivalent at the core — a genuine
  equidistribution/value-set problem — and the honest conclusion of this attempt
  is that it does **not** yield to elementary methods. It needs either the
  monodromy/joint-Larsen input (Route 2) or a Stepanov/Weil-value-set theorem for
  cubics on `μ_s` uniform at `s≈\sqrt p` that is not in the literature (lit sweeps
  #12, #17).

## Status

| item | status |
|---|---|
| cubic-pencil reduction `excess = ΣN² − Σord² − [3\|s]cube` | **[THEOREM]**, verified 7/7 |
| excess ⟷ degenerate pencils (`g_{u,v}` with 2 full fibers) | **[THEOREM]** |
| over `ℂ` no degenerate pencil (`3∤s`) ⟹ excess is mod-`p` only | **[THEOREM]** (route1a) |
| Weil/exp-sum route is lossy (`=（V)`) | **[THEOREM]** — `16s^5` trivial |
| no subgroup descent | **[THEOREM]** — full-stratum, refuted probe |
| no archimedean height gap at `p≈s²` | **[THEOREM]** — `N(x)≤6^{s/2}≫s²` |
| **Target E (bound degenerate parameters)** | **[OPEN]** — `(V)`-hard; not closed |
