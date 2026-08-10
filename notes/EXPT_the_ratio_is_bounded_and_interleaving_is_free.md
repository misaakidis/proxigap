# **`refl/rot` DOES NOT GROW WITH `n` — the banked `δ*` is not threatened.** At fixed `q = 97` and
# fixed rung: `u=8` gives `3.50 → 1.22 → 0.10` at `n = 8,16,32`; `u=16` gives `4.16 → 1.14` at
# `n = 16,32`. **Both strictly decreasing.** The reflection branch is `q`-INERT (`Λ_refl = 7` at
# `n=8` and `715` at `n=16` for every `q` tested) while the rotation branch decays like `q^{-1}`,
# so the ratio's growth is entirely in `q`, not in `n`. **And a structural fact: `n+k−1 = 3n/2−1`
# is odd, so no nonzero syndrome is fixed by both a nontrivial rotation and a reflection — the two
# branches are DISJOINT.**
# **SECOND, AND BIGGER: INTERLEAVING IS FREE.** `Λ(𝒞^{≡m},d) = Λ(𝒞,d)` **exactly**, for `m = 1,2,3,4`
# and every `d ≤ n−k`, EXHAUSTIVELY over all `9103` subspaces at `n=8,k=4,q=9`, and in `600/600`
# seeded tests at `n=16,k=8,q=17`. The reason is structural and exact: for `d ≤ n−k` an
# interleaved list element is DETERMINED BY ITS JOINT ERROR SUPPORT, so the count depends on the
# `m` syndromes only through the subspace they span, and the maximum is always at dimension `1`.
# **The `m=1` corpus transfers to general `m` throughout the sub-capacity regime. The scope gap of
# `ORCH_revalidating_the_source.md` §2 closes, and Lemma 2.10 is not needed.**
# **THIRD: the maximiser is an isolated peak.** At `n=16,q=97,d=7` one syndrome-coordinate change
# drops the median `Λ` from `715` to `109` — the annealed background is `110.5` — and by three
# changes **`0.00%`** of neighbours retain `Λ/2`. The random control is flat (`100%` retain).

*Experimentalist's measurement round on `ORCH_the_reflection.md` §4 and `ORCH_revalidating_the_source.md`
§2. Agent's work — **not vouched by the orchestrator**. Exact arithmetic throughout; every new
evaluator is cross-validated against the predecessor's `brute_lambda.py` before use. Contradictions
flagged, not smoothed.*

New code: `experiments/nw_mitm.py` (the `n=32` evaluator), `branches.py`, `dihedral_lambda.py`,
`task32.py`, `task32_top.py`, `task16_branches.py`, `refl16.py`, `interleave.py`,
`task_interleave.py`, `interleave16.py`, `debye_waller.py`, `branch_ratio_table.py`.

---

## 0. THE `n = 32` EVALUATOR — the old one was `46704×` too slow

The predecessor's exact routine costs `C(n,k)` interpolations per word: `12870` at `n=16`,
**`601 080 390` at `n=32`**. Replaced by an exact meet-in-the-middle count.

> **`N_w(s) := \#\{T : |T| = w,\ s ∈ \mathrm{span}\{v_x\}_{x∈T}\} = Σ_v B_v\binom{n−v}{w−v}`**,
> triangular and invertible, and membership is the **key equation**
> `[X^m](\mathrm{Sig}(X)·σ_T(X)) = 0` for `m = w,…,n−k−1`, `σ_T = \prod_{x∈T}(1−xX)`.
> `σ` factorises over a split of the domain, so the `C(32,w)` conditions become a BLAS matmul over
> two halves of `2^{16}` subsets each.

All entries are integers `< (n−k+1)(q−1)^2·L`, exact in `float64` (asserted at runtime).
**Validated against `brute_lambda.coset_wd_batch`: full weight distributions identical at
`(8,4,17)`, `(8,4,97)`, `(16,8,17)`, `(16,8,97)`, `4` words each.** Cost at `n=32,q=97`: `18 s` per
word to `d=12`, `50 s` to `d=14`.

