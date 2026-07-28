# ROUTES — end-to-end paths to actually solving the prize

Written 2026-07-28, same session and method as `GENERICITY.md` (specialized
scanning and reasoning subagents; orchestrator-verified arithmetic). Standing
mode from here on: **think in Lean** — every route below names its next
statement as a Lean target, and a claim is not "open" until its statement
typechecks against the repo's definitions.

"Solving" means, per [ABF26]: for each rate ρ ∈ {1/2, ¼, ⅛, 1/16}, a value
δ*_C with BOTH a proof that the budget holds at δ*_C AND a proof that it fails
for every δ > δ*_C — for both grand challenges. Everything below assumes the
session's established board: list challenge ≡ equivariant genericity with the
target pinned at grid 520192; MCA reachable only through LineKernel-shaped
bridges; metric arguments capped at Johnson; the descent functor available.

## R1 — The 2-adic induction (the structural bet; fuses both challenges)

The descent embeds level v into level v+1; run it BACKWARDS as an induction.
Every codeword at level v+1 splits as P(x) = P_even(x²) + x·P_odd(x²) with
both halves degree < k/2 on μ_{2^v} — the FRI fold itself. A list element at
level v+1 therefore projects to a PAIR of level-v words, and a recursion

    Λ_max(v+1, δ) ≤ F(Λ_max(v, δ′), coupling(v))

would prove genericity by induction on the 2-adic tower, with the base case
checkable at small v. The coupling term is precisely a correlated-agreement
statement — the inductive step for the list challenge IS an MCA-type lemma at
the previous level. This is the prize's own protocol structure (FRI folds,
soundness = MCA + list) reused as proof structure, and it is the only route on
the board that needs both challenges and pays both back.
PRECEDENT, AND ITS WARNING (`fold_descent.md`, notes track, 2026-07-19): the
fold-descent has been walked for the *syndrome-fiber* object Λ_max(E_2) —
decomposition exact and verified, product bound Λ_max ≤ Λ_prof·Λ_sign proved,
and MEASURED EXPONENTIALLY LOOSE (factor ≈ 2^s/p² at the measured sizes), with
the closing lemma (a correlation of the two level-below problems) unproved.
Same axis, different object: that track descends the w=2 syndrome fiber, not
the radius-δ list. The measured looseness is the route's central warning: the
naive product recursion does NOT close, and all of the content is in the
correlation/coupling term — which for the radius-δ object is exactly where
correlated agreement (MCA) enters. This is not walked for Λ(C, δ, f).
Milestone 1: state the projection exactly — what does δ-closeness of f to C
at level v+1 give for (f_even, f_odd) at level v? (This is [ABF26]'s folding
lemma; the repo has it only protocol-side.) Milestone 2: a one-level exact
computation at v = 3→4 over a small field, measuring the coupling term for
the LIST object, side by side with fold_descent.md's fiber measurement.
Falsifier: if the list-object coupling term is as large as the trivial bound
at one level, the recursion never closes and the route dies the same death
the fiber-object product bound did.

## R2 — Equivariant genericity by rungs (list challenge, upper half)

The ST20 ladder decomposes the window into ~127 rung statements; each rung is
a higher-order-MDS-type property of μ_n. The known genericity technology (BGM:
generic Schubert transversality; Mukhin–Tarasov–Varchenko prove transversality
via the Gaudin/Bethe ansatz for REAL points) does not cover roots of unity —
but μ_n is not an arbitrary complex configuration either: it is the maximally
ℤ/n-symmetric one, and the Gaudin model at a cyclically symmetric point is a
studied object. The concrete question nobody has posed: does the MTV
simplicity-of-spectrum argument survive at the cyclotomic point, at least for
the L = 2 rung? A rung-2 statement is elementary to state: no 3 codewords of
RS[F, μ_n, k] pairwise agreeing on ≥ (1 − st20Radius(2))·n points around one
received word. The descent transports any rung FAILURE up the tower within
one field, so structural searches at small rungs over the prize field are
decisive in the negative direction; and Ladder.card_le_of_isRung already
proves rungs can only hold at large fields — which the prize field is.
Milestone: rung L = 2 for μ_{2^v}, small v, |F| ~ 2^256, decided structurally
(not brute-force — the field is too big; the search is over agreement
patterns, which the descent + Coset symmetry cut down).

