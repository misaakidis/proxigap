# C1 next moves, executed: Angle A survives (capped); f≥2 exceptionals EXIST

*2026-07-23, machine-algebra thread. Execution of the C1 review's committed ranking
items 2 and 5 (notes/c1_directions_review_and_brainstorm.md §5), workflow
wf_2a690104-61b: two Opus lanes + verification judge (APPROVED, sound-with-
corrections; judge independently REPLICATED both lanes' definitional cores). Judge
corrections bound here ⊳. Ranking item 1 (SDP-3 resume) runs in parallel:
level 2 re-landed both primes (second provenance banked, commit edef2a9);
level-3 p=97 solving at time of writing.*

## 1. Angle A (heights-incidence sieve) — SURVIVES first contact, at its cap

Artifacts: experiments/heights_incidence_angleA.py + _out.txt (banked; resultant
machinery [EXACT], validated vs sympy on 120 configs; census reproduced to the
integer — 1249→608 pairs, 1217/2113/2273→32; monoprime signatures v_p = 2 exactly:
2⁵·1249², 2¹³·1217², 2⁶·2113², 2⁵·2273²).

**Death #1 (φ(n) relaxation): PRESENT but DEFANGED [MEASURED + DERIV].** The
resultant is exactly Galois-invariant (verified over all 16 units of (ℤ/32)^×),
so the norm-relaxed/fixed-embedding ratio is 16.0 = φ(32) on every family core —
the exact mirror of avg_over_p_gcd's 8 = φ(16). But unlike the gcd attempt (which
bounded Σexcess by φ(n)·Σexcess — circular), the RHS Σ_S ω(R(S)) here has an
INDEPENDENT archimedean handle: R(S) is a fixed nonzero integer with
|R(S)| ≤ (2k)^{n/4}, so the φ(n) is absorbed into the constant T, and
Σ_p Γ(p) ≤ T/log P_min is a genuine finite bound. ⊳ Judge correction bound: the
Thm L citation for R(S) ≠ 0 is DROPPED (char-0 zero-resultant configs exist at
both n — 238 at n=16; census 353 → R=0); the correct statement is the restriction
the computation implements: the sieve runs over the R ≠ 0 configs, which is
exactly the block-free char-0-non-collision stratum.

**Death #2 (small-prime swamp): does NOT recur [MEASURED].** The single full norm
is LARGE-prime dominated, opposite of the gcd: p<100 height-mass falls 58% (n=16,
exact) → 16% (n=32, sampled); at n=32, 71% of Σ v_p log p sits at p ≥ n², and 18%
of configs carry an accident-window prime. (Two n-points; no asymptotic claim.)

**The binding cap [MEASURED/DERIV].** Config space ~2^46, T(32,4) ~ 2^50 ≫ 2^n:
the finite bound permits exp(n) exceptional primes at fixed n — **density-0
EXISTENCE only**, silent at the deployed ~2^200 prime, strictly weaker than the
banked fixed-word [THM]. Angle A is a legitimate lemma-shape for C1's
"sparse exceptional family" clause, NOT a route to the missing log n.
Consistency: at n=16 only {17, 97, 113} host v_p(R) ≥ 2 (all sub-accident-scale);
accident-scale split primes host none — matches the census kill-test.
⊳ Open: the 2657 core (r=9) deferred for memory — run the chunked r=9 pass before
citing the monoprime law as 5/5.

## 2. The f≥2 check — EXCEPTIONALS OCCUR IN THE CIRCLE COLUMN [MEASURED, judged]

Artifacts: experiments/f2_exceptional_check.py + _out.txt (banked). Definitional
fork resolved from the corpus BEFORE running: N = Res(Φ₃₂, f_D) is p-agnostic; the
f=1 signature odd(N) = p² generalizes at f=2 to the DOUBLED valuation
v_q(N) ≥ f·⌈w/2⌉ = 4 (circle §2.1 + incomplete_splitting |Ū| = 2w) — an f=2
exceptional has signature q⁴, and ⊳ the judge verified the q⁴ floor extends to
all three f=2 residue classes {15, 17, 31} mod 32, beyond the p≡−1 case the
circle note treats.

**Result.** Pipeline validated on the f=1 flagship family (exact reproduction),
then the f=2 census over F_{q²}: **conspiracies at q = 17 (⊳ gas-capped sampled
counts: ~2894 events at v₄ + 356 at v₆ + 2 at v₈ — carry the CAPPED qualifier),
q = 31 (4 events, all v₄: 2⁷·31⁴, 2⁵·31⁴), q = 113 (2 events, v₄: 2²·113⁴)**;
zero at q = 47, 79, 127, 191, 223, 239, 241. Judge independently reproduced q=31
and q=113 exactly and confirmed q=47 empty.

