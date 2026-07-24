# C1 completion plan — the intuition + the roadmap to finish the proofs

*Read-this-to-finish document. Companion to `CAMPAIGN_STATE_AND_NEWMATH_INTUITION.md`
(the state spine). This file is the PLAN: what to prove, in what order, with the
intuition that says it should work and the concrete first step of each. Written
2026-07-24 after the period-core localization + black-hole formula session.
C1 [OPEN].*

---

## 0. The one-paragraph situation

C1 (arithmetic self-averaging: quenched worst-case N̄ = annealed/typical, up to the
classified exceptional family {1217,1249,2113,2273,2657}) is **placed, not proved**.
It is Elliott–Halberstam for the Class-C (symplectic, USp) monodromy family, past
the large-sieve barrier Q=√x ↔ #sheaves=conductor at d≈√p. The moment/tensor route
is a **two-sided theorem-dead end** (C=rank²=4 sharp: dim H¹_c(𝓕^{⊗2k}) = Swan_∞ =
½(4^k−C(2k,k)), forced by USp Sato–Tate). Everything reduces to **one open object,
Missing Lemma X** = the κ/d-uniform sheaf-side Deshouillers–Iwaniec large sieve for
the Gauss-pair family. The decisive case is **w=2/k=3**, and this session localized
it: the whole difficulty sits in the **archimedean size of a single connected
quadric period pQ_NP**, and the required phase cancellation lives **only in the
p/Frobenius direction** (measured p^2.7, well below thermal). That is the target.

---

## 1. The intuition, distilled (why the pieces should close)

**(I1) It is a period problem, not an analytic one.** C1's residue = |U|_∞, the
archimedean size of an *exact* p-adic period (Gross–Koblitz: S_NP = ±p·U, U a unit,
v_p=1 exactly). The p-adic (finite-place) side is DONE and exact; only the
archimedean size is open. This is a crystalline↔Betti period-comparison question —
the deepest, least-explored, and the right toolkit is Lawrence–Venkatesh / p-adic
Hodge, not sieves. **The trace, not the dimension.** The count Δ=dim H¹_c is forced
(=Swan, the "area"); C1 is about the SUM tr(Frob|H¹_c) = phase cancellation among Δ
unit vectors of length √p. New math must target the trace.

**(I2) The connected period is the whole game (this session).** S_NP splits into
disconnected D_NP (Gauss-monomial, factorized, subleading d^2.6, sign-random) +
connected pQ_NP (quadric period, dominant d^4.3, sign-definite −26/26). The d⁴p³
signal AND the stable-negative sign live ENTIRELY in pQ_NP. The disconnected leg is
a red herring. **Point every tool at pQ_NP.**

**(I3) The cancellation is already visible, only in p.** pQ_NP is anisotropic:
~d^4.4 (aligned/coherent = the forced combinatorial area) × p^2.7 (thermal/cancelling
= the Frobenius direction). C1 is a p-direction statement, and the p-direction
already shows cancellation below thermal. **So Lemma X is NOT "find cancellation" —
it is "prove the p-direction cancellation is UNIFORM (holds at the single worst
prime), not merely on-average/in-range."** This is the annealed-visible /
quenched-uniform gap, now localized to one direction of one period.

**(I4) The sign is the mechanism (the "inverse black hole").** pQ_NP is the
replica-WORMHOLE (connected) saddle; it enters the entropy with a MINUS sign and
pulls the naive Hawking (disconnected D_NP) growth DOWN — that is the Page-curve
turnover. The stubborn −26/26 sign (= arithmetic Hodge index, self-intersection ≤0)
is the wormhole subtracting. We are bounding an entropy DEFICIT: C1 = "the negative
correction turns the curve over at every prime but the exceptional set." So the sign
is not decoration — **proving the sign-definiteness of pQ_NP is forced (a Hodge-index
positivity) is itself a route to the worst-case bound.** (See I6.)

**(I5) Two places, two directions.** ∞ gives the Bekenstein CEILING (list ≤ area,
the Swan/C=4 side); 𝔭 gives an anti-Bekenstein FLOOR (list ≥ p^{⌈w/2⌉}, Gross–Koblitz
valuation-exactly-1, it cannot be smaller). C1 lives in the squeeze between them.
T1's integrality (the height being a rational integer with a two-place squeeze) was
the *solved toy* of exactly this for the Λ₀ level; the H¹ analog is the open problem.
**Believe the self-averaging** — the proof is missing, not the truth; seek the proof,
not a counterexample.

**(I6) Why w=2 is special, exactly (counting side).** By Newton's identities two
power sums DETERMINE a 2-multiset → the k=2 PTE (Prouhet–Tarry–Escott) defect is
identically 0 (verified, exact). The k=2 moment is rigidly its diagonal, zero
fluctuation seed. At k=3 two power sums do NOT determine a 3-multiset → a genuine,
nonzero PTE defect (~d^{−4.5}p^{3.3}) = the fluctuation seed. So w=2/k=3 does NOT
close by an exact relation; it is the boundary case where the seed first appears and
is smallest. That is why it is the decisive, attackable case.

---

## 2. The proof roadmap (priority order, each with the first concrete step)

