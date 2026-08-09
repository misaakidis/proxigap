# R311 — THE MODEL FITS, WITH NO FITTED CONSTANT — AND THE RESIDUAL IS ONE PRIME

Brief: `notes/BRIEF_R311_stratified_annealed_fit.md`, committed **before** the round at
2e796c2 (twelfth brief under R298's remedy).
Verification: `experiments/r311_stratified_annealed.py`, transcript `..._out.txt`
(exit 0, **19 checks, zero inconsistent**). Pure stdlib.
**Wolfram MCP remains unauthorized this session**; nothing here needed it.
R309 owns the condensation audit; not touched.

---

## THE VERDICT — verdict one at the band, verdict three at the prime

> **The stratified annealed model FITS the band totals with ZERO free parameters.**
> Ratios **0.877 / 0.892 / 0.978**, z = −0.67 / −1.54 / −1.42, all inside 2σ, plus an
> independent occurrence-count check that also agrees. **No constant was chosen. None was
> needed.**
>
> **So the coordinator's expected outcome does NOT happen: there is no per-stratum
> multiplicity.** R284's 3,182× does not appear here at any stratum. The residual is not
> multiplicity.
>
> **But the model fails PER PRIME, and 57% of the entire deviance comes from ONE PRIME.**
> p = 7937 alone supplies 232 of the 407 total χ², and its excess is **roughly uniform
> across all three strata** (7.1×, 8.2×, 13.7×). **The residual is a whole-prime multiplier
> that acts on every species at once** — not finiteness, not multiplicity, not the annealed
> count.

---

## 0. The four loci, enumerated once, no prime involved

| locus | k | size | orbits |
|---|---|---|---|
| L₀₀ crystalline | **0** | **120** | 8 |
| L₀₁ (p₁=0 over Z) | 1 | 35,840 | 1,120 |
| L₁₀ (p₂=0 over Z) | 1 | 492,800 | 7,700 |
| L₁₁ generic | 2 | 4,425,636,608 | 69,150,572 |

`|L(p₂=0)| = 492,920` verified by **two independent routes** — the coefficient of x⁴ in
`(1+4x+x²)^16` and the direct j-split — and `|L₀₀| = 120 = C(16,2)` by direct enumeration
of the intersection. The four loci **partition C(64,8) exactly**.

**Orbit sizes are forced, not measured**: any set with a nontrivial translation stabiliser
has a stabiliser containing ⟨32⟩, hence c = 0, hence lies in L₀₀ ∪ L₀₁. So L₁₀ and L₁₁ are
free (orbit 64), L₀₁ sets are exactly ⟨32⟩-invariant (orbit 32), and every locus divides
exactly by its forced size.

### The k = 0 prediction was already confirmed, and it is a real prediction

The model says the crystalline stratum has **zero accidents** and must be **completely
p-independent**. R310 measured **exactly 120 sets / 8 orbits at every one of the 65
primes** — re-derived here. That is a parameter-free prediction that could have failed at
any of 65 primes and failed at none. Noted as a confirmation, not as background, as the
brief required.

## 1. R310's counts re-derived (R289)

A fresh implementation of the two sector enumerations reproduces R310 exactly: band orbit
totals **26 / 182 / 3,913**, occurrence counts **14 / 41 / 40**, crystalline 8 at all 65.
The chain R307 → R308 → R310 → R311 has now been re-derived independently at every step.

## 2. Discriminating power — stated BEFORE the verdict

| stratum | expected orbits | Poisson σ | 2σ band |
|---|---|---|---|
| (=0,≠0) | 29.66 | 5.45 | ±36.7% |
| (≠0,=0) | 203.93 | 14.28 | ±14.0% |
| (≠0,≠0) | 4002.65 | 63.27 | ±3.2% |

**A factor of two is detectable in every stratum. So is a factor of 1.5.** The comparison
has the power to have failed. This is stated first because reporting a fit from a blind
comparison is the brief's failure condition — and the same shape as the m=4 power failure
caught in R307.

## 3. The comparison — nothing tuned

    Σ 1/p over the band = 0.026484        Σ 1/p² = 5.788e−05

| stratum | predicted | observed | ratio | z |
|---|---|---|---|---|
| (=0,≠0) | 29.66 | 26 | **0.877** | −0.67 |
| (≠0,=0) | 203.93 | 182 | **0.892** | −1.54 |
| (≠0,≠0) | 4002.65 | 3913 | **0.978** | −1.42 |

**All three inside 2σ with zero free parameters.** And the independent occurrence check —
the number of primes at which a stratum appears at all, predicted as `Σ_p (1 − e^{−λ(p)})`:

    (=0,≠0)  15.25 predicted vs 14 observed
    (≠0,=0)  42.49 predicted vs 41 observed
    (≠0,≠0)  41.74 predicted vs 40 observed

**THE MULTIPLICITY IS 1.** The coordinator expected failure by a constant per stratum, on
the grounds that "probability 1/p per accident" assumes equidistribution — the assumption
R284 measured wrong by 3,182×. **It is not wrong here.** That is a real negative and it is
worth as much as the fit: the sporadic population at (64,8) needs **no** overcounting
correction, so whatever R284 measured is not operating on this quantity.

## 3b. Where the deviance lives — the band fits, the primes do not

| stratum | χ² all 65 | χ² without 7937 | df | 7937's share |
|---|---|---|---|---|
| (=0,≠0) | 24.2 | 19.0 | 64 | 22% |
| (≠0,=0) | 109.4 | 58.5 | 64 | **47%** |
| (≠0,≠0) | 273.0 | 96.9 | 64 | **64%** |
| **TOTAL** | **406.7** | **174.5** | 192 | **57%** |

**One prime supplies more than half of the total deviance.** And the aggregate fit is not
an artefact of that outlier cancelling a deficit: with 7937 removed the band still gives
**observed 4,097 vs predicted 4,234.0, ratio 0.968, z = −2.11** — a mild ~3% shortfall,
nothing like a multiplicity.

### The excess at 7937 is roughly uniform across strata — the new fact

| stratum | observed | predicted | factor |
|---|---|---|---|
| (=0,≠0) | 1 | 0.141 | **7.09×** |
| (≠0,=0) | 8 | 0.970 | **8.25×** |
| (≠0,≠0) | 15 | 1.098 | **13.66×** |
| **total** | **24** | **2.209** | **10.86×** |

Spread between the extreme factors: **1.93** — inside a factor of two. If the anomaly were
a property of one *species* the factors would differ wildly; they do not. **It is a
whole-prime multiplier acting on every species at once.** That is the sharpest
characterisation of the 7937 anomaly the program has, and it is new: R306 found it, R307
localised it to the prime rather than m, R308 showed the three primes share no
configuration, R310 showed they carry different species mixtures — and now the excess is
shown to be *species-blind*.

The same holds, weaker, at the other two: **14657 at 5.41×** and **15809 at 4.79×**.
**Exactly 3 primes of 65 exceed their parameter-free prediction by more than 3σ**, and they
are the same three.

---

## What this answers, and what it does not

**Answers.** The sporadic population at (64,8) *is*, to within its own Poisson noise and
with no fitted parameter, a stratified annealed count — sporadicity costs log p **per
accident, not per condition**, and the char-0 vanishing pattern is the whole of the
structure. That is a complete account of the population, and it says the population
contains **no mechanism beyond counting** except at three primes.

**Does not.** It says nothing about *why* those three primes carry a ~5–11× species-blind
multiplier. That is now the residue, and it is exactly the shape the brief called the most
important outcome: **not finiteness, not multiplicity, not the annealed count.** It is also
newly well-posed — a single number per prime, uniform across strata, measurable in ~10 s
per prime by the closed-form sectors.

## CITATION AUDIT OF THE BRIEF — **I LOOKED** (R298)

Six checkable citations. **Zero load-bearing errors** — fifth brief running with none.
R310's 832/26 at 14 primes, 11,648/182 at 41, 250,432/3,913 at 40 all re-derived and
correct; the crystalline-is-120-at-every-prime observation correctly identified as the k=0
prediction; R284's 3,182× correctly described as pair-to-value multiplicity (and shown not
to operate here); R309's registered successor question correctly characterised; the
occurrence-count formula `Σ(1 − e^{−λ})` correct.

