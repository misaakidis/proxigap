# kappa=3 shift-variable autocorrelation — the KMS second-saving MEASUREMENT (numerics leg)

*2026-07-23. Opus depth agent, NUMERICS leg of the kappa=3 KMS frontier
(`lemma_x_strategy_audit.md` §C.3; `monodromy_layer2_attack.md` §5 residue, §8 stripe/AGG).
This note is the numerics record only; the sheaf leg owns `kappa3_autocorrelation_sheaf.md`.
Artifact: `experiments/kappa3_autocorr_measure.py` (registered questions in docstring,
exact identities asserted per domain); output banked verbatim in
`experiments/kappa3_autocorr_out.txt`. Every claim below is [MEASURED] on the stated finite
range unless tagged otherwise; nothing asymptotic is licensed by p <= 4177.*

## VERDICT (front-loaded)

**The shift-variable cancellation is REAL, measured at two levels, and the threshold
question is DECIDED IN-RANGE: the non-paired bilinear form obeys a clean global law**

```
  |S_NP| = c * d^3.97 p^3.00      (R^2 = 0.995, 42 domains, p = 41..4177, d = 5..72, c ~ 5-10)
```

**— exactly d^4 in d (d^5 excluded by a full factor ~p at criticality), and a FULL extra
sqrt(p) BELOW the corpus threshold d^4 p^{7/2}. The corpus's "KEY = O(1), no margin"
(`monodromy_layer2` §5, §8.2) was the small-p window (p <= 577) of a measured decay:
on the critical line d ~ sqrt(p), KEY = |S_NP|/(d^4 p^{3.5}) falls with slope −0.528 in p
(n = 28 domains, 0.97 at p=73 → 0.10–0.14 at p=4177). The object is NOT at threshold —
it is d^4-forced with a growing margin, in the dense-line convention, on this range.**

Sign structure: S_NP < 0 in 41/42 domains (sole exception (p,d)=(2161,8), the deepest
sub-critical point, rho=5.8). The aggregate is carried by a systematic aligned NEGATIVE
bias, not by fluctuations. [MEASURED]

## 1. The object (matches the corpus threshold convention exactly)

Dense t-line kernel (== `clm_stripe_dense.py` / `layer2_generic_vs_degenerate_NP.py
run_dense`): `t_j(t) = Sum_{a in F_p^x} rho^j(a) psi(a + t a^2)`, `G_J = t_{j1}t_{j2}t_{j3}`,
`<G,G'> = Sum_{t=1..p-1} G conj(G')`. Shift autocorrelation at `tau in (Z/d)^3`:

```
  C_tau := Sum_J <G_J, G_{J+tau}>  =  Sum_t A_{tau1}(t) A_{tau2}(t) A_{tau3}(t),
  A_u(t) := Sum_j t_j(t) conj(t_{j+u}(t))          [EXACT factorization, derived here]
```

The J-sum factorizes through the pointwise twist-shift autocorrelation `A_u` — this is
what makes the measurement scale (d^3 p instead of d^5 pair enumeration). `A_u(t) =
d Sum_{m in mu_s, m != 1} (twisted rank<=2 Weil sum in b)` — the finite-field shadow of
the KMS autocorrelation sheaf on the shift variable. Paired pairs at shift tau have
`G_{J+tau} = G_J` identically (permutation loci: identity tau=0; transpositions = the 3
WALLS {tau_i = 0}, locus d^2; 3-cycles = d solutions for EVERY tau in Tau0), so
`P_tau = Sum_{J in locus(tau)} ||G_J||^2` and `S_NP = Sum_{tau in Tau0} (C_tau − P_tau)`,
`Tau0 = {Sum tau_i = 0}` (Q4 selection). `C_0^{NP} = 0` exactly.

