# Big monodromy vs the QUENCHED worst-case: does Layer-2 reach C1, or stall at annealed?

*2026-07-23. Depth attack on the campaign's central open conjecture C1 (arithmetic
self-averaging) via the big-monodromy / Layer-2 route (`monodromy_setup.md`,
`monodromy_w2_problem.md`, `layer2_monodromy_attempt.md`, `layer2_what_we_know.md`).
Task: (1) advance the STATE.md checkpoint "pin the k=3 twist weights to `p^{5/2}`";
(2) adjudicate whether Deligne equidistribution reaches the WORST-CASE (max over ξ /
generators) bound on `N̄`, or only the typical — the make-or-break for whether monodromy
beats the dead moment routes. Every claim tagged per RESEARCH_METHODOLOGY.md §3;
Katz/Deligne facts verified at source. Impossibility recorded as a neutral structural
lemma (§7 methodology), not a failure.*

---

## VERDICT (front-loaded)

**OBSTRUCTION, with a partial ADVANCE on the checkpoint. Big monodromy does NOT reach the
quenched worst-case; it stalls at the ANNEALED/typical — the SAME wall the moment routes
hit. The monodromy route does not *evade* the mean→max gap, it *re-expresses* it as the
`k`-non-uniformity of Deligne's discrepancy, and that discrepancy provably fails at
exactly the moment order the worst-case needs.** [DERIV, neutral structural lemma]

Two findings, one per task item:

1. **k=3 weight checkpoint — REACHED, but it is the annealed half.** [THM-modulo-two-classical-
   closures + MEASURED] The per-class weight `|F_3(J;J')| ≤ C·p^{5/2}` (one √ below pointwise
   Weil `p^3`) is proved uniformly in `d` by A0(1)–(5) + FKM Prop 1.1 + Goursat–Kolchin–Ribet,
   modulo two bounded classical finite checks (`a0_monodromy_family.md`), and cross-checked
   here numerically: the Frobenius `r=2` test shows paired classes quantized at *exactly*
   weight `3.00`/`4.00` and non-paired max exponent `2.58 < 2.9` — **no weight-6 (Weil-wall)
   component in any class** (`experiments/frobenius_weight_test.py`, re-run this session,
   d=5 and d=9). So the STATE.md NEXT ACTION is essentially discharged. **But pinning it does
   NOT move the quenched question**: `p^{5/2}` is the *per-class* (Layer-1) weight; summed over
   the `~d^{2k-1}` twist classes it gives the triangle `d^5 p^{7/2}`, which is the annealed
   bound. The quenched worst-case needs the *summed* cancellation `d^5→d^4` (Layer 2) — a
   different object the weight computation does not touch.

2. **Quenched vs annealed — the adjudication.** [DERIV] Deligne equidistribution controls the
   worst-case `max_ξ |P(ξ)|` (= list size `Λ_max` = cluster count `N̄`, the ℓ∞ of the fiber
   counts, `monodromy_coding.md` §3) **only if** its error term — the Weil-II *discrepancy*
   at moment order `k` — stays sub-dominant up to `k ~ log N = w·log p` (the order that
   resolves the max over `N = p^w` values). It does not. The discrepancy is
   `≈ C^k·(conductor)/√p`, **exponential in `k`** (Betti growth of the `2k`-fold tensor sheaf,
   Quantitative Sheaf Theory), so it certifies only `k = O(log p)` moments = the *bulk /
   typical* distribution. At critical density `d ≈ √p` the family has `≈ p^{k-1/2}` classes at
   order `k` — **`#sheaves ≈ conductor`**, the large-sieve room is exactly zero. Equidistribution
   therefore delivers the ANNEALED (typical `N̄`) and stalls precisely at the ANNEALED→QUENCHED
   step, `w·log p / log p = w` moment-orders short of the max. This is the sup-norm problem for
   the trace function `P`, and it is the same `√p` wall as Bourgain P5 / the moment MGF.

**Bottom line for C1.** The big-monodromy route is a genuine, live *vehicle* for the moment
axis (Layer 1 is banked, the object is correctly geometrized), but on the make-or-break
question it lands where the moment routes land: it proves the typical/annealed `N̄`, and the
worst-case (the entire content of C1) is gated on a `k`-uniform (≡ `d`-uniform at critical
density) discrepancy bound that is **[NOT FOUND]** and, by the Betti-growth mechanism named
below, is not a bookkeeping gap but the wall itself. No new claim is banked as proved.

