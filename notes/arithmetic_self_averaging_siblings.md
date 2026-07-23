# C1's proven siblings: it is Elliott–Halberstam for our monodromy family, not bare Bombieri–Vinogradov

*2026-07-23, arithmetic-self-averaging-siblings agent. Charge: C1 (arithmetic self-averaging —
`N̄ = max_{z≠0} G(z) = max_ξ|P(ξ)|` quenched = annealed over the prime ensemble up to the sparse
classified family `{1217,1249,2113,2273,2657}`) is NOT isolated; it is a sibling of PROVEN
arithmetic-self-averaging results. Find the closest transferable template and adjudicate honestly:
ROUTE / PARTIAL-ROUTE / SAME-WALL, with the exact dictionary and the decisive max-vs-average call.
Four siblings assessed at source: (1) Bombieri–Vinogradov + Siegel zeros, sharpened to Elliott–
Halberstam + the BFI dispersion method; (2) Keating–Rudnick function-field variance; (3) Harper +
Fyodorov–Hiary–Keating (log-correlated / branching); (4) subconvexity / amplification + Granville–
Soundararajan. Every claim tagged per `RESEARCH_METHODOLOGY.md §3`; PUN-GUARD (§5) applied hard;
negatives banked as neutral structural lemmas (§7). Read-only wrt owned files (`monodromy_layer2_*`,
`archimedean_smart_*`, `f2_*`, `SDP-3`, `heights_incidence_*`, `middle_m`, `rns_crt`, `griffiths_*`);
NEW files only: this note + `experiments/self_avg_sibling_logcorr.py`. Grounded in and consistent with
`FLAGSHIP_PROOF_LEDGER.md §6/§9`, `geometry_of_c1_and_physics_verdict.md §2`,
`monodromy_layer2_attack.md §3`, `rem_extreme_value.md §3`, `self_averaging_gate_after_two_tracks.md`,
`archimedean_smart_sharpening.md`.*

**Tag legend.** `[THM]` proved · `[VERIFIED src]` confirmed against primary literature ·
`[GROUNDED]` rests on a corpus theorem/measurement · `[DERIV]` exact reasoning · `[MEASURED]`
machine-checked numeric · `[OBSTRUCTION]` neutral structural lemma · `[PUN]` shared word not
shared mechanism · `[OPEN]`.

---

## 0. VERDICT — read first

> **The closest template is Bombieri–Vinogradov, and reading its proof at source sharpens the
> identification decisively: C1 is not bare BV — it is the ELLIOTT–HALBERSTAM conjecture for our
> Class-C monodromy family.** The BV-strength result (self-averaging up to the large-sieve edge) is
> the ANNEALED we already own (= the Keating–Rudnick variance, = the Layer-2 diagonal half). C1 is
> self-averaging PAST the edge, which for the MAX over Frobenius classes is as hard as full
> Elliott–Halberstam. The `{1217,…}` exceptional family is a genuine Siegel-zero analog. **The right
> proof framework is therefore the Bombieri–Friedlander–Iwaniec DISPERSION METHOD + Deligne/Weil
> bounds (= our exact Frobenius tool), not bare BV; the honest wall is that BFI/Zhang go past the edge
> only for FIXED `a` / well-factorable moduli, never the max — and our `N̄` IS the max.** No sibling
> gives a route to `N̄`; the honest yield is the exact framework, the exact conditional, and one
> scoped partial-route target.**

| # | sibling | verdict | max-vs-average adjudication (the decisive call) |
|---|---|---|---|
| **1** | **BV → Elliott–Halberstam + BFI dispersion** (closest CONCEPTUAL template + the right framework) | **SAME-WALL, sharpened to a named conjecture + a scoped partial route** | BV's large sieve controls a SUM over moduli `q`; the `max_a` inside is over a small group (`φ(q)` residues) dispatched FREE by Fourier, and the sieve saturates at `Q=√x` (`Q²=N`). Our `max_z` is the sup-norm over `~p²` classes and it sits PAST that edge (`#sheaves≈conductor` at `d≈√p`). BV/EH-to-the-edge = annealed (owned). C1 = past-the-edge-with-max = **full EH** = OPEN. |
| **2** | **Keating–Rudnick** (function-field variance via Katz monodromy — the METHODOLOGICAL sibling, our exact tool) | **SAME-WALL** | Proves the **VARIANCE** (2nd moment = annealed) via Katz big-monodromy equidistribution. This is literally the annealed half our Layer-2 banks; higher-fixed-moment extensions are still bulk (`k=O(log p)`); no extension reaches `k~log N` = the max (same `C^k/√p` Deligne-discrepancy wall). |
| **3** | **Harper + Fyodorov–Hiary–Keating** (log-correlated / branching mean→max) | **MISMATCH — ruled out by measurement** | FHK/Harper need `log|field|` LOG-CORRELATED (branching in the Fourier decomposition of ONE characteristic polynomial). **MEASURED** (`self_avg_sibling_logcorr.py` + `rem_extreme_value §3`): `log G(z)` is SHORT-RANGE / independent — slope of `Cov` vs `−log|δ|` ≈ 0 (not +1). Our object is `max` of a TRACE across many equidistributing classes (independent-EV/Gumbel), not `max` of one char-poly across its spectrum. The "typical+O(log)" SHAPE matches C1; the branching MECHANISM is absent. |
| **4** | **Subconvexity / amplification + Granville–Soundararajan** (sup-norm-of-character-sum sibling) | **PARTIAL-ROUTE → SAME-WALL at critical density** | Amplification (Iwaniec–Sarnak) is the one PROVEN worst-case technique, uniform-in-target, on exactly our object. But it delivers only SUBCONVEX (power-saving off the Weil ceiling ≠ poly(n)), and the amplifier needs length between 1 and the family size — at `#sheaves≈conductor` the amplifier room VANISHES (same edge). GS = distribution + resonance-method LARGE VALUES (Ω-lower bounds ≈ our deterministic `z=0` spike), not an upper bound on the max. |

