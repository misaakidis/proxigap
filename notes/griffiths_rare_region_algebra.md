# Griffiths rare-region algebra mapped onto C1: REDUCES to Angle A (with the exact reason), plus one standalone [DERIV] — the archimedean ceiling IS a hard optimal-fluctuation cutoff, and z' = ⌈w/2⌉

*2026-07-23, Griffiths-depth agent. Charge: test whether the FINER Griffiths rare-region
structure (distribution of local scales ρ(Ω), dynamical exponent z', saddle-point, optimal-
fluctuation cutoff) maps precisely onto C1's open object and SHARPENS the Angle-A sieve into
quantitative self-averaging, or REDUCES to it. Physics verified at source this session
(Griffiths PRL 23,17 (1969); Vojta review cond-mat/0602312, ar5iv rendering; McCoy–Wu;
D.S. Fisher IRFP PRB 51,6411). New experiment: `experiments/griffiths_rare_region_density.py`
(exact, n=16 w=2 exhaustive over split primes ≤ 1300 with pair-cap; n=32 spot-check). Companions
engaged directly: `mbl_eth_no_glass_transfer.md` §3.2 (the "points the wrong way" prior),
`rem_extreme_value.md` (the REM split), `c1_next_moves_results.md` §1 + `avg_over_p_gcd_attempt.md`
(Angle A), `pte_bridge_and_pure_products.md` + `pte_discriminator_predictive_tests.md` (the
monoprime signature, family finiteness), `ENTROPY_*` (freezing/REM, k=inverse temperature),
`FLAGSHIP_PROOF_LEDGER.md` §6 (C1 = self-averaging of the moving cluster N̄). Every claim tagged
per `RESEARCH_METHODOLOGY.md` §3; PUN-GUARD (§5) applied hard; negative recorded as neutral
structural lemma (§7).*

**Tag legend.** `[THM]` proved · `[VERIFIED src]` confirmed against primary literature this
session · `[GROUNDED]` rests on a corpus theorem/measurement · `[DERIV]` exact reasoning ·
`[MEASURED]` machine-checked numeric · `[ANALOGY]` real structural parallel, no mechanism ·
`[PUN]` shared word not shared mechanism · `[OBSTRUCTION]` neutral structural lemma · `[OPEN]`.

---

## 0. VERDICT — read first

> **REDUCES to Angle A, with a sharp and illuminating reason — plus TWO genuine [DERIV] byproducts
> worth banking.** The Griffiths self-averaging criterion is built on a CONTINUOUS power-law
> distribution of local scales `ρ(Ω) ~ Ω^{d/z'−1}` with a nonuniversal, continuously-varying
> dynamical exponent `z'` that can sit on either side of a threshold. Our arithmetic "local gap"
> `Ω ↔ v_p(N) = v_p(Res(Φ_n,f_D))` has **no such distribution**: it is PINNED at the split-prime
> floor `⌈w/2⌉` (measured: 100 % of split-prime-hosted collisions satisfy `v_p ≥ ⌈w/2⌉`, 82 % sit
> *exactly* at the floor, with a steep faster-than-geometric tail — NOT a power law). So there is no
> tunable `z'` to place in a "no-glass range"; the Griffiths criterion collapses to two things the
> corpus already owns: (a) the annealed rare-region density `~ p^{−⌈w/2⌉}` whose convergence is
> **exactly Angle A's density-0 finite-family conclusion**, and (b) the quenched fibre-max, which is
> **C1 itself** (the mean→max gap). Griffiths dresses Angle A in physics; it does not sharpen it,
> for the same reason every route reduces: the saddle controls the AVERAGE, and `Λ_max`/`N̄` is an
> EXTREMAL functional off the average (`mbl_eth §4.4`, `self_averaging_gate` — the order-parameter
> `P(q)` fact).

**The two [DERIV] byproducts that DO survive (both real, both new framings):**

1. **The archimedean height ceiling `p ≤ (2k)^{n/(2w)}` IS a HARD optimal-fluctuation cutoff** —
   the DETERMINISTIC (integrality-forced) analog of Griffiths' PROBABILISTIC (typical) `L_max ~
   (ln V)^{1/d}`. This recasts the PROVEN exceptional-family finiteness as a Griffiths optimal
   fluctuation whose cutoff is EXACT, not typical. Honest caveat below: the ceiling is *loose*
   (predicts `p ≤ 65536` at `k=8`; family dies at 2273), so it explains *why* the family is finite,
   not *where* it dies. `[DERIV + VERIFIED src + MEASURED]`

2. **The dynamical exponent is `z' ↔ ⌈w/2⌉` (the split-prime valuation floor), and the Griffiths
   convergence/self-averaging threshold `z' < d` is exactly `⌈w/2⌉ > 1`, i.e. `w ≥ 3`.** This
   reframes the corpus's *known* `w`-stratification as the Griffiths rare-region **class boundary**:
   `w=2` (`⌈w/2⌉=1`, `Σ_p p^{−1}` diverges) is the MARGINAL Class-B edge — the degenerate hard corner
   the corpus keeps finding; `w=4` (`Σ_p p^{−2}` converges) gives the finite family; `w=Θ(n)`
   (`⌈w/2⌉→∞`) is deep Class A where everything is `O(1)`. But this convergence is the ANNEALED
   density — still Angle A, not the quenched `N̄`. `[DERIV + GROUNDED]`

