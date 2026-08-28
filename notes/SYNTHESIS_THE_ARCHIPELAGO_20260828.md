# SYNTHESIS — THE ARCHIPELAGO (R646–R652): the mechanism tested across records; the kill polytope and its frontier; the moduli of rigidity and its two islands; the two bottoms and the fold-is-ANF identification

**2026-08-28. Consolidation of the multi-record and moduli-geometry arc**, following
`SYNTHESIS_THE_TWO_ARITHMETICS_20260828.md` (R638–R645). Round notes
`PRIZE_PROOF_ROUND646..652`, scripts `experiments/r646..r652_*`. **R586–R652 remain
unbanked as B-items**; banking on instruction only.

---

## I. The state in one paragraph

The R643 mechanism passed its out-of-sample tests and got refined where it broke: j = 5
replicates j = 3 verbatim (same invariance law, norm `w·σ₅(w)`, birth chain; SAFETY(5)
exhaustive at `h ≤ 32`); j = 7 changes regime exactly as its Proth exponent predicts
(`v₂(7²−1) = 4`: the invariance shortcut breaks at its second involution level, and the
kill needs a THIRD digit block — one family of 3,328, all dead at mod 8); j = 9 = 3²
breaks the naive depth law (a fourth block needed — 78 members to mod 16, none exact) and
resolves it: the pure-2 cost was the shadow of a cheap **mixed vertex** — mod 12 kills its
whole deep family. This birthed the **kill polytope** `K_j` (budgets `(a₂; a₃, a₅, …)`
sufficient to kill), with measured vertices at every probed record, the pure odd-prime
faces individually sufficient at `h = 32` (mod 3 kills all of j = 3; mod 5 all of j = 5),
and lift-invariance proved by ONE integral transport law. Stepping outside the prize ring,
the **moduli of rigidity** `(G, τ)` (group shape × antipode) was measured at order 32:
split antipodes always fail; the deep chain fails in the middle and is rigid at its TWO
ends — the prize corner (`1×ℤ[ζ₃₂]`, sparse) and the **Gaussian corner**
(`8×ℤ[i]`, dense, the ℤ₄/Kerdock world) — an **archipelago, disconnected and non-convex**.
The bottom dimension then delivered mechanisms: every model's condition is ONE Newton
cubic; on `μ₄` the state space is four integers; the flat corner's counterexamples are
exactly **plateaued functions** (amplitude `√(3n−2)`); and the Gaussian island's rigidity
is reduced to a finite check (`n ≤ 36`, parities killed) at every dimension.

## II. The ledger of the arc

| result | round |
|---|---|
| j = 5 test: invariance law + norm + birth chain verbatim; census 0/132/17,688; **SAFETY(5) exhaustive at h ≤ 32** | R646 |
| j = 7: invariance shortcut BREAKS at the 2nd involution level (criterion `1+g^{j−1} ≡` monomial mod Ann); census 280,040; **THIRD digit block** (3,328 → mod 8); tower depth = the record's Wieferich datum | R647 |
| j = 9 = 3²: **FOURTH block** (8,896 → 78 → mod 16, exact evaluation, no zeros); naive depth law refuted; `σ₉` trivial at 8, odd-cherry flip at 16 | R648 |
| **THE KILL POLYTOPE**: mixed vertex `(1;1)` kills j = 9's whole deep family (mod 12); pure mod-3 face kills the complete j = 3 census; dimensional architecture (depth ≡ word-degree; tree = transport; record opens a p-axis per prime ≤ j); **one-bit ascension law**: integral transport moves every face at once — `K_j` lift-invariant | R649 |
| **THE FLAT CORNER**: Boolean/ANF degeneration (`σ_j = id`; the ×j arithmetic IS the carries); **rigidity fails flat** — exact zeros at `n = 2j`; ANF dictionary; pure mod-5 face kills all of j = 5; **the (G, τ) refinement** (owned): split antipodes fail for every shape | R650 |
| **THE ARCHIPELAGO**: the order-32 (G, τ) table — prize corner rigid (reproduces B166), deep middles fail (`2×ζ₁₆`, `4×ζ₈`, mixed), **second rigid island at the Gaussian corner** `8×ℤ[i]` (double-witnessed); rigidity disconnected, not convex | R651 |
| **THE BOTTOM CUBIC**: one surface `6e₃ = p₁³−3p₁p₂+2p₃` for all models; `μ₄`-collapse to `(p,q,r,n)`; flat zeros = **plateaued patterns**; Gaussian rigidity → finite check (`n ≤ 36`; parity kills [P]; mini-model exhaustive) | R652 |

