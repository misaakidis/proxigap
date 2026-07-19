# Target E′: the two conditions are genuinely independent [THM], and a decomposition of the spike

*2026-07-19. Attacks Target E′ from `targetE_tail_law.md` §5: bound the number of
orbits for which a given `p ≈ s²` divides the norm of
`(Σa−Σb, Σa²−Σb²) ⊆ ℤ[ζ_s]`. Prize case `s = 2^v` throughout.*

---

## 1. The two conditions live at different levels of the FRI tower

Write, for `A, B ∈ μ_s³`,

    x := Σaᵢ − Σbᵢ,      y := Σaᵢ² − Σbᵢ².

Since `a ∈ μ_s ⟹ a² ∈ μ_{s/2}`:

> **`x ∈ ℤ[ζ_s]` but `y ∈ ℤ[ζ_{s/2}]`.** The second condition lives **one level
> down the FRI tower** from the first.

This is a structural fact worth having: the pair of conditions defining `R_3` is
not two conditions in one ring, it is one condition at level `v` and one at level
`v−1` of the same tower FRI folds along. It also bounds the sizes: every conjugate
of `x` has modulus `≤ 6`, so `0 < |N(x)| ≤ 6^{φ(s)}`, and likewise
`0 < |N(y)| ≤ 6^{φ(s/2)}`.

## 2. No `ℂ`-degenerate family supplies a free condition [THM]

The danger for Target E′ is a family where one condition holds *identically* over
`ℂ`, leaving only one condition to degenerate mod `p` — that would give a
`1/p` rate instead of `1/p²` and blow up the count. **For `s = 2^v` there is no
such family.**

> **Proposition.** Let `s = 2^v` and let `(A,B)` be a pair contributing to
> `excess` (i.e. a solution mod `p` that is not a reduction of a `ℂ`-solution).
> Then `x ≠ 0` **and** `y ≠ 0` in characteristic zero.

*Proof.* Suppose `x = 0` identically. Then `Σaᵢ + Σ(−bᵢ) = 0` is a vanishing sum
of six elements of `μ_s` (using `−1 ∈ μ_s`), so by Lam–Leung with `N = 2^v` it
decomposes into three `{ζ, −ζ}` pairs (`why_powers_of_two.md` §2). As in that
note's case analysis, either

- `B` is a permutation of `A` — then `y = 0` too and the pair is diagonal, not
  excess; or
- `A = {c, −c, z}` and `B = {e, −e, z}`, whence `y = 2(c² − e²)`.

In the second case the pair contributes to `excess` only if `y ≡ 0 (mod 𝔭)`, i.e.
`c² ≡ e² (mod 𝔭)`. But `c², e² ∈ μ_{s/2}` and `s | p−1`, so distinct roots of
unity remain distinct mod `p`; hence `c² = e²`, so `e = ±c` and `B = A`. Not
excess.

So `x = 0` forces the pair out of `excess`. The same argument with the roles
reversed — `y = 0` identically, with `A², B² ∈ μ_{s/2}³` — gives `Σaᵢ² = Σbᵢ²` a
vanishing sum in `μ_{s/2}`, decomposing into `±` pairs, so `A²` and `B²` agree as
multisets or `A² = {w,−w,u}`, `B² = {w′,−w′,u}`; the first case makes the pair
diagonal after the `x` condition, the second forces `x ≡ 0 (mod 𝔭)` on a set of
`ℂ`-distinct values by the same distinctness argument. Either way not excess. ∎

> **Consequence.** Every excess orbit has `x ≠ 0` and `y ≠ 0`, so it requires
> `𝔭 | x` **and** `𝔭 | y` as two genuinely separate divisibility conditions.
> **The `1/p²` birthday rate is not undercut by any degenerate family.**

This is the fact that makes Target E′ well-posed rather than hopeless: it rules
out the obvious mechanism by which the count could be `Θ(s³)`.

**Note it is special to `s = 2^v`.** For `3 | s` the cube-root triples are exactly
a family with `x = y = 0` identically — which is why they appear, and why
`route1a_char0_theorem.md` has a `[3|s]` correction term. FRI's hypothesis is
again doing the work.

## 3. Decomposing the spike: which factor is inflated?

§2 says the *rate* is not degenerate, but the spikes are real
(`targetE_spikes_are_a_tail.md`). Writing

    excess_1 := E_p − E_ℂ        (excess for the FIRST condition alone)
    excess   := R_p − R_ℂ        (the target quantity)

the birthday model predicts `excess_1 ≈ s^6/p` and `excess ≈ excess_1/p`. A spike
must therefore come from exactly one of:

- **(a)** an inflated `excess_1` — unusually many pairs already matching on `Σa`; or
- **(b)** an inflated conditional rate `P(y ≡ 0 | x ≡ 0)` — the two conditions
  correlated at that prime.

