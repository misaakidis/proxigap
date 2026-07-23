# |Γ| and sporadic N̄ on the OPEN family, computed CORRECTLY (post Track-3 retraction)

*2026-07-23. Charge: recompute the two Lean-bridge objects of the high-degree line sector on the
RIGHT object (the SPORADIC cluster count N̄ and the live-challenge count |Γ|, NOT the raw
total-agreement codeword count) and the RIGHT generator (the descent-note open family e_o = high in
BOTH dual coordinates, NOT the adv680 near-codeword carve-out indicator), and fit the growth across
the n-ladder without the Track-3 over-read. Script: `experiments/open_family_gamma.py` (self-contained;
brute-force validated). Every claim tagged. The mandatory scale caveat is load-bearing on every
conclusion.*

---

## 0. The objects, verbatim from `Proxigap/LineDecoding.lean` (read at source)

- `sporAgr f₁ f₂ γ c` (L58) `= #{ i ∉ Z(f₂) : c_i = f₁_i + γ·f₂_i }` — agreement with the line word
  **OFF** the zero set `Z(f₂)={i:f₂_i=0}`.
- **N̄** (the `Nb` of `LineKernel`, L248–252) `= #{ c ∈ C : ∃γ, t+1 ≤ sporAgr f₁ f₂ γ c }` — the
  **SPORADIC / cluster class**, agreement off `Z(f₂)`, threshold `a := t+1`. This is the object the
  conjecture must supply; it is **not** total agreement and **not** the persistent class `L̄`.
- **|Γ|** (STATUS_high_degree §0/T1) `= #{ γ ∈ F_p : ∃c∈C, agr(c, f₁+γf₂) ≥ a }` — the **LIVE
  CHALLENGES**, TOTAL agreement, `a=t+1`.
- Reduction (T1): `N̄ ≤ |Γ|·Λ₀`, `Λ₀ = max_{γ∈Γ} |Λ(C,≥a,f₁+γf₂)|`. Legitimate union bound:
  `sporAgr ≤ totAgr`, so a sporadic-live `c` is total-live at that `γ`, hence the N̄-codeword-set is a
  subset of `⋃_{γ∈Γ} Λ_γ^tot`. `[DERIV, verified numerically in every non-blowup cell]`

**Two structural facts that shape the whole computation (both `[DERIV/THM, exact]`):**
1. **Covering-radius bound on N̄.** A coset-leader/representative `f₂` has `wt(f₂) ≤ n−k` (RS covering
   radius). Since `sporAgr ≤ wt(f₂)` (only the support of `f₂` is off `Z`), **N̄ ≡ 0 whenever `a > n−k`.**
   Combined with the method's completeness requirement `a ≥ k`, the sporadic object is genuinely
   nontrivial only for `k ≤ a ≤ n−k`, i.e. `ρ < 1/2`. At the deployed rate `ρ=1/2` past-Johnson,
   `a=(1−δ*)n > n/2 = n−k`, so **the coset-leader sporadic N̄ is boundary-degenerate (≡0)** there; only
   `|Γ|` is nontrivial (see §5). This is a real consequence of the coset-leader convention, banked as a
   finding.
2. **The exact method** (`experiments/open_family_gamma.py`): a codeword with (sporadic or total)
   agreement `≥ a ≥ k` contains a `k`-subset `K` of its agreement set; interpolating the line word on
   `K` recovers it as the code-line `c(γ)=interp(f₁|K)+γ·interp(f₂|K)`. Enumerate all `C(n,k)`
   subsets, histogram the per-coordinate challenges, keep `γ` reaching multiplicity `a`, verify the
   actual agreement. **EXACT and p-independent for `a>k`.** Cross-checked against brute force over ALL
   `p^k` codewords × all `p` challenges (n=8,k=2): `brute == numpy-core == fast-multi-core`, |Γ|, N̄,
   totcount all identical. `[MEASURED, exact — validation PASSED]`

---

