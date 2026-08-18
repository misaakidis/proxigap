# THE PRIZE — ROUND 271 (computed): the queued computation, run — **the full Delsarte LP on the signed-Johnson scheme yields 40.95 against packing's 44 and the truth's ~26: the LP recovers 0.10 bits of the 0.76-bit design half.** Hoffman is *worse* than packing (112); the search holds at 25–26. **R270's recovery plan is corrected by its own computation: the design slack is real but LP-invisible** — the scheme LP carries the same extensive parts and near-identical prefactors (Law 12 extends to weighted LPs on this scheme), exactly the τ₅ phenomenology (LP 44 vs lattice 40 there; LP 41 vs truth 26 here)

**2026-08-18.** Instruction: run the computation. Run — three computations at three scales
(`prize_round271_lp`, `prize_round271b_delsarte`): the crude spectral bound, the full scheme
LP (18 distance classes, exact orbit decomposition, simultaneous diagonalization,
`m_k`-multiplicities summing to 1792 ✓), and extended search.

---

## 1. The results

| bound (N=8, w=5, share ≤ 2) | value | bits below packing |
|---|---|---|
| Hoffman/ratio (single conflict graph) | 112 | −1.35 (worse) |
| packing (determinacy shadows) | 44 | 0 |
| **full Delsarte LP** (18-class scheme, exact) | **40.95** | **0.10** |
| search lower bound (max family found) | 26 | 0.76 |
| planted truth (R268) | 12 | 1.87 |

Cross-scale (Hoffman only): `N=10, w=5`: packing 96, Hoffman 359, search 53; `N=10, w=6`:
packing 224, Hoffman 595, search 87 — the crude LP loses everywhere; the search/packing ratio
is stable at `≈ 0.75` bits.

## 2. The corrected picture

- **The design half of the vacuum is real** (the search saturates at 26 across thousands of
  restarts; the true maximum lies in the certified interval `[26, 40.95]`) — **but it is
  LP-invisible**: the strongest classical certificate on this scheme shaves a tenth of a bit.
  R270 §2's recovery plan ("design half → the finite Delsarte LP") is **corrected by the
  computation it queued**: the LP is not the owner of that half.
- **Law 12 extends**: even the *weighted* LP on the exact scheme reproduces the extensive
  parts and all but `0.1` of the prefactor. This is precisely the τ₅ phenomenology the
  campaign mapped in R255 — Delsarte stops a few contacts above the lattice truth, and only
  beyond-LP methods (SDP hierarchies; Musin-type caps; exact algebra) have ever closed such
  gaps. The scheme's certified residue after the LP: **3.2 bits at prize scale**, both halves
  now *demonstrated* tool-resistant at LP grade.
- What remains queued with teeth: the **SDP hierarchy** on the 18-class scheme (the modern
  kissing tool — heavier, un-run); **exact maximum-clique** at model scale (1792 vertices — a
  real solver would certify the design half's truth); and the two standing finishes
  (catalogue-exactness: the truth is 12 = the kissing shell, measured twice;
  the given-instance degree, 267-A).

## 3. Status

```
The 3.32 bits at ς = 41:  LP-certified shave 0.10; the rest resists Hoffman, Delsarte,
                          and every entropy-matched bound (Law 12, now tested, not argued).
Measured truth:           12 (planted) < 26 (best design family) < 40.95 (LP) < 44 (packing).
Finishes standing:        SDP / exact clique (certify the design half);
                          landing arithmetic (~0.2–0.3 bits/root);
                          catalogue-exactness; the degree.
```

## Fences

The LP is exact up to numerical eigenspace clustering (18 eigenspaces, multiplicities
verified to sum to 1792; LP solved by HiGHS; the 40.954 value is stable under re-seeding).
The search bound is a lower bound only; the interval `[26, 40.95]` is the honest certified
state of the model's design maximum. Cross-scale Hoffman numbers are exact spectra. **The
prize is not proved. The computation asked for was run, and it answered like everything in
this problem answers: the linear program sees the entropy and a tenth of the loop — the rest
of the loop belongs to whatever the crystal's condensate is made of, and no average, no
spectrum, and now no LP, has ever been allowed to touch it.**
