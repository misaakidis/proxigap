# Galerkin: the energy gate, and (K1) reduced to one layer

*2026-09-15. Harness `experiments/ns1003eh_galerkin.py` (25 s, `PASS H1 … H5`). Companion to
`notes/INDUCTION_REFLECTION_20260915.md`, whose §2 census this supersedes.*

---

## 0. Why Galerkin applies at all

(K1) asks that `e_j(T) ≠ 0` in `ℤ[ζ_{2h}]` for fold-injective `T`. On `K = ℚ(ζ_{2h})` the trace
form

> `⟨x, y⟩ := Tr_{K/ℚ}(x · conj y) = Σ_a σ_a(x)\overline{σ_a(y)}`

is symmetric and **positive definite**. So "`e_j(T) ≠ 0`" is literally `⟨e_j, e_j⟩ > 0` — a
coercivity statement — and the cyclotomic tower supplies a canonical hierarchy of test spaces.
That is the Galerkin set-up, and it is not a metaphor: the projection operator it produces is
already in this repo under another name (§2 below).

**What it bought:** a new, proved, purely archimedean gate (§3) that closes every layer of (K1)
except one. **What it did not buy:** any coarse test space (§2, negative).

---

## 1. The form, and why its coercivity is trivial `[P]`

In the ℤ-basis `1, ζ, …, ζ^{h−1}`, writing `e_j(T) = Σ_{y<h} D_y ζ^y`:

> `⟨x, x⟩ = h·‖D‖²` (Parseval), so **`⟨e_j, e_j⟩ / h = N_0 − N_h = Σ_y D_y²`**

where `N_0` (resp. `N_h`) counts ordered pairs of `j`-subsets of `T` whose sums agree mod `2h`
(resp. differ by `h`). Verified as an identity on every layer of four sets at `h = 8` (H1).

The coercivity constant is the **lattice minimum**: `⟨x,x⟩ ≥ h` for `x ≠ 0`, attained exactly at
the roots of unity. So Lax–Milgram gives nothing here — `⟨e_j,e_j⟩ > 0` is equivalent to what we
are trying to prove. The form alone is empty. Everything below comes from combining it with the
**peel identity**, which is the Galerkin/Strang move: coercive term versus perturbation.

---

## 2. The tower is an orthogonal multiresolution — and it does not certify (K1) `[P]` + `[T]`

Let `K_r = ℚ(ζ_{2^r})`, `d_r = 2h/2^r`, and `P_r = Tr_{K/K_r}/[K:K_r]`. Then `P_r` is the
**orthogonal projection** onto `K_r` for the trace form (adjointness of the trace), and since
`Tr_{K/K_r}(ζ^c) = [K:K_r]·ζ^c` when `d_r | c` and `0` otherwise,

> `P_r e_j(T) = Σ_{|S| = j, \; d_r \mid σ(S)} ζ^{σ(S)}`

— `P_r` simply **keeps the coefficients at positions divisible by `d_r`**. Verified exactly at
`h = 8` (H2). Consequences:

- the energy splits orthogonally, `‖e_j‖² = Σ_r ‖(P_r − P_{r−1})e_j‖²`, **every term `≥ 0`**;
- `‖e_j‖² ≥ ‖P_r e_j‖²` for every `r` — a monotone family of lower bounds;
- **§85's `π_q` is `P_r` with `q = d_r`.** The "`ℤ[ζ_8]`-component" of
  `notes/PRIZE_PROOF_NS1003_20260907.md:1988` is the Galerkin projection onto `K_3`, and the
  component grading is the grading of `D` by `v₂` of the **position index**. That is what a
  component *is*; §85 uses it without the orthogonality.

So (K1) is certified at the coarsest level `r` where the projection survives:

> `r_min(T, j) = k + 1 − max\{ v₂(y) : D_y ≠ 0 \}`.