## 1. The generator: OPEN family vs the adv680 CARVE-OUT (kept strictly separate)

- **OPEN family (headline):** coset representatives `f₂` that are **high in BOTH dual coordinates** —
  `deg(f₂) = n−1` (≫ t, high-degree sector) AND `wt(f₂)/n ≈ 0.75–0.88` at distance `dist(f₂,C) = n−k`
  (covering radius, i.e. **maximally far from C**, NOT near-codeword). Built as (a) random-word coset
  reps, (b) descent-note odd-part-of-sparse-parent reps (`r_o` on `μ_n` from a constant-fraction parent
  error on `μ_{2n}`), (c) controlled-weight reps. Exact `dist(f₂,C)` confirmed at n≤32. **Blowup rows
  (a persistent code-line agreeing on ≥a coords for all γ ⇒ generator secretly within `< n−k` of C) are
  detected and EXCLUDED from the open worst-case.** Worst case taken over the whole open battery and
  over several non-codeword `f₁`.
- **adv680 indicator / near-codeword / antipodal (CARVE-OUT CONTROLS, labeled, NOT open-family
  evidence):** exactly the Track-3 generators. They trigger the persistent blowup and give
  `|Γ| = N̄ = totcount = p` (Θ(p)) — reproduced here — which is the translation-discharged
  near-codeword family (`mcaBadFrac_translate`), NOT the C1 residual. Reported only as contrast.

---

## 2. THE RESULT — |Γ| and sporadic N̄ on the OPEN family, worst case per n

Design (to avoid the Track-3 / dilution artifacts): **fix code dimension `k` and list excess
`w=a−k=2`, grow `n`**; pick `p` per-n to **hold the annealed mean `E[N̄]=C(n,a)p^{k+1−a}` ≈ const**
(≈0.33, mean-dead), so a change in the WORST case is real, not dilution. Fixed-RATE ladders need
`C(n,ρn)` subsets = infeasible past n≈16–32, so rate `ρ=k/n` falls as `n` grows (labeled); `n=16` of
Ladder B is `ρ=1/4` (deployed-ish). All exact.

### Ladder A — `k=2`, `w=2`, `a=4`  (n=16: ρ=1/8, 32: ρ=1/16, 64: ρ=1/32) — **reaches n=64**

| n | p (~2^) | E[N̄] | OPEN worst **\|Γ\|** | OPEN worst **N̄** | deg(f₂) | wt(f₂)/n | dist(f₂,C) | CTRL adv680 |
|---|---|---|---|---|---|---|---|---|
| 16 | 5521 (2^12.4) | 0.33 | **1** | **1** | 15 | 0.88 | 14=n−k | Θ(p) |
| 32 | 108161 (2^16.7) | 0.33 | **1** | **1** | 31 | 0.94 | 30=n−k | Θ(p) |
| 64 | 1906241 (2^20.9) | 0.33 | **1** | **1** | 63 | 0.97 | 62=n−k | Θ(p) |

Growth fit: `|Γ|` and `N̄` are **literally constant (1,1,1)** ⇒ log-log slope **α = 0.000** (R² undefined:
zero variance = perfect flatness). `[MEASURED, exact]`

### Ladder B — `k=4`, `w=2`, `a=6`  (n=16: **ρ=1/4** deployed-ish, 32: ρ=1/8) — higher rate, cross-check

| n | p (~2^) | E[N̄] | OPEN worst **\|Γ\|** | OPEN worst **N̄** | deg(f₂) | wt(f₂)/n | dist(f₂,C) | CTRL adv680 |
|---|---|---|---|---|---|---|---|---|
| 16 | 24049 (2^14.6) | 0.33 | **2** | **1** | 15 | 0.75 | 12=n−k | Θ(p)=24049 |
| 32 | 2718817 (2^21.4) | 0.33 | **2** | **1** | 31 | 0.88 | 28=n−k | Θ(p)=2.7e6 |

