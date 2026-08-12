# The coset staircase: δ* is a QUANTIZATION ARTIFACT, the identity ½ − δ* = 1/log₂|F| is derived
# rather than observed, the ρ = 1/16 rate is predicted to differ — and my own "settled upper side"
# was wrong by 2048 grid points

*My own analytic work, prompted by nine links on degeneracy, latent heat and lattices. Script:
`experiments/orch_coset_staircase.py` — exact big-integer binomials, no Stirling in the verdicts.
Corpus coverage checked first: `entropy of fusion` and `degenerate energy` are the only two of the
nine topics with **zero** files; `Brillouin` 8, `density of states` 8, `self-adjoint` 34,
`fundamental domain` 14, `van Hove` 4, `latent heat` 7, `accidental degeneracy` 13.*

---

## 0. The correction that came out of this round, stated first

`notes/ORCH_what_i_expect.md` §2 claimed *"the upper side is settled: at `j = 520193` the corpus
exhibits `2^250.67` codewords."* **False.** At `j = 520193` that number is a *class ceiling*; the
**attaining** family sits at `j = 522240`. `GDCeiling.lean` and the ATLAS row say so explicitly
(*"the two families were conflated"*), and ROUTES.md §3420 records *"sharpness strictly between
520193 and 522240 is not established."* I re-conflated them. Corrected in place.

> **The real bracket is `δ* ∈ [0.29289…, 0.498046875)`. The window between the conjecture and the
> proved ceiling is 2048 grid points wide, not one.** Everything below is what fills that window.

