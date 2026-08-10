# **THE SATURATION DEFICIT IS NOT REALISED — but NEITHER RATE SATURATES.** At the `u=8` rung the
# `μ_2`-invariant sector maximum is **`34` at `ρ=1/2` and `34` at `ρ=1/4`** (`n=16, q=17`, BOTH
# EXACT, both against a construction count of `3`/`4`) and **`9` vs `10`** at `q=97`. The excess
# over the coset construction is `3.00×` at `ρ=1/2` and `3.33×` at `ρ=1/4` — a differential of
# `1.11×` against a predicted `2^{0.344u} = 6.7×`. **The bracket table is safe at `ρ=1/4`.**
# **But the `ρ=1/2` control FAILS: the sector does not saturate there either** (`9` against `3`).
# **CONTRADICTS `ORCH_the_saturation_deficit.md` §3's premise.** The dimension count predicts
# neither the level nor the difference; the excess is `q`- and `u`-driven and rate-independent.
# **TASK 1: disjointness SURVIVES projectively.** Zero syndromes are fixed projectively by both a
# nontrivial rotation and a reflection, in every cell tested, and the obstruction is
# **independent of the reflection conjugacy class** — the support map `j ↦ n+k−1−j` does not
# involve `i` at all. **23 live classes, not 62. No mixed branch exists.**

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic. Contradictions flagged.*
Code: `experiments/task_proj_disjoint.py`, `sector_scan.py`. Data: `lp_data/proj_disjoint.json`,
`lp_data/sector_*.json`.

---

## 1. TASK 1 — projective disjointness holds, for both reflection classes

**The obstruction is at the level of SUPPORTS, and supports are scalar-invariant**, so nothing
changes projectively. Write `c := n+k−1`.

- `T_ζ a = c_1a` with `ζ` of order `m` forces `ζ^{\,j} = c_1` for every `j ∈ S := \mathrm{supp}(a)`,
  i.e. **`S` in one residue class mod `m`** (this is the *projective* condition; the linear one is
  the stricter `S ⊆ \{j ≡ 0\}`).
- `T^iR\,a = c_2a` forces `a_{c−j} = 0 ⟺ a_j = 0`, i.e. **`c − S = S`**. The scalar `h^{ij}` cannot
  create or destroy a zero, **so this condition does not depend on `i`** — the parity of the
  reflection class is irrelevant, which settles the piece flagged as unchecked.
- Both ⟹ `2j ≡ c \pmod m` for `j ∈ S`. `k` and `n` powers of two ⟹ `c = n+k−1` **odd** ⟹ no
  solution for even `m`.

Enumerated completely (all supports, all `m | n`, `m ≥ 2`):

| `(n,k)` | `(8,4)` | `(16,8)` | `(32,16)` | `(16,4)` | `(32,8)` | `(16,12)` | `(32,24)` |
|---|---|---|---|---|---|---|---|
| `ρ` | `1/2` | `1/2` | `1/2` | `1/4` | `1/4` | `3/4` | `3/4` |
| `c = n+k−1` | `11` | `23` | `47` | `19` | `39` | `27` | `55` |
| supports fixed by **both** | **`0`** | **`0`** | **`0`** | **`0`** | **`0`** | **`0`** | **`0`** |

Verified exhaustively at the syndrome level over **all `2n` group elements** and every nonzero
syndrome:

| cell | nonzero syndromes | rot-fixed (proj, `m≥2`) | refl-fixed (proj) | reflection classes `i` seen | **fixed by BOTH** |
|---|---|---|---|---|---|
| `8,4,9` | `6560` | `160` | `640` | `0,2,4,6` (even only) | **`0`** |
| `8,4,17` | `83520` | `576` | `4608` | `0..7` (**both parities**) | **`0`** |
| `8,2,9` | `531440` | `1456` | `5824` | even | **`0`** |
| `8,6,9` | `80` | `16` | `64` | even | **`0`** |
| `16,12,17` | `83520` | `576` | `4608` | even | **`0`** |

> **At `q=17, n=8` reflections of BOTH parities have nonempty fixed sets (`i` odd and even), and
> still nothing is fixed by both. The parity obstruction is not an artefact of the `i=0` class.**
> **The dihedral conjecture has `23` live classes. There is no mixed branch to measure.**

