# Review of this session, where it sits in the corpus, and the route to the end goal

*2026-07-27. A synthesis, written at the end of a long session spent almost entirely on **Conj:SA**
and on placing it against the literature. The main finding of the review is uncomfortable and worth
stating first: **almost everything I did this session is on a rung the corpus has already banked as
non-transporting to the goal** — and the one piece that is correctly typed for the goal is the thing I
found last, by accident, while chasing a refuted prediction.*

---

## 1. The end goal, in three layers

**Layer 0 — the actual problem.** Arnon–Boneh–Fenzi, *Open Problems in List Decoding and Correlated
Agreement* (ePrint 2026/680): list-decoding and mutual correlated agreement for **Reed–Solomon codes
on a smooth, FFT/FRI-native evaluation domain** — i.e. on `μ_n` with `n = 2^v`. The deliverable is

```text
      Λ_max(γ)  ⩽  poly(n)      for some agreement rate  γ  BELOW the Johnson radius √ρ − ρ ,
```

unconditionally, on `μ_n` specifically. Folded/PV codes are a different code; generic-RS results have
the wrong quantifier, and `μ_n` is provably inside their excluded bad locus. **No unconditional
past-Johnson result exists for any specific RS evaluation set.**

**Layer 1 — what is already done** (predates this session):

| | status |
|---|---|
| MCA ⟹ list-kernel reduction (4 generator regimes) | **proved, Lean, audited faithful to 680** |
| interior bound `Λ_max ⩽ A + C(w√p+m−1, m)` for `s > w√p` | **proved, Lean** |
| `μ_s`-symmetry, polynomial condensate (Sivek tower) | **proved, Lean** |
| fixed `w`, `k = Θ(s)`: `Λ_max ⩽ poly·max(1,A)` via tilted Halász | **theorem** (dodges the `√q` wall) |
| diagonal-exact moment-curve energy `R₂ = 2s²−s` | **proved, Lean** |

**Layer 2 — the prize, and the bottleneck.** The remaining regime `w = Θ(s)` reduces — independently
from additive combinatorics and from algebraic geometry — to **(V)**: `R_k ⩽ poly(D_k + N_k)` on the
moment curve over `μ_s`, equivalently **large ℓ-adic monodromy** of
`P(ξ) = Σ_{a ∈ μ_s} ψ(ξ·(a,…,a^w))`. Empirically tight; `P/√s` is a complex Gaussian.

And the binding difficulty is banked explicitly:

> **`GAP.MUNIFORM`** — *"Conj:SA is `m = 3` and C1 needs `m = 4j` up to `Θ(n)`. There is **NO transport
> theorem in `m` anywhere in the corpus**; monotonicity in `w` and complement duality `m ↔ n−m` both
> fail to move `m` upward."*
>
> **`GAP.SA.TO.C1`** — *"Conj:SA does NOT deliver C1: `Exc` is an `ℓ²` functional and `Λ_max` is
> `ℓ^∞`. Conj:SA is the `(κ,w) = (3,2)` rung-0 case while C1 needs `κ = w = Θ(n)`."* Banked four
> times, disputed nowhere.

---

## 2. What this session actually produced

All of it on the `m = 3` rung, except where marked.

### `[TOOLING — exact, and it unlocked the rest]`
- **Lemma 6 (rotation normalisation)**: `h` is constant on `μ_n`-orbits, so scanning multisets
  containing `1` sees every fibre. `O(n³)` time, `O(n)` memory. `n = 512` went from 90 min to 0.7 s.
  Validated exactly against direct census at `n = 24, 48, 64, 96, 256`.
- **Exact `R`-moments**: `Σ_z R = n²p`, `Σ_z R² = n²p + n³(n−1)`. So `R` is **Poisson to second order
  unconditionally**, and the first deviation is `Σ_z R³` — which is exactly the hard object.
- Full-window ladders for `sup_p Σ_z C(h,2)` and for `h_max`, `n ⩽ 512` exact.

### `[REFUTATIONS of corpus claims]`
- **`h_max = 2` at `n = 2^v` is FALSE.** Verified witness: `n = 1024`, `p = 1492993`, `z = (1,170161)`,
  three multisets, two rotation orbits. (`T₂ = 0` dies with it.)
- **The `R`-route is a NO-GO**: even perfect Poisson gives `T₂/M ≈ 0.0073n`, exceeding the trivial
  `T₂ ⩽ M` for `n ≳ 137`.

### `[REFORMULATIONS]`
- **Large values**: `Conj:SA ⟺ ∫6λ⁵N(λ)dλ = O(p²)`, with the δ-ladder placing `n^{11/3}` at `δ = 2/3`
  and the interval at `δ = 2`.
- **`D₃ = 6n³` *is* the complex-Gaussian sixth moment** ⟹ `Conj:SA ⟺ S` is Gaussian at the 6th moment
  up to `O(1)`.
- **Pointwise ceiling**: even perfect `√(n log p)` cancellation delivers only `n³ log n`.

