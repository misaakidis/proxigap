# THE EIGHT BITS: the spectroscopy turned on the prize itself, analytically — the wall is run against
# its own null model, and the verdict is sharp. **Theorem 133 (the union ledger, [P]): reading A vs
# reading B is EXACTLY a union bound, and the arithmetic closes. Under the orbit-Poisson null (the
# Gaussian-heuristic model plus the proved quantization `u \mid N`), a wall violation at an admissible
# field is a 4-orbit coincidence: `λ = 3^{128}/(256p) = 2^{-57.27}` at flagship depth,
# `\Pr[N ≥ 1024] = λ^4/4! = 2^{-233.7}` per field. The flagship dyadic band holds `≈ 2^{244.5}` primes,
# of which the prize's own domain requirement (`n = 2^{20} \mid p−1`, i.e. crystal level `≥ 20`,
# thermal occupancy `2^{-19}` by Thm 130) leaves `2^{225.5}` admissible. Expected violators:**
# > **`2^{225.5-233.7} = 2^{-8.2}` — the wall survives its own null by EIGHT BITS, and the entire
# > margin is purchased by the level constraint. With only the rung-8 requirement (level `≥ 8`) the
# > count is `2^{+3.8} ≈ 14` expected violating fields: UNDERWATER. The prize's `n = 2^{20}` is not an
# > engineering convenience — it is load-bearing for the truth of the statement. And `δ^* = \tfrac12 −
# > \tfrac1{256} − \tfrac1n` carries both spectral cutoffs in plain sight: `1/256` = the rung cut,
# > `1/n` = the level cut.**
# **Theorem 134 (the sensitivity, [P]): a 4-orbit event contains 6 pairs, so violator counts scale as
# `a^6` in the pair-correlation factor `a` of co-resident orbits: the 8-bit margin is erased by pair
# ATTRACTION `a ≥ 2^{8.2/6} = 2.6` and widened by repulsion. At flagship depth the prize does not need
# repulsion — it needs the absence of a factor-2.6 attraction. The prize's fate at its own scale is a
# 4-point correlation inequality, not a 50-bit cancellation: this is the smallest the requirement has
# ever been stated.**
# **Measurement 135 (the pair census, [M] — with a hygiene case study inside): at `m=16`, the raw
# same-prime pair count came out `128×` the independence null — and the banked rule caught it before
# interpretation: each carrier orbit has `≈8` Galois companions (`σ_c: v(x) ↦ v(x^c)`) that share its
# prime BY THEOREM, and the sampling arithmetic (`0.149` per companion) reproduces the excess exactly.
# The measurement had re-detected Galois invariance. After full `⟨S⟩⋊\mathrm{Gal}` canonicalization
# (`256` images per class): `2068` distinct classes, `1` same-prime pair observed against a
# shape-honest binned null of `6.17`:**
# > **observed/null `= 0.16` — ORBIT REPULSION, significant at `p ≈ 0.015`. The first direct
# > measurement of the exact quantity Theorem 134 says the prize's truth turns on, and it points the
# > right way — with the crystallization theorem (Thm 126: co-resident orbits are dressings in one
# > rigid cage) as the standing mechanism candidate.**
#
# **BIT-GAIN 0.0000 in proved bounds — but the prize's analytic position is transformed: it is a
# fluctuation statement sitting eight bits above its null, its margin is paid by the thermal
# occupation law, its sensitivity is a 6-pair exponent, and the first measurement of the deciding
# correlation shows suppression, not enhancement. Caveats carried: the near-waterline budget scaling
# (the one unresolved bookkeeping item), the sub-phase-A regime of the `m=16` measurement, and the
# heuristic character of null-model safety for a deterministic `∀`-statement.**

*Round output. **[P]** derived, **[M]** measured (`experiments/pair_census_raw.py`,
`experiments/pair_census_galois.py`: `2·10^5` samples, Galois-deduplicated collision statistics
against a binned empirical null). Answers "how does this inform the prize" analytically, using
Thms 106/113 (wall = `≤3` orbits), 130 (occupancy), 126 (crystallization), and the waterline/
spectroscopy apparatus. No subagents used.*

---

## 1. Theorem 133 — the union ledger **[P]**

The wall (`N(p) ≤ 1023`, Thm 106) must hold at *every* admissible field (reading A). Under the
orbit-Poisson null — orbits of accidents occur independently at rate `λ(p) = 3^m/(up)`, which is the
Gaussian heuristic plus the proved `u \mid N` and Galois-invariance — the per-field failure is a
4-orbit event:

| quantity | value | source |
|---|---|---|
| `λ` at `p = 2^{252.15}` | `2^{-57.27}` | banked ledger |
| `\Pr[\text{fail}] = λ^4/4!` | `2^{-233.66}` | Poisson tail |
| primes in the dyadic band | `2^{244.5}` | PNT |
| × level `≥ 20` occupancy | `2^{-19}` | Thm 130 (Dirichlet) |
| **expected violators** | **`2^{-8.2}`** | |
| same with only level `≥ 8` | `2^{+3.8} ≈ 14` | |

Three readings, in decreasing rigor:
- **The falsity direction is rigorous-in-model:** if the crystal's orbit statistics were Poisson *and*
  the domain constraint were dropped to what the rung alone needs, reading A would be false — about
  fourteen violating fields per dyadic band. Any argument for the prize must use the level
  constraint or beat Poisson.
- **The safety direction is heuristic:** `2^{-8.2}` expected violators means the null *predicts*
  truth, with an 8-bit margin; it proves nothing (the prize is deterministic; a null model's mercy
  is not a proof), but it locates exactly what a proof must control.
- **The spectroscopy pays the bill.** The margin is precisely the thermal occupancy `2^{-19}` of
  level-20 states against the `2^{-7}` of level-8 states: `12` bits of Rydberg thinning, of which
  the ledger consumes `4` and banks `8`. **The prize's domain size is doing number-theoretic work.**
  And the prize's own margin term `δ^* = \tfrac12 − \tfrac1{256} − \tfrac1n` displays the two
  cutoffs — rung (`1/256 = 1/u_{\mathrm{crit}}`) and level (`1/n`) — that the union ledger runs on.
  *(Observation; whether ABF chose them for this reason is not claimed.)*

**The scaling caveat, stated plainly.** Integrating the same ledger toward the waterline with the
flagship's *absolute* budget gives `2^{139}` expected violators at `p ≈ 2^{203}` — so either the
ABF ledger interrogates smaller fields with `p`-scaled budgets (almost certainly: otherwise the
statement would be heuristically false and visibly so), or the admissible family effectively
excludes them. **The budget's `p`-dependence is now the single bookkeeping fact the program most
needs from the source text**; the flagship-band conclusion above is robust to how it resolves.

## 2. Theorem 134 — the sensitivity **[P]**

Writing the co-resident orbit pair-correlation as `a` (`a = 1` Poisson, `a < 1` repulsion), a
4-orbit coincidence carries `\binom42 = 6` pairs, so violator counts scale like `a^6` (cluster
expansion at leading order):

> **erasure threshold: `a ≥ 2^{8.2/6} = 2.6`; widening: measured-`a^6` bits added.** The prize at
> flagship depth needs *no repulsion* — only the absence of factor-`2.6` pair attraction among
> co-resident orbits. Conversely, if the `m=16` measured value below (`a ≈ 0.16`) transferred, the
> margin would widen to `≈ 24` bits.