## R3 — LineKernel for μ_n (MCA challenge, the only live route)

ε_mca ≤ (N̄·⌊n/(t+1)⌋ + n·L̄)/|F| needs N̄, L̄ bounds per line — 20 bits
inside the list budget. Two attacks: (a) reverse-engineer [GG25] Thm 5.15's
proof for random domains and name the one property of the domain it consumes;
then either μ_n has it, or the character/Vanishing arithmetic substitutes, or
the obstruction is precise and new. (b) The persistent class lives on Z(f₂),
a fixed-locus-type object: feed the defect geometry (the session's corrected
picture) into the persistent-class bound. Note the cluster class is
pair-agreement territory (κ = k − 1, exact), so the cluster half may be
provable today; the persistent half is where the structure sits.
Milestone: the cluster-class bound N̄ ≤ poly(n) unconditionally, from
κ = k−1 + the challenge-cap counting already in MCA.lean.

## R4 — The |Λ|/|F| bridge (collapse MCA into the list challenge)

The unique budget-admissible bridge shape. If ε_mca(C,δ) ≤ |Λ(C,δ)|/|F| holds
for RS on smooth domains, Lemma 6.8's two terms collapse and the prize is ONE
challenge at a factor-2 cost. Attack shape: every bad challenge γ on a line
is bad for a reason — either a codeword δ-close to f₁ + γf₂ with no common
witness (a list element of the line word), or nothing close (excluded by
definition of bad at radius δ). If distinct bad γ yield distinct elements of
Λ(C^{≡2}, δ)-type objects, injectivity gives the bridge. The repo's
card_agreeChallenges_le_one (one bad γ per witness set) is the germ; the
missing step is indexing bad challenges by codewords instead of witness sets.
Falsifier: [BGKS20]'s full-domain counterexample must fail the bridge — check
where the injection breaks there (n = |F| makes lines degenerate); if the
break is exactly the n ≪ |F| condition, the bridge has the right shape.

## R5 — Constructive narrowing: RESOLVED, no-go in the coset class

The u_min = 128 push ran and returned **outcome B, with the mechanism
isolated** (reasoner derivation, orchestrator-verified arithmetic; not yet
Lean). The exact reduction: a family at gain `q` grid steps IS a syndrome
fibre `{M ⊆ μ_n : |M| = 2^19 − q, E_q(M) = z}`, and within the class 𝔊_E
(agreement sets differing by unions of full `μ_E`-cosets off one fixed broken
coset) the maximum fibre is EXACTLY `C(n/E − 1, n/(2E))`, `E` = least 2-power
exceeding `q` — a step function: `2^250.67` (u=256), `2^123.17` (u=128),
`2^59.67` (u=64). The budget `2^128` falls between the first two steps; the
4.83-bit shortfall is the Stirling defect `½log₂(64π) + 1` exactly, and the
ceiling can only move in whole doublings of `E` — the quantization
`JOHNSON.THREE.CONSTRAINTS` predicted, made exact.

Load-bearing sub-results (all with the mechanism named):
* **Defect rigidity** (char F > q, Newton): two members of a fibre differing
  in ≤ q points are EQUAL — the tail carries zero entropy, so tail
  multiplicity is worth exactly zero, and every symmetric difference has
  `|M △ M′| ≥ 2q + 2` (twice the BCH distance — the 0/1 structure doubles it).
* **Multi-level collapse**: mixing divisor levels recurses to a single
  effective `E_tot > q` with the same terminal binomial; the concrete
  two-level swap (one `μ_8192`-coset for two `μ_4096`-cosets) is forced by
  `p_4096`-matching onto the antipodal label pair — which is the original set.
* **Head variation and antipodal composition**: zero and strictly-worse
  respectively (the head is pinned mod `X^n − 1` inside the degree budget).
* **Triple coincidence at q = 4096**: it is simultaneously one grid step below
  q-ary capacity, the point where the average list crosses below one
  (first-moment table: +199.53 bits at q=4095 → −56.49 at q=4096), and the
  point where the coset class loses 4.83 bits. Three independent routes
  (single-level 8192; two-level 4096×2; E=4096 with a subset-sum label
  constraint) all land on exactly `C(127,64)`. Any violating family must beat
  the annealed mean by ≥ 184.5 bits of pure structure — a new phenomenon,
  not a tuning.

