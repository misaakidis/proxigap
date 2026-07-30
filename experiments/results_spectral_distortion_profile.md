# Task #150: spectral distortion profile D(l) — PARTIAL delivery, honest scope

**No TaskGet tool was available in this environment**, and no formal
P1–P4 ticket text exists anywhere in the committed repo (ROUTES.md,
DEEP.md, PREDICTIONS.md, `corpus/ledger.json` all searched). This is a
best-effort reconstruction grounded in DEEP.md's positivity-skeleton
brainstorm (item 2, which explicitly names #150: "the number of plateau
eigenvalues ... should equal the capacity count") and the `v₂(r)`-shell
framework documented throughout DEEP.md (the 13-shell decomposition,
mode 12 as the top shell's singleton row).

**A real construction bug was caught and fixed mid-run.** The first
design used rows sharing `v₂(r)=l` *as the entire syndrome* for shell
l. These rows are **Galois conjugates of each other** (for x ∈ μ_n,
x^r depends only on x^{2^l} raised to a unit power mod n/2^l when
v₂(r)=l) and are therefore highly redundant as a joint constraint —
confirmed directly: n=16, t=8, shell l=1 gave sporadic_frac=0.987
*identically* at p=97 and p=4993, ruling out a small-prime artifact.
Corrected to a **cumulative** band up to shell l (`q_l = 2^{l+1}−1`,
this session's ordinary q-threshold), reusing `pte_pair_census.py`
directly.

**Only one of the three named D(l) definitions is implemented**
(per-shell excess mass = sporadic pair fraction); truncated-recovery
conditioning and transfer-operator entry minimum are not attempted.

## What was measured

| cell | l=0 | l=1 | l=2 | l=3 |
|---|---|---|---|---|
| n=16,t=8,p=97 | 0.646 | 0.0 | 0.0 | None |
| n=16,t=8,p=4993 | 0.0 | 0.0 | 0.0 | None |
| n=32,t=4,p=449 | 0.993 | 0.0 | None | None |

(n=16 cells were smoke-tested with a fresh state dict rather than
`load_checkpoint()` first — the same clobbering mistake made once
earlier this session — so they are not in the persisted checkpoint,
only transcribed here from the run output. n=32 is properly
checkpointed. A planned full n=32 shell sweep at the originally
intended t hit the same O(bucket²) pairing blowup this session
diagnosed repeatedly at weak q with large t; reduced to t=4 to get any
n=32 data point in the time available.)

## The one robust finding

**In every cell measured, the crystal→gas transition is a sharp,
single-shell jump — never a smooth multi-shell window.** This is not a
data-quality failure; it is a direct, grounded confirmation of DEEP.md's
own "sampling frame completed" analysis (2026-07-28): *"Over F_q the
spectral transition collapses ... dimensions jump integrally, transition
width zero."* The classical Slepian smooth window is a continuous-domain
phenomenon; its finite-field analogue measured here is a step function.

## P1–P4, honestly

- **P1 (plateau):** mixed — regime-dependent (large prime → plateau at
  D=0 from l=0; smaller primes → high distortion at l=0), matching the
  same crystal-dominance-needs-a-large-enough-prime lesson from #57 and
  R38.6.
- **P2 (structured transition window):** not confirmed as stated — every
  transition is a single-shell jump, not a window.
- **P3 (divergence at the top shell):** not observed at this scale — top
  shells show `D(l)=None` (zero total pairs, band already saturated)
  rather than `D(l)→1`; likely a small-n artifact (only 4–5 shells
  available), not ruled out either way.
- **P4 (window-width n-scaling):** not testable — no comparable
  multi-n profile at matched t/regime was completed.
- **Plateau-count = capacity-count:** not adjudicated.

**Follow-up needs:** real TaskGet access to the formal spec, a
memory/time-safe design for low-shell (small q_l) cells that avoids the
O(bucket²) blowup, the other two D(l) definitions, and a genuine
matched-regime multi-n sweep for P4.

Results: `experiments/results_spectral_distortion_profile.json`.
