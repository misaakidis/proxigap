# The plan: (V) and the FRI program around it

*2026-07-19. Operative plan derived from [`properties_of_V.md`](properties_of_V.md)
(18 properties, tagged). Two tracks that do not block each other: **Track A**
attacks (V) itself along the one route the properties leave open; **Track B**
certifies FRI without (V), consuming only proven pieces. A property number
`(Pn)` cites the properties note.*

## Premises (what the properties fix about any plan)

- **No single-sum method can work** (P3): only equidistribution-across-ξ routes
  are admissible. Do not revisit Weil/character/circle/Stepanov single-sum
  attacks — sweeps #5–#13 and P3 close them.
- **No constant-chasing**: every proven bound is floored by the same wall
  (P15); effort spent sharpening constants cannot move the AMBER band.
- **The analytic layer may stay factorization-blind** (P14): the 2-power
  structure enters only through the condensate count, which is already proven
  combinatorics. Geometry does not need to know `s = 2^v`.
- **Only one stratum is hard** (P1): everything below `k = w+1` is
  machine-checked orthogonality. The plan targets the seed stratum plus a
  propagation mechanism — never per-`k` estimates (P18).

## Track A — prove (V)

**A1. Formulate and circulate the joint Larsen problem.** [next; writing task]
Sharpest known form of the gap (P2 + P18): a Larsen-alternative for the
*interference family* `{T_j}` — moments of `P = (1/d)Σ_j T_j` in terms of the
joint monodromy of the twist family, with the elementary inputs (`R₂ = 2s²−s`
Lean'd; selection rule P4; measured `M₄ → 2`) as the verification data. Update
`monodromy_w2_problem.md`'s Problem box to this form; send to the sweep-#13
expert list (Sawin, Kowalski/Fresán/Forey, Katz, Tiep first — this is exactly
their machinery's frontier). Deliverable: the sharpened problem statement +
outreach. *Kill criterion: an expert exhibits a known obstruction to any joint
Larsen statement — then fall back to A2 as a standalone.*

**A2. The seed-stratum weight computation.** [the load-bearing math]
Compute the Kummer-twisted `H_c` of the `k = w+1` matching variety at `w = 2`
and show its twist-isotypic weights are ≤ 5 — reproducing the measured
`p^{5/2}` (P8). Controls: the paired classes must come out at their known
scales (P4); the `d = 2` specialization must degenerate to the Salié law
(P9) — the dictionary's end-to-end check. This is finite and decidable (P16).
*Dual outcome (audit arm): a component at `p³` exhibits an accidental family —
report as a smooth-domain attack construction, field-uniform (P16). Either
outcome is a publishable result.*

**A3. Propagation `k = w+1 → all k`.** [conditional on A1 or A2]
Via the identified monodromy group (Deligne equidistribution gives all moments
at once — P18's leverage), or, failing identification, via the perturbation
smallness (P11: the jointness deviation is 2–5% of `R₃` — quantify its decay
in `p` and feed the tilted-Halász assembler, which needs only
`R_k ≤ poly(D_k+N_k)`, not exact Gaussianity).

**A4. `w`-uniformity (the prize regime `w = Θ(s)`).** [last; hardest]
Only after A2 fixes the per-`w` mechanism. The known obstruction is complexity
growth `poly(w)^{O(k)}` (sweep #13, Strand 1 [NOT FOUND]); the hope is that
the A2 pattern (one deficient cohomological degree) is `w`-stable even when
rank/Swan grow. Do not start here.

## Track B — certify FRI without (V)

**B1. M1: the gas-half per-round theorem.** [assembly; write-up task]
`bad-γ fraction ≤ L_J·(n/2)/((t−θn/2)·q)` for words with persistent sector
≤ θn/2, from the Lean'd pointwise trichotomy + summing + the Lean'd Johnson
list; near-even wing = benign domain-halving (one short [DERIV] transfer
lemma to write). Skeleton in `notes/direction_condensate_certified_fri.md`.

**B2. Lean the depth-collapse theorem.** [short; high value]
P5 is a one-paragraph algebraic fact (cross-terms drop below the level code
degree); machine-checking it makes the detector's core citable. Target:
`Proxigap/DepthCollapse.lean`, statement over any field, any even `n`.

**B3. Detector robustness.** [experiment]
The deployed statistic needs exact-zero → near-zero thresholding: measure the
fold-variance distribution of contaminated fiber words vs generic words as a
function of contamination weight; pick θ with measured false-positive/negative
rates. Extends `tower_detector.py`. Include the P13 regime gate: the detector
is only claimed (and only needed) at `A ≲ 1`.

**B4. Per-field certificates (linter mode 3).** [tooling]
Wire the gas-emptiness census + the audit outcome of A2 (when it lands) into
`linter/stark_lint.py`, upgrading AMBER to per-field conditional
certificates. Independent of A-track progress except A2's audit bit.

**B5. Circulation.** [ongoing]
`open_problem.md` + `monodromy_w2_problem.md` (after A1's sharpening) to the
680 authors / MathOverflow / direct mail; `notes/stark_playbook.md` +
`cover_note.md` STARK reading order are the practitioner-facing surface.

## Sequencing and dependencies

```
A1 (formulate+circulate) ──→ A3 (via monodromy)
A2 (seed weight comp) ─────→ A3 (via perturbation) ──→ A4 (w-uniform = prize)
        └── audit bit ──→ B4
B1 (M1 write-up) ── independent
B2 (Lean depth-collapse) ── independent, short — do first
B3 (robustness) ── after B2
B5 ── after A1
```

Recommended order of actual work: **B2 → A1 → B1 → B3/A2 in parallel → B4 →
A3 → A4.** B2 and A1 are days; B1 is a week-scale write-up; A2 is the real
mathematics and may need the circulated experts.

## Kill / pivot criteria

- A2 finds a `p³` component → (V) is FALSE for that stratum: pivot the whole
  A-track to characterizing the accidental family (it becomes the attack
  paper), and B-track's detector must be re-tested against it.
- B3 finds generic words inside the near-zero variance band at deployable
  thresholds → the depth-collapse detector is not deployable as a binary
  test; retreat to the enumerative (Sivek-list) side-check.
- Any new ePrint proving list bounds above Johnson on smooth domains →
  re-run the sweep-#13 strand-6 assessment before continuing either track.

## What NOT to do (standing, from the properties)

Single-sum bounds (P3); constant-sharpening against the wall (P15);
factorization-aware analytic machinery (P14 — unnecessary); per-`k` estimate
ladders (P18 — the leverage is one classification, not many bounds); detector
claims outside `A ≲ 1` (P13); treating `X_{(0,0)}` as the argmax in sector
analyses (P12 — argmax is the largest structured sector).