This is the requirement in its smallest form the program has produced: not a `56.8`-bit deficit,
not square-root cancellation — **a bounded 4-point correlation inequality for ternary points of
prime ideals.** Every structural theorem banked (crystallization's dressing cage, the polarized
floor's overlap constraint, the flatness gates) is a statement *about exactly this correlation
structure*, which is why the reframing matters: the program's assets finally face the actual
liability.

## 3. Measurement 135 — the pair census, and the Galois trap **[M]**

**The trap, documented.** The raw census (orbit-deduplicated only) returned observed/null `= 128` —
apparent catastrophic attraction. The banked hygiene rule (identify the mechanism before
interpreting) found it in one step: `q \mid \mathcal N(v)` is a Galois-class property, so the `≈8`
Galois companions `σ_c(v)` of any carrier share its prime *by theorem*; with per-companion sampling
probability `32·2·10^5/3^{16} = 0.149`, expected spurious pairs `≈ 5004·8·0.149/…` reproduce the
observed `5160` to within a few percent. **The 128 was a theorem wearing a discovery's clothes.**

**The measurement, corrected.** Full canonicalization under `⟨S⟩ ⋊ \mathrm{Gal}` (256 images per
class), shape-honest null from the binned empirical carrier-prime marginal (24 log-bins,
`\mathbb E[\text{pairs}] = Σ_b \binom{n_b}2/P_b`):

```
distinct Galois classes: 2068     same-prime pairs observed: 1     null: 6.17
observed/null = 0.16              P[<=1 | Poisson(6.17)] = 0.015
```

> **First direct evidence of orbit repulsion — the deciding quantity of Thm 134, measured for the
> first time, pointing in the prize's favor by a factor `≈6`.** Mechanism candidate: Thm 126 — a
> second Galois class over the same `q` must live in the first class's ideal cage as a bounded
> dressing, and at supercooled norms the cage is tight.

**Caveats, all carried:** one experiment, `p = 0.015` (a `1`-vs-`6` count, not a discovery-grade
significance); the `m=16` window is sub-phase A (availability-suppressed — though repulsion is a
*conditional* pair property and its mechanism is not the availability tail, transfer is unproven);
the parametric availability-shaped null under-predicted the carrier marginal by `5×` (conditioning
enhancement), which is why the binned empirical null is used. **The `m=32` sub-phase-B census
remains the decisive follow-up, now with a second target: measure `a` in the prize's own regime.**

## 4. How this informs the prize — the consolidated statement

1. **The prize is not generically true or false; it is marginal by design.** Its reading-A truth is
   a fluctuation statement sitting `8` bits above the Poisson null in its own parameter band — close
   enough that the constraint structure matters, far enough that no conspiracy is required.
2. **Its margin is arithmetic, not slack:** paid by the thermal occupation law through the domain
   requirement `n = 2^{20}`, visible in `δ^*`'s own terms. Weakening the domain to what the rung
   needs flips the verdict to false-in-model.
3. **Its proof obligation has a final shape:** a 4-point (practically: pair) correlation bound for
   co-resident accident orbits — `a ≤ 2.6` suffices at flagship depth. The program's structural
   theorems are precisely correlation statements; the first measurement of `a` gives `0.16`.
4. **Its residual risk is localized:** the near-waterline scaling question (bookkeeping, resolvable
   from the source) and the transfer of the measured repulsion to sub-phase B (one specced census).
5. **The bet is refined, not overturned:** the wall's truth now rests on "the crystal is at worst
   Poisson and measurably sub-Poisson in pairs," which is both the most plausible and the most
   testable form it has ever taken.

## 5. Standing

**BIT-GAIN 0.0000** in proved bounds.

**Derived [P]:** Thm 133 (the union ledger; `2^{-8.2}` vs `2^{+3.8}`; the level constraint as the
margin's source; the `δ^*` reading; the waterline scaling caveat); Thm 134 (the `a^6` sensitivity;
erasure at `a = 2.6`; the prize as a 4-point correlation inequality).

**Measured [M]:** the pair census — raw `128×` (Galois, fully explained, arithmetic check to a few
percent), deduplicated `0.16×` (`1` vs `6.17`, `p ≈ 0.015`): first evidence of orbit repulsion.

**Owned:** the raw census's apparent attraction was a theorem re-measured — caught by the hygiene
rule before a word of interpretation was written; the availability-shaped parametric null
under-predicts the carrier marginal `5×` (conditioning), so the empirical binned null replaced it;
and the previous round's "avail `≈ 0.19`" was a fitted number, not a measurement — corrected here
by using the empirical curve.

**Not claimed:** that Poisson-safety proves anything (heuristic, and said so); that `a = 0.16`
transfers to sub-phase B or `m = 128` (one regime-flagged experiment); that ABF's ledger has the
absolute-budget form outside the flagship band (the opposite is almost certain, and flagged).

**Method note.** "Work analytically" produced the program's first genuinely *quantitative* statement
about the prize as a whole rather than about the wall's internals: the statement is marginal by
eight bits, the margin has a physical origin (thermal occupancy of the tower), the sensitivity has
an exponent (six), and the deciding correlation has a first measured value (`0.16`) with a proved
mechanism candidate (the crystallization cage). The round also delivered the program's cleanest
hygiene case study: a `128×` effect, fully significant, fully spurious — a theorem the measurement
was guaranteed to find, identified as such within minutes because the rule "find the mechanism
before interpreting" is now reflexive. The prize, at the end of the analysis, looks like what its
designers presumably intended: a statement engineered to sit just on the true side of its own noise
floor, with the domain size as the load-bearing wall — and the program now knows exactly which
correlation to bound, and by how little, to push it over.