**Bookkeeping certificate.** Five exact identities asserted per domain, all PASS at
1e-16 relative (44/44): C_0 = strict diagonal; `Sum_{Tau0} C_tau = AGG = (1/d) Sum_m
Sum_t |V_m|^6` (the §8 stripe identity in Fourier form); `Sum_tau P_tau = PAIRED`;
`Sum_{all tau} C_tau = Sum_t |Sum_j t_j|^6`; brute-force d^6 pair enumeration reproduces
the factorized C_tau, P_tau, S_NP at (41,5), (97,8) to 1e-15. KEY continuity with the
corpus: (73,9)=0.97, (157,13)=0.57, (241,10)=0.45, (433,18)=0.23, (577,24)=0.30 — the
§8.2 values reproduced. [MEASURED, machine-checked]

## 2. Domains, cost, runtimes

In-phase primes (p ≡ 1 mod 8, v2(p−1) = 3..8): critical family d≈sqrt(p) up to
(4177, 58/72); fixed d=24 for p in {241,337,433,577,1009,2161,3169,4177}; fixed p=2161,
d in {8..48}; fixed p=577, d in {8..48}; 42 domains total. Full suite 13.7 s of compute
(heaviest domain (4177,72): 2.2 s) — no caps were hit; the range was limited by session
scope, not cost (the factorization would reach p ~ 20000 in minutes). Full-grid F_3
cross-checks at (97,8),(113,8),(193,12),(257,16).

## 3. Findings

**F1 — square-root cancellation in the shift variable at generic tau: YES, at two
levels.** [MEASURED] (a) The shift sheaf itself: med|A_u(t)| / (d sqrt(sp)) = 0.65–0.81,
flat over two decades of p (no cancellation would sit sqrt(s) ~ p^{1/4} higher; at
p=4177 that is a factor ~8.5 — cleanly excluded). Bounded effective conductor per
m-term. (b) Per-tau: med|C^NP_tau| over non-wall tau = (1.2–3.0) × d^{1.5} p^{3.5},
the double-sqrt scale (sqrt over the mu_s-family AND over t); global fit
d^{1.41} p^{3.43}, R^2 = 0.999. This is the KMS second Weil saving, measured.

**F2 — the degenerate tau locus is exactly the 3 WALL subgroups {tau_i = 0}.** [MEASURED]
Every >5x-median outlier in all 42 domains lies on a wall: count <= 3(d−1) = Theta(d),
p-independent, a union of three order-d subgroups of Tau0 (the transposition-compatible
shifts, where G_J and G_{J+tau} share a |t_j|^2 factor — positivity, no oscillation;
med|C^NP_wall| ~ d^{2.77} p^{3.04}, R^2=0.998). The wall SEPARATES from generic only at
d >~ sqrt(p): nDEG = 0 for rho > ~1.1, partial at rho ≈ 1, the ENTIRE wall at rho = 0.5
(577/48: 141 = 3(d−1) exactly). No off-wall degenerate tau found anywhere (eqpair,
half-shift patterns never enhanced).

**F3 — the aggregate law and the threshold.** [MEASURED] Global 2-var fits over all 42
domains: |S_NP| ~ d^{3.97} p^{2.998} (R^2 0.995); S_gen ~ d^{3.98} p^{3.01} (0.990);
S_wall ~ d^{3.94} p^{3.01} (0.998) — generic and wall parts obey the SAME law and are
comparable at criticality (wall dominates the tails only for rho < 1). Critical-line
KEY slopes: −0.528 (total), −0.527 (wall), −0.538 (generic). Fixed d=24 p-ladder:
S ~ p^{3.0}, not p^{3.5}. So: **d^4-forced; d^5 excluded by ~p; and the true size is
~d^4 p^3 = (d^4 p^{7/2}) / sqrt(p)** with c = KEY·sqrt(p) ≈ 5–10 across the range.