> **CORRECTION (2026-08-12) — the bracket above is STALE, by 2047 grid points, against our own
> machine-checked Lean.** `Proxigap/Domain/Tower.lean : isDeltaStarGrid_lt_coset` (the general
> coset family, `c | n`, of which §1's antipodal staircase is the `c = 2` case) refutes at
> `j < 520193`, i.e. **`δ* ≤ 0.49609375`**, cited as such at `ROUTES.md:1256`. The window between
> the conjecture and the proved ceiling is **1 grid point**, not 2048. The `0.498046875` here is
> merely the `u = 512` rung of §1's own table. See `notes/ORCH_the_extinction_family.md` for the
> tower and the proof that it stops exactly one grid point above the conjecture, and
> `notes/ORCH_the_rung_ladder.md` for what §1's table implies about the ST20 rungs.

---

## 1. The staircase

Smoothness is not decoration. [ABF26] Def 2.12 (`Proxigap/Code.lean`) defines a smooth domain as a
coset of a subgroup of **2-power order**. So `n = 2^t`, and every subgroup index `u` is a power of
two. That single fact is the source of the prize's sliver, as §3 shows.

Fix a rate `ρ`, a smooth domain `μ_n`, and `u | n`. Put `H = μ_{n/u}`, labels `μ_u ≅ μ_n/H`, and
`Y = X^{n/u}`. For `S ⊆ μ_u` with `|S| = ρu + 1`, take `W` monic of `Y`-degree `|S|` and

  `f_S := W − ∏_{α∈S}(Y − α)`.

`f_S` agrees with `W` exactly on `⋃_{α∈S} C_α`, which is `(n/u)|S|` points, and `deg_Y f_S ≤ |S|−1`,
so `f_S` is a codeword **iff** the `Y^{ρu}` coefficient vanishes, i.e. iff `Σ_{α∈S} α` is the
constant `W` fixes. By the comb reduction (`ORCH_the_comb_reduction.md`, proved there and verified
exhaustively at `n′ = 8, 16`) the characteristic-zero maximum over that one condition is exact:

> ### The staircase.
> **`δ_u = 1 − ρ − 1/u`  and  `Λ_u = C(u/2 − 1, ρu/2)`, exactly, for every `u = 2^v | n`.**

At `ρ = 1/2` this reproduces both banked numbers and both banked radii — `u = 256 → (520192,
C(127,64))`, `u = 512 → (522240, C(255,128))` — which is the check that it is the right object.

| `u` | `δ_u` | `j_u` at `n = 2^20` | `log₂ Λ_u` | vs budget `2^128` |
|---|---|---|---|---|
| 64 | 0.484375 | 507904 | 28.16 | −99.84 |
| 128 | 0.4921875 | 516096 | 59.67 | −68.33 |
| **256** | **0.49609375** | **520192** | **123.17** | **−4.83** |
| **512** | **0.498046875** | **522240** | **250.67** | **+122.67** |
| 1024 | 0.499023438 | 523264 | 506.17 | +378.17 |

Each rung **doubles** the previous exponent and adds one: `log₂Λ_{2u} = 2·log₂Λ_u + 1` up to the
Stirling term, because `(u−1) = 2(u/2−1) + 1`. The ladder is its own fold.

---

## 2. Latent heat — the two zero-coverage links, and they name something real

`entropy of fusion` and `entropy of vaporization` are the only topics of the nine absent from the
corpus, and they name the shape of §1 precisely.

As `δ` sweeps upward, the exhibited entropy `log₂Λ` is **constant between rungs and jumps at the
dyadic radii `δ = 1 − ρ − 2^{-v}`**. That is a first-order transition with a latent heat, not a
continuous one. And the latent heat is computable:

> **`ΔS` at the rung `u → 2u` equals the entire entropy accumulated below it, plus one bit.**

So the staircase is a **doubling cascade** — each melting releases as much entropy as everything
that came before. (In thermodynamic terms it is all vaporization and no fusion: there is no small
step anywhere on the ladder.) In continuum form, eliminating `u`:

  `log₂Λ(δ) ≈ 1/(2(1−ρ−δ)) − 1 − ½log₂(π/(4(1−ρ−δ)))`,

which **diverges as `δ → 1 − ρ`** — capacity — and is realised only on the dyadic set. The prize is
the question of which side of the budget the last rung below the divergence falls on.

---

## 3. WHY `½ − δ* = 1/log₂|F|`: the identity is derived, and it is two coincidences stacked

The budget is `ε*|F| = 2^{L−B}` with `L = log₂|F| = 256`, `B = log₂(1/ε*) = 128`. Setting
`log₂Λ_u = L − B` and using `log₂ C(u/2−1, u/4) = u/2 − 1 − ½log₂(πu/4) + O(1/u)` gives the
**continuum crossing**

  `u_c = 2(L − B) + 2 + log₂(πu_c/4)`,  solved: **`u_c = 265.71`** (exact integer search: the
  smallest even `u` that refutes is `u = 268`).

Two separate facts then land the answer on 256:

1. **The prize sets `ε* = |F|^{−1/2}`** — `B = 128 = L/2` — so the leading term is
   `2(L − B) = L` **identically**. The factor `2` is the antipodal pairing: `u` labels carry `u/2`
   free pairs. So `u_c ≈ log₂|F|` for arithmetic reasons, not numerology.
2. **`L = 256` is itself a power of two**, so the largest available rung below `u_c` is exactly
   `2^⌊log₂ u_c⌋ = 256 = L`.

> **Hence `1 − ρ − δ* = 1/u* = 1/L = 1/log₂|F|`.** The "interesting `Θ(1/log|F|)` phenomenon" is the
> reciprocal of the coset index at which the antipodal-pair entropy `u/2` crosses the security
> budget `log₂(ε*|F|)`, rounded **down to a power of two by the smoothness axiom**.

And the `4.83`-bit shortfall is now not a mystery but a **rounding error**: the continuum wants
`u_c = 265.71` and the grid offers `256`. Exactly:

  `128 − log₂C(127,64) = 4.8286`  against  `1 + ½log₂(64π) = 4.8257`.

> **THE PRIZE'S SLIVER IS A QUANTIZATION ARTIFACT.** If smooth domains permitted `u = 268`, the
> ceiling would drop from `1/2 − 1/512` to `1/2 − 1/268` and the window would close from 2048 grid
> points to 155. The whole open interval exists because `u` must be dyadic — a consequence of
> [ABF26] Def 2.12, i.e. of the FFT-friendliness that motivates the challenge in the first place.

---

## 4. A registered forward prediction: the four prize rates do not agree

The same law run at `ρ ∈ {1/2, 1/4, 1/8, 1/16}`, all against the same `2^128`:

| `ρ` | `u_c` (exact) | last rung under budget `u*` | shortfall | first refuting rung | overshoot | predicted `δ*` |
|---|---|---|---|---|---|---|
| 1/2 | 268 | **256** | **4.83 bits** | 512 | +122.67 | `1/2 − 1/256` = 0.496093750 |
| 1/4 | 328 | 256 | 28.19 bits | 512 | +75.15 | `3/4 − 1/256` = 0.746093750 |
| 1/8 | 496 | 256 | 61.85 bits | 512 | **+7.23** | `7/8 − 1/256` = 0.871093750 |
| 1/16 | 800 | **512** | 45.03 bits | 1024 | +40.82 | `15/16 − 1/512` = 0.935546875 |

> **REGISTERED PREDICTION.** `δ*(ρ) = 1 − ρ − 1/u*(ρ)` with `u*(1/2) = u*(1/4) = u*(1/8) = 256` but
> **`u*(1/16) = 512`**. The pattern `1/2 − 1/256` does **not** continue to the fourth prize rate:
> at `ρ = 1/16` the reciprocal is `1/512`, not `1/256`.

This is falsifiable and cheap to check against any independently derived `δ*` at `ρ = 1/16`.

Two further readings fall out of the table, and both are new:

- **`ρ = 1/2` is by far the hardest of the four rates** — `4.83` bits of slack against `28.19`,
  `61.85`, `45.03`. The prize picked the tightest rate.
- **`ρ = 1/8` has the most delicate *ceiling***: its refuting rung clears the budget by only `7.23`
  bits. If any refinement of the coset construction loses `8` bits, the `ρ = 1/8` ceiling is the
  first to fall. That is the cheapest place in the whole prize to look for a broken upper bound.

---

## 5. The other seven links, priced

**Degenerate energy levels — this is the object's own name, and the symmetry accounting is exact.**
`Λ_max` *is* a degeneracy: of the level `H(S) = Σ_{α∈S} α` at fixed particle number. The
"degeneracy and symmetry" question then has a sharp answer here, in two halves:

- The **geometric** symmetry — `Dih(μ_u)`, order `2u`, computed exhaustively last round — has
  orbits of size at most `512`. So geometric symmetry can account for at most **9 of the 123.17
  bits**. The degeneracy is, in the technical sense, overwhelmingly **accidental**.
- It is nevertheless *homogeneous*: the level set is a single orbit of `S_{127}` permuting antipodal
  pair-blocks. But `S_{127}` is not a symmetry of the comb; it is a symmetry of the *relation
  module's direct-sum structure*. **The degeneracy is explained by a group that does not act on the
  domain** — which is exactly why every classification link (CFSG, Lie type, Platonic) came back
  empty, and now that emptiness has a number attached: `9` bits out of `123.17`.

**Density of states — an exact restatement, and its one tool is unavailable.** `Λ(σ)` is literally
`g(E)`, and the challenge is `‖g‖_∞ ≤ poly · mean(g)` — which `open_problem.md` already states as
"the ℓ∞ mass of power-sum fibers". DOS theory's one sharp tool is the **van Hove singularity**:
divergences of `g` at critical points of `∇ε(k)`. There is no gradient — `ε(k) = ζ^k` takes values
in `F_p`, which is unordered and un-normed. Same kill as curvature, third appearance.

**Self-adjoint operator — the absence that explains the shape of every failure.** Self-adjointness
needs an inner product; `F_p` has none. What that costs is specific and worth naming: no spectral
theorem, hence **no variational principle** — no Rayleigh quotient, no Courant–Fischer, no
min-max characterisation of an extreme eigenvalue.

> **The prize asks for a MAX and the field supplies no variational principle for one.** Every
> failed method in the ledger computes a mean (annealed, Guerra, entropy, transfer operator,
> Monte Carlo); the reason they all compute means is that means are what survives without an inner
> product. This is the ledger's 438-to-0 asymmetry, stated as a theorem-shaped absence.

**Brillouin zone / fundamental pair of periods / fundamental domain — one topic, and it renames two
things correctly.** The reduced-zone scheme identifies `k` with `k + u/2`; here
`ζ^{k+u/2} = −ζ^k`, so the identification carries a **sign** — and that sign is precisely the
parity split (`ι` acting by `(−1)^k`). Odd modes are the **zone-boundary** modes. Band folding
`μ_u → μ_{u/2}` is the fold. Both are exact renamings of banked objects, and the naming is apt
enough to keep.

The genuinely load-bearing half is **fundamental domain in the lattice sense**: `Rel_0` (the
antipodal span, rank `u/2`) sits inside `Rel_p = {v : Σv_iζ^i ≡ 0}` of `F_p`-dimension `u − 1`, and
the falsifier is a point of the box `{−1,0,1}^u` lying in `Rel_p ∖ Rel_0`. That is a covolume
question, it is exactly what `experiments/orch_successive_minima.py` measured at `n = 16`, and the
measurement said `λ_i = 1` throughout the regime of interest — the box is not the obstruction, the
count is. No new leverage; correct vocabulary for an already-measured object.

---

## 6. Standing

**BIT-GAIN 0.0000.** No upper bound on `Λ_max` is proved. §1 is an exact evaluation of *lower*-bound
constructions; §3 explains a number; §4 predicts rather than proves.

Owned this round: a **correction of a headline number in my own registered prediction** (the window
is 2048 grid points, not 1); the **coset staircase** in closed form at every rate with its
first-order/latent-heat structure; a **derivation of `1 − ρ − δ* = 1/log₂|F|`** from
`ε* = |F|^{−1/2}` plus dyadic smoothness, replacing an observed coincidence with an argument; the
statement that **the prize's 4.83-bit sliver is a quantization artifact of the smooth-domain
axiom** (continuum crossing `268`, grid offers `256`); a **registered, falsifiable prediction that
`ρ = 1/16` breaks the `1/256` pattern**; the identification of `ρ = 1/8` as the **cheapest place to
attack the ceiling** (7.23 bits); and a numerical accounting of how little of the degeneracy the
domain's symmetry group explains (9 bits of 123.17).

**Not claimed.** None of this bounds a family that does not arise from the coset construction. The
open question is unchanged and unmoved: whether ≈5 independent non-antipodal mod-`p` zero-sums exist
among 256th roots of unity.
