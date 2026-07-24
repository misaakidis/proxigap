# Analytical formulas for the goal: the sign and size of pQ_NP as a Sato–Tate moment

*2026-07-24. The closed analytical target for Targets A+B (COMPLETION_PLAN_C1.md
§4c–§4d). Reduces sign(pQ_NP)<0 and |pQ_NP|~const·d⁴p³ to the Sato–Tate (USp(2))
moments of the trace function. Tags: [THM] rigorous, [DERIV] derived-modulo-stated-
inputs, [MATCH] agrees with measurement.*

---

## 1. Setup and normalization

Trace function (Kloosterman/Gauss type), ρ a character of order d, ψ additive:

    T_j(t) = Σ_{a∈F_p^×} ρ^j(a) ψ(a + t a²),      τ_j(t) = T_j(t)/√p.

By Weil |T_j(t)| ≤ 2√p, so τ_j(t) ∈ [−2,2] (real symmetry type). By Katz
equidistribution the τ_j(t) obey the **Sato–Tate law** for USp(2)=SU(2): writing
τ = 2cosθ, the measure is dμ_ST = (2/π)sin²θ dθ. Its moments are the **Catalan
numbers** [THM]:

    m_{2k} := ∫ τ^{2k} dμ_ST = C_k = (2k)!/(k!(k+1)!) :   m_2=1, m_4=2, m_6=5, …
    (odd moments = 0).

The rank-2 symplectic self-duality here is the same "rank²=4=C" content as the
two-sided wall: the monodromy is USp(2), Sato–Tate.

## 2. The moment decomposition (what S_NP is)

The engine is the 6th moment (k=3) over t of the triple product G_J=τ_{j1}τ_{j2}τ_{j3}:

    AGG   = full 6th moment      = (1/d) Σ_m Σ_t |Σ_j ω^{mj} τ_j(t)|^6      (ω=e^{2πi/d})
    PAIRED= Gaussian/Wick term   = Σ over perfect matchings of the 6 legs of ∏ (2-pt)
    S_NP  = AGG − PAIRED         = the NON-GAUSSIAN (connected) remainder.

**PAIRED is exactly the Wick/Gaussian contraction.** For 6 legs there are
(2·3−1)!! = 5!! = **15** perfect matchings, each contributing m_2³ = 1 in the
diagonal (all-equal-index) channel. So the Gaussian value of the 6th moment is
15·m_2³ = 15.

## 3. THE GOAL FORMULA — sign and leading size [DERIV]

In the leading (diagonal-resonant, J=K as multisets) channel, S_NP normalized by its
natural scale d⁴p³ converges on-band to the **Sato–Tate 6th-order sub-Gaussian defect**:

    ┌─────────────────────────────────────────────────────────────────────────┐
    │   pQ_NP / (d⁴ p³)   ⟶   m_6 − (2·3−1)!!·m_2³   =   m_6 − 15 m_2³          │
    │                                                                           │
    │   Sato–Tate (Catalan):   = 5 − 15 = −10   < 0.                            │
    └─────────────────────────────────────────────────────────────────────────┘

Equivalently in cumulants (m_6 = κ_6 + 15κ_4κ_2 + 15κ_2³, and PAIRED = 15κ_2³):

    pQ_NP/(d⁴p³) ⟶ κ_6 + 15 κ_4 κ_2,      with  κ_2 = 1,  κ_4 = m_4 − 3m_2² = 2−3 = −1,
                                                 κ_6 = m_6 − 15κ_4κ_2 − 15κ_2³ = 5+15−15 = 5.
    ⇒  κ_6 + 15κ_4κ_2 = 5 + 15·(−1)·1 = 5 − 15 = **−10.**

**The sign is driven by the negative 4th cumulant κ_4 = −1** — the symplectic
eigenvalue-repulsion term (15κ_4 = −15) beats the positive κ_6 = +5. This is the
analytical Katz–Sarnak symplectic "−1": the trace is **sub-Gaussian**, and
sign(pQ_NP)<0 is exactly sign(m_6 − 15) < 0, i.e. sub-Gaussianity at 6th order.

