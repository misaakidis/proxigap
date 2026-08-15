# THE DOMAIN'S DEEP STRUCTURE — the corpus's radial/angular geometry, the two functors, and the corrected criticality parameter
**2026-08-15.** Read of `corpus/ledger.json` (938 claims) against Rounds 15–17, on the user's
instruction and with its warning that the corpus may carry outdated or wrong material. It carries
both: **four of its theorems are exactly the geometry Round 17 rederived independently**, and one
of its open items is **posed for the wrong object** — which this note shows by running it.

---

## 1. The corpus's geometry, translated

| corpus (name, status) | statement | = Round 16/17 |
|---|---|---|
| `FOLDNETWORK.FILTRATION.THM` [THM, Lean] | `DepthSector k` = functions constant on the fibres of `x ↦ x^{2^k}` = **image of the k-fold pullback**; `χ_r ∈ DepthSector k ⟺ k ≤ v₂(r)` | **the quotient functor `π^*`**, and its filtration is the **2-adic valuation** |
| `ANGULAR.MOMENTUM.THM` [THM, Lean] | `Tχ_r = 2χ_{r/2}` (r even), `= 0` (r odd); rotation number `r/n` conserved | the **isotypic decomposition**: the `c=0` component survives the fold, the others die |
| `PARITY.SPLIT.THM` [THM] | the involution `ι : α ↦ −α` splits modes into odd (`−1`) / even (`+1`); a **full antipodal pair contributes 0 to every odd mode**; fixing the `k=1` mode freezes all odd modes | the **fibre** side: the char-0 relation module is the antipodal span |
| `COMB.REDUCTION.N256` [THM] | with `H = μ_4096 ≤ μ_{2^20}`, `μ_n/H ≅ μ_256`, `Y = X^{4096}`, `P_S(Y) = ∏_{α∈S}(Y−α)`, `|S| = 129`: `f_S = W − P_S` agrees with `W` on `4096·129 = 528384` points, i.e. at radius `j = 520192` | **exactly the KKH family of Round 16 at rate 1/2, `m = 4096`** |

So the corpus's **radial** axis is the tower depth = the 2-adic valuation of the mode label; its
**angular** axis is the mode label itself. Round 17's "two functors" are, in its language, the
**fold** (radial, quotient) and the **antipodal involution / parity split** (angular, fibre). The
two threads built the same object from opposite ends and never compared notes.

**One apparent conflict, resolved.** `SHELL.DESCENT.EXACT.AND.DEFICIT.INVARIANT` says "**the tower
cannot carry an induction** — the deficit profile increases down the tower, the innermost rungs are
the hardest." That is about their *deficit ledger*, and it **agrees** with Round 17's P-P4: the
recursion `s* = 1 + max_m m(σ*(n/m,k/m) − 1)` is a max over **lower bounds** (constructions), and
its maximum is attained at the *coarsest* level — "the innermost rung is the hardest" is exactly
why the tower term (2048) beats the entropy term (1408) at rate 1/16. Same phenomenon, opposite
use: they wanted the tower for an induction and it refused; we want it for an attack and it obliges.

## 2. The cross-thread finding: the same family, two challenges, 17 coordinates apart

`COMB.REDUCTION.N256` counts the level-4096 coset family as a **list**: `W` is fixed, so `f_S` is a
codeword **iff `Σ_{α∈S} α` equals the constant determined by `W`** (both are monic of degree 129, so
the `Y^{128}` coefficient must match). That single condition cuts `C(256,129)` down to

> `Λ_coset = max_σ #{S : |S| = 129, Σ_{α∈S}α = σ} = C(127,64) = 2^{123.17}` — safe by **4.83 bits**.

Round 16's MCA instantiation adds one step, KKH's quotienting: `u₀ = W/(Y−ζ)`, `u₁ = 1/(Y−ζ)`, and
`λ_S = −w_S(ζ)`. **The slope absorbs the condition.** Every `S` now contributes, and the count is
the whole `C(256,129) = 2^{252}` (capped by Lemma 3 at `2^{236}`), giving `ε_mca ≥ 2^{−20}` at the
very same radius `520192`.

