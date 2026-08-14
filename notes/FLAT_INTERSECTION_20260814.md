# THREAD CLOSED, AND A NEW GEOMETRY: the prize reduces to how the flats intersect
**2026-08-14.** Instruction: continue the affine-selector thread only if it can reach capacity,
otherwise step back to `LANDING.md` and take another geometry. **It cannot, and the reason is one
line of arithmetic**, so this note closes it and opens the replacement. HANDOFF untouched.

---

## 0. Adjudication: the thread is capped, provably

`AFFINE_COLLAPSE`'s criterion is `(1−δ)³ > ρ`. At capacity `δ = 1−ρ` it reads `ρ³ > ρ`, i.e.
**`ρ² > 1`** — false at every rate. So the route stops at `δ < 1−ρ^{1/3}`, strictly below capacity
`1−ρ` by `ρ^{1/3}−ρ` (`0.294` at rate ½). Two results already registered close the escapes:
`j`-wise variants give `(1−δ)^j > ρ`, **decreasing** in `j`, so triples are optimal; and the moment
barrier shows no refinement of the estimator can move the criterion. **Thread closed.**

## 1. Back to LANDING: what the flats do when you combine them

`LANDING` §2 gives the arrangement `V_T = 𝒞 + Coord_T`. Everything so far studied a *line against*
the arrangement. Study instead **the flats against each other**. There are two operations:

> **SUM — free.** `V_A + V_B = 𝒞 + Coord_A + Coord_B = 𝒞 + Coord_{A∪B} = V_{A∪B}`. An identity,
> no hypothesis, no MDS.
>
> **INTERSECTION — not free.** `⋂_m V_{A_m} ⊇ V_{⋂_m A_m}`, with equality precisely when the flats
> meet **as minimally as possible**.

The asymmetry is the whole story, and the second line has a name: **higher-order MDS**, `MDS(ℓ)`
of Brakensiek–Gopi–Makam — "any `ℓ` subspaces formed from columns of the generator matrix intersect
as minimally as possible" (arXiv:2206.05256). They prove **generic** RS codes are `MDS(ℓ)` for all
`ℓ`, and deduce list-decoding to capacity.

## 2. The sum identity alone kills the cliques

Let `W = ⟨f₁,f₂⟩`, `dim W = 2`. For bad `γ ≠ γ'` with witnesses `T, T'`: the vectors `f₁+γf₂` and
`f₁+γ'f₂` lie in `V_T` and `V_{T'}`, and are **independent** (the matrix `[[1,γ],[1,γ']]` is
invertible), so they span `W`. Hence

> **`W ⊆ V_T + V_{T'} = V_{T ∪ T'}`, for every pair of bad slopes — unconditionally.**

This is the season's radius-doubling, obtained in one line from an identity, with **no divided
differences, no Newton relation, no cliques, and no colouring.** The entire `AFFINE_SELECTOR`
apparatus was a hand-rolled special case of `V_A + V_B = V_{A∪B}`. Measured: holds on every pair of
every line tested (`I1`).

## 3. Theorem VIII — the reduction

Write `D := ⋂_{γ≠γ'} V_{T_γ ∪ T_{γ'}}` and `T* := ⋂_{γ≠γ'}(T_γ ∪ T_{γ'}) = {x` lying in at least
`B−1` of the `T_γ}` (the two descriptions agree; measured, `I3`).

> **Theorem VIII.** Suppose the intersection is minimal, `D = V_{T*}`. Then for every `δ ≤ 1−ρ`,
> **`B ≤ ⌊δn⌋ + 1`.**
>
> *Proof.* §2 gives `W ⊆ D = V_{T*}`, so `f₁ = a+u` and `f₂ = d+v` with `a,d ∈ 𝒞` and
> `supp(u),supp(v) ⊆ T*`. Each `x ∈ T*` misses at most one `T_γ`, so `|T*| ≤ (Σ_γ|T_γ|)/(B−1) ≤
> Bt/(B−1)`, and the slices `T*_γ := T* \ T_γ = S_γ ∩ T*` are **pairwise disjoint**. Now run the
> localization of Theorem VII verbatim: `u+γv ∈ V_{T_γ}` and is supported in `T*_γ` on `S_γ`, so
> for `|T*_γ| ≤ n−k−t` the witnessing codeword vanishes on `≥ k` points hence is zero, giving
> `u = −γv` on `S_γ`; badness then forces `T*_γ ≠ ∅` (if `v|_{S_γ}=0` then `u|_{S_γ}=0` and **both**
> lie in `V_{T_γ}`), while `|T*_γ| > n−k−t ≥ 0` gives non-emptiness outright. `B` disjoint
> non-empty subsets of `T*` give `B ≤ |T*| ≤ Bt/(B−1)`, i.e. `B ≤ t+1`. ∎