### `[LITERATURE — read from source, not from sweeps]`
- **Alon–Bourgain (GAFA 24)**: method needs `p ≳ d³` (3-term) / `p ≳ d⁴` (4-term); our window is
  `p ≍ d²`. Their 4-term result **requires `d` odd** (`−1 ∉ μ_d`) — excludes `2^v` outright. Their §4
  open problem lands at exactly `p^{1/2}` = our scale; they suspect the true threshold is `q^{2/3}`.
  Our data: at `|A| ≍ √p`, **89–100 % of window primes give a sum-free subgroup**.
- **KSV (arXiv:2005.05315)**: Conjecture 1.3 is a **Möbius** equation in two variables, not our 4-term
  sum; the `ε₀ ⩽ 1/2` "wall" does not apply because our equation already sits **at** the pigeonhole
  floor (`t⁴/p ≍ 3t²` at `t ≍ √p`). Theorem 1.2's `h^{2/3}` systems lever is confined by eq. (1.10) to
  **dilates of one curve** = syndromes on one line `e₁²/e₂ = const`, and those lines carry
  `1.000 / 1.025 / 1.000` collisions — so it collapses to `h = 1`, i.e. to the published `n^{11/3}`.

### `[THE (α,β) LADDER]` — the most useful map produced

```text
      Σ_z C(g,2)  ≪  n^{ 3 + β − α(1−δ) }
```

for a hypothetical systems bound `Σ_{i⩽h} #{(u,v) ∈ G² : P_i = 0} < C h^δ t^β`, `h ⩽ t^α`.

| cell | exponent | what it is |
|---|---|---|
| `α=0, β=2/3` | `11/3` | the published Corvaja–Zannier / OSV record |
| `α=0, β=3/5` | `18/5` | the parallel lane's result |
| `α=0, β=1/2` | `7/2` | the VSS ladder's own limit — **the `α=0` column stops here** |
| `α=2, β=2/3` | `3` | Conj:SA |

and `α_req = α_max = β/(1−δ)` **identically**: improving `β` moves the requirement and the ceiling by
the same amount. **Conj:SA sits exactly on the random-saturation boundary for every `β`.**

### `[THE STING]` with the explicit constant `12mn(m+n)g = 144g`, `144 n^{2/3} < n` only for
**`n ⩾ 2^{22}`**. The pointwise input behind the published record has **no numerical content at any
`n` anyone has computed** — the corpus tops out at `2^{10}`.

### `[THE FIBRE CAP THEOREM — and this is the one that is correctly typed]`

```text
      PRODUCT :   σ_P² − e₁σ_P + (e₂ − c) = 0        monic  ⟹  ⩽ 2 multisets per c, unconditionally
      RATIO   :   x²(1+r+r²) − e₁x(1+r) + e₂ = 0     ⟹  ⩽ 2 multisets per r, if 1+r+r² ≠ 0
```

`1 + r + r² = 0` ⟺ `r` has order 3 ⟺ `3 ∣ n`; and at `z = (0,0)` it degenerates to `0 = 0`, giving
`h(0,0) = n/3`. **The cube obstruction is exactly this degeneracy, and `(C3)` is the hypothesis that
removes it.** Pinned parameters give absolute caps (`r = −1` → 1, `r = ±i` → 2); free parameters do
not. Verified by brute force over every syndrome at 18 `(n,p)` pairs.

---

## 3. `[THE REVIEW'S ACTUAL FINDING]` almost all of this is on the wrong axis — except the caps

Line up what I produced against the two banked gaps:

| what I produced | type | moves the goal? |
|---|---|---|
| exact `Σ_z C(h,2)` ladders, `R`-moments, large-values reformulation | **`ℓ²`**, `m = 3` | **no** — `GAP.SA.TO.C1` |
| `(α,β)` ladder, `11/3`/`18/5`/`7/2` placement, the `2^{22}` sting | **`ℓ²`**, `m = 3` | **no**, but it *prices* the axis |
| relation families, `λ`-parametrisation, residue characterisation | `ℓ²`, `m = 3` | no |
| Alon–Bourgain / KSV placement | literature | no — it closes doors |
| **the fibre cap theorem** | **`ℓ^∞`**, `m = 3` | **right type, wrong `m`** |

> ### Conj:SA is a **testbed**, not a route. The corpus banked this four times; this session confirms
> it from a new direction — the `(α,β)` ladder shows the whole exponent programme terminates at `7/2`
> and that the target sits exactly at the random level, so no sharpening of the `ℓ²` object reaches it.

**The one exception.** The cap theorem is a statement of the form `max_z #{…} ⩽ 2` — an **`ℓ^∞`**
bound, the same type as `Λ_max` and as `TARGET.N8` (`max_z N_8(z) ⩽ poly(n)`). It is the only thing
this session produced that is on the correct side of `GAP.SA.TO.C1`.

It is also **stratified**: it bounds the fibre only after fixing a parameter (`c` or `r`), and the
parameter is free. So the missing step is **uniformity over the parameter** — which is structurally
the same *shape* as the missing uniformity in `m`. That is an analogy, not an identity, and I flag it
as such.

