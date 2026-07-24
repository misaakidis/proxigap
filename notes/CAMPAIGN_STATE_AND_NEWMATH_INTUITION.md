# C1 — campaign state + the new-math intuition (read this first)

*2026-07-23. The durable handoff: where C1 stands after the Elliott–Halberstam/monodromy arc,
and — the part that matters for continuation — the DISTILLED INTUITION for where new mathematics
must come from. Everything here is grounded in committed notes (cross-refs inline); tags per
RESEARCH_METHODOLOGY.md §3. If you are picking C1 up cold, read this, then FLAGSHIP_PROOF_LEDGER.md
§6, then the four cross-refs in §6 below.*

---

## §0. State in one paragraph

C1 (arithmetic self-averaging: the quenched worst-case list size `N̄ = max_{z≠0} G(z)` equals the
annealed/typical up to a sparse classified exceptional family) is **OPEN**, but no longer an orphan.
It is now **placed**: C1 = **Elliott–Halberstam for the Class-C (symplectic) monodromy family**,
past the large-sieve barrier `Q=√x ↔ #sheaves≈conductor` at critical density `d≈√p`; the exceptional
primes `{1217,1249,2113,2273,2657}` are the **Siegel-zero analog**; the proof framework is the
**BFI dispersion method + Deligne**. Everything reduces to **ONE named open lemma** — Missing Lemma X,
a `κ/d`-uniform (over tensor powers, at critical density) **sheaf-side large sieve / Deshouillers–
Iwaniec** for the Gauss-pair convolution family `{𝓖_J}` — and the moment route to it is now a
**two-sided theorem-level dead end** (`C=4`). The decisive `w=2` case was MEASURED this session and
**d⁴-forced in-range** (the self-averaging answer, with margin) — the sharpest positive signal the
campaign has produced.

---

## §1. The central reframing — C1 IS Elliott–Halberstam for our family
`[synthesis: arithmetic_self_averaging_siblings.md, partial_c1_dispersion_route.md]`

- Bombieri–Vinogradov PROVES self-averaging of primes over moduli **up to `Q=√x`** (the large-sieve
  edge) **and up to a sparse Siegel-exceptional set**, by the **large sieve**. That is C1's exact
  shape. Elliott–Halberstam is BV pushed **past** `Q=√x` — OPEN. **C1 = EH for the Class-C monodromy
  family.** Not "like" EH; the same problem, sheaf-side.
- The large-sieve edge `Q=√x` **is** our `#sheaves≈conductor` at `d≈√p`. Below it = annealed (owned,
  Keating–Rudnick-type variance via Katz monodromy). Past it = the quenched max = the missing `log n`.
- Progress past the edge (Bombieri–Friedlander–Iwaniec, Zhang/Polymath) uses **dispersion + Deligne/
  Weil** — our exact Frobenius machinery. The full max past the edge = full EH = a generational open
  problem; that is why C1's full form is hard. A **restricted** partial (fixed-syndrome / structured
  twists) is the realistic target.
- Everything funnels to **Missing Lemma X**. Four independent formulations all land on it (moments,
  large sieve, dispersion, amplification) — see §5. Nearest existing machinery: the 2025 `GSp(4)`
  Kuznetsov+large sieve (Lesesvre et al.) — right symmetry type, wrong category (automorphic/ℚ vs
  sheaf/𝔽_p). The porting problem is named.

---

## §2. The wall is now a THEOREM — and the key distinction
`[lemma_x_strategy_audit.md §C, claimed_uniform_sieve_verification.md]`

- **`C = rank² = 4`, sharp both sides.** The `2k`-th moment error is `tr(Frob|H¹_c(𝓕^{⊗2k}))`, and
  `dim H¹_c = Swan_∞(𝓕^{⊗2k}) = ½(4^k − C(2k,k))` — the **break count** (of the `4^k` wild characters
  `ψ(u·Σεᵢa)` of the tensor restriction to `P_∞`, all break `½`, tame iff `Σεᵢ=0`, tame count the
  central binomial). Upper bound QST, lower bound this count. **Exponential base exactly 4, forced by
  the symplectic Sato–Tate content: `C<4 ⟺` sub-`½` slopes `⟺` no USp content `⟺` trivial.** The
  moment/tensor-power route is DEAD as a theorem, not merely "not found."
