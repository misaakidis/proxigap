# THE PRIZE, RIGOROUSLY — ROUND 10: exact cross-page independence, the end-to-end plan, and the overnight instrument
**2026-08-14.** Round 10. Instruction: rethink previous findings for better fits, plan end-to-end
to avoid dead-ends, and produce an exhaustive overnight laptop experiment aimed at the obscure
parts (capacity fine structure, model misfits, hidden mechanisms). Delivered: one new exact law
(with an anomaly honestly chased down), the plan, and the instrument.

> **Theorem P-J1 (exact cross-page independence).** Over uniform lines, for any two distinct
> witness sets `T ≠ T'` and any fixed distinct slopes `γ ≠ γ'`:
> `Pr[T caught at γ ∧ T' caught at γ'] = q^{−2s}` — **exactly independent, for every overlap**
> `d = dim(M_T ∩ M_{T'})`. For the SAME slope: `Pr = q^{−(2s−d)}` — a `q^d` enhancement.
> *Proof.* The joint condition is `(Φ+γΨ)|_{M_T} = 0 ∧ (Φ+γ'Ψ)|_{M_{T'}} = 0`; its rank is
> `dim(graph_γ(M_T) + graph_{γ'}(M_{T'}))`, and the graphs meet trivially when `γ ≠ γ'`
> (`(λ,γλ) = (μ,γ'μ) ⟹ λ = μ ∈ M∩M' ∧ (γ−γ')λ = 0 ⟹ λ = 0`) — full rank `2s` regardless of
> `d`. Same slope: rank `2s−d`. ∎

**This is the no-2-term-syzygy law's probabilistic face** — one Vandermonde transversality,
two consequences: no short relations (Round 9 S1), and all second-order correlation of badness
confined WITHIN pages (witness multiplicity), none across pages. **The prize is not proved.**
HANDOFF untouched.

---

## 1. Verification, including an anomaly chased to ground

At `(16,8,t=6,s=2)`, 40,000 lines: same-slope law dead-on (`d=1`: 1.00e-4 vs 1.06e-4 predicted;
`d=0`: 0 events vs 0.44 — consistent). The distinct-slope rows at `d=0` showed a ~2.4× excess
(19 events vs 8.4, ~3σ) — against an *exact* theorem. A 10× focused re-run (400,000 lines per
case): **41 vs 42.1 (ratio 0.97) and 37 vs 42.1 (0.88)** — independence exact; the excess was
noise. Recorded because the discipline matters: a 3σ misfit against a two-line proof is a coin
worth flipping ten more times, and this one landed with the proof.

## 2. Rethink: what P-J1 re-explains across the season

- **The Poisson floor's precision** (Round 8: measured 55 vs predicted 55.6): cross-page
  independence is exact, so the only deviation channel is within-page clustering — which the
  `q^d` law prices, and which is small at generic instances. The entropy floor `q(1−e^{−μ})` is
  not a heuristic; its second-order error is now a theorem-shaped quantity.
- **P-B2's tails** (Round 2) used pairwise independence of saturated pairs; P-J1 generalizes it
  to every divisor pair at every overlap — the tail computations inherit exactness.
- **Variance structure**: `Var[B] − Poisson` is carried entirely by page-occupancy second moments
  `Σ q^{1−2s+d(T,T')}` — a computable divisor-lattice sum (the packing polynomial `P₂`), and an
  overnight-measurable.

## 3. The end-to-end plan (dead-end avoidance, stated with kill-criteria)