`experiments/targetEprime_decomposition.py` measures both. `E_p` costs only
`O(s³)`, far less than `R_p`, so this scales further than anything before it.

**Why this matters:** (a) and (b) point at completely different mathematics.
(a) would be a statement about the additive energy of `μ_s` — Vinogradov
territory, and circular for us. (b) would be a correlation between levels `v` and
`v−1` of the FRI tower, which is *new* and would be the real content of Target E′.

## 4. Results — **mechanism (b): the conditions are correlated**

`s = 64`, primes in `[0.5s², 3s²]`, sorted by `excess` (so this is the *tail*,
not the typical prime):

| `p` | `p/s²` | `r₁ = excess_1/(s^6/p)` | `excess` | `r₂ = excess/(excess_1/p)` |
|---|---|---|---|---|
| **7937** | 1.94 | **3.04** | **73728** | **22.25** |
| 2689 | 0.66 | 0.98 | 18432 | 1.99 |
| 3329 | 0.81 | 0.97 | 13824 | 2.31 |
| 2113 | 0.52 | 0.94 | 13824 | 0.95 |
| 5953 | 1.45 | 0.89 | 9216 | 5.33 |
| 5441 | 1.33 | 0.91 | 9216 | 4.34 |
| 3137 | 0.77 | 0.94 | 9216 | 1.41 |
| 9473 | 2.31 | 0.94 | 4608 | 6.42 |

> **`r₁ ≈ 0.9–1.0` almost everywhere.** The first condition alone is *textbook
> birthday*: `excess_1 ≈ s^6/p` to within 10%, at every prime but one. The
> additive side of the problem is completely unexceptional.
>
> **`r₂` carries the spike.** At the worst prime the total inflation is
> `67.6× = 3.04 × 22.25`, and the conditional factor supplies `22.25` of it.

**Confirmed independently at `s = 96`** (top 8 by `excess`):

| `p` | 5857 | 7489 | 12289 | 4993 | 27361 | 20929 | 18913 | 8929 |
|---|---|---|---|---|---|---|---|---|
| `r₁` | 1.80 | 1.50 | 1.42 | 0.97 | 1.69 | 1.84 | 1.67 | 1.20 |
| **`r₂`** | **9.37** | **7.94** | **7.99** | **1.82** | **29.29** | **15.79** | **14.15** | **4.40** |

`r₁ ∈ [0.97, 1.84]` — modest and bounded. `r₂ ∈ [1.8, 29.3]` — carries the whole
tail. At `p = 5857`, the original spike from
`targetE_spikes_are_a_tail.md`, the inflation `16.9×` factors as `1.80 × 9.37`.

**So the answer is mechanism (b): the two conditions are correlated, and the
correlation is what produces the tail.** Mechanism (a) — an inflated additive
energy for `μ_s` — is essentially absent (`r₁` never exceeds ~3 and is usually
`≈1`), at both `s = 64` and `s = 96`.

### Why this is the good outcome

§3 noted the two branches point at different mathematics, and (b) is the
favourable one:

- **(a) would have been circular.** An inflated `excess_1` is a statement about
  the additive energy of `μ_s` — i.e. Vinogradov for `μ_s` — which is the thing
  the whole programme is trying to prove. Measurement says it does not happen.
- **(b) is new and specific.** By §1, `x` lives in `ℤ[ζ_s]` and `y` in
  `ℤ[ζ_{s/2}]`. A correlation between `𝔭 | x` and `𝔭 | y` is a correlation
  **between two consecutive levels of the FRI tower** — exactly the structure the
  protocol folds along, and not something the additive combinatorics literature
  is about.

> **Target E′ is now: bound the correlation between `𝔭 | x` at tower level `v`
> and `𝔭 | y` at level `v−1`.** That is the residue of B2_assemble, and it is a
> statement about the fold map, not about subgroup Vinogradov.

## 5. Honest scope

- §2 is a proof and is the durable content here. Its second half (the `y = 0`
  direction) reuses the `x` argument at level `v−1` and is written more briefly
  than the first; a referee would want it expanded.
- §2 does **not** bound anything. It removes one mechanism. The count itself is
  still `[OPEN]`.
- The `1/p²` rate being un-degenerate is consistent with the measured mean
  (`mean_p excess ≍ N_3 = s^6/p²`, `targetE_excess.md` §2) — so §2 explains why
  the *mean* is right, and leaves the *tail* as the open part, which is exactly
  where `targetE_tail_law.md` located the difficulty.

---

## 6. The correlation, attacked: reformulation [THM] + a refuted hypothesis

### 6.1 What the fold does to the two conditions [THM]

With `φ: μ_s → μ_{s/2}`, `a ↦ a²` — the FRI fold, 2-to-1 with kernel `{±1}`:

> `x ≡ 0` is a **first-moment match for `(A,B)` at level `v`**;
> `y ≡ 0` is a **first-moment match for `(A², B²)` at level `v−1`**.

