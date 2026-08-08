# R306 — THE m-DEPENDENCE: the outlier SURVIVES, the number quoted for it does not, and the ghost framing is closed

Brief: `notes/BRIEF_R306_m_dependence_and_ghost.md`, committed **before** the round at bdaf7ec
(seventh brief under R298's remedy, and the first written after reading `THE_RESIDUE.md` §5).
Verification: `experiments/r306_m_dependence_and_ghost.py`, transcript `..._out.txt`
(exit 0, **24 checks, zero inconsistent**). Pure stdlib. Wolfram MCP **unauthorized this
session**; nothing here needed it. Order is the brief's: half two's kill first.
Every carried quantity re-derived (R289): C(64,6), the null, the 161×, N_sp, the band.

---

## THE TWO VERDICTS

> **HALF TWO — CLOSED, and not by the pre-registered kill.** ψ^k does **not** factor through
> the fold the way λ does — the odd Adams operations are fold-equivariant **with sign −1**,
> exactly the negating symmetry the λ programme could not find. The framing dies instead at
> **Newton**: the ghost map is **injective** over F_p whenever p > m, and p ≈ n² ≫ m always.
> **A sporadic is a TRUNCATION failure (w < m), not a characteristic-p failure.**
>
> **HALF ONE — the outlier SURVIVES multiple comparisons, and the "161×" must be retired.**
> N_sp(64,6,7937) = 3 re-derived by two independent routes. Poisson tail **1.06e−6**;
> Bonferroni over the **whole** eligible band (65 primes) = **6.9e−5**, with 728× head-room.
> But sweeping the band — never done before — finds **two outliers with LARGER ratios than
> 161×**, both with N_sp = 1 and both entirely unremarkable. **The ratio statistic is an
> artifact of a shrinking null.** And the banked prime-class explanation is **refuted**.

---

## HALF TWO — the ghost / Adams framing

### A1. The pre-registered kill MISSES, and it misses cleanly

§5 expels the λ programme because *"λ(−1) = (−1)^{n/2} = +1 for v ≥ 2, so λ is trivial on the
fold fibre … the fold is quotiented away before the machinery starts."* The Adams operation ψ^k
sends {x_i} to {x_i^k}, ghost component `p_k = Σx_i^k`, and under the fold `x ↦ −x`:

    p_k(fold S) = (−1)^k · p_k(S)          — verified exactly in Z[ζ₆₄], k = 1..8

So **odd k is fold-ANTI-invariant, even k is fold-invariant.** λ is trivial on the fold fibre;
**ψ^k is not.** The odd Adams operations carry precisely the sign −1 that the λ programme's own
recorded wall says it could not find (*"the involution carries sign +1, no negation"*).
**The ghost framing is NOT the λ programme in new clothes.** I report this against both the
brief's expectation and my own.

### A2. But the surviving structure is already in the ledger

At w = 2 the parity is the whole of it: ψ¹ → p₁ fold-anti-invariant, so a function of the
antipodal **difference**; ψ² → p₂ fold-invariant, so a function of the antipodal **sum**. That
is verbatim the banked owning THM (`…DIMENSIONS.SIXTEEN.AND.EIGHT`), which states p₁ depends
only on c and p₂ only on b. Re-verified here. **R303's pattern exactly: a renaming that is
exact, reproduces at every cell, and carries zero information.** What the Adams reading adds is
the general-k statement — and at w = 2 there is no general k, only k = 1 and k = 2.

### A3. THE DECISIVE KILL — Newton, and why p > m ends it

The brief's identification (*"a sporadic is precisely a failure of ghost-map injectivity at
characteristic p"*) is **true in general and inapplicable here.** Newton's identities

    m · e_m = Σ_{i=1..m} (−1)^{i−1} e_{m−i} p_i

determine (e_1..e_m) from (p_1..p_m) provided 1..m are invertible, i.e. **provided p > m** —
verified directly over F_p at p = 7937, 1153, 65537 with m = 6. In our regime p ≥ n² while
m ∈ {4,6,8}. **There is no ghost-map failure at all.**

> **A sporadic is not a characteristic-p failure of the ghost map. It is a truncation.** We
> observe p₁..p_w with w = 2 against m = 6 or 8 unknowns; Newton returns e₁, e₂ and stops. The
> *same* truncation fails over Q — two power sums never determine six roots in any
> characteristic. What char p contributes is only that the residual variety acquires extra
> F_p-points, which is the banked open **(R7)** in the vocabulary it already has.

### A4. Dwork, priced — and the place-2 hope inverted

Dwork's congruences relate ghost components at indices differing by a factor p; the smallest
index they ever relate to index 1 is **p itself**, which exceeds w = 2 by 3968× at the outlier
cell, 576× at (32,8), 96× at (16,6). **Vacuous on the window, provably.**

And the brief's central hope inverts: it wants place 2 to act on the **syndrome** side since
n = 2^v. It cannot — **the syndrome ring is F_p with p odd, where 2 is a unit**, and the ghost
map is an isomorphism wherever the relevant prime is invertible. **The asymmetry the brief
found suggestive is the reason it fails.** Place 2 lives on the domain μ_{2^v}, which is exactly
where every banked place-2 result already is.

**EIGHTEENTH EXCLUDED CLASS, with its structural reason** — *GHOST / WITT / ADAMS: the ghost
map is injective over F_p for p > m by Newton, so a sporadic is a truncation failure (w < m)
and not a characteristic-p failure; Dwork's congruences first bind at index p > w; and the
syndrome side carries no place-2 structure because 2 is invertible there.*

---

## HALF ONE — the p = 7937 outlier

### B1. Re-derived, by two independent routes

`C(64,6) = 74,974,368`; null for sets `C(n,m)/p² = 1.1901`; null for orbits
`C(n,m)/(n p²) = 0.018596`. Meet-in-the-middle gives **raw = 192 = 3 × 64**, so **N_sp = 3**,
ratio **161.3×** — all re-derived. Independent second route (direct enumeration over 6-subsets
containing 0, no meet-in-the-middle): **18 such sets**, and `18 × 64 = 3 × 64 × 6` ✓.
Λ₀ = 0 at m = 6, so every solution is sporadic.

### B2. The multiple-comparisons correction — **it survives**

Per-prime exact Poisson tail on the **orbit** count (orbits, not sets — R285e/R287's sampling
unit): `P(X ≥ 3 | μ = 0.018596) = 1.057e−6`. The **whole eligible band** `p ≡ 1 mod 64` in
`[64, 4n² = 16384]` is **65 primes** — swept here for the first time.

| correction | value |
|---|---|
| Bonferroni over 65 | **6.87e−5** |
| Šidák over 65 | 6.87e−5 |
| primes needed to erase significance at 0.05 | **47,306** |
| head-room over the actual band | **728×** |

**The outlier survives, and robustly — the band-choice degree of freedom cannot erase it.**

### B2a. But the "161×" is not a measure of anomaly, and the sweep proves it

| p | N_sp | null | **ratio** | Poisson tail |
|---|---|---|---|---|
| **15809** | 1 | 0.00469 | **213.3×** | 4.68e−3 |
| **14657** | 1 | 0.00545 | **183.4×** | 5.44e−3 |
| 7937 | 3 | 0.01860 | 161.3× | **1.06e−6** |

**Two primes the audit never tested beat its headline ratio**, and both are the most ordinary
event possible. `ratio = N_sp/μ` with `μ ∝ p^{-2}`, so at large p *any* nonzero N_sp yields a
huge ratio. **The 161× figure must not be quoted as a measure of anomaly.** The statistic that
does the work is the Poisson tail, where the separation is total (1.06e−6 against ~5e−3).
**The finding survives; the number the corpus quotes for it does not.**

### B2b. Are the three orbits three events? — tested, and it went against me

In R303 the sampling-unit rule deflated an apparent effect. Here I tested whether the unit group
`x ↦ ux` preserves the solution set: **only u = 1 does.** `uS` solves the conditions with respect
to the root `ω^u`, not `ω`, so the unit group *moves* the solution set rather than preserving it.
**The μ₆₄-orbit is the correct unit, the three orbits are three independent events, and no
deflation is available.** Recorded because it is the opposite of what I expected.

### B3. What makes 7937 special — **the banked explanation is REFUTED**

`7937 − 1 = 2⁸ · 31`, so `v₂(p−1) = 8 > 6 = log₂ n`. `targetE_core_extended.md` records exactly
this as why 7937 is the argmax at s = 64 and 65537 at s = 128 — and 7937 recurs as the hot prime
in `THE_LARGE_VALUES_REFORMULATION`, `pi_primes_circles_cones`, `gauge_invariant_sparsity_proxy`.
It is the obvious merge. **It is wrong:**

- the band's **largest** `v₂(p−1)` is **12 at p = 12289**, where **N_sp = 0**;
- nine large-p primes have `v₂(p−1) ≥ 8` and **N_sp = 0** (7681, 9473, 10753, 11777, 12289,
  13313, 14081, 14593, 15361);
- both **new** outliers (14657, 15809) have `v₂(p−1) = 6`, the **minimum** possible for p ≡ 1 mod 64.

**High v₂(p−1) is neither necessary nor sufficient.** targetE's mechanism is about a different
quantity and does not transfer. **I looked for a prime class and did not find one**; per R269 I
record the absence rather than promoting the nearest banked-sounding candidate.

---

## TASK #79 — discharged, priced, not promoted

The object uniform in m is `Σ_m N_m(0,0) T^m = (1/p²) Σ_{s,t} Π_{j<n} (1 + T e_p(s ζ^j + t ζ^{2j}))`
— **all m from one product**, which is why monotonicity in w buys nothing on m. Implemented
exactly by convolution in the group algebra of F_p × F_p (integer arithmetic, no floating point)
and checked against exhaustive brute force at (16,97), (16,193), (32,193), (32,257) — **every
coefficient m = 0..6 matches.** #79 is discharged after standing pending since early in the
program.

**Priced honestly, and this is why it does not become a route**: the convolution carries a table
indexed by (s₁,s₂) ∈ F_p², costing `O(n · min(C(n,m), p²))`; at the outlier cell that is
`p² = 6.3e7` entries against `2.3e6` meet-in-the-middle states. **It is 27× more expensive than
the count it verifies, and it supplies no bound.** A verification instrument at small cells, not
an instrument at prize scale.

---

## BKK / MIXED VOLUMES — ONE PARAGRAPH, AS INSTRUCTED

**The brief's pre-assessment is CONFIRMED: vacuous, and for the brief's own reason.** The system
is `Σ x_i = Σ x_i² = 0` together with `x_i^n = 1`, and the BKK bound is the mixed volume of the
Newton polytopes. Adjoining `x_i^n = 1` makes each polytope the segment `[0, n]` in its own
coordinate, so the mixed volume is `n^m` — *exactly* Bézout, with no saving from sparsity,
because the sparse structure lives in the *low-degree* equations while the degree is carried
entirely by the torsion equations. BKK is sharp only for *generic* coefficients on a fixed
support, and `x_i^n − 1` is maximally non-generic. Worse, BKK counts solutions in `(C*)^m`, i.e.
in characteristic zero, where the count we need is `N_sp` over F_p — the wrong field. It does
avoid the "bound a max by first bounding a sum" defect that §5 attributes to the excluded
classes, so it is genuinely a different mechanism class; but it is not on the table, and the
reason is not the aggregation defect, it is that its bound is Bézout and its field is wrong.

---

## CITATION AUDIT OF THE BRIEF — **I LOOKED** (R298)

Eight checkable citations. **Zero load-bearing errors** — the first brief in my run with none.

**Correct (eight).** §5's λ/signed-rung expulsion quoted verbatim and correctly; §6's 7937
sentence quoted verbatim; `N_sp = 3` at `p = 7937 ≈ 1.94 n²` at 161× (all re-derived exact); the
null `n³/24p²` at m = 4 (= C(n,4)/(n p²), confirmed); the refutation of `N_sp ≤ 2` as an n ≤ 32
artefact and the outlier's status as the *corrected* finding; the ghost map's injectivity for
torsion-free A and failure with p-torsion (true as stated); Dwork's congruences as statements
about the full ghost vector; task #79's description. The brief's own **pre-assessment of BKK as
vacuous** is also correct, and confirmed above.

**One framing correction, not a citation error.** The brief says the outlier is *"the first sign
of genuine arithmetic (non-density) structure in N_sp at large p, absent at m = 4"* — quoting
§6. The **survival** of that claim is confirmed here, but the **m-dependence** half is not tested
by this round: I swept the band at m = 6 only, so "absent at m = 4" remains carried, not
re-derived. Recorded as an open edge rather than assumed.

**NO RULE IS MINTED.** Everything used here is covered by rules the corpus owns (R285e/R287
sampling unit, R289 re-derivation, R269 absence discipline, R294 span).

---

## SPAN (R294) AND WHAT IS NOT SETTLED

The sweep is **one n (64), one m (6), one w (2)**, over the complete prime band to 4n². That is
a complete band at one cell — far better than the two primes the audit had, and still **not a
span in n or m**. The claim that this structure is *absent at m = 4* is untested here, and it is
the claim that carries the whole "m-dependence" reading. **The honest position: there is a real,
multiplicity-corrected anomaly at one prime at one cell, with no known prime class explaining it
and no evidence yet that it is about m at all.**

---

## LEDGER / GATES / BIT-GAIN

**Counting law.** A surviving anomaly at one prime at one cell supplies no constraint, no bound
and no computation on harith; the ghost closure removes a candidate rather than adding a bound;
#79 is a verifier that is more expensive than the thing it verifies. Nothing changes N_sp's
bound, TARGET.N8, Λ_max or V. **BIT-GAIN 0.0000. NO ROUTE MINTED.**

**Rendering-map law.** No rendering map invoked — every object is an integer, a subset of Z/n,
an element of F_p, or a coefficient vector in Z[ζ₆₄].

**Gate counts derived fresh** from `corpus/ledger.json`: counting law **399** applications /
**0** passes; rendering map **50** invocations / **0** maps. Ledger **799 → 801** (+2 claims,
3 typed edges; other lanes landed 2 while this round ran), lint **0 problem(s) / 801 claims**.

**Views**: `git diff --stat corpus/views/` checked against HEAD before commit; the R298-era
stale-`build` corruption did not recur (typed-link counts rise, not fall). Regenerations left
out of the commit as in R303; the ledger was queried directly for all typed-link structure.
