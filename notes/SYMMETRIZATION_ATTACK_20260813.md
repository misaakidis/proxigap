# THE SYMMETRIZATION LEMMA, ATTACKED — AND BROKEN: the skeleton is a seed, not a peak
**2026-08-14.** Attacked my own §4 formulation from `FROM_SCRATCH_GEOMETRY` — *"max
line-richness is attained, up to poly(n), on the subgroup skeleton"* — from three sides at the
window cell (`q=97, n=16, k=2, δ=11/16`; skeleton CA-max 17, random max 4). **The naive lemma is
false at this scale.** Simulated annealing seeded two coordinate-changes off the skeleton
champion reaches **CA-bad = 28 — 65% above the best monomial pencil** — and single-coordinate
perturbations of the champion *increase* its richness on average (19.12 vs 17): **the skeleton is
a saddle whose neighborhood is richer than itself.** Two of five pre-registrations refuted; what
survives is a weaker basin form, and a prize-relevant warning: every attack-side count in the
program's bank uses pure-monomial lines and therefore **undercounts the true line-max by at least
1.65× at `n = 16`**. Code `experiments/symmetrization_attack_20260813.py`, data
`notes/data_symmetrization_attack.txt`. HANDOFF untouched.

---

## 1. The three ceilings the lemma must live between

- **Engineering (dimension counting):** a transversal incidence costs `L − k = 3` linear
  conditions on `2n = 32` unknowns; generic cap **R ≤ 9**.
- **First moment over all `q^{2n}` lines:** crosses 1 at **R\* = 38** at the toy cell — dimension
  counting leaves *more* room (38) than the skeleton uses (17), which is what makes toy scale the
  adversarial regime for the lemma.
- **Prize scale (`ρ = 1/2, b = 255`):** the same first moment collapses to
  `R* ≈ 2/(1−ρ−δ−H₂(δ)/b)` — **the M/D ratio of `DIVISIBILITY_HALF` again** — running
  23 → 3456 across the strip and diverging exactly at the entropy ceiling 0.49608. Generic lines
  are `O(10³)`-capped against the `2^127` an attack needs: **117+ bits must come from structure.**
  So at prize scale the first moment argues *for* a structure lemma; the question is which one.

## 2. Engineering: where consistency-beyond-dimension-count actually lives

The kernel law holds exactly through the wall — 40/40 success for `R = 6..9`, mean kernel
dimension tracking `32 − 3R` (14.10, 11.20, 8.95, 7.45) — and the single surviving engineered
line at `R = 9` realizes **CA-bad = 16, matching the skeleton's 17 with no subgroup structure at
all.**

Past the wall, my registered "collapse at `R = 10`" is **refuted**: random supports succeed
**94%** of the time (1888/2000), and the reason is a mechanism I missed twice over. First, all
constraint rows live in `(𝒞^⊥)²` (dimension 28 < 32), so the kernel is ≥ 4 always. Second, the
extra dependencies come from **combinatorial support overlap** — random 5-subsets of 16 points
share 3-point duals often enough to create them — not from the multiplicative subgroup. Coset
supports do go *deeper* (best kernel 15–17 vs 10–11 for random), so P2's direction was right,
but the qualitative point is against the lemma: **consistency beyond dimension counting requires
overlapping supports, which generic configurations also have.** The skeleton is the extreme case
— the champion `(9,4)`'s own incidence system carries **54 constraints on 32 unknowns with kernel
5: 27 dependencies beyond generic** (P5 confirmed), a `~q^{−27}` miracle manufactured
deterministically — but it does not own the phenomenon.

## 3. The search: the skeleton max falls

Simulated annealing on CA-bad (1500 steps, coordinate moves), fingerprinting every champion by
ratio-monomiality score and DFT support:

| start | best CA | ratio score /16 | DFT sizes | reading |
|---|---|---|---|---|
| 8× random | 7–12 | 2–3 | dense | generic lines stall at the engineering scale |
| 4× skeleton + 2 perturbed coords | 17, **27, 27, 28** | 8–9 | dense | **beats the skeleton by 65%** |
| 3× engineered champions | 16–20 | 2–3 | dense | generic seeds harvest past their R |

And the rigidity panel inverts my P4: perturbing the `(9,4)` champion by **one** random
coordinate gives mean CA **19.12** (max 20) — *higher* than the unperturbed 17 — decaying only at
distance 3–4 (13.0, 11.6). **The skeleton champion is a saddle point of the richness landscape.**

**Verdict: the naive symmetrization lemma is false at this scale.** The maximum is not on the
skeleton; it is attained (at least) at *hybrid* lines — the 28-champion keeps the monomial ratio
`x^5` on 8 of 16 positions and is optimized noise on the rest, literally half-crystal,
half-glass — that local search finds immediately from skeleton-adjacent seeds, and never finds
from random seeds (max 12).

## 4. The mechanism, and what it threatens

Why perturbation *gains*: a skeleton line carries **coherent near-threshold mass**. Its
agreement patterns are coset-parallel, so many `γ`'s sit at agreement `L − 1` *wanting the same
(position, value) change*; one coordinate move lifts a whole family at once. A random line's
near-misses are incoherent (one per `(i,v)` at best), which is why random starts stall. The
harvest is a structure phenomenon — the skeleton's halo, not the skeleton.

**The prize stake.** Every attack-side count in this program (and in [KKH26]) evaluates
pure-monomial lines. At `n = 16` the true line-max is ≥ 1.65× that. The named open question this
round creates: **harvest scaling** — does the coherent-halo factor stay `O(1)` as `n` grows
(asymptotics unchanged, banked pin safe) or grow with `n` (every attack radius moves outward and
the banked ceiling `0.49608` is an underestimate of the attack's reach)? The KKH near-window
families (`(r+1)`-subsets missing the window by one) are numerous — `C(s,r+1) ≫ C(s,r)` — and
coset-coherent, exactly the fuel this mechanism burns. Nothing banked answers this.

## 5. What survives: the basin form

All the data is consistent with the weaker

> **SL-basin:** the maximal transversal-incidence count over all lines is attained within the
> **basin of the skeleton closure** — reachable from skeleton seeds by `o(n)` coordinate moves —
> and exceeds the pure-skeleton count by a bounded harvest factor.

Evidence for: random starts stall at 12 < 17 (richness still radiates from the skeleton); the
global champion 28 sits below the first-moment ceiling 38; at prize scale the first moment caps
generic lines at `O(10³)`. Evidence against: none yet — but the naive form also had none until
this round. The safety half of the prize, in this frame, now needs two statements instead of one:
skeleton counts (the program's banked pin) **plus a harvest bound**.

**Pre-registration scorecard.** P1 half-refuted (kernel law exact through `R = 9`; the collapse
at 10 wrong — row-space cap + overlap dependencies). P2 mixed (coset deeper, rates comparable at
`R = 12`). **P3 refuted — the round's result.** **P4 refuted — the saddle.** P5 confirmed (27
dependencies).

**Fences.** One cell, one scale (`q = 97, n = 16, k = 2`); annealing gives lower bounds only —
28 is a floor for the true max and 38 remains unproven in either direction; the fingerprints are
coarse (ratio score and DFT support do not test the full skeleton closure, e.g. DEEP
translates); the harvest-scaling question is open, not settled in either direction; the prize
implication is a risk flag on the banked attack-side counts, not a demonstrated move of the
ceiling. Nothing here advances the prize; the strip remains open — and the attack surface just
got wider than the program had assumed. HANDOFF untouched per instruction.