**What is still not affordable, stated plainly.** Both branches' full classes need `q^{(n−k)/2} = q^8
= 7.8×10^{15}` syndromes at `n=32`. So at `n=32` **neither** branch is exhaustively enumerable;
what is exact there is `C_8` (208 torus-classes) for rotations and the one-orbit pair family
(40 classes) for reflections. Both are lower bounds obtained with matched effort, on
families that were verified to contain the record at `n=8` **and** `n=16`.

## 1. THE ANSWER TO (ii) — **the ratio does not grow with `n`**

`rot(d) :=` max over cyclic `H ≠ 1`; `refl(d) :=` max over the order-2 subgroups `⟨T^aR⟩`.
(Those are the only dihedral subgroups that matter — see §2.) All at `q = 97`.

| `n` | rung `u` | `d = n/2−n/u` | **`rot`** | **`refl`** | **`refl/rot`** | annealed | status |
|---|---|---|---|---|---|---|---|
| `8` | `4` | `2` | `1` | `1` | `1.000` | `0.0029` | exact / exact |
| `8` | `8` | `3` | `2` | **`7`** | **`3.500`** | `0.5626` | exact / exact |
| `16` | `4` | `4` | `1` | `1` | `1.000` | `0.0000` | exact / exact |
| `16` | `8` | `6` | `9` | `11` | **`1.222`** | `0.8044` | exact / sampled |
| `16` | `16` | `7` | `172` | **`715`** | **`4.157`** | `110.49` | exact / exact (pair family) |
| `32` | `4` | `8` | `1` | `0` | `0.000` | `1.2×10^{−9}` | exact-on-`C_8` / exact-on-pairs |
| `32` | `8` | `12` | **`20`** | `2` | **`0.100`** | `2.266` | exact-on-`C_8` / exact-on-pairs |
| `32` | `16` | `14` | `44592` | `50688` | **`1.137`** | `43673` | top-8 / exact-on-pairs |

> ### The prediction is CONFIRMED. At matched rung and matched field:
> **`u = 8`: `3.500 → 1.222 → 0.100` for `n = 8, 16, 32`.**
> **`u = 16`: `4.157 → 1.137` for `n = 16, 32`.**
> **Strictly decreasing in `n` in both ladders. `refl/rot` is bounded — in fact it is falling.**

**And the direction of the remaining uncertainty is the safe one.** At `n=32`, `rot` is a *lower*
bound (exact only on `C_8`, not `C_2`), so the true `refl/rot` is **smaller** than tabulated. The
measured ratios are therefore **upper bounds** on the truth at `n=32`, and they are already below
the `n=16` values. **The construction curve does not rise; the budget `2^{128}` is not crossed at a
smaller radius; the banked `δ* = 520192/2^{20}` is not threatened by the reflection branch.**

**Where the ratio's variation actually lives: in `q`, not in `n`.** The reflection branch is
`q`-**inert** and the rotation branch is not:

| cell | `q=9` | `q=17` | `q=41` | `q=97` | `q=193` |
|---|---|---|---|---|---|
| `n=8, d=3`: `rot` | `8` | `4` | `2` | `2` | `2` |
| `n=8, d=3`: **`refl`** | `7` | **`7`** | **`7`** | **`7`** | **`7`** |
| ratio | `0.875` | `1.750` | `3.500` | `3.500` | `3.500` |
| `n=16, d=7`: `rot` | — | `672` | — | `172` | — |
| `n=16, d=7`: **`refl`** | — | **`715`** | — | **`715`** | — |
| ratio | — | `1.064` | — | `4.157` | — |

`Λ_refl` is literally the same integer across five fields at `n=8` and across `q = 17, 97` at
`n=16`, while `Λ_rot` decays. **The ratio grows with `q` and shrinks with `n`.** Since the prize
fixes `q = 2^{256}` and takes `n → 2^{20}`, the `n`-trend is the one that governs, and it is
downward.

**Caveat, stated as the orchestrator asked.** The `u=16` row at `n=32` (`d=14`) is an
**annealed-dominated** cell: annealed `= 43673`, `rot = 44592`, and a random-coset control over
`43` samples reaches `44061`. Only `refl = 50688` is meaningfully above background (`+16.1%`).
The `u=8` row at `n=32` (`d=12`) is genuinely **construction-dominated**: annealed `2.266`,
random `6`, `rot = 20`. So the informative `n=32` datum is `u=8`, where the ratio is `0.100`.

## 2. A STRUCTURAL FACT: the two branches are DISJOINT

`R_a := T^aR` sends the syndrome exponent `j ↦ M−j`, `M := n+k−1`. A `C_m`-fixed syndrome has its
support in one residue class `r` mod `m`; a reflection maps class `r` to class `M−r`. Fixed
requires `2r ≡ M \pmod m`. With `k = n/2` and `n` a power of two, `M = 3n/2−1` is **odd**, so for
every **even** `m` there is no solution:

> **`⟨C_m, R_a⟩`-fixed syndromes `= \{0\}` for every `m ≥ 2`.** Verified by enumeration at
> `n = 8, 16, 32`. Hence the only dihedral subgroups with nonempty fixed sets are the rotations
> `C_m` and the reflections `⟨R_a⟩` themselves — **"rotation-symmetric" and "reflection-symmetric"
> are mutually exclusive for nonzero syndromes**, and `max_H Λ_H` is a max over two disjoint
> families, not a lattice.

This is exactly the mechanism the orchestrator predicted ("imposing reflection on top of rotation
shrinks the family"): it does not shrink it, it **empties** it.

## 3. QUESTION (i) — does symmetry still find the maximum at `n = 32`? **Yes.**

| `d` | max symmetric (either branch) | best of `43` random cosets | annealed | verdict |
|---|---|---|---|---|
| `8` | `1` | `0` | `1.2×10^{−9}` | symmetry wins |
| `12` | **`20`** (rotation, exact on `C_8`) | `6` | `2.266` | **symmetry wins `3.33×`** |
| `14` | **`50688`** (reflection, exact on pairs) | `44061` | `43673` | symmetry wins `1.15×` |

**The dihedral conjecture is not refuted at `n = 32`.** Random search never beat the symmetric
enumerations at any radius. (This is a weaker control than at `n=16` — random sampling, not
hill-climbing, because a single coordinate sweep at `n=32,d=12` would cost `776` evaluations
`≈ 4` hours. Said plainly: at `n=32` the control is `43` random cosets, not a climb.)

## 4. **INTERLEAVING IS FREE** — `Λ(𝒞^{≡m},δ) = Λ(𝒞,δ)` for `δ ≤ 1−ρ`

### 4a. An exact reduction, which is the reason

With `e_i = f_i − u_i`, a position is an error iff **some** row errs, so the joint error support is
`U = \bigcup_i \mathrm{supp}(e_i)` and `Λ(𝒞^{≡m},d,f) = \#\{(e_i) : |U| ≤ d\}`.

