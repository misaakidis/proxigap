# C1 directions review + brainstorm (judged)

*2026-07-23, machine-algebra thread, answering the user: "review the directions of
the parallel agent trying to pin down our conjecture and brainstorm." 6-agent
workflow (wf_584bb269-19f: 4 Opus review lanes + consistency judge + ranking judge,
BOTH APPROVED with corrections, all bound here ⊳). This is a REVIEW note by the
crystalware-thread agent; items marked HANDOFF belong to the parallel C1 agent's
in-flight files and are deliberately NOT written by this thread to avoid collision.*

## 0. State of C1 (verified consistent across the corpus)

OPEN, unchanged this session — and the corpus is internally consistent: annealed
benchmark [THM, Lean, sorry-free]; fixed-word slice [THM] (T1 frozen strip +
Pascal, deployed prime ~2^200 above threshold); the residual is exactly the
high-degree / moving-cluster object |Γ| = sporadic N̄ = max_z over ~p² fibres —
one factor log n (mean → max). "Maximally cornered" fully retracted everywhere;
fold route consistently scoped to the foreclosed reduction subspace; N̄ convention
consistently applied. ⊳ One stale flag corrected: the |F|-blowup-vs-sporadic
question is RESOLVED (LineKernel = post-split sporadic count, verified at source);
residuals are only the one-line cluster_count wording fix and the genuinely
distinct open question of blowup-absence on the open family e_o.

## 1. The status table (definitive, judge-spot-checked)

DEAD [THM-negative]: moment/MGF family (poly needs r = Ω(n) moments = the full
worst case); fold/RG descent class; ℓ²/spectral (2^{n/4} floor); global Fourier
(vacuous, ~2350× short); RS-locator per-prime (vacuous past UD); random
self-reduction (no transitive group); single-pole deep holes (exact (x−a)-twist
collapse). FORECLOSED [DERIV]: spin-glass concentration; the structure-preserving
reduction subspace (shortening ∪ fold; overshoot identity 2δ_J−δ_J² = 1−ρ).
RETRACTED: borrow-Jo's-engine; Track-3 growth-law; two-constraint spectral;
the fabricated n=256 numbers (caught by judges). ANALOGY-ONLY closed: MIPT (four
breakages); replica-overlap (downgraded); GFA no-glass (predictor, fenced).
LIVE: (1) degree-6 character-SDP; (2) big-monodromy Layer-2 (diagonal [2]-descent
half [THM] — A0(5) + V₋₁ distinctness, Goursat ⇒ SL₂×SL₂ preserved, d-uniform;
joint/κ-uniform half OPEN at the √p wall). PENDING-measurement: native-scale
sporadic N̄ (flat α = 0.000, n ≤ 64 — cannot separate poly from O(1)).
OPEN vehicles: subgroup Vinogradov; Stepanov dim ≥ 2.

## 2. The two headline findings of this review

**(A) SDP-3 level 3 has NEVER LANDED.** Verified against artifacts by both judges:
sdp3_decisive_results.json holds only level-1 (both primes 8008.169 = ceiling,
vacuous — correct-relaxation floor confirmed); the decisive driver's log ends
mid-p97-level-2; no solver is running; level-2 values (6208/7138, gas-scale,
DEATH-BLIND) exist only in the 2026-07-21 note — single provenance. The cheapest
decisive move on the whole board is a RESUME of run_sdp3_decisive.py: ⊳ re-land
level 2 at both primes (second provenance for death-blindness — do not skip via
checkpoint), then level 3 (Nb=697, ~hours of CPU), plus the CODED-BUT-NEVER-RUN
oracle_S bracket. Decision semantics, pre-registered: p=97 DROP while p=17 stays
gas = first sighting that positivity does arithmetic work (then n=32 re-run +
multi-z before leaning; even then proof-only at deployment — quasipoly matrix);
NO-DROP + oracle-high = the last INSTANTIABLE positivity channel closes
permanently (the route survives only as the proof-only complex Hermitian object).
Escalation is oracle / n=32 / complex basis — NOT level 4 (beyond enabling degree,
buys nothing).

