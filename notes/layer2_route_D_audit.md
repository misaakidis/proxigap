# Route D audit: is the shortfall real?

*2026-07-19. Executes route D of `layer2_strategy.md` §6 — "trace the `√d` back
through the accounting to the exact inequality that introduces it, and check that
inequality numerically."*

**Outcome: the audit did not dissolve the problem. It falsified two claims in my
own strategy note, and confirmed the corpus was already ahead of it.**

---

## D1. There is no `√d`. The gap is one factor of `d`.

`layer2_strategy.md` §1 states the shortfall between Layer 1 and (V) is a factor
`√d`. **That is unsourced and wrong.** The string `√d` occurs nowhere in the
corpus outside my own note. The real accounting is `prove_B2_assemble.md`:

| step | bound | source |
|---|---|---|
| triangle over `\|𝒩\| ≤ d^5` resonant pairs, each `≤ Bp^{7/2}` by G_tame | `\|NP\| ≤ B d^5 p^{7/2}` | §2 [THM] |
| **what B2_assemble needs** | `\|NP\| ≪ d^{4−δ} p^{7/2}` | §1 |
| what random-phase heuristics would give | `d^{3.5}` | §1, §6.2 |

> **The target is one factor of `d` past triangle**, and §6.2 says so explicitly:
> *"Target threshold is `d^{4−δ}`, not `d^{3.5}`. One factor past triangle
> suffices for prize; random-phase is stronger than needed."*

I invented `√d`, presumably by half-remembering the `d^5 → d^{3.5}` random-phase
figure (which is `d^{1.5}`, and is *more* than needed, not less). **Correction
made in `layer2_strategy.md`.**

## D2. My recommended Route C is Door A, and Door A is already `[REFUTED]`

`layer2_strategy.md` §6 recommends, as the **highest-value action**, reframing
the ask as the joint equidistribution law of the coset-sum vector `W(t)`. The
corpus had already autopsied exactly this and closed it — the day before.

`prove_B2_assemble.md` §3.1 [THM]:

    K_res(a,b) := Σ_{resonant (J,J')} χ_J(a) conj(χ_{J'}(b))
                = d^5 · Σ_m 1_{a ∈ C_m³} · 1_{b ∈ C_m³}

— the resonant kernel is supported on **matched cosets**, and there the twist sum
degenerates to *a pure counting weight* `d^5`. Hence §3.2:

> *"The sum over `J,J'` kills every point of `V` outside the cosets, and on the
> cosets the sum is a pure counting weight `d^5`. What remains is ordinary
> (untwisted) Vinogradov on `μ_s` — exactly B2_assemble, not a consequence of
> (G)."*

and §3.1's moral: **`NP` *is* the seed Vinogradov error for `μ_s`.** §7 records
`Door A ⇒ B2_assemble from G_tame` as **[REFUTED] as a route**.

> **My route C is Door A restated in the coset basis.** Asking for the joint law
> of `(W_0,…,W_{d−1})` is asking for Vinogradov on `μ_s`, because by scaling each
> coset carries the same `R_3` as `μ_s`. It is circular in precisely the
> documented way. **Withdrawn.**

This is the pattern the reviewers flagged and I keep reproducing: the structural
observation (twist/coset Fourier duality) was correct and the inference drawn
from it was wrong.

## D3. Route A's refutation was a rediscovery, not a discovery

`layer2_strategy.md` §3 measured that coset averaging supplies no `√d` — ratio
flat in `d`. §3.1 above **explains why**: the cosets are equivalent under
scaling, each carrying the same `R_3` as `μ_s`, so averaging over `m` cannot
gain. The measurement is a numerical shadow of a theorem the corpus already had.

Still worth having as an independent check, but it should be labelled as
confirmation, not as a new closure. **Downgraded in the strategy note.**

**One caveat I must state rather than let stand.** The `−1 ∈ ker ρ ⟺ L` even
dichotomy (§5 of the strategy note) does **not** contradict §3.1's "each coset
has the same `R_3`". The quantities differ: `R_3` is a pure count and *is*
scaling-invariant, whereas I measured `Σ_t |W_m(t)|^{2κ}`, which is
`ψ`-dependent — scaling `a ↦ λa` sends `ψ` to `ψ_λ`, not to itself. The
dichotomy stands; it is simply about a different statistic than `R_3`.

