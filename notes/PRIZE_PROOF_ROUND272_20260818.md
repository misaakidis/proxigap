# THE PRIZE — ROUND 272 (computed): the SDP hierarchy and the exact clique, run — **level-1 SDP ≡ the Delsarte LP by Schrijver's identity (θ′ of a scheme-class graph): 40.95, already in hand**; the exact-clique MILP campaign lifts the truth's lower bound **26 → 27 → 28** while its dual bound sticks at the Delsarte value: certified interval **[28, 40]**; one cut corrected in-flight (the pair-cut RHS is 4, not 2 — **the ± sign structure biting even inside the cutting planes**); the split rebalances: design half ≤ 0.65 bits, landing half ≥ 1.22

**2026-08-18.** Instruction: run the SDP hierarchy and exact clique. Run — with one identity,
one correction, one climb, and one stuck dual.

---

## 1. The SDP hierarchy

**Level 1 is already run**: for a union-of-classes graph in an association scheme, the Lovász
θ′ **equals** the Delsarte LP (Schrijver's identity) — so the level-1 SDP value is the
`40.95` of R271, no new computation needed. **Level 2 (Terwilliger/Schrijver-2005)** requires
the scheme's triple intersection numbers plus a genuine SDP solver — not available in this
environment; queued with its requirements named (block-diagonalized Terwilliger algebra of
the signed-Johnson scheme; blocks are small, the solver is the missing piece).

## 2. The exact clique (set-packing MILP, HiGHS)

- **Core formulation** (448 constraints — every conflict is a shared ±-free 3-core):
  incumbent **27** (already beating the search's 26), dual 43, gap unclosed at 420 s.
- **Strengthened formulation** (+ element cuts `≤ 14`, pair cuts, global Delsarte `≤ 40`):
  first run *invalid* — the pair-cut RHS 2 was wrong and sliced off true solutions:
  element-disjoint completion-triples may **reuse classes with opposite signs**, so the
  correct cap is **4**. (The `±` structure asserting itself inside the cutting planes — the
  same sign-freedom that has powered every count in this campaign.) Corrected run:
  incumbent **28**, dual bound **40.0** — the Delsarte cut binding — gap unclosed at 460 s;
  the symmetry-broken run (fix `K₀` by vertex-transitivity) hit the wall clock.

> ### Certified state of the model's design maximum: **`[28, 40]`** — the truth climbed three steps (26 → 27 → 28) while every certificate from above remains pinned to the LP value. The model-scale extremal problem is itself resisting exact solution through the same symmetry that structures the prize — and the picture (truth creeping up from below, certificates stuck at the LP from above, the gap between them the vacuum) **is the whole campaign in one 1792-vertex miniature.**

## 3. Corrections and the rebalanced split

- R270's "search saturation ≈ 26–30" underestimated: the max is **≥ 28**; the design half of
  the vacuum is **≤ `\log₂(44/28) = 0.65` bits**, the landing half **≥ `\log₂(28/12) = 1.22`**
  — the split rebalances toward arithmetic (the landing), consistent with the LP's
  near-blindness (R271) and with every measurement: the adversary's world is algebra, not
  combinatorics.
- The pair-cut correction is owned above; the invalid run's numbers (20/22) are void.

## 4. Status

```
Model design max:   [28, 40] certified (MILP incumbent / Delsarte-bound dual).
SDP:                level 1 = Delsarte = 40.95 (Schrijver identity); level 2 queued
                    (needs a real SDP solver + Terwilliger blocks).
The vacuum's split: design <= 0.65 bits; landing >= 1.22 (of ~1.87 at model scale).
Prize-scale bits:   3.32 at ς = 41, of which LP-certifiable ~0.1; the rest: landing
                    arithmetic + whatever level-2 SDP or exact clique would certify.
Finishes standing:  catalogue-exactness (truth 12, twice-measured); the degree (267-A);
                    landing at ~0.2-0.3 bits/root.
```

## Fences

Schrijver's identity is cited for scheme-class graphs (our conflict graph is a union of
classes of the exact orbit scheme built in R271 — the hypothesis holds). MILP numbers are
HiGHS outputs with stated time limits; "certified" means incumbent/dual pairs, not closed
optimality; the invalid pair-cut run is retained in the script history with its correction.
**The prize is not proved. The hierarchy's first level was already ours; its second is a
solver away; the exact truth climbed to twenty-eight against a certificate stuck at forty —
and the three bits at prize scale now lean, by every measurement and every corrected cut, on
the arithmetic of landing rather than the combinatorics of packing.**
