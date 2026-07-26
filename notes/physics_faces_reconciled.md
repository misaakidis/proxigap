# Reconciling all the physics faces — and whether the syndrome gas is the RIGHT object

*2026-07-24. Two questions: (1) how do all the accumulated physics analogies relate to
the "determinantal syndrome gas"? (2) how are we SURE this is the right object? The
second is answered honestly — including the ways we are NOT sure.*

---

## 1. The faces are not rivals — most are facets or projections of ONE gas

The object: G(z) = #{m-subsets of μ_n with power-sum syndrome z} = the occupation field
of a lattice gas (C(n,m) particles on ~p^w sites). N̄ = max_z G(z). Everything else is a
facet, a regime, or a limit of this — grouped by whether it is LITERAL (a mathematical
fact about the gas) or ANALOGY (a framing that rhymes but is not the object):

| face | LITERAL / ANALOGY | which facet of the gas |
|---|---|---|
| **syndrome gas** | LITERAL (it IS G(z)) | the object itself |
| **RMT / Sato–Tate (USp(2))** | LITERAL (the monodromy) | the microscopic 2-pt law → the anti-bunching (repulsion) |
| **sheaf cohomology tr H¹_c** | LITERAL (Grothendieck–Lefschetz) | the cumulants of the gas, exactly |
| **determinantal point process** | ANALOGY (statistics only) | the sub-Poisson occupation in the dense phase |
| **spin glass** | ANALOGY | the QUENCHED disorder (over primes p); N̄ = ground-state; self-averaging = replica-symmetric, exceptional primes = RSB-like |
| **MBL / ETH** | ANALOGY | thermal (liquid, self-averaging) vs localized (condensed, exceptional) |
| **Griffiths / rare regions** | ANALOGY | the exceptional primes = rare regions driving the tail |
| **Harris criterion** | ANALOGY | RG relevance of the disorder = do exceptional primes survive asymptotically |
| **SDRG / folding tower** | ANALOGY | the FRI 2-power folding hierarchy on μ_{2^r} |
| **Landauer / entropy** | ANALOGY | the information cost of the fold; Shannon↔Boltzmann bookkeeping |
| **holography / GOS area law** | ANALOGY (but tight) | the moments are BOUNDARY-controlled (Swan_∞); bulk 4^k on the boundary |
| **Bekenstein / two-place height** | ANALOGY | the floor–ceiling squeeze bounding the entropy log N̄ |
| **black hole / replica wormhole** | ANALOGY | the large-deviation TAIL; connected saddle = the cumulant (§9.6) |
| **condensation (BEC)** | ANALOGY (sharp) | N̄≫typical = one site macroscopically occupied = exceptional |

**One-line reconciliation.** RMT gives the gas its repulsive two-point law; the sheaf
gives its cumulants exactly; the gas's phases are the thermal/localized (ETH/MBL),
liquid/condensed (BEC), replica-symmetric/broken (spin-glass) dichotomies; its disorder
is over primes (Griffiths/Harris); its boundary controls its bulk (holography); its tail
is the gravitational replica (black hole). **They all describe ONE field G(z) from
different observables.** No contradiction — the earlier "8 faces all hit the same wall"
is because they are the same object, and the wall is the quenched max_z of that object.

## 2. How sure are we this is the RIGHT object? — three things we ARE sure of, three we are NOT

### We ARE sure (these are theorems / definitions, not vibes):
1. **The gas is LITERAL, not an analogy.** G(z) = #{m-subsets : syndrome = z} is the
   DEFINITION of the C1 quantity (N̄ = max_z G(z), from the campaign statement). It is not
   "C1 is like a gas" — G(z) is an occupation field, full stop. Every other physics face
   is analogical; the gas is a renaming of the object into stat-mech language. That
   privileges it: any correct framing must reduce to statements about G(z).
2. **The reductions are exact.** cumulants of G = tr(Frob|H¹_c(𝓕^{⊗j})) by
   Grothendieck–Lefschetz (§5l) — a THEOREM, not a metaphor. So the gas ↔ sheaf
   cohomology link is rigorous.
3. **It produced falsifiable observables.** The Fano factor F=Var/Mean is a concrete
   measurable that the gas framing SUGGESTED, and measuring it (a) confirmed sub-Poisson
   repulsion in the dense regime, (b) CAUGHT an over-claim (F>1 in the crossover). A
   framing that yields checkable numbers — and that the numbers can refute — is doing
   real work, not decoration.

### We are NOT sure (the honest limits):
1. **The proof object is the SHEAF, not the gas.** The gas is the right PHYSICAL object
   (the literal field, good for intuition + observables); but the proof of C1 lives in
   tr H¹_c(𝓕^{⊗2k}) and its sub-Poisson tail bound (Lemma X). The gas tells you WHAT to
   prove (no condensation) and gives the order parameter; it does not tell you HOW. "Right
   object for understanding" ≠ "right object for the proof."
2. **No framing — gas included — has cracked the quenched wall.** The gas gave the
   moment→max bridge and the condensation picture, but the uniform sub-Poisson bound to
   depth log p is still open. The gas reorganizes the difficulty; it does not remove it.