**`[NEGATIVE]` `r_min` is unbounded.** At `n = 8, 16, 32` the maximum of `r_min` is `k+1` in every
case — the full field is sometimes needed — and the fraction certified at the coarsest levels
*decays*:

| `n` | layers (`\|T\| ≤ 5`) | `r_min = 1` | `r_min ≤ 2` | `max r_min` |
|---|---|---|---|---|
| 8 | 136 | 50–100 % | 83–100 % | 3 = `k+1` |
| 16 | 11 536 | 25–70 % | 46–95 % | 4 = `k+1` |
| 32 | 655 904 | 12–41 % | 24–65 % | 5 = `k+1` |

This is a real limit and it is worth stating in advance: **no coarse test space certifies (K1)
uniformly**, so §85's component method cannot be pushed to a general proof by going coarser. It
bounds what that whole line can deliver.

---

## 3. The energy gate `[P]`

This is the payoff, and it is Cauchy–Schwarz applied to the peel identity
`e_J(T) = e_J(T') + ζ^s e_{J−1}(T')`, `T' = T ∖ \{s\}`.

Since `|σ_a(ζ^s)| = 1` we have `‖ζ^s x‖ = ‖x‖`, so

`‖e_J(T)‖² = ‖e_J(T')‖² + ‖e_{J−1}(T')‖² + 2⟨ζ^s e_{J−1}(T'), e_J(T')⟩ ≥ (‖e_J(T')‖ − ‖e_{J−1}(T')‖)².`

Writing `N_i := ‖e_i‖²/h = Σ_y D_y(i)²`, a **positive integer**:

> **(EGATE)** `[P]` If `e_J(T) = 0` then `N_J(T∖s) = N_{J−1}(T∖s)` for **every** `s ∈ T`.
> Contrapositive: if some `s ∈ T` has `N_J(T∖s) ≠ N_{J−1}(T∖s)`, then `e_J(T) ≠ 0`.

Two remarks.

1. **It is archimedean, and independent of the valuation gate** of
   `INDUCTION_REFLECTION_20260915.md` §1 (`v(e_J(T')) ≠ v(e_{J−1}(T'))`). Measured, it is strictly
   stronger everywhere the two differ — it never fires less often, and it fires on 58 240 layers at
   `n = 32, |T| = 4` where the valuation gate fires on none.
2. **Its equality case is (ASSOC).** Equality in Cauchy–Schwarz forces
   `ζ^s e_{J−1}(T') = −e_J(T')`, which is exactly the associate condition the induction route
   arrives at. The two routes meet at the same object from opposite directions — one 2-adic, one
   archimedean.

---

## 4. The two gates close everything except one layer `[T]`

Exhaustively at `n = 8, 16, 32`, combining (EGATE) with the free gate `C(t,J)` odd:

| `n` | `\|T\|` | layers | `C(t,J)` odd | valuation gate | **energy gate** | HARD | surviving `J` |
|---|---|---|---|---|---|---|---|
| 8 | 3 | 64 | 64 | 0 | 0 | **0** | none |
| 8 | 4 | 48 | 0 | 0 | 32 | 16 | `J = 2` |
| 16 | 4 | 3 360 | 0 | 0 | 2 240 | 1 120 | `J = 2` |
| 16 | 5 | 7 168 | 3 584 | 3 584 | 3 584 | **0** | none |
| 16 | 6 | 8 960 | 3 584 | 0 | 3 584 | 1 792 | `J = 3` |
| 32 | 4 | 87 360 | 0 | 0 | 58 240 | 29 120 | `J = 2` |
| 32 | 5 | 559 104 | 279 552 | 246 784 | 279 552 | **0** | none |

> **Every layer is closed except `|T|` even, `J = |T|/2` — the central layer of an even set.**

In particular the **32 768 layers at `n = 32, |T| = 5`** that survived the valuation gate (the
`[X]` correction recorded in `INDUCTION_REFLECTION_20260915.md` §2) are now closed: odd sizes are
certified completely, at every conductor tested. **That note's §2 census is superseded by this
table** — it stands as written, with this as the later and stronger statement.