- **THE DISTINCTION THAT MATTERS.** The wall bounds `dim H¹_c` (how many eigenvalues). C1 needs
  `tr(Frob|H¹_c)` (what they sum to). By Deligne every eigenvalue is `√p·(unit)`; the dimension bound
  = "all aligned"; the trace = the actual **phase cancellation**, which is far smaller when phases
  scatter, and nothing forbids scatter. **Dimension is the count; the trace is the sum; C1 lives in
  the cancellation the count can't see.** Every new-math attempt must target the TRACE.
- **Swan is LOCAL (at `P_∞`), additive over Schur pieces, blind to global monodromy** — so no
  big-monodromy / automorphic / p-adic move can shrink it (kills Strategy A airtight, and any
  "monodromy collapses the conductor" claim). `[fold-equivariant: Swan is even CONSERVED under the
  fold — a conservation law, "two-budget absence": T1 plays archimedean-ceiling vs p-adic-floor on ONE
  integer; the ℓ-adic side has one budget, Swan, conserved.]`

---

## §3. The geometry — two-place, non-archimedean skeleton + archimedean flesh
`[geometry_of_c1_and_physics_verdict.md §2/§7]`

- **Layer 1 (rarity, ANNEALED, SOLVED, non-archimedean):** a Mahler/height product on `μ_n ⊂ S¹`;
  the disorder is **ultrametric** — integer valuations = a discrete energy ladder with gaps = **the
  no-glass mechanism** (a Griffiths glass needs a *continuum* of rare-region strengths; ℤ-valued
  disorder has none). This layer is what the **PBS/holographic machine physically realizes**
  (photonics is ℂ-native = archimedean-circle-native). `[Parisi inversion: spin-glass ultrametricity
  is emergent IN the glass; ours is the INPUT geometry and FORBIDS it.]`
- **Layer 2 (strength, QUENCHED, OPEN, archimedean):** the sup-norm `max_ξ|P(ξ)|` of a Frobenius
  trace function on the `SL₂/USp` monodromy manifold — the classical **sup-norm problem for trace
  functions** (FKM / Iwaniec–Sarnak). Bulk = Sato–Tate/GUE; spikes at **deterministic algebraic
  strata** (the `z=0` fixed point, Chebotarev sporadic orbits) that no statistical theory sees.
- **The deepest form — a PERIOD-COMPARISON problem.** The decisive object `S_NP = ±p·U`, `U` a
  **p-adic unit** (Gross–Koblitz: Gauss sums = periods of Fermat curves, `Γ_p`/crystalline). The whole
  open content is `|U|_∞` = the ARCHIMEDEAN size of an EXACT p-adic period = comparing one motive's
  periods across the two completions of ℚ (crystalline vs Betti; Gross–Koblitz vs Chowla–Selberg).
  **It was never a statistics problem; it is a period problem.** This is the single most important
  reframing for new math (§6).

---

## §4. The empirical milestone — the `w=2` case is d⁴-forced
`[kappa3_autocorrelation_sheaf.md, kappa3_autocorr_numerics.md, newmath_gross_koblitz_snp.md]`

- `w=2` is the **hydrogen atom** of C1: the smallest window where the open problem exists (moments
  `k≤w` are exact combinatorics; first cohomological moment is `k=w+1=3`, the object `F_3`), and the
  marginal critical edge (`z'↔⌈w/2⌉`; `Σ_p p^{-1}` exactly harmonic-divergent). Crack the mechanism
  here and you have THE mechanism.
- **MEASURED (42 domains, `p≤4177`, exact factorized engine, cross-leg adjudicated):**
  `|S_NP| = c·d^{3.97}p^{3.00}` (R²=0.995, `c≈5–10`), sign **stably negative**, `KEY=|S_NP|/d⁴p^{7/2}
  ~ p^{-0.53}`. **d⁴-forced, d⁵ excluded by `~p`.** The corpus's old "at threshold, no margin, sign
  flips" was the `p≤577` window of a decaying curve — SUPERSEDED. In-range only; no asymptotic claim —
  but the empirical picture flipped from undecidable to **the self-averaging answer with margin**.
- **The p-adic side is COMPLETE (Gross–Koblitz):** `S_NP` is a **rational integer**, `p|S_NP`,
  `v_p=1` exactly (28/28) → `S_NP=±p·U`, `U` a p-adic unit `≈ −c·d⁴p²`. Valuations are threshold-blind
  (GK4); the answer is `|U|_∞`.
- **The fixed-κ dodge is real:** the `τ`-autocorrelation sheaf has **conductor ≤ 31, absolute,
  d-uniform** — at fixed order the `C^κ` wall is ABSENT, so `w=2` is a **finite computation**, not an
  asymptotic lemma. Degenerate locus fully classified (3 wall subgroups, `Θ(d)`), cross-confirmed by
  numerics (100% of outliers on-wall, 42/42).