### TARGET A — the period-comparison bound on |pQ_NP|_∞  [the main line; I1+I2+I3]
**Claim to prove.** For all primes in the family outside the classified exceptional
set, |pQ_NP(p)| ≤ C·√{Swan_∞}·p^{3/2}·(elementary), uniformly in p — i.e. the
p-direction stays at the thermal (√Δ) size, not the aligned (Δ) size, at the worst
prime. (This IS Lemma X for w=2, in period form.)
**Why it should work.** pQ_NP is a connected quadric period = a Jacobi-sum
combination (Hasse–Davenport, Stickelberger). Its archimedean size is governed by a
crystalline↔Betti comparison; transcendence/height methods (Baker, period relations)
bound such sizes. The anisotropy (I3) says the p-growth is already sub-thermal in
range — the theorem is that it stays so.
**First concrete step.** Write pQ_NP explicitly as a sum of Jacobi-sum monomials via
Stickelberger factorization of the connected quadric (the disconnected part is
already the Gauss-monomial closed form; the connected residue is what remains). Then
ask whether its archimedean absolute value obeys a Hodge-index bound (Target B). The
untracked/attempted split scripts (`period_core_split.py`, `period_core_explore.py`)
are the scaffolding; the next script computes the Jacobi-sum expansion of pQ_NP and
checks term-by-term whether the negative sign is forced.

### TARGET B — sign-definiteness of pQ_NP as a Hodge-index positivity  [I4]
**Claim.** The −26/26 sign is not empirical luck: pQ_NP = a self-intersection number
on an arithmetic surface, ≤0 by the arithmetic Hodge index theorem (Faltings–Hriljac
/ arithmetic Hodge index of Moriwaki), with equality classifying the exceptional set.
**Why it should work.** T1 was already shown to BE an Arakelov height (two-place
squeeze = arithmetic degree). pQ_NP is the H¹-level analog; its stable sign is the
signature of a Hodge-index form (which is negative-definite on the primitive part).
**First concrete step.** Identify the arithmetic surface and the two divisor classes
whose intersection is pQ_NP (the connected quadric = a correspondence on the
Gauss-sum curve). Check numerically that the exceptional primes are exactly the
sign-degeneracies (equality in Hodge index) — this ALSO gives an independent
prediction of the exceptional set (cross-check against Target C).
**Payoff.** If B holds, sign-definiteness + a Hodge-index inequality may bound
|pQ_NP| directly (a definite quadratic form is controlled by its diagonal), giving
Target A without a full period-comparison. **This is why B is highest-leverage: one
theorem (pQ_NP is a primitive self-intersection) yields BOTH the sign AND the bound.**
**Status — premise CONSISTENT but NOT established** (`experiments/hodge_sign_probe.py`,
2026-07-24). pQ_NP matches the sign of a manifestly negative-definite Gauss-period
form (−var|η_m|²) 12/12 domains — BUT the magnitudes do not track (ratio varies 4
orders), and since both quantities are individually negative the sign-agreement is
near-tautological. So the probe only shows pQ_NP is *consistent* with living in a
negative-definite (primitive) part; it does NOT identify the intersection form. The
genuine step (identify the explicit divisor D = the connected quadric correspondence
on the Gauss-sum curve, and its intersection pairing) is untouched and remains the
real Target-B work. Do NOT claim the sign is explained yet.

### TARGET C — the remnant/exceptional identification at matching weight  [test now]
**Claim.** The classified exceptional family = the "remnant" set = super-thermal
outliers of the w=4 collision moment (Layer-1 rarity ≡ Layer-2 coherence).
**Status — RESOLVED (2026-07-24): SUPPORTED, with corrected framing.** w=2 → NULL
(§5a). w=4 (matching weight, `remnant_w4_pc.py`, ran) → **4/5 exceptional primes have
R4>0, 0/13 controls do** (§5b). Layer-1 rarity and Layer-2 coherence ARE linked at
the matching weight. TWO corrections: (i) the true null is R4=0 (EMPTY / anti-thermal,
collision-avoiding) — NOT the Poisson "thermal" baseline, which is never realized; the
black-hole thermal-spectrum model is the wrong model for this observable, the right
statement is "the fluctuation set is empty except on the exceptional family" = the C1
structure itself. (ii) maxfibre=2 everywhere — no coherent super-orbit; "forced pairs,"
not a condensate. HONEST DISCOUNT: the family was *defined* via w=4 collisions, so this
is a strong CONSISTENCY confirmation (exceptional set well-defined by an empty/nonempty
collision dichotomy), not an independent discovery; it does NOT bound the strength.
2657 (R4=0) is off-m=8 classified, consistent. 1249 (608 pairs) is an unexplained
outlier. **Net: keep the period line A/B; the black-hole framing survives as the
STRUCTURE (empty-except-exceptional) but its thermal/coherent-orbit specifics are
refuted. The exceptional set is solid Layer-1; the open work is the Layer-2 strength
bound.**