## D4. The measurement: does the required `δ > 0` have margin? **No.**

The audit's own experiment (`experiments/b2_triangle_audit.py`). B2_assemble
needs `|NP| ≪ d^{4−δ}p^{7/2}` with `δ > 0`, i.e.

    KEY := |NP| / (d^4 · p^{7/2})  →  0.

Walked along the **prize diagonal** `s ≈ √p` (`p = k²+1` prime, `d = s = k`),
which is where the asymptotic question lives:

| `p` | 37 | 101 | 197 | 257 | 401 | 577 | 677 | 1297 | 1601 |
|---|---|---|---|---|---|---|---|---|---|
| `d = s` | 6 | 10 | 14 | 16 | 20 | 24 | 26 | 36 | 40 |
| sign of `NP` | − | + | + | + | + | + | + | − | + |
| `tri = \|NP\|/(d^5p^{7/2})` | 0.623 | 0.082 | 0.414 | 0.475 | 0.120 | 0.009 | 0.078 | 0.061 | 0.081 |
| **`KEY = d·tri`** | **3.74** | **0.82** | **5.79** | **7.59** | **2.40** | **0.21** | **2.03** | **2.20** | **3.24** |

> **`KEY` shows no decay.** It fluctuates in `0.2 – 7.6` across `d = 6 … 40` with
> no trend in `p` or `d`. The data are consistent with `|NP| ≍ d^4 p^{7/2}` —
> i.e. **`δ = 0`, exactly the boundary**, which does *not* suffice.

Two honest readings, both worth stating:

- **The triangle step is genuinely lossy by about one factor of `d`** (`tri ≪ 1`
  throughout), so the factor B2_assemble is chasing does exist.
- **But there is no visible margin for `δ > 0`.** The sign of `NP` flips
  (`p = 37, 1297` negative), so the small values (`p = 577`: `tri = 0.009`) are
  near-zero-crossings, not evidence of decay. The corpus's §5 read — *"often
  already near threshold (NP frequently negative); not uniform"* — is confirmed
  and extended from 3 points to 15.

### Validation of the measurement

- **Independent-implementation cross-check.** This script computes `f_j` by DFT
  over the twist index from the coset-sum array; `b2_assemble_coherent.py`
  computes it by direct double loop. On the corpus's three published points they
  agree to 3 significant figures: `(73,8)` 0.0850 vs 0.085; `(101,10)` 0.0822 vs
  0.082; `(163,9)` 0.5405 vs 0.541.
- **Conditioning.** `NP = Total − Paired` is a difference of large numbers, so
  cancellation was checked: `|NP|/Total ∈ [0.035, 1.62]` over the table. Float64
  carries ~16 digits and we need ~2. **No precision problem.**

---

## Verdict

**Route D's question was "is the requirement an artifact?" The answer is no —
but the requirement I audited was not the real one.**

| claim | status after audit |
|---|---|
| shortfall is `√d` | **REFUTED** — it is one factor of `d` (`d^5 → d^{4−δ}`); `√d` was my invention |
| route C (coset-vector joint law) is the highest-value action | **REFUTED** — it is Door A, `[REFUTED]` in `prove_B2_assemble.md` §7 |
| route A refutation is a new closure | **downgraded** — rediscovery of §3.1 |
| `−1 ∈ ker ρ` dichotomy | **stands** — different statistic from `R_3`, no conflict |
| B2_assemble dissolves under audit | **NO** — `KEY` sits at `O(1)`, no margin; genuine tight open problem |

**Net.** Layer 2 is not smaller than believed. `NP` **is** seed Vinogradov on
`μ_s` — that is a theorem, not a framing — so the live routes are the corpus's
(`live_routes_B2.md`: Mudgal upgrade / A3-mono-joint-Larsen / character-sum
attack on `J_3(μ_s)`), and **not** anything reachable by re-basing the twist sum.
The one thing this session's reformulation adds is a cleaner *statement* of why:
the twist and coset bases are exactly Fourier-dual, so no change of basis between
them can create an input that (G) does not already contain.
