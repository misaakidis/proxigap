# Synthesis audit: three adversarial strategies against Missing Lemma X (the k-uniform sheaf large sieve)

*2026-07-23, synthesis agent. Charge: adjudicate three claimed routes past the QST wall on which
C1's Elliott–Halberstam program stalls — Strategy A (monodromy Schur-collapse of the tensor-power
conductor), Strategy B (automorphic spectral dualization to a PGL2(ℤ[i]) Kuznetsov formula),
Strategy C (p-adic / rigid-analytic monodromy regularization). Front-loaded, no overclaim, every
claim tagged. Grounded in `monodromy_layer2_attack.md §3`, `partial_c1_dispersion_route.md`,
`arithmetic_self_averaging_siblings.md §2`, and the parallel adversarial verification
`claimed_uniform_sieve_verification.md` (whose target proof is mechanism-identical to Strategy A).
Read-only wrt all owned files; NEW file only. NO COMMIT.*

**Tag legend.** `[THM]` proved · `[VERIFIED src]` confirmed against primary literature ·
`[GROUNDED]` rests on a corpus theorem/measurement · `[DERIV]` exact reasoning · `[PUN]` shared
word not shared mechanism · `[NOT FOUND]` · `[OPEN]`.

---

## 0. FRONT-LOADED VERDICT — read first

> **NONE of the three strategies is a viable path past the QST wall. All three fail, and they fail
> in exactly the two ways the corpus has already catalogued, not in a new way.**
>
> - **Strategy A (monodromy Schur-collapse)** is the **main-term-vs-error conflation** — the
>   identical error the parallel verifier isolates in the claimed proof (`claimed_uniform_sieve_
>   verification.md`, whose mechanism IS Strategy A). Big monodromy / Schur–Tannakian decomposition
>   controls the **invariant multiplicity** (`dim H^0_c/H^2_c` = the Catalan/Sato–Tate MAIN TERM =
>   the annealed L² moment the campaign already owns). It says **nothing** about the **dimension of
>   `H^1_c`** (the ERROR), which is a rank-controlled Euler characteristic fixed by
>   Grothendieck–Ogg–Shafarevich at `Θ(4^k)`, **independent of the monodromy group**. The claimed
>   "`cond_eff(F^{⊗2k}) ≪ k^C·p`" is invented — no mechanism, no source. **REDUCES-TO-WALL.**
> - **Strategy B (automorphic dualization)** is a **double category error**: (i) no bridge carries
>   F_p sheaf Frobenius traces to number-field Q(i) Maass forms (Langlands attaches automorphic
>   objects over the FUNCTION field F_p(t), never a number field — a PUN-GUARD boundary); and it
>   would still have to average the family INDEX d, not a modulus, which no Kuznetsov formula does
>   (our sums have FIXED prime modulus p). (ii) All three Qi papers prove L² / second-moment large
>   sieves = the annealed object already owned; no moment order k, no tensor power. **CATEGORY-ERROR.**
> - **Strategy C (p-adic regularization)** is **invented machinery across a characteristic barrier**:
>   there is no rigid-analytic space to interpolate over (ℤ/2^k is a finite discrete group, no weight
>   space), the prime p is the FIELD CHARACTERISTIC not a deformation parameter, our sheaves are
>   ℓ-adic (ℓ≠p) in char-p geometry while Coleman/Kedlaya machinery is char-0 p-adic coefficients,
>   and even granting all that it never engages the C^k Betti growth that IS the wall. The invoked
>   "p-adic open monodromy theorem" is a PUN on Kedlaya's LOCAL quasi-unipotence (the opposite of an
>   equidistribution/big-monodromy statement); a "p-adic DI large sieve" is `[NOT FOUND]`.
>   **CATEGORY-ERROR.**
>
> **All three leave Missing Lemma X exactly where it was: `[OPEN]`, C1 status UNCHANGED.** Not one
> supplies the single genuine ingredient the lemma needs — square-root cancellation of the Frobenius
> trace of `H^1_c` of the non-trivial isotypic components SUMMED across the twist coset, uniform in
> k to k~log N. Each strategy either controls the wrong cohomological degree (A: H^0/H^2 not H^1),
> the wrong object (B: automorphic/Q(i) not sheaf/F_p; C: rigid/char-0 not étale/char-p), or the
> wrong moment order (B: L² not k-uniform). Two of the three (B, C) additionally lean on Qi 2024,
> which is real but L²/second-moment and doubly-wrong-base — the same source the verifier already
> banked as corroborating the OPEN status.