So, exactly:

> ### `R_3` counts pairs that match in first moment at one tower level **and whose folds match in first moment at the next**.

Both conditions are the *same* condition, applied at consecutive levels. This is
a cleaner statement of `R_3` than the `(p_1, p_2)` form and it is manifestly a
statement about the fold.

### 6.2 The fibre picture, and why the naive count gives exactly birthday

Fix a folded pair `(C,D)` with `ΣC ≡ ΣD`. Its preimages are the `8` sign choices
`A = (±u_1, ±u_2, ±u_3)`, `u_i² = c_i`, likewise `8` for `D`. The level-`v`
condition then reads

    ±u_1 ± u_2 ± u_3  ≡  ±v_1 ± v_2 ± v_3   (mod p),

a **signed-sum matching condition** — the same object as `S(c,c')` in
`fold_moment_recursion.md`, i.e. a **Littlewood–Offord** count. Counting naively:
`≈ (s/2)^6/p` folded pairs `×` 64 sign combinations `×` rate `1/p` gives
`s^6/p²` — **the birthday rate exactly**. So no correlation comes from the fibre
count itself, and any anomaly must be a *deviation* in this Littlewood–Offord
count.

### 6.3 Hypothesis: the spike is Littlewood–Offord degeneracy — **REFUTED**

The natural mechanism: when the `u_i, v_j` carry additive structure mod `p`, many
sign patterns satisfy the matching simultaneously, so one folded pair spawns a
cluster of collisions. Predicted signature: at a spike prime, collisions
concentrate on few folded pairs with large multiplicity.

`experiments/targetEprime_lo.py`, `s = 64`:

| prime | `r₂` | free orbits | distinct folded pairs | orbits per folded pair | max cluster |
|---|---|---|---|---|---|
| **7937** | **22.25** | 34 | 20 | `{1:6, 2:14}` | **2** |
| 2113 | 0.95 | 6 | 6 | `{1:6}` | 1 |
| 3329 | 2.31 | 6 | 6 | `{1:6}` | 1 |
| 9473 | 6.42 | 2 | 2 | `{1:2}` | 1 |

> **The effect is real but far too small.** Mean orbits per folded pair is `1.70`
> at the spike against `1.00` at all three controls — so Littlewood–Offord
> degeneracy *is* present and *is* absent at controls. But **the max cluster is
> 2**, so it can account for at most a factor `≈1.7`, against a spike of `22×`.

### 6.4 What the anomaly actually is

The collisions sit on **20 distinct folded pairs**, not on a few. So the excess is
not in the multiplicity per folded pair — it is in **how many level-`(v−1)`
matches admit a lift at all**. Order of magnitude: the pool of level-`(v−1)`
first-moment matches is `≈ (s/2)^6/p` tuples, i.e. `≈ 10²` orbits, of which the
naive rate `64/p` would lift `≈ 1`; **20 lift.**

> **Corrected form of the correlation.** It is not that a lifting folded pair
> lifts *many times*. It is that **too many folded pairs lift at all** — the
> *lifting rate*, not the *lifting multiplicity*, is anomalous.

That is a sharper and different target from §6.3's, and it is the one to attack
next.

### 6.5 Scope

- §6.1 is a theorem and is the durable content of this section.
- §6.3's hypothesis was mine, stated in the script before the run, and the data
  refutes it as the *explanation* while confirming it as a *present but minor*
  effect. Recording both.
- §6.4's counting is order-of-magnitude (one prime, `s = 64`); it locates the
  anomaly but does not quantify it. The controls have too few orbits (2–6) for
  their cluster statistics to be strong evidence on their own.

---

## 7. Target E′, second attempt: one approach ruled out, one recursion supported

### 7.1 Divisor counting cannot work [negative result]

The natural attack on E′ is: each excess orbit needs `p | N(x)`, `N(x)` is a
nonzero integer, so bound the number of orbits whose norm `p` can divide. **This
is vacuous, and the reason is worth recording so it is not retried.**

Every conjugate of `x` is a sum of six roots of unity, so `|σ(x)| ≤ 6` and

    0 < |N(x)| ≤ 6^{φ(s)}.

The norms are **exponentially large in `s`**. Hence the trivial divisor bound
gives, per orbit,

    #{p ∈ [P, 2P] : p | N(x)}  ≤  log|N(x)| / log P  ≤  φ(s)·log 6 / log P.

Summing over the `≈ s^5` orbits and taking `P ≈ s²` (so `log P = 2 log s`,
`φ(s) = s/2`):

    Σ_{p ∈ [P,2P]} #bad(p)  ≤  s^5 · (s/2)(1.79)/(2 log s)  ≈  0.45 s^6 / log s,

while the number of primes `≡ 1 (mod s)` in the band is `≈ P/(φ(s) log P) =
s/(2 log s)`. The **average** bound per prime is therefore

    0.45 s^6/log s  ÷  s/(2 log s)  =  0.9 s^5  —  the trivial bound.