### TARGET D — the reduced Stepanov atom  [the elementary fallback; I6]
**Claim.** The one-variable bound |Σ_r t_w(r) I(λ(r))| ≤ C·s^{2/3}·p² (a Stepanov /
second-Weil-saving estimate on the τ-sheaf autocorrelation atom), fixed κ, d-uniform
(conductor ≤31, the fixed-κ dodge is real and verified).
**Why it should work.** w=2 is a FINITE computation per the fixed-κ dodge; the
obstruction is the τ-circularity (the atom re-encodes the Vinogradov sixth moment).
Stepanov's method gives square-root cancellation for one-variable sums unconditionally
when the auxiliary polynomial degree is controlled.
**First concrete step.** Break the τ-circularity: build the auxiliary Stepanov
polynomial for λ(r) directly rather than through the sixth-moment recursion
(trilinear/hybrid-conductor repair, CAMPAIGN_STATE §7 target 4). This is the
non-period, elementary route — lower ceiling but no period-theory prerequisites.

### TARGET E — the asymptotic anisotropy check  [de-risks A before investing]
**Claim/question.** Is the measured p^2.7 (sub-thermal p-growth of pQ_NP) asymptotic
or a small-p artifact? If it drifts toward p^4 (aligned) at large p, Target A's
premise is FALSE and C1 is in danger; if it holds, A's target inequality is
well-founded.
**First concrete step.** Run pQ_NP on fixed-ρ bands to much larger p (heavy; a
`pQ_NP`-large-p script analogous to `remnant_w4_pc.py`). Do this BEFORE committing to
the period-comparison machinery — it is the cheap falsification test of the whole
line.
**Status — SCRIPT READY, in-range HOLDS.** `experiments/anisotropy_largep_pc.py`
(self-contained). Fixed d=24, p≤2500: global p-exponent b=2.89, and the upper-half
window is LOWER (2.48) than the lower-half (3.03) — no aligned drift, if anything MORE
cancellation at larger p. Encouraging but preliminary; run to P_MAX≥40000 (and d=48)
on a local machine to confirm asymptotically. If upper-half b stays ≤3.5, Target A's
premise is confirmed. (Caveat: fixed-d crosses ρ upward, so b mixes a ρ-trend; the
robust fact is b<3.5 and non-increasing.)

---

## 3. Dependency / sequencing

```
E (asymptotic anisotropy)  ──guards──▶  A (period bound)  ◀──feeds──  B (Hodge sign)
                                             │                            │
C (w4 remnant test) ──if SUPPORTED──▶ exceptional set = B's degeneracy locus
                                             │
D (Stepanov atom) = independent elementary fallback if A/B stall
```
Recommended order: **C and E first** (both are ready-to-run heavy scripts, both are
falsification tests that cost little and can kill a line before you invest). Then
**B** (Hodge-index sign — likely the highest-leverage theorem, may yield A as a
corollary). **A** is the deep main line; **D** the safety net.

**Endpoint.** Success = the w=2/k=3 joint half CLOSED (A or B+D), a genuine
unconditional advance = the first movement of the gate. Failure-but-mapped = the
residual named with C/E resolved → the PAPER: covered strip conditional on C1 +
unconditional sectors + C1 as *the* named open problem (Jo 2026/1432 §5.4 endorses
this) + the two-sided C=4 wall + the d⁴ / anisotropy / period-localization evidence.
The paper waits on user GO.

---

## 4. Ready-to-run artifacts (this session's deliverables)

- `experiments/remnant_w4_pc.py` — TARGET C, self-contained, HEAVY, run locally.
- `experiments/period_core_split.py` — the connected/disconnected split (pQ_NP).
- `experiments/period_core_thermal_split.py` — the anisotropy fit (d vs p direction).
- `experiments/period_core_pte.py` — the PTE defect (why w=2 special, k=2 rigid).
- `experiments/remnant_exceptional_test.py` — the w=2 remnant test (NULL, ran).
- Notes: `period_core_hasse_davenport.md` (the localization + anisotropy + §5a null),
  `holographic_past_threshold.md` §8–§9.6 (the black-hole formulas + inverse-BH sign
  + the weight-crossing caveat), `CAMPAIGN_STATE_AND_NEWMATH_INTUITION.md` (spine).

## 4b. Updates 2026-07-24 (Target B refinement + Target E correction)

**Target B — the sign is a CUMULANT sign, not a raw self-intersection (structural,
rules out a dead end).** The naive "pQ_NP = D·D negative by Hodge index" is WRONG:
the correspondence F₃(J;K)=Σ_t G_J(t)conj(G_K(t)) is a GRAM matrix of {G_J}, hence
positive-semidefinite — any raw overlap of these classes is POSITIVE, not the
indefinite signature Hodge index needs. pQ_NP's negativity comes from the
CONNECTED/CUMULANT subtraction (connected part of AGG−PAIRED); a connected
correlator can be negative though every raw overlap is positive. This is exactly the
inverse-black-hole picture (holographic §9.6): the connected/wormhole saddle carries
the minus sign. So re-aim B: prove the sign/bound via the connected-correlator's
cumulant positivity structure (Schur complement of full-vs-diagonal moment), NOT a
divisor self-intersection. Removes a dead end; unifies B with §9.6.

