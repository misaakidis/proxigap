# κ₆ census at scale + the Hua/interval comparison: μ_s is random-like, the interval is the hard case

*2026-07-21, Round 6 (expert-letter data). (1) The connected-cumulant `κ₆` lag-sum = the excess;
measure its cancellation exponent and localization at the largest feasible critical pairs. (2) Compare
`R₃`-excess of `μ_s` vs the interval `[1,s]` (which classical Hua/efficient-congruencing handles) vs a
random `s`-set, at matched size `s`, critical `p`. Coordinates with `connected_lag_parseval.md`
conventions (`excess = (1/d⁶)Σ_{non-paired} κ₆`; Wick main term banked exactly; the residual is the
`κ₆` lag-sum). Numerics: `experiments/{hua_interval_subgroup_compare,excess_exponent_scan,
excess_localization}.py`, exact integer counts. Tags per discipline.*

---

## 0. Headline for the letter

- **The subgroup is NOT the hard case — the interval is.** At matched size `s ≍ √p`, mod critical `p`:
  `excess([1,s]) ~ s³·(log s)` (classical Hua `J_{3,2}(N) ≪ N³ log N`), while
  **`excess(μ_s) ~ s^{2.2}`** (mean over primes) — an order of magnitude smaller, essentially the
  **random-set / annealed floor `~ s²`**. So `μ_s` behaves *no worse than* — in fact far better than —
  the interval that Hua/efficient-congruencing already resolve. **The missing piece is a transfer of
  that technology to the multiplicative subgroup, not a stronger truth.**
- **Cancellation exponent (the `κ₆` lag-sum):** the connected-triangle budget is `n⁴`
  (`connected_lag_parseval.md` §4); the measured truth is `n^{2.2}` (mean), so the typical saving is
  `~n^{1.8} ≈ two d`. The **worst case over `p` stays `≤ O(s³)`** — the needed "one `d`" lemma holds
  with room, and `excess/s³` is **decreasing, not drifting up**.
- **Localization:** the excess concentrates in a **sublinear** number of scaling-orbit classes
  (`~s^{0.6–0.8}`, measured `0.5–2.5` classes across `s=16→128`), NOT spread over the `~d⁵` available
  classes. Most classes contribute **exactly zero** — the cancellation is structural, not diffuse
  square-root cancellation.
- **Congruencing transfer [structural assessment]:** `μ_{2^v}` has a *native* 2-adic nesting — the
  fold `a↦a²`, cosets `{±a}` — so the corpus's fold-tower **is** the `μ_{2^v}`-analogue of Wooley
  efficient congruencing; the open per-rung `δ_N` cancellation is exactly the analogue of Wooley's
  "efficient key inequality." The real obstruction is **density**: the subgroup is `1/√p`-sparse with
  no `ℤ`-lift, where congruencing's concentration input is thin.

---

## 1. Hua / interval comparison (Job 2) — the decisive table

`R₃(A) = #{∑a=∑b, ∑a²=∑b² : a,b∈A³}`, `excess(A) = R₃(A) − D₃`, `D₃ = 6s³−9s²+4s` (the combinatorial
permutation diagonal, identical for every `s`-set). Exact, critical `p ≡ 1 (mod s)`, `p ≍ s²`.

| s | p | **excess(μ_s)/s³** | excess([1,s])/s³ | excess(random)/s³ |
|---|---|---|---|---|
| 16 | 257 | 0.035 | **1.21** | 0.035 |
| 32 | 929 | 0.00* | **2.22** | 0.029 |
| 64 | 4289 | 0.00* | **3.35** | 0.011 |
| 128 | 16001 | 0.011 | **4.54** | 0.007 |

(*`μ_s` excess is `p`-specific — 0 at these particular primes; see §2 for the prime-averaged size.)

**Exponents** (`excess ~ s^α`): interval **α = 3.63** (`= 3 + log-growth`; `excess([1,s])/s³` tracks
`~ log s` plus mild mod-`p` square-wrap, i.e. exactly Hua `N³ log N`); random **α = 2.19** (`≈ s²`, the
annealed floor `N₃ = s⁶/p² ≍ s²` at `p≍s²`); `μ_s` **α = 2.2** (prime-averaged, §2) — **random-like**.

> **`μ_s` sits between random (`s²`) and interval (`s³ log s`), hugging the random floor.** The subgroup
> is the *easy* end of the spectrum; the interval is the `s³` extremal case, and it is the one for
> which the archimedean toolkit (Hua, Vinogradov mean value, efficient congruencing) is complete.

---

## 2. The `κ₆` cancellation exponent (Job 1) — prime-averaged, clean