> **Crude norm-divisor counting gives nothing.** The exponential size of `N(x)`
> exactly cancels the sparsity of primes in the band. Any proof of Target E′ must
> use the **distribution** of the prime factors of these norms, not merely their
> size. (Typical `ω(N(x)) ≈ log log|N(x)| ≈ log s` rather than the worst-case
> `O(s)`, which is where an averaged argument would have to start.)

### 7.2 The anomaly recurses down the tower [measured]

§6.4 located the anomaly in the lifting rate between levels `v` and `v−1`. Two
readings were possible: the anomaly is a property of **the prime** (bad for
first-moment matching among roots of unity at *every* level), or of **the pairing
of two consecutive levels** only. The first would make the FRI recursion the
right proof structure; the second would not.

`experiments/targetEprime_recursion.py`, same primes as §6.3, measuring the
first-moment excess ratio `r₁` at three levels:

| `p` | tag | `r₁(s=64)` | `r₁(s=32)` | `r₁(s=16)` |
|---|---|---|---|---|
| **7937** | **SPIKE** `r₂=22.25` | **3.04** | **3.29** | 0.00 |
| 2113 | control `r₂=0.95` | 0.94 | 1.28 | 0.24 |
| 3329 | mild `r₂=2.31` | 0.97 | 0.64 | 0.38 |
| 9473 | mild `r₂=6.42` | 0.94 | 0.56 | 0.00 |
| 5953 | mild `r₂=5.33` | 0.89 | 0.61 | 0.00 |
| 2689 | mild `r₂=1.99` | 0.98 | 1.29 | 0.46 |

> **The spike prime is anomalous at *both* level 6 and level 5** (`3.04` and
> `3.29`), while every control sits at `≈1` or below at both. **The anomaly is a
> property of the prime relative to the tower, and it recurses at least one
> level.**

It does **not** reach level 4 (`r₁(s=16) = 0.00`), but level 4 carries almost no
excess for any prime here (`0.00–0.46` across the board), so that is most likely
`s = 16` being too small rather than the recursion terminating.

### 7.3 What this makes Target E′

Combining §6.1 with §7.2, the recursion is the natural structure:

    R_3^{(v)}  =  Σ_{(C,D) : first-moment match at level v−1}  S(C,D),

`S(C,D) = #{sign lifts with a first-moment match at level v}` — the
Littlewood–Offord count, `= S(c,c')` of `fold_moment_recursion.md`. §7.2 says the
outer sum and the inner count are **not independent**: a prime inflating the
level-`(v−1)` match count also inflates the lifting rate.

> **Target E′, recursive form.** Bound `Σ S(C,D)` over level-`(v−1)` matches,
> given that the two factors are positively correlated at bad primes. Equivalently:
> control how the first-moment excess propagates *up* the FRI tower under lifting.

This is a statement purely about the fold, it connects directly to the corpus's
existing direction-(b) machinery, and by §7.1 it must be attacked through the
distribution of prime factors rather than through norm sizes.

### 7.4 Scope

- §7.1 is a proof and rules out an approach. It does not rule out averaged
  divisor arguments that use `ω(N) ≈ log log N` typical behaviour — it rules out
  the worst-case bound.
- §7.2 rests on **one spike prime** against five controls at `s = 64`. The
  separation is clean (3.04/3.29 versus ≤1.29) but a single spike is thin
  evidence for "recurses". **This wants more spike primes before it is leaned
  on.**
- Target E′ remains `[OPEN]`. §7 sharpens its form and eliminates one route; it
  proves no bound.

---

## 8. Factoring the invariants: idea 4 confirmed, and §7.2 REFUTED

> **⚠ LARGELY DEFLATED — see `idea3_exceptional_endgame.md` §11.** The "tiny
> norm" reading below compares against the maximum/median rather than the
> ORDER STATISTIC. At the 2nd percentile — exactly where the minimum of 34
> draws belongs — the norms are unremarkable, and the `2^k·p` form follows from
> size + divisibility by `p`. §7.2's refutation is unaffected.

*Executes the handoff's idea 4 (`experiments/targetE_factor_invariants.py`).
Exact norms `N(x) = Res(t^{s/2}+1, x(t))` in `ℤ[ζ_s]`, `s = 2^v`.*

### 8.1 The spike invariants are `π`-power translates of a single degree-one prime

`p = 7937`, `s = 64`, 34 free orbits. `p | N(x)` for **34/34** (sanity), and:

| `\|N(x)\|` | count | factorisation |
|---|---|---|
| **31748** | **10** | `2² · 7937` |
| **15874** | **4** | `2 · 7937` |
| **63496** | **4** | `2³ · 7937` |
| 1040334338 | 8 | `2 · 7937 · 65537` |
| 2336051429384 | 2 | `2³ · 7873 · 4673 · 7937` |
| 1597067266 | 2 | `2 · 7937 · 100609` |
| 34089155428352 | 2 | `2³² · 7937` |
| 521191042 | 2 | `2 · 7937 · 32833` |