**F4 — where the saving lives (the differential answer).** [MEASURED + DERIV] The
tau-decomposition shows the aggregate is BIAS-dominated: per-tau signed mean =
S_NP/d^2 ~ d^2 p^3 (negative), strictly below the per-tau typical magnitude
d^{1.4} p^{3.4} in-range. Hence the FLUCTUATING part of C^NP_tau does cancel across the
tau-group (a coherent fluctuation sum would give ~d^{3.4} p^{3.4}; a random-phase one
~d^{2.4} p^{3.4}; both are excluded as the dominant term by the measured d^4 p^3), while
a systematic aligned negative bias survives and carries S_NP. Generic-tau coherence
|S_gen|/Sum|C^NP| = 0.6–0.96: the phases are not random — they share a common negative
component. Structurally: **S_NP has a lower-order MAIN TERM (negative, ~c d^4 p^3), not
just an error bound.** [HEURISTIC] The natural candidate reading: the k=3 analog of the
exact k=2 sum-resonance overcount (R_2 = 2s^2 − s, whose −s is a uniform negative
correction on every resonant class — cf. Q3 of `verify_monodromy_w2_twist.py`); if so,
the sheaf leg should find it as a rank/multiplicity term in the Weil-II bookkeeping of
the aggregate sheaf, of size one full p below the diagonal — a sharper, decidable target
than "does the error cancel".

**F5 — convention robustness.** [MEASURED] Full-grid F_3 cross-check (p <= 257): Q4
off-sector sums vanish to 1e-15 (exact selection rule; on the line the off-sector
leakage is real and measured, |S_off|/|S_NP| up to ~1). Grid S_NP is also negative in
all 4 cases with |S_NP|/(d^4 p^{4.5}) = 0.37–0.57 — same sign and O(1) normalized size;
the grid window (p <= 257) is too short to resolve the decay slope, consistent with the
line data in the same window.

## 4. Honest limits

- All statements are IN-RANGE (p <= 4177, d <= 72, ~2 decades in p). A p^{-0.53} decay
  over a factor 57 in p is not mimicable by a constant or a single log (KEY drops 8x;
  slope stable across the band), but no asymptotic claim is licensed. n<=small licenses
  nothing beyond the stated window.
- The threshold convention is the corpus's dense-line object (`need = d^4 p^{3.5}`,
  §8.2). The full-grid check is qualitative (sign, O(1) size, exact Q4) at p <= 257 only.
- The single sign exception (2161,8) and the near-cancellation domain (2161,24,
  KEY=0.028) show O(1) scatter in c; c may drift slowly (4.6–10 in-range, no clear trend).
- Fixed-d ladders drift in rho as p grows; the cleanest threshold statement is the
  critical-band fit (0.72 <= rho <= 1.35, n=28), slope −0.528.
- This measurement does not prove d^4: it removes the "numerics cannot separate"
  blocker (they now can, with a sqrt(p) margin) and hands the sheaf leg two concrete,
  decidable targets: (i) bounded-conductor irreducibility of the shift sheaf off the
  wall subgroups (F1/F2), (ii) identification of the negative main term c d^4 p^3 (F4).

## 5. Status table

| item | status |
|---|---|
| factorization C_tau = Sum_t A A A; locus formula for P_tau | [THM, elementary] + machine-verified (I1–I5, 44/44 PASS) |
| generic-tau sqrt cancellation (KMS saving), A-level and C-level | [MEASURED] r_A 0.65–0.81; med_gen = O(1)·d^{1.4}p^{3.4} |
| degenerate locus = 3 wall subgroups, Theta(d), p-independent | [MEASURED] 100% on-wall, all domains; activates at rho <~ 1 |
| S_NP global law d^{3.97}p^{3.00}, R^2 0.995; S_NP < 0 (41/42) | [MEASURED] |
| threshold: KEY ~ p^{-0.53} on critical line — BELOW d^4 p^{7/2} | [MEASURED, in-range p<=4177] — corpus "no margin" superseded |
| d^5 p^{7/2} | EXCLUDED in-range (by ~p at criticality) |
| S_NP has a negative main term (bias-dominated aggregate) | [MEASURED]; k=2-overcount reading [HEURISTIC] |
| proof of d^4 (the Lemma-X / KMS sheaf computation) | [OPEN] — unchanged; targets sharpened for the sheaf leg |
