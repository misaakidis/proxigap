# Status: the seed-convolution residual inequality (translate_cluster_hierarchy §4-5 item (i))

*2026-07-23, consolidation agent. Charge: reconcile four independently-run and adversarially-verified
angles (injection, log-concavity, Kotecký–Preiss, counterexample-hunt) on the OPEN inequality (i) of
`translate_cluster_hierarchy.md` §4-5, and bank the honest net status. Read at source:
`translate_cluster_hierarchy.md`, `cluster_count_covered_cells_degree_stratified.md`,
`PROOF_STRATEGY.md`, `ROTON_SOFTENING.md`, `audit_norm_per_rung_PROMOTED.md`, `glass_self_averaging.md`.
Every line tagged. Notation: `ncos = n/4 = B`, `a = m/4`, `Λ₀ = C(B, m/4)`; μ₄-coset = 4-element orbit
`{g, gi, −g, −gi}`; a **seed / block-free set** contains no full μ₄-coset; `τ(S)` = # μ₄-cosets `S`
touches; `G(z) = #{M ⊆ μ_n : |M|=m, p(M)=(Σx, Σx²)=z}` is the true fibre count; `Λ_max = max_z G(z)`.*

---

## 0. VERDICT BOX — read first

> **HEADLINE (honest): no unconditional bound on `Λ_max` was proved. Inequality (i) AS LITERALLY
> WRITTEN in the note is FALSE and is RETRACTED. The true statement `Λ_max = Λ₀` survives every test
> and now reduces — through a corrected activity, a pigeonhole, and a log-concavity boundary, all
> unconditional [THM] — to the sharp recursed form of C1 (arithmetic self-averaging). That reduction,
> plus the retraction, is the entire net advance; C1 itself stays OPEN.** Three of the four angles
> independently rediscovered the same overcount and the same C1 endpoint; the fourth (KP) proved KP is
> the wrong frame for (i) and the right frame only for the unstructured background (ii).

**[RETRACTION].** Inequality (i) `Σ_{S:p(S)=z} C(n/4,(m−|S|)/4) ≤ Λ₀ for all z≠0` is **false** as
written. Its activity `C(n/4,(m−|S|)/4)` over-counts: it lets the size-`(m−|S|)/4` condensate reoccupy
μ₄-cosets the seed `S` already touches. The honest activity is `C(n/4 − τ(S), (m−|S|)/4)`. The overcount
flips the inequality even in-phase. Exact witnesses (three angles, independent code):
`n=16, m=12, p=1153, z=(0,34)`: literal LHS `= 1·C(4,0)+2·C(4,1)+1·C(4,2) = 15 > Λ₀ = C(4,3) = 4`, true
`G(z)=1`. `n=16, m=8, p=193, z=(116,0)`: literal `= 1·C(4,1)+3·C(4,0) = 7 > Λ₀=6`, true `G(z)=5`. So the
note's §2/§4 activity envelope cannot carry (i), and any term-by-term (Vandermonde/log-concave) attack
on that envelope is attacking a false statement — the prompt's own overshoot warning, realized. [THM, exact]

**[THM] — unconditional, survived adversarial re-derivation (promote):**