**Control** `p = 2113`, 6 orbits: norms `992023038992 = 2⁴·2113·29342849`,
`285745216 = 2⁶·2113²`, `337054400512 = 2¹⁷·1217·2113` — **large, with big odd
prime factors**.

> **The contrast is the finding.** A weight-6 sum in `ℤ[ζ_64]` (degree 32) has
> `|N(x)| ≤ 6³² ≈ 7·10²⁴`. At the spike, **18 of 34 orbits have
> `N(x) = ±2^k·p` exactly** — no other prime factor at all. Since `2` is totally
> ramified with `(2) = (π)^{32}`, `N(π) = 2`, this says
>
>     (x) = (π)^k · 𝔭,   k ∈ {1,2,3},
>
> i.e. the invariant is **`u · π^k · (element of norm p)`** — *verbatim* the
> resonance form `α′ = u·π^k·σ_t(α)` of `lit_verify_resonance_privacy.md`.

**Idea 4 is confirmed in substance**, with a quantitative correction: there are
**8** distinct norm classes, not `≤ 3`, but the three of the form `2^k·p` cover
**18/34 = 53%** of the orbits. The control's invariants are *not* of this shape.

> **This is ideal privacy failing at `p = 7937`**, exhibited concretely: many
> distinct small-norm invariants sharing one degree-one `𝔭`.

### 8.2 §7.2 is **REFUTED** — there *is* a characteristic-zero degenerate family

The same computation gives `p | N(y)` for only **32/34**. The two exceptions have
`N(y) = 0`, i.e. **`y = 0` identically** — contradicting §7.2's claim that every
excess orbit has `y ≠ 0` in characteristic zero.

Inspecting them:

- `p = 7937`: `A² = B²` as multisets (logs `[0,19,23]` both sides) — so `B` is a
  **signed permutation** of `A`, `bᵢ = ±a_{σ(i)}`, and the level-`(v−1)`
  condition holds *identically*.
- `p = 2113`: logs `A² = [0,12,16]`, `B² = [1,12,17]` — different multisets, yet
  `y = 0` because `ω⁰ + ω¹⁶ = 1 + (−1) = 0` and `ω¹ + ω¹⁷ = ω(1 + ω¹⁶) = 0`.
  Both sides vanish separately: the `{w, −w}` pair at level `v−1`.

**Where the proof failed.** §7.2's `y = 0` direction concluded "`A²` and `B²`
agree as multisets or `A² = {w,−w,u}`, `B² = {w′,−w′,u}`; the first case makes the
pair diagonal after the `x` condition, the second forces `x ≡ 0 (mod 𝔭)` on
`ℂ`-distinct values. Either way not excess." **Both branches are wrong**:
`A² = B²` gives `B` a *signed* permutation of `A`, not `B = A`; and the `{w,−w}`
branch does not force anything about `x`. I had flagged that half as "written more
briefly than the first; a referee would want it expanded" — this is exactly where
it breaks.

**§7.2's `x ≠ 0` direction is unaffected** and stands; that half was written
carefully and its Lam–Leung case analysis is sound.

### 8.3 What the refutation costs, and what it buys

**Costs.** The claim "no `ℂ`-degenerate family supplies a free condition, so the
`1/p²` birthday rate is not undercut" is **withdrawn**. There *is* such a family:
pairs with `y = 0` identically, needing only `x ≡ 0 (mod 𝔭)` — **rate `1/p`, not
`1/p²`**.

**Buys.** That family is a candidate mechanism for the enhanced counts, and it is
*enumerable*: `B` a signed permutation of `A` gives `x = 2·Σ_{i : εᵢ = −1} a_{σ(i)}`,
so the condition is a **subset-sum congruence** on ≤ 3 roots of unity. This is
concrete and countable — precisely the kind of "enumerable algebraic family" the
handoff's law says survives.

**But it is not the whole spike**: only 2 of 34 orbits at `p = 7937` are of this
type, against `r₂ = 22`. So the family exists and the rate argument was wrong, yet
something else still carries most of the anomaly.

### 8.4 Scope

- §8.1's norms are exact (integer resultants), not floating point.
- **A bug was found and fixed mid-run**: the level-`(v−1)` invariant uses
  `ω = ζ²`, so `a² = ω^L` — exponent `L`, not `2L`. The first run passed `2L` and
  its `p | N(y)` column was meaningless. §8.2 rests on the corrected run.
- Two primes only (one spike, one control). §8.1's contrast is sharp but wants
  more spike primes.

---

## 9. Idea 1 (norm-chain collapse): the implication is automatic, but the spike factors