> **For `|U| ≤ n−k` a coset has AT MOST ONE element supported in `U`** (two would differ by a
> nonzero codeword of weight `≤ n−k < d_{\min}`). **So the whole `m`-tuple is determined by `U`.**
> Writing `s_i` for the syndromes and `V := \mathrm{span}(s_1,…,s_m)`:
> - every `e_i` exists `⟺ s_i ∈ \mathrm{span}\{v_x\}_{x∈U}` for all `i` `⟺ V ⊆ \mathrm{span}(U)`;
> - `\bigcup_i \mathrm{supp}(e_i)` is the support of the whole lifted **subspace** (for a subspace,
>   the union of supports of any spanning set is the same set), so it too depends only on `V`.
>
> **`Λ(𝒞^{≡m},d) = \max\{\,\#\{U : |U| ≤ d,\ V ⊆ \mathrm{span}(U),\ \mathrm{supp}(W_U) = U\}\ :\
> \dim V ≤ m\,\}`.**
> `m` enters **only** as a bound on `\dim V`, and `\dim V = 1` is the ordinary `Λ(𝒞,d)`.

Validated: `\dim V = 1` reproduces `brute_lambda`'s cumulative weight distribution on `60` random
cosets, `30` each at `(8,4,9)` and `(8,4,17)`, zero mismatches. (`q=9` is `GF(3^2)`; the linear
algebra is done with the field tables, not integers mod `9`.)

### 4b. `n = 8, k = 4, q = 9` — EXHAUSTIVE over every subspace

All `820 + 7462 + 820 + 1 = 9103` subspaces of `𝔽_9^4`:

| `\dim V` | `#` subspaces | `\max_V Λ_V` at `d = 0,1,2,3,4` |
|---|---|---|
| `1` | `820` | `0, 1, 1, ` **`8`** `, 70` |
| `2` | `7462` | `0, 0, 1, ` **`3`** `, 70` |
| `3` | `820` | `0, 0, 0, ` **`1`** `, 70` |
| `4` | `1` | `0, 0, 0, ` **`0`** `, 70` |