**Wrong-way adjudication (sharpening `mbl_eth §3.2`).** Legitimate use: Griffiths as a **diagnostic**
of the exceptional set's structure — it correctly frames the REM split (`rem_extreme_value`), and the
optimal-fluctuation cutoff is genuine physics correctly applied. Illegitimate use: Griffiths as a
**route to proving** C1 self-averaging — Griffiths theory is a theory of the phase where self-averaging
FAILS (rare regions dominate); the phase where it HOLDS is the disorder-irrelevant / `z'<d` side where
Griffiths is essentially SILENT (Class A: "no anomaly here"). Proving C1 needs a positive tool on the
silent side; Griffiths supplies none. We are doing the diagnostic, not the proof. `[DERIV]`

---

## 1. The physics, verified at source

`[VERIFIED src: Vojta, "Rare region effects at classical, quantum and non-equilibrium phase
transitions," J. Phys. A 39, R143 (2006), cond-mat/0602312, ar5iv rendering; Griffiths PRL 23, 17
(1969); the five-dim contact process paper Vojta–Hoyos arXiv:1405.4337 for the class scheme.]`

- **Rare-region rarity:** a rare region of linear size `L` occurs with probability
  `w(L) ~ exp(−p̃·L^d)`, `p̃ = −ln(1−p)` (dilution). `[VERIFIED src]`
- **Three-class scheme** by rare-region effective dimension `d_RR` vs the lower critical dimension
  `d_c^−`:
  - **Class A** (`d_RR < d_c^−`): rare regions cannot order; contribution exponentially weak; free
    energy carries only an **essential (Griffiths) singularity** — the original Griffiths 1969 result.
  - **Class B** (`d_RR = d_c^−`, marginal): the local gap closes exponentially in the rare-region
    volume, `Ω(L) ~ exp(−σL^{d_c^−})`; combined with `w(L)` this gives a **power-law density of states
    `ρ(Ω) ~ Ω^{d/z'−1}` with a NONUNIVERSAL, continuously-varying exponent `z'`** — strong Griffiths;
    the average susceptibility/relaxation `∫ρ(Ω)Ω^{−1}dΩ` **diverges over a finite region** when `z'`
    is large enough. `[VERIFIED src]`
  - **Class C** (`d_RR > d_c^−`): rare regions order independently → **smeared** transition.
- **Self-averaging threshold** `[VERIFIED src / standard]`: with `ρ(Ω) ~ Ω^{d/z'−1}`, the disorder
  average `⟨χ⟩ ~ ∫_0 Ω^{d/z'−2}dΩ` converges at `Ω→0` iff `d/z' > 1`, i.e. **`z' < d` self-averages,
  `z' > d` is rare-region-dominated (non-self-averaging)**; `z'` diverges on approach to criticality.
- **Optimal fluctuation** `[DERIV from `w(L)`, standard]`: in a finite volume `V`, the largest rare
  region has size `L_max` set by `V·w(L_max) ~ 1 ⟹ p̃·L_max^d = ln V ⟹ L_max ~ (ln V / p̃)^{1/d}`.
  This is a **TYPICAL** statement (the largest fluctuation one expects to *see* in `V` samples).

---

## 2. The dictionary, made exact — term by term, tagged

`k = |M Δ M'|`, `f_D = 1_M − 1_{M'}` the `{−1,0,1}` window-`w` difference config, `N = Res(Φ_n,f_D)`,
`G(z) = #{m-subsets of μ_n with syndrome z}` the fibre count, `A = C(n,m)/p^w` the annealed level.

| Griffiths object | our object | correspondence | status |
|---|---|---|---|
| rare region (locally ordered droplet) | exceptional prime `p` / conspiring config `f_D` | the deterministic stratum carrying the tail | `[GROUNDED: rem_extreme_value; pte_bridge]` |
| region strength `W(L)` | fibre count `G(z)` | the "how anomalous" amplitude | `[GROUNDED]` |
| local gap `Ω` | `v_p(N)` (arithmetic depth) | deeper resonance ↔ smaller gap; `Ω ~ p^{−v_p}` | `[ANALOGY→MEASURED §3]` |
| rarity `exp(−p̃L^d)` | divisibility density `p^{−⌈w/2⌉}` | `p̃L^d ↔ ⌈w/2⌉·ln p` (so "`L^d`" ↔ `ln p`, "`p̃`" ↔ `⌈w/2⌉`) | `[DERIV]` |
| disorder rate `p̃` | valuation floor `⌈w/2⌉` | the split-prime floor lemma `v_p ≥ ⌈w/2⌉` | `[GROUNDED: pte_bridge §3]` |
| dynamical exponent `z'` (tail of `ρ(Ω)`) | tail exponent of `ρ(v_p)` | **degenerate — pinned, not power-law** (§3) | `[MEASURED — the key negative]` |
| **optimal fluctuation `L_max ~ (ln V)^{1/d}`** | **archimedean ceiling `p ≤ (2k)^{n/(2w)}`** | `ln V ↔ ln|N|_max`; ours EXACT, theirs typical | `[DERIV — the key positive, §4]` |

Two honest notes on the dictionary. (i) There is **no spatial dimension `d`** in `μ_n` (a 0-dim
cyclic evaluation set); only the *product* `L^d ↔ ln p` is defined, so `d` and `z'` appear only
through the combination that survives — the valuation `⌈w/2⌉`. (ii) The gap identification
`Ω ↔ v_p` is the charge's; an equally valid one is `Ω ↔ 1/G(z)` (inverse fibre weight), which lands
on the fibre-count landscape of `rem_extreme_value` — also NOT power-law (§3.3). Both candidate `ρ`'s
fail the Griffiths form, by different routes, and that redundancy is the whole content of the fork.

