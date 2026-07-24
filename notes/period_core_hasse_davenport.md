# The period core of S_NP: the PTE defect and the connected/disconnected split

Status: **JUDGED** (both probes run to completion in-range, adversarially reviewed).
Resolves the pending fork banked in CAMPAIGN_STATE §7 / HANDOFF: *is the
Jacobi-sum-fingerprinted S_NP residual an exact Hasse–Davenport vanishing
(→ w=2/k=3 joint half closes) or a genuine fluctuation (→ Lemma X)?*

**Verdict in one line: genuine fluctuation, but sharply localized — the
d⁴p³ signal and its sign live in a single CONNECTED quadric period, and the
counting seed (the k=3 PTE defect) is exactly nonzero. w=2 does NOT close by
an exact relation; the target is pinned to a period.** C1/Layer-2 [OPEN] unchanged.

Two independent probes, two independent angles (counting side, phase side),
same conclusion. Range only (p ≤ 4177); the k=2 identity is exact/range-free.

---

## 1. The counting side — the Prouhet–Tarry–Escott (PTE) defect
`experiments/period_core_pte.py`

The moment N_eq counts 3-multisets vs {q1,q2,1} in μ_s = the order-s subgroup
of F_p^× sharing power sums p1 AND p2:

    N_eq = #{ r1,r2,r3, q1,q2 ∈ μ_s : Σr = q1+q2+1  AND  Σr² = q1²+q2²+1 }.

- **DIAGONAL** (multisets equal): N_eq^diag = 6s² − 9s + 4  (derived, exact).
- **PTE defect** (off-diagonal): off = N_eq − (6s²−9s+4) = # pairs matching
  p1,p2 but NOT p3 = the genuine k=3 cohomological seed.

### The k=2 anchor is EXACT and clean — this is *why w=2 is special*
The k=2 analog N_eq2 = #{r1,r2,q1 : r1+r2 = q1+1, r1²+r2² = q1²+1} = 2s−1
**exactly**, off2 ≡ 0 on all 31 domains (machine-verified, integer).
Reason: by **Newton's identities two power sums determine a 2-multiset**, so the
k=2 count is *rigid* — the k=2 moment is exactly its diagonal, zero fluctuation
seed. This is the precise counting-side statement of the w=2 specialness banked
in CAMPAIGN_STATE (corpus R_2 = 2s²−s = the k=2 anchor).

### The k=3 defect is GENUINELY NONZERO — the fork resolves negative
At k=3, two power sums do NOT determine a 3-multiset, so a real defect appears:
off > 0 on 26 of 31 domains, scaling ~ d^{−4.5} p^{3.3} (messy exponents =
arithmetic, not a clean relation). So **the w=2/k=3 joint half does NOT close
via an exact Hasse–Davenport vanishing** — the residual is a genuine
fluctuation. This *independently confirms* the main-term note's
PARTIAL/RE-ENCODES finding (`notes/mainterm_snp.md`), now from a pure counting
angle with no phases involved.

### Adversarial check on the 5 zeros — REFUTED as a mechanism
off = 0 exactly on (13,3) s=4; (41,5),(73,9),(97,12) s=8; (193,12) s=16.
Tempting "s a 2-power ⟹ vanish" law: **refuted** — (193,12) s=16 → 0 but
(257,16) s=16 → 9. These are sporadic small-s / large-d coincidences (the
exceptional-family analog {1217,1249,2113,2273,2657}), not a mechanism. Not
banked as structure.

---

## 2. The phase side — the connected/disconnected split
`experiments/period_core_split.py` (measured p up to 4177, 26 domains on the
ρ≈1 critical band + fixed-p and fixed-d slices)

Split the engine S_NP = AGG − PAIRED into:
- **D_NP** = disconnected term (Gauss-monomial closed form:
  d⁵Σ|η_m|⁶ − Σ_{ordered J} n(J)∏c(j_i), c(j)=p or 1) — the "sum over separately
  averaged legs";
- **pQ_NP** = S_NP + D_NP = the CONNECTED quadric period (= p·integer).

Result (global fits log|y| = a log d + b log p + c):

    S_NP   : d^4.339 p^2.769   R²=0.9936   negative 26/26
    D_NP   : d^2.583 p^3.689   R²=0.9838   negative  2/26
    pQ_NP  : d^4.467 p^2.704   R²=0.9916   negative 26/26