---

## §5. The route-map — what is foreclosed (do NOT re-tread), with the reason

| route | verdict | the reason (one line) |
|---|---|---|
| moments / tensor powers | THEOREM-DEAD | `C=4` two-sided; error conductor `~4^k` forced by USp content |
| large sieve (L²) | INSUFFICIENT | gives `max ≤ √(#J)·typical`, short of sub-extensive by `√(#J)` |
| amplification (sup-norm) | CLOSED | Fejér identity: the amplified off-diagonal **IS** Lemma X; Weil-saturation: bounded-rank maxes saturate `2√p` |
| well-factorable dispersion | INADMISSIBLE | F1 prime-power torus; F2 family-index ≠ exp-sum-modulus (no twisted-mult) |
| archimedean smart (Subspace/BV/height) | REDUCE | all first-moment/average; exceptional configs are archimedean-generic |
| Gross–Koblitz / p-adic | COMPLETE | `v_p=1`, `U` a unit; valuations threshold-blind |
| fold-equivariant Swan | CONSERVED | Swan invariant under fold; two-budget absence |
| Deuring–Heilbronn repulsion | REDUCES | intra-modulus; inter-prime tie is only the height ceiling = Angle A |
| 8 physics faces (RMT/spin-glass/MBL/Harris/Griffiths/SDRG/Landauer/holography) | ANNEALED-ONLY | all control the bulk of an i.i.d. ensemble; blind to the deterministic-algebraic tail. Holography: EXPORT-only |

**Everything lands on the same object** (Missing Lemma X) from four independent directions. The Fejér
identity is the cleanest statement: *the lemma isn't at the end of every road; it's inside every road.*

---

## §6. THE NEW-MATH INTUITION — where a proof must come from (the heart of this note)

Seven principles, distilled from the whole route-map. New attempts should be checked against these.

1. **Target the TRACE, never the dimension.** Every dead route bounded `dim H¹_c` (exponential,
   forced). The live object is `tr(Frob|H¹_c)` = phase cancellation among `dim` unit-vectors of length
   `√p`. Any attempt that ends by bounding a dimension, a rank, a conductor, or an `L²` mass has
   already lost — those are the count, not the sum. *Force phase cancellation from structure specific
   to our object.*

2. **It is a PERIOD problem, not an analytic one.** `|U|_∞` is the archimedean size of an exact
   p-adic period (Gross–Koblitz). The right toolbox is **period theory / motivic** — Gauss sums as
   periods of Fermat/Jacobi-sum motives, the comparison isomorphism between crystalline (p-adic, where
   we have the EXACT value) and Betti (archimedean, where we need the SIZE) realizations. Chowla–Selberg
   is the archimedean period formula to the Gross–Koblitz p-adic one; the missing bound is a
   **period-comparison / transcendence-measure** statement. This is the deepest and most likely-correct
   new direction, and the least explored. **Nobody has attacked `|U|_∞` as a period.**