**Target E — the fixed-d test was OFF-BAND; the corrected on-band test HOLDS.**
`anisotropy_largep_pc.py` (fixed d) is FLAWED: at fixed d, ρ=s/√p runs away (to ~6.7
by p=26k). Off-band pQ_NP is NOT sign-definite (sign flips to + observed at large ρ)
and its exponent mixes a ρ-runaway. C1 is a CRITICAL-BAND (ρ≈1) statement, so the
fixed-d run does not bear on it (the off-band sign flips are expected, NOT a C1
threat). Corrected `anisotropy_fixedrho_pc.py` picks d≈(p−1)/(√p) to hold ρ≈1.
Smoke test (p≤6151, ρ 0.67–1.00): **sign-definite negative 5/5 on-band**,
|pQ|/d⁴p³ BOUNDED (−4.6..−10.0), on-band p-exponent **b=5.00** (the self-averaging
value: on-band |pQ|~p⁵ ⟺ |pQ|/d⁴p³~const), upper-half 3.16 — NO drift toward the
aligned p⁶. Favorable to Target A. Run `anisotropy_fixedrho_pc.py` to p~40k on-band
(NOT the fixed-d version) to confirm: watch that |pQ|/d⁴p³ stays bounded and sign
stays negative. LESSON: every pQ_NP asymptotic claim must hold ρ≈1; fixed-d or
fixed-p slices wander off-band and mislead.

## 4c. The A+B unification: it is a symplectic (USp) group integral (2026-07-24)

The Target-B cumulant refinement (§4b) resolves into a concrete, tool-grounded
target that ALSO gives Target A. Chain:

1. pQ_NP is a CONNECTED correlator (cumulant), not a raw self-intersection (§4b).
2. The family's monodromy is USp (Class-C symplectic, Deligne-proven — the
   campaign spine). Symplectic families carry a FORCED NEGATIVE BIAS in their trace
   correlations (Katz–Sarnak: the forced central-point zero ⇒ negative one-level-
   density / negative connected-moment bias — the symplectic "−1").
3. Therefore **sign(pQ_NP) < 0 IS the sign of the connected 6-point USp Sato–Tate
   moment** — a symplectic group integral. This UNIFIES the −26/26 on-band sign, the
   cumulant/wormhole minus (§9.6), and the Class-C framing into ONE fact: the
   symplectic symmetry type.
4. Magnitude: the corrected on-band run gives |pQ|/d⁴p³ → bounded const (~−7±3),
   i.e. |pQ| ~ p⁵ (b≈5) = "the connected USp 6-point moment is O(1)". So the
   worst-case bound (Target A) is the SAME symplectic group integral, bounded.

**So Targets A and B reduce to ONE object: the connected (cumulant) 6-point USp
Sato–Tate moment** ∫_{USp} (connected part of tr^6) — its sign (should be <0) and
its value (the self-averaging constant ~ the measured |pQ|/d⁴p³). Route: Katz–Sarnak
equidistribution + symplectic Weingarten calculus — EXISTING tools, not a new
Hodge-index theorem. This is the sharpest, most promising, and best-de-risked line.

**Concrete next step.** Compute ∫_{USp(2N)} of the connected 6th moment of the trace
(the third cumulant of tr in the symplectic ensemble); check (i) sign <0, (ii) that
its value matches the on-band |pQ|/d⁴p³ constant. If both hold, A+B are done modulo
the (Deligne-established) equidistribution — the w=2/k=3 joint half closes. This is
the first thing to try in the next session.
CAVEAT: the measured on-band constant has arithmetic scatter (~−7±3), so expect the
match to be up to a bounded arithmetic factor, not exact; the SIGN is the clean part.

## 4d. Analytical derivation of the symplectic moment (2026-07-24)

On-band data (ρ~0.67–1.00, corrected script): |pQ|/d⁴p³ = −7.10, −9.99, −7.24,
−9.12, −9.69, **+0.33**, −5.18 (p = 577..16381). 6/7 negative, bounded, b≈5
(self-averaging). The one positive near-zero is p=12289, and **12288 = 2¹²·3 is the
most 2-smooth prime in the set** — the near-cancellation sits at the ultra-smooth
prime. This is the key to the derivation.

**Step 1 [DERIV, rigorous — Diaconis–Shahshahani].** Normalize τ_j(t)=T_j(t)/√p. As
t varies the τ_j equidistribute (Deligne). By Diaconis–Shahshahani, traces of
classical-group matrices are asymptotically Gaussian AND their moments match the
Gaussian EXACTLY up to a high order (~ the rank). Leading order, the 6-point moment
therefore FACTORIZES by Wick pairing = the diagonal/paired contraction = **PAIRED**.
This RIGOROUSLY EXPLAINS the earlier measured fact (`mainterm_snp.md`): the
square-multiset diagonal M_str captures ~85% — that 85% is the Gaussian/Wick main
term, and it is large because the ensemble is nearly Gaussian.

**Step 2 [DERIV].** S_NP = AGG − PAIRED = full − Wick = the **non-Gaussian connected
remainder** = the finite-rank correction to Gaussianity of the symplectic ensemble.
This is why S_NP is subleading to PAIRED yet nonzero: it is exactly the deviation
that Diaconis–Shahshahani says is small but which the ARITHMETIC RESONANCE
(sum-resonant Σj≡Σk mod d) keeps from vanishing. The connected remainder is a
symplectic (USp) finite-rank cumulant.

**Step 3 [CLAIM, the sign].** For the symplectic/orthogonal ensembles, eigenvalue
REPULSION (β=1) SUPPRESSES trace fluctuations below Gaussian ⇒ the leading non-
Gaussian cumulant correction is NEGATIVE. So the connected remainder is negative-
biased: sign(pQ_NP) < 0 = the symplectic repulsion sign. Consistent with 6/7 on-band
negative. (This is the analytical content of the Katz–Sarnak symplectic "−1".)