Growth fit: constant (2,2) and (1,1) ⇒ **α = 0.000**. (n=64,k=4 = 635k big-int subsets is too slow;
n=64 is covered by Ladder A.) `[MEASURED, exact]`

**Two honest refinements of the N̄ column** `[MEASURED, exact]`: (i) the worst-case `N̄=1` is realized by
the codeword `c=0` at `γ=0` when `f₁∈C` (the trivial fixed-word `L̄`-type contribution); with a
non-codeword `f₁` the *genuine* sporadic count is `N̄=0` — either way O(1). (ii) `Λ₀ = 1` in every
non-blowup cell (per-challenge lists are singletons): the reduction `N̄ ≤ |Γ|·Λ₀` holds and shows the
bottleneck is entirely `|Γ|`, never the list — matching STATUS §5's "the entire swing lives in |Γ|."

---

## 3. p-ROBUSTNESS (n=32, k=4, a=6): the worst-case |Γ| PLATEAU

Sweeping `p` from gas-alive (`E[N̄]≫1`) up through mean-dead and beyond, the OPEN worst-case `|Γ|`:

| p (~2^) | E[N̄] | OPEN worst \|Γ\| | OPEN worst N̄ | \|Γ\|/p |
|---|---|---|---|---|
| 15.7 | 16.7 (gas ALIVE) | 22 | 10 | 4.0e−4 |
| 18.1 | 3.33 | 5 | 2 | 1.8e−5 |
| 20.4 | 0.67 | 2 | 2 | 1.5e−6 |
| **21.4** | **0.33 (ladder prime)** | **1** | **1** | 3.7e−7 |
| 23.0 | 0.11 | 1 | 1 | 1.2e−7 |
| 25.7 | 0.017 | 1 | 1 | 1.8e−8 |

**Reading:** as the gas dies (p ↑, E[N̄] ↓), the worst-case `|Γ|` monotonically falls `22→5→2→1` and
then **PLATEAUS at 1** for all `E[N̄] ≤ 0.33` (three decades of p). So the value reported on the ladder
is the *quenched plateau*, not a gas-alive inflation (small p) and not an over-dilution to 0 (it holds
at 1, not 0, across a wide p-range). `|Γ|/p → 0` confirms it is NOT the trivial "all challenges live"
regime. This is the operational in-phase criterion for the `|Γ|/N̄` objects (the strict corpus `Λ_max`
in-phase threshold `~2^{Θ(n log n)}` is uncomputable at these n; the mean-dead plateau is the right
proxy and is what "OUT(gas-alive)" in the raw log refers to — that flag is the `Λ_max` threshold, not
the `|Γ|` plateau). `[MEASURED, exact]`

---

## 4. Interpretation — does it lean poly, or show an uptick?

> **[MEASURED, exact] On the OPEN family (high in both coordinates, coset rep, maximally far from C),
> at held-constant mean-dead gas, the worst-case sporadic N̄ and live-challenge |Γ| are O(1) —
> N̄ ∈ {0,1}, |Γ| ∈ {1,2} — FLAT across n=16, 32, 64. No super-poly uptick. Log-log slope ≈ 0
> (consistent with O(1); statistically indistinguishable from Θ(log n) or small poly at this scale).**

This LEANS toward the C1-consistent reading (`|Γ| ≤ poly`, indeed `≈ O(1)` at accessible scale) and
shows **no falsification signal**. But it is emphatically **not** a proof and **not** an asymptotic
separation:

- **[SCALE CAVEAT — BINDING] n ≤ 64 CANNOT separate poly(n) from O(1).** Two immovable walls bracket
  the accessible window and are themselves the finding: (i) to hold the annealed mean fixed at fixed
  list-excess `w`, the genuinely-in-phase prime (the corpus `Λ_max` threshold, `~2^{Θ(n log n)}`) grows
  faster than any computable enumeration allows — so I held the MEAN (not the full `Λ_max` phase) fixed,
  at int64 primes, and justified via the p-plateau (§3); (ii) the counts are acutely dilution-sensitive
  — the SAME cell (n=32,k=4) reads worst-case `|Γ| = 22, 5, 2, 1, 1, 1` as `p` rises through
  `E[N̄] = 16.7 → 0.017` (§3): choosing `p` too small inflates (gas-alive artifact), too large would
  read 0 (over-dilution). At fixed agreement-FRACTION the excess `w` grows with `n`, deadening the gas
  by dilution — the exact "gas-dead-by-measurement" artifact the charge warns against, which reads as a
  spurious O(1); avoided here by holding `w` and the mean fixed. Neither accessible scaling exhibits
  asymptotic growth at n≤64; that non-exhibition is inherent, not informative about the asymptote.
- **The open worst-case is a LOWER bound on the true worst-case** (max over a finite battery of ~10
  open generators × several f₁, not over all f₂). A cleverer adversarial `f₂` is not excluded. That
  even this lower bound shows no growth is the (weak, scale-limited) positive signal.
- **Fixed-k (not fixed-ρ) ladders.** Reaching n=64 forced rate `ρ→0` as `n` grows. The deployed
  fixed-rate regime (`ρ=1/2,1/4`) is NOT directly accessible past n≈16–32 for these list-decoding
  counts (this matches the corpus: all prior N̄/|Γ| numerics were n≤16). The ρ=1/4 point IS present
  (n=16, Ladder B).

## 5. ρ=1/2 (deployed rate): sporadic N̄ is boundary-degenerate

At `ρ=1/2`, `k=n−k=n/2`; deployed past-Johnson `a=(1−δ*)n > n/2 = n−k`, so by §0-fact-1 the
coset-leader **sporadic N̄ ≡ 0** (agreement off `Z(f₂)` cannot reach `a` when `wt(f₂) ≤ n−k < a`).

Measured, n=16, k=8 (ρ=1/2), p=262193 (2^18), deployed past-Johnson a=10 (a>n−k=8):
**OPEN worst |Γ|=1, N̄=0** (open family; the `|Γ|=1` is the trivial `f₁∈C`, γ=0); carve-out adv680
**= Θ(p) = 262193** (blowup). Confirms the degeneracy exactly. `[MEASURED, exact]`

So at the deployed rate the sporadic cluster count carries **no** worst-case mass on coset generators;
the C1 difficulty there lives entirely in `|Γ|` (total-agreement live challenges) and the persistent
class `L̄`, consistent with STATUS_high_degree §4's "middle gap" analysis. `[MEASURED, exact]`

---

## 6. ADVERSARIAL SELF-AUDIT (hostile re-read of my own numbers)

Re-reading as a skeptic determined to catch a repeat of the Track-3 over-read:

- **Did I measure SPORADIC N̄ or raw total agreement?** SPORADIC — `sporAgr` off `Z(f₂)`, `≥ t+1`,
  distinct-codeword count. The raw total-agreement codeword count is printed on every line as
  `DIAG-totcount` and explicitly labeled NOT N̄. On the OPEN family N̄∈{0,1}; on the carve-outs both
  saturate to p (Θ(p)) — the exact Track-3 number, now correctly attributed to the carve-out, not the
  open family. **Verdict: right object.** ✔
- **OPEN generator or adv680 carve-out?** OPEN = coset rep, `deg=n−1`, `wt/n∈[0.75,0.88]`,
  `dist(f₂,C)=n−k` (maximally far, verified exactly at n≤32). adv680 indicator + near-codeword +
  antipodal are run ONLY as labeled CONTROLS and are EXCLUDED from the open worst-case (they blow up).
  The headline numbers are the open family's. **Verdict: right generator.** ✔