**Route I — configuration counting (primary).** P-J1 (done) → **r-term syzygy capacity** for
small `r` (Round 11: 4-term law via divisor-lattice inclusion–exclusion; *kill-criterion*: if
4-term capacity alone already exceeds the `2^{139}` budget, the route is dead) → **cokernel
rigidity counting** (saturated configurations pin their lines; enumerate configurations, not
lines) → the **finite-moment window**: beyond `m* ≈ 2(n−k)/s` every additional module is
rank-forced, so moments up to `m*+1` may suffice to control the adversarial max — derive or
refute this compression (Round 11's main derivation target; if it fails structurally, fall to
Route II).
**Route II — arithmetic/tower.** Complete m-term laws at new `(m,n)` (overnight Part D decides
three), prove the Fermat-concentration degenerate branch, extend the coset charge to approximate
cosets. *Kill-criterion*: overnight Part B finding non-arithmetic bias in entropy bad sets.
**Route III — empirical steering.** The overnight detachment curve (Part A) decides whether the
adversarial max tracks the Poisson floor below threshold. If it detaches, its mechanism — not a
guess — becomes the object.

## 4. The overnight instrument (`experiments/prize_overnight_20260814.py`)

Self-contained (numpy only), checkpointed (JSONL, resume-safe), CLI-budgeted. Parts:

- **A — detachment sweep (capacity fine structure).** Grids over `(n,k,s)` spanning the GV
  crossing (`μ` from 10² to 10⁻⁵), exhaustive support-side syndrome engine (numpy-batched; at
  `n=32, k+s=8` a full 10.5M-witness scan per line): B histograms, adversarial hill-climb max vs
  the Poisson floor, variance vs P-J1, occupancy spectra. *Question: where and how does the
  adversarial max detach from the entropy floor?*
- **B — hidden arithmetic of bad sets.** Multiplicative/additive character bias and subgroup
  (μ_d) concentration of measured bad sets vs √B baselines. *Question: is "incompressible"
  hiding arithmetic we haven't charged?*
- **C — witness-geometry census.** Union/overlap/antipodal statistics of entropy witnesses vs
  the random-t-set null; per-line rank U, deficiency, qualifying-triple counts. *Question: is
  the entropy sector's syzygy spectrum really long-only?*
- **D — three new complete resonance laws.** Exhaustive sporadic scans below proved ceilings:
  `(7,16)` to `7⁸`, `(9,16)` to `9⁸ ≈ 43M`, `(3,32)` to `3^{16} ≈ 43M` — odd `m`, so every
  vanishing sum is sporadic (Lam–Leung parity). *Questions: does Fermat concentration hold at
  `m = 7, 9`? At `(3,32)`, do the sporadics track the FACTORS of the composite `F₅ = 641 ×
  6700417` (both `≡ 1 mod 64`)? — the conjecture's first test at a composite Fermat level.*
- **E — span-formula hunt.** Trace spans inside `Z` across levels (the unexplained 20-of-28),
  and rank-growth curves `rank U(b)` over partial bad sets — the syzygy-onset geometry.
- **F — the rigidity→entropy transition.** Sweep `k` at fixed `(n,s)`: where adversarial
  richness turns on, against the `n^{k+1}`-charge and entropy-floor models.

Run: `python3 experiments/prize_overnight_20260814.py --hours 8` (parts/order configurable;
`--parts DA` etc.). Returns `overnight_results.jsonl` + a printed summary; both are what the
next round analyzes. Startup self-test cross-checks the fast engine against the season's Hankel
engine before any measurement.

## 5. Round 11 registration

(i) Analyze the overnight JSONL: detachment curve, variance-vs-P₂, census deviations, the three
new laws and their tower structure. (ii) Derive the finite-moment window (`m* ≈ 2(n−k)/s`)
compression or refute it. (iii) The 4-term syzygy law. (iv) If Part B finds bias: name the
mechanism before anything else.

## 6. Fences

P-J1's proof is two lines on P-H1's frame; verified at one instance with the 10× adjudication
recorded above. The `q^d` same-slope law is verified at `d=1` (4 events vs 4.25 — thin but
matching; the overnight accumulates more). The plan's kill-criteria are commitments, not
theorems. The overnight instrument's decoder-free engine is exact (exhaustive witness
enumeration); its hill-climb maxima are lower bounds on adversarial maxima, never upper bounds.
**The safe half of the prize remains open (long-syzygy capacity below GV).** **The prize is not
proved.** HANDOFF untouched per instruction.