| # | statement | source angle(s) |
|---|---|---|
| T1 | **Coset lemma:** a full μ₄-coset has `(Σx, Σx²) = (0,0)` (4th-roots-of-unity sum `=0`; `ζ^{n/2}=−1` for the 2nd power sum). 0 exceptions at `n=16,32`. | all |
| T2 | **Exact fibre decomposition:** `G(z) = Σ_{block-free seeds S: p(S)=z} C(n/4 − τ(S), (m−|S|)/4)` — a bijection (`M` = block-free seed ⊔ full cosets on the `n/4−τ(S)` free cosets). Reconstructs brute force in **every** cell (`n=16, m≤12`; `n=32, m=8`, one cell to `p≈2^45`). | injection, logconcave |
| T3 | **Pigeonhole:** a block-free size-`4j` seed touches `τ(S) ≥ j+1` cosets (≤3 elements per coset ⇒ `3j<4j`). Verified all cells. Hence `C(n/4−τ,·) ≤ C(n/4−j−1,·)`. | logconcave (honest floor `⌈s/3⌉`, injection) |
| T4 | **Log-concavity boundary:** for `m ≤ n/2`, `Λ₀` (empty seed) dominates every deeper activity `C(B, m/4−j)` **term-by-term** (binomial unimodality); for `m > n/2` deeper activities overtake it. | logconcave |
| T5 | **Overcount identity:** any loose seed-majorant `Σ_M 2^{c(M)}` (`c(M)`=# full cosets in `M`) `≥ G(z)`, so both (i) and its reduced-domain repair are **strictly stronger** than the true `Λ_max ≤ Λ₀`. | counterexample |

**[REDUCED] — the true deliverable, reduced to one named sub-claim.** `Λ_max = Λ₀` (i.e.
`max_{z≠0} G(z) ≤ Λ₀`) is, via T2+T3+T4, implied by: for every `z≠0` at in-phase `p`,
> `Σ_{j≥1} N_{4j}(z) · C(n/4 − j − 1, m/4 − j) ≤ C(n/4, m/4)`,
> `N_{4j}(z) = #{block-free size-4j seeds with p(S)=z}`.
For `m ≤ n/2` log-concavity (T4) collapses this to a bound on the **total constrained seed count**:
> `Σ_{j≥1} N_{4j}(z) ≤ (n/4 − m/4 + 1)/(m/4)`.
`N_{4j}(z)` is a syndrome-fibre count one size down — **"the residue recursed."** [THM that this
reduction is valid; the sub-claim itself is OPEN.]

**[OPEN] / [CONJECTURE] = C1.** The reduced sub-claim is **exactly arithmetic self-averaging** — the
one factor `log n` (`cluster_count …md` §3; `audit_norm_per_rung_PROMOTED.md` §6; `PROOF_STRATEGY.md`
§§1–2). No angle supplied it. It is a **max-over-z** statement; combinatorics controls only the
sum/mean over `z` (which is `≈ C(n,m)/p² ≪ Λ₀`, trivially), and the mean→max gap is precisely the
arithmetic equidistribution of seed syndromes that C1 asserts. This is the same wall
`PROOF_STRATEGY.md` §1 row 1 names ("the question is extremal, the method averages").

---

## 1. What each angle actually delivered (post-verification)

- **counterexample [RETRACTION, CONFIRMED].** Exact finite disproof of (i)-as-written, and of the
  reduced-domain repair `Σ_M 2^{c(M)} ≤ Λ₀` (`n=32, m=8, p=4129, z=(297,0)`: `T_full=39`, `T_red=35`,
  both `> Λ₀=28`, while `G=23 ≤ 28`). Crucially **does not** retract `Λ_max ≤ Λ₀`, which holds in every
  tested gas-dead cell. Verdict CONFIRMED: a finite integer counterexample is a rigorous refutation,
  not a MEASURED fact masquerading as proof.
- **logconcave [REDUCED, CONFIRMED].** Cleanest surviving package: the exact identity (T2), pigeonhole
  (T3), the `m ≤ n/2` boundary (T4), and the honest reduction to `N_{4j}(z)`, with the endpoint
  explicitly named as C1 ("the syndrome constraint achieves its average saving uniformly in `z` — that
  is exactly C1, not proved"). One cosmetic slip flagged by its verifier: the named witness has
  `G(76,107)=0`, not `1` — immaterial to the logic.
- **injection [REDUCED, DOWNGRADED].** Correct core (T1, T2, activity correction, out-of-phase failure
  of (i) at `p=97,113`). **But its headline "decisive negative — t-decoupling provably overshoots, so
  the geometry `t` is load-bearing beyond the size-floor" is REFUTED** (see §2). Its second negative
  (injection collision) is correct but near-tautological: an injection into a size-`Λ₀` set exists iff
  `|fibre| ≤ Λ₀` iff (i).
- **kp [REDUCED, DOWNGRADED].** Genuinely proved: the **naive seed-gas polymer model** violates the KP
  convergence criterion by an exponential margin (per-point LHS `10^7`–`10^21` vs `O(1)`), and the
  condensate activities are `p`-**independent** so the naive gas is phase-blind while (i) is
  phase-dependent — a clean structural reason KP-on-the-naive-gas cannot see (i). **Downgrade:** the
  advertised *unconditional* "KP cannot close (i) for any variant" is DERIV/heuristic, not THM (it leans
  on a single-variant circularity argument + an averaging-wall that undersells KP's correlation-decay
  output). KP **is** the right frame for item (ii), the unstructured background, reducing it to the
  [MEASURED] geometric decay of the sporadic connected cumulants (`ROTON_SOFTENING.md` §§3–4).

---

## 2. First-class negative results (corrections to the campaign)

- **[RETRACTION] "t is load-bearing beyond the block-free size-floor" — FALSE.** The injection angle
  claimed any `t`-decoupled seed-count bound over-shoots `Λ₀` (measured `B/Λ₀` up to `1.83` at `m=8`,
  `3.5` at `m=12`), hence the joint distribution `N_{s,t}` must be carried. Its verifier refuted this:
  the overshoot is an artifact of pairing block-free seed **counts** with the **impossible** floor
  `t ≥ s/4` (which requires every touched coset full — contradicting block-freeness). With the honest
  floor `t ≥ ⌈s/3⌉` (which the same author derived, then discarded), the `t`-decoupled bound
  `B'(z)=Σ_s N_s(z)·C(ncos−⌈s/3⌉, need)` **does not** over-shoot: `B'/Λ₀ > 1` only at `p=97,113` (the
  out-of-phase primes where (i) already fails), and `B' = G` on the "dangerous" size-4/small-`t` terms
  in-phase. So the per-size floor already suffices in every reachable in-phase cell; the finer
  `N_{s,t}` geometry buys nothing there. **[THM, exact] (negative).**
- **[DERIV, not THM] "KP unconditionally cannot close (i)."** Only the naive-representation
  exponential-margin failure and its phase-blindness are proved [THM]; generalizing to method-
  impossibility for all KP formulations is DERIV.
- **[RETRACTION, inherited] the note's activity `C(n/4,(m−|S|)/4)`** (§2, §4, and the task statement)
  is an over-count; replace by `C(n/4 − τ(S), (m−|S|)/4)` everywhere. This is the single load-bearing
  correction and three angles found it independently.

---

## 3. The single sharpest remaining open sub-claim (as precise as §5, sharper)

> **[OPEN = C1].** For `n = 2^v`, `4 | m`, `m ≤ n/2`, and `p` in-phase for `RS[μ_n, ·]` at the relevant
> excess, prove for every `z ≠ 0`:
> ```
>     Σ_{j≥1} N_{4j}(z) · C(n/4 − j − 1, m/4 − j)  ≤  C(n/4, m/4) = Λ₀ ,
> ```
> equivalently (log-concavity, `m ≤ n/2`) the total constrained block-free seed count
> ```
>     Σ_{j≥1} N_{4j}(z)  ≤  (n/4 − m/4 + 1)/(m/4) ,
> ```
> where `N_{4j}(z) = #{block-free S ⊆ μ_n : |S|=4j, (Σ_{x∈S}x, Σ_{x∈S}x²) = z}`.

This is sharper than `translate_cluster_hierarchy.md` §5's "is `Σ_{S:p(S)=z} condensate(m−|S|) ≤ Λ₀`?"
in three ways: (a) the activity is the **corrected** `C(n/4−j−1, m/4−j)`, not the false `C(n/4,·)`;
(b) it is reduced from a max over *syndromes* to a max-over-`z` bound on a *lower-order fibre count*
`N_{4j}(z)`; (c) for `m ≤ n/2` it is a single scalar bound on a total count. It is the identical object
as `cluster_count …md` §3's high-degree cluster count and `audit_norm_per_rung_PROMOTED.md`'s worst-case
`f₂` — **one problem, not three.** The audit gives the fixed-word / per-pair half as [THM]
(`Λ_max ≤ C(B,⌊B/2⌋)` in-phase, per fibre); the open content is the **accumulation/collective** step
(`exponent_race.md`: per-pair provably cannot close it — the one factor `log n`).

---

## 4. Numeric evidence and its scale limits

- **In-phase, exhaustive:** all `Λ_max ≤ Λ₀` checks and the T2 decomposition are exact/exhaustive at
  `n=16` (`m=4,8,12`), `n=32` (`m=8`, one cell to `p ≈ 2^45`). `G(0)=Λ₀` and `max_{z≠0}G(z) < Λ₀` in
  every in-phase cell; the exact fibre `G` matches the seed decomposition cell-by-cell. [MEASURED, exact]
- **Out-of-phase (i) fails:** `p=97, n=16, m=8`: `Λ_max = 8` at a nonzero `z`, `> Λ₀ = G(0)=6`
  (ratio `1.33`); `p=113`: `7 > 6`. So in-phase is mandatory — (i) is a phase statement, not a
  regime-independent inequality. [MEASURED, exact]
- **Scale caveat (load-bearing):** `n ≤ 32` cannot separate `poly(n)` from `O(1)`, and — critically —
  "gas-dead-by-**measurement**" (`p ≈ n²`, `log₂p ≈ 12`) is **not** algebraic in-phase
  (`log₂p > ~40` for `n=32, w=2`; `~172`–`175` bits at prize scale, `audit_norm_per_rung §4`). The
  `T_red > Λ₀` counterexamples all live at `p ≈ n²`, far below true phase; their persistence to true
  in-phase is unproven. All asymptotic content rests on the algebra (T1–T5), not on the enumerations.
  [MEASURED scope, honest]

---

## 5. Ledger

| # | claim | tag |
|---|---|---|
| 1 | inequality (i) as written (`C(n/4,·)` activity) is false; corrected activity is `C(n/4−τ(S),·)` | **[RETRACTION]** / [THM, exact] |
| 2 | coset lemma; exact fibre decomposition `G(z)=Σ_S C(n/4−τ(S),(m−|S|)/4)` | **[THM]** (T1,T2) |
| 3 | pigeonhole `τ(S) ≥ j+1` for block-free size-`4j`; log-concavity `m ≤ n/2` boundary | **[THM]** (T3,T4) |
| 4 | `Σ_M 2^{c(M)} ≥ G` overcount identity ⇒ (i) and repair strictly stronger than `Λ_max≤Λ₀` | **[THM]** (T5) |
| 5 | `Λ_max = Λ₀` reduces to `Σ_j N_{4j}(z) C(n/4−j−1, m/4−j) ≤ Λ₀` (= C1) | **[REDUCED]** (valid reduction [THM]) |
| 6 | the reduced sub-claim (= arithmetic self-averaging, one factor `log n`) | **[OPEN / CONJECTURE = C1]** |
| 7 | "`t` load-bearing beyond the size-floor `⌈s/3⌉`" (injection headline) — artifact of impossible floor `s/4` | **[RETRACTION]** / [THM, exact] (negative) |
| 8 | KP: naive seed-gas violates KP by exponential margin; `p`-independent ⇒ phase-blind | **[THM]** (narrow, computational) |
| 9 | KP "unconditionally cannot close (i) for any variant" | **[DERIV]** (downgraded from THM) |
| 10 | KP is the right frame for item (ii); reduces (ii) to geometric cumulant decay | **[DERIV]** → [MEASURED] input |
| 11 | `Λ_max=Λ₀` in-phase, exact, all cells; (i) fails out-of-phase (`p=97,113`) | **[MEASURED, exact]** |

**Net.** The four angles agree: the note's literal inequality is dead (retracted, corrected), the true
`Λ_max = Λ₀` is intact but unproved, and every serious attempt to prove it terminates at the same
recursed max-over-`z` seed-count bound, which is C1. The advance is a sharp honest reduction plus two
retractions — no unconditional bound on `Λ_max`. That is the truthful result: **the convolution-residual
inequality is the sharp, corrected form of arithmetic self-averaging, one size down.**

---

## 6. Addendum (orchestrator, 2026-07-23) — the reduced sub-claim is CLOSED above the injectivity threshold; open only below it

*Independent probe `experiments/c1_l2_to_linfty_probe.py` (exhaustive, `n=16, w=2`), re-confirming the
retraction/decomposition and locating the sub-claim's open regime precisely. This REFINES §0's "the
reduced sub-claim = C1, OPEN": that is true only **below** the block-free injectivity threshold.*

**[THM] Above the T1 block-free-injectivity threshold, the reduced sub-claim holds unconditionally.**
T1 (`audit_norm_per_rung_PROMOTED.md` §1) states the block-free stratum is `E_w`-injective above its
threshold; applied at each seed size `4j` (whose threshold `∝(1+log₂\min(8j,n))` is ≤ the size-`m`
threshold), this gives `N_{4j}(z) ≤ 1` for every `j` and every `z`. Hence
```
   Σ_{j≥1} N_{4j}(z)·C(B−j−1, a−j)  ≤  Σ_{j≥1} C(B−j−1, a−j)  =  C(B,a) − C(B−1,a)  =  C(B−1,a−1)  <  Λ₀,
```
the middle step being the exact Pascal/hockey-stick identity `Σ_{i≥0} C(B−1−i, a−i) = C(B,a)` minus its
`i=0` term. So **above the injectivity threshold the sub-claim is T1 + a binomial identity, not open** —
it is the seed-picture re-derivation of T1's frozen-strip `Λ_max = Λ₀`. `[THM]`

**[MEASURED, exact] The injectivity dichotomy, and an intermediate band.** For `n=16, w=2`:
`p ∈ {97,113,193}` → block-free syndrome map **non-injective** (`max N₄ = 3,2,2`; `max N₈ = 5,5,4`);
`p ∈ {769, 4194353}` → **injective** (`N_{4j} ≤ 1`). But `Λ_max = Λ₀` already holds at `p=193`
(non-injective, `max_z≠0 G = 5 < Λ₀ = 6`) and fails only deeper (`p=97`: `Λ_max = 8 > 6`). So there are
**three** regimes, not two: (i) melted (`Λ_max > Λ₀`), (ii) an intermediate band where injectivity has
failed but `Λ_max = Λ₀` still holds, (iii) fully injective (sub-claim = T1+Pascal). The genuinely open
content lives in bands (i)–(ii), **below** full injectivity.

**[RESOLVED 2026-07-23, from `audit_norm_per_rung_PROMOTED.md` §4].** The deployed prize-box prime is
`≈ 2^{199.9}` (≈200 bits), **above** both the injectivity/rigidity threshold (≈146 bits at ρ=1/16,
γ=0.15) and the list-size constraint (≈172–175 bits), margin ~81–84 bits to 256. So the fixed-word
`Λ_max = Λ₀` at the prize box is a **THEOREM** (T1 frozen strip + Pascal), **not** gated on C1 — the
deployed base code is inside the frozen strip. Consequently **C1's genuine residual is exactly the T4
high-degree line sector**: `C+⟨f₂⟩` with high-degree `f₂` has no in-phase RS superset, so it sits
outside the frozen strip *for any `p`* and is the one object that cannot be brought above the
injectivity threshold (`cluster_count_…degree_stratified.md` §0, same conclusion). The §0 framing "the
reduced sub-claim = C1, open" is thus precise **only for the high-degree / out-of-phase augmented
code**; for the in-phase fixed word it is T1+Pascal. `[RESOLVED]`