**(B) The m ≥ 2 deep-hole "open door" is DOWNGRADED.** A third reduction — one
line of algebra, independently re-verified by both judges: V = ∏(x−a_i) is
nonvanishing on μ_n hence a Hamming isometry, deg(V·f) ≤ m+k−1 and deg V′ ≤ m−1,
so the combination line embeds in the STANDARD code RS_{<m+k}, injectively in z.
Fixed-m combinations are therefore C1-for-RS_{<m+k} — a [THM] sector at
deployment (the strip sits far inside RS_{<m+k}'s frozen strip). Residual OPEN:
(i) a width-m capacity sliver disjoint from deployment; (ii) generic m ~ √(nk),
where the object IS the gated C1 object itself. Every structured tuning is now a
pincer: m=1 collapses; fixed m embeds; resonant poles (x^m−c) land on the
block-full binomial condensate (O(1)); generic middle-m = C1 proper. The genuinely
open counterexample object is the BLOCK-FREE super-poly fibre — and deep-hole
combinations provably cannot reach it. ⊳ HANDOFF (parallel agent): the pending
notes/deep_hole_combinations.md must record the embedding lemma as the third
reduction, mark judge_deep_hole F2 superseded on this point, re-run and BANK the
PART A output (no artifact exists in experiments/ — the 200/200 check is currently
unbanked), and report BOTH |Γ| and N̄ (PART B currently reports |Γ| only; the
"N̄ = |Γ|" conflation in the note must be split).

## 3. Counterexample side: verdict

Exhausted at accessible scale for every structured tuning. ⊳ The GFA
competing-orderings note missed the INTERNAL competitor: mixed-radix n, where G1
gives Λ₀ = Θ(n) vs O(1) pure-2-power — ⊳ judged a TEST of the GFA predictor
(near-degenerate coset competition), NOT a glass signature (Θ(n) is poly,
C1-consistent); the no-glass claim is sharply conditional on n = 2^k and the
pending verdict note should say so. Next sweep (ranked #3): resonant middle-m
strip-interior + mixed-radix n=48 control — ⊳ with corrected parameters: for
n=128, k=3 the Johnson agreement radius is √(nk) ≈ 19.6 (not ≈16), so m=16 may be
vacuous at k=3; add k=2 cells or drop to m=8; verify the interior window is ≥3
integers wide before sizing p.

## 4. Brainstorm verdicts (foreclosure-scanned)

- **(i) Chart stratification** — real but bounded: C1-noble (the two columns)
  suffices for every deployment; the p-dependence is pinned exactly (Λ₀ =
  C(B,⌊B/2⌋) p-independent; strip reach = isotope-level via log p; the exceptional
  blowup provably NOT a congruence on p). But f=1 is the HARD locus (T3 rank
  collapse), so the core is isotope-stratified — stratification scopes, does not
  ease. ⊳ Correction bound: "all exceptionals are p≡1 mod 32" is definitionally
  forced by the census construction (mined where μ_32 ⊂ F_p^×); the real open
  check is whether exceptionals occur at f ≥ 2. Deliverable: a cheap assembly note
  (ranked #5) + the f≥2 check at n=32.
- **(ii) Haar/Chebotarev intermediate** — SURVIVES the foreclosure scan (judge:
  different quantifier from dead concentration — exceptional-set size over the
  ensemble, not variance at fixed prime; and not annealed-in-disguise — Markov
  over primes yields a quenched all-but-exceptional-p statement, exactly the
  concession C1's own statement permits). Its concrete realization is Angle A.
- **Angle A — heights-incidence sieve (new; absent from the map): ranked #2.**
  Σ_p Γ(p) ≤ Σ_S ω(R(S)) ≤ T(n,w) finite (char-0 non-collision ⇒ R(S) ≠ 0 fixed
  integer; T1 archimedean height ceiling) ⇒ density-0 exceptional prime set per
  column by Markov. ⊳ Judged down from "cheapest real proof": (a) MUST first
  reconcile with avg_over_p_gcd_attempt.md — the same cross-prime shape on the
  neighboring w=2 object was adjudicated CIRCULAR (the norm/embedding relaxation
  loses exactly φ(n), measured ratio 8 = φ(16); Σ log gcd small-prime-dominated,
  off by n²); does the resultant version evade the φ(n) relaxation? (b) The
  deliverable is density-0 EXISTENCE only — no classification, no certificate for
  the deployed prime; T ~ 2^n permits exp(n) exceptional primes at fixed n, so the
  statement is silent at the deployed ~2^200 prime (where a stronger banked
  fixed-word statement already exists). First step stands: match Σ_S ω(R(S))
  against measured exceptional counts at n=16, 32; the |Γ|-as-resultant-count
  expression gap is the real work.
- **Angle B — Wan generic-Newton-polygon / Hasse–Witt discriminator (new):
  ranked #7.** The formal route to the discriminator connection lemma (the
  measured 2^a·p^{⌈w/2⌉} as a first slope); first computation: identify the
  collision family as Dwork/Adolphson–Sperber at n=16, check the slope. Kill:
  ordinary polygon. Note the standalone discriminator route (iii) is
  object-mismatched — measured on the fixed-word condensate, now [THM] — and only
  lives through A/B.
- **(iv) Jo-at-every-rung — a clean NEGATIVE, ⊳ with both walls stated:** (1)
  rung-internal — constant width needs h_r = Θ(n_r) where Jo's transfer is
  r^{Θ(h)} (exponential); (2) the mandatory rung-to-top lift IS inside the
  foreclosed reduction subspace (the overshoot identity is rate- and scale-free,
  applies per rung). The "never triggers the overshoot" clause is dropped. Value:
  clarifies that the wall is Jo-internal, not transport.
- **Angle C — MSS/restricted invertibility:** likely vacuous (archimedean vs
  p-adic mismatch, same as the dead ℓ² route); cheap to test, low yield.

## 5. The committed ranking (ranking judge)

1. **SDP-3 resume** (re-land L2 both primes → L3 → oracle bracket) — hours of CPU,
   fully decidable, maximally informative on failure.
2. **Angle A first step** — with the mandatory avg_over_p_gcd reconciliation.
3. **Resonant middle-m + mixed-radix n=48 control** — corrected parameters;
   closes the last structured tuning and first-tests the GFA criterion.
4. **Layer-2 conductor diagnostic** — conductor of the 2κ-fold tensor vs κ at
   small d; exponential answer kills the #2 vehicle (cheap, high info). The joint
   half itself stays a standing open-math flag, not a next move.
5. **Chart-stratification assembly note** + the f≥2 exceptional-support check —
   the crystalware thread's supporting move.
6. **Lean insurance**: close NormPerRung's proof_wanted (zero P(move C1), but
   three closures now rest on the audited paper proof).
7. **Angle B** (Wan/Hasse–Witt).

Balance check (judge): the program is now proof-side-heavy and that is CORRECT —
the counterexample side is structurally exhausted at accessible scale; evidence
discipline held (n ≤ 64 licenses nothing asymptotic; the one fabrication was
caught and stays retracted).

## Provenance

Workflow wf_584bb269-19f (6 agents, ~826k tokens; both judges approved). All
statuses verified against primary notes and artifacts, not commit messages: map
note, FLAGSHIP §6/§7/§9, self_averaging_gate, fold_as_shortening + judge,
deep_hole_counterexample_attempt + judge, mipt probe, natural_crystal §1.6,
jo_1432_fulltext_audit, layer2/a0/V₋₁ notes, sdp3 driver + json + log,
open_family_gamma.py, deep_hole_combinations.py, LineDecoding.lean,
avg_over_p_gcd_attempt.md, pte_discriminator notes, periodic-table notes (chart
facts). HANDOFF items in §2(B)/§3 are the parallel agent's to land in its pending
verdict note.