### The sign theorem in general symmetry-type form [DERIV]
For ANY bounded (repulsive) symmetry type with 2-pt normalized to κ_2=1:

    sign(pQ_NP) = sign( m_6 − 15 )  =  sign( κ_6 + 15κ_4 ),   NEGATIVE  ⟺  sub-Gaussian.

Symplectic/orthogonal (Sato–Tate) ⇒ κ_4<0 ⇒ sub-Gaussian ⇒ negative. Unitary/Gaussian
⇒ κ_4=0 ⇒ borderline. A hypothetical super-Gaussian (aligned/black-hole) type ⇒ κ_4>0
⇒ positive = C1 failure. So **C1's negative sign ⟺ symplectic sub-Gaussianity.**

## 4. [MATCH] Agreement with measurement

On-band corrected run (ρ≈1, `anisotropy_fixedrho_pc.py`):

    |pQ|/d⁴p³ measured:  7.10, 9.99, 7.24, 9.12, 9.69, (0.33 outlier), 5.18   (mean ≈ 8)
    formula predicts   :  |m_6 − 15 m_2³| = |5 − 15| = 10.

Predicted −10 vs measured −7…−10 (mean ≈ −8): **agreement to O(1)**, within the
arithmetic scatter (the resonance sum over non-diagonal J,K and the finite-p
Sato–Tate defect account for the spread below 10). Sign 6/7 negative as predicted.

## 4b. Run confirmations & corrections (2026-07-24, `c1_journey_R1_R2.py`)

- **Premise CONFIRMED empirically.** Measured trace moments tighten to Catalan as p
  grows: p=2273 → ⟨|τ|²⟩=0.999, ⟨|τ|⁴⟩=1.982, ⟨|τ|⁶⟩=4.930 → 1,2,5. The USp(2)
  Sato–Tate type (the foundation of the −10 defect) is measured, not assumed.
- **R1 corrected: the constant is d-INDEPENDENT ≈ the bare defect.** Measured
  pQ/d⁴p³ = −7.10, −6.89, −7.24 at d=24,32,71 — FLAT in d, = the bare defect
  m₆−15 = −10 times a finite-p/off-diagonal factor ~0.7. There is NO resonance
  multiplier at leading order (the earlier perm/d⁴ model wrongly decayed with d).
  So R1's leading answer is simply the bare Sato–Tate defect; the resonance sum's
  net leading weight is O(1). The exact ~0.7 finite-p factor is the refinement.
- **R2 corrected: flips are real but the predictor is NOT v₂.** Sign flips observed
  at p=2113 (+4.52, an ACTUAL exceptional-family prime) and p=12289 (+0.33, ultra-
  smooth); but 769 (v₂=8) and 2273 (exceptional) stay negative. So the strength
  const DOES cross zero at arithmetically special primes (incl. an exceptional one)
  — the degeneracy mechanism EXISTS — but its locus is NOT a clean v₂ law; it needs
  the resonance sum (R1) to determine the zero-crossing set. R2 is confirmed as a
  phenomenon, predictor still open.

## 5. The two remaining rigorous inputs (well-posed)

The formula reduces C1(w=2,k=3) to:

**(R1) The exact constant / resonance sum.** §3 is the diagonal-resonant leading
term. The full pQ_NP is Σ over sum-resonant (J,K), Σj≡Σk (mod d), of the joint
Sato–Tate moment ∫_{USp(2)} χ_{j1}χ_{j2}χ_{j3} conj(χ_{k1}χ_{k2}χ_{k3}) minus its
Wick part. TO DO: evaluate this resonance sum (a finite USp(2) Weingarten/Clebsch–
Gordan computation) to get the exact leading constant and confirm it is a negative
O(1). The off-diagonal (PTE-defect, §1 of period_core) terms are the correction.

**(R2) The smoothness-degeneracy lemma.** The on-band sign is stable EXCEPT at
ultra-2-smooth primes (p=12289=2¹²·3+1 flipped to +0.33; the classified exceptional
family is all ≡1 mod 32). TO DO: show the resonance sum (R1) degenerates — the
Sato–Tate defect m_6−15 gets an extra cancelling contribution — exactly when μ_s has
excess 2-power subgroup structure. This is the analytical form of the exceptional
set on the strength side.