The base case `|T| = 2`, `J = 1` appears in the table as "hard" and is of course immediate:
`e_1 = ζ^a + ζ^b = 0` would need `a ≡ b + h`, which fold-injectivity forbids.

---

## 5. Why the gate is blind exactly there — in closed form `[P]` + `[T]`

The energy has a **layer-independent Hamming expansion**

> `N_j(T) = Σ_r C(t − 2r, j − r) · Δ_r(T)`, `Δ_0 = 1`, and **`Δ_1 = 0` ⟺ fold-injectivity**

(`Δ_r` = signed count of disjoint pairs `(A,B) ⊆ T`, `|A| = |B| = r`, with `σ(A) − σ(B) ≡ 0` minus
`≡ h`; verified exact on all 18 760 layers at `n = 8, 16`). Hence the gate's margin is

> `N_J − N_{J−1} = \underbrace{[C(t,J) − C(t,J−1)]}_{\text{coercive (ballot) term}} + \underbrace{Σ_{r≥2}[C(t−2r,J−r) − C(t−2r,J−r−1)]·Δ_r}_{\text{perturbation}}`

— exactly Strang's-lemma shape: the gate fires whenever the perturbation does not swallow the
ballot term. And

> `C(t,J) = C(t,J−1)` **⟺** `t` odd and `J = (t+1)/2`

(checked for `t < 30`). So the coercive term vanishes at precisely one place — the central pair of
the peeled set — and the blind spot of §4 is forced by a binomial identity, not by an accident of
the sample.

Independently, (DUAL) proves the blindness is *unavoidable*: at that pair
`e_J(T') = ζ^{σ(T')}conj(e_{J−1}(T'))`, so the two energies are not merely untested but **equal**.
This is the archimedean half of the same phenomenon `INDUCTION_REFLECTION_20260915.md` §3 proves
2-adically — and together they say the central pair is invisible to *every* place of `K`.

---

## 6. Where (K1) stands now

Composing this note with the induction note:

1. `C(t,J)` odd, or the energy gate fires ⟹ done. **Closes every layer except `|T|` even,
   `J = |T|/2`** (§4, exhaustive at `n ≤ 32`).
2. `|T| = 2` is the base case — fold-injectivity itself.
3. At the surviving layer, `e_{j+1}(T) = 0` ⟺ the two central records of `T' = T∖\{s\}` are
   associates ⟺ (Kronecker + CM) the ideal `(e_j(T'))` is conjugation-stable.
4. That locus is, measured exactly at `n ≤ 64`, precisely the **reflective** sets — and reflective
   sets are **proved** unextendable.

So (K1) reduces to the single implication **(RSC)**: *self-conjugacy of the central record forces
`T'` to be reflective* (or the weaker **(SCC)** that suffices). Both are `[C]`, verified
exhaustively at `n ≤ 64` for `|T'| ≤ 5`.

### What is owed and is not claimed

- §2's `r_min` table and §4's census are `[T]` at `n ≤ 32`; (RSC)/(SCC) remain `[C]`.
- (EGATE) and §5's identities are `[P]`, but they do **not** prove (K1) — they relocate it.
- **(K1) alone does not prove prize safety.** `THE_OCTAVE_CHAIN.md` Finding 1 (`:1566`): the safety
  half also needs S1c, S1e, **S2 (general lines — unowned)**, S3, S4.

---

## Fence

§1, §3, §5's expansion and the binomial identity are proofs, using only: the peel identity, the
positive-definiteness of the trace form on a CM field, Cauchy–Schwarz, and (DUAL) (`[P]`,
`ns1003ea`). §2's projection formula is proved; its `r_min` table and §4's census are exact
computations at `n ≤ 32`. Nothing here is a measurement presented as a theorem.

**The prize is not proved.**