---

## 3. The C1 saddle and OUR z' — measured, and it is degenerate

### 3.1 C1 as a rare-region-sum / saddle-point convergence `[DERIV]`

`Λ_max = max_z G(z)` is a zero-temperature ground state: with `E(z) = −log G(z)`,
`Z(k) = Σ_z G(z)^k = Σ_z e^{−kE(z)}` and `(1/k)log Z(k) → log Λ_max + (log N_max)/k`
(`ENTROPY_ROUND2`, exact). The Griffiths reading: C1 (`Λ_max = annealed up to poly`) holds
**iff the rare-region sum converges** — iff the sparse anomalous strata (`z=0`, the sporadic orbits
`N_sp`, the exceptional primes) do not out-weigh the self-averaging bulk. In Griffiths language:

> **C1 ⟺ arithmetic rarity beats combinatorial fibre strength ⟺ the rare-region sum
> `Σ_{rare} (density)·(strength)` converges ⟺ the `z'`-analog sits on the self-averaging side.**

### 3.2 The measurement — `ρ(v_p)` is floor-pinned, not power-law `[MEASURED]`

`experiments/griffiths_rare_region_density.py`, n=16, w=2 (floor `⌈w/2⌉ = 1`), exhaustive over
split primes `p ≡ 1 mod 16`, `p ≤ 1300`, `m ∈ {4,6,8}`, 14 596 split-prime-hosted collision configs
(pair-cap 40/fibre at the two smallest primes — flagged; the tail statistics are cap-insensitive):

```
   ρ(v_p) = { v_p=1 : 11927 (81.7%),  v_p=2 : 2497 (17.1%),  v_p=3 : 171 (1.2%),  v_p=4 : 1 }
   fraction with v_p ≥ floor(=1)          = 1.0000     (the split-prime floor lemma, exact, 100%)
   ratios of successive bins  0.209, 0.068, 0.006       (DECREASING ⇒ faster than geometric)
   odd(N) = pure power of host prime       = 78%        (monoprime — matches pte_bridge)
```

- **The floor lemma `v_p ≥ ⌈w/2⌉` holds for 100 % of configs** — a HARD lower cutoff on the "gap
  depth," the arithmetic analog of a rare region being unable to be shallower than a minimum size.
- **The distribution is NOT the Griffiths power law.** A Class-B power law needs `P(v_p) ~ p^{−(d/z')v_p}`
  (geometric in `v_p`, constant bin ratios). Ours has *decreasing* ratios (0.21 → 0.068 → 0.006):
  it is concentrated at the floor with a **steep, faster-than-geometric tail**. Forced into a `z'`,
  the tail reads `z' → small` — deep on the **self-averaging (`z'<d`) side**, i.e. **Class A** (weak
  Griffiths, essential singularity), NOT the Class-B power-law regime where a nonuniversal `z'` lives.
- **So OUR `z'` is degenerate:** there is no continuous, tunable exponent to evaluate against a
  threshold. The "distribution of local scales" that the Griffiths criterion consumes collapses to a
  near-delta at the floor `⌈w/2⌉`.

### 3.3 The other candidate `ρ` also fails — from the corpus, no new compute needed `[GROUNDED]`

If instead `Ω ↔ 1/G(z)` (inverse fibre weight), the distribution is the `rem_extreme_value`
landscape. That note measured it exhaustively: the generic bulk is short-range / independent-EV
(Gumbel-type over `p^w/n` cells), the tail above `3·max(A,Λ₀)` is **empirically EMPTY** (18/18),
and **"no tail form fits" — not Poisson, not Gaussian-with-true-variance, no uniform power law**
(`rem §8.2`). Plus isolated deterministic spikes at `z=0` (up to 10.9σ) and the sporadic orbits.
So the fibre-count `ρ` is EV-bulk + deterministic spikes, again **not** a Griffiths power law with a
continuous `z'`. Both candidate local-scale distributions fail the Class-B form.

### 3.4 What the annealed density DOES give — and it is Angle A `[MEASURED + DERIV]`

The rare-region **density** (collisions hosted per split prime) falls as a power of `p`; measured
log-log slope `−1.81` (small-`p` bins cap-flattened; consistent with the annealed second-moment
count `~ C(n,m)²/p^w = p^{−w} = p^{−2}`). The one clean invariant: **the annealed density exponent is
the valuation floor**, `p^{−⌈w/2⌉}`. Hence the saddle/rare-region sum over primes:

```
   Σ_{p ≡ 1 mod n}  (config count) · p^{−⌈w/2⌉}      converges  ⟺  ⌈w/2⌉ > 1  ⟺  w ≥ 3.
```

This convergence is **exactly Angle A's conclusion**: a density-0, finite exceptional family
(`c1_next_moves §1`; `Σ_p Γ(p) ≤ Σ_S ω(R(S)) ≤ T`). And it explains the corpus's `w`-stratification
as the Griffiths **class boundary**:

| `w` | `⌈w/2⌉` = `z'`-analog | `Σ_p p^{−⌈w/2⌉}` | Griffiths class | corpus fact |
|---|---|---|---|---|
| 2 | 1 | **diverges** (harmonic) | Class-B **marginal edge** | the degenerate hard corner (`rem`, all of §§1–16) |
| 4 | 2 | converges | Class A (weak) | finite family, dies at 2273 (`pte`) |
| `Θ(n)` | `→∞` | super-convergent | deep Class A | everything `O(1)` (`rem §18`, STEP 0) |