---

## 4. The route: what I would do next, in order

**(1) Stop pushing the Conj:SA exponent.** Priced, this session: the `α = 0` column ends at `7/2`, and
`α = 2` (what would give `3`) is simultaneously the requirement and the ceiling. Any further work here
is testbed work, and should be labelled as such.

**(2) Try to transport the cap mechanism in `m` — the highest-value concrete experiment.**
The caps work because *fixing one structural parameter makes the syndrome equations pin a
bounded-degree polynomial*. The question, stated so it can be tested this week:

> For `m`-subsets of `μ_n` with prescribed `(e₁, p₂)`, does fixing a sub-structure (a 2-subset's
> product, or a ratio) pin the remainder to a bounded-degree variety, with degree independent of `m`?

If yes in any form, that is the **first transport theorem in `m` in the corpus** — the thing
`GAP.MUNIFORM` says does not exist. If no, the obstruction will be explicit and worth banking. Either
outcome is worth more than another rung of the `ℓ²` ladder.

**(3) Attack `TARGET.N8` directly** (`max_z N_8(z) ⩽ poly(n)`, block-free 8-subsets with prescribed
`(e₁, p₂)`). It is the corpus's own "correctly-typed next target": same field, same domain, same
syndrome map, but `max_z` not `Σ_z(·)²` and `|S| = 4j` not `3`. Rung `j = 1` (`N_4`) is **closed**
(`N_sp ⩽ (n−3)/12`, uniform in `p`) — but the conic method used there is provably vacuous for every
`m ⩾ 5`, so `N_8` needs a genuinely new mechanism. **The cap theorem is a candidate mechanism**, which
is why (2) and (3) are the same programme approached from two ends.

**(4) Keep `JOHNSON.MILESTONE` as the scoreboard** — `Λ_max ⩽ poly(n)` unconditionally at one `γ`
below `√ρ − ρ`. Monotonicity then gives every larger `γ`. Stress-tested and *upgraded* from "modest"
to major, so it should not be promised, only aimed at.

**(5) For the other lane:** the `k = 3` twist spectrum (`STATE.md`'s named next action — pin the
twist-isotypic `H^•_c` weights to `p^{5/2}`) is the monodromy-side analogue and is theirs. Two things
from this session bear on their `s^{18/5}`: it is the `α = 0, β = 3/5` cell, and **its numerical
content starts at `n ⩾ 2^{18}` with the constant `144`** — if the VSS constant is materially smaller,
that belongs in the write-up before a referee asks.

---

## 5. Honest ledger of this session's own errors

Recorded because the pattern is the finding: **eight or so two-scale coincidences broke at the third
scale**, and two of my own models were corrected by my own follow-up.

- silent `int64` overflow at `p³ > 2⁶³` invalidated every early `n = 1024` number;
- `h_of_z` counted distinct rather than multiplicity-weighted preimages;
- "swap family is dominant (68–88 %)" — sampled only hot primes; full windows give `51/35/29 %`;
- `e₁ ∈ μ_n` "enriched `19.7×` at both scales" — broke at `n = 256` (`39.4×`);
- `λ ∈ μ_n ≡ e₁ ∈ μ_n` — identical counts at two scales, broke at the third;
- "Mann threshold at `m = 64`" — one prime per `m`; the truth is an explicit finite bad-prime set;
- flagged KSV's `h^{2/3}` as "the one unused lever" **without reading eq. (1.10)**;
- guessed `s^{18/5}` was an `α = 6/5` systems statement; it is `α = 0, β = 3/5`, pointwise;
- predicted `h ⩾ 3` syndromes would be residue; **5/5 sit on a quadrature pair**;
- published a Poisson tail ladder at **syndrome** level when `h` is orbit-constant (my own Lemma 6),
  then "refuted" it with the same error — the corrected version reverses the sign (`49×` enrichment,
  not a deficit).

---

## 6. Status

| item | tag |
|---|---|
| end goal: `Λ_max ⩽ poly(n)` past Johnson on `μ_n`, `n = 2^v` (ABF 2026/680) | **[GOAL]** |
| reduction + interior + fixed-`w` are **proved and machine-checked**; prize regime `w = Θ(s)` is open | **[LIT — corpus]** |
| bottleneck is `GAP.MUNIFORM` (no transport theorem in `m`) and `GAP.SA.TO.C1` (`ℓ²` vs `ℓ^∞`) | **[LIT — banked 4×]** |
| **this session's `ℓ²` work does not transport — Conj:SA is a testbed, and the `(α,β)` ladder prices it** | **[DERIV — the review's finding]** |
| **the fibre cap theorem is `ℓ^∞`-typed — the only correctly-typed output of this session** | **[DERIV]** |
| it is **stratified**: uniformity over the free parameter is missing, same shape as `m`-uniformity | **[ANALOGY, flagged as such]** |
| **next: test whether the cap mechanism transports in `m`; then `TARGET.N8`** | **[NEXT — highest value]** |
| `JOHNSON.MILESTONE` remains the scoreboard, major not modest | **[LIT]** |