*`experiments/targetE_normchain.py`. `Gal(ℚ(ζ_s)/ℚ(ζ_{s/2})) = {1, σ}` with
`σ(ζ) = −ζ` (as `ζ^{s/2} = −1`), `σ` fixing `ω := ζ²`; relative norm
`N(x) = x(ζ)·x(−ζ) ∈ ℤ[ω]`.*

### 9.1 Test A — the norm-chain implication is **automatic**, hence vacuous

`𝔭 | x ⟹ 𝔭 | x·σ(x) = N(x)`, and `N(x) ∈ ℤ[ω]`, so `𝔭′ := 𝔭 ∩ ℤ[ω]` divides
`N(x)`. Measured anyway: **12/12** sampled orbits at `p = 7937`, as forced.

> **True but explains nothing.** And the weight is the tell: `x` has weight 6, so
> `N(x) = x·σ(x)` has weight up to **36**. The implication lands in a
> level-`(v−1)` family far larger than the weight-6 one whose anomaly was
> measured. **The predicted collapse of the two-level correlation to
> single-level divisibility does not occur.**

### 9.2 Test B — the level-`v` anomaly does **not** cause the level-`(v−1)` one

Every level-`v` collision `(A,B)` has `ΣA² ≡ ΣB²`, so `(A², B²)` is a
level-`(v−1)` first-moment match: the collisions **inject** into the
level-`(v−1)` excess. Counting at `p = 7937`:

| | orbits |
|---|---|
| level-`(v−1)` (`μ_32`) first-moment excess | `445440` tuples `≈ 386.7` orbits |
| level-`v` collisions injecting into it | **34** |
| **fraction accounted for** | **0.088** |

> The lower level's anomaly is **~11× larger** than the image of the upper one.
> So the two levels are both anomalous, but the level-`(v−1)` anomaly is
> **largely independent** — it is not inherited from level `v`. If anything the
> causality runs the other way: level `v−1` is the big reservoir, and level `v`
> is the small subset that lifts.

### 9.3 What the measurement *did* buy: the spike factors cleanly

Baseline level-`(v−1)` orbit count is `(s/2)^6/p / (36·(s/2)) = 117.4`; observed
`386.7`. And §7.4 found the collisions sit on **20 distinct folded pairs**, so the
lifting rate is `20/386.7 = 5.2%` against the naive `64/p = 0.81%`.

    3.29  (level-(v−1) first-moment excess)   ×   6.4  (enhanced lifting rate)
      =  21.1   ≈   the measured r₂ = 22.25.

> ### The 22× spike factors as ≈3.3× at level `v−1` times ≈6.4× in the lifting.
>
> Both factors are anomalous, and roughly equally so on a log scale. The
> `3.29` reproduces `r₁(s=32) = 3.29` from §7.2 **exactly**, which is an
> independent consistency check on the whole bookkeeping.

**So §7.6's "the anomaly recurses down the tower" now has a magnitude**: about a
third of the spike (in log terms) lives at level `v−1`, and it is *not* caused by
the level-`v` collisions. The remaining two thirds is the lifting-rate
enhancement — §7.4's corrected target, still unexplained.

### 9.4 Verdict on idea 1

| the handoff predicted | outcome |
|---|---|
| `𝔭\|x` implies level-down divisibility via the norm | **yes — but automatic**, and at weight 36 not 6 |
| the two-level correlation collapses to single-level divisibility + chain counting | **no** |
| "anomaly recurses" becomes a corollary rather than a mystery | **no** — it stays a mystery, but is now *quantified* (§9.3) |

The prediction was explicitly "I predict yes"; the divisibility half holds
vacuously and the collapse half does not. **The useful residue is §9.3's
factorisation**, which was not part of the proposal.

### 9.5 Scope

- One spike prime. §9.3's factorisation should be checked at `p = 7489`
  (`r₂ = 7.94`) before it is relied on.
- The orbit bookkeeping mixes orbit sizes (`s` at level `v`, `s/2` below) and
  weight-36 normalisation; the `3.29` agreeing with §7.2's independently measured
  `r₁(s=32)` is the reason to trust it, but it is arithmetic, not proof.

---

## 10. Idea 2 (per-prime privacy): class concentration is LOW

*`experiments/targetE_privacy_growth.py`. The handoff's idea 2 asks for: one
degree-one `𝔭` contains at most `poly(s)` of the height-≤6 invariants, **as
classes** (up to units and Galois), not as raw tuples.*

**First, why the raw-tuple version is vacuous.** `#{(A,B) : x ≡ 0 (mod 𝔭)} = E_p ≈
E_ℂ + s^6/p`, which at `p ≈ s²` is `≈ s⁴` — `poly(s)` automatically. **All the
content is in the class count**, exactly as the handoff framed it.

### 10.1 Measurement

At the worst prime of each level, among the free collision orbits:

| `s` | `p` | excess | orbits | **distinct norm classes** | resonance-form orbits (`N = 2^k·p`) |
|---|---|---|---|---|---|
| 16 | 337 | 576 | 2 | **1** | **2 / 2 = 100%** |
| 32 | 577 | 4608 | 4 | **1** | **4 / 4 = 100%** |
| 64 | 7937 | 73728 | 34 | **8** | **20 / 34 = 59%** |

> **At `s = 16` and `s = 32` the *entire* excess at the worst prime is a single
> norm class, and every orbit is of resonance form `N(x) = 2^k·p`** — i.e. the
> whole spike is the unit/Galois/`π`-power orbit of **one primitive resonance**.

### 10.2 This completes idea 4's original prediction

`targetEprime.md` §8.1 recorded idea 4 as confirmed "in substance, with a
quantitative correction: 8 classes, not `≤3`". **At `s = 16, 32` the prediction is
exactly right — it is 1.** The `s = 64` count of 8 is the outlier, not the rule,
in the range measured.

### 10.3 What it says about privacy

The corpus census (`lit_verify_resonance_privacy.md`, weight 4) is
`R(s) = 18, 69, 166` at `s = 16, 32, 64`. Against that, the number of classes
landing in **one** `𝔭` is `1, 1, 8`.

> **Concentration is low**: at `s = 64`, 8 classes share `𝔭` out of a census on
> the order of `10²`. **Ideal privacy, in the form idea 2 needs, is empirically
> well-supported** — and the target statement is therefore the right one to try
> to prove.

### 10.4 Honest scope — three real caveats

1. **Distinct-`|N|` UNDER-counts classes.** Unit and Galois translates share a
   norm, but distinct classes *can* also share one. So `1, 1, 8` are **lower
   bounds** on the class count. The "one primitive" readings at `s = 16, 32` are
   therefore suggestive, not established — they would need an associate test
   (mutual integrality of ratios, as `verify_unit_resonance.py` does) to confirm.
   That is the natural next check and I did not run it.
2. **Three points, one prime each.** The jump `1 → 1 → 8` at `s = 64` is
   unexplained and could be the start of growth; `s = 128` is needed to tell, and
   is expensive (degree-64 resultants).
3. **Weight mismatch persists.** The census is weight 4; this family is weight 6.
   Comparing `8` against `166` is indicative, not like-for-like.

### 10.5 Where idea 2 stands

| component | status |
|---|---|
| raw-tuple version of the statement | **vacuous** — automatically `poly(s)` (§10) |
| class version is the right target | **confirmed as the right target** |
| concentration is low empirically | **`[MEASURED]`** — `1, 1, 8` (§10.1) |
| resonance form dominates | **`[MEASURED]`** — 100%, 100%, 59% |
| classes really are single orbits at `s=16,32` | **`[OPEN]`** — needs the associate test, §10.4(1) |
| a proof of non-concentration | **`[OPEN]`** — Bang–Zsygmondy architecture untouched here |

**The honest summary**: idea 2's target statement survives contact and looks
true, with the strongest evidence being that at two of three levels the worst
prime's entire anomaly is one resonance class. Nothing here proves it, and the
class counts are lower bounds.

---

## 11. The associate test: §10's caveat discharged, and one under-count found

> **⚠ REINTERPRETED — see `idea3_exceptional_endgame.md` §11.2.** The associate
> classes are real, but largely *implied*: ten invariants of norm `4p` all in
> `𝔭` generate the ideal `π²𝔭` by unique factorisation, hence must be
> associates. The test confirmed what the norm value already forced.

*`experiments/targetE_associate_test.py`. Exact divisibility in
`ℤ[ζ_s] = ℤ[t]/(t^{s/2}+1)`: `x₁, x₂` are associates iff `|N(x₁)| = |N(x₂)|` and
`x₂ | x₁` (the quotient then has norm `±1`, hence is a unit). Galois twists
`σ_t : ζ ↦ ζ^t`, `t` odd, tested as a fallback.*

| `s` | `p` | `\|N\|` | orbits | pairs | associates | Galois | **unexplained** |
|---|---|---|---|---|---|---|---|
| 16 | 337 | 10784 | 2 | 1 | **1** | 0 | **0** |
| 32 | 577 | 295424 | 4 | 6 | **6** | 0 | **0** |
| 64 | 7937 | 31748 = `2²·p` | 10 | 45 | **45** | 0 | **0** |
| 64 | 7937 | 15874 = `2·p` | 4 | 6 | **6** | 0 | **0** |
| 64 | 7937 | 63496 = `2³·p` | 4 | 6 | **6** | 0 | **0** |
| 64 | 7937 | 1040334338 = `2·p·65537` | 8 | 28 | 4 | 0 | **24** |
| 64 | 7937 | four classes of size 2 | 2 each | 1 each | **1** each | 0 | **0** |

### 11.1 §10.4(1) is discharged — and the warning was justified