> **The line's slope is a Lagrange multiplier for the `k=1` Fourier mode.** The parity split says
> fixing that one mode freezes all `n'/2` odd modes; the MCA line unfreezes exactly it. That is the
> whole difference between the two grand challenges on this family, and it is worth
> `C(256,129)/C(127,64) = 2^{128.8}` — one bit more than the prize's entire allowance.

Consequences, both checkable:

1. **The corpus's `δ* = 520192/2^20` is a list-side threshold and is not an MCA threshold.** At that
   radius `ε_mca ≥ 2^{−20}`, so `δ*_MCA < δ*_LD`.
2. The MCA threshold at rate 1/2 is the entropy one, `t* = 520175` — and
   `520192 − 520175 = **17**`, exactly the margin Round 16 measured. **The 17 coordinates are the
   gap between the two grand challenges at rate 1/2.**

## 3. Running the corpus's unrun falsifier

`OPEN.SPORADIC.N256` [OPEN, "UNRUN"] asks: *count the non-antipodal mod-p zero-sum subsets of
`μ_256`*, estimates the annealed count as `2^{n'}/p = Θ(1)` — "the same knife edge as the prize,
one level down" — and says the hunt "cannot be settled by search". It cannot be settled at
`n' = 256`; it can be **measured** at `n' = 8, 16, 32`
(`experiments/prize_round18_sporadic_census_20260815.py`).

**A. Zero-sum subsets** (their form). char-0 floor `2^{n'/2}`:

| `n'` | admissible primes | `Σ N_sp` | `Σ` annealed | ratio | primes with none |
|---|---|---|---|---|---|
| 8 | 129 | **0** | 58.5 | **0.000** | 129/129 |
| 16 | 167 | 5232 | 9857 | 0.53 | 156/167 |
| 32 | 267 | 246,342,496 | 247,334,350 | **0.996** | 0/267 |

The annealed model is exact by `n' = 32` and strongly suppressed below it. Every nonzero `N_sp` at
`n' = 16` is a **multiple of 32 = 2n'** — sporadics come in orbits under rotation (`Z ↦ ζZ`) and
complementation (`Σ_{μ_{n'}} α = 0`), so the count of *independent* relations is `N_sp/2n'`, not
`N_sp`. That alone divides the corpus's `Θ(1)` estimate at `n' = 256` by `512`.

**B. The max fibre** — the quantity that actually carries the prize. char-0 value
`C(n'/2−1,(r−1)/2)`:

| `n'`, `r` | char-0 | primes beating it | observed factors |
|---|---|---|---|
| 8, 5 | 3 | **1 / 101** (only `p=17`) | 1.33× |
| 16, 9 | 35 | **33 / 49** | 1.14× … 19.2× |

**C. And here is the error in the falsifier's statement.** Two subsets lie in the same fibre iff
their **difference** lies in the relation lattice — a vector in `{−1,0,+1}^{n'}`, *not* a subset.
The signed census:

| `n'` | `Σ N_sp^signed` | `Σ` annealed `3^{n'}/p` | ratio | primes with none |
|---|---|---|---|---|
| 8 | 480 | 1527 | 0.31 | 97/101 |
| 16 | 5,502,112 | 5,676,618 | **0.97** | **0/49** |

> **The decisive witness: `n' = 16`, `p = 257`.** Zero-sum subsets: `N_sp = 0` — *no* subset
> sporadic, so the corpus's falsifier is **not** triggered. Signed relations: `N_sp = 180,640`.
> Max fibre: **51 > 35 = C(7,4)** — the char-0 maximum is beaten by 1.46×.
> **A prime with no subset sporadic can still beat the char-0 maximum.** `OPEN.SPORADIC.N256` is
> posed for the wrong relation type; the right one is the signed (difference) relation, whose
> annealed count is `3^{n'}/p`, not `2^{n'}/p`.

## 4. The corrected criticality parameter — and why the corpus's conclusion survives anyway

The amplification of the max fibre over its char-0 value should be, structurally,

> **`Λ(p)/Λ_{char 0} ≈ 1 + (annealed sporadic relations)/(char-0 relations) = 1 + (3^{n'}/p)/3^{n'/2} = 1 + 3^{n'/2}/p`.**

Fitted against the `n' = 16` column (14 primes): `(Λ/Λ₀ − 1)·p/3^{n'/2} = 0.046, 0.018, 0.017, …`
— constant at `≈0.02` once `p ≫ n'`. So the criticality parameter is **`3^{n'/2}/p`**, not the
corpus's `2^{n'}/p`. At the prize's own cell:

| | corpus's parameter | corrected parameter |
|---|---|---|
| `n' = 256`, `p ≈ 2^{255}` | `2^{256}/p ≈ 2` — "a knife edge, Θ(1)" | `3^{128}/p = 2^{202.9−255} = **2^{−52.1}**` |