## III. The two bottoms, and THE FOLD IS THE ANF

The arc's conceptual close: "the bottom" has two orthogonal components, one per arithmetic.

- **Space axis (×2): the Boolean ring + ANF.** Mod 2, one parity split
  `f = sq(α) + x·sq(β)` IS one positive-Davio (Reed–Muller) decomposition step; the
  fully iterated fold is the fast Möbius/ANF butterfly; the w-digits ARE the ANF
  coefficients of the indicator as a function of the index bits (Lucas = zeta transform).
  The Zhegalkin monomial basis is shared by every model; the carries are what the ANF
  world forgets.
- **Equation axis (×j): the Newton cubic** — the universal surface every model must avoid;
  on `μ₄` it collapses to four moments.
- **The full bottom = the cubic pulled back along the ANF transform.** Mod 2 the fold is
  pure ANF; the kill begins exactly where ANF ends (the first carry — the second Witt
  digit). The archipelago's discriminator question is: which reachable ANF-coordinatized
  loci avoid the cubic — solved at the flat corner (plateaued classification), reduced at
  the Gaussian corner (finite check), open in the middles.

## IV. Safety scoreboard

Exhaustive over the full `2^32` space for **four records**: j = 3 (656 collisions, 1
block), j = 5 (17,688, 1), j = 7 (280,040, 2), j = 9 (80,516, 3) — ≈ 379,000 collisions,
zero survivors, zero exact zeros; towers verified to `h = 128` (R642/R644); the kill
polytope's measured faces all sufficient. The tower depth is governed by the record's
2-adic data (`v₂(j²−1)`, factorization) — with the polytope view replacing the scalar
depth law.

## V. Corrections ledger of the arc (all owned in-round)

`ord(7 mod 2^k)` misstated in R646 §5.1 (corrected before the j = 7 run; the corrected
schedule predicted the regime change); the naive depth law refuted at j = 9 (replaced by
the polytope); the phase-boundary sweep's models mislabeled — split-τ formal-sign rings,
not prize rings — caught because "ℤ/16 exact zeros" would contradict B166 (the aliasing
`−x² = x^{10}`; R650 amendment); a missing `m[0]` row term in the frontier walker
(machine-caught by the solvability assert). **The B166-contradiction catch is the arc's
methodological lesson: keep a proved theorem in the loop as a tripwire.**

## VI. Cross-validation

The (G,τ) harness reproduces B166 exactly (40/40/0 on the prize row); the flat corner
measured by two independent implementations (κ = 4 direct; the moduli harness) and its
zeros classified by a third route (plateaued spectra, Parseval-tight); the Gaussian island
double-witnessed (exhaustive harness + independent `ℤ[i]`-character search, 906,752
pairs); the frontier probes consistent with the R648 per-block counts; the banked 3-only
law retrodicted as the "primes ≤ j" instance at j = 3.

## VII. The roadmap, in order

1. **Finish the Gaussian finite check** (`n ≤ 36`, even parities, branch-tied `r`) — the
   second island as a theorem for all m; order-64 census as confirmation.
2. **Decompile the failing middles in bottom coordinates** (their `ζ₈/ζ₁₆`-components'
   longer moment periods = the extra freedom; which branch their zeros use) — the
   archipelago's interior law.
3. **The sparse island restated as avoidance** — reconnecting this arc to the main
   safety program: the fixed-origin theorem, base constants as Fermat quotients, the
   mod-3/B172 execution (unchanged from THE TWO ARITHMETICS roadmap).
4. Per-prime side unchanged (quarantined).
5. Housekeeping: **bank R586–R652 as B-items when instructed**.

**The prize is not proved.** The main line is unchanged — the archipelago arc's return to
it: the prize corner is one of exactly two known rigid models, its mechanism (births at
degeneracies, transported Fermat-quotient kills) is the sparse island's avoidance proof in
waiting, and the bottom cubic is the single object every remaining argument must circle.