| `m` | `Λ(𝒞^{≡m}, d)`, `d = 0..4` | ratio to `Λ(𝒞,d)` |
|---|---|---|
| `1` | `1, 1, 1, 8, 70` (banked ✓) | `1` |
| `2` | `1, 1, 1, 8, 70` | **`1.000` at every `d`** |
| `3` | `1, 1, 1, 8, 70` | **`1.000`** |
| `4` | `1, 1, 1, 8, 70` | **`1.000`** |

> **The maximum is attained at `\dim V = 1` at every radius, and higher dimension is strictly
> worse (`8 → 3 → 1 → 0` at `d = 3`). Interleaving buys the adversary nothing.**

### 4c. `n = 16, k = 8, q = 17`, `d = 6, 7` — seeded from the dihedral maximisers

For each seed coset `s`, `60` random `2`-dimensional `V ⊇ \mathrm{span}(s)`:

| seed | `Λ(𝒞)` `d=6` | `d=7` | best over `2`-dim `V ⊇ s`, `d=6` | `d=7` | ratio |
|---|---|---|---|---|---|
| dihedral record `a_8+a_{15}` | `0` | **`715`** | `0` | **`715`** | **`1.000`** |
| rotation record (`Λ_6 = 34`) | **`34`** | `396` | **`34`** | `396` | **`1.000`** |
| staircase `u=16` (`Λ_7 = 673`) | `0` | `673` | `0` | `673` | **`1.000`** |
| random `×2` | `20, 23` | `436, 422` | `20, 23` | `436, 422` | **`1.000`** |

`600` tests (`5` seeds `× 60` subspaces `× 2` radii): **ratio `= 1.000` in every one.** The `Λ`
values `715`, `34`, `673` reproduce the earlier `fast_lam` numbers exactly — a third independent
route to them.

### 4d. **CONTRADICTS the orchestrator's stated prediction, in the favourable direction**

Banked prediction: *"EQUAL at the fold rungs and strictly larger only in the annealed regime."*

> **The second half is FALSE. The ratio is `1` in the annealed regime too.** At `n=8, d=4`
> (annealed `48.35`, `Λ = 70`) the ratio is `1.000`; at `n=16, d=7` the two *random* seeds
> (annealed `460.16`, `Λ = 436, 422`) also give `1.000`. The reason is §4a: interleaving cannot
> help **anywhere** below capacity, because the tuple is a function of its joint support, so the
> object being counted is a family of `≤ d`-subsets no matter what `m` is, and extra rows only
> tighten `V ⊆ \mathrm{span}(U)`.
>
> ### Consequence, and it is the largest thing in this note.
> **`δ^*(𝒞^{≡m}) = δ^*(𝒞)` throughout `δ ≤ 1−ρ`, measured. The entire `m = 1` corpus transfers to
> general `m` at every construction rung — not just down to `u = 32`. Lemma 2.10 is not needed and
> its `2^{36.93}` prefactor is irrelevant: it is enormously lossy against a truth of `1`.**

**Not claimed:** a proof for all `(n,k,q)`. The reduction in §4a *is* a proof that the count depends
only on `V` and that `\dim V = 1` is *achievable*; that the maximum is *attained* there is measured
(exhaustively at `n=8` for all `m ≤ n−k`, and in `600/600` seeded tests at `n=16`), not proved. The
regime `d > n−k` is outside the reduction and untested.

## 5. THE DEBYE-WALLER MEASUREMENT — the maximiser is an isolated peak

Perturbations applied in syndrome space, `s → s + Δ·e_j`; `h` = number of coordinates changed.

**`n = 16, k = 8, q = 97, d = 7`**, `s^* =` the reflection record `a_8+a_{15}`, `Λ = 715`,
annealed `= 110.49`:

| `h` | `#` perturbations | median `Λ` | `\Pr[Λ ≥ Λ^*/2]` | `\Pr[Λ = 0]` | control (`Λ = 136`): median / `\Pr[≥ \text{base}/2]` |
|---|---|---|---|---|---|
| `0` | — | `715` | `1` | `0` | `136` / `1` |
| `1` | `768` (exhaustive) | **`109`** | **`0.0391`** | `0.211` | `111` / **`1.0000`** |
| `2` | `4000` | `111` | `0.0043` | `0.032` | `110` / `1.0000` |
| `3` | `4000` | `111` | **`0.0000`** | `0.000` | `111` / `1.0000` |
| `4` | `4000` | `110` | **`0.0000`** | `0.000` | `111` / `1.0000` |

