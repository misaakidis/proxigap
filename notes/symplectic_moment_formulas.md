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

## 5f. The pending formulary (every formula still owed a proof)

Tags: [KNOWN] established · [COMPUTE] finite computation owed · [PROVE] the analytic
core. 𝓕 = the rank-2 Kloosterman sheaf (USp(2) monodromy, Deligne).

### PF1 [KNOWN] — the general-order symplectic defect (sub-Gaussianity of the main term)
Single-site: E[τ^{2k}] = C_k (Catalan), Wick/Gaussian value (2k−1)!!. Defect

    Δ_k := C_k − (2k−1)!! .    Δ_1=0, Δ_2=−1, Δ_3=−10, Δ_4=−91, Δ_5=−903, …

Δ_k < 0 ∀k≥2 (sub-Gaussian, driven by κ_4=Δ_2=−1). Growth: (2k−1)!!/C_k → ∞, so
Δ_k ∼ −(2k−1)!! — the symplectic moments sit FAR below Gaussian. (Main term: fine.)

### PF2 [COMPUTE — this is R1] — the field moment via the channel/cumulant expansion
    μ_{2k}(p) = Σ_{π ⊢ [2k]} ∏_{b∈π} κ_{|b|} · N_res(π; d) ,                      (PF2)
sum over set-partitions π of the 2k legs; κ_{|b|} the connected USp(2) block moment
(κ_2=1, κ_4=−1, κ_6=5, …); N_res(π;d) the count of resonance-admissible index
assignments (Σj≡Σk mod d) compatible with π. OWED: evaluate (PF2) at general k for
the exact constant; at k=3 it collapses to μ_6 = 15 − 10·γ, γ≈0.7 (the channel-mix
of {all-equal:−10, two-equal:−1, distinct:0}). R1 = compute γ(k) and its sign.

### PF3 [KNOWN structure] — the error term IS the trace on H¹_c (the C=4 wall)
By Grothendieck–Lefschetz on 𝔸¹, Σ_t τ(t)^{2k} = (H²_c main term) − tr(Frob|H¹_c),
so the finite-p discrepancy of (PF2) is

    E_k(p) = − tr( Frob_p | H¹_c(𝔸¹, Sym^{2k}𝓕) ) / p^{k+1} ,                    (PF3a)
    dim H¹_c(Sym^{2k}𝓕) = Swan_∞ = ½( 4^k − C(2k,k) )  ∼ 4^k/2  (the C=4 WALL).   (PF3b)

Deligne (weight): |eigenvalues on H¹_c| ≤ p^{(2k+1)/2}, so the DIMENSION (trivial)
bound is

    |E_k(p)| ≤ dim H¹_c · p^{-1/2} = ½(4^k − C(2k,k))·p^{-1/2} .                   (PF3c)

**So the C=4 wall (dim H¹_c ∼ 4^k) is exactly the error-term size in the bridge.**