**This would be the prize's safe side outright.** `B ≤ δn+1 ≈ 2²⁰` against `q = 2²⁵⁵` gives
`ε_mca ≈ 2^{−235} ≪ 2^{−128}`, at **every** radius below capacity — no Johnson, no cube root, no
criterion. The entire Grand MCA Challenge collapses onto one question: **do the flats intersect
minimally?**

## 4. What was measured — and it is a clean dichotomy

`experiments/flat_intersection_20260814.py`, `q=97, n=32, k=2`. Defect `:= dim D − (k+|T*|) ≥ 0`.

| line | `t` | `B` | `t+1` | `|T*|` | `dim D` | `dim V_{T*}` | **defect** |
|---|---|---|---|---|---|---|---|
| census witness | 24 | **58** | 25 | 0 | 17 | 2 | **15** |
| monomial `(17,8)` | 24 | **33** | 25 | 0 | 8 | 2 | **6** |
| monomial `(9,5)` | 24 | 25 | 25 | 0 | 16 | 2 | **14** |
| extremal `t=8` | 8 | 9 | 9 | 9 | 11 | 11 | **0** |
| extremal `t=12` | 12 | 13 | 13 | 13 | 15 | 15 | **0** |
| extremal `t=16` | 16 | 17 | 17 | 17 | 19 | 19 | **0** |
| extremal `t=20` | 20 | 21 | 21 | 21 | 23 | 23 | **0** |
| extremal `t=24` | 24 | 25 | 25 | 25 | 27 | 27 | **0** |

**Defect `0` exactly on the lines with `B = t+1`; defect `> 0` exactly on the lines that exceed
it.** No line was found with defect `0` and `B > t+1` — which would have refuted Theorem VIII. The
reduction and the data agree perfectly, and the defect is now *the* measurable obstruction.

## 5. The verdict: the property fails, and field size cannot save it

Our own data settles the question negatively for the prize's code. The census witness has `B = 58`
against `t+1 = 25`, so by Theorem VIII the intersection **cannot** be minimal there — and indeed
the defect is 15. The smooth domain `ℒ = μ_n` is maximally structured, the opposite of the generic
evaluation sets for which `MDS(ℓ)` is known.

The obvious hope is that the prize's enormous field (`2²⁵⁵` against `n = 2²⁰`) supplies genericity.
**It does not.** Sweeping `q` at fixed `n=16, k=2` on a monomial pencil:

| `q` | 17 | 97 | 113 | 193 | 241 | 257 |
|---|---|---|---|---|---|---|
| **defect** | 6 | 6 | 6 | 6 | 6 | 6 |

**The defect is exactly `q`-flat** across a 15× range of field size — matching the program's earlier
registered `q`-flatness finding. The obstruction is the **multiplicative structure of `ℒ`**, not
`|𝔽|`. So the BGM route ("take the field large enough and RS is `MDS(ℓ)`") is unavailable here by
construction: the prize *specifies* a smooth domain.

## 6. What this buys, and where it points

**Gained.** A reduction that is strictly cleaner and strictly more general than the thread it
replaces: one identity plus one named property gives `B ≤ δn+1` at every radius below capacity,
where three rounds of clique machinery reached `1−ρ^{1/3}`. It also explains the old machinery — the
secant identity *was* `V_A+V_B = V_{A∪B}` in disguise — and it turns the prize into a single
integer per line, the defect, which is directly computable.

**The new target.** Theorem VIII needs minimality only for the specific family
`{T_γ ∪ T_{γ'}}` arising from witnesses at radius `δ`, not for all `ℓ`-tuples. So the live question
is a **partial, radius-indexed** higher-order MDS property for `μ_n` — and the measured dichotomy
(defect `0` ⟺ `B ≤ t+1`) says exactly where it must hold. Three concrete follow-ups: measure the
defect's growth in `δ` to locate where it first turns positive; test whether it vanishes below the
Johnson radius (where safety is known, so it should); and check non-smooth domains, where genericity
is available, as a control.

## 7. Fences

§2 and Theorem VIII are complete proofs from [ABF26] Def 4.3 and MDS-ness; Theorem VIII is
**conditional** on the intersection hypothesis, which our own measurements show **fails** for
`μ_n` at `t=24`. The identification of that hypothesis with BGM's `MDS(ℓ)` is by shape — their
condition is on subspaces spanned by generator-matrix columns, ours on `𝒞 + Coord_T`, which are
dual descriptions; **matching the two definitions precisely is a registered verification item**, and
nothing above depends on the identification being exact. The `q`-flatness sweep is at
`n=16, k=2` on one pencil over six fields, and shows flatness, not a theorem. Measurements are at
one small instance. **WEAK-BC and the prize remain open.** HANDOFF untouched per instruction.