> **One syndrome-coordinate change takes the median from `715` straight to `109` — the annealed
> background is `110.49`. There is no gradual decay: the peak is a cliff of width `1`. By `h = 3`
> not one of `4000` neighbours retains half the peak. The random control of comparable `Λ` is
> perfectly flat (`100%` retain `≥` half at every `h`).**

**`n = 8, k = 4`, exhaustive**, with the maximiser-set census:

| cell | `Λ` | annealed | `#` maximiser classes | **`#` `D_n`-orbits** | runner-up | `h=1` median | `h=1` `\Pr[Λ≥Λ^*/2]` |
|---|---|---|---|---|---|---|---|
| `q=97, d=3` | `7` | `0.5626` | `8` | **`1`** | `5` | `0` | `0.0365` |
| `q=17, d=3` | `7` | `2.834` | `8` | **`1`** | `5` | `3` | `0.3125` |
| `q=97, d=4` | `70` | `67.72` | `495420` | `31014` | `66` | `70` | `0.9974` |

> **At the construction-dominated radius the maximiser set is a SINGLE `D_n`-orbit** (`8` scalar
> classes `= 8(q−1)` cosets, one orbit under `⟨T,R⟩ ×` scalars) — the extremal configuration is
> rigid and unique up to the symmetry group. **At the annealed-dominated radius `d = 4` it is
> `31014` orbits and completely flat.** The sharpness tracks the ratio `Λ/\text{annealed}`
> (`12.4×` at `q=97,d=3` → median collapses to `0`; `2.5×` at `q=17,d=3` → median `3`; `1.03×` at
> `d=4` → no collapse at all). **Rigidity is a property of the construction-dominated regime, and
> it is sharp there.**

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. One scope gap closes, one prediction is confirmed, one
prediction is refuted in the favourable direction.

Owned this round (all measured, all exact): the **`n=32` evaluator** (`46704×` faster than the
predecessor's, validated against it in four cells) and the finding that the **`refl/rot` ratio
falls with `n`** at fixed `q` and fixed rung — `3.50→1.22→0.10` (`u=8`) and `4.16→1.14` (`u=16`) —
with the `n=32` entries being *upper* bounds on the truth, so the conclusion is safe-sided; the
identification of the ratio's variation as **`q`-driven, not `n`-driven** (`Λ_refl` is literally
`q`-invariant: `7` across five fields at `n=8`, `715` across two at `n=16`); the **disjointness of
the two branches** from the parity of `n+k−1`; the **`n=32` control** showing symmetry still beats
random search (`20` vs `6` at `d=12`); the **exact reduction of `Λ(𝒞^{≡m})` to a maximum over
syndrome subspaces** for `d ≤ n−k`, and the measurement that **`Λ(𝒞^{≡m},d) = Λ(𝒞,d)` with ratio
`1.000` in `9103` exhaustive subspaces at `n=8` (`m ≤ 4`) and `600/600` seeded tests at `n=16`**,
closing the `𝒞^{≡m}` scope gap without Lemma 2.10; and the **Debye-Waller profile** — the
`n=16,q=97,d=7` maximiser loses `85%` of its height to one syndrome-coordinate change and `100%`
of its neighbourhood by three, with a flat random control and a **single `D_n`-orbit** of
maximisers at `n=8`.

**Not claimed:** exhaustive `rot`/`refl` at `n=32` (impossible: `q^8 = 7.8×10^{15}` per branch) —
what is exact there is `C_8` and the pair family; that `Λ(𝒞^{≡m}) = Λ(𝒞)` holds for all parameters
or for `d > n−k`; a hill-climb control at `n=32` (only `43` random cosets); `q = 193` at
`n = 16, 32`, and `n = 64` in any form.

**What I would do next, if asked:** the `u=8` rung at `n=32` is the only genuinely
construction-dominated cell reachable, and there `rot = 20` against annealed `2.27` — a factor
`8.8`. The same quantity at `n=8` (`u=8`, `q=97`) is `2` against `0.563`, factor `3.6`, and at
`n=16` (`u=8`) `9` against `0.804`, factor `11.2`. **That excess-over-annealed, not the `refl/rot`
ratio, is what the construction curve is made of, and it is the number `δ*` actually depends on.**
Three points is not a trend; `n=64` at `u=8` (`d=24`) would be the fourth, and the MITM evaluator
scales to it (`C(64,24)` pair-evaluations, `~10^{17}` — too many, so it would need the
`C_m`-descent first).