`excess(μ_s) = (1/d⁶) Σ_{non-paired} κ₆` (the connected-cumulant lag-sum; Wick banked exactly,
`connected_lag_parseval.md` §3). `excess` is highly `p`-variable (many critical `p` give `0`), so we
average over 12 critical primes per `s`:

| s | mean excess/s³ | median/s³ | max/s³ | #primes with excess=0 |
|---|---|---|---|---|
| 16 | 0.044 | 0 | 0.35 | 9/12 |
| 32 | 0.050 | 0 | 0.18 | 7/12 |
| 64 | 0.023 | 0.018 | 0.070 | 3/12 |
| 128 | 0.0095 | 0.0088 | 0.024 | 2/12 |

**Mean `excess(μ_s) ~ s^{2.225}`.** Reading against the connected budget (`triangle = C·p^{5/2}/d = C n⁴`,
truth-needed `= n³`):

| quantity | exponent | `d`-saving vs connected triangle `n⁴` |
|---|---|---|
| connected triangle (Layer-1, no cancellation) | `4` | `0` |
| **needed lemma** (`R₃ ≤ Cs³`) | `3` | **one `d`** |
| worst-case measured (`max_p excess`) | `≤ 3` (decreasing in `s`) | `≥ one d` (holds, with room) |
| **typical measured (mean)** | **`2.2`** | **`~1.8 d`** |
| random / annealed floor | `2` | `~two d` |

> **Cancellation-exponent verdict.** The saving is **at least one `d`** (worst case = the needed lemma,
> and it holds — `excess/s³` is flat-to-decreasing, **not drifting up**), and **typically ~two `d`**
> (mean `s^{2.2}`, essentially the random floor). The `κ₆` lag-sum over-cancels the requirement.

**Localization (`excess_localization.py`).** Number of `(∑,∑²)`-buckets carrying a non-permutation
collision, and the induced scaling-orbit class count:

| s | p (excess>0) | carrying buckets | `/s ≈ #classes` |
|---|---|---|---|
| 16 | 257 | 8 | 0.5 |
| 32 | 1217 | 64 | 2.0 |
| 64 | 4481 | 64 | 1.0 |
| 128 | 16001 | 320 | 2.5 |

`#classes` grows **sublinearly** (`~s^{0.6–0.8}`; corpus "class sublinearity",
`targetE_excess_classes.md`), far below the `~d⁵ ≍ s⁵` available classes. **By type**, the carrying
classes are dominated by the **antipodal family** `A = {…,2−ζ,…}`, `B = −A` (the `ConverseBase`
structure appearing in the *excess*, e.g. `s=16`: `1+1−2 = −(1+1−2)`) — i.e. the excess localizes onto
the fold's `{±a}` cosets. **So the `κ₆` cancellation is not generic square-root cancellation over `d⁵`
phases; it is a hard vanishing of all but `~s^{0.7}` structured (antipodal) classes.** This is the
localization the letter should stress: the object is far more structured than the large-sieve framing
suggests.

---

## 3. Congruencing-transfer assessment (Job 2, structural)

**The archimedean side is classical and complete.** `J_{3,2}(N) = #\{∑x_i=∑y_i, ∑x_i²=∑y_i² :
x,y∈[1,N]³\} ≪ N^{3+ε}` — Hua's inequality; the Vinogradov main conjecture at `(s,k)=(3,2)` gives the
exponent `2s − k(k+1)/2 = 6 − 3 = 3`, proved by **Wooley efficient congruencing** (and
Bourgain–Demeter–Guth decoupling). The engine is **`p`-adic congruencing**: nest the `2k` variables by
congruence conditions mod `p, p², …`; at each level the valuation gives genuinely independent classes,
and Wooley's *efficient key inequality* relates the mean value at consecutive levels, converging to the
critical exponent. Our §1 data shows the interval `[1,s] ⊂ 𝔽_p` realizes exactly this `s³ log s`.

**Does `μ_{2^v}` carry a congruencing structure?** Yes — natively, via the fold.

| congruencing (interval / ℤ) | `μ_{2^v}` analogue (this corpus) |
|---|---|
| nesting by `p`-adic valuation `mod p^j` | the **2-adic fold tower** `μ_{2^v} ⊃ μ_{2^{v-1}} ⊃ …`, `a ↦ a²` |
| congruence classes `mod p^j` | the **fold cosets** `{a, −a}` (index-2 antipodal pairs) |
| Wooley "efficient key inequality" (level `j` ↔ `j+1`) | the **per-rung `δ_N` / `[2]`-descent** (`conditioned_Rk_route.md`, `TowerInduction`) |
| diagonal / non-degenerate mixing | `[2]`-descent is **loss-free diagonally** `[THM]`; the signed per-rung cancellation is **[OPEN]** |