That the *known* `w`-dependence of C1's difficulty coincides with the Griffiths rare-region class
boundary is a genuine, illuminating `[DERIV]`. **But it is the ANNEALED (summed-over-`p`) statement —
the Angle-A object — not the quenched per-prime max `N̄` (C1 proper).** The saddle converges for the
AVERAGE; the extreme `max_z G(z)` is off the saddle.

---

## 4. The optimal-fluctuation recasting — a standalone [DERIV]

This is the one place the finer Griffiths structure adds something durable, and it stands on its own.

**Griffiths optimal fluctuation** (typical): `p̃·L_max^d = ln V ⟹ L_max ~ (ln V/p̃)^{1/d}` — the
largest rare region one *typically sees* in volume `V`, balancing rarity against number of tries.

**Arithmetic ceiling** (exact): a conspiracy at split prime `p` needs `p^{⌈w/2⌉} | N` with `N` a
NONZERO integer bounded by the archimedean height `|N| ≤ (2k)^{n/4}` (AM–GM/Parseval over the `n/2`
odd factors, `pte_bridge §3` = `norm_per_rung`). Integrality forces
```
   p^{⌈w/2⌉} ≤ |N| ≤ (2k)^{n/4}      ⟹      ⌈w/2⌉·ln p ≤ (n/4)·ln(2k)      ⟹      p ≤ (2k)^{n/(2w)}.
```
Term by term this is the optimal fluctuation with the correspondence
```
   ln V  ↔  ln|N|_max = (n/4)ln(2k)        (log of the resource bound)
   p̃    ↔  ⌈w/2⌉                            (the disorder rate / valuation floor)
   L_max^d ↔ ln p_max                        (log of the extreme rare-region "size")
```
> **The archimedean height ceiling is the DETERMINISTIC analog of the Griffiths optimal fluctuation:
> where physics gives a *typical* largest rare region (rarity × tries ~ 1, probabilistic), integrality
> gives an *exact hard ceiling* (p-adic depth ≤ archimedean height, no probability). This recasts the
> proven family-finiteness as a Griffiths optimal fluctuation with an EXACT cutoff.** `[DERIV +
> VERIFIED src]`