**The d⁴p³ signal and the stable-negative sign live ENTIRELY in the CONNECTED
part pQ_NP.** The disconnected Gauss-monomial D_NP is:
- subleading in d (d^2.58 vs d^4.34 — a full d² below the connected part),
- small in magnitude (|D_NP|/d⁴p³ ≈ 0.02–0.5, mostly 0.1–0.3),
- and mostly the *wrong* sign (positive 24/26).

So the disconnected Gauss-monomial term is a **red herring** for C1 at w=2. The
object that carries C1 is a *connected quadric period*, exactly where the
crystalline↔Betti period comparison (Lawrence–Venkatesh; CAMPAIGN_STATE §6
principle 2, "it's a period problem") should act. This is the sharp,
quantitative form of that thesis.

### The sign upgrades to 26/26
The stable-negative sign of S_NP (banked earlier as 41/42) is **26/26** on this
extended critical set (through p=4177). A structural fact, not a small-p artifact
— it firms the arithmetic-Hodge-index reading (self-intersection ≤ 0;
`notes/geometry_of_c1_and_physics_verdict.md`) as the mechanism for the sign.

---

## 3. How the two sides fit — one period, two shadows
- **Support:** the k=3 PTE defect (§1) is the *set* of coincidences carrying the
  fluctuation — nonzero, ~d^{−4.5}p^{3.3}.
- **Weighted sum:** the connected period pQ_NP (§2) is the *phase-weighted sum*
  over that support — ~d^{4.3}p^{2.8}, sign-definite.
- The count being suppressed by d^{−4.5} while the phase-weighted sum grows like
  d^{+4.3} is the phase story made visible: the coincidences are few relative to
  the diagonal but their Gauss-sum phases *reinforce* (sign-definite, not
  cancelling), producing the large d⁴p³ connected period. This is the same
  "trace not dimension / phase cancellation" content as CAMPAIGN_STATE §6
  principle 1 — here the phases do NOT cancel, which is *why the worst case is a
  worst case*.

---

## 4. What this changes / does not change
- **Does NOT close w=2.** No exact relation kills S_NP; the fork resolves to the
  fluctuation side. Lemma X (the κ/d-uniform sheaf-side large sieve) is still the
  one open object; the moment/tensor route stays THEOREM-DEAD (C=4 two-sided).
- **Sharpens the target to a single connected quadric period pQ_NP** whose
  archimedean size |U|_∞ is the C1 residue — the period-comparison attack now has
  a concrete, isolated object (not the full S_NP, not the disconnected leg).
- **Firms two banked facts:** (i) k=2 rigidity is *exact* (PTE≡0, Newton) — the
  cleanest "why w=2 special"; (ii) the negative sign is *structural* (26/26).
- **Live next target** (unchanged priority): the crystalline↔Betti comparison /
  Gross–Koblitz archimedean-size estimate for pQ_NP's period, and whether the
  sign-definiteness of pQ_NP is forced by a Hodge-index positivity — the one
  place a genuinely new (non-analytic) lever could still enter.

C1 [OPEN]. In-range evidence only (p ≤ 4177); the k=2 PTE identity (off2≡0) and
the diagonal 6s²−9s+4 are exact and range-free.

---

## 5. Anisotropy of the connected period — the cancellation lives in the p-direction
`experiments/period_core_thermal_split.py` (2026-07-24; direction-resolved fit
of the §2 data)

The connected period `pQ_NP` is strongly **anisotropic** in its two size
parameters — d (combinatorial/degree) and p (arithmetic/Frobenius). Three
concordant fits:

    global (critical band, mixed):   pQ_NP ~ d^4.47 p^2.70   R²=0.99
    FIXED p=577, vary d (pure d):    pQ_NP ~ d^4.42          R²=0.93
    FIXED d=24, vary p (pure p):     pQ_NP ~        p^2.71   R²=0.95

(the slices cross ρ=s/√p so their exponents are effective, not asymptotic; but
all three agree on the qualitative split.)

