# Smart archimedean techniques on the height ceiling: five REDUCE, one is INADMISSIBLE — none crosses the mean→max, with the exact reason each stalls

*2026-07-23, archimedean-depth agent. Charge: our current use of the archimedean height ceiling
is the CRUDEST rung (two-place Liouville: `p^{⌈w/2⌉} ≤ |N| ≤ (2k)^{n/4}`). Test whether the SMART
applications — (1) Siegel's lemma / auxiliary construction, (2) the full product formula, (3)
Bombieri–Vaaler geometry of numbers, (4) the Subspace theorem, (5) counting-by-height, (6) the
decisive fork — upgrade Angle A from density-0 EXISTENCE to a quantitative density or a STRUCTURED
(subspace) exceptional set, and crucially whether any reaches the QUENCHED moving cluster
`N̄ = max_{z≠0} G(z)` (C1's object, the missing `log n`) or only the ANNEALED count / `Λ₀` slice.
Read-only wrt owned files (SDP-3, f2_*, Angle-A source, Layer-2, middle_m, rns_crt, griffiths_*);
NEW files only. Companions engaged directly: `audit_norm_per_rung_PROMOTED.md` §1 (T1, the ceiling),
`pte_bridge_and_pure_products.md` §3/§4 (the monoprime signature + barred clique horn),
`pte_discriminator_predictive_tests.md` (family bounded-p), `griffiths_rare_region_algebra.md` §4
(ceiling = optimal-fluctuation cutoff, 2273-vs-65536 gap), `c1_next_moves_results.md` §1 +
`avg_over_p_gcd_attempt.md` (Angle A, the `φ(n)` circularity), `exponent_race.md` §3 (the wall),
`gcd_subspace_triage.md` + `baker_fixed_embedding.md` + `lit_sweep31_unit_eq_subspace_RS_condenser.md`
(prior Subspace/Baker verdicts), `FLAGSHIP_PROOF_LEDGER.md` §6 (C1 = `max_z G(z)`). New file:
`experiments/archimedean_smart_probe.py` (+ `_out.txt`). Tags per `RESEARCH_METHODOLOGY.md` §3;
PUN-GUARD (§5) applied hard; negatives banked as neutral structural lemmas (§7).*

**Tag legend.** `[THM]` proved · `[VERIFIED src]` confirmed against primary literature ·
`[GROUNDED]` rests on a corpus theorem/measurement · `[DERIV]` exact reasoning · `[MEASURED]`
machine-checked numeric · `[OBSTRUCTION]` neutral structural lemma · `[PUN]` shared word not shared
mechanism · `[OPEN]`.

---

## 0. VERDICT — read first

> **All five smart techniques REDUCE to the two-place squeeze or land INADMISSIBLE; NONE crosses
> from the annealed count to the quenched `N̄`. There is no reach to the missing `log n`.** The
> honest default outcome holds, and the reason is single and structural: every one of these tools is
> a FIRST-MOMENT / VOLUME / MINIMAL-SOLUTION / AVERAGE operation, while `N̄ = max_z G(z)` is an
> EXTREMAL functional (the arithmetic `P(q)`). The archimedean ceiling bounds the SIZE of ONE
> integer `N`; the max over the `2^{Θ(n)}` configs colliding at a fixed `p` is a union-bound object
> that costs `≥ log p` to recover — exactly the one factor the whole programme is short. Two banked
> data legs corroborate (`experiments/archimedean_smart_probe.py`).

| # | technique | verdict | one-line reason |
|---|---|---|---|
| **1** | Siegel's lemma / auxiliary construction (Thue–Siegel) | **REDUCES** | the two amplification knobs — raise `⌈w/2⌉`-floor OR lower the Parseval ceiling — are (a) the joint-conspiracy count = barred clique horn, and (b) Parseval-tight; the subfield-norm auxiliaries ARE the T1 rungs, already exhausted. The window is too short for a zero estimate (Hankel DEAD). |
| **2** | full product formula (all places) | **REDUCES** | `ρ(v_p)` floor-pinned + monoprime (measured) ⟹ the joint valuation vector is `(free 2-power) × (single host prime at floor)`; the adelic formula collapses to the two-place squeeze + the already-banked `2^a` factor (65536→~11585). No new place carries structure. |
| **3** | Bombieri–Vaaler / geometry of numbers | **REDUCES** (→INADMISSIBLE on the p-side) | successive minima of the resultant lattice find the char-0 (`N=0`) SHORT vectors = the antipodal condensate (measured: 184/184), already classified; the exceptional PRIMES ride TYPICAL-Parseval-height integers (median, NOT small), invisible to archimedean geometry. Adding a `𝔭`-adic constraint recovers only the annealed `C(n,m)/p^w` = Angle A's zeroth moment. |
| **4** | Subspace theorem (Schmidt/Evertse) | **INADMISSIBLE** | the archimedean product `∏|f_D(ζ^c)|` is at its Parseval MAXIMUM (the OPPOSITE of "product `< |x|^{-ε}`"); the anomaly is p-adic and `p` VARIES (`|S|→∞`, vacuous); the rank-0 torsion / completely-split isotrivial regime has NO char-p poly count (Voloch exceptional locus). The subspace it would find is the char-0 condensate, NOT the exceptional primes. |
| **5** | counting by height (Northcott/Schanuel/Manin) | **REDUCES** | Northcott finiteness = Angle A's cap `T~2^n`; a Schanuel/Manin density-in-`H` has no height-zeta/variety to run on because at fixed `n` the whole family sits UNDER the fixed ceiling — `N(H)` SATURATES flat (measured: 5 by H=2657, flat through 65536). The only meaningful asymptotic (growth in `n`) IS the mean→max = C1. |
| **6** | THE FORK | **REDUCES; no reach to `N̄`** | all five are average/structural; each stalls precisely at `max_z`. What a proof needs is a COLLECTIVE archimedean statement (exponential lower bound for SPREAD exponents, or correlated joint control of the `2^{Θ(n)}` resultants) — none exists; the E-S floor is `O(1)` there (`pte_bridge §4a`). |

**Does anything close the 2273-vs-65536 gap? NO.** Technique 2 (product formula + the `2^a`
antipodal factor) tightens the RAW ceiling `65536 → ~11585`, reproducing `pte_discriminator §1` /
`griffiths §4`; the residual `11585 → 2273` is the monoprime-SATURATION count = the barred
clique/counting horn (`pte_bridge §4b`), which none of 1–5 supplies. `[DERIV + MEASURED]`

---

## 1. The object and the crudest rung (recap, GROUNDED)

`N := Res(Φ_n, f_D) = ∏_{c odd} f_D(ζ^c) ∈ ℤ`, `f_D = 1_M − 1_{M'}` a `{−1,0,1}` window-`w`
difference config, `k = |supp f_D|`. Two budgets (`audit_norm_per_rung §1`, `pte_bridge §3`):

```
   𝔭-adic floor    v_p(N) ≥ ⌈w/2⌉      (⌈w/2⌉ distinct odd window units, each a simple 𝔭-zero)
   archimedean cap |N| ≤ (2k)^{n/4}     (AM–GM/Parseval over the n/4 odd primitive factors)
   ⟹  p^{⌈w/2⌉} ≤ |N| ≤ (2k)^{n/4}  ⟹  p ≤ (2k)^{n/(2w)}      (the ceiling)
```

This is the two-place (Liouville-type) squeeze: it uses only `∞` and the split `𝔭`. Both sides are
INDIVIDUALLY TIGHT (`exponent_race §3`): Parseval gives `√k` per frequency exactly (no slack), and
the collision spends every window index exactly once (`⌈w/2⌉` zeros, no more). The question is whether
a smarter archimedean argument beats the RATIO. `[GROUNDED]`

---

## 2. Technique 1 — Siegel's lemma / auxiliary construction (Thue–Siegel) — REDUCES

**At source `[VERIFIED src: standard]`.** Siegel's lemma: a system of `M` linear equations in
`L > M` unknowns with integer coefficients `≤ A` has a nonzero integer solution of height
`≤ (LA)^{M/(L−M)}`. The Thue–Siegel(–Roth) method builds an auxiliary polynomial of controlled
height vanishing to HIGH ORDER at the approximation locus, then squeezes a nonzero integer between an
archimedean upper bound and a lower bound forced by non-vanishing (a zero estimate / Roth's lemma).
The gain comes from PACKING many independent vanishing conditions into one low-height integer so that
(order of vanishing)/(height) beats the trivial ratio.

**Hypothesis check — the amplification has exactly two knobs, both blocked.** To sharpen
`p ≤ (2k)^{n/(2w)}` one must either raise the `𝔭`-floor exponent `⌈w/2⌉` or lower the archimedean
ceiling.
- **Raise the floor** — build an auxiliary integer with `v_p ≥ 2⌈w/2⌉`. The only integer combination
  that raises `𝔭`-valuation is a resultant of TWO (or more) configs colliding at the SAME `p`
  (`v_p(N_1 N_2) ≥ 2⌈w/2⌉`) — i.e. the joint/clique object. That is precisely the counting horn
  `pte_bridge §4b` proves barred, and the Baker measurement (`baker_fixed_embedding §3`) shows every
  single-config zero is SIMPLE (`v_𝔭 = 1`), so no high-order vanishing exists at one config to
  exploit. This is the same wall as the RS-locator/Hankel route, which `STATUS_high_degree` §T3
  proved DEAD: "the syndrome window is too short for a Hankel minor" — a zero estimate needs more
  vanishing than the length-`w` window supplies. `[DERIV + GROUNDED]`
- **Lower the ceiling** — Parseval-tight (`exponent_race §3`, "height side: no slack"). An `m×m`
  subdeterminant (Hadamard: `≤ m^{m/2}(2k)^m`) uses FEWER conjugate factors and so gives a WEAKER
  floor, not a stronger one. The only Galois-stable sub-products of the `n/2` conjugates are the
  SUBFIELD NORMS `Res(Φ_{n_r}, f)` — and those ARE the T1 decimation rungs, each already telescoped
  and spent (`audit_norm_per_rung §1`, "each step contributes a full `log p`"). The auxiliary
  construction, done honestly, reproduces the rung economy. `[DERIV]`

**Verdict.** REDUCES. The Thue–Siegel amplification needs order-of-vanishing `>1` or independent
approximants; the window supplies `w` simple conditions, already exhausted by the descent/floor, and
raising the floor lands on the barred joint count. Does NOT close the gap. `[OBSTRUCTION]`

---

## 3. Technique 2 — the full product formula (all places, not two) — REDUCES

**At source `[VERIFIED src: standard]`.** For a nonzero rational integer `N`, `∏_v |N|_v = 1`, i.e.
`|N| = ∏_q q^{v_q(N)}`. T1 loads only `∞` and the split `𝔭`; the full formula would exploit the
OTHER primes `q | N` (the RNS-coordinate distribution of `N`).

**Hypothesis check — floor-pinning kills the other places.** `griffiths §3.2` MEASURED `ρ(v_p)`
floor-pinned (100% at `v_p ≥ ⌈w/2⌉`, 82% exactly at the floor, faster-than-geometric tail) and
odd(`N`) = pure host-prime power in 78–100% of split-hosted configs; `pte_bridge §2` /
`pte_discriminator` verified the EXCEPTIONAL family is monoprime, `N = ±2^a·p^{⌈w/2⌉}` EXACTLY. So
for the configs that matter the joint valuation vector is `(free 2-power a) × (single host prime at
the floor)` — the other-place content is TRIVIAL. The product formula then reads
`p^{⌈w/2⌉} = |N|/2^a ≤ (2k)^{n/4}/2^a`, i.e. exactly the two-place squeeze with the `2^a` antipodal
factor restored (which `griffiths §4` / `pte_discriminator §1` already banked: `65536 → 8192–11585`).
For NON-monoprime bulk configs (`193 → 2^6·97·193²`) the extra prime is a SHARED resonance — the
product formula distinguishing monoprime from composite is exactly the existing DISCRIMINATOR
(`pte_bridge §2`), a re-derivation, not a new bound. `[DERIV + GROUNDED + MEASURED]`

**PUN-GUARD.** "Use all places" sounds like new information, but floor-pinning MEANS the joint
valuation vector is degenerate (one dominant place + the core-invisible 2-part). The adele ring is
present; the content on it is not. `[DERIV]`

**Verdict.** REDUCES to the two-place squeeze + the known `2^a` factor. No new `log n`. `[OBSTRUCTION]`

---

## 4. Technique 3 — Bombieri–Vaaler / geometry of numbers — REDUCES (→INADMISSIBLE on the p-side)

**At source `[VERIFIED src]`.** Bombieri–Vaaler, *On Siegel's lemma*, Invent. Math. **73** (1983)
11–32 (the adelic/absolute Siegel lemma; the charge's "PRL/Duke 1983" is a misattribution — the sharp
form is Invent. Math. 73, flagged). It bounds a basis of small height for the solution lattice of a
linear system, with `λ_1···λ_r ≤` (height of the system) via an adelic Minkowski second theorem. On a
config lattice this would bound the COUNT of small-support configs satisfying the window condition.

**Hypothesis check — the short vectors are the char-0 condensate, not the exceptional primes.** The
config vectors `c ∈ ℤ^n` genuinely form a lattice; the char-0 collision condition `f_D(ζ^j)=0`,
`j=1..w`, genuinely cuts a sublattice; the resultant is genuinely a norm form on it — none of that is
a pun. But:
- **The short vectors ARE the char-0 (`N=0`) locus** = `Φ_n | f_D` = the antipodally-symmetric deep
  sector (the condensate). MEASURED (`experiments/archimedean_smart_probe.py` PART A, n=16 w=2, full
  enumeration of 534 016 disjoint block-free pairs): 184 configs have `N=0`, and **184/184 are exactly
  antipodal-symmetric `c_e = c_{e+n/2}`** — the elementary `x↦−x` structure, already classified by
  coset combinatorics, NOT discovered by any height tool.
- **The exceptional PRIMES ride TYPICAL-height integers, invisible to the lattice.** The configs with
  a genuine split resonance (`v_p ≥ 2` at `p ∈ {17,97,113}`) have `|N|` at the MEDIAN Parseval scale
  (smallest exceptional `|N| = 578 = 2·17²`, `log = 6.36`, vs median arithmetic `log = 6.56` and AM–GM
  ceiling `8.32`). Their `p`-divisibility is a p-adic event (`|N|_p ≤ 1/p²`) on a generic-size integer;
  geometry-of-numbers over `ℤ` (which finds SMALL vectors) is BLIND to it. This is
  `gcd_subspace_triage` Wall 1 in lattice coordinates, now measured. `[MEASURED]`
- **Adding a `𝔭`-adic constraint** (`c ≡ collision mod 𝔭`) makes the adelic-Minkowski count return
  `(volume)/p^{#constraints} = C(n,m)/p^w` = the ANNEALED zeroth moment = Angle A's `Σω`. Successive
  minima are a VOLUME/mean statement, never `max_z`. `[DERIV]`

**Verdict.** REDUCES: BV successive-minima count the char-0 condensate (owned) and, with a p-adic
constraint, the annealed count (Angle A); the exceptional primes are off the lattice's radar
(median-Parseval, not short). No structured per-prime bound, no `log n`. `[OBSTRUCTION]`

---

## 5. Technique 4 — the Subspace theorem (Schmidt / Evertse) — INADMISSIBLE

**At source `[VERIFIED src]`.** Schmidt Subspace Theorem: for linearly independent linear forms
`L_1,…,L_n` with algebraic coefficients, the `x ∈ ℤ^n` with `∏_i |L_i(x)| < |x|^{-ε}` lie in finitely
many proper subspaces; Evertse–Schlickewei (Ann. Math. 155, 2002) give a quantitative subspace count.
Evertse (*Equations in roots of unity*, Acta Arith. **89** (1999)) bounds nondegenerate roots-of-unity
solutions by `(k+1)^{3(k+1)²}` depending only on the term count `k`. The charge flags this as "the most
likely genuine upgrade — assess hard."

**Hypothesis check — three independent breaks, each fatal.**
- **(a) The product is at its MAXIMUM, not small.** The Subspace hypothesis is `∏|L_i(x)| < |x|^{-ε}`
  (product ANOMALOUSLY SMALL). Our `∏_{c odd}|f_D(ζ^c)| = |N| ≈ (√k)^{n/2}` is at its Parseval
  TYPICAL/maximal size (measured §4: median `log|N| = 6.56`, the bulk of configs). The archimedean
  product is generic-large; the anomaly is p-adic (`|N|_p` small). The `p`-adic Subspace theorem
  (Schlickewei) handles `|L|_𝔭` small — but over a FIXED finite place set `S`. `[DERIV + MEASURED]`
- **(b) `p` VARIES — `|S| → ∞`, vacuous.** Making the exceptional prime range over all split
  `p ≡ 1 (n)` means varying `S`; the subspace/`S`-unit count is uniform in COEFFICIENTS but GROWS with
  `|S|`, so the bound is vacuous as `p → ∞`. `[DERIV]`
- **(c) Rank-0 torsion / completely-split isotrivial regime — no char-p count.** The group generated
  by the `ζ^{α_i}` is pure torsion (rank 0); `μ_n ⊆ 𝔽_p^×` ⟹ `n | p−1` ⟹ `p` splits completely ⟹
  Frobenius trivial on `μ_n` ⟹ every `ζ^{α_i}` is a `𝔭`-unit — the ISOTRIVIAL / finite-field end where
  the char-`p` unit-equation theory has NO poly count (`lit_sweep31` Target 3: "finiteness FAILS;
  structure up to Frobenius replaces ESS"; Voloch's `t^{p^k}+(1−t)^{p^k}=1`). At rank 0 the char-0
  Subspace/S-unit count IS the Conway–Jones vanishing-sum count `= 0` for 2-power `n`
  (`baker_fixed_embedding §2`) — it "returns the empty char-0 solution set and is blind to `p|N`"
  (`gcd_subspace_triage`, Wall 1). `[GROUNDED + VERIFIED src]`

**What the "structured exceptional set" actually is.** The subspace Schmidt WOULD find (the char-0
small-product configs) is the `N=0` antipodal condensate (§4) — ALREADY classified by elementary coset
exchanges, and it is NOT the exceptional primes. The exceptional primes' only known structure is the
monoprime resultant signature (`pte_bridge`), which is a p-adic, not a subspace, invariant.

**PUN-GUARD.** "A product of linear forms is small / p-divisible ⟹ Subspace theorem" rides the shared
phrase "product of linear forms." The MECHANISM (archimedean smallness relative to unbounded height)
does not transfer: our product is p-adically small at Parseval-typical archimedean size, and the
variables are a bounded box (Subspace is vacuous on a box). `[PUN flagged and blocked]`

**Verdict.** INADMISSIBLE. Confirms and extends `gcd_subspace_triage`'s three walls from the w=2
two-form to the general resultant/PTE scheme. Not an upgrade. `[OBSTRUCTION]`

---

## 6. Technique 5 — counting by height (Northcott / Schanuel / Manin) — REDUCES

**At source `[VERIFIED src: standard]`.** Northcott: finitely many points of bounded height and
degree. Schanuel: `#{x ∈ ℙ^n(K) : H(x) ≤ B} ∼ c_K B^{n+1}` (points of bounded height). Batyrev–Manin:
height-zeta asymptotics `∼ c B^a (log B)^{b−1}` on Fano varieties. Finiteness ⟶ Northcott; a
density-in-`H` needs a height zeta / variety over which points accumulate.

**Hypothesis check — the family is bounded, so there is no `H`-asymptotic regime.**
- **Northcott = Angle A's cap.** The configs `f_D` live in a bounded box (height `≤ √n`), so there are
  finitely many at fixed `n` — trivial Northcott — and the config→prime map sends `≤ T(n,w) ~ 2^n`
  configs to `≤ 2^n` exceptional primes. That is EXACTLY `Σ_p Γ(p) ≤ Σ_S ω(R(S)) ≤ T` (Angle A). No
  density gain. `[DERIV + GROUNDED]`
- **Schanuel/Manin has nothing to run on.** A density-in-`H` needs a variety with a fibration over the
  counting parameter. But at fixed `n` the exceptional primes are BOUNDED by the ceiling
  `p ≤ (2k)^{n/(2w)}`, so `N(H) := #{exceptional p ≤ H}` SATURATES: MEASURED
  (`experiments/archimedean_smart_probe.py` PART B, n=32 w=4 family
  `{1217,1249,2113,2273,2657}`): `N(H)` reaches 5 by `H=2657` and stays FLAT through the `2^a`-tightened
  ceiling `~11585` AND the raw ceiling `65536` — no new primes, no asymptotic regime. The whole family
  is under a fixed ceiling; there is no `B → ∞` limit to take. `[MEASURED]`
- **The only meaningful asymptotic (in `n`) IS C1.** How the family size / terminus grows with `n` is
  the growth of `Λ_max`/`N̄` — the mean→max question, C1 itself — not a height count. And
  height-counting is inherently a VOLUME/average operation (counts points in expanding boxes by volume
  asymptotics), yielding the annealed count, never `max_z`. `[DERIV]`

**Verdict.** REDUCES: Northcott = Angle A's cap; Schanuel/Manin has no height-zeta at fixed `n`
(saturation, measured); the `n`-asymptotic is C1. No sharper-than-density-0, no `N̄`. `[OBSTRUCTION]`

---

## 7. Technique 6 — THE FORK: does any reach `N̄`? — NO

The charge's decisive question: (a) quantitative exceptional-density OR (b) structured subspace
exceptional set, AND does it touch the QUENCHED `N̄ = max_z G(z)` or only the ANNEALED count / `Λ₀`?

**Answer: none of 1–5 delivers (a) or (b), and NONE touches `N̄`.** The common structural reason,
stated crisply:

> Counting / height / subspace / geometry-of-numbers / Siegel are AVERAGE (first-moment, volume,
> minimal-solution) operations. The archimedean ceiling bounds `|N|` = the size of ONE integer (the
> annealed/typical resultant). `N̄ = max_z G(z)` is an EXTREMAL / order-parameter functional (the
> arithmetic `P(q)`; `self_averaging_gate`, `FLAGSHIP §6`). Concentration/volume/saddle collapses the
> MEAN (the annealed `A`, already owned); recovering the max over the `~p²` fibres costs a union bound
> `≥ log p` — **the one factor `log n`.**

Term by term, each stalls at the same step:
| technique | where it lands | why it cannot cross to `max_z` |
|---|---|---|
| 1 Siegel | the T1 rung economy / the joint-count floor | raising `v_p` = the clique count (barred); window too short for a zero estimate |
| 2 product formula | two-place squeeze + `2^a` | floor-pinned: no other place carries structure |
| 3 Bombieri–Vaaler | char-0 condensate + annealed `C(n,m)/p^w` | successive minima = volume/mean, not extreme |
| 4 Subspace | the char-0 `N=0` subspace (INADMISSIBLE for the primes) | product is Parseval-max not small; `p` varies; rank-0 char-p failure |
| 5 height-count | Northcott = Angle A cap; saturates | volume-asymptotic = annealed; no `H`-regime |

**What a proof WOULD need (so the gap is precise).** A bound on the quenched `max_z G(z)` —
equivalently `|Γ| ≤ poly(n)` for the high-degree fold line (`FLAGSHIP §6`,
`STATUS_high_degree_line_sector`) or `N_sp = poly(n)` uniform in `m` (`rem §15`). On the archimedean
side specifically: a COLLECTIVE archimedean statement — either an exponential LOWER bound on
`∏|f_D(ζ^c)|` for SPREAD (block-free) exponents (the Erdős–Szekeres/pure-product floor is only `O(1)`
there, `pte_bridge §4a`, exponential only for CLUSTERED exponents = the already-classified
condensate), OR a joint bound treating the `2^{Θ(n)}` configs' resultants as CORRELATED (`exponent_race
§3`, "unless the packages of different pairs are correlated"). Neither exists; the smart techniques all
supply the per-config (per-pair) side, which the two-place squeeze already exhausts. `[DERIV]`

---

## 8. The 2273-vs-65536 loose-ceiling gap — NOT closed

`griffiths §4` established the ceiling is a HARD but LOOSE optimal-fluctuation cutoff (predicts
`p ≤ 65536` at `k=8`; family dies at 2273). Across all five techniques:
- Technique 2 (product formula + `2^a` antipodal factor) tightens the RAW ceiling
  `65536 → 8192–11585` (measured PART B), reproducing `pte_discriminator §1` — this is the ONLY
  improvement any smart technique yields, and it is already banked.
- The residual `11585 → 2273` requires the monoprime-SATURATION count (how many configs actually
  achieve a pure `p^{⌈w/2⌉}`), which is the barred clique/counting horn (`pte_bridge §4b`) = the same
  `max_z`/joint object. None of 1–5 supplies it.

So the ceiling still explains WHY the family is finite (a hard cutoff exists), not WHERE it dies.
`[DERIV + MEASURED]`

---

## 9. Ledger

| # | claim | tag |
|---|---|---|
| 1 | Siegel/auxiliary: raising `v_p` = joint clique count (barred); lowering ceiling Parseval-tight; subfield-norm auxiliaries = T1 rungs (spent); window too short for a zero estimate (Hankel DEAD) | `[DERIV + GROUNDED]` |
| 2 | product formula: `ρ(v_p)` floor-pinned + monoprime ⟹ joint valuation vector degenerate ⟹ two-place squeeze + `2^a` (65536→~11585) | `[DERIV + MEASURED]` |
| 3 | BV successive-minima: short vectors = char-0 antipodal condensate (184/184 measured); exceptional primes at median-Parseval `\|N\|` (not short); `𝔭`-constraint ⟹ annealed `C(n,m)/p^w` | `[MEASURED + DERIV]` |
| 4 | Subspace INADMISSIBLE: product Parseval-max not small; `p` varies (`\|S\|→∞`); rank-0 completely-split isotrivial, no char-p count (Voloch/Conway–Jones=0 for 2-power) | `[VERIFIED src + GROUNDED]` |
| 5 | height-count: Northcott = Angle A cap `T~2^n`; `N(H)` SATURATES flat (5 by H=2657, flat through 65536), no Schanuel/Manin `H`-regime; `n`-asymptotic = C1 | `[MEASURED + DERIV]` |
| 6 | FORK: all five average/volume/minimal-solution ⟹ land on annealed count/`Λ₀`/char-0 condensate; NONE reaches `max_z`; the union bound over `~p²` fibres = the missing `log n` | `[DERIV]` |
| 7 | gap NOT closed: only the `2^a` tightening (65536→~11585); residual = barred monoprime-saturation count | `[DERIV + MEASURED]` |
| 8 | res_exact validated vs sympy (80 configs); n=16 w=2 full lab (534 016 configs) + n=32 family height-count | `[MEASURED]` |
| 9 | no advance on C1; C1 status unchanged `[OPEN]`; five REDUCE + one INADMISSIBLE banked as neutral structural lemmas | VERDICT |

---

## 10. Reconciliation with the corpus

- **Angle A (`c1_next_moves §1`, `avg_over_p_gcd`).** Angle A's `Σ_p Γ(p) ≤ Σ_S ω(R(S)) ≤ T` uses
  moment `k=0` (the raw count). All five smart techniques re-derive that same zeroth-moment/annealed
  object by different routes (Northcott IS the cap; BV+`𝔭`-constraint IS `C(n,m)/p^w`; product formula
  IS the two-place squeeze). None decouples the `φ(n)` relaxation into new information — the loss
  Angle A absorbs into the constant `T` is exactly the average/volume character these tools share.
  Consistent; no advance. `[GROUNDED]`
- **Griffiths §4 (`griffiths_rare_region_algebra`).** The ceiling-as-optimal-fluctuation reading is
  confirmed and the ONLY smart improvement (technique 2's `2^a`) reproduces Griffiths §4's
  65536→~11585. The mean→max wall this note pins term-by-term is Griffiths' "saddle controls the
  average, `max_z` is off the saddle." `[GROUNDED]`
- **The barred clique horn (`pte_bridge §4b`).** Every technique that tries to reach `N̄` (Siegel's
  floor-raising, the saturation-count residual of the gap) lands on the monoprime-saturation count =
  the barred joint-moment statement. This note is a fifth independent confirmation (after moments,
  RMT, Griffiths, SDRG) that the joint count is the residue. `[GROUNDED]`
- **Prior Subspace/Baker verdicts (`gcd_subspace_triage`, `baker_fixed_embedding`, `lit_sweep31`).**
  Those adjudicated the w=2 two-form `V`; this note confirms the identical three walls (additive
  rank-0 torsion; per-pair not collective; Parseval-max not small) hold for the GENERAL resultant/PTE
  scheme, and adds the measured Parseval-scale evidence (§4). `[GROUNDED + MEASURED]`

---

## 11. Coverage and caveats

- **Sources.** Bombieri–Vaaler (Invent. Math. 73, 1983), Schmidt Subspace / Evertse–Schlickewei
  (Ann. Math. 155, 2002), Evertse (Acta Arith. 89, 1999), Northcott/Schanuel/Batyrev–Manin are cited
  in their STANDARD textbook forms; the char-p unit-equation / Voloch / Conway–Jones facts are taken
  from the corpus's at-source sweeps (`lit_sweep31`, verified there this campaign), not re-rendered
  from PDF this session. Flagged, as `griffiths` flagged its physics.
- **Numerics** are at n=16 (full, w=2) and the n=32 family (height-count); small `n` licenses NOTHING
  asymptotic — the experiment corroborates the derivational verdict, it does not prove it. The n=32
  monoprime signatures are the corpus's verified 5/5 (`pte_bridge`/`pte_discriminator`), cited not
  re-enumerated (the O(C(32,r)) census is another agent's job); the resultant machinery is
  independently validated vs sympy here.
- **A reach to `N̄` would be extraordinary** and would need the exact conditional of §7 (a collective
  archimedean lower bound for spread exponents, or correlated joint control of the resultant family) —
  neither is supplied by any technique here; the honest outcome is REDUCES/INADMISSIBLE throughout.
- **No owned file touched.** New: `notes/archimedean_smart_sharpening.md`,
  `experiments/archimedean_smart_probe.py` (+ `_out.txt`).