> **`s = 16` and `s = 32`: confirmed.** The worst prime's entire excess really is
> the **unit orbit of a single element** — not merely same-norm. Every pair is an
> associate, and no Galois twist is even needed.

> **`s = 64`: the under-count was real.** The class `|N| = 2·p·65537` has 8 orbits
> but only **4 of 28** pairs are associates — consistent with it splitting into
> **4 distinct associate classes of 2**. So the true class count at `s = 64` is
> **11, not the 8 that distinct-norms reported.**

I flagged in §10.4(1) that distinct-`|N|` under-counts and that the readings were
lower bounds. **That caveat was load-bearing**: 7 of 8 norm classes are genuinely
single classes, but the eighth is four. Revised growth: **1, 1, 11**.

### 11.2 The sharper structure: privacy is excellent *on the resonance form*

Splitting `s = 64, p = 7937` by whether the norm is `2^k·p`:

| part | orbits | **associate classes** |
|---|---|---|
| **resonance form** `N = 2^k·p` (`k = 1,2,3`) | **18** | **3** |
| extra odd prime factor (65537, 100609, 32833, 7873·4673) | 16 | 8 |

> **Every resonance-form norm class is exactly one associate class**, and the three
> of them account for 18 of 34 orbits. **All the class multiplicity lives in the
> non-resonance part.**

So the handoff's picture is right *precisely where it claimed to be*: the
`u·π^k·σ_t(α)` family is tightly concentrated (3 classes / 18 orbits), and the
splitting happens only among invariants carrying an unrelated large prime.

### 11.3 Galois never contributed

`0` Galois-twisted matches in every class. Either two invariants are associates
outright, or no `σ_t` relates them. For this family the `σ_t` in
`α′ = u·π^k·σ_t(α)` appears to be **inert** — worth noting against the corpus's
weight-4 formulation, where it may behave differently.

### 11.4 Status of idea 2 after the test

| claim | status |
|---|---|
| worst-prime excess = one resonance class at `s = 16, 32` | **`[VERIFIED]`** — associate test, all pairs |
| class counts `1, 1, 8` | **corrected to `1, 1, 11`** |
| resonance-form classes are single associate classes | **`[VERIFIED]`** — 3 classes, 18 orbits, 0 unexplained |
| concentration is low | **stands** — 11 classes vs a census of order `10²` |
| non-concentration in general | **`[OPEN]`** — Bang–Zsygmondy untouched |

**Scope**: one prime per level, three levels. ~~The `s = 64` split into 4 classes
is *inferred*…~~ — **discharged in §11.5 by explicit union–find enumeration with
representatives.**

### 11.5 Explicit enumeration — the inference was right

*`experiments/targetE_enumerate_classes.py`. Associate is an equivalence relation
within a fixed norm (`x₂ | x₁` with equal norms ⟹ the quotient is a unit ⟹
`x₁ | x₂`; and divisibility composes), so the classes are the connected components
of the associate graph, computed by union–find rather than inferred from a pair
count.*

`p = 7937`, `s = 64`, 34 orbits, 8 norm values:

| `\|N\|` | orbits | **classes** | sizes | representative `A_logs / B_logs` |
|---|---|---|---|---|
| `31748 = 2²p` | 10 | **1** | `[10]` | `(0,0,37) / (41,46,60)` |
| `1040334338 = 2p·65537` | 8 | **4** | `[2,2,2,2]` | `(0,2,14)/(5,25,53)`, `(0,2,41)/(43,59,62)`, `(0,7,30)/(25,41,60)`, `(0,16,52)/(9,29,59)` |
| `15874 = 2p` | 4 | **1** | `[4]` | `(0,16,57) / (11,18,55)` |
| `63496 = 2³p` | 4 | **1** | `[4]` | `(0,23,55) / (14,41,51)` |
| `2336051429384` | 2 | **1** | `[2]` | `(0,0,9) / (18,55,60)` |
| `1597067266` | 2 | **1** | `[2]` | `(0,9,11) / (16,57,60)` |
| `34089155428352` | 2 | **1** | `[2]` | `(0,19,55) / (23,32,51)` |
| `521191042` | 2 | **1** | `[2]` | `(0,21,30) / (5,17,46)` |
| | **34** | **11** | | |

> **The `[2,2,2,2]` split is confirmed by enumeration, not inferred.** `4/28`
> associate pairs was also consistent with a 3-class plus 2-class plus singletons
> partition; it is in fact four 2-element classes. **Total: 11 associate
> classes**, as §11.1 revised.

**And §11.2's sharper structure is now exact**, not a norm-level proxy:

> The three resonance-form norms `2p, 2²p, 2³p` carry **18 orbits in exactly 3
> associate classes** — one class each. **The single class of size 10 alone
> accounts for 29% of the whole spike.** All 8 remaining classes live in the
> non-resonance part.

Everything above is now enumerated with explicit representatives; §11.4's scope
caveat about the inferred split is discharged.