Compare the two black-hole (§9 of `holographic_past_threshold.md`) predictions
from rough term-counts — fully THERMAL (√#terms) ~ d^2.5 p^3.5, fully ALIGNED
(#terms) ~ d^5 p^4:

- **d-direction is ALIGNED/COHERENT** (exponent ~4.4, near the maximal 5). This
  is the combinatorial "area"/microstate count — the forced main term / diagonal
  (Swan-side). No cancellation here, and none expected: the count is forced.
- **p-direction CARRIES THE CANCELLATION** (exponent ~2.7, *below* even the
  thermal 3.5). The Frobenius/spectral direction — exactly where C1 lives (the
  sup over primes of a Frobenius trace) — shows genuine phase cancellation.

### 5a. Remnant test at w=2 — the connected period does NOT flag the exceptional family
`experiments/remnant_exceptional_test.py`

Direct test of the §9 black-hole conjecture "exceptional primes = remnants
(super-thermal connected period)". All five classified exceptional primes are
≡1 mod 32, so the natural n=32 domain is d=32. Computed |pQ_NP|/(d⁴p³) at
{1217,1249,2113,2273,2657} vs 10 non-exceptional controls ≡1 mod 32 spanning the
same s-range. Result — **NULL**:

    exceptional |pQ|/d⁴p³ mean 6.13 (sd 1.81)   vs control 6.73 (sd 2.71)
    z-scores of the five: {+0.82, −1.02, −0.76, +0.21, −0.36}   (all within ±1σ)

The exceptional set is statistically indistinguishable from control (mean ratio
0.91 — if anything slightly *lower*). **The w=2 connected period does not flag
the exceptional family.** Two readings, both live: (i) the family is genuinely a
**w=4** phenomenon invisible at w=2 (vindicates the weight-crossing caveat added
to holographic §9.4) — settled only by the matching-weight w=4 test; or (ii) the
remnant picture is decoration. Do NOT claim remnant=exceptional; at w=2 it is
FALSE, and w=4 is untested (the heavy PC job `remnant_w4_pc.py`).

### 5b. Remnant test at w=4 (matching weight) — SUPPORTED, with two framing corrections
`experiments/remnant_w4_pc.py` (ran locally, N_bf=10,518,296, ~10s/prime)

The w=2 test was null (§5a); the matching-weight w=4 test (block-free power-sum
collision moment R4(p) = #ordered pairs of block-free 8-subsets of Z/32 with equal
E_1..E_4 mod p) gives a clean BINARY separation:

    EXCEPTIONAL:  1217→R4=64  1249→R4=1216  2113→R4=64  2273→R4=64   2657→R4=0
    CONTROL (13 primes ≡1 mod 32):  ALL R4=0

**4/5 exceptional primes have R4>0; 0/13 controls do.** So the exceptional family
= the primes where the w=4 block-free collision set is NON-EMPTY; generically it is
empty. Layer-1 (rarity) and Layer-2 (coherence) ARE linked at the matching weight.

**Correction 1 — the null is EMPTY, not thermal.** Every control has R4=0 despite
Poisson "thermal" baselines of 1–63. The w=4 power sums over block-free subsets are
**collision-AVOIDING (anti-thermal)**, not thermal. The script's "super-thermal
z-score" framing reads the wrong null; the true signal is R4>0 vs R4=0 (binary),
which is *cleaner and stronger* than the z-scores. The generic count is exactly
zero, so the black-hole "thermal spectrum" baseline (holographic §9.1) is the wrong
model for THIS observable — the right statement is "the fluctuation set is empty
except on the classified exceptional family," which is precisely the C1 structure.

**Correction 2 — no coherent orbit.** maxfibre=2 for every exceptional prime (pairs
only), maxfibre=1 for controls. The remnant is "many independent forced PAIRS," not
one coherent super-orbit. The black-hole coherent-condensate reading (a large fibre)
is NOT supported; the collision *existence* is what carries the signal. 1249 is a
dramatic arithmetic outlier (608 pairs vs ~32 for the others) — unexplained.

**2657** (R4=0) is consistent: it was never in the m=8 validation set
(`f2_exceptional_check.py` validated only {1217,1249,2113,2273}), so it is classified
via a different config (m≠8); its m=8 R4=0 is expected, not a miss.

**Honest discount.** The exceptional family was *defined* via w=4 block-free
collisions, so R4>0 at them partly re-expresses the definition — this is a strong
CONSISTENCY confirmation (Layer-1 solid, exceptional set well-defined by an
empty/non-empty collision dichotomy), not an independent discovery. It does NOT bound
the strength; the worst-case list bound is still Targets A/B (`COMPLETION_PLAN_C1.md`).

**Consequence for Lemma X.** C1 is a statement in the p/Frobenius direction; the
empirics say the needed cancellation is *already present* there (p^2.7 ≪ the
aligned p^4). So Lemma X is **not** about discovering new cancellation — it is
about proving the p-direction cancellation is **uniform**, i.e. holds at the
single worst prime, not merely on average / on the measured sample. This is the
same "annealed cancellation is visible, quenched uniformity is the gap" content
as the whole campaign, now localized to one direction of one connected period.
(Caveat: the absolute thermal/aligned predictions are rough term-counts; the
robust, fit-independent fact is p-exponent ≈2.7 ≪ d-exponent ≈4.4.)