**The one-line right-framework statement.** *C1 = Elliott–Halberstam for the Gauss-pair convolution
monodromy family `{𝓖_J}`; attack it with the BFI dispersion method + Deligne bounds (our Frobenius
tool), which reaches past the large-sieve edge for FIXED syndromes / well-factorable twists (a scoped
partial-C1) but not for the max — the max past the edge is as hard as full EH, and a proof of it would
be extraordinary.*

---

## 1. C1's object, recapped exactly (GROUNDED)

`[GROUNDED: FLAGSHIP §6, geometry_of_c1 §2, monodromy_layer2 §1]`.
`G(z) = #{m-subsets M⊆μ_n : (Σx, Σx²)=z}`; `Λ₀ = G(0)` (the condensate, `[THM]`, `p`-independent);
`N̄ = max_{z≠0} G(z)` (the moving cluster, C1's open object). By additive Fourier duality on `𝔽_p²`,
`N̄ = max_z (1/p²)Σ_ψ ψ(−z)Ŝ(ψ)` where `Ŝ(ψ)` is a Weil/Gauss-pair sum, so `N̄ = max_ξ|P(ξ)|` is the
**sup-norm of a Frobenius trace function** on a sheaf with symplectic (Class-C) geometric monodromy
over the cyclotomic base `μ_n⊂S¹`. Bulk = `USp`/GUE-equidistributed `[THM, big monodromy]`; the missing
`log n` = the `L²→L^∞` (mean→max) gap. The **gate** (`monodromy_layer2 §3.4`,
`self_averaging_gate §5`) is a `k`-uniform (≡ `d`-uniform at `d≈√p`) **large sieve** for `{𝓖_J}`; it is
`[NOT FOUND]` because the Deligne discrepancy is `C^k·p^{−1/2}`, exponential in `k`, usable only to
`k=O(log p)` while the max needs `k~log N=w log p`. **Everything below is about which proven
self-averaging theorem has this exact shape and whether its method transfers.**

---

## 2. Sibling 1 — Bombieri–Vinogradov, sharpened at source to ELLIOTT–HALBERSTAM (the core)

### 2.1 What BV proves and how — at source `[VERIFIED src]`

Bombieri–Vinogradov (1965): for every `A` there is `B` with
```
   Σ_{q≤Q} max_{(a,q)=1} |ψ(x;q,a) − x/φ(q)|  ≪_A  x/(log x)^A ,   Q ≤ x^{1/2}/(log x)^B .
```
Proof structure (Vaughan, read at source via coordinator relay of the uploaded text; Tao 254A Notes 3;
Harland notes): split `Σ_{q≤Q}` at `R=(log x)^{6+A}`.
- **Small `q ≤ R`:** Siegel–Walfisz — the range where the possible **exceptional (Siegel) zero**
  lives; its one bad modulus is sparse (Landau–Page: ≤1 per dyadic block) and absorbed on average.
- **Large `R<q≤Q`:** the **large sieve**, via Vaughan's identity + Pólya–Vinogradov.
- **Barrier `Q=x^{1/2}`:** the crucial error term is `x^{1/2}Q`, which is `o(x/(log x)^A)` iff
  `Q≤x^{1/2−}`. Vaughan states explicitly there is **no known way to beat `x^{1/2}Q` even under GRH**,
  and that something can be done **only if one fixes `a` or does not take absolute values**.

Two facts this pins, decisively:
1. **The `max_a` is dispatched for FREE**, not by the sieve. `ψ(x;q,a)−x/φ(q) = (1/φ(q))Σ_{χ≠χ₀}χ̄(a)ψ(x,χ)`,
   so `max_a|·| ≤ (1/φ(q))Σ_χ|ψ(x,χ)|` — the `L^∞`-over-residues `≤` `L¹`-over-characters step, free
   because `(ℤ/q)^×` is a small finite group (`φ(q)` characters). The large sieve then controls the
   **SUM over `q`** of these character sums. `[VERIFIED src]`
2. **The edge is a large-sieve saturation.** The large-sieve inequality
   `Σ_{q≤Q}Σ*_{χ(q)}|Σ_{n≤N}a_nχ(n)|² ≤ (N+Q²)Σ|a_n|²` has "room" (root cancellation across the `~Q²`
   characters) only while `Q²≤N`; at `Q²=N` (`Q=√x`, `N=x`) the off-diagonal `Q²` term equals the
   diagonal `N` term and the room vanishes. `[VERIFIED src, standard — Montgomery–Vaughan]`

### 2.2 The EXACT correspondence: `Q=√x` edge ↔ `#sheaves≈conductor` `[DERIV, structural]`

The large-sieve edge in BV and the wall in `monodromy_layer2 §3.3` are the **same mechanism**:

| | BV / EH large sieve | our Tannakian/FKM large sieve for `{𝓖_J}` |
|---|---|---|
| diagonal term | `N = x` (length) | `#sheaves ≈ d^{2k−1}` (twist classes at order `k`) |
| off-diagonal term | `Q²` (#characters²-ish) | `conductor ≈ p^{k}` (Betti of `𝓖^{⊠2k}`) |
| **saturation (room→0)** | `Q²=N` ⟺ **`Q=√x`** | `#sheaves≈conductor` ⟺ **`d≈√p`** |
| what it means | root-cancellation across characters exhausted | the `d^5→d^4` summed cancellation has zero room |
| what it separates | annealed (`Q≤√x`) from quenched (`Q>√x`) | annealed `N̄` (bulk) from quenched `max_z` (tail) |

Both edges are the point where **diagonal = off-diagonal** in a large-sieve/orthogonality inequality,
past which the off-diagonal dominates and root cancellation is lost. **The correspondence is exact in
MECHANISM** (large-sieve saturation = annealed→quenched boundary), **not a literal single inequality**:
these are two different large sieves (multiplicative Dirichlet vs sheaf-theoretic FKM), and the
exponents live in different objects (`√x` = a length-half; `√p` = the density where twist-count meets
conductor). **PUN-GUARD:** same mechanism, different inequality — I claim the shape-identity, not that
one is literally the other. `[DERIV, structural — this is the note's core identification]`

### 2.3 The dictionary: C1 IS Elliott–Halberstam for our family `[DERIV]`

The Elliott–Halberstam conjecture is BV extended to `Q≤x^{1−ε}` (level of distribution `θ=1−ε`; BV is
`θ=1/2`) `[VERIFIED src]`. The dictionary:

| BV / EH | our monodromy family |
|---|---|
| length `x` (gives `√x` cancellation) | field size `p` (gives `√p` Weil cancellation) |
| modulus `q` | twist class `J` (the convolution `𝓖_J`) |
| modulus range `Q` | twist density `d` (`≈ deg f₂`) |
| edge `Q=√x` (`Q²=N`) | critical density `d≈√p` (`#sheaves=conductor`) |
| residue class `a` | syndrome `z` / Frobenius base point `ξ` |
| `max_a` (abs values inside) | `max_z = max_ξ|P(ξ)| = N̄` — **C1's object** |
| `ψ(x;q,a)−x/φ(q)` | `G_J(z) − annealed` (fibre-count fluctuation) |
| BV range `Q≤√x` | the annealed we own (large sieve to the edge) |
| EH range `Q≤x^{1−ε}` | **C1** (self-averaging past the edge) |
| exceptional (Siegel) modulus | the exceptional primes `{1217,…}` |

**Two ingredients, two of C1's own objects (the monodromy PUN-GUARD's two "quenched"s map cleanly):**
- The **max-past-the-edge** (`max_z` at fixed `p`, the monodromy note's object (b)) = **EH-with-max**
  = full EH = **OPEN**. This is C1's genuinely hard part.
- The **exceptional-member-on-average** (over the prime ensemble, object (a)) = the **Siegel-zero-on-
  average** structure = the shape that IS classically provable (which is exactly *why* the corpus can
  classify `{1217,…}` as sparse-and-bounded: it is the tractable half). `[DERIV]`

**So C1 is NOT bare BV.** BV-strength (to the edge) is the annealed, already owned. C1 = the EH
extension for our family. Calling it "a BV" undersells the difficulty by a whole conjecture; calling it
"EH for a Class-C monodromy family" is exact. `[DERIV — the sharpened identification]`

### 2.4 The right framework: the BFI DISPERSION METHOD + Deligne, not bare BV `[VERIFIED src + DERIV]`

Proven progress PAST the `Q=√x` edge toward EH is **Bombieri–Friedlander–Iwaniec** (*Primes in AP to
large moduli*, Acta Math. 156, 1986; II/III 1987/1989) and **Zhang / Polymath8** (bounded gaps). Engine:
the **dispersion method** (Linnik) — bound `Σ_q|error(q,a)|` by expanding the square; the off-diagonal
becomes incomplete **Kloosterman sums** (and higher algebraic exponential sums), estimated by the
**Weil/Deligne bound** (`|Kl|≤2√q`; Deligne, *La conjecture de Weil*, 1974). `[VERIFIED src]`

**This is our exact tool.** Deligne bounds on the relevant complete sums = the corpus's Layer-1
per-class weight `|F_3(J;J')|≤C·p^{5/2}` (Weil II on the Gauss-pair sheaves, `[THM-mod-two-closures]`,
`monodromy_layer2 §2`). So the framework for C1's gate is the **BFI dispersion method**, and the corpus
already holds its Layer-1 (per-class Deligne) input. `[DERIV]`

**The honest wall, stated precisely `[DERIV, OBSTRUCTION]`.** BFI and Zhang reach past the edge only
for **FIXED `a`** (BFI) or **well-factorable / smooth moduli** (Zhang Type-II), and crucially **NOT for
`max_a`**. The `max_a` past the edge is **full EH** = open. Our `N̄` is the max. Therefore:

> **C1's `max_ξ` is as hard as full Elliott–Halberstam-with-max.** Not merely "hard" — it is provably
> in the difficulty class of a famous open conjecture, for a specific monodromy family. A proof would
> be extraordinary and would be, in effect, an EH theorem past the large-sieve barrier with the max
> retained. `[DERIV — the exact conditional a route to `N̄` needs]`

**The dispersion method has already been ported — and it hit this edge `[GROUNDED]`.** The CLM
stripe-regrouping (`monodromy_layer2 §8`) IS the dispersion method for our family: expanding the square
= the `‖W_σ‖²` torus-sector regrouping; the off-diagonal = the aggregate sheaf `𝓗_σ`'s residual Weil
error. On the **FULL** twist family it cancels the main term phase-preservingly (via Layer-1
non-isomorphism) but the residual error reproduces `d^5` = `#sheaves≈conductor` = the edge. So the
full-family dispersion port is done and stalls exactly where BV's `x^{1/2}Q` stalls.

### 2.5 The scoped PARTIAL-ROUTE (the constructive lead) `[OPEN]`

The untried analog of the ONLY proven past-the-edge progress is the **well-factorable / fixed-syndrome
RESTRICTED** version: prove self-averaging past the edge (`d>√p`) for a structured subclass of twists /
generators — a **partial-C1**, real progress even if the full `max` stays open.
- **Fixed-`a` analog** = fix the syndrome `z` and prove twist-family self-averaging past `d=√p` at that
  `z`. The per-class Layer-1 weight (uniform in `d`) is the fixed-`z` control the corpus already banks;
  the missing piece is the SUMMED cancellation for a restricted class where the dispersion off-diagonal
  gains room. This is the honest, scoped target.
- **Well-factorable analog + its trap.** `μ_n` is **smooth (2-power)** — literally the smooth/
  well-factorable modulus condition Zhang/Polymath exploit. **But `[PUN-GUARD + GROUNDED]` the obvious
  smoothness handle — the fold `μ_n→μ_{n/2}` — is FORECLOSED** (`fold_as_shortening.md`: the fold
  preserves the rate and overshoots a Johnson parent to capacity in one step; wrong direction). So the
  well-factorable structure to exploit is **not fold-as-reduction** but a finer twist-factorization
  (splitting the Gauss-pair convolution `𝓖_J` by a subgroup of the `(J;J')` torus, à la Zhang's
  `q=xy`), which is **untried**. `[OPEN — the standing constructive lead]`

**Verdict (sibling 1).** **SAME-WALL, but the most valuable outcome of the whole probe:** it renames C1
from "a conjecture" to "Elliott–Halberstam for a Class-C monodromy family," identifies the exceptional
set as the Siegel analog, names the correct engine (BFI dispersion + Deligne = our tool), pins the exact
conditional (full-EH-with-max), and scopes one genuine partial-route (well-factorable restricted twists
past the edge). `[DERIV + VERIFIED src + OBSTRUCTION]`

---

## 3. Sibling 2 — Keating–Rudnick (function-field variance via Katz monodromy) — SAME-WALL

**At source `[VERIFIED src]`.** Keating–Rudnick (*The variance of the number of prime polynomials in
short intervals and in residue classes*, IMRN 2014, arXiv:1204.0708; and the divisor-sum companion)
compute the **VARIANCE** of von Mangoldt / divisor sums in short intervals and arithmetic progressions
in `𝔽_q[t]`, in the large-`q` limit, via **Katz's big-monodromy equidistribution** (of arithmetic
Mellin transforms) — the variance equals a random-matrix integral over the monodromy group.

**Adjudication (max-vs-average).** This is the **2nd moment = annealed**, delivered by **our exact tool**
(Katz monodromy → self-averaging). It is literally the diagonal/annealed half the Layer-2 route already
banks (`monodromy_layer2 §2`, the `k=2` weight). Higher **fixed** moments have been reached (Rodgers;
Sawin) via larger tensor sheaves — but all are **fixed-`k` = bulk**; the number of controllable moments
is capped by the Betti/conductor growth = the identical `C^k/√p` discrepancy wall. **No KR-type result
reaches `k~log N`** (the sup-norm / max). The max/tail is a different object (FHK-flavoured, §4), not a
variance. `[DERIV, GROUNDED]`

**Verdict.** **SAME-WALL.** KR is the METHODOLOGICAL sibling — it *is* the tool delivering
self-averaging — and it delivers exactly the annealed variance we own; the tail is out of reach for the
same Deligne-discrepancy reason. Confirms, at source, that "monodromy gives variance, not max."

---

## 4. Sibling 3 — Harper + Fyodorov–Hiary–Keating (log-correlated / branching) — MISMATCH (measured)

**At source `[VERIFIED src]`.**
- **Harper** (*Moments of random multiplicative functions I*, Forum Math. Pi 8, 2020, arXiv:1703.06654):
  `𝔼|Σ_{n≤x}f(n)| ≍ √x/(log log x)^{1/4}` (better-than-`√` cancellation), via a connection to a
  **critical, approximately Gaussian, multiplicative chaos** = a **branching random walk** in the
  Euler-product/Fourier decomposition (log-log-prime scales = BRW levels).
- **FHK** (Fyodorov–Hiary–Keating 2012; theorems: Arguin–Bourgade–Radziwiłł; Najnudel; for CUE
  Paquette–Zeitouni, Chhaibi–Madaule–Najnudel): `max_{|t−T|≤1}|ζ(½+it)| = log log T − ¾ log log log T
  + O(1)`, the signature of a **log-correlated field**, proved by identifying an approximate
  **branching random walk in the Fourier decomposition of ONE characteristic polynomial**.

**The key question:** is our missing `log n` the FHK/branching extreme of a LOG-CORRELATED field — i.e.
is `log G(z)` log-correlated? If so, FHK would PREDICT `max ~ typical + O(log)` = exactly C1's shape.

**MEASURED — the answer is NO `[MEASURED, exact]`** (`experiments/self_avg_sibling_logcorr.py`, exact
integer DP over `(e₁,e₂)` on `μ_n`, 5 cases `n∈{16,32}`, `p∈{17,97,193}`; corroborates
`rem_extreme_value.md §3.1`, an independent script):

| `n,p,m` | slope of `Cov(logG)` vs `−log|δ|` | generic-max `σ` vs indep-EV band `√(2 ln N_eff)` | `z=0` spike `σ₀` |
|---|---|---|---|
| 16,17,8 | **−0.169** | 2.56 vs 2.41 | +5.42 |
| 16,97,8 | **−0.022** | 4.65 vs 3.57 | +3.25 |
| 32,97,8 | **−0.030** | 4.40 vs 3.37 | +4.88 |
| 32,97,10 | **−0.033** | 4.11 vs 3.37 | +6.01 |
| 32,193,12 | **−0.012** | 3.00 vs 3.76 | +10.91 |

- **The log-correlated signature (slope `≈ +1`) is ABSENT** — the slope is `≈0` (indeed slightly
  negative). The generic landscape is **short-range / independent**, and its max sits right on the
  **independent-EV / Gumbel band** `√(2 ln N_eff)` (`N_eff = p²/n`, the `μ_n`-orbit count). The
  deterministic **`z=0` spike** is the systematic outlier (up to `+10.9σ`, above every generic value).
  `[MEASURED; matches rem_extreme_value §3.1, whose independent fit gave slope +0.01…+0.23, also not +1]`

**The structural reason (the pun-guard resolution) `[DERIV]`.** Our object is `max_ξ` of a **TRACE
function** `P(ξ)=tr(Frob_ξ)` across `~p²` equidistributing Frobenius classes. `tr` of a Haar-random
matrix is asymptotically an **independent complex Gaussian** → `~p²` near-independent samples → the max
is **independent-EV/Gumbel** (`√log`, short-range) — exactly what is measured. FHK/Harper is about the
`max` of **ONE characteristic polynomial across its own eigen-spectrum**, where `log|Z_U(θ)|` IS
log-correlated (branching in `θ`). **Trace-across-classes ≠ char-poly-across-spectrum:** the first is
independent-EV, the second is branching. The `"typical + O(log)"` SHAPE that tempted the analogy is
real, but the MECHANISM (log-correlation) is measured absent. `[PUN flagged and blocked]`

**Doubly a mismatch.** (i) The field is not log-correlated (generic part is independent-EV, self-averages
trivially). (ii) The difficulty is not the generic EV max at all — it is the **deterministic `z=0` /
sporadic-orbit `N_sp` strata** (an `𝔽_p`-point count on a 0-dim scheme via a Chebotarev/splitting
condition, `rem_extreme_value §10.2/§13`), which FHK/branching has **no analog of**. `[GROUNDED]`

**Verdict.** **MISMATCH — FHK/branching is decisively the wrong template**, now with both a measurement
(no log-correlation) and a structural reason (trace-vs-char-poly). This is a clean negative that
*removes* a tempting framework, and it re-confirms the corpus's `rem_extreme_value` split: the generic
part is easy (independent EV), the difficulty is the deterministic algebraic strata.

---

## 5. Sibling 4 — Subconvexity / amplification + Granville–Soundararajan — PARTIAL-ROUTE → SAME-WALL

**At source `[VERIFIED src]`.** Amplification (Iwaniec; Iwaniec–Sarnak; Duke–Friedlander–Iwaniec;
Michel–Venkatesh) is the **proven worst-case technique** for subconvexity: to bound `L(½,f)` at a
prescribed `f`, embed `f` in a family, form an amplified second moment `Σ_g|amp(g)|²|L(½,g)|²` with an
amplifier (short Dirichlet polynomial / Hecke eigenvalues) large at `f`, and bound the target by the
family average. It yields **uniform-in-target** (every `f`) **subconvex** bounds (e.g. Weyl exponent
`¼(1−⅓)`, Burgess `¼(1−¼)`) — genuinely a worst-case bound, and it targets **exactly our object**
(the sup-norm / large value of a character-sum-type function).

**Why it is a PARTIAL-ROUTE and not a route `[DERIV]`.**
- **(a) Strength: subconvex, not Lindelöf.** Amplification saves a **fixed power `δ`** off the trivial/
  convexity ceiling. For us the trivial ceiling is the pointwise **Weil bound** `w√p`; the Lindelöf
  target (C1) is `√s·polylog = poly(n)` at constant gap. A power-saving `(√p)^{1−δ}=p^{(1−δ)/2}` is
  **still super-polynomial** at fixed gap (`p~n^{Θ(1/γ)}`). Amplification would give a "subconvex
  sup-norm" bound; C1 needs the "Lindelöf" full log-saving, itself conditional even classically.
- **(b) Amplifier room = the same edge.** The amplifier length must be a positive power of the conductor
  while staying below the family size. At **critical density `#sheaves≈conductor`** (`d≈√p`) there is no
  room for an amplifier below the family — **the same `#sheaves≈conductor` wall as BV (§2) and Layer-2**.
  Away from criticality (`d≪√p`) amplification might buy a subconvex saving, but the critical regime is
  exactly where C1 lives.

**Granville–Soundararajan `[VERIFIED src]`** (*Large character sums*, JAMS 2001; *…pretentious
characters and Pólya–Vinogradov*, JAMS 2007; *The distribution of the maximum of character sums*,
arXiv:1110.0078): the DISTRIBUTION and LARGE values of `max_θ|Σ_{n≤θq}χ(n)|`, via moments (distribution
= annealed) and the **resonance method** (which produces `Ω`-**lower** bounds — values that ARE large).
This is annealed + a large-deviation LOWER bound, **not an upper bound on the max**. The resonance-
produced large value is the analog of our **deterministic `z=0` spike** (already accounted): a mild
signal it could genuinely be large, not a tool to bound it.

**Verdict.** **PARTIAL-ROUTE → SAME-WALL.** Amplification is the closest thing to a genuine worst-case
ROUTE — the one proven uniform-in-target method, on exactly our object — so it is the honest "partial
route." But it delivers only power-savings (not poly(n)) and its amplifier room vanishes at the same
critical-density edge. Its exact conditional to close C1: **push amplification to Lindelöf strength with
amplifier room at `#sheaves≈conductor`** = extraordinary = the same large sieve `[NOT FOUND]`.

---

## 6. The decisive synthesis (item 5) — the right proof framework for C1

**(a) Does any sibling's proven method give a genuine ROUTE to `N̄`? NO — adversarially checked.** All
four either deliver the ANNEALED/variance/average we own (BV-to-edge, KR), are ruled out by measurement
(FHK), or give a genuine-but-power-saving worst-case bound that stalls at the identical critical-density
edge (amplification). The EH sharpening makes the negative *stronger and more precise*: C1's `max` is not
merely open, it is in the difficulty class of **full Elliott–Halberstam-with-max** for a Class-C
monodromy family — so a route to `N̄` would be, in effect, an EH theorem past the large-sieve barrier
retaining the max. Extraordinary, and correctly priced.

**(b) Which sibling is closest, and what its proof would need `[DERIV — the constructive yield]`:**

| role | sibling | what it gives / what it would need pushed |
|---|---|---|
| closest CONCEPTUAL template + the framework | **BV → EH + BFI dispersion** | C1 = EH for `{𝓖_J}`; exceptional set = Siegel; engine = BFI dispersion + Deligne (our tool). Needs: past-the-edge with the max = full EH. Partial target: well-factorable restricted twists past `d=√p`. |
| closest METHODOLOGICAL sibling | **Keating–Rudnick** | our exact Katz-monodromy tool; delivers the variance (annealed). Needs: `k~log N` moments = the [NOT FOUND] large sieve. |
| closest genuine worst-case ROUTE | **subconvexity / amplification** | uniform-in-target, right object; delivers subconvex power-saving. Needs: Lindelöf strength + amplifier room at critical density. |
| ruled out | **Harper / FHK** | not applicable — field measured short-range, not log-correlated. |

**The right proof framework, stated for the record `[DERIV, GROUNDED]`:**

> **C1 is Elliott–Halberstam for the Gauss-pair convolution monodromy family `{𝓖_J}`. The correct
> engine is the Bombieri–Friedlander–Iwaniec DISPERSION METHOD driven by Deligne/Weil bounds on the
> complete Gauss-pair sums (= the corpus's Layer-1 per-class weight). The BV-strength result (to the
> large-sieve edge `d=√p`, `#sheaves=conductor`) is the annealed we already own — equivalently the
> Keating–Rudnick variance. The full conjecture C1 = self-averaging PAST the edge WITH the max, which
> is as hard as full EH. The one scoped partial-route worth pursuing is the well-factorable / fixed-
> syndrome restriction (a partial-C1 past the edge for structured twists), where the fold handle is
> foreclosed but a finer torus-subgroup twist-factorization is untried.**

This is genuine progress after the physics dead-ends: it converts "C1 is an isolated conjecture with a
mysterious `log n`" into "C1 is EH for a named family, whose exceptional set is the Siegel analog, whose
engine is the BFI dispersion method we already hold half of, and whose exact difficulty is full-EH-with-
max." The `log n` is the large-sieve edge; the framework is analytic number theory's own past-the-edge
program, imported through the shared Deligne/Frobenius tool. `[DERIV]`

---

## 7. Ledger

| # | claim | tag |
|---|---|---|
| 1 | BV proof: split at `R`; small `q` = Siegel–Walfisz (exceptional-zero range); large `q` = large sieve; edge `Q=√x`; `max_a` free via Fourier; `x^{1/2}Q` unbeatable even under GRH except by fixing `a`/dropping abs values | `[VERIFIED src]` |
| 2 | large-sieve edge `Q²=N` (`Q=√x`) ↔ `#sheaves≈conductor` (`d≈√p`): same MECHANISM (diagonal=off-diagonal saturation = annealed→quenched), two different sieves (shape-identity, not literal) | `[DERIV, structural]` |
| 3 | dictionary `x↔p, Q↔d, q↔J, a↔z, max_a↔N̄, Siegel↔{1217,…}`; C1 = **EH for our family**, NOT bare BV; BV-to-edge = annealed (owned) | `[DERIV]` |
| 4 | right framework = BFI dispersion method + Deligne/Weil (Kloosterman) bounds = our Frobenius tool (Layer-1 `p^{5/2}` weight) | `[VERIFIED src + DERIV]` |
| 5 | honest wall: BFI/Zhang go past the edge only for FIXED `a` / well-factorable moduli, never `max_a`; `max_a` past edge = full EH; C1's `N̄` = the max = as-hard-as full EH | `[DERIV, OBSTRUCTION]` |
| 6 | dispersion already ported (CLM stripe-regrouping) on the FULL family → reproduces `d^5` = the edge; the untried lead = well-factorable RESTRICTED twists; fold handle foreclosed | `[GROUNDED + OPEN]` |
| 7 | Keating–Rudnick = variance (2nd moment/annealed) via Katz monodromy = our tool = the Layer-2 diagonal; no extension reaches `k~log N` | `[VERIFIED src + DERIV]` |
| 8 | FHK/Harper need log-correlation (branching in one char-poly's Fourier decomposition); MEASURED `log G(z)` short-range: slope `Cov` vs `−log|δ|` ≈ 0 (5 cases), generic max on indep-EV band, `z=0` the spike | `[MEASURED, exact]` |
| 9 | structural reason FHK fails: `max` of a TRACE across classes (indep-EV) ≠ `max` of one char-poly across spectrum (log-correlated); the difficulty is the deterministic `z=0`/`N_sp` strata anyway | `[DERIV + GROUNDED]` |
| 10 | amplification = proven worst-case, uniform-in-target, right object; but subconvex power-saving (≠ poly(n)) and amplifier room vanishes at `#sheaves≈conductor` (same edge) | `[VERIFIED src + DERIV]` |
| 11 | Granville–Soundararajan = distribution (annealed) + resonance-method `Ω`-lower bounds (≈ our `z=0` spike), not an upper bound on the max | `[VERIFIED src]` |
| 12 | net: no sibling gives a route to `N̄`; closest template = BV→EH (framework), closest method = KR (annealed), closest route = amplification (power-saving, same edge); FHK ruled out | `[DERIV — VERDICT]` |
| 13 | C1 status UNCHANGED `[OPEN]`; no claim banked as proved; a route to `N̄` = a full-EH-with-max theorem for `{𝓖_J}` = extraordinary | `[OPEN]` |

---

## 8. Coverage, caveats, reconciliation with the corpus

- **Sources verified this session (at source / at abstract):** BV proof structure (Vaughan via
  coordinator relay of the uploaded text; Tao 254A Notes 3; Harland UBC notes) `[VERIFIED src]`; large
  sieve `(N+Q²)` (Montgomery–Vaughan, standard); Elliott–Halberstam `θ=1−ε`, BFI Acta Math. 156 (1986)
  dispersion + Kloosterman + Deligne 1974, Zhang/Polymath well-factorable Type-II (Wikipedia EH,
  arXiv:2006.08250, projecteuclid Acta) `[VERIFIED src]`; Keating–Rudnick arXiv:1204.0708 (Katz
  equidistribution / arithmetic Mellin) `[VERIFIED src]`; Harper Forum Math Pi 2020 arXiv:1703.06654;
  FHK arXiv:1202.4713 + Arguin–Bourgade–Radziwiłł / CUE Paquette–Zeitouni `[VERIFIED src]`; Iwaniec–
  Sarnak amplification; Granville–Soundararajan JAMS 2001/2007 + arXiv:1110.0078 `[VERIFIED src]`. The
  EH-past-the-edge and dispersion facts are cited in standard form; the sheaf-side `C^k/√p` and
  `#sheaves≈conductor` are taken from `monodromy_layer2_attack.md` (owned, read-only) as GROUNDED.
- **Measurement.** `experiments/self_avg_sibling_logcorr.py` is an exact integer DP (`Σ_z G=C(n,m)`
  asserted); the FHK log-correlation slope is the decisive discriminator and is `≈0` in all 5 cases.
  Caveat: the `rms Cov` (0.13–0.21) sits slightly above the `1/√cells` floor because the along-`e₂`
  slice picks up the known `e₁=0`-line square-class structure (a rigid finite-group fact summing to
  `≈−1`, `rem_extreme_value §3.2`), NOT a field correlation; the **slope-vs-`−log|δ|`** statistic (the
  actual log-correlation test) is clean and `≈0`. `n≤32` licenses nothing asymptotic — this
  corroborates the trace-vs-char-poly derivation, it does not prove it.
- **Reconciliation (no contradiction; one sharpening).** Consistent with and sharpening:
  `monodromy_layer2 §3` (the `k`/`d`-uniform large sieve at `#sheaves≈conductor` is the wall — this note
  identifies it as the EH-past-the-edge with-max, and names BFI dispersion as the framework that reaches
  past for fixed `a`); `geometry_of_c1 §2` (sup-norm of a trace function — the EH `max_a` is that
  sup-norm); `self_averaging_gate` (spin-glass toolkit relabels the `log p` wall — here the `log p` wall
  IS the large-sieve edge, and the analytic-NT framework that engages it is BFI, which the corpus's
  Layer-1 half-holds); `rem_extreme_value §3` (short-range, `z=0` spike — the FHK mismatch, now with a
  structural reason); `archimedean_smart_sharpening` (five archimedean tools give the annealed — same
  max-vs-average verdict from the other side). No owned file modified; no commit; C1 `[OPEN]` unchanged.
- **A route to `N̄` would be extraordinary** and its exact conditional is now stated: an
  Elliott–Halberstam-strength theorem PAST the large-sieve edge, RETAINING the max over Frobenius
  classes, for the Gauss-pair convolution family. The honest outcome is SAME-WALL for three siblings,
  MISMATCH for FHK, and — the real yield — the RIGHT framework (EH + BFI dispersion) plus one scoped
  partial-route (well-factorable restricted twists past the edge).