**Consequences.**
- The census's "all exceptionals are p ≡ 1 mod 32" was a CONSTRUCTION ARTIFACT.
  Exceptionality is a TWO-noble-column phenomenon; corrected in a dated block on
  periodic_table_information_crystals.md. C1-noble (the deployment-sufficient
  restriction) must carry anomalies in BOTH extreme columns.
- ⊳ CEILING RE-SCOPED (judge, MEDIUM): the correct archimedean ceiling at
  k = |supp f_D| ≤ 16 is 32⁸ = 2⁴⁰ (the 2³² figure inherited a pre-existing
  constant slip in pte_discriminator §1 and is empirically falsified: measured
  |R| up to 2^34.9). True f=2 window: q ≤ 1024. STATUS: **WINDOW CLOSED
  EXHAUSTIVELY** — completion sweep (experiments/f2_ceiling_window_completion.py
  + _out.txt) ran ALL 19 f=2 primes in (260, 1024]: zero conspiracies at every
  one. Combined with the exhaustive q ≤ 260 census: **the f=2 exceptional family
  at n=32, w=4, k ≤ 8 is exactly {17, 31, 113}** [MEASURED, exhaustive over the
  ceiling-permitted window; k ≤ 8 scale fence unchanged].
- Deployment safety unchanged and non-asymptotic: M31 = 2³¹−1 ≫ 1024 at measured
  k ≤ 8; both noble columns are exceptional-free at deployed scale for measured k.
- The f=2 family is MORE valuation-rigid (q⁴ vs p²), hence confined to smaller
  primes — the arithmetic mirror of the f=1 family dying at 2273.

## 3. Chart-stratification assembly (lane 2 part 1, for the stratification note)

C1-noble = C1 restricted to p ≡ ±1 mod 2^k suffices for all deployments (f=1
registers + M31 via the circle transfer [THM] for list size). p-dependence pinned:
Λ₀ = C(B,⌊B/2⌋) p-independent [THM]; strip reach = isotope-level (log p);
exceptional membership provably NOT a congruence on p (pte §4). Honest cap intact:
f=1 is the HARD locus (T3: the missing log n IS the residue degree; everything
eases as f grows). Now sharpened by §2: the stratification's two-column scoping is
the right frame precisely BECAUSE each noble column carries its own anomaly family.

## 4. Standing items

- SDP-3 INTERIM (2026-07-23 ~20:10Z): **p97_L3 = 1990.493 LANDED** (checkpointed).
  Ladder at p=97 (death case, true Λ_max = 3): L1 8008 (ceiling) → L2 7136.7
  (0.89·ceiling, death-blind) → L3 1990.5 (0.25·ceiling) — the anchor-psd
  level-3 tightening does REAL work (3.6× drop, first sub-ceiling movement of
  the whole ladder) but the value is still ~660× the true count, NOT
  true-count scale. THE READ IS DIFFERENTIAL AND STILL PENDING: p17_L3
  (gas-alive, Λ_max = 5) is solving now — p17 staying high ⇒ positivity sees
  gas-death (the drop is arithmetic); p17 dropping comparably ⇒ level 3 is
  death-blind like level 2 (the drop is generic tightening) and the last
  instantiable positivity channel closes pending the oracle bracket. ⊳ Record metadata (full checkpoint): solve time 12642 s (~3.5 h),
  status = optimal_inaccurate (SCS reduced tolerance — carry the caveat; the 4×
  sub-ceiling gap is far beyond tolerance noise), driver's own flag
  dropped = True. ⊳ Provenance note: the container restarted ~21:16Z,
  killing the original p17_L3 solve and wiping the pip-installed solver (two
  re-invocations failed with EXC:cvxpy, recorded in the checkpoint as
  re-runnable value=None); cvxpy reinstalled and the driver restarted ~21:25Z —
  checkpoint integrity intact throughout (p97_L3 survived). No verdict until
  p17_L3 lands (expect ~3.5 h from restart); oracle bracket after.
- f=2 window completion sweep (running) → upgrades "sampled-empty" to exhaustive.
- De-gassed exact enumeration at q=17; chunked r=9 pass for the 2657 core.
- HANDOFF items to the parallel agent unchanged (review note §2B).

## Provenance

Workflow wf_2a690104-61b (3 agents, ~612k tokens; judge approved, replicated
cores: R = 2⁵·1249², Galois invariance all 16 units, B/W = 16.0, census 608 =
18·32+32; f=2 q=31/q=113 events exact). File hygiene verified: only lane-owned
files touched. Corpus anchors: avg_over_p_gcd_attempt.md, pte_bridge_and_pure_
products.md, blockfree_census_B4.md, circle_covered_strip_transfer.md,
incomplete_splitting_delineation.md, pte_discriminator_predictive_tests.md,
FLAGSHIP_PROOF_LEDGER.md, C1_convergence_and_bounds_map.md, periodic-table notes.