**NO RULE IS MINTED.** The brief's two hard bindings — no fitting, and state power first —
both did work: the power statement is what makes the fit reportable, and no constant was
ever chosen.

## SPAN (R294)

**One n, one m, one w.** Everything is (64,8,w=2) over its complete band. Whether the
stratified model holds at other n, and whether the per-prime multiplier appears elsewhere,
is untested. At w > 2 there are 2^w strata and nothing here speaks to them.

## LEDGER / GATES / BIT-GAIN

**Counting law.** A model that reproduces an already-measured population supplies no
constraint, no bound and no computation on harith; it explains counts rather than bounding
them, and the thing it fails to explain is three primes at one cell. **BIT-GAIN 0.0000.
NO ROUTE MINTED.**

**Rendering-map law.** No rendering map invoked — every object is an integer, a subset of
Z/n, or an element of Z[ζ_n].

**Gate counts derived fresh** from `corpus/ledger.json`: counting law **407** applications /
**0** passes; rendering map **50** invocations / **0** maps. Ledger **808 → 810**
(+2 claims, 3 typed edges), lint **0 problem(s) / 810 claims**.

**Views**: `git diff --stat corpus/views/` checked against HEAD before commit; typed-link
counts rise, not fall. Regenerations left out of the commit as in R303/R306–R310.