so the expected amplification of `C(127,64)` is `1 + 2^{−57.7}`. **The corpus's predicted value
`δ*_LD = 520192/2^20` is right, but its margin is not "about five sporadics away" — it is 52 bits
away**, and the reason is not the scarcity of sporadics (there are `≈2^{150}` signed ones) but that
the **char-0 antipodal relations outnumber them by `2^{52}`**. Their `Θ(1)` knife edge is an
artefact of counting subsets instead of differences.

## 5. What this buys the proof

1. **The mechanism list is now closed by structure, not by search.** The domain contributes exactly
   two functors (Round 17 P-P1), and the corpus's Lean-checked filtration theorems say the same
   thing in mode coordinates: radial = `v₂` of the mode label, angular = the mode label. Anything
   the domain can do to the code is a composite of a fold and a coset restriction.
2. **The structured sector reduces from `n = 2^20` to `n' = 256`.** The comb reduction turns
   `4096` simultaneous conditions at length `2^20` into **one** condition at length `256`. So the
   whole structured half of the prize is a question about the **relation lattice
   `L_p = {v ∈ ℤ^{256} : Σ v_i α_i ≡ 0 mod p}` and its short vectors**, with the char-0 answer
   (the antipodal span) a theorem. That is a 256-dimensional, finite, *stateable* problem — by far
   the most tractable form the structured sector has taken.
3. **The concrete target.** Bound `#{v ∈ {−1,0,1}^{256} : v ∈ L_p, v ∉ antipodal span}` from above,
   for the prize's actual `p`. Annealed it is `2^{150}`; what is needed is that it does not
   *concentrate* — i.e. that these relations do not stack into one fibre. §4's ratio `3^{n'/2}/p`
   is the honest first-order answer and is a **model**; turning it into a theorem is a
   short-vector-counting problem in a rank-128 lattice of covolume `p`, which is a classical shape
   (Minkowski gives existence, and the needed statement is the *counting* converse).
4. **What does not transfer.** The MCA side (`★₂`) is not reduced by any of this: §2 shows the
   quotienting step removes the very condition that makes the comb reduction finite-dimensional.
   The generic sector of `★₂` remains exactly where Round 15 left it.

## 6. Fences

The corpus claims quoted in §1 are read at their ledger statements, not re-verified; three carry
Lean pointers and one (`COMB.REDUCTION.N256`) is checked here indirectly by reproducing its radius
and count from the Round-16 construction. §2's arithmetic is Round 16's, already banked. §3's
censuses are **exact** enumerations (`n' = 8, 16` exhaustive; `n' = 32` meet-in-the-middle over
`2^{16}` halves) over every admissible prime in the stated ranges; the max-fibre columns are exact
maxima. §4's amplification law is **fitted at `n' = 16` over 14 primes and extrapolated by 4
octaves** — a model, explicitly, not a theorem; its structural derivation (ratio of annealed
sporadic to char-0 relations) is heuristic in the same way the corpus's own annealed estimate is.
The orbit-quantization observation (`N_sp` a multiple of `2n'`) is measured at `n' = 16` and proved
only for the rotation action. **The prize is not proved.** `HANDOFF.md` untouched per instruction.