## 2. TASK 2 — the `ρ = 1/4` hunt. **No differential excess.**

Sector = `μ_h`-invariant syndromes, `h = n/u`, dimension `(1−ρ)u`; radius `d = n−k−h`.

| `n,k` | `ρ` | `u` | `h` | `d` | sector dim | classes | **sector max `Λ`** | `C(u/2−1,ρu/2)` | `𝔽_q` staircase | staircase word `Λ` | annealed | **excess/`𝔽_q`** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `16,8` | `1/2` | `4` | `4` | `4` | `2` `(=0.50u)` | `24` **EXACT** | `1` | `1` | `1` | `1` | `0.0174` | **`1.00`** |
| `16,4` | `1/4` | `4` | `4` | `8` | `3` `(=0.75u)` | `332` **EXACT** | `2` | — | `2` | `2` | `0.1004` | **`1.00`** |
| `16,8` | `1/2` | `8` | `2` | `6` | `4` `(=0.50u)` | `1320` **EXACT** | **`34`** | `3` | `4` | `26` | `19.93` | **`8.50`** |
| `16,4` | `1/4` | `8` | `2` | `10` | `6` `(=0.75u)` | `377328` **EXACT** | **`34`** | `3` | `4` | `26` | `16.56` | **`8.50`** |

and at `q = 97`, where the cells are genuinely construction-dominated:

| `n,k` | `ρ` | `u` | `d` | classes | **sector max `Λ`** | `char 0` | `𝔽_q` stair | annealed | `Λ`/annealed | **excess/`𝔽_q`** |
|---|---|---|---|---|---|---|---|---|---|---|
| `16,8` | `1/2` | `4` | `4` | `392` **EXACT** | `1` | `1` | `1` | `1.7×10^{−5}` | `57366` | **`1.00`** |
| `16,4` | `1/4` | `4` | `8` | `9612` **EXACT** | `2` | — | `2` | `1.35×10^{−4}` | `14808` | **`1.00`** |
| `16,8` | `1/2` | `8` | `6` | `230600` **EXACT** | **`9`** | `3` | `3` | `0.8044` | `11.2` | **`3.00`** |
| `16,4` | `1/4` | `8` | `10` | `300000` sampled of `8.9×10^9` | **`10`** | `3` | `3` | `0.7789` | `12.8` | **`3.33`** |

> ### THE ANSWER TO THE DELEGATED QUESTION
> **The `ρ=1/4` sector max does NOT exceed the construction by more than the `ρ=1/2` sector does.**
> At `q=17`, `u=8`, both are **exactly `34`** — the same integer, both computed exhaustively, at
> different sector dimensions (`6` vs `4`) and different radii (`10` vs `6`). At `q=97`, `u=8`:
> `10` vs `9`, i.e. a differential of `1.11×` against a predicted `2^{0.344u} = 2^{2.75} = 6.7×`.
> **The deficit is a dimension count with nothing behind it. The four-rate bracket table does not
> need restating on this ground.**

**Robustness of the `ρ=1/4, q=97` entry.** It is a lower bound (`3×10^5` of `8.9×10^9`
projective classes, `3.4×10^{-5}`), but raising the sample from `8×10^4` to `3×10^5` did not move
it off `10`; and the `q=17` row at the same rate and rung, which *is* exhaustive over all `377328`
classes, agrees with the `ρ=1/2` value exactly. The `n=32, ρ=1/4` cells are **not run**: the MITM
evaluator needs `2.44×10^{10}` pair-evaluations per word at the `u=4` rung (`d=16`, `≈20` min/word)
and `3.4×10^{10}` at `u=8` (`d=20`), and the `C(n,k)` evaluator needs a `21.5 GB` Lagrange table.

### 2a. **CONTRADICTS `ORCH_the_saturation_deficit.md` §3 — `ρ = 1/2` does not saturate either**

Banked: *"At `ρ = 1/2` the coset construction saturates its own symmetry sector — one bit of list
per dimension of invariant syndrome space."*