**Adversarial check — does it predict the terminus? NO, and this is the honest boundary `[MEASURED]`.**
At `n=32, w=4, ⌈w/2⌉=2`, `k=8`: ceiling `p ≤ 16^4 = 65 536`. The family DIES at **2273** (`m=8`),
`~29×` inside the ceiling. To land the ceiling on 2273 one needs `2k ≈ 2273^{1/4} ≈ 6.9`, i.e. `k≈3.5`
— but the family configs have `k = 7,8` (`pte_discriminator §2`), where the ceiling is 38 416–65 536.
So the ceiling is the HARD upper bound (the absolute largest rare prime that could *ever* conspire),
while the actual terminus is the TYPICAL largest — set by where the density of *monoprime-saturating*
configs falls below 1, which requires the monoprime-saturation probability the corpus leaves
uncontrolled (`pte_bridge §4b`: the clique/counting horn is barred). The recasting therefore explains
**why the family is finite** (a hard cutoff exists, exactly as `pte_discriminator §1` says "absence is
arithmetic … the ceiling permits primes to ~11.5k that do not occur") but **not where it dies**. This
is precisely the Griffiths situation: `L_max` (absolute) over-estimates the typical largest rare region
when the measure/prefactor matters. Fair, and worth stating that way.

---

## 5. The fork, resolved: REDUCES (with the exact reason)

The charge's decisive fork:

**(a) SHARPENS?** — would require that controlling the DISTRIBUTION `ρ(v_p)` (a finer object than
Angle A's zeroth moment `Σω`) yields quantitative self-averaging at every non-exceptional prime,
reaching the moving cluster `N̄`. **NO.** §3.2 measures `ρ(v_p)` to be floor-pinned (no continuous
`z'`), and §3.3 shows the alternative fibre-count `ρ` is also non-power-law. There is no finer handle:
the distribution is controlled by exactly the two objects the corpus already has — the valuation FLOOR
`⌈w/2⌉` (which fixes the annealed exponent = Angle A) and the fibre MAX (= C1). Controlling `ρ` beyond
its floor is controlling the max, which is C1 itself, not a sharpening of it.

**(b) REDUCES?** — **YES, this is the outcome.** The arithmetic rarity `p^{−⌈w/2⌉}` IS what Angle A
counts (the split-prime valuation feeding `Σω`), and `ρ(v_p)` is *not* controllable beyond the total
`Σω`: it is pinned at the floor with a non-power-law tail, so it carries no extra self-averaging
information. The Griffiths saddle converges on the ANNEALED side (§3.4) = Angle A's density-0 finite
family; the mean→max step — the quenched `N̄ = max_{z≠0} G(z)`, the actual C1 object
(`FLAGSHIP §6`) — is exactly where the saddle is silent, because `max_z` is an EXTREMAL /
order-parameter functional (the arithmetic `P(q)`; `self_averaging_gate`, `mbl_eth §4.4`) and
concentration/saddle collapses the *mean*, costing a `~p²`-fibre union bound `≥ log p` to recover the
max — **the one factor `log n`.** Griffiths is the physics DRESS of Angle A.

**Which moment fails / where the distribution control breaks — stated precisely.** Angle A uses moment
`k=0` (`Σω`, the total count). Griffiths would need the full `ρ(v_p)` to have a Class-B power-law tail
whose exponent `z'` self-tunes below the max. Our `ρ(v_p)` has NO such tail (floor-pinned, Class A),
so the only extractable exponent is the floor `⌈w/2⌉`, which reproduces `k=0`. The distribution control
breaks at exactly the mean→max transition: the annealed density (`Σ_p`, convergent) is controlled, the
per-prime extreme (`max_z`) is not — the identical wall as the moment ladder (`k* = Θ(log n)`,
`ENTROPY_ROUND2`), the RMT route (TW = typical extreme), and the Deligne discrepancy
(`k=O(log p)` bulk vs `k~log N` tail).

**What a proof WOULD need** (so the gap is precise): a bound on the quenched `max_z G(z)` — equivalently
`|Γ| ≤ poly(n)` for the high-degree fold line (`FLAGSHIP §6`, `STATUS_high_degree`), or `N_sp = poly(n)`
uniformly in `m` (`rem §15`) — i.e. control of the extreme value, not the average. Griffiths supplies
the average (Class-A convergence) and is silent on the extreme; no rearrangement of the rare-region sum
crosses from one to the other.

---

## 6. PUN-GUARD + wrong-way adjudication (engaging `mbl_eth §3.2` directly)

`mbl_eth §3.2` ruled: "Griffiths points the wrong way — it is a rigorous account of *why the tail is
anomalous*, the opposite of a no-glass guarantee." This probe sharpens that into a clean two-part
adjudication the charge asks for:

- **(i) Griffiths as a DIAGNOSTIC of the exceptional set — LEGITIMATE.** It correctly frames the REM
  split (`rem_extreme_value`: bulk self-averages, rare algebraic points `z=0`+`N_sp` carry the tail —
  this IS the Griffiths bulk/rare-region dichotomy). The optimal-fluctuation cutoff (§4) is genuine
  physics correctly applied — a real, exact `[DERIV]`. The `z' = ⌈w/2⌉` class-boundary reading (§3.4)
  is a real, illuminating `[DERIV]`. None of these is a pun: each rides an exact correspondence
  (integrality ↔ optimal fluctuation; valuation floor ↔ disorder rate), not a shared word.
- **(ii) Griffiths as a ROUTE to PROVING C1 self-averaging — AGAINST THE GRAIN.** Griffiths theory is
  a theory of the phase where self-averaging FAILS (Class B, `z'>d`, rare regions dominate). The phase
  where it HOLDS (Class A, `z'<d`) is where Griffiths singularities are WEAK/essential and the theory
  is *silent* — it says "no anomaly," which is the ABSENCE of a mechanism, not a positive proof. C1
  needs a positive tool on the silent side. Per the Harris logic (`mbl_eth`), proving self-averaging is
  the disorder-IRRELEVANT question, where the Griffiths saddle CONVERGING is necessary but the
  convergence tool is the annealed one (Class-A weakness) = Angle A. So invoking Griffiths *to prove* C1
  is using a no-self-averaging mechanism to argue FOR self-averaging.

> **Adjudication: we are doing (i), and only (i).** The corpus's `mbl_eth §3.2` "wrong way" verdict
> stands and is now sharper: Griffiths is not merely pointing away from the answer — it is a theory of
> the OTHER phase, whose silence on our phase is not evidence. But the DIAGNOSTIC use is genuinely
> productive and yields the two `[DERIV]`s above. The wrong-way ruling bars the *proof* use; it does
> not bar the *diagnostic* use, and this note banks the diagnostic yield.

---

## 7. Reconciliation with the corpus

- **`rem_extreme_value.md`** ("literally REM"; worst case = `z=0` 10.9σ + sporadic `N_sp`). Griffiths
  *diagnoses* this exactly: the rare deterministic strata ARE the rare regions; the generic landscape
  self-averages (Class-A bulk). But diagnosing it does not bound `N_sp` — Griffiths says "rare regions
  dominate the tail," never "they are polynomially few." `N_sp = poly(n)` is the arithmetic residue,
  off the Griffiths map (it is the extreme, not the average). Consistent, not advancing.
- **Angle A** (`c1_next_moves §1`, `avg_over_p_gcd`). The Griffiths saddle-convergence `Σ_p p^{−⌈w/2⌉}`
  IS Angle A's `Σ_p Γ(p) ≤ Σ_S ω(R(S)) ≤ T`, re-expressed. Same density-0 EXISTENCE, same cap, same
  silence at deployed `~2^200`. Griffiths adds the physics reason (Class-A convergence) and the
  `w`-class boundary, not a new bound. The `avg_over_p` `φ(n)`-circularity is the analog of a saddle
  that re-expresses the pointwise excess — same lossy relaxation.
- **`ENTROPY_*`** (freezing/REM, `k` = inverse temperature, `k* = log N_max ≈ log n`). The freezing/REM
  picture and Griffiths are the same physics family (Derrida's REM is the mean-field Griffiths limit).
  The `k* = Θ(log n)` mean→max gap is the `log n` Griffiths cannot cross — the same residue in the
  moment-index language. `[GROUNDED]`
- **`mbl_eth §3.2`** — engaged in §6; verdict sharpened, not overturned.
- **`pte_bridge` / `pte_discriminator`** — `v_p = ⌈w/2⌉` (the floor), monoprime saturation, family dies
  at 2273: these are the `z'`-analog value, the strength-pinning, and the optimal-fluctuation terminus.
  This note gives them a coherent Griffiths reading and the ceiling `[DERIV]`.

---

## 8. Ledger

| # | claim | tag |
|---|---|---|
| 1 | Griffiths `w(L)~exp(−p̃L^d)`; 3-class scheme; Class B `ρ(Ω)~Ω^{d/z'−1}`, nonuniversal `z'`; self-averaging `z'<d`; opt. fluct. `L_max~(lnV)^{1/d}` | `[VERIFIED src: cond-mat/0602312; PRL 23,17]` |
| 2 | `ρ(v_p)` FLOOR-PINNED: 100% `v_p≥⌈w/2⌉`, 82% at floor, faster-than-geometric tail — NOT power-law; no continuous `z'` | `[MEASURED — n=16,w=2, exhaustive]` |
| 3 | fibre-count `ρ` also non-power-law (EV-bulk + deterministic spikes, empty tail) | `[GROUNDED: rem §8.2, §11]` |
| 4 | annealed rare-region density `~p^{−⌈w/2⌉}` (measured slope −1.81 ≈ −w); `Σ_p` converges ⟺ `w≥3` = Angle A density-0 | `[MEASURED + DERIV]` |
| 5 | `z' ↔ ⌈w/2⌉`; `w`-stratification = Griffiths class boundary (`w=2` marginal edge, `w=4` Class A, `w=Θ(n)` deep A) | `[DERIV + GROUNDED]` |
| 6 | archimedean ceiling `p≤(2k)^{n/(2w)}` = HARD (deterministic) optimal-fluctuation cutoff; `lnV ↔ ln|N|_max`, `p̃ ↔ ⌈w/2⌉` | `[DERIV + VERIFIED src]` |
| 7 | ceiling is LOOSE: predicts `≤65536` at `k=8`, family dies at 2273; explains finiteness not terminus | `[MEASURED]` |
| 8 | FORK = REDUCES: no tunable `z'` ⟹ saddle gives annealed (Angle A); mean→max (`N̄`) off the saddle = the one `log n` | `[DERIV]` |
| 9 | wrong-way: diagnostic use legitimate (banks 6,5); proof use against-grain (Griffiths silent on `z'<d` side) — sharpens `mbl_eth §3.2` | `[DERIV]` |
| 10 | no counterexample; no advance on C1; C1 status unchanged `[OPEN]`; two `[DERIV]` framings banked | VERDICT |

---

## 9. Coverage and caveats

- **Physics** verified at source via the ar5iv rendering of the Vojta review + the Griffiths 1969
  reference + the Vojta–Hoyos class-scheme paper; the raw PDFs did not render (FlateDecode), so the
  optimal-fluctuation `L_max~(lnV)^{1/d}` and the `z'<d` threshold are the standard `[DERIV]` from the
  verified `w(L)` and `ρ(Ω)` forms, not lifted verbatim from a rendered equation. Flagged.
- **`ρ(v_p)`** measured at **n=16, w=2 only** (floor `⌈w/2⌉=1`); the pair-cap (40/fibre) at `p∈{17,97}`
  biases the annealed-density slope but not the tail shape (the `v_p≥2` bins are far from the cap). The
  n=32,w=4 floor `⌈w/2⌉=2` is taken from the corpus (`pte`, 5/5 monoprime), not re-measured here.
- **`z'` measurement is at threshold in the honest sense the charge warned of**: at accessible `n` the
  distribution is *clearly* floor-pinned (not power-law), which is what licenses the REDUCE reading —
  but "floor-pinned, no continuous `z'`" is a small-`n` statement about the *shape*, not an asymptotic
  claim. It licenses nothing about `N̄`'s growth, exactly as `open_family_gamma_computation`'s flat
  `n≤64` evidence cannot separate `poly(n)` from `O(1)`. Stated plainly.
- **The optimal-fluctuation ceiling `[DERIV]`** is exact as an inequality (integrality); its *looseness*
  vs the terminus (§4) is measured, not derived — closing that gap needs the monoprime-saturation count,
  which is the barred clique/counting horn (`pte_bridge §4b`).
- No file owned by another agent was touched (SDP-3, f=2, Angle-A source, Layer-2, middle_m, rns_crt).
  New note + `experiments/griffiths_rare_region_density.py` only.

---

## §10. SDRG method + Kovács–Iglói (2022) — assessment

*2026-07-23, same agent, follow-up. Charge: assess Strong Disorder RG (SDRG) as a METHOD for C1,
building on §§0–9. Source pinned at open access (PMC8776845). Physics verified there this session.*

### 10.0 VERDICT — read first

> **SDRG is the MAX-native tool for the right REGIME (strong disorder, where the extreme is handled
> directly and moment/monodromy methods fail) — and it fails on C1 for TWO independent, decisive
> reasons, plus it delivers one genuine piece of CORROBORATION.** (1) **Admissibility:** SDRG's
> decimation rule requires a LOCAL chain/lattice of RANDOM couplings so that eliminating the strongest
> one generates a *local* effective coupling `J_eff ~ J_L J_R/Ω` to its neighbours. Our object is a
> single DETERMINISTIC prime with monodromy-long-range-correlated site values and NO local
> random-coupling chain — the exact `no-i.i.d.-block` admissibility failure of `mbl_eth §3.1`. The
> rule literally cannot be run. (2) **Wrong class:** SDRG's fixed point is the Infinite-Randomness
> Fixed Point (IRFP), which governs the RTFIM Griffiths phase — the **Class-B**, continuously-varying-
> `z'`, strong-Griffiths, *self-averaging-FAILS* phase. My §3 measured our object to be **Class A**
> (floor-pinned `ρ(v_p)`, no tunable `z'`). SDRG is the machinery for the *opposite* class. So:
> **inapplicable (admissibility) + against-grain (wrong class)** — the max-decimation structure does
> **not** survive the non-locality. And separately (3) the fold `x↦x²` is **block-spin (Kadanoff,
> uniform) RG, not SDRG** — a decimation-RG `[PUN]`. (4) The log-`L` extreme of Kovács–Iglói is
> **genuine [ANALOGY]-grade corroboration** of C1's `log n` mean→max shape (the sub-extensive extreme
> = the no-glass signature, and it holds even in the harder Class B) — but it is a *different quantity*
> (cluster geometry in a real random magnet vs deterministic arithmetic max) and licenses **no
> transferable theorem**. Corroboration, not proof. `[OBSTRUCTION + one ANALOGY corroboration]`

### 10.1 Kovács–Iglói pinned at source `[VERIFIED src: Sci Rep 12, 1046 (2022), PMC8776845]`

- **Model:** random transverse-field Ising model (RTFIM) on hypercubic lattices in **d = 1, 2, 3**;
  diluted (percolation-cluster) and random (uniform `J`, `h`) variants.
- **SDRG decimation rule (Ma–Dasgupta–Hu):** eliminate the LARGEST parameter each step. Strong bond
  `J_ij`: merge `i,j` into a cluster with effective field `h̃ = h_i h_j / J_ij`. Strong field `h_i`:
  generate effective couplings between the neighbours, `J̃_jk = J_ji J_ik / h_i`. "Maximum rule" for
  parallel couplings in `d>1`. This is a **max-ordered, one-at-a-time, LOCAL-coupling-generating** RG,
  asymptotically EXACT at strong disorder (flows to the IRFP).
- **The exact result (the EXTREME cluster):** the "energy cluster" = the cluster with the *smallest
  excitation energy* = "the rare region we are looking for" — a **worst-case / max-type** object
  (disorder-averaged over samples, `[…]_av`). Its geometry grows **logarithmically** in the linear
  system size `L`:
  ```
     mass    [μ]_av(L) ≃ σ·ln L + c₂ ,      extent  [ℓ]_av(L) ≃ λ·ln L + c₁
     (random model)   d=1: σ≈1.0, λ≈1.7 ;  d=2: σ≈0.38, λ≈0.30 ;  d=3: σ≈0.16, λ≈0.13
  ```
  clusters quasi-1D / tree-like. **Confirmed EXTREME** (smallest-gap), not a typical average — it is
  the disorder-average of the per-sample worst rare region, an extreme-value statistic.

### 10.2 Is SDRG a method-match for C1? — the fold is block-spin, NOT SDRG `[DERIV + PUN]`

The attractive premise is exact: SDRG is the one RG that is MAX-based (targets the extreme) and
asymptotically exact at strong disorder — precisely where the corpus's moment/monodromy tools (exact
for weak/Gaussian disorder, bulk-`k`) fail, and precisely the `max_z` (mean→max) difficulty C1 is.
And the FRI fold `x↦x²` is a banked decimation RG (`G4`; `our_hamiltonian §102`). So: does the fold
admit an SDRG reformulation?

**No — the fold is Kadanoff BLOCK-SPIN RG, a different scheme.** Grounded, not asserted
(`our_hamiltonian.md` L102–106; `machine_has_a_hamiltonian.md` L62): "the fold is real-space RG
(**block-spin decimation**) … each decimation step contributes a full factor `log p`." The two schemes
are structurally distinct:

| | block-spin (fold `x↦x²`) | SDRG (Ma–Dasgupta–Hu) |
|---|---|---|
| what is decimated | ALL of `μ_n` uniformly (every antipodal pair `{x,−x}↦x²`) | the STRONGEST coupling first, one at a time |
| ordering | regular / data-independent | data-dependent (largest `Ω` first) |
| coupling generated | none local — a uniform `2:1` norm map | local `J_eff ~ J_L J_R/Ω` between neighbours |
| eigenvalue / yield | factor `log p` per fold (norm rigidity `[THM]`) | the IRFP flow |

The fold decimates the whole ring at once (uniform); SDRG decimates the extreme first and generates a
new *local* coupling. **"Decimation RG" is shared vocabulary between Kadanoff block-spin and
Ma–Dasgupta–Hu SDRG — a `[PUN]`.** The one real multiplicative structure (`N = ∏_{c odd} f_D(ζ^c)`,
norm = product of conjugates) is the *block-spin eigenvalue* (uniform product over the fixed Galois
orbit, computed once — the `log p` per fold), **not** an iterated max-ordered local `J_eff`. So there
is no local effective-coupling structure to iterate SDRG on: to run SDRG one needs a chain of couplings
between syndromes to renormalise, and §3.2 of `rem_extreme_value` measured the generic fibre landscape
to be short-range / **independent** (`C(δ)≈0`, no local coupling) plus rigid finite-group correlations
on measure-zero sets. Decimating the dominant cluster (`z=0`, the largest fibre) generates **no** local
effective coupling to "neighbouring" syndromes, because the neighbours are uncorrelated and the
arithmetic yields no `J_L J_R/Ω` rule. `[DERIV]`

### 10.3 Admissibility + wrong-class — the expected wall, decisively `[OBSTRUCTION]`

Two independent failures, either one fatal:

- **(a) No local random-coupling chain (admissibility).** SDRG *is* its decimation rule; the rule
  needs neighbours to generate `J_eff` between. A single deterministic prime with long-range monodromy
  correlations and no i.i.d. block (`mbl_eth §3.1`, `self_averaging_gate`) supplies no such chain. The
  method cannot even be initialised on our object. This is the same admissibility wall Harris/MBL/ETH
  hit — SDRG re-expresses it, does not remove it.
- **(b) Wrong class (against-grain).** Even granting a chain, SDRG flows to the IRFP, which describes
  the RTFIM **Griffiths phase = Class B** (`d_RR = d_c^−`, power-law `ρ(Ω)`, continuously-varying `z'`
  diverging at criticality, `P(q)`/order-parameter self-averaging FAILS). My §3 measured our object to
  be **Class A** (floor-pinned `ρ(v_p)`, no tunable `z'`, weak/essential Griffiths). SDRG's fixed point
  is for the class we are NOT in. Using the IRFP machinery to argue our (Class-A, self-averaging-holds)
  case is the §6 wrong-way error made sharper: SDRG is the *engine of the phase where self-averaging
  fails*.

**Adjudication: (a) inapplicable, expected wall — decisively.** The max-decimation structure does not
survive the non-locality; SDRG's power comes *precisely* from the local-random-coupling-chain flowing
to infinite randomness that our deterministic, long-range, Class-A object lacks. Same shape as every
physics near-hit (§7): the method that would natively handle `max_z` needs the ensemble structure the
deterministic object provably lacks. No reformulation reaches `max_z`; nothing banked as a lever.

### 10.4 Does the log-`L` extreme transfer? — corroboration, not a lever `[ANALOGY]`

The striking coincidence: Kovács–Iglói's extreme (smallest-gap) cluster has mass/extent `~ ln L`
(sub-extensive), and C1's expected answer is that `N̄ = max_{z≠0} G(z)` exceeds the annealed mean by
exactly ONE factor `log n` (sub-extensive = self-averaging = no glass; `FLAGSHIP §6`,
`ENTROPY_ROUND2`: `k* = log N_max ≈ log n`). The shapes match: an extreme that is only *logarithmically*
larger than typical is the no-glass signature — the worst case does not scale as a power of the volume.

**Why this is genuine corroboration.** (i) It is the right *kind* of object — the disorder-average of
the per-sample MAX (an extreme-value statistic), not the annealed mean; SDRG computes exactly the
mean→max quantity C1 is about. (ii) Converting units: their `L` is linear size, volume `V = L^d`, so
`ln L = (1/d) ln V`; our `n = |μ_n|` is the volume, so our `log n ↔ ln V` — both **logarithmic in the
system size**, the same sub-extensive shape. (iii) Most tellingly, this holds in the **harder Class B**
(strong Griffiths); if the extreme cluster geometry is only `log L` even there, our easier Class A
should be at least as well-behaved — so the `log n` gap is, if anything, conservative for us. This is
real physical evidence that C1 is TRUE with the `log n` gap we identified.

**Why it is not a lever (corroboration ≠ proof).** (i) Different quantity: their `log L` is the
*geometric* mass/extent of a spatial cluster in a *genuine random magnet*; ours is a *deterministic
arithmetic fibre-count* max. The cluster-geometry ↔ fibre-count map is the §2 `[ANALOGY]`, no mechanism.
(ii) Their extreme *gap* is `exp(−mass) ~ L^{−σ}` — a power law (that IS their `z'`, Class B); it is the
cluster *geometry* that is `log`, so the clean shape-match is geometry↔count, not gap↔count. (iii) No
theorem crosses from "SDRG extreme cluster mass `~ log L` in RTFIM (Class B, i.i.d. disorder)" to
"arithmetic `N̄ ~ mean·poly(log n)` (deterministic, Class A)". It is a physical expectation with the
right shape — the diagnostic side of §6, not the proof side. Like RMT/MIPT/ETH before it: a correct,
vivid, corroborating framing that transfers no theorem across the mean→max wall.

### 10.5 Ledger addition

| # | claim | tag |
|---|---|---|
| 11 | Kovács–Iglói: RTFIM `d=1,2,3`; SDRG max-decimation `J_eff~J_LJ_R/Ω`; EXTREME cluster mass/extent `~ln L` (σ,λ per d) | `[VERIFIED src: PMC8776845]` |
| 12 | fold `x↦x²` = block-spin (Kadanoff, uniform) RG, factor `log p`/fold — NOT SDRG; "decimation RG" a `[PUN]` | `[DERIV + GROUNDED: our_hamiltonian §102]` |
| 13 | SDRG inapplicable: no local random-coupling chain (admissibility, `mbl_eth §3.1`) AND flows to IRFP = Class B (wrong class vs our Class A) | `[OBSTRUCTION]` |
| 14 | log-`L` extreme = corroboration of C1's `log n` mean→max shape (holds even in harder Class B) but different quantity, no transferable theorem | `[ANALOGY]` |
| 15 | **SDRG: same-wall/against-grain (max-tool for the wrong class + no i.i.d. chain); log-`L` corroborates, proves nothing; C1 unchanged `[OPEN]`** | VERDICT |

### 10.6 Coverage/caveats

- Physics verified at the PMC HTML (open access); constants `σ,λ` quoted as rendered. The `ln L`
  laws and the SDRG rule are the paper's; the class assignment (RTFIM Griffiths = Class B) is standard
  (`§1`, Vojta review) and consistent with `z'→∞` at the IRFP.
- The "Class A (ours) easier than Class B (theirs), so `log n` conservative" argument is an
  *intuition from the class ordering*, not a transfer — flagged as such (§10.4).
- No new computation was needed beyond §3; no owned file touched.
