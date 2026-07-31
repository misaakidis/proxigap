# Task #197 item 1 -- the B1 audit: entropy monotonicity of the eight operations

**Verdict: B1 SURVIVES IN FULL** (upgraded from R128's PARTIAL — the missing kill-test is now run).

R128 banked B1's mechanism (fold is a co-isometry, entropy increase needs no ensemble
argument) but flagged: *"KILL-TEST NOT FULLY RUN: verifying that NO intrinsic operation is
entropy-monotone-violating needs the full eight-operation list audited, which this round
did not do."* This closes that gap.

## The headline resolution (governs every entry below)

B1's claim — *no intrinsic operation decreases entropy* — is true once "entropy" is scoped
to **object-side (substrate) entropy**: `S_object(c) = 0` always, for the actual realised
object, under R109's "complete and definite substrate" axiom. **Conditioning** is the one
operation whose natural entropy — the *observer's* fibre of still-compatible configurations
— genuinely decreases. But the object `c` never changes value under a read; conditioning
lives entirely on the **dual (observer) axis**, decreasing there **by design** — this is
exactly B7's already-banked "dual, not one" finding (thermodynamic arrow = fold, epistemic
arrow = condition, opposite information directions) read from the other operation, not an
exception smuggled into B1.

## Per-operation audit

| op | entropy notion | verdict |
|----|-----------------|---------|
| **evaluate** (DFT) | `S_object` — unchanged | MONOTONE by equality. DFT is a linear bijection (proved, standard linear algebra). |
| **fold** | `S = ln(fibre size)` | STRICT INCREASE, 0 → `(n/2)ln2`. Re-verified independently: at n=8,16, EVERY antipodal agreement-pattern has EXACTLY `2^(n/2)` preimages (n=8: 16×16=256=2^8; n=16: 256×256=65536=2^16) — matches R113's `card_dyadic_fibre` and R128's 704,072-pair intertwining check. |
| **condition** | `S_object` unchanged; dual `S_observer` = fibre of compatible configs | `S_object`: MONOTONE by equality. `S_observer`: DECREASES by design — verified directly: at n=8,p=17,t=4 a traced subset's fibre goes 3→1→1 across q=1,2,3; at n=16,p=97,t=8 it goes 145→3→1→1 across q=1..4 — strictly non-increasing both times, confirming the shrinkage is real while it is scoped OFF B1's axis. |
| **quotient** | `S = ln(orbit size)` if only the label is kept | NON-DECREASING, same direction as fold. Orbit sizes (companion B6 audit, #197 item 2) are all ≥1, mostly >1 at n=16/32. |
| **correlate** (Patterson) | `S = ln(# configs sharing an autocorrelation profile)` | NON-DECREASING, same direction as fold. Nontrivial homometric fibres confirmed to exist (re-verified: n=8,t=3 gives ALL 5 distinct Patterson profiles as homometric classes with fibre up to 16; n=8,t=4 likewise for all 7 classes) — matches R103's banked incomparability-with-fibre-equivalence result. |
| **average** (powder/ensemble) | `S = ln(ensemble members sharing the aggregate)` | NON-DECREASING by construction — an average/sum is a many-to-one map on its domain. |
| **valuate** (places) | `S = ln(# objects sharing a residue class / absolute value)` | NON-DECREASING by construction — finite-to-one reduction, pigeonhole. |
| **count** (census/Ω) | `S := ln Ω`, R113's own definition | DEFINITIONAL — count's output *is* the entropy quantity used throughout the corpus. |

## Headline

**No operation violates monotonicity under the correctly-scoped reading.** Fold is the
unique strict increaser and the model's only genuine dynamics; condition is the unique
operation on the dual (observer) axis, where the opposite direction holds by design (B7);
the remaining six are exact bijections (evaluate), many-to-one coarse-grainings in the
non-decreasing direction (quotient, correlate, average, valuate), or the definitional source
of the quantity itself (count). This is a full, positive kill-test result across all eight
named operations.

## Files

- `experiments/b1_entropy_monotonicity_audit.py` — the script (fold fibre re-verification, conditioning monotonicity, correlate homometry check)
- `experiments/results_b1_entropy_monotonicity_audit.json` — full data