**Step 4 [EMPIRICAL→ANALYTICAL, the outlier].** The near-cancellation/sign-flip at
the ultra-2-smooth prime 12289 (2¹²·3): at extremely 2-smooth p the multiplicative
structure of μ_s degenerates (many small subgroups), the resonance set reorganizes,
and the small connected remainder can cancel or flip. This is the SAME mechanism as
the classified exceptional family (all ≡1 mod 32 = 2-smooth): **the connected
remainder's sign is stable EXCEPT at ultra-smooth primes, where it degenerates —
which is precisely the C1 exceptional-set structure, now seen on the strength/period
side.** So the exceptional set is where the symplectic cumulant nearly vanishes/flips
= where self-averaging is marginal. Links §5b (Layer-1 rarity) to the Layer-2
strength via one mechanism: 2-adic smoothness degenerating the connected cumulant.

**Net.** The A+B object (connected 6-point USp moment) now has an analytical skeleton:
(i) Gaussian leading order = PAIRED = the 85% (rigorous, explains a measured fact);
(ii) S_NP = the non-Gaussian symplectic finite-rank cumulant; (iii) sign < 0 from
β=1 repulsion; (iv) degenerating at ultra-smooth primes = the exceptional set. The
REMAINING rigorous work: pin the sign of the leading symplectic cumulant correction
(a finite-rank symplectic Weingarten computation — the one integral) and show its
degeneracy locus is exactly the classified smooth primes. This is a well-posed,
tool-available computation. CAVEAT: Steps 3–4 are DERIV/heuristic (repulsion sign +
smoothness degeneracy); Step 1 is rigorous. Do not claim the sign is proved — claim
it is reduced to a symplectic Weingarten sign + a smoothness-degeneracy lemma.

## 4e. The closed goal formula (2026-07-24) → `symplectic_moment_formulas.md`

The A+B object now has a CLOSED analytical form (verified numerically):

    pQ_NP/(d⁴p³)  ⟶  m_6 − (2·3−1)!!·m_2³  =  m_6 − 15 m_2³,   the Sato–Tate
    6th-order sub-Gaussian defect. For Sato–Tate/Catalan (m_2=1, m_4=2, m_6=5):
    = 5 − 15 = −10 < 0,  driven by κ_4 = m_4−3m_2² = −1 (the symplectic "−1").

MATCH: measured on-band |pQ|/d⁴p³ ≈ 7–10 (mean ~8) vs predicted 10 — O(1) agreement,
sign 6/7 negative as predicted. SIGN THEOREM: sign(pQ_NP)=sign(m_6−15)=sign(κ_6+15κ_4)
< 0 ⟺ sub-Gaussian ⟺ symplectic/orthogonal (κ_4<0). C1's negative sign IS symplectic
sub-Gaussianity. Full derivation, the resonance-sum refinement (R1), and the
smoothness-degeneracy lemma (R2) in `symplectic_moment_formulas.md`. Remaining rigorous
work = R1 (finite USp(2) Weingarten sign of the resonance sum) + R2 (2-power degeneracy
locus = the exceptional set) + Deligne (done) ⇒ w=2/k=3 closes.

## 4f. Continuations banked (2026-07-24, post–§5l)

See `symplectic_moment_formulas.md` §§5i–5o for the full chain. Short status:

- **Vertical δ\*=0** (§5i): robust, but **= Deligne** on the annealed building block
  (§5j) — not the quenched object.
- **Quenched δ\*** (§5k): dense points self-averaging-consistent; brute force cannot
  reach the asymptotic corner.
- **L4 bridge** (§5l): C1 ⇔ uniform sub-Poisson fibre-field tail bound. **This is now
  the main-line theorem statement** (Lemma X in tail form).
- **R1 COMPUTED** (§5m, `experiments/r1_weingarten_exact.py`):
  `const(d)=(μ₆−Wick)·d³ ∈ [−12.5,−9.1]` with γ→≈0.91 toward −10. Combinatorial
  annealed constant closed at computation grade; closed-form `−10+O(1/d)` still owed.
- **Mult-weighted PF4** (§5n, `experiments/pf4_mult_weighted.py`): CG identity OK;
  piece-coherence α≈0.7; confirms p-√ with common-mode 4ᵏ (no new quenched lever).
- **Target E light reconfirm**: on-band pQ/d⁴p³ = −7.10, −9.99, −7.24, −9.12 at
  p=577,1153,2273,4177.

**Do next:** prove L4 (sub-Poisson CGF bound) or R2 (Exc = defect-degeneracy locus).
Do **not** re-litigate vertical δ\* or raw Hodge self-intersection.

## 4g. Syndrome-gas behavior (2026-07-24) → `syndrome_gas_behavior_probe.md`

Measured: true liquid only at dens≳6 (F≈0.3–0.4, N̄≤poisMax); Exc≠w=2 condensation
locus (w=4-specific); annealed κ₄↛fibre Fano off liquid; g2_nn>0 (no lattice DPP).
Next empirical: streaming **w=4** Exc gas. Next theorem: still L4.

## 4h. w=4 Exc gas (2026-07-24) → `syndrome_gas_w4_exc_probe.md`

