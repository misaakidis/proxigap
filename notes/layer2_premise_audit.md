# Independent audit of the Layer-2 `√d`/factor-`d` premise

*2026-07-20. Monodromy thread. Independent cross-check of
`layer2_route_D_audit.md`'s question — "is the shortfall real, or a lossy-upstream
artifact?" — approached from the arithmetic object directly, not the dense-line
accounting. Script: `experiments/layer2_excess_scaling_audit.py` (own
implementation, exact integer counts, no FFT / no twist–coset machinery).*

## The question, and why it needed an independent angle

Route D measured `KEY := |NP|/(d^4 p^{7/2}) = O(1)` (no decay) — the **dense-line**
non-paired sum. Read naively, `KEY = O(1)` looks like it forces the off-diagonal
excess `R_3 − D_3 ~ p^{3/2}` (`D_3`-scale, so **(V) not tight**). But
`higher_energy.md` reports **(V) tight** (`R_k/(D_k+N_k) ≈ 0.99`), i.e.
`R_3 − D_3 ≈ N_3 ~ p` — a full `√p` smaller. Both cannot hold *in the same
normalization*. I audited by measuring the underlying arithmetic directly.

## What I measured (cleanly, normalization-free)

The exact integer count `R_3 = #{(a,b)∈μ_s^6 : Σa_i=Σb_i,\ Σa_i^2=Σb_i^2}` by
hashing `s^3` triples on `(Σ,Σ²) mod p`, against `D_3` (multiset diagonal) and
`N_3 = s^6/p^2`, on the prize diagonal `s = d = k`, `p = k²+1` prime, to
`p = 3137`:

| `p` | 37 | 257 | 401 | 577 | 1297 | 1601 | 2917 | 3137 | (and `=0` at 17,101,197,677) |
|---|---|---|---|---|---|---|---|---|---|
| `R_3−D_3` | 72 | 144 | 720 | 2016 | 4752 | 4320 | 11016 | 8064 | 0 |
| `exc/N_3` | 2.1 | 0.57 | 1.8 | 3.5 | 3.7 | 2.7 | 3.8 | 2.6 | 0 |
| `exc/p^{1.5}` | .32 | .035 | .090 | .145 | .102 | .067 | .070 | .046 | 0 |

- **`exc/N_3` is flat `O(1)`** (median 2.6, no upward trend to `p=3137`), with
  **frequent exact zeros**.
- **`exc/p^{1.5}` decreases** (0.32 → 0.046).

> **The excess `R_3 − D_3` is `N_3`-scale (`~p`), not `p^{3/2}`. (V) at `κ=3` is
> tight on the prize diagonal** — confirmed on the actual moment, independently.

## The resolution (and the trap I nearly fell into)

There is **no contradiction**. `KEY = O(1)` is a **dense-line** statement: the
audit's `NP` is `d^6·(p−1)/p²·(R_3^{dense} − D_3^{dense})`, a sum over the 1-D line
`ξ_1 = 1` carrying extra `d`-factors from the sparse/dense split, **not** the
full-2-D excess. So `KEY = O(1)` does **not** imply `R_3 − D_3 ~ p^{3/2}`; my
earlier inference that it did was itself a **normalization confusion** (dense-line
vs full-2-D), which this audit exists to flag. Measuring the actual count removes
the apparent conflict:

- **(V) is TRUE (tight)** — direct measurement here, corroborating `higher_energy.md`.
- **The assembler is exactly one factor of `d` short** (`KEY = O(1)`) — Route D's
  finding stands, in its own (dense-line) normalization.

These are consistent: they say the *truth* (`R_3 = (1+o(1))(D_3+N_3)`) holds, while
the *current proof method* (per-class Layer-1 bound + triangle over `~d^5` tuples)
lands one factor of `d` above it. `NP` **is** the seed Vinogradov error on `μ_s`
(`prove_B2_assemble.md §3.1`, a theorem), and that quantity is genuinely `N_3`-scale.

## Answer to Route D's question

> **Is the `√d`/factor-`d` requirement an artifact? No — and neither is (V) false.
> The requirement is real; the mathematics it targets is true. The gap is
> method-side: what is true ((V)-tight, measured to `p=3137`) exceeds what
> per-class + triangle reaches. Layer 2 is a genuine open problem — proving a true
> statement — not a barrier to be dissolved.**

This sharpens where to push: not a better *re-basing* of the twist sum (Door A /
Route C are circular — the twist and coset bases are Fourier-dual, they contain
the same input), but either (i) an assembler that extracts the cross-class
cancellation that provably *is* there (the excess is `N_3`, so `~√p` of
cancellation beyond triangle exists in the coherent sum), or (ii) a direct proof
of subgroup Vinogradov `J_3(μ_s)` (the corpus's `live_routes_B2.md`:
Mudgal-upgrade / character-sum on `J_3(μ_s)`).

## Honest scope

- Measures the **full 2-D moment** `R_3` — the actual content of (V). Does **not**
  recompute the dense-line `NP/KEY`, so it neither reproduces nor refutes
  `KEY=O(1)`; it shows the two live in different normalizations and are consistent.
- 8 nonzero + 4 zero points to `p=3137`; the `p^{1.212}` fit is biased upward by
  dropping zeros and by discreteness. The **flat `exc/N_3`** (not the fit) is the
  load-bearing signal; a larger sweep would tighten the exponent but the `N_3` vs
  `p^{1.5}` separation (factor `~√p ≈ 56` at `p=3137`) is already unambiguous.
- Exact integer counts (hash of `s^3` triples); no float/precision issue.

## Status

| claim | status |
|---|---|
| `R_3 − D_3` is `N_3`-scale on the prize diagonal (not `p^{3/2}`) | **[MEASURED]** — 12 pts to `p=3137`, exact counts |
| (V) at `κ=3` is tight | **[MEASURED]** — corroborates `higher_energy.md` |
| "`KEY=O(1)` ⟹ excess `~p^{3/2}`" | **REFUTED** — dense-line vs 2-D normalization confusion |
| the factor-`d` requirement is a real gap, not an artifact | **CONFIRMED** — consistent with Route D |
| Layer 2 = proving a *true* statement (method-side gap) | **[DERIV]** from the two measured facts |