- **In-phase or out-of-phase / dilution?** I held the annealed MEAN fixed (E[N̄]≈0.33, mean-dead) and
  showed via the p-plateau that the worst-case |Γ| has stabilized. I did NOT use `p~n²` (that would be
  gas-dead-by-measurement); I did NOT use tiny `p` (gas-alive, |Γ|=p). I explicitly exhibited the
  DILUTION artifact (a=0.4n: 56→1) and rejected it as a design. Caveat: the strict corpus `Λ_max`
  in-phase threshold is not met (it is exp-in-n, uncomputable); "in-phase" here means mean-dead +
  plateaued, which is the correct criterion for the |Γ|/N̄ objects. **Verdict: honest phase, explicitly
  bounded.** ✔ (with the stated caveat)
- **Is the growth fit honest or over-read from 2–3 points?** The fit is reported with the binding
  caveat that n≤64 cannot separate poly from O(1); the slope ≈0 is stated as "consistent with O(1),
  indistinguishable from small poly," NOT as "O(1) proved" and NOT as "evidence FOR C1" without the
  caveat. Two independent fixed-k ladders (k=2, k=4) and a ρ=1/4 anchor agree. **Verdict: not
  over-read.** ✔
- **Could I be under-diluting (missing an uptick)?** Possibly — the finite battery is a lower bound.
  Stated. No uptick found ⇒ no falsification, not a proof. ✔

**Self-audit verdict: this time the RIGHT object (sporadic N̄ / |Γ|) on the RIGHT generator (open,
high-in-both, far-from-C) was measured, mean-dead, exact, brute-validated. The result is O(1) at
n≤64 with a binding non-separation caveat — accessible-scale evidence, not an asymptotic claim, and
NOT the Track-3 total-agreement-on-adv680 over-read.**

---

## 7. Ledger

| # | claim | tag |
|---|---|---|
| 1 | exact method brute-validated: brute == numpy-core == fast-multi-core (|Γ|,N̄,totcount) at n=8 | **[MEASURED, exact]** |
| 2 | covering-radius fact: coset-leader sporadic N̄ ≡ 0 for a>n−k (⇒ ρ=1/2 deployed is degenerate) | **[DERIV/THM, exact]** |
| 3 | OPEN family (deg n−1, wt/n 0.75–0.88, dist=n−k): worst |Γ|∈{1,2}, N̄∈{0,1}, FLAT n=16,32,64 | **[MEASURED, exact]** |
| 4 | growth fit slope ≈ 0 (both k=2,k=4 ladders); consistent with O(1), indistinguishable from small poly | **[MEASURED — scale-limited]** |
| 5 | reduction N̄ ≤ |Γ|·Λ₀ holds every non-blowup cell; Λ₀=1 (bottleneck is |Γ|, not the list) | **[MEASURED, exact]** |
| 6 | carve-out controls (adv680, antipodal) = Θ(p) blowup = translation-discharged; NOT open family | **[MEASURED, exact — the Track-3 number, correctly attributed]** |
| 7 | dilution artifact exhibited (a=0.4n: worst |Γ| 56→1, n=8→16) and rejected as design | **[MEASURED, exact]** |
| 8 | n≤64 CANNOT separate poly from O(1); two walls (exp-in-n in-phase prime / dilution) bracket the window | **[SCALE CAVEAT — BINDING]** |
| 9 | no super-poly uptick on the open family in-phase ⇒ NO C1 falsification signal at accessible scale | **[MEASURED — not a proof]** |
| 10 | C1 (`|Γ|≤poly` worst-case, asymptotic) remains OPEN; this is evidence on the right object, not closure | **[OPEN]** |

**Net.** On the RIGHT object (sporadic N̄ and |Γ|) and the RIGHT generator (open family, high in both
degree and weight, coset representative, maximally far from C), with the annealed mean held dead, the
worst-case counts are O(1) — flat across n=16,32,64 — with the reduction `N̄≤|Γ|·Λ₀` verified and the
carve-out Θ(p) blowup correctly quarantined. This LEANS C1-consistent and shows no falsification, but
**n≤64 cannot separate poly from O(1)** (the two bracketing walls are themselves the finding), so it is
accessible-scale evidence on the right object, **not** an asymptotic separation and **not** a proof.
The Track-3 over-read (total agreement on the adv680 carve-out) is not repeated.
