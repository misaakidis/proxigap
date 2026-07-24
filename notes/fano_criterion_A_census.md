# Criterion (A) — Fano identity, census, and refined liquid predicate

*2026-07-24. Script: `experiments/fano_census_A.py`. Attacks the uniform Fano
gap needed for windowed L4 (`l4_window_reduction.md`). C1 [OPEN].*

---

## 1. Exact identity for κ₂  [DERIV]

Let `A(u,v) = Σ_{|S|=m} ψ(u Σ_{a∈S} a + v Σ a²)` over `S⊂μ_n`, and `C=C(n,m)`.
For the occupation field `G` on all `p²` syndromes (incl. `z=0`):

    Σ_z G(z)² = p^{−2} Σ_{u,v} |A(u,v)|²,
    λ₀ = C / p²,
    Var(G) = p^{−4} Σ_{(u,v)≠(0,0)} |A(u,v)|²,
    F₀ = Var/λ₀ = (1/(C p²)) Σ_{(u,v)≠0} |A(u,v)|².

So the Fano factor is exactly the **nontrivial exponential-sum mass** of the
m-subset indicator against the weight-(1,2) additive characters. Criterion (A) is a
uniform bound on that mass below the Poisson level `C p²`.

(The L4 fibre convention drops `z=0`; measured `F` and `F₀` agree to ≤0.01 in the
census — the distinction is negligible for (A).)

## 2. Census results (n∈{16,20,24,32}, all eligible p<400 / <360)

| class | count | meaning |
|---|---|---|
| LIQUID (`dens≥6`, `F<1`) | 8 | Fano headroom present |
| **FALSE-liq** (`dens≥6`, `F≥1`) | **2** | dens OK, no headroom |
| MARG / SPARSE | 14 | outside dense band |

**LIQUID F:** min 0.06, med 0.41, max **0.76** ⇒ empirical `δ≈0.24` *on the liquid
subclass only*.

**FALSE-LIQUID cells (criterion (A) counterexamples if quantified on dens alone):**

| (n,m,p) | dens | F | R=N̄/λ |
|---|---|---|---|
| (24,12,193) | 6.90 | **2.13** | 1.76 |
| (32,8,353) | 7.19 | **2.48** | 1.71 |

Both sit in a thin strip `dens∈[6,8)` just above the old cutoff.

## 3. Verdict on (A)

**Uniform `F≤1−δ` on `{dens≥6}` is FALSE in-range** — two counterexamples.

Refined options (not yet chosen):

1. **Raise the density floor:** on this census, all cells with `dens≥10` are liquid
   (`F≤0.76`). False liquids live only in `[6,8)`. Possible fix: liquid := `dens≥10`
   (or `≥ dens_*(n)`). Still owed: prove no false liquids at high dens asymptotically.
2. **Keep `F<1` in the predicate:** liquid := `dens≥6 ∧ F<1`, and prove (A) only on
   that set (circular for proving Fano, but fine as a conditional L4 input if Fano
   is obtained another way).
3. **Arithmetic exceptional set for Fano:** characterize `{p: dens(p)≥6, F(p)≥1}` as
   sparse (possibly related to smoothness / residue of `p` mod high 2-powers). Not
   visible from 2 samples alone.

**Honest status of (A):** OPEN, and the naive dens≥6 quantification is **refuted**.
Best empirical working hypothesis: **`dens≥10 ⇒ F≤1−δ` with `δ≈1/4` in-range**.

## 4. Impact on windowed L4

Headroom reduction stays correct: L4 ⟺ R≤((1−F)λ/2)θ².
Without (A) on dens≥6, L4 can only be claimed on the **true-liquid** set
`{dens≥10}` (empirical) or `{F<1}`. The false-liquid strip is a new residue class of
difficulty — smaller than Exc condensation, but it blocks a blunt density-only (A).

## 5. Next for (A)

1. Extend census to dens∈[8,15] at larger n/p (confirm dens≥10 clears false liquids).
2. On false liquids, compute the dominant `(u,v)` contributing to `Σ|A|²` — name the
   character that breaks sub-Poisson.
3. Sheaf/Weil attack on `Σ_{(u,v)≠0}|A|² ≤ (1−δ) C p²` in the high-dens band.

C1 [OPEN]; criterion (A) refined, not closed.