> **Measured, exhaustively: at `n=16, k=8, u=8` the sector maximum is `34` (`q=17`) and `9`
> (`q=97`) against a construction count of `4` and `3`. Excess `8.50×` and `3.00×`. The `ρ=1/2`
> sector is NOT saturated.**

So the branch the orchestrator named — *"If neither does, my dimension count is wrong and I need to
know"* — is the one that fires. What the measurement says instead:

- **The `u = 4` rung saturates at BOTH rates, exactly** (`1 = 1` at `ρ=1/2`, `2 = 2` at `ρ=1/4`,
  at both fields). That rung is inside unique decoding, where `Λ ≤ 1` per coset is forced.
- **The `u = 8` rung overshoots at BOTH rates by the same factor**, and the factor is set by `q`
  (`8.50×` at `q=17`, `3.00–3.33×` at `q=97`), not by `ρ`. The construction count itself is
  `q`-dependent below `q ≈ 2^{u/2+1}` (the predecessor's §9), and the excess shrinks as `q` grows —
  consistent with the excess being a small-field artefact rather than a rate effect.

### 2b. What the winning words are — **not the coset construction**

| cell | winner's syndrome support (exponents) | weight distribution `B` |
|---|---|---|
| `ρ=1/4, q=17, u=8, d=10` | `\{4,6,8,10,12,14\}` — the **whole** sector | `B_{10}=34, B_{11}=74, B_{12}=940`, all lower `= 0` |
| `ρ=1/4, q=97, u=8, d=10` | `\{4,6,8,10,12,14\}` — the **whole** sector | `B_{10}=10, B_{11}=30, B_{12}=1520` |
| `ρ=1/2, q=17, u=8, d=6` | `\{8,10,12,14\}` — the **whole** sector | `B_6=34, B_7=362, B_8=8082` |

> **The maximiser uses every dimension of its invariant sector; the staircase word uses two
> (`\{k,k+h\}`).** So the excess is not "the construction with a different subset-sum structure" —
> it is a *dense* invariant syndrome, and its list elements sit at weight exactly `d` with nothing
> below. The coset construction is a sparse sub-family of the sector, and at `u=8` it is not the
> optimum of the sector at either rate.

## 3. Standing

**BIT-GAIN 0.0000.** No bound moves. One conjecture branch is closed, one premise is refuted.

Owned: **projective disjointness** — `0` doubly-fixed syndromes at the support level for all seven
`(n,k)` tested and at the syndrome level over all `2n` group elements in five cells, with the
obstruction shown independent of the reflection conjugacy class (**the dihedral conjecture has 23
live classes, and there is no mixed branch**); the **`ρ=1/4` sector scan**, exhaustive at
`n=16,k=4,q=17,u=8` (`377328` classes) and `u=4` at both fields, giving **sector max `34` at
`ρ=1/4` against `34` at `ρ=1/2`** and `10` against `9` at `q=97` — **a `1.11×` differential against
a predicted `6.7×`, so the deficit is not realised and the bracket table is safe**; the
**refutation of the `ρ=1/2` saturation premise** (`9` against `3` at `q=97`, exhaustive over
`230600` classes); the observation that the `u=4` rung saturates exactly at both rates while `u=8`
overshoots by a `q`-set, `ρ`-independent factor; and the identification of the sector maximiser as
a **dense** invariant syndrome using the whole sector, not a sparse coset-construction word.

**Not claimed:** any `n=32` result at `ρ=1/4` (cost given above); that the `ρ=1/4, q=97, u=8`
value `10` is the sector maximum (sampled `3.4×10^{-5}` of the sector, stable under a `3.75×`
increase in sample); anything at `ρ = 1/8` or `1/16`, where the predicted deficit is larger and the
sectors are correspondingly bigger.

**What I would do next:** the live question is no longer the deficit but the `u = 8` overshoot
itself — it is present at every rate and field measured, it is `q`-shrinking (`8.50 → 3.00`), and
the winning word is dense where the construction is sparse. **If that overshoot survives to large
`q` it is a better construction than the coset family; if it decays like `q^{-1}` it is the
pigeonhole term. One more field (`q = 193, 257` at `n=16, u=8`, exhaustive at `ρ=1/2`, sampled at
`ρ=1/4`) decides which, and it is cheap.**