3. **Exploit the FIXED-κ dodge — `w=2` is a finite computation.** At the decisive order the `C^κ`
   wall is absent (τ-sheaf conductor ≤ 31, d-uniform). So the `w=2` case is not a lemma-for-all-`k`; it
   is a **specific bounded-conductor computation**. The KMS bilinear-form mechanism (a *second* Weil
   saving on the shift variable) is the right tool. The obstruction is precise: the saving lands on `t`
   (already Layer-1's), and the needed `√(#τ)=d` saving is **circular** — the `τ`-face sum is exactly
   the **Vinogradov sixth moment** `d⁵Σ_m|W_m|⁶`. *New math must break that circularity* — e.g. a
   genuine trilinear/hybrid-conductor bound, or a Stepanov argument on the reduced atom.

4. **The reduced atom is a one-variable Stepanov target.** `|Σ_{r∈μ_s} tw(r)·I(λ(r);·)| ≤ C·s^{2/3}·p²`
   — one bounded-conductor trace function, one variable, exponent = the Stepanov ceiling — would force
   `α=4` (hence the `w=2` case of the joint half). This is concrete, decidable, and **not** an
   asymptotic-in-κ lemma. Stepanov's method (auxiliary polynomial, high-order vanishing) attacks the
   trace directly — aligned with principle 1.

5. **Main-term vs fluctuation — the empirical `d⁴` may be a MAIN TERM.** The numerics show the `τ`-
   fluctuations CANCEL and a systematic negative bias carries `S_NP`. If that bias is a **computable**
   arithmetic main term (a Jacobi/Gauss-sum combination — the `k=2` `−s`-overcount analog at `k=3`),
   then the genuine cohomological fluctuation is SMALLER than `d⁴p³`, and the `k=3` joint half closes.
   *Identify the main term exactly* (probe running as of this writing). This is the sharpest near-term
   target: it converts an empirical `d⁴` into a derived one.

6. **BELIEVE the self-averaging — the proof is missing, not the truth.** Measured GUE-genericity,
   proven big monodromy (quantum-chaotic ⇒ ETH), the `d⁴` empirical result, and the ultrametric
   no-glass mechanism all say C1 is TRUE. Do not waste effort seeking a counterexample in the generic
   family (exhausted at scale); a counterexample, if any, is a deterministic-algebraic sporadic stratum,
   not a glass. Attempts should be *proof*-seeking, not *disproof*-seeking.

7. **Work at BOTH places at once.** C1's residue lives at the interface of the ultrametric place
   (rarity, solved) and the archimedean place (strength, open), tied only by the **product formula**.
   Single-place tools fail (archimedean-alone: exceptional configs are generic; p-adic-alone:
   valuations threshold-blind). The period comparison IS the two-place object; T1's own move (archimedean
   ceiling × p-adic floor on one integer) is the toy version that worked for the condensate — the open
   problem is its `H¹`/trace analog, which the fold-conservation result shows does NOT exist naively.
   New math must couple the places in a way T1's integrality does for `Λ₀` but for the moving cluster.

---

> **⭐ TO FINISH THE PROOFS, READ `COMPLETION_PLAN_C1.md`** — the distilled intuition
> (period problem / trace-not-dimension / connected-period pQ_NP / p-direction
> anisotropy / inverse-black-hole sign) + the 5-target roadmap (A period bound, B
> Hodge-index sign, C w=4 remnant test [script ready], D Stepanov atom, E asymptotic
> anisotropy check) with sequencing and each target's first concrete step.

## §7. The concrete live targets (in priority order)

1. **Main-term identification of `U ≈ −c·d⁴p²`** — DONE, PARTIAL/RE-ENCODES (`mainterm_snp.md`) and
   the fork RESOLVED by the period-core probe (`period_core_hasse_davenport.md`): the `k=3` joint half
   does **not** close by an exact relation (k=3 PTE defect is genuinely nonzero; k=2 rigid, PTE≡0 by
   Newton). But the target is now sharply localized: the `d⁴p³` signal + the (26/26) negative sign live
   ENTIRELY in one **connected quadric period `pQ_NP`**; the disconnected Gauss-monomial leg is a
   subleading (d^2.6 vs d^4.3), mostly-positive red herring. → makes target 3 concrete.
2. **The reduced atom** — the one-variable Stepanov bound `≤ C·s^{2/3}·p²` (principle 4).
3. **Period-comparison attack on `|U|_∞`** (principle 2) — the deepest, most speculative, least
   explored; needs a period-theorist's toolkit (crystalline↔Betti comparison, transcendence measures).
4. **Break the KMS τ-circularity** (principle 3) — trilinear/hybrid-conductor repair.
5. **Chebyshev-basis (attempt C) and Halász large-values (attempt D)** — the two new-math attempts that
   died un-run; C is predicted to break by Weil-saturation, D (large values) is the least-explored
   non-moment tool but likely also lands on Lemma X.

**Endpoint.** When 1–2 resolve, C1's status is either (a) the `w=2`/`k=3` joint half CLOSED (a genuine
unconditional advance — first movement of the gate), or (b) fully mapped with the residual named — at
which point the deliverable is the **paper**: covered strip (conditional on C1) + unconditional sectors
+ C1 positioned as *the* named open problem (Jo 2026/1432 §5.4 endorses this) with the complete
route-map + the two-sided `C=4` wall + the `d⁴` empirical result as the evidence base. The paper waits
on user GO.

---

## Cross-refs (the four to read after this)
`FLAGSHIP_PROOF_LEDGER.md §6` (T1–T5, C1 status) · `arithmetic_self_averaging_siblings.md` (the EH
placement) · `lemma_x_strategy_audit.md §C` (the two-sided wall + the frontier) ·
`kappa3_autocorrelation_sheaf.md` (the d⁴ milestone). Then `geometry_of_c1_and_physics_verdict.md`
(the two-place/period geometry) and `newmath_gross_koblitz_snp.md` (the p-adic completion).