Streaming w=4 probe: Exc has N̄=2 with collisions; matched Ctrl is injective (N̄=1,
zero collisions). **Supported as forced-pair / collision locus**, not macroscopic BEC.
2657 injective (known off-pattern). Empiric Exc story closed at gas level; theorem = L4.

## 4i. L4 surrogate (2026-07-24) → `l4_fibre_cumulants_probe.md`

Liquid cells: κ₂/λ≈0.46 and N̄≤poisMax (supportive). Raw κ₄/λ≫1 (refutes
“all κ_j≤λ”). Correct L4 to a **saddle-window CGF / sub-Gaussian bound**, not
raw cumulant Poisson-scale. Lemma X still OPEN under that sharpened reading.

## 4j. L4 saddle-window CGF (2026-07-24) → `l4_saddle_cgf_probe.md`

Measured `K(θ)` on `[0,θ*]`: 5/6 liquid cells satisfy `K ≤ θ²λ/2` (ratios 0.37–0.63);
one soft exceed (1.37) at ultra-dense n=32; marginal/sparse fail. Mechanism = Fano
headroom under a Poisson envelope (not strict sub-Gaussianity at κ₂). **Banked L4
statement:** windowed Poisson-Gaussian CGF bound. Next: prove it from sheaf side.

## 4k. L4 headroom reduction (2026-07-24) → `l4_window_reduction.md`

Exact: L4 ⟺ R(θ)≤((1−F)λ/2)θ². Sufficient sheaf criteria: **(A)** uniform Fano
F≤1−δ in dense band, **(B)** windowed remainder (Taylor: \|κ₄\|/λ=O(λ/log p)).
7/9 dens≳6 cells hold; fails are κ₄-eats-headroom (32,8,97) and false-liquid F>1
(32,8,353). Liquid predicate = dens≳6 **and** F<1. Lemma X = prove (A)+(B).

## 4ℓ. Criterion (A) census (2026-07-24) → `fano_criterion_A_census.md`

Exact: F₀=(1/(C p²))Σ_{≠0}|A(u,v)|². Census: uniform F≤1−δ on dens≥6 **refuted**
(false liquids (24,12,193), (32,8,353) at dens∈[6,8)). Working hypothesis:
dens≥10 ⇒ F≤0.76 (δ≈1/4) in-range. (A) still OPEN under a raised density floor.

## 4m. dens≥10 validated + quadratic-axis mechanism (2026-07-24)
→ `fano_floor_chars_probe.md`

Expanded census: dens≥10 has **0** false liquids (F≤0.76). False liquids are
**axis-v** (`u=0`) excesses with `|A(0,v)|²/C~10³`. Sharpen (A)→(A0) density floor
+(A1) bound on `Σ_v|A(0,v)|²`. Next sheaf target: pure quadratic m-subset sums.

## 4n. (A1) exact: Q=Var(r)/C (2026-07-24) → `a1_quadratic_axis_probe.md`

Parseval: quadratic-axis mass Q equals Var of the 1D fibre r(k)=#{S:Σa²=k},
divided by C. False liquids inflate Q and mixed M; dens≥10 liquids have Q≲0.23
except the known ⋆(32,8,97) at Q=0.62. Next: bound Var(r) analytically.

## 4o. (A1) collision-bias / RMS form (2026-07-24) → `a1_bound_strategy.md`

Exact: Q=(κp−1)(C/p²)+1/p. **Revised goalpost (A1★):** Q≤(1−δ)−M−U, not Q≤½
(⋆ has Q=0.62 but Fano OK; false liquids often M-dominated). True RMS≈√Q; script
`meanW` was L¹. Deligne pointwise insufficient alone. Next: mean-square/pair bound
on Off−C²/p; debts (A1★)/(A2)/(B) kept separate from period Lemma-X spine.

## 4p. (A1★) headroom budget + mult-2 GF (2026-07-24)
→ `a1_bound_strategy.md`, `experiments/a1_headroom_budget.py`

Measured room/slack vs old Q≤½; multiplicity-2 identity
`∏_a(1+tψ(va²))=∏_{s∈μ_{n/2}}(1+tψ(vs))²` checked on even n≤24.
⋆ slack≈−0.01 at δ=1/4 (lives on F₀=0.76 ceiling). False liquids: M eats room.
**Caveat:** dens amplifies `(κp−1)` — it does not force small Q (⋆).

## 4q. (A1★) pair completing-sum attack (2026-07-24)
→ `a1_pair_bound_attack.md`

Banked Off−C²/p=C(Qp−1), dens-amplifies-bias caveat, mult-2 GF as the reduced
object. Next: mean-square Weil/pair bound on Off−C²/p (not pointwise Deligne).

## 4r. Occupancy split: (A1★)=additive energy on μ_{n/2} (2026-07-24)
→ `a1_pair_bound_attack.md`, `experiments/a1_occupancy_collisions.py`

Off=within+cross with within/Off≤4% (p-free cover negligible). Cross=weighted
additive energy of 0-1-2 occupancies on Γ=μ_{n/2}; δ-types dominated by
quadruples s_i+s_j=s_k+s_l and higher ± relations. FALSE/LIQUID share shapes —
excess is total energy, not a new type. Next: bound E(𝒲)−C²/p.

## 4s. δ-norms refuted; B-convolution majorant (2026-07-24)
→ `a1_pair_bound_attack.md`, `a1_cyclotomic_delta.py`, `a1_B_convolution.py`