---

## 1. Per-strategy audit

| # | verdict | core claim | exact reason it fails (no viable new ingredient in any) | reaches k-uniform? |
|---|---|---|---|---|
| **A** — Monodromy Schur-collapse | **REDUCES-TO-WALL** | Schur/Tannakian decomposition `F^{⊗2k}=⊕m_j V_j` kills most tensor-power contributions, collapsing `cond_eff(F^{⊗2k})` from `C^k` to `k^C·p`, beating QST Betti growth to reach k~log N. | Conflates MAIN TERM with ERROR CONDUCTOR. `(1/N)Σ tr(Frob|F^{⊗2k}) = [H^2_c main] + [H^1_c error]`. Big monodromy controls `dim H^0_c/H^2_c` = invariant multiplicity = `Catalan(k)` = the annealed moment ALREADY OWNED; Schur orthogonality zeros only the MEAN of non-trivial reps. It does NOT reduce `dim H^1_c = −χ_c = rank·(2g−2+#punct)+Swan = Θ(4^k)`, a RANK-controlled Euler characteristic fixed by GOS, **independent of the monodromy group** (the strategy's own premise concedes this). No alternating-sum / Betti-cancellation phenomenon exists for a single lisse `H^1_c` dimension for Schur to touch. `cond_eff = poly(k)·p` is invented, in NO source. `[DERIV, GROUNDED, VERIFIED src]` | **NO** |
| **B** — Automorphic dualization (Qi PGL2(ℤ[i]) Kuznetsov) | **CATEGORY-ERROR** | Move the stalled sheaf-side sieve to the spectral side of a PGL2(ℤ[i]) Kuznetsov formula, turn `tr(Frob_x|F_t)` into inner products of Q(i)-Maass Fourier coefficients, beat the CRT/modulus edge at N~Q. | Two independent fatal faults. (1) CATEGORY: no bridge from an F_p sheaf to Q(i) automorphic forms — Langlands attaches automorphic objects over F_p(t), never a number field (PUN-GUARD). The one real bridge in the vicinity (Deshouillers–Iwaniec/GL2 Kuznetsov) averages the MODULUS c via twisted multiplicativity; our sums have FIXED prime modulus p for every J, and the variable to average is the family index d, which is not a modulus and appears on no Kuznetsov geometric side (index≠modulus, dispersion-route §3.4). "Bypass CRT" is backwards — Kuznetsov DERIVES its power from CRT/modulus structure. (2) MOMENT: all three Qi papers prove L²/second-moment inequalities (the third explicitly bounds the SECOND moment of sym² L-functions) = the annealed/L² object owned; no F^{⊗2k}, no k. `[VERIFIED src, DERIV, PUN]` | **NO** |
| **C** — p-adic monodromy regularization | **CATEGORY-ERROR** | Treat the ℤ/2^k twist torus as a rigid-analytic family, regularize the Gauss sums via a "p-adic open monodromy theorem," apply a "p-adic DI large sieve" where rigid-analytic weight-continuity substitutes for the missing factorization. | Nothing to interpolate over and machinery applied across a characteristic barrier. (1) ℤ/2^k is a finite DISCRETE cyclic group — no p-adic disk, no rigid space, no weight-deformation parameter; p-adic interpolation (Coleman/Hida) needs exactly such a space. (2) The prime p is the FIELD CHARACTERISTIC (μ_n⊂F_p^×), fixed, NOT a deformation variable. (3) Our sheaves are ℓ-adic (ℓ≠p) étale in char-p; overconvergent/Coleman machinery is char-0 p-adic COEFFICIENTS — char-p vs p-adic confusion. (4) Even granting a fake interpolation, it never engages the `C^k` Betti growth = the actual wall. The "p-adic open monodromy theorem" is a PUN on Kedlaya's LOCAL quasi-unipotence (rigidity — the OPPOSITE of open/big monodromy); a "p-adic DI large sieve" is `[NOT FOUND]/INVENTED`. `[VERIFIED src, DERIV, PUN]` | **NO** |

**The single common failure, stated once.** All three either (i) control the wrong cohomological
degree — the mean (`H^0_c/H^2_c`, invariants, main term, annealed L²) rather than the fluctuation
(`H^1_c` dimension and its summed Frobenius cancellation) — or (ii) relabel the object (automorphic/
Q(i), or rigid/char-0) so that the F_p / USp-sheaf / k-uniform content it must deliver is quietly
dropped. Strategy A is (i) exactly; B and C are (ii), and B is additionally (i) on the moment order.
None exhibits a new step that bounds the ERROR below the full conductor.

---

## 2. Sources audit — which papers are real, what they prove vs. what is claimed

All cited primary papers are REAL and were verified at source / at abstract (here and in the
parallel notes). The gap is uniformly between what they prove and the use each strategy makes.

| source | real? | what it ACTUALLY proves | how the strategy MISuses it |
|---|---|---|---|
| **Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*** (Annals Studies 116, 1988) | `[VERIFIED src]` | Monodromy classification (SL2/Sp/SO/G2) + Deligne equidistribution ⇒ the MAIN-TERM invariant multiplicity (Sato–Tate/Catalan moment). NO polynomial bound on any error conductor of high tensor powers. | A treats it as a route AROUND Lemma X; it is an INPUT to Lemma X (identifies USp monodromy, gives the correct main term) — equidistribution = the mean, not the fluctuation. |
| **Kowalski, *The large sieve, monodromy and zeta functions of curves*** (Crelle 601, 2006) | `[VERIFIED src]` | A large sieve for Frobenius conjugacy classes; its constant Δ is governed by remainder terms depending on étale-cohomology (Betti) dimensions of the sieving support, applied with a FIXED bounded set of low-dim reps (Chavdarov generic irreducibility). | A cites it for uniform control over arbitrarily high tensor powers; Kowalski never does this — Δ grows with the support conductor, i.e. exponentially in k for the tensor-power support. |
| **Sawin–Forey–Fresán–Kowalski, *Quantitative Sheaf Theory*** (JAMS 36, 2023, arXiv:2101.00635) | `[VERIFIED src]` | Submultiplicative complexity under the six operations ⇒ `Betti(F^{⊗2k}) ≤ c(F)^{O(k)} = C^k`. This IS the wall. | A claims to beat it; supplies no mechanism. GOS gives the SHARP base `= rank² = 4` (computed at source, §3). |
| **Fu–Wan, symmetric-power Kloosterman L-functions** (math/0609274) | `[VERIFIED src]` | Sym/tensor-power L-function degrees (= cohomology dimension) GROW with k. | Corroborates the wall against A, not for it. |
| **Zhi Qi, arXiv:2404.09085** (*Spectral Large Sieve for PGL2(ℤ[i])\PGL2(ℂ)*) | `[VERIFIED src]` | An L²/second-moment spectral large sieve improving Watt via complex Bessel integrals; PGL2-type automorphic over Q(i). | B/C treat it as a machine absorbing the F_p USp sheaf index and delivering k-uniform savings. Wrong object (automorphic/Q(i), not sheaf/F_p, not symplectic) AND wrong moment (L², not k-uniform). |
| **Zhi Qi, arXiv:2407.17711** (*Twisted Spectral Large Sieve, PGL2(ℤ[i])*) | `[VERIFIED src]` | Extends DILY twisted large sieve to PGL2(ℤ[i]); still L². | Same as above. |
| **Zhi Qi, arXiv:2407.17959** (*Symmetric Square Large Sieve, PSL2(ℤ[i]); Prime Geodesic Thm*) | `[VERIFIED src]` | Bounds the SECOND MOMENT of sym² L-functions; improves Picard prime-geodesic error. | B cites it for k-uniformity; it is explicitly a second moment = annealed. |
| **Deshouillers–Iwaniec spectral large sieve; Watt; Blomer–Harcos–Michel** | `[VERIFIED src]` | Archimedean automorphic (GL2 Kuznetsov) spectral theory; average over the MODULUS. | C's "p-adic variant" of these is `[NOT FOUND]/INVENTED`; they are all archimedean, none p-adic. B averages the wrong variable (index d, not modulus). |
| **Kedlaya, *A p-adic local monodromy theorem*** (Ann. Math. 160, 2004) + Crew/overconvergent F-isocrystal quasi-unipotence | `[VERIFIED src]` | LOCAL quasi-unipotence (rigidity) of p-adic differential equations. Provides no large sieve. | C invokes it as a "p-adic OPEN monodromy theorem" — the OPPOSITE (rigidity vs equidistribution). A PUN. |
| **Coleman/Hida families, overconvergent modular symbols, p-adic L-functions** (e.g. arXiv:1909.03165, 2501.17474) | `[VERIFIED src]` | Interpolate L-VALUES over weight space to build p-adic L-functions. | C needs a rigid weight space; finite ℤ/2^k has none. Yield no large-sieve inequality. |

**Net:** every paper is genuine; not one supports the collapse/dualization/regularization it is
enlisted for. The specific load-bearing assertions — `cond_eff(F^{⊗2k}) ≪ k^C·p` (A), a
sheaf-trace→Q(i)-Maass functorial bridge (B), a p-adic DI large sieve (C) — appear in NO source and
are unsupported invention.

---

## 3. THE ONE REAL QUESTION underneath everything

> **Is the effective error conductor of `F^{⊗2k}` genuinely `~ C^k` with `C ≥ 4` (wall STANDS), or
> could big monodromy / a special feature of the USp Gauss-pair family bound the ERROR below the
> full conductor (`C < 4`, wall FALLS)?**

**STATUS: DECIDED — `C = rank² = 4` exactly for the rank-2 base; `C > 4` once rank grows with the
family. The wall STANDS. `[THM — Grothendieck–Ogg–Shafarevich]`**

**Where it is decided and how.** The error at moment order k is governed by `dim H^1_c(𝔾_m, F^{⊗2k})`,
computed directly by Euler–Poincaré / GOS (at source in `claimed_uniform_sieve_verification.md §2.2`,
consistent with `monodromy_layer2_attack.md §3.2`):
```
  dim H^1_c(𝔾_m, F^{⊗2k}) = −χ_c = rank(F^{⊗2k})·(#Sing − 2) + Σ_s Swan_s.
  rank(F^{⊗2k}) = 2^{2k} = 4^k;  on 𝔾_m the rank·(#Sing−2) term vanishes;
  Swan_0 = 0 (tame);  all ∞-breaks ≤ ½ ⇒ Swan_∞ ≤ ½·4^k.
  ⇒  Σ Betti(F^{⊗2k}) = Θ(4^k),  sharp exponential base = 4 = rank².
```
This is a **rank-controlled invariant, independent of the monodromy group**. QST's crude
`(B·c(F))^{2k}` only OVERSTATES the base; GOS pins it at exactly `rank²`. `[THM]`

**Why big monodromy cannot lower it (the decisive point against Strategy A).** Big monodromy /
Schur–Tannakian decomposition determines HOW `H^1_c` splits into irreducibles and pins the
invariants `H^0_c/H^2_c` (the MEAN — the Catalan/Sato–Tate main term). It does **not** change the
DIMENSION of `H^1_c` (the negative Euler characteristic), and there is no alternating-sum
cancellation available for a single lisse sheaf's `H^1_c` dimension. So the error stays `≈ 4^k·p^{−1/2}`,
usable only to `k = O(log p)`, while the worst-case max needs `k ~ log N = w log p` — the collision
of `monodromy_layer2_attack.md §3.3`. `[DERIV, GROUNDED]`

**Why `C < 4` is impossible with content (the salvage, refuted).** `C = r² ≥ 4`, with equality iff
`r = 2`. `C < 4 ⟺ r < 2 ⟺` rank-1/abelian sheaf `⟺` no USp/Sato–Tate content at all. There is no
restricted USp subfamily with `C < 4` and non-vacuous content. And at `C = 4` exactly, the fixed-rank
inequality is TRUE but VACUOUS: `error/main = O(k^{3/2}/√p)`, i.e. weaker than the pointwise Weil
ceiling `|S| ≤ 2√p`. `[DERIV — salvage refuted, `claimed_uniform_sieve_verification.md §2.3/§6`]`

**What "special feature of the USp Gauss-pair family" would actually have to be.** NOT a smaller
conductor (GOS forbids it), but genuine **square-root cancellation of the Frobenius trace of `H^1_c`
of the non-trivial isotypic components SUMMED over the twist coset**, uniform in k to k~log N — i.e.
the summed-fluctuation phenomenon, not a dimension bound. That statement is precisely **Missing
Lemma X = the k/d-uniform FKM/Tannakian large sieve**, and it is genuinely `[OPEN]`. Big monodromy
provably does not supply it (it gives the mean, not the summed fluctuation). This open kernel is
real, and it is the SAME single problem the dispersion route (`partial_c1_dispersion_route.md §6`)
and the sibling analysis (`arithmetic_self_averaging_siblings.md §2`) both re-derive independently —
one problem, three faces.

---

## 4. Honest bottom line for the campaign

1. **No advance.** None of the three strategies moves C1. Missing Lemma X is `[OPEN]`; C1 status
   UNCHANGED. `[DERIV]`
2. **They fail predictably, not novelly.** Strategy A = the main-term-vs-error conflation (the exact
   error of the claimed proof the parallel verifier independently graded INVALID); Strategies B and C
   = category errors (wrong number field / wrong characteristic / wrong object) compounded on the B
   side by a moment-order conflation (L² annealed relabeled as k-uniform quenched). The corpus's
   PUN-GUARD and main-term/annealed diagnostics catch all three. `[GROUNDED]`
3. **The wall is a THEOREM, not a gap in technique.** `cond_eff(F^{⊗2k}) = Θ(4^k)` is fixed by GOS,
   independent of the monodromy group. The `C < 4` salvage is refuted (needs rank < 2 = no content).
   No amount of Schur decomposition, automorphic dualization, or p-adic regularization can lower a
   rank-controlled Euler characteristic. `[THM]`
4. **What remains genuinely open and worth stating precisely.** The one real ingredient — square-root
   cancellation of `Σ_{coset} tr(H^1_c of non-trivial isotypics)` uniform in k to k~log N — is
   Missing Lemma X itself. It is the sheaf-side Deshouillers–Iwaniec analog, `[NOT FOUND]` in both
   the automorphic (Qi: L² only) and sheaf settings. A proof would be an EH-strength theorem past the
   large-sieve barrier retaining the max — extraordinary, and correctly priced. None of A/B/C is a
   step toward it; each mistakes a control of the mean, or a relabeling of the object, for a control
   of the summed fluctuation. `[OPEN]`
5. **Adjacent-but-orthogonal live lead (not moved by any of A/B/C, flagged for honesty).** The p-adic
   exceptional-set ↔ Kubota–Leopoldt/irregular-prime bridge (`partial_c1_dispersion_route.md §7`)
   touches the Siegel/exceptional half (object-a), not the k-uniform max (object-b) — and note this
   is p-adic interpolation of Bernoulli data, categorically distinct from Strategy C's p-adic large
   sieve, which does not exist. `[SPECULATIVE, not load-bearing]`

**No owned file modified. No commit. C1 `[OPEN]` unchanged.**

---

## 5. Ledger

| # | claim | tag |
|---|---|---|
| 1 | Strategy A = main-term-vs-error conflation; big monodromy controls H^0/H^2 (invariants=main term=annealed), not dim H^1_c (error) | `[DERIV, GROUNDED]` |
| 2 | `dim H^1_c(F^{⊗2k}) = −χ_c = Θ(4^k)`, sharp base `rank²=4`, GOS, independent of monodromy group | `[THM]` |
| 3 | `cond_eff(F^{⊗2k}) ≪ k^C·p` is invented; in NO source; QST gives `C^k`, Fu–Wan corroborates growth | `[VERIFIED src]` |
| 4 | Strategy B = double category error (no F_p→Q(i) bridge; index≠modulus, nothing to average at fixed prime p) + moment-order error (Qi = L²/second moment) | `[VERIFIED src, DERIV, PUN]` |
| 5 | Strategy C = invented machinery across char barrier (no rigid space over finite ℤ/2^k; p=characteristic not deformation param; ℓ-adic char-p vs char-0 p-adic; never engages C^k) | `[VERIFIED src, DERIV, PUN]` |
| 6 | Kedlaya p-adic LOCAL monodromy = quasi-unipotence/rigidity = opposite of "open monodromy"; invoked as a pun | `[VERIFIED src, PUN]` |
| 7 | all cited papers REAL; none supports its enlisted use; Qi papers are L²/second moment, automorphic/Q(i) — doubly wrong base | `[VERIFIED src]` |
| 8 | THE real question: `C ≥ 4` (wall stands) vs `C < 4` (wall falls) — DECIDED `C = rank² = 4`, wall STANDS; `C<4 ⟺` rank<2 ⟺ no USp content | `[THM]` |
| 9 | Missing Lemma X (√-cancellation of summed H^1_c Frobenius trace, k-uniform to k~log N) = the one real open kernel, untouched by A/B/C | `[NOT FOUND / OPEN]` |
| 10 | net: no strategy viable; C1 `[OPEN]` unchanged; no commit | `[VERDICT]` |

---

## Critic (adversarial final pass)

*2026-07-23, adversarial critic, final pass. Charge: (1) refute any VIABLE strategy; (2) stress-test
whether the synthesis is too hasty killing all three — in particular the C<4 hinge; (3) hunt for a
missed 4th path. Every claim tagged. Read-only; NO COMMIT.*

### C.0 Front-loaded critic verdict
The synthesis's three kills are all CORRECT and I could not resuscitate any of A/B/C — each really is a
control-of-the-mean, an object-relabel, or a moment-order swap. **But the audit's single load-bearing
theorem — `dim H^1_c(F^{⊗2k}) = Θ(4^k)`, "sharp base = rank²" — is stated with the LOWER bound merely
asserted, and its justification ("rank-controlled Euler characteristic, `rank·(#Sing−2)`") is the WRONG
mechanism on `𝔾_m`.** I re-derive it correctly below; the conclusion `C=4` survives, but for a
sharper reason (a LOCAL wild-inertia invariant at ∞), and the "`C<4 ⟺ rank<2`" gloss is imprecise.
Net: wall STANDS, verdict UNCHANGED, but the proof of the hinge needed the break-count I supply, and
there is one genuinely-under-credited frontier (fixed-`κ`=3 KMS bilinear form, §C.3).

### C.1 The C<4 hinge — re-derived correctly, with the missing LOWER bound `[DERIV]`
The audit's displayed formula (§3) writes `−χ_c = rank·(#Sing−2) + ΣSwan` then notes the rank term
"vanishes on `𝔾_m`." That is right but hollow: on `𝔾_m`, `χ_c(𝔾_m)=0`, so **the entire Euler
characteristic IS the Swan conductor at ∞** — there is no rank·(genus) contribution at all, and
"rank-controlled Euler characteristic" is a misnomer. The real object is `dim H^1_c ≈ Swan_∞(F^{⊗2k})`,
and Swan is a **local invariant of the wild inertia `P_∞`**, NOT a global-monodromy quantity. This
matters two ways:

- **It makes the anti-Strategy-A argument AIRTIGHT (stronger than the audit's).** Schur/Tannakian
  `F^{⊗2k}=⊕m_j V_j` is a decomposition under the GLOBAL geometric monodromy `G`. But
  `Swan_∞(⊕m_j V_j) = Σ m_j Swan_∞(V_j)` is ADDITIVE and totals the same number regardless of how `G`
  groups the pieces — Swan sees only the restriction to `P_∞ ⊂ I_∞`, a local subgroup Schur
  orthogonality over `G` cannot touch. So A cannot lower it: not merely "GOS fixes the dimension," but
  "the dimension is a local-at-∞ Swan number, orthogonal to global-monodromy representation theory."
- **The LOWER bound (the actual hinge) needs a break count the audit skipped.** `F` is rank-2, all
  ∞-breaks `=1/2` (`a0_monodromy_family`, `frobenius_weight_test` — MEASURED, no weight-6), local
  structure `Ind` from the ramified quadratic ext of a break-1 character (Kloosterman-type). Restricting
  `F^{⊗2k}` (= `k` copies of `F`, `k` of `F^∨`) to `P_∞`, its `4^k` characters are
  `ψ(u·Σ_{i=1}^{2k} ε_i a)`, `ε_i∈{±1}`; each has break **exactly 1/2** iff the signed sum `Σε_i ≠ 0`,
  and is **tame** iff `Σε_i = 0`. Tame count `= C(2k,k) ∼ 4^k/√(πk)` — a VANISHING FRACTION. Hence
  ```
    Swan_∞(F^{⊗2k}) = ½·(#wild characters) = ½·(4^k − C(2k,k)) = ½·4^k·(1 − Θ(k^{-1/2})),
  ```
  so `dim H^1_c = (½ − o(1))·4^k` — a **matching lower bound**, base exactly 4. **The break-cancellation
  that a "special USp feature" might hope to exploit is REAL but sub-leading (only `Θ(k^{-1/2})` of the
  tensor power goes tame); it cannot change the exponential base.** This is the honest reason `C=4`, and
  it is the lower bound the prompt asked for — QST gives only the UPPER bound `(B·c(F))^{2k}` (base
  possibly `>4`); GOS + this break count pins the SHARP base at 4 from BOTH sides. `[DERIV]`

**Correction to the "`C<4 ⟺ rank<2`" gloss.** More precisely: `C<4 ⟺` the ∞-slopes drop below `1/2`
(tame or reduced-slope `F`), which for a rank-2 sheaf means loss of the Kloosterman-type wild
equidistribution content, i.e. no genuine USp/Sato–Tate family. The audit's "rank<2" is the right
spirit but the mechanism is **slope 1/2 wildness at ∞**, a MEASURED+`[THM-mod-closures]` property of
THIS family, not a formal rank identity. **Status of the hinge: DECIDED, `C=4`, wall STANDS — but via
the ∞-Swan break count above, not the rank-Euler-characteristic argument as written.** `[DERIV, corrects §3]`

### C.2 Could I refute the kills? No. `[DERIV]`
- **A:** the collapse `cond_eff ≪ k^C p` would need Swan_∞ to go tame on all but `poly(k)` of the `4^k`
  characters. The break count forbids it (`4^k − C(2k,k)` stay wild). Dead.
- **B:** even setting aside the `F_p`↔`Q(i)` category wall, the deeper point holds — summing over the
  FULL twist character group is Plancherel/orthogonality = the diagonal = the annealed L² (this IS the
  `AGG=Σ‖W_σ‖²` identity of `monodromy_layer2 §8`); Qi's `L²` sieve lands exactly there. No moment-`k`
  object is produced. Dead.
- **C:** no rigid space, `p`=characteristic, and — decisively — a `p`-adic large sieve would STILL have
  to beat `Swan_∞=Θ(4^k)`, an `ℓ`-adic char-`p` local invariant its char-0 machinery never sees. Dead.

### C.3 The 4th-path hunt — the prompt's three candidates, honestly `[DERIV, VERIFIED src]`
- **(c) Katz, *Convolution and Equidistribution* / (b) vertical Sato–Tate:** both are the WRONG side of
  the mean/fluctuation split. CE gives equidistribution in the Tannakian convolution group; vertical
  Sato–Tate gives equidistribution over the twist family. Both are **main-term/annealed** — same
  category as A's Katz input, and an INPUT to Lemma X (they identify the USp Tannakian group), not a
  route around it. Correctly folded in by the audit. **Not a new path.**
- **(a) Kowalski–Michel–Sawin bilinear forms with trace functions (Annals 2017) — the one genuinely
  under-credited item.** The dispersion `B(α,β) = Σ_{J,J'} α_J β̄_{J'} ⟨G_J,G_{J'}⟩`
  (`partial_c1_dispersion_route §2.2`) IS a KMS-shaped bilinear form, and the KMS mechanism is NOT a
  tensor-power bound: it beats the naive large sieve by exploiting that the **autocorrelation/shift
  sheaf** (here `⟨G_J, G_{J'}⟩` as a function of the twist shift) has **bounded conductor** and is
  geometrically irreducible, giving a SECOND Weil saving on the shift variable. Crucially this lives at
  **FIXED `κ`**, where the `C^κ` Betti growth that walls everything else is simply ABSENT. So the
  decisive `w=2` case — `κ=3`, deciding `S_NP ~ d^4` vs `d^5`, which the corpus MEASURES at threshold
  (`KEY=O(1)`, no margin, `monodromy_layer2 §8.2`, `dispersion §4`) — is a **finite, decidable KMS/FKM
  computation**: the conductor and geometric irreducibility of the triple Gauss-pair autocorrelation
  sheaf. **This is honestly more tractable than "Lemma X for all `κ`" and is the true frontier.**
  HOWEVER — and this is why it is not an escape — summing over the full multiplicative twist family at
  critical density `d≈√p` gives `#sheaves ≈ conductor`, so Kowalski's large-sieve constant `Δ` collapses
  to the trivial `~p` (dispersion §4, MEASURED: restriction thins only the already-cancelling outer
  torus). KMS beats the large sieve ONLY when its bounded-conductor autocorrelation delivers a genuine
  extra saving; whether it does so for the `κ=3` triple convolution at criticality is **exactly the open
  threshold question, unresolved by any tool in or out of the corpus.** So (a) is not a missed path — it
  is **Missing Lemma X wearing its correct (KMS bilinear) clothes**, correctly flagged `[NOT FOUND]` in
  `dispersion §5` — but the audit UNDERSTATES that its fixed-`κ`=3 form dodges the `C^κ` objection and is
  a concrete computation, not an asymptotic-in-`κ` lemma. **Recommendation: the one lever worth a
  dedicated probe is the conductor/irreducibility of the `κ=3` Gauss-pair autocorrelation sheaf.** `[OPEN]`

### C.4 Critic's final verdict
No strategy is viable; all three kills stand and are correctly reasoned in outcome. The hinge is
`C=4` (wall STANDS), now with the matching lower bound the audit omitted — via the ∞-Swan break count
(`4^k − C(2k,k)` wild characters), a LOCAL invariant no big-monodromy/automorphic/`p`-adic move can
reduce. `C<4` is CLOSED, not open (it would require sub-`1/2` ∞-slopes = loss of USp content). No
genuine 4th path exists beyond the known sheaf-side Deshouillers–Iwaniec = Missing Lemma X; the KMS
bilinear form is that same lemma, with a tractable fixed-`κ`=3 sub-case (the autocorrelation-sheaf
computation) as the honest frontier. **C1 `[OPEN]` unchanged. No commit.** `[VERDICT]`

| # | critic claim | tag |
|---|---|---|
| C1 | on `𝔾_m` the whole `−χ_c` IS `Swan_∞`; audit's "rank·(#Sing−2)" mechanism is hollow, right answer is a LOCAL ∞-invariant | `[DERIV, corrects §3]` |
| C2 | LOWER bound (audit only asserted it): `Swan_∞(F^{⊗2k}) = ½·4^k·(1−Θ(k^{-1/2}))` via central-binomial break count; base 4 sharp both sides | `[DERIV]` |
| C3 | anti-A sharpened: Swan additive over Schur pieces, sees only `P_∞`, orthogonal to global monodromy — A cannot touch it | `[DERIV]` |
| C4 | `C<4 ⟺` ∞-slope `<1/2` (loss of Kloosterman/USp content), MEASURED `=1/2`; "rank<2" gloss imprecise | `[DERIV]` |
| C5 | 4th-path hunt: (b),(c) = annealed/main-term, folded in; (a) KMS bilinear = Lemma X in disguise, `[NOT FOUND]` | `[VERIFIED src]` |
| C6 | UNDER-CREDITED: fixed-`κ`=3 KMS bilinear dodges `C^κ`; decisive `d^4`-vs-`d^5` = decidable autocorrelation-sheaf computation = true frontier | `[OPEN]` |
| C7 | net: all kills stand; `C=4` wall STANDS with supplied lower bound; no viable path beyond Lemma X; C1 `[OPEN]`; no commit | `[VERDICT]` |