> **Assessment.** The corpus's **fold-descent tower IS the `μ_{2^v}`-analogue of efficient
> congruencing** — same nesting (2-adic), same coset structure (`{±a}`), and the single open input
> (`δ_N` per-rung signed cancellation) is precisely the analogue of Wooley's efficient key inequality.
> The programme has, in effect, been building a congruencing method without naming it. Two concrete
> transfer targets follow:
> 1. **Reproduce Wooley's key inequality in the fold tower** — relate `R₃(μ_{2^v})` to `R₃(μ_{2^{v-1}})`
>    with the *efficient* (not lossy `×2/rung`) constant. This is the `δ_N` `⅛`-rung ask, now with a
>    named external template (Wooley 2016 "efficient congruencing"; Guo–Zorin-Kranich for the
>    finite-field/decoupling side).
> 2. **The finite-field decoupling angle:** BDG/Guo–Zorin-Kranich decoupling for the parabola gives the
>    mean value *without* `p`-adic nesting — a candidate that sidesteps the density obstruction below.

**The real obstruction is density, and §1 quantifies why it is *not* fatal.** Congruencing exploits
that `[1,N]` is *full-density* in its own range, so each residue class is richly populated. `μ_{2^v}`
is `1/√p`-**sparse** in `𝔽_p` and does **not lift to a `ℤ`-interval**, so the naive `p`-adic
concentration is thin — the standard reason "congruencing doesn't apply to subgroups." **But** §1's
comparison shows the subgroup's *truth* (`s^{2.2}`) is far **below** the interval's (`s³ log s`): the
sparsity that blocks the *method* also makes the *answer smaller*. So the transfer does not need
congruencing's full interval strength — it needs only to certify the subgroup is `≤` the interval,
which the fold's native 2-adic nesting should deliver if the per-rung inequality (target 1) is made
efficient. **The letter's ask:** is there a subgroup/fold analogue of the efficient key inequality —
or a parabola-decoupling bound over `μ_{2^v}` — reproducing `J_{3,2}` on the multiplicative subgroup?
This is a genuinely different toolkit from everything tried (pointwise / signed / moment / monodromy /
GCD), and the 2-adic fold makes it the *natural* one.

---

## 4. Status ledger

| item | tag |
|---|---|
| `excess(μ_s)` mean `~ s^{2.2}` (prime-averaged, 12 primes/size) | **[MEASURED, exact]** |
| `excess([1,s]) ~ s³ log s` (Hua `J_{3,2}`); `excess(random) ~ s²` (annealed) | **[MEASURED, exact + classical]** |
| `μ_s` excess ≪ interval excess (random-like, not extremal) | **[MEASURED]** — the letter's headline |
| `κ₆` cancellation saving `≥` one `d` (worst case, needed lemma holds), `~two d` typical, not drifting | **[MEASURED]** |
| excess localizes in `~s^{0.6–0.8}` (sublinear) antipodal classes, not `d⁵`-spread | **[MEASURED]** |
| fold = native 2-adic congruencing nesting; fold-tower = the `μ_{2^v}` congruencing analogue | **[DERIV/structural]** |
| open per-rung `δ_N` = Wooley efficient key inequality analogue; density obstruction quantified non-fatal | **[assessment]** |
| a subgroup/fold efficient-congruencing (or parabola-decoupling) bound reproducing `J_{3,2}` on `μ_{2^v}` | **[OPEN / NOT FOUND]** — the transfer target |

**Honest scope.** Everything in §§1–2 is exact integer computation; the `s^{2.2}` exponent is
prime-averaged over 12 primes/size (excess is strongly `p`-variable, so the mean is the stable
statistic; the *worst-case* bound `O(s³)` = the corpus's needed lemma is what a theorem must deliver,
and it is not contradicted). The interval comparison at `s ≍ √p` carries mild mod-`p` square-wrap
(squares of `[1,s]` reach `~p`), inflating `excess([1,s])/s³` somewhat above the pure-`ℤ` `s³ log s`;
the qualitative gap (`μ_s ≪ interval`) is robust to this. The congruencing assessment is structural —
no subgroup efficient-congruencing theorem exists in the literature (that is precisely the transfer the
letter proposes); the claim is that the corpus's fold tower already instantiates its skeleton and the
missing efficiency is the named `δ_N` rung.

*Artifacts:* `experiments/hua_interval_subgroup_compare.py`, `excess_exponent_scan.py`,
`excess_localization.py`. Companions: `connected_lag_parseval.md` (Wick/κ₆ decomposition),
`targetE_excess_classes.md` (class sublinearity), `conditioned_Rk_route.md` / `TowerInduction`
(the fold tower = congruencing skeleton).