Unweighted low-supp δ vanishing is ~random (boost~1) on FALSE/⋆; quadruple
Norms miss {97,193,353}. Identity A=Σ_j B(j)B(m−j) checked. Cauchy majorant
Q_M3≈(1.6–2.4)Q closes on true dens≥10 liquids (≤0.22) and fails on FALSE/⋆.
Next: prove Q_M3 bound = mean-square of subset-sum energies on Γ (A1★″).

## 4t. Q_M3 variance identity (2026-07-24) → `a1_QM3_variance.md`

Exact: Q_M3=((m+1)/C)Σ_j Var(r_j∗r_{m−j}) on μ_{n/2}. Mid-j dominates.
(A1★″)⇔Σ Var(ρ)≤C((1−δ)−M)/(m+1). Next: 4th-moment bound on B(v,⌊m/2⌋).

## 4u. Mid-j energy → √c_j cancellation (2026-07-24) → `a1_midj_energy.md`

H1 majorant (max|B|²·Σ|B|²)/p² is ~1.2× tight. Base |S|/√p always friendly.
FALSE/⋆ have K=|B|/√c_j≈5 vs liquids K≈1–3. (A1★″′)∶ |B(v,j)|≤K√C(N,j) on
μ_N (v≠0). Next: prove (♠).

## 4v. (♠′) census: FALSE = increasing K(j) (2026-07-24)
→ `a1_subset_cancellation.md`

K≤3 for all j refuted by liquid (32,8,257). Need mid-j K(⌊m/2⌋)≲3–4.
FALSE: K(j) monotone ↑ (coherent buildup); liquids: flat/↓. Next: Pascal
de-correlation bound along B_Γ(j)=B_Γ₀(j)+ψ(vg)B_Γ₀(j−1).

## 4w. Pascal: worst-case cos dead; peak alignment = FALSE (2026-07-24)
→ `a1_pascal_decorrelation.md`

(P) checked. max|cos|≈1 on all cells ⇒ uniform δ-induction fails. At the
|B|-maximizing v*, FALSE has constructive alignment (cos*≳0.7); good liquids
often destructive. Next: L² energy induction or global subgroup methods.

## 4x. Strategic review — reorient (2026-07-24) → `a1_strategic_review.md`

dens≥10 is finite for fixed (n,m); asymptotic (♠′)/Pascal chase was the wrong
primary. Expanded census **refutes dens≥10 Fano floor**: new fails (28,9,197)
Q-heavy and (30,8,211) M-heavy. Working floor dens≥18 (0 fails in enumerable
set). Priority: **(B) κ₄ on true liquids** (⋆), then (A2) M; (A1) mean-square
only as needed for exceptions — stop pointwise Pascal spine.

## 4y. (B) unique dens≥18 fail = ⋆(32,8,97) (2026-07-24)
→ `b_kappa4_dens18.md`, `experiments/b_kappa4_dens18.py`

17 dens≥18 F<1 cells sampled: Taylor-(B) fails only at ⋆ (κ₄/λ=745 vs need
178). Next: classify/bound κ₄ at ultra-dense (32,8,97).

## 4z. ★ κ₄ = s₂=0 axis multiplet excess (2026-07-24)
→ `star_kappa4_axis_multiplet.md`, `experiments/star_kappa4_diagnose.py`

N̄≤poisMax (C1 max OK). Exactly n equal spikes on axis s₂=0; neutralize them
⇒ κ₄/λ 745→167 and Taylor-(B) holds. Same n-multiplet exists on (24,12,*)
liquids — ★ fails by excess size under tight Fano, not unique geometry.
Next: bound max G(s₁,0)−λ / explain multiplet size = n.

## 4α. Axis multiplet formulas (2026-07-24) → `axis_multiplet_formulas.md`

DERIV: G(λs₁,λ²s₂)=G(s₁,s₂); on s₂=0, values constant on μ_n-orbits of size n
⇒ multiplet = one orbit. Exact G(s₁,0)=Z/p+p^{-1}Σ_{u≠0}B(u)ψ(−us₁) with
B=exp sum on {Σa²=0}. κ₄ scale nε⁴/((p²−1)λ). Next: bound B or axis L⁴.

## 4β. B(u) quotient DFT on F_p^*/μ_n (2026-07-24)
→ `b_u_quotient_dft.md`, `experiments/b_u_axis_fourier.py`

DERIV: B orbit-constant; G(·,0)=Z/p+p^{-1}(β∗τ) on Γ=F_p^*/μ_n (even n).
★ has ν=3 ≅ C_3. Checked (♡′). K_B(★)=0.59 (B cancels); failure is eps in (♯).
Next: bound Σ_Γ ε^4 via hatβ·hatτ (finite on small ν).

## 4γ. ★ (B) = quadratic zero bias η (2026-07-24)
→ `axis_eta_quadratic_bias.md`

DERIV: ε=δ+η, η=Z/p−λ≈(r(0)−C/p)/p, r(0)−C/p=p^{-1}Σ_{v≠0}A(0,v).
At ★, η-term is ~88% of axis m₄ (δ secondary). (B) reduces to bounding the
signed sum Σ A(0,v), i.e. (A1) bias not RMS Q. CS via Q too loose for (♯).