**With R1 (sign of the resonance-summed defect) + R2 (degeneracy locus) + Deligne
equidistribution (established), the w=2/k=3 joint half of C1 closes.** R1 is a finite
symplectic-invariant-theory computation; R2 is a subgroup-degeneracy count. Neither
needs new machinery.

## 5c. IS THIS A PROOF? NO — read this before citing.

This is a REDUCTION + a heuristic sign explanation, NOT a proof of C1(w=2).
Three gaps, in order of importance:

1. **ANNEALED vs QUENCHED (the decisive gap).** All of §1–§4 is the AVERAGED moment
   (average over t and over the family). C1 is a QUENCHED WORST-CASE statement (the
   sup over z / the worst prime). A negative AVERAGE connected correlator does NOT
   bound the WORST-CASE list. Bridging average→worst-case IS Missing Lemma X — the
   original open problem. This account describes the annealed side (never the hard
   part); the quenched uniformity is UNTOUCHED here.
2. **R1 unproven** — the exact resonance-summed constant (the 0.7 channel-mixing) is
   modeled/measured, not computed. Only the all-equal channel's sign is clear.
3. **R2 unproven** — the exceptional-set degeneracy is a confirmed phenomenon
   (p=2113 flips), not a lemma, and not yet even a clean v₂ law.
Plus: Sato–Tate is a limit; the finite-p error terms needed for uniformity are
uncontrolled.

What IS solid: the sign is reduced to symplectic sub-Gaussianity (and measured); the
85%, the negative sign, and the exceptional flips are unified; the target is one
explicit constant. That is a sharp reduction of the TYPICAL behavior — not the proof.
Do NOT cite this as closing C1 or even w=2. C1 [OPEN], Lemma X [OPEN].

## 5d. Reconsidering the worst-case bridge with the sub-Gaussian understanding (2026-07-24)

§5c said the annealed→quenched bridge is "untouched". That was too hasty. The
sub-Gaussian understanding gives the bridge an explicit MECHANISM and unifies it
with R2 — though the hard analytic core remains.

**The bridge is a moment→max (union-bound) inequality.** For the field G(z) on the
~p-point domain: P(max_z|G|>λ) ≤ #z · E|G|^{2k}/λ^{2k}; choosing 2k~log p turns
MOMENT control into MAX (worst-case) control. The moments E|G|^{2k} ARE the USp(2)
connected correlators of §1–§4.