---

## 1. The chain: from C1's quenched `N̄` to Deligne's discrepancy

The route's logical spine, made explicit so the failure point is unambiguous:

```
C1 (self-averaging)  ⟸  worst-case N̄ = Λ_max sub-extensive        [the open gate, FLAGSHIP §6]
Λ_max                =  ℓ∞ of fiber counts {X_z}  =  max_ξ-type extreme of |P(ξ)|
                                                                    [monodromy_coding.md §3]
max_ξ |P(ξ)| ≤ √(s·polylog)  ⟸  (V) uniform in k up to k ~ log N   [moment→max / ℓ^{2k}→ℓ∞]
(V) at fixed k               =  the ANNEALED / typical moment R_k   [bulk]
(V) uniform in k             =  the QUENCHED / worst-case           [tail/extreme]
(V) uniform in k             ⟸  Deligne equidistribution uniform in k
                             ⟸  discrepancy D_k = o(main) up to k ~ log N   ← THE FAILURE POINT
```

Every arrow left of the failure point is banked or elementary. The route lives or dies on
the last arrow: **is Deligne's discrepancy uniform in the moment order `k` up to `k ~ log N`?**

Note the PUN-GUARD: two "quenched"s exist. (a) worst-case over the disorder = over primes
`p` (C1's self-averaging proper); (b) worst-case over `ξ` / over generators `f₂` at fixed `p`
(the ℓ∞ / max cluster). The monodromy route targets **(b)** — the max over the equidistributing
variable `ξ` at fixed `p` — which is what `Λ_max`/`N̄` is. This note adjudicates (b). (b) feeds
(a) but is not identical to it; the reduction `Λ_max = ℓ∞_ξ` is the corpus's, not re-derived here.

---

## 2. Item 1 — the k=3 weight, re-derived and cross-checked

### 2.1 What the checkpoint is (STATE.md NEXT ACTION)

`R_3 = D_3 + N_3 + error`; the `error` at `w=2` first appears at `k = w+1 = 3` (below it,
`k ≤ w` is Newton–Girard-exact twist-pairing combinatorics, no cohomology — re-verified this
session: `verify_monodromy_w2_twist.py` PASSES Q1–Q4, `R_2 = 2s²−s` assembled exactly at
p=41,97). The falsifiable object is the **k=3 twist spectrum**: for each sum-resonant twist
tuple `(J;J')` with `Σj ≡ Σj'` (Q4 torus rule), the correlation `F_3(J;J')` must sit at the
Deligne scale `p^{5/2}`, one √ below the pointwise Weil budget `p^3`. If any non-paired class
sat at `p^3`, (V) would fail (accidental family); the claim is every one is `≤ p^{5/2}`.

### 2.2 Numeric cross-check (this session)

- `verify_monodromy_w2_twist.py` (d=2, d=3): non-paired sum-resonant `max/p² = 4.83` (p=41)
  `→ 18.34` (p=97). The ratio **grows** (excludes the naive `p²`); the growth is `~√p`
  consistent with `p^{5/2}` (`p^{5/2}/p² = √p`; `√(97/41) ≈ 1.54` per-√p, and paired sit
  cleanly at `~p^3`). [MEASURED, reproduced]
- `frobenius_weight_test.py` (d=5/p=41, d=9/p=73): the `r=2` Frobenius amplification separates
  weights (a weight-`W` component grows like `p^{rW/2}`, so `r=2` exposes any hidden weight-6).
  Result: **paired classes quantized at exactly `exp_2 = 3.00 / 4.00`; non-paired max
  `exp_2 = 2.58 < 2.9`** — no weight-6 twist-isotypic component anywhere. One class
  (`(0,1,3);(0,2,2)`) has a deep `r=1` cancellation (exp_1=1.11) exposed by `r=2` (purity
  +1.07) but still lands at `2.18`, well under `p^{5/2}`. [MEASURED, reproduced — cancellation-proof]

This is a *certificate*, not a proof of (V): it kills the concrete failure mode (a `p^3`
resonant component) but says nothing about the sum over classes.

### 2.3 The proof status of the per-class bound

Per-class `|F_3(J;J')| ≤ C p^{5/2}`, uniform in `d`, is **Layer 1 = [THM-modulo-two-classical-
closures]** (`a0_monodromy_family.md`, `layer2_what_we_know.md` §3): the diophantine inputs
A0(1) irreducibility (`Σ_t|T_j|² = p(p−1) − ρ^j(−1)p`, verified 1e−11), A0(2) pairwise
distinctness (`|Σ_t T_j T̄_{j'}| = p^{3/2}`, verified 1e−13), A0(3) 4th-moment `M_4→2` ⟹ Larsen
(SL₂-type, dihedral excluded), A0(4) determinant = torus selection rule, A0(5) no hidden
rank-1-twist isos (measured); then Goursat–Kolchin–Ribet makes the non-paired 6-fold tensor
`𝓖_J ⊗ 𝓖_{J'}^∨` have no trivial subquotient, and Weil II gives `p^{5/2}`. The two residual
closures — upgrade A0(5) to a theorem, exclude the finite Larsen branch — are paper-scale,
`d`-independent, classical (`a0_monodromy_family.md` §"Where this leaves…").

**Assessment of item 1: the checkpoint is REACHED (proved-mod-classical + measured). It does
not advance the quenched question — it is the annealed half. See §3–§4.**

---

## 3. Item 2 — the quenched adjudication: the exact error term and why it stalls

### 3.1 What Deligne equidistribution delivers, precisely

[VERIFIED source: Deligne, *Weil II*; Katz–Sarnak *Random Matrices, Frobenius Eigenvalues and
Monodromy* (AMS Colloq. 45), quantitative form; Numdam Astérisque 228 "Equidistribution
theorems d'après Deligne et Katz"; a *quantitative* Deligne equidistribution with explicit
Erdős–Turán discrepancy: Monatshefte f. Math. 2025, s00605-025-02148-0.]

For a lisse sheaf `𝓕` on a base of `N` `𝔽_p`-points with geometric monodromy `G`, the
normalized Frobenius traces `θ_ξ` equidistribute for the Haar measure of `G`'s maximal compact,
with, for any class function `f`,
```
  (1/N) Σ_ξ f(θ_ξ)  =  ∫ f dμ_Haar  +  D_N(f),
      |D_N(f)|  ≤  (test-function complexity of f) · (Σ Betti numbers of 𝓕) · N^{-1/2}.
```
The **discrepancy** `D_N` is a *weak-\** control: it is small only against **fixed** test
functions `f`, with the error scaling as `Betti(𝓕)/√N` (Weil II). Taking `f = |trace|^{2k}`
(the `k`-th moment) makes the relevant sheaf the `2k`-fold tensor construction `𝓖^{⊠2k}`, and
```
  R_k = (1/N) Σ_ξ |P(ξ)/√s|^{2k}  =  k!  +  D_k,     |D_k| ≤ C · Betti(𝓖^{⊠2k}) · p^{-1/2}.
```

### 3.2 The error is EXPONENTIAL in the moment order (the mechanism)

[VERIFIED-ABSTRACT: Sawin–Forey–Fresán–Kowalski, *Quantitative sheaf theory*, JAMS 36 (2023),
arXiv:2101.00635 — "the six operations are continuous: complexity of the output is bounded in
terms of the complexity of the inputs," with "a complement on characteristic cycles of tensor
products," and complexity bounds the sum of Betti numbers, uniformly in `p`.]

Continuity of the six operations gives a **submultiplicative** complexity under tensor product,
`c(𝓕 ⊗ 𝓖) ≲ c(𝓕)·c(𝓖)`. Hence for the `2k`-fold tensor power the Betti sum grows
**exponentially in `k`**:
```
  Betti(𝓖^{⊠2k})  ≤  c(𝓖)^{O(k)}  =  C^k,     C > 1 fixed (C ≳ (rank)² ≳ 4 for the rank-2 𝓕_j).
```
Therefore the discrepancy at moment order `k` is
```
  |D_k|  ≈  C^k · p^{-1/2}.                                         [the exact error term needed]
```
This is `o(1)` — i.e. equidistribution is *meaningful*, the `k`-th moment is genuinely
Gaussian — **only for `k ≤ (log p)/(2 log C) = O(log p)`.**

### 3.3 The order the worst-case needs, and the collision

The max over `N = p^w` values is resolved by `ℓ^{2k} → ℓ∞` only at
```
  k  ~  log N  =  w · log p    (Markov: union bound N·k!/λ^{2k} < 1 forces k of this order to
                                pin λ = O(√log N) = the sub-extensive worst-case).
```
Compare: **usable `k = O(log p)`  vs  needed `k ~ w·log p`.** The discrepancy `C^k p^{-1/2}`
exceeds the main term `k!` and swamps it a factor `~w` in log-order *before* `k` reaches the
max-resolving range. Concretely, at critical density `d ≈ √p`, the number of twist classes at
moment order `k` is `d^{2k-1} ≈ p^{k-1/2}` = **the conductor scale**: the large sieve that would
save the summed cancellation has `#sheaves ≈ conductor`, so there is no room
(`layer2_monodromy_attempt.md` §2, `layer2_what_we_know.md` §4).

### 3.4 The identification (the note's one structural contribution)

> **Neutral structural lemma.** For this family the following three are the SAME statement:
> (i) Deligne's discrepancy `D_k` is uniform in the moment order `k` up to `k ~ log N`;
> (ii) the Tannakian/FKM large sieve over `{𝓖_J}` is uniform in `d` at `d ≈ √p`
>      (Layer 2, the `d^5→d^4` saving);
> (iii) the quenched worst-case `N̄ = Λ_max` matches the annealed/typical `N̄`
>      (the mean→max, the "one factor `log n`" of C1).
> All three fail at the identical place — `#sheaves ≈ conductor` at critical density — because
> the equidistribution error is exponential in `k` while the family grows exponentially in `k`
> at the same rate. Big monodromy re-expresses the annealed→quenched gap; it does not remove it.

This makes precise, on the AG side, the moment-side [THM, negative] of
`self_averaging_synthesis_2026-07-23.md` §2 and FLAGSHIP §9: *bounded-order moments give only
the annealed bound; the order that would give quenched (`k ~ log N`, resp. the MGF at
`s* = Θ(n log q)`) is `Ω(log N)`-order control = the full worst case*. The AG face and the
moment face hit the wall at the same `k`, for the same reason (error grows as fast as the object).

### 3.5 Why this is the sup-norm problem (not a fixable bookkeeping loss)

[VERIFIED source: Fouvry–Kowalski–Michel, *Trace functions over finite fields and their
applications* (Pisa lectures / survey); trace-function sums obey `|Σ_x F(x)| ≤ cond(F)·√q`
pointwise, while the *average* size over the family is `√(typical) ≪ √q`.]

`max_ξ |P(ξ)|` sitting below the trivial pointwise Weil ceiling `w√p` (= the annealed ceiling)
is exactly the **sup-norm problem for the trace function `P`**. Equidistribution controls the
*typical* value (`√s`); Weil controls the *pointwise ceiling* (`w√p`); the true max sits between,
and the general machinery does not reach it — the gap is a genuine open problem, not a lossy
assembler. The measured k=3 weight `p^{5/2}` — strictly between the naive `p²` and the Weil `p³`
(§2.2) — is a concrete, second-moment-of-the-family instance of exactly this in-between region:
real cancellation below Weil, but not down to the level a `k`-uniform statement would need.

---

## 4. Why this beats — and does not beat — the dead moment routes

The task's live hope: "Deligne equidistribution controls the FULL distribution including the
TAIL, and `Λ_max` is an extreme of that distribution, so big monodromy could give quenched where
moments give only annealed."

**The hope is structurally sound but quantitatively defeated.** Equidistribution *does* aim at
the whole distribution, and a Gaussian family of `N` values *would* have sub-extensive max
`√(s log N)`. The defeat: equidistribution certifies the Gaussian shape only in the **bulk**
(fixed `k`, or `k = O(log p)`), because the discrepancy that certifies the tail down to
frequency `1/N` requires `k ~ log N` moments, at which order the discrepancy `C^k/√p` is `≫ 1`.
So equidistribution controls the tail **only down to the frequency where `C^k/√p` first exceeds
`k!`** — the bulk — and beyond that the tail is bounded only by the trivial pointwise Weil
ceiling. The extreme value lives in the uncertified region. **The tail-control the hope needs is
precisely the `k`-uniformity that fails.** Big monodromy gives strictly more *structure* than the
moment routes (it geometrizes the object, banks Layer 1, names `𝓖_J`), but on the make-or-break
quantity it gives the same *bound*: annealed, not quenched.

---

## 5. Honest outcome (methodology §7)

**Primary: OBSTRUCTION** — a neutral structural lemma (§3.4): the big-monodromy/Layer-2 route
reaches the ANNEALED worst-case and stalls at the annealed→quenched step, the same `√p` wall as
the moment routes, because Deligne's discrepancy is exponential in the moment order (`C^k/√p`,
Quantitative Sheaf Theory) and so is `k`-uniform only to `k = O(log p)`, while the worst-case
max needs `k ~ log N = w log p`. Equidistribution does not evade the mean→max gap.

**Secondary: ADVANCE (checkpoint discharged, but off the critical path)** — the k=3 per-class
weight `p^{5/2}` is proved-mod-two-classical-closures and cross-checked numerically here (no
weight-6 Frobenius component). This closes the STATE.md NEXT ACTION as stated, but it is the
annealed half; the quenched gate does not move.

**The exact remaining lemma (if anyone continues the route):** a `k`-uniform (≡ `d`-uniform at
`d ≈ √p`) Tannakian/FKM large sieve for the triple-and-higher Gauss-pair convolutions `{𝓖_J}` —
i.e. a Deligne-discrepancy bound whose error is **sub-exponential in `k`** in the regime
`#sheaves ≈ conductor`. This is `[NOT FOUND]` (lit sweeps #13/#15/#19; Katz *Convolution and
Equidistribution* predicts cross-orthogonality but is "not packaged for `C3_J`" and is a
*fixed-object* theory; QST's Betti bounds are polynomial-in-complexity but exponential-in-`k`,
catastrophic here). Naming it does not make it available — the exponential-in-`k` growth is the
wall, not an artifact of current packaging.

**INCONCLUSIVE residue (the one exact computation that would flip OBSTRUCTION→refutation-or-proof
at `w=2`):** decide whether `Σ_{(J;J') non-paired} F_3(J;J')` at `d ≈ √p` cancels to `d^4 p^{7/2}`
or sits at `d^5 p^{7/2}`. Per-class + Frobenius weight is not enough (both scenarios have the same
per-class `p^{5/2}`); the summed cancellation is a genuine cohomological computation of the
`H^•_c` of the *union* over classes (or a proof that the phases of `F_3` — measured
equidistributed on the circle, not Gauss-monomial-shaped, `layer2_what_we_know.md` §1 — genuinely
mix uniformly in `d`). The measurement says `|NP|/(d^4 p^{7/2}) = O(1)` with **no margin**
(`KEY = O(1)`, δ=0 boundary, sign flips) — so even the numerics cannot separate `d^4` from
`d^4·polylog`; the object is exactly at threshold.

---

## 6. Status table

| item | status |
|---|---|
| k=3 per-class weight `p^{5/2}`, uniform in `d` | **[THM-mod-two-classical-closures]** (A0(1)–(5)+FKM+GKR) + **[MEASURED]** (no weight-6, `exp_2 ≤ 2.58`, this session) |
| STATE.md NEXT ACTION ("pin k=3 twist weights to `p^{5/2}`") | **DISCHARGED** — but it is the annealed half; does not move the gate |
| Deligne discrepancy at order `k` = `C^k · p^{-1/2}` | **[VERIFIED-ABSTRACT]** — QST tensor-power Betti growth (JAMS 2023) + quantitative Deligne (Monats. 2025) |
| usable `k = O(log p)`  vs  needed `k ~ w log p` for the max | **[DERIV]** — the exact stall order |
| `k`-uniform ≡ `d`-uniform ≡ mean→max (one statement) | **[DERIV]** — §3.4 structural lemma |
| big monodromy reaches the QUENCHED worst-case `N̄`/`Λ_max` | **[NO]** — stalls at annealed, same `√p` wall as moments; = the sup-norm problem |
| `k`/`d`-uniform large sieve at `#sheaves ≈ conductor` | **[NOT FOUND / OPEN]** — the irreducible core; exponential-in-`k` error is the wall |
| the decisive `w=2` computation (`d^4` vs `d^5` for `Σ NP`) | **[OPEN]** — measured at threshold (`KEY = O(1)`, no margin) |

---

## 7. Reconciliation with the corpus (no contradiction, one sharpening)

Consistent with and sharpening: `layer2_monodromy_attempt.md` ("the monodromy route does not
evade the `√p` wall, it *is* it"), `layer2_what_we_know.md` ("Layer 2 = a `d`-uniform large sieve,
`#sheaves ≈ conductor` = the `√p` wall"), `self_averaging_synthesis_2026-07-23.md` §2 (bounded
moments → annealed only; MGF at `s*=Θ(n log q)` = full worst case), FLAGSHIP §6/§9 (moment routes
dead; monodromy Layer-2 = live vehicle #2, diagonal half [THM], joint half OPEN). **The sharpening
this note adds:** the moment-side "annealed→quenched needs `Ω(n)`-order control" and the AG-side
"`d`-uniform large sieve" are the *same* failure, and the mechanism is nameable — Deligne's
discrepancy error `C^k/√p` (QST, exponential in `k`) is `k`-uniform only to `k=O(log p)`, exactly
`w`× short of the `k ~ log N` the worst-case max demands. That is *why* equidistribution controls
the typical `N̄` and not the max, in one sentence, at source.

The monodromy Layer-2 route remains **[OPEN, live]** as a vehicle for the moment/typical axis; it
is **not** a route to the quenched worst-case that C1 needs, unless the exponential-in-`k`
discrepancy is beaten — which no theorem in or out of the corpus does.

---

## §8. CLM stripe-regrouping port — phase-preserving attempt on Σ_{non-paired} F_3

*2026-07-23 continuation. Coordinator asked: port CLM (Chung–Liu–Mitzenmacher, Lemma 3.3)
stripe-grouping to the non-paired twist classes, PHASE-PRESERVINGLY, and decide (a) closes to
`d^4`, (b) reproduces `d^5` (phases don't regroup), or (c) reduces to a decidable cohomology.
See `lit_clm_kwise_moment_method.md`.*

### VERDICT: outcome (b), SHARPENED — with a genuine structural gain over CLM's own move.

**The CLM stripe-regrouping ports EXACTLY and is genuinely phase-preserving; it cancels the
MAIN term for free (via Layer-1 non-isomorphism, no magnitudes discarded) — which CLM's own
AG-magnitude version cannot. But the `d^4` target lives entirely in the residual Weil ERROR of
the aggregated sheaf, whose Betti number grows as `d^4` per sector and reproduces `d^5` when
summed. The phase cancellation the numerics show (`S_NP ~ d^4`) IS that error cancelling, and it
is the identical `#sheaves ≈ conductor` large sieve — §3's exponential-Betti wall, reached from
the CLM side.** [DERIV + MEASURED] No advance to `d^4`; the obstruction is confirmed and
mechanized from a second, independent direction.

### 8.1 The port is an EXACT sign-preserving identity (not an AG bound)

CLM's "stripe" = a fixed torus sector `σ = Σj (mod d)` (the Q4 selection rule already forces
`Σj ≡ Σj'`, so ALL correlations live inside sectors). Group the Mellin/tensor vectors by sector
and aggregate BEFORE any magnitude step:
```
  W_σ := Σ_{J: Σj=σ} G_J ,   G_J = T_{j1}T_{j2}T_{j3},
  AGG := Σ_σ ‖W_σ‖²  =  Σ_{(J,J') same sector} ⟨G_J,G_{J'}⟩  =  PAIRED + S_NP.
```
This is EXACT and sign-preserving — no AM–GM, no `|·|`, no triangle inequality. It is the
faithful analog of CLM's regrouping, but where CLM writes `|v_A v_B v_C v_D| ≤ ½(v_A²v_B²+…)`
(discarding signs), we keep the complex `⟨G_J,G_{J'}⟩` intact inside a genuine squared norm.
**This is the one place the port strictly improves on CLM: `‖W_σ‖²` retains every phase.**

### 8.2 Measured (this session, `scratchpad/clm_stripe_dense.py`, dense t-line, p ≤ 577, d ≤ 24)

- **Identity verified** (S_NP recovered as AGG − PAIRED consistently). [MEASURED]
- **S_NP sits at `d^4`, not `d^5`:** `|S_NP|/(d^4·p^{7/2})` is O(1) and flat–decreasing
  (0.58, 0.97, 0.68, 0.57, 0.45, 0.46, 0.23, 0.30 across the family), while
  `|S_NP|/(d^5·p^{7/2})` decreases monotonically (0.19 → 0.013). Confirms the corpus's
  `KEY = O(1)` — the true cancellation holds. [MEASURED]
- **Within-sector INCOHERENCE (the main-term cancellation):** `AGG/strict-diag` = 2.8, 3.6–4.0,
  4.3, 4.6, 5.0, 5.1 — **O(1), growing only weakly, NOWHERE near `d²`** (= 9, 81, 169, 324, 576).
  So the ~`d²` vectors `{G_J : Σj=σ}` sum INCOHERENTLY (`‖W_σ‖² ~ d²·‖G‖²`, the orthogonal value),
  NOT coherently (`d^4·‖G‖²`). The regrouping exposes the cancellation as a manifest fact. [MEASURED]

### 8.3 Why it still does not close (the sheaf-theoretic form of the wall)

`W_σ` is the trace function of the **aggregate sheaf** `𝓗_σ = ⊕_{J:Σj=σ} 𝓖_J`, of rank
`~d²·rk(𝓖_J)`. Its second moment is
```
  ‖W_σ‖² = Σ_t |W_σ(t)|²  =  (mult. of 𝟙 in 𝓗_σ⊗𝓗_σ^∨)·p  +  (Weil error).
```
- **Main term — cancels PHASE-PRESERVINGLY for free.** The multiplicity of `𝟙` is
  `#{(J,J'): 𝓖_J ≅ 𝓖_{J'}}` = the PAIRED-in-σ count, PROVIDED the non-paired `𝓖_J` are pairwise
  non-isomorphic — which is exactly **Layer 1** (A0(2) distinctness + GKR, banked-mod-two-closures).
  So `AGG_main = PAIRED`, giving `S_NP = ‖W_σ‖²_error` summed. The measured `AGG/strict = O(1)`
  (not `d²`) is precisely this main term = paired diagonal. **This is the real gain: CLM discards
  phase and reaches only the annealed magnitude; the norm-regrouping keeps phase and cancels the
  main term via non-isomorphism.**
- **Error term — IS the wall.** The residual is the Weil-II error of the rank-`d²` aggregate
  `𝓗_σ`: its `End` has rank `~d^4`, sum of Betti `~d^4`, so `‖W_σ‖²_error ≲ d^4·√p` per sector,
  and `Σ_σ ~ d·d^4·√p = d^5·√p` — the **triangle** again. Getting it to `d^4` needs the `d^4·√p`
  error to itself exhibit `√`-cancellation across the `d²` constituents / across the `d` sectors —
  the identical `d`-uniform large sieve at `#constituents (d²≈p) ≈ conductor (p)` (§3.4). The
  phase cancellation the numerics show (`S_NP ~ d^4`) lives entirely in THIS error term, and the
  regrouping gives no handle on it — `‖W_σ‖² ≥ 0` one-sidedly, useless for the upper bound on the
  error. [DERIV]

### 8.4 The precise disanalogy with CLM (why theirs closes and ours does not)

CLM's regrouping closes because, over `±1` with **exact** 4-wise independence, the aggregated
bad-tuple contributions are bounded by the **abundant non-axis-parallel diagonals** with the
right multiplicity — a purely combinatorial count that closes WITHOUT any oscillation, because
the "independence error" is identically zero (`E[z_Az_Bz_Cz_D] ∈ {0,1}` exact) and AG can
afford to discard signs (`lit_clm_kwise_moment_method.md` §3). Our analog of that count is the
aggregate's Weil error `d^4·√p`, which does **not** close on its own — `d²≈p` constituents in a
`p`-dimensional trace space are not automatically orthogonal; their near-orthogonality is
`⟨𝓖_J,𝓖_{J'}⟩`-small, the very Layer-2 statement. **CLM never needed the phases because its
count closed at exact independence (infinite decoherence); we need the phases because our count
is exactly critical (finite coherence, `#sheaves ≈ conductor`).** The Deligne discrepancy `C^k/√p`
of §3 is precisely the "independence error CLM makes identically zero," now seen as the aggregate
sheaf's non-closing Weil error.

### 8.5 Outcome, against the three options

- **(a) closes to `d^4`:** NO. The aggregate Weil error is `d^5`; no phase-preserving move seen
  brings it down without the open large sieve.
- **(b) reproduces `d^5`, phases don't regroup FOR FREE:** YES — sharpened. The MAIN term DOES
  regroup phase-preservingly (Layer-1 non-iso), a real gain over CLM's magnitude method; but the
  ERROR term stays at `d^5`, and the measured `d^4` cancellation lives in that error = the open
  large sieve. "CLM combinatorics close the main term; the phase step is the wall" — confirmed,
  and localized precisely to the aggregate's Weil-error cancellation.
- **(c) reduces to a decidable cohomology:** PARTIALLY, and it was run. The decidable half —
  `AGG_main = PAIRED` (main-term cancellation) — is confirmed numerically (`AGG/strict = O(1)`,
  not `d²`). The undecidable half — whether `‖W_σ‖²_error` cancels `d^5→d^4` — is the same
  `H^•_c`-of-the-union / large-sieve computation flagged OPEN in §5, and the numerics sit at
  threshold (`|S_NP|/d^4 p^{7/2} = O(1)`, no margin), unable to separate `d^4` from `d^4·polylog`.

**Net:** the CLM port is a worthwhile reframing — it is genuinely phase-preserving and cancels
the main term, unifying the "torus sector = CLM stripe" and "aggregate sheaf 𝓗_σ" pictures — but
it lands on the identical wall as §3, now stated as "the Weil error of the rank-`d²` aggregate
sheaf does not close at `#constituents ≈ conductor`." It confirms, from the combinatorial side,
that §3's exponential-Betti obstruction is the true wall, and adds no path through it. Reaching
`d^4` remains gated on the `d`-uniform large sieve; nothing here is banked as proved.

---

## Sources (verified at source this session)

- Sawin–Forey–Fresán–Kowalski, *Quantitative sheaf theory*, JAMS 36 (2023), arXiv:2101.00635 —
  six-operations continuity, tensor-product characteristic cycles, Betti sums uniform in `p`.
  [VERIFIED-ABSTRACT]
- *A quantitative Deligne's equidistribution theorem*, Monatshefte f. Math. (2025),
  doi 10.1007/s00605-025-02148-0 — Erdős–Turán discrepancy for compact-group equidistribution.
  [VERIFIED-ABSTRACT]
- Fouvry–Kowalski–Michel, *Trace functions over finite fields and their applications* (Pisa) —
  `|Σ F| ≤ cond·√q` pointwise vs typical `√(bulk)`; the sup-norm gap. [VERIFIED source]
- Numdam Astérisque 228, *Equidistribution theorems (d'après P. Deligne et N. Katz)* —
  discrepancy controlled by sums of Betti numbers. [VERIFIED source]
- Numerics re-run this session: `notes/verify_monodromy_w2_twist.py` (Q1–Q5, p=41/97),
  `experiments/frobenius_weight_test.py` (d=5/p=41, d=9/p=73; no weight-6, max `exp_2=2.58`).
  [MEASURED, reproduced]

---

## SUPERSESSION NOTE (2026-07-23, κ3 autocorrelation round — see `kappa3_autocorrelation_sheaf.md` + `kappa3_autocorr_numerics.md`)

The §5/§8.2 statements that the decisive `w=2` computation is "measured at threshold (`KEY = O(1)`,
no margin, sign flips)" are **SUPERSEDED**: that was the `p ≤ 577` window of a decaying curve. The
extended measurement (42 in-phase domains, `p = 41..4177`, exact factorized `C_τ` engine, cross-leg
adjudicated) gives `|S_NP| = c·d^{3.97}p^{3.00}` (`R²=0.995`), sign STABLY negative (41/42), and
`KEY = |S_NP|/d⁴p^{7/2}` decaying with slope `≈ −0.53` — i.e. **`d⁴`-forced in-range, `d⁵` excluded
by `~p`, true size `≈ −c·d⁴p³` (√p BELOW the old threshold convention)**. In-range only; no
asymptotic claim. The τ-sheaf conductor is **d-uniform (≤ 31, absolute)** — the fixed-κ dodge is
real; the remaining open items are the repaired subgroup atom and the main-term identification of
`−c·d⁴p³` (see the κ3 notes' adjudication).
