# stark-lint — certified-reserve parameter linter

A parameter linter for FRI/STARK Reed–Solomon proximity choices over smooth
(FFT-friendly) domains. Input a field, domain size, rate, and proposed
proximity radius δ; get a verdict whose every claim is backed by something
checkable in this repository — a Lean theorem, or an independently audited
computation. This is the "modes 1–2" deliverable of the STARK-facing program:
unconditional safe-side certification plus an unconditional over-aggression
check. It deliberately does **not** guarantee anything in the kernel-gated
band.

```
python3 linter/stark_lint.py --field koalabear --log2n 21 --rate 1/2 --delta 2/5
python3 linter/stark_lint.py --selftest
```

## Verdicts and what backs them

| Verdict | Band | Backing | Status |
|---|---|---|---|
| GREEN (deep) | δ < (1−ρ)/3 | `batchSoundnessLE_RS_uniqueDecode`, `Proxigap/ProximityGap.lean` — unconditional batch soundness error ≤ (n+1)/\|F\| via RVW half-threshold CA | Lean-proved, axioms propext / Classical.choice / Quot.sound |
| GREEN (Johnson) | δ < 1−√ρ | `listChallenge_holds_interleaved` + `listSize_below_johnson_le`, `Proxigap/ParameterCard.lean` — list ≤ (1−δ)/((1−δ)²−ρ), field-independent, **every** batching arity m | Lean-proved, same axioms |
| CONDITIONAL (heights), shown with `--assume g0prime`, exit 3 | 1−√ρ ≤ δ ≤ δ_H = 1−ρ−log₂(n/2)/(2 log₂p) | **proved:** set counts equal their characteristic-zero values at every level (`notes/CONDITIONAL_THEOREM_20261022.md` §9.2, §9.7); **assumed (G0′):** every line's bad challenges are controlled by those counts — the corpus reduction (`M.mca_bounded_by_gapped_set_count`) covers the model line `f₁ = x^j` only; harnesses `o026xg`, `o026xo`, `o026xu` | conditional; never exit 0. Beats Johnson only when log₂p > log₂(n/2)/(2(√ρ−ρ)): never on 31-bit fields at n ≥ 2^20 |
| AMBER (kernel-gated) | 1−√ρ ≤ δ < unsafe floor | nothing unconditional exists in either direction — this band **is** the open kernel (quenched max-fiber bound) | advisory two-fluid estimate only |
| RED (unsafe) | δ ≥ audited floor | rs-mca list-row minting inequality (pigeonhole floor over p^w prefix tuples): agreement m mints iff log₂C(n,m) + b > (w+ext)·log₂p, w = m−k | proof-read + rows replayed in `notes/audit_rsmca_unsafe.md` (layers 1–2 PASS) |

Exit codes: 0 = green, 1 = red, 3 = amber, 2 = invalid input.

## Honest scope — read before trusting a verdict

1. **GREEN (deep) is the only unconditional protocol-ε number.** The Johnson
   verdict certifies the *list* side (the prize's own predicate, in the
   challenge's C^{≡m} form); composing it into a protocol soundness number in
   [J, capacity) requires the open mutual-correlated-agreement kernel.
2. **RED certifies failure of the list-size budget** |Λ| ≤ 2⁻ᵇ·q_line — the
   necessary condition underneath any proximity-gap/MCA claim at that radius.
   The MCA-row conversion (a₀ = 1116047 etc.) is a further, *not yet audited*
   layer; the linter uses only the audited list-row inequality and computes
   its own floor by bisection (the margin is strictly decreasing in m since
   p > n). Self-test reproduces all four audited rows and both audited a₀
   integers (KoalaBear 1116046, M31 1116022 at n = 2²¹).
3. **AMBER's δ\* estimate is the two-fluid prediction** 1 − ρ − c/log₂n with
   c ≈ 0.676 calibrated from the audited KoalaBear floor — a single-point
   calibration, printed as a design target only. The mechanism behind it:
   the condensate (forced antipodal/quotient structure of μ_{2^v}) is
   folding-invariant and sets the reserve; the gas (modular accidents) is
   negligible on average and certifiably empty at specific fields
   (`notes/s_census_pricing.md`, `notes/physics_primer_rem_two_fluid.md`).
4. **Heights band (conditional).** `p` is the prime that holds the 2-power domain; extension challenges enlarge `q_line`
   but not `p`. The linter always prints δ_H and the FRI query counts (Johnson in the Plonky3 convention η = √ρ/20, and
   heights). With `--assume g0prime` it prints a CONDITIONAL verdict naming (G0′); the exit code stays 3. An earlier
   version returned GREEN (exit 0) here; that overstated the proof for general lines and is withdrawn. See
   `notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §7.
5. **M31 caveat:** v₂(p−1) = 1, so there is no multiplicative smooth domain;
   Circle-STARK transport of the unsafe floor is flagged and NOT audited.
6. **Degenerate budgets:** with a small line-field extension (e.g. Goldilocks
   ext = 2, q_line ≈ 2¹²⁸) the prize-style budget 2⁻¹²⁸·q_line ≈ 1 and *no*
   list bound can pass it; the linter still prints the machine-checked list
   bound and marks the budget line explicitly. The budget framing is only
   meaningful when 2⁻ᵇ·q_line comfortably exceeds plausible list sizes.

## Relation to the research program

- The **reserve is structural, not accidental**: smooth domains provably do
  not reach capacity for free. The RED floor is the quantitative form; the
  AMBER estimate is its predicted asymptote.
- **Rung = fold**: the two-fluid split is exactly what survives FRI folding —
  the condensate descends coherently through every round, the gas is killed
  by fold randomness. A per-round FRI-native soundness analysis exploiting
  this (mode 3+) is the highest-ceiling open direction; see
  `notes/rung_theorem.md`, `notes/descent_certificate_roadmap.md`.
- **Prime selection**: the gas channel is gated by v₂(p−1) and the resonance
  census; per-field gas-emptiness is a finite computation, which would turn
  the AMBER band into per-field conditional certificates (mode 3).

## Provenance discipline

Every number the linter prints traces to: a named Lean theorem (with axiom
footprint stated), the audited inequality in `notes/audit_rsmca_unsafe.md`,
or is explicitly labeled ADVISORY. `--selftest` fails loudly if the audit
rows or the Lean-anchored F97 card (list ≤ 12 at δ = 2/5,
`F97.listSize_le_12_below_johnson`) stop reproducing.