3. **The campaign is a graveyard of framings that were "annealed-only" or "export-only".**
   RMT, spin-glass, SDRG, Landauer, holography each looked illuminating and each stopped
   at the same wall. That history counsels humility: the gas produced observables (a good
   sign the others lacked), but "produces observables" is necessary, not sufficient, for
   "will yield the proof." Until Lemma X falls, the gas is the best-supported LITERAL
   framing, not a proven-productive one.

## 3. The gas and the sheaf are FOURIER DUALS — the transfer is established (2026-07-24)

The §4-of-c1_fri caveat ("annealed κ_4<0 vs fibre-field Fano — transfer not
established") is now RESOLVED: they are Fourier transforms of each other.

Real space (z, the gas): G(z)=#{m-subsets:synd=z}, N̄=max_z G(z), Fano F=Var_z/Mean_z.
Fourier space (ξ, the sheaf): structure factor T(ξ)=Σ_{|S|=m} e_p(ξ·synd(S)) = e_m(phases),
where phases_a = e_p(ξ·(a,a²)) and e_m is built by Newton from the power sums
p_j(ξ)=Σ_{a∈μ_n} e_p(j ξ·(a,a²)) = the TRACE FUNCTIONS (Gauss sums, the T_j).

Parseval gives the exact identity (VERIFIED: n=24,m=12,p=73 → F=0.339 direct vs 0.342
via structure factor):

    F = Var_z G / Mean_z G = Σ_{ξ≠0} |T(ξ)|² / ( p^w · C(n,m) ).                     (★)

So the gas ANTI-BUNCHING (F<1, measured) IS the trace-function STRUCTURE FACTOR being
suppressed below Poisson ⟺ the m-subset phases anti-correlate ⟺ the trace functions are
sub-Gaussian. Since |T(ξ)|² is a moment of the trace functions and their cumulants are
tr H¹_c (Grothendieck–Lefschetz), (★) makes precise:

    gas no-condensation (real space)  ⟺  sheaf sub-Gaussian trace (Fourier space).

**The two "objects" are one object in two dual bases.** The "which is the right object?"
question dissolves: the gas is the z-space picture (observable, order parameter), the
sheaf is the ξ-space picture (Deligne, the proof), and (★) is the transform between them.
Proving Lemma X (sheaf, ξ) ⟺ proving no-condensation (gas, z). This is why the gas
produced the right observables — it is the Fourier image of the cohomology.

**Honest limit:** (★) establishes the transfer at the SECOND moment (Fano ↔ 2-pt
structure factor). The full no-condensation TAIL (all higher structure factors, uniform
to depth log p) is the higher-order version = still Lemma X. The bridge is proven for the
Fano; the full tail is the open uniform bound.

**CORRECTION (behavior probe `syndrome_gas_behavior_probe.md` §3, 2026-07-24) — two
over-reaches in the above, retracted:**
1. (★) is EXACT and stands (F = the ξ-space structure factor). But the further step
   "F<1 ⟺ annealed κ_4<0" is WRONG off the true-liquid regime: the Kloosterman κ_4 ≈ −1
   on EVERY tested prime, yet the fibre Fano F>1 whenever the density ratio λ/(2log p) ≲ 4
   (e.g. p=241 dens 4.2 F=1.41; p=1217 dens 0.50 F=1.87). So the annealed single-trace
   κ_4 does NOT determine the fibre Fano; F is the FULL ξ-distribution of |T(ξ)|², a
   dense-regime joint moment, not the annealed κ_4. **Drop "κ_4<0 ⇒ F<1" as a proof
   step.** The gas↔sheaf duality holds at the structure-factor level (★); it does not
   reduce to the annealed cumulant.
2. "Determinantal / DPP" is TOO STRONG: nearest-neighbour correlation g2_nn > 0 in every
   cell (≈0.06–0.77), so sub-Poisson here is an OCCUPATION-HISTOGRAM statement, not
   spatial anti-bunching on the syndrome torus. Use "sub-Poisson gas (in the dense
   regime)", NOT "determinantal/lattice DPP", absent a kernel-level test.
Also from the probe: true liquid needs λ/(2log p) ≳ 6 (not ≳1.5); and the classified
Exc set is NOT a clean w=2 condensation locus (they sit in the sparse band and look like
matched smooth controls) — Exc condensation is a w=4 claim (`syndrome_gas_w4_exc_probe.md`
supports Exc = the forced-PAIR/collision locus, not macroscopic BEC). These refine, and
in two places retract, the physical-object claims of §1–2 above; the LITERAL object and
the (★) structure-factor duality survive; the annealed-κ_4 and DPP embellishments do not.

### Net
We are sure the syndrome gas is the correct LITERAL object (it is the definition, its
cumulants are the sheaf trace by a theorem, and it yields refutable observables). We are
NOT sure it is the object that will PROVE C1 — that is the sheaf cohomology, and the
proof (Lemma X = uniform sub-Poisson tail) is open. The physics faces are facets of the
one gas, reconciled; the gas is privileged among them by being literal and generative;
but privilege among framings is not a proof, and the campaign's history says to hold even
a good framing loosely until the wall actually falls. C1 [OPEN].