**Two named escapes, both falsifiable, neither closed:**
* **(O1)** non-coset PTE-4096 configurations in `μ_{2^20}` over a 256-bit
  field: disjoint `A, B`, `|A| = |B| ≥ 4097`, `p_r(A) = p_r(B)` for
  `r ≤ 4096`, `A` not a union of `μ_8192`-cosets. Char-0 rigidity does NOT
  transfer (the norm argument needs `p > 2^{10485760}`, and an exotic mod-p
  triple exists at n = 88 in-repo). Cheapest decisive probe: exhaustive fibre
  census at `n = 32, q = 7, p = 97` (28M subsets, predicted max fibre 3, with
  the shape check: the 3 members must be the 3 coset choices).
* **(O2)** small characteristic: char F ≤ 4096 with `2^20 | |F| − 1` voids
  Newton/defect rigidity. Not deployed anywhere, not excluded by the prize
  statement — previously unlogged.

Lean targets: the defect-rigidity lemma (Newton pinning — `Vanishing.lean` +
mathlib symmetric-function API), and the class count as a formal ceiling
generalizing `Tower.isDeltaStarGrid_lt_coset_of_eq`. The field-size corollary
stands: for `|F| < 2^251.17` the machine-checked theorem already closes the
window from above; the sliver is `[2^251.17, 2^256)`, width 4.83 bits.
→ corpus `UMIN.NOGO.COSET.CLASS`

## R6 — Character-PSD × Vanishing (the bound-side wildcard)

The only mechanism satisfying JOHNSON.THREE.CONSTRAINTS' escape clause.
One-afternoon falsifier at n = 16: does the character-test-vector PSD region
cut anything above Johnson that u ≡ 1 does not? If yes, this is the germ of a
Johnson-crossing bound and feeds R2's rung proofs; if no, retire it.

## Sequencing (updated with R5's resolution)

R5 is resolved (no-go in class); its residue is the O1 probe (cheap,
decisive, doubles as the h_max exotic-mod-p test) and two Lean targets.
In flight as of this writing: R1 milestone 1 as Lean
(`Proxigap/Domain/Fold.lean` — the fold projection with exact
correlated-agreement bookkeeping, the γ-fold lemma as the MCA hook) and R1
milestone 2 as measurement (`experiments/fold_coupling_list.py` — the
coupling term at n = 16/8 over F₁₇, the bad-γ statistics). Next: R6 + R3(a)
falsifiers (cheap, parallel) → R2 rung-2 structural attempt informed by R1's
coupling data → R4 attempted once R3(a) names the domain property. R1 remains
the bet with compounding returns: its milestone 1 is prerequisite work for
three other routes.

Per-route Lean targets (the think-in-Lean ledger):
* R1: `Fold.lean` — `foldPair`, the ℕ-level `agr_top ≤ n/2 + |Both|`, the
  projection into `interleave (RSCode F G (k/2)) 2` at doubled radius, the
  γ-fold agreement lemma. Coupling lemma target (open):
  `listSize C δ f ≤ listSize C' δ (foldGamma γ f)` for all but
  `O(listSize)/|F|`-many γ.
* R2: rung-2 statement — `¬∃ c₀ c₁ c₂ ∈ RSCode, pairwise agreement ≥
  (1 − st20Radius 2 n k)·n around one f` — via `Ladder.IsRung` at large q.
* R3: cluster-half of `LineKernel` — `Nb ≤ poly(n)` from κ = k−1 +
  `card_sporChallenges_le` (LineDecoding.lean's own machinery).
* R4: the bridge statement `mcaBadFrac C δ f₁ f₂ ≤ listSize-type bound / |F|`
  — first as a typechecking `Prop`, then hunt the injection.
* R5 residue: defect rigidity (`E_q(M) = E_q(M′) ∧ |M ∖ M′| ≤ q → M = M′`,
  char > q) and the 𝔊_E class ceiling.
* R6: none yet — measurement gate first (a Gram matrix instance at n = 16).