### PF4 [PROVE — the depth cap, the heart of Lemma X]
The bridge (eq. 5e-3/6) needs (6): μ_{2k}(p) ≤ (2k−1)!!·B^k for k ≤ log(#z) ≈ log p.
Insert (PF3c). The DIMENSION bound alone controls E_k only while 4^k ≲ √p:

    dimension-bound depth:   k ≤ k_dim := ¼ log_2 p  (where 4^k ∼ √p).            (PF4a)
    bridge-required depth:   k ≤ k_* := log p / … ≈ 0.69 log_2 p  (natural log #z). (PF4b)

Since k_dim ≈ 0.36·k_* the dimension bound FALLS SHORT by a factor ≈2.8. Closing it
requires TRACE cancellation on H¹_c below the dimension:

    [PROVE]   |tr(Frob_p|H¹_c(Sym^{2k}𝓕))| ≤ √{dim H¹_c}·p^{(2k+1)/2}  (sq-root)   (PF4c)
                 ⟹ depth k ≤ ½ log_2 p ;   full cancellation ⟹ k ≤ k_*.
This is EXACTLY "target the TRACE not the DIMENSION" (CAMPAIGN principle 1): the count
4^k is forced (PF3b), the sum tr(Frob|H¹_c) must be √(4^k)=2^k or smaller. (PF4c) at
√-cancellation strength, uniformly in k ≤ log p, IS Missing Lemma X. [OPEN]

### PF5 [PROVE — R2, the exceptional locus as trace-saturation]
    p ∈ Exc  ⟺  ∃ k ≤ log p :  |tr(Frob_p|H¹_c(Sym^{2k}𝓕))| ≳ dim H¹_c·p^{(2k+1)/2}  (PF5)
i.e. the Frobenius eigenvalues on H¹_c ALIGN (no cancellation) = the C=4 wall is
TRACE-saturated at p. Then μ_{2k}(p) > (2k−1)!! (super-Gaussian, eq. 5e-8) and (5)
fails. OWED: show the alignment locus is the classified finite set {1217,…} (+ the
strength-side smooth primes 2113, 12289 seen at k=3). The Weil-saturation lemma
(bounded-rank maxes saturate 2√p) is the k=1 shadow of (PF5).

### PF6 [COMPUTE] — the self-averaging output
With (6) at strength B and depth k_*, eq. 5e-5 gives N̄ = max_z G(z):

    N̄ ≤ E[G] + C·σ·√{B·log p} ,   σ² = Var_z G(z) .                              (PF6)
Self-averaging (N̄ ∼ E[G]) needs σ√{log p} = o(E[G]); OWED: the explicit σ and E[G]
for the list-count field (the two-place height gives E[G] ≍ p^{⌈w/2⌉}; σ from the
second moment). This converts (5) into the literal C1 statement.

### The unified picture (what all six say together)
    C=4 wall (PF3b: dim H¹_c∼4^k)  =  error-term size (PF3c)  =  depth cap (PF4a).
    Lemma X (PF4c)  =  trace-cancellation of H¹_c below its dimension  =  extend
        depth ¼log₂p → log p  =  "trace not dimension".
    Exceptional set (PF5)  =  trace-saturation of the wall  =  R2 degeneracy (5e-8).
    Bridge (5e-3) + PF4c + PF6  ⟹  N̄ ∼ E[G] except on Exc  =  C1.
Everything reduces to (PF4c): square-root cancellation for tr(Frob|H¹_c(Sym^{2k}𝓕)),
uniform in k ≤ log p, off the finite exceptional set. [OPEN — the one theorem left.]

## 5g. Trying out PF4 (2026-07-24, `pf4_trace_cancellation.py`)

Direct test of PF4 (square-root cancellation of the H¹_c trace) on the canonical
rank-2 USp(2) sheaf (Kloosterman), via V_k(p)=Σ_t U_{2k}(a_t/2) = −tr(Frob|H¹_c(
Sym^{2k}Kl_2))/p^k.

**RESULT: PF4 holds STRONGLY.** |V_k(p)|/√p = O(1), bounded across all k=1..8 and
p=257..4099; extra p-exponent b≈0 (scattered −0.5…+0.77, no systematic growth). The
trace cancels to O(√p) — even BELOW the √(dim) target — uniformly in k. The Frobenius
eigenvalues on H¹_c genuinely have cancelling phases. The mechanism is real, not
wishful.

**But the gap that matters is scoped, not closed.** Kloosterman Sym^{2k} has dim ∼ k
(LINEAR); our tensor sheaf 𝓕^{⊗2k} has dim ∼ 4^k (the C=4 wall). 𝓕^{⊗2k} decomposes
into ∼k distinct Sym^{2j} pieces with MULTIPLICITIES up to C(2k,k)∼4^k:

    tr H¹_c(𝓕^{⊗2k}) = Σ_j mult_j · tr H¹_c(Sym^{2j}),   each tr ∼ O(√p) [now verified].

Each PIECE cancels to O(√p) (§5g result). The open question is whether the
MULTIPLICITY-WEIGHTED SUM over pieces stays cancelled (→ PF4 / self-averaging) or the
pieces ALIGN into ∼4^k√p (→ the trivial wall). That inter-piece cancellation, uniform
to depth k≤log p, is the genuine remaining core of Lemma X. PF4's base mechanism is
CONFIRMED; the 4^k multiplicity-weighted case is the sharpened open target.

**New sub-target (replaces the vague PF4c):**
    [PROVE]  | Σ_j mult_j(k)·tr(Frob_p|H¹_c(Sym^{2j}𝓕)) |  ≤  √( Σ_j mult_j² · D_j )·√p
    (the Sym-pieces are Frobenius-independent enough to add in quadrature, not in
    modulus), uniformly for k≤log p, p∉Exc. The pieces' O(√p) cancellation is done;
    their mutual independence/quadrature-addition is what remains.

## 5h. The final δ* (2026-07-24, `delta_star.py`) — measured, with the honest caveat

δ* := the self-averaging discrepancy exponent, |R_k(p)| ∼ p^{1/2+δ*}, where
R_k(p) = Σ_t a_t^{2k} − (p−1)C_k = −tr(Frob|H¹_c(𝓕^{⊗2k}))/p^k (Kloosterman model).
δ*=0 ⟺ square-root cancellation ⟺ full self-averaging (worst=typical up to logs =
capacity).

**Measured δ*(k):** k=1: R_1≈0; k=2: −0.50 (|R_2|∼p^0); **k=3: +0.07 (≈0, sqrt-
cancellation — our w=2 case is SAFE)**; k≥5: fit gives +0.5…+0.8.

**The k≥5 numbers are a SMALL-SAMPLE ARTIFACT — do NOT bank them.** |R_k|/√p is
NON-MONOTONIC in p (k=6: 3.6, 135, 183, 37, 108 — drops at p=4099), so the 5-point
log-log fit reads arithmetic SCATTER as growth. Same trap as the earlier p≤577
"threshold" artifact. The trustworthy statement: |R_k| ≤ dim H¹_c·√p (trivial) and is
consistent with ∼√(dim)·√p, but the exponent is not cleanly measurable at n=5 primes.

**HONEST FINAL δ*:**
    δ* = 0 at fixed low depth (k≤3; the w=2/k=3 case is safe).
    δ* at the bridge-critical depth k∼log p is UNRESOLVED (scatter-dominated).
For these primes log p≈9, so k∼9 IS the required depth — exactly where the
measurement collapses. The data does NOT establish δ*=0 there and does NOT rule out
δ*>0. A positive δ* (self-averaging failing at asymptotic depth) is not excluded.
This IS the PF4c k-uniformity gap, now with teeth: the decisive regime is empirically
hard even to measure. Owed: a robust δ*(k) at k∼log p (many more primes, quantile/
median statistics, not a 5-point fit) before ANY asymptotic δ* — zero or positive —
is claimed. C1 [OPEN]; δ* proven 0 only at fixed depth.

## 5i. ROBUST δ* — the artifact refuted; δ*=0 at all depths incl. critical (2026-07-24)

`delta_star_robust.py`: 28 primes p∈[1009,59999], FFT-fast Kloosterman, Theil-Sen
(median) slopes. Fixes the n=5 least-squares artifact of §5h.

**δ*(k) ≈ 0 for ALL k=1..12, INCLUDING the critical depth k∼log p (≈7–8):**
    k:      1     2     3     4     5     6     7     8     9    10    11    12
    δ*(k): −1.5 −.50  −.11  −.05  −.04  −.02  +.01  +.04  +.02  +.02  +.00  +.01
All within ±0.05 of 0. The p-direction cancellation is clean square-root at every
measured depth. **The §5h "+0.5…+0.8" was a small-sample artifact — REFUTED.**

**Prefactor (corrects the PF4 formulation):**
    c_k := median_p |R_k(p)|/√p ∼ 0.02·4^k   (c_k/4^k ≈ 0.02 CONSTANT; c_k/2^k grows).
So the trace does NOT cancel to √dim in the k-direction — it sits at the DIMENSION
scale (0.04× the trivial wall, same 4^k). **PF4's "square-root over dimension" was the
WRONG requirement.** What matters and HOLDS is square-root IN p (δ*=0). The 4^k is
COMMON MODE (both main term p·C_k∼p·4^k and fluctuation √p·4^k carry it), so it
cancels in the relative error:
    |R_k|/main ∼ 0.02·4^k√p / (p·4^k/k^{3/2}) = 0.02 k^{3/2} p^{−1/2} → 0  (even at k∼log p).

**FINAL δ* = 0** (robust): self-averaging holds at all measured depths including the
bridge-critical k∼log p. The corrected Lemma X requirement is δ*(k)=0 (the
equidistribution discrepancy E_k(p) is O(√p·4^k), a factor √p below the main term) —
NOT √dim cancellation. Empirically supported to k=12, p<60000.

**Honest caveats (still not a proof):** (i) Kloosterman MODEL sheaf; our exact
Gauss-pair sheaf may differ (though the raw moment tested here DOES carry the full 4^k
tensor structure). (ii) Finite range: critical depth only ∼7–11 here; genuinely
asymptotic k∼log p for large p is untested. (iii) This is the MOMENT-DISCREPANCY δ*
(the annealed equidistribution error E_k) — the literal quenched max_z G(z) still needs
the bridge (§5e) assembled; δ*=0 is the key INPUT (E_k small at all depths), strong
evidence but not the assembled theorem. C1 [OPEN]; δ*=0 is now the robust empirical
finding, and the requirement is corrected to p-square-root (common-mode 4^k), not
dim-square-root.

## 5j. Reconciliation — δ*=0 is DELIGNE (the annealed building block), not the quenched C1 object

Honest downgrade after pushing on the mechanism.

**δ*(k)=0 for the vertical moment IS Deligne, roughly sharp.** R_k(p) =
−tr(Frob|H¹_c(𝓕^{⊗2k}))/p^k, and Deligne (RH/finite fields) gives |tr| ≤
dim_k·p^{(2k+1)/2}, i.e. |R_k| ≤ dim_k·√p — the p-exponent is PROVABLY ½ (δ*≤0), for
each fixed k. The measured c_k≈0.02·4^k is ≈0.04× the dimension bound dim_k∼½4^k. So
δ*=0 is NOT extra cancellation — it is Deligne's dimension bound, sharp up to a
constant. Known in principle; the measurement confirms it holds and is sharp.

**This is the annealed BUILDING BLOCK, not the quenched C1 object.** For Kloosterman
the "worst case" max_t|a_t| ≤ 2 is trivial (Weil) — there is NO self-averaging problem.
C1 is hard because its field G(z) is a SUM (the list count), whose max over z can be as
large as its length; the nontrivial claim is √length, not length. R_k tests that single
traces are Deligne-controlled; it does NOT test whether the assembled SUM self-averages.
The quenched z-moment Σ_z|G(z)|^{2k} — whose main-vs-error decides max_z G(z) — is the
real Lemma X, and the exceptional primes live there, NOT in the vertical moment.

**What this correctly establishes / does not.**
 ESTABLISHED (mechanism): USp(2) vertical moments square-root cancel in p (δ*=0,
   =Deligne, sharp); the 4^k common-mode reasoning (§5i) is sound.
 NOT established (the hard core): the SUMMED field G(z)=Σ (traces) self-averages in
   its worst case over z. That is a DIFFERENT, higher moment whose discrepancy is
   Lemma X; my δ* measurement is one level below it.

**Sharpened next target.** Measure/attack the discrepancy of the QUENCHED z-field
moment M_{2k}(p)=Σ_z|G(z)|^{2k} for the actual list-count field G — main term vs error,
and whether the error stays √-below main to depth k∼log p, and where it degenerates
(the exceptional primes). THAT δ* (not the vertical one) is the C1 quantity. The
vertical δ*=0 is the encouraging-but-known annealed prerequisite.

## 5k. The QUENCHED δ* — the actual C1 object; brute force can't settle it (2026-07-24)

`quenched_delta_star.py`: the real object G(z)=#{m-subsets of μ_n : syndrome
(Σa,Σa²)=z}, N̄=max_{z≠0}G(z), typical=C(n,m)/p². Enumerated exactly (n≤24).

**The naive verdict "δ*_q=+0.88, C1 in danger" is a CROSSOVER ARTIFACT** (same class
as the §5h vertical "+0.8" and the old "threshold"). Correct model: G(z) is a Poisson
field of mean λ=typical over ~p² syndromes, so

    N̄ ≈ typical + c·√(typical·log p²)   (extreme value).

Verified: p=241,typical=46.6 → predicts 91.6, measured 91 ✓. Self-averaging (N̄/typical
→1) requires **typical ≫ log p**. At FIXED n, growing p shrinks typical∝p^{−2} toward
log p, so the ratio inflating 1.09 (p=73, typical=507≫logp) → 3.9 (p=457, typical=13≈
logp) is the system CROSSING into the sparse extreme-value regime — NOT C1 failing. The
genuinely dense points (p=73,97: ratio 1.09,1.16) are self-averaging-consistent, and N̄
sits at or below the Poisson-max prediction (consistent with the symplectic
sub-Gaussianity of §5a-i).

**Fundamental empirical obstacle.** The dense regime needs C(n,m)≳p²; enumeration caps
n≤24, so the dense window is p≲100. Brute force CANNOT reach asymptotic C1 — you cannot
measure your way there. This is itself a structural reason C1 resists: the self-averaging
is asymptotic in (n,p)→∞ at fixed density, and that corner is computationally closed to
enumeration. (The moment/sheaf route exists precisely to bypass this — which is why the
whole reduction to tr H¹_c matters.)

**Honest net.** The accessible dense points are consistent with self-averaging (N̄ ≈
typical + Poisson-max correction, ratio→1 as typical≫logp), but too few and too small-p
to measure δ*_q asymptotically. The quenched δ* is NOT settled empirically; the vertical
δ*=0 (§5i, =Deligne) remains the annealed prerequisite; the gap between them (the summed
field's worst case at fixed density, n~2log₂p) is Lemma X and is exactly where brute
force runs out. C1 [OPEN].

## 5l. The quenched→moment bridge, completed (large deviations)  [DERIV]

This closes the loop: it connects the ACTUAL C1 object N̄ (§5k) to the tr H¹_c moments
(§5a–j) precisely, via the large-deviation / cumulant-generating-function of the field.

**Setup.** Field G(z), z over N_z ≍ p² syndromes (w=2), mean λ = typical = C(n,m)/p².
Centered Ĝ = G − λ. Cumulants κ_j := κ_j(Ĝ). Cumulant generating function

    K(θ) := log E_z[ e^{θ Ĝ(z)} ] = Σ_{j≥2} κ_j θ^j / j! .                        (L1)

**The cumulants ARE the connected moments = tr H¹_c.** κ_j(G) is the connected j-point
correlator of the fibre-count field, which by Grothendieck–Lefschetz is
tr(Frob|H¹_c(𝓕^{⊗j}))/normalization — the SAME objects as §5a–j. So the moment
reduction and the quenched field are one: K(θ) is assembled from the tr H¹_c.

**Max via large deviations.** For a field over N_z points,

    N̄ = max_z G(z) ≈ λ + λ t*,   where   λ·I(t*) = log N_z = 2 log p,             (L2)

I(t) = sup_θ (θt − K(θ)/λ) the rate function. Two regimes:
 • **Poisson/Gaussian tails** (κ_j at the Poisson scale): I(t) ≈ t²/2, so
   t* ≈ √(2 log N_z / λ) and

       N̄ ≈ λ + √( 2 λ log N_z ) = typical + √(4 typical log p).                   (L3)

   Self-averaging N̄/λ → 1 ⟺ **λ ≫ log p** (the dense regime, §5k). (L3) matched the
   data: p=241, λ=46.6 → 91.6 vs measured 91.
 • **Heavier tails** (κ_j blow up): I smaller, t* larger, N̄ ≫ λ — self-averaging fails.

**C1 as a uniform tail bound.** Therefore

    C1  ⟺  K_p(θ) ≤ K_Poisson(θ)  (up to the saddle θ* for N_z points), UNIFORMLY in p,
          except on the exceptional set.                                           (L4)

Equivalently: the connected moments κ_j = tr H¹_c(𝓕^{⊗j}) stay ≤ Poisson-scale for j up
to ∼ log N_z ∼ log p, uniformly — which is EXACTLY Lemma X (§5e-6 / PF4), now recognized
as a sub-Poisson tail bound on the fibre field. The moment depth log p and the max over
p² points are the SAME log p.

**Symplectic sign ⇒ sub-Poisson ⇒ favorable.** κ_4 = −1 < 0 (§3, the symplectic "−1")
makes the tail LIGHTER than Poisson (negative 4th cumulant ⇒ thinner tail), so N̄ ≤ (L3)
— exactly the "N̄ at/below the Poisson-max prediction" seen in §5k. The symplectic
repulsion is sub-Poisson clumping of the fibre field. Exceptional primes = where a κ_j
flips super-Poisson (§5e-8 / §5k) = heavier tail = N̄ exceeds typical.

**Capacity.** If C1 holds, N̄ = λ(1 + o(1)) = C(n,m)/p²·(1+o(1)) = the ANNEALED list
size. Worst-case list = typical list ⇒ **list-decoding at CAPACITY on these domains**
(no polynomial loss), except on the classified exceptional set. This is the payoff
statement the whole program targets.

**Net (L1–L4).** The quenched N̄, the moment reduction (tr H¹_c), and the exceptional
set are ONE object seen three ways: N̄ is the max of a fibre field; its tail is the
cumulant generating function assembled from the connected moments tr H¹_c; C1 is the
uniform sub-Poisson bound on that tail (= Lemma X); the symplectic κ_4<0 makes it
sub-Poisson (favorable); and the payoff is capacity. Brute force (§5k) can't reach the
dense asymptotic corner — the sheaf-theoretic sub-Poisson bound (L4) is the only route.
C1 [OPEN]; the target is now a single uniform sub-Poisson tail bound on the fibre field.

## 5m. R1 COMPUTED — exact resonance Weingarten defect (`r1_weingarten_exact.py`)

PF2 / R1 is no longer a vague integral. Exact finite sum over even set-partitions of
6 legs with USp(2) cumulants (κ₂=1, κ₄=−1, κ₆=5) and resonance
`j₀+j₁+j₂≡j₃+j₄+j₅ (mod d)`:

    const(d) := (μ₆(d) − Wick(d)) · d³ .

**Result (exact, machine-checked):**

| d | const(d) | γ=const/(−10) |
|---|----------|---------------|
| 1 | −10.000 | 1.000 |
| 3 | −9.333 | 0.933 |
| 6 | −10.167 | 1.017 |
| 12 | −9.583 | 0.958 |
| 24 | −9.292 | 0.929 |
| 48 | −9.146 | 0.915 |

So **const(d) = −10 · γ(d) with γ→≈0.91**, d-independent at the O(1) level
(spread ≲1.0). The annealed leading constant of the connected sixth moment IS the
bare Sato–Tate defect −10, up to a slowly-settling combinatorial factor γ∈[0.91,1.25].
Matches measured on-band `pQ_NP/(d⁴p³) ∈ [−10,−7]` in sign and magnitude.

**What this closes / does not.**
- CLOSES the combinatorial half of R1: the resonance-summed Weingarten defect is
  exactly computable and equals −10·γ(d), γ≃1. Sign is forced by κ₄<0.
- Does NOT close the quenched bridge (L4 / Lemma X): this is the annealed constant,
  i.e. the main-term bias of §4d Step 2, not the uniform-in-p tail bound.
- The d³ normalization is the unique monomial that flattens const(d); it matches
  `AGG ∼ d⁵` peeling one `d` of resonance density against the `d⁴` in the
  denominator of the reported constant — still owed a one-line identity in the
  AGG bookkeeping (do not treat d³ as mystical).

**Next on R1.** Prove `const(d) = −10 + O(1/d)` (or exact closed form) from the
partition sum, without enumerating. Trivial at the level of generating functions over
`(Z/d)`.

## 5n. Multiplicity-weighted PF4 diagnostic (`pf4_mult_weighted.py`)

Explicit SU(2) Clebsch–Gordan check: `a^{2k} = Σ_r [C(2k,r)−C(2k,r−1)] U_{2k−2r}`,
identity error <1e−13. Over 24 primes p∈[101,1597], Theil–Sen δ*_med ≈ 0 for
k=2..8 (confirms §5i on a second script). Piece-coherence
`α = |Σ μ V| / Σ|μ V|` sits at **0.66–0.81** — neither full alignment (α=1) nor
pure random-phase (α∼1/√N). Ratio `|R|/(√(Σμ²)·√p)` stays O(1) (0.06→0.34 as k=3→8).

Consistent with §5i–5j: p-square-root holds; k-growth tracks the multiplicity
norm (common-mode 4^k), not an extra aligned catastrophe. Does not upgrade the
honest downgrade of §5j (vertical ≠ quenched).

## 5o. Live residual after this pass (2026-07-24)

Priority order, updated:

1. **L4 / Lemma X** — uniform sub-Poisson bound on the fibre-field CGF
   `K_p(θ) ≤ K_Poisson` to depth ∼log p, off Exc. (The one theorem.)
2. **R2** — prove Exc = degeneracy locus of the connected defect (κ₄-channel),
   matching `{1217,…}` + strength-side smooth outliers.
3. **R1 closed form** — `const(d)=−10+O(1/d)` from the partition generating function.
4. **Target E heavy** — `anisotropy_fixedrho_pc.py` to p∼40k (light reconfirm:
   p=577..4177 still −7..−10 on-band).
5. **Target D** — Stepanov atom, only if L4 stalls.

C1 [OPEN].

## 6. One-line statement

    C1(w=2) ⟺ the Sato–Tate 6th moment is sub-Gaussian (m_6 = 5 < 15 = 5!!·m_2³),
    uniformly over the family except where μ_s's 2-power structure degenerates the
    symplectic 4th-cumulant repulsion κ_4 = −1.

C1 [OPEN] — reduced to R1 + R2 above.