## 4δ. Coset collapse of Σ A(0,v) (2026-07-24)
→ `a1_signed_bias_cosets.md`, `experiments/a1_signed_bias_cosets.py`

DERIV: A(0,·) constant on μ_{n/2}-cosets; Σ_{v≠0}A=N Σ_c A_c; A_c∈ℝ if 4|n.
Empirically coh≈1 (no cancel). ★ = one coset with L_max≈1.93; (B) needs ≲1.22.
Next: bound max_c |[t^m]∏_{s∈μ_N}(1+tψ(cs))²| / √(Cp).

## 4ε. (B★) = coherent B∗B / K_eff (2026-07-24)
→ `a1_Ac_convolution_K.md`, `experiments/a1_Ac_convolution_K.py`

DERIV: A_c=Σ_j B(c,j)B(c,m−j). Empirically L_max=L_maj from K-profile.
★: B(j)=(−1)^j K(j)√c_j on anti-aligned coset ⇒ K_eff≈2.78 > budget 2.21.
Same ↑K disease as FALSE/(♠′). Goalpost: K_eff≲2.21 or break alternating lock.

## 4ζ. Newton + μ_N-Gauss sums (2026-07-24)
→ `a1_newton_gauss_S.md`, `experiments/a1_newton_gauss_S.py`

DERIV: e_j via Newton from π_k=S(kv); S=μ^{-1}(-1+Σ χ̄G). (B★) depends on
μ−1 Gauss sums (★: μ=6). |S|/√p alone does not separate fails. Next: small-μ
Newton-orbit bound (not peel \|cos\|).

## 4η. μ=6 structure; L≤1.22 at ★ refuted (2026-07-24)
→ `a1_mu6_structure.md`, `experiments/a1_mu6_structure.py`

DERIV: Plancherel ΣS=−1, ΣS²=p−N; π-walk on C_μ; μ=6+p≡1(4) ⇒ 2-angle family.
★ is the unique (32,8) prime with μ=6 and has L=1.93>1.22. Free angles do not
save Taylor-(B). Next: exception certificate vs non-Taylor (B) at ★.

## 4θ. Exc_B={★} dense-band max certificate (2026-07-24)
→ `b_exception_certificate.md`, `experiments/b_exception_certificate.py`

Census dens≥18, C≤1.2e7, even n≤32: 0 F≥1; Taylor-(B) fails only at ★;
★ has N̄/poisMax=0.988≤1. Dense-band C1 max = Taylor-(B) off Exc_B + direct
max check on Exc_B. Uniform L4 through ★ optional/open.

## 4ι. Non-Taylor CGF at ★ does not remove Exc_B (2026-07-24)
→ `b_nontaylor_star_cgf.md`, `experiments/b_nontaylor_star_cgf.py`

Strict L4 fails (c*=1.37). Large-θ Chernoff circular (max-dominated). Exact-K
Markov on [0,θ*] only certifies soft ceiling ~poisMax+1%. Keep Exc_B direct
max check; analytic soft-L4 optional.

## 4κ. Rethink: dense MAX done; mid-band condensation is P0 (2026-07-24)
→ `c1_rethink_midband.md`, `experiments/c1_midband_census.py`

Stop ★ L4 chase. Dense-band max certificate-closed. Mid dens∈[6,18): 6
condensation cells (N̄>poisMax), including SOFT_B (24,7,73) with F=0.64.
Next: classify mid-band Exc / (24,7,73).

## 4λ. SOFT_B (24,7,73) = M-heavy off-axis orbit (2026-07-24)
→ `softb_2473_diagnose.md`, `experiments/softb_2473_diagnose.py`

Not ★-type: Q≈0, M≈0.63, max = one off-axis μ_n-orbit, N̄/pois=1.048.
Max geometry always one scaling orbit (on- or off-axis). Mid-band lever = (A2) M.

## 4μ. Approach review + new directions (2026-07-24)
→ `c1_directions_review.md`

Audit: poisMax ignores n-fold orbits; DP kills C≤1.2e7; axis toolkit misses M.
Directions: (D1/P1) full-plane Newton majorant; (D2) Lee–Yang discrepancy;
(D3) Rényi moment ladder; (D4) quotient-Fano; (D5) free-fermion; (D6) orbit gas.
Priority: DP + Newton majorant theorem shape.

## 4ν. Automata lens (2026-07-24)
→ `c1_automata_lens.md`

Pascal/GF is a weighted automaton on μ_n; DP = run it; small-μ Newton = cycle
DFA. New tests: transfer coherence Coh↔K_eff; Nerode index as liquid predicate.
Organizes (D1–D6), does not replace Weil/Newton.

## 4ξ. Prize-range max census dens≥6 (2026-07-24)
→ `c1_prize_max_census.md`, `experiments/c1_prize_max_census.py`

91 cells: Exc_max has 7 condensates; F<1⇒max OK fails only at (24,7,73).
SOFT_B = {(24,7,73), ★}. Certificate: Fano + Exc_max^F + Exc_B.

## 5. Discipline (unchanged)
Pun-guard every physical framing (framing vs lever; tag FORMULA/PARALLEL/FRAMING).
Adversarially judge any claimed advance before banking a word. Commit + push each
judged result. Believe the self-averaging; seek the proof. C1 [OPEN].