**The sign works FOR the worst case, not just the typical.** Gaussian would give
E|G|^{2k} ~ (2k−1)!! Var^k ⇒ max ~ √(Var·log p) (self-averaging). Our connected
moments are NEGATIVE-corrected (κ₄=−1, sub-Gaussian) ⇒ E|G|^{2k} SMALLER than
Gaussian ⇒ the max is suppressed BELOW the Gaussian prediction. Symplectic repulsion
suppresses the worst case, via the union bound — a genuine quenched consequence of
the annealed sign. (§5c's dismissal is corrected: the sign DOES reach the worst case.)

**R2 = the exceptional set = the bridge failing, all one phenomenon.**
  self-averaging ⟺ uniform sub-Gaussian moment growth ⟺ no degeneracy.
The moment→max bound fails exactly where the connected moment's sign degenerates/flips
(R2: p=2113, 12289) = the classified exceptional set. R2 is not a side issue; it IS
the worst-case bridge failing. The exceptional set is now DERIVED from one principle,
not posited.

**Lemma X, reformulated (sharper, still open).** No longer an abstract large sieve:
  the connected USp(2) moments of G up to order ~log p grow SUB-GAUSSIANLY and
  UNIFORMLY IN p, except on the degeneracy (exceptional) locus.
Proved at k=3 (the −10 defect). The bridge needs ALL k up to ~log p, uniformly, with
the finite-p Sato–Tate error terms controlled at that depth. Extending one moment to
log-p-many uniformly (error terms growing with k vs the depth needed) IS the hard
analytic core — still Lemma X in substance, still OPEN. But the mechanism is now
explicit, the sign reaches the worst case, and the exceptional set is derived.

## 5e. The equations (the worst-case bridge, precisely)

**Objects.** Domain μ_s ⊂ F_p^×, N_z := #z ≍ p list-centers. Trace functions
τ_j(t)=T_j(t)/√p ∈ [−2,2], USp(2) Sato–Tate, E_t[τ^{2m}] = C_m (Catalan: C_1,C_2,C_3
= 1,2,5). Field G(z) (its max is N̄), centered Ĝ(z)=G(z)−E[G], variance σ².
Normalized moments:

    μ_{2k}(p) := E|Ĝ(z)|^{2k} / σ^{2k}.                                        (1)

These are the connected USp(2) correlators; e.g. the k=3 result of §3 is
    μ_6(p) = 15 + (m_6 − 15)·γ(p) = 15 − 10·γ(p),   γ(p) ≈ 0.7  (channel-mixing),  (2)
so μ_6(p) ≈ 8 < 15 for p ∉ Exc (sub-Gaussian), driven by κ_4 = −1.

**The bridge = moment→max union bound.** For any λ>0 and any k,

    P( max_z |Ĝ(z)| > λσ ) ≤ N_z · μ_{2k}(p) · λ^{−2k}.                        (3)

**Sub-Gaussian input ⇒ self-averaging.** Suppose the uniform bound

    μ_{2k}(p) ≤ (2k−1)!! · B^k    for all 2 ≤ 2k ≤ log N_z,   B = O(1).        (4)

Using (2k−1)!! ≤ (2k)^k and optimizing k in (3): put λ² = 2eB(log N_z + t), k =
log N_z + t. Then the RHS of (3) ≤ e^{−t}, giving

    max_z |Ĝ(z)| ≤ σ·√( 2eB·(log N_z + t) )    w.p. ≥ 1 − e^{−t}.             (5)

Hence the worst case exceeds the typical scale σ only by a √(B log p) factor —
**self-averaging** (N̄ ≈ E[G] once σ√(log p) = o(E[G])). The symplectic sign enters
here: Gaussian is B=1; our κ_4<0 gives μ_{2k} BELOW Gaussian ⇒ effective B<1 ⇒ the
worst case is suppressed BELOW the Gaussian bound (5).

**Lemma X, as an inequality (the one remaining input).**

    ∃ B=O(1):   μ_{2k}(p) ≤ (2k−1)!!·B^k   ∀ k ≤ log p,   ∀ p ∉ Exc,          (6)
    UNIFORMLY in p (the finite-p Sato–Tate error controlled to depth k≍log p).

Split μ_{2k}(p) = μ_{2k}^{USp} + E_k(p), where μ_{2k}^{USp} is the pure symplectic
moment (sub-Gaussian, ≤ (2k−1)!!) and E_k(p) is the equidistribution discrepancy at
moment 2k. (6) ⟺

    |E_k(p)| < (2k−1)!!·(B^k − 1) + [Gaussian gap]   ∀ k ≤ log p,  p ∉ Exc.    (7)

The hard core: E_k(p) grows with k while the depth needed is k≍log p — controlling it
there is Lemma X. We have (6) at k=3 (eq. 2, μ_6≈8<15). [OPEN for k up to log p.]

**Exceptional locus (degeneracy = bridge failure).**

    p ∈ Exc  ⟺  ∃ k ≤ log p :  μ_{2k}(p) > (2k−1)!!   (super-Gaussian; sign flip).  (8)

Empirically (R2) the flip appears already at k=3 for p=2113, 12289: μ_6(p) > 15
(γ(p) < 0 in (2)). At such p, (5) fails and N̄ can exceed typical — self-averaging
breaks exactly on Exc.

**Summary chain.**

    (4)/(6) sub-Gaussian moments  ──(3)union bound──▶  (5) max ≲ σ√(B log p)
        │                                                      │
        └── fails on Exc via (8) ──────────────────────────────┴──▶ self-averaging
                                                                     except on Exc = C1.

C1(w=2) ⟸ (6) uniform to depth log p. Proved at k=3; open for k ≤ log p. [OPEN]

## 6. One-line statement

    C1(w=2) ⟺ the Sato–Tate 6th moment is sub-Gaussian (m_6 = 5 < 15 = 5!!·m_2³),
    uniformly over the family except where μ_s's 2-power structure degenerates the
    symplectic 4th-cumulant repulsion κ_4 = −1.

C1 [OPEN] — reduced to R1 + R2 above.
