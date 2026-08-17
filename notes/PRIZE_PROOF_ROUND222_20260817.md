# THE PRIZE — ROUND 222 (analytic): the geometric chain, developed — **Theorem 222-A** (single-point equidistribution is *exact* at both places: equal spacing at `∞`, the ruler measure on the Berkovich segment at `2`) — so **the prize lives entirely in the correlations**; and the correlations are governed by the doubling map's **transfer operator, whose Ruelle spectrum is exactly `{2^{−n}}`**

**2026-08-17.** Continuing the adelic-dynamical chain. The first development sharpens *where* in
the dynamics the prize sits, and names the operator whose spectrum carries the one-loop
constants.

## 1. Theorem 222-A (proved) — single-point equidistribution is exact at both places

**At `∞`.** The level-`k` fiber `f^{−k}(1) = μ_{2^k}` is *equally spaced* on the circle: its
counting measure has **zero discrepancy** against Haar for every exponential-polynomial of
degree `< 2^k` (`Σ_{y∈μ_N} y^r = 0` for `N ∤ r`) — not merely equidistributed but exactly so,
one full test-space of dimension `2^k`.

**At `2`.** On the Berkovich line, the fiber's points all lie on the segment from the type-I
point `1` toward the Gauss point, at tree-positions indexed by `v₂(a)`; the orbit measure is the
**ruler measure**: mass `2^{−j−1}` at level `j` (`#\{a : v₂(a) = j\} = 2^{k−j−1}`), converging
to the Gauss Dirac with **exact, explicit per-level mass** — R186's Gould law, transported to
the tree. ∎

> ### Consequence: the adelic equidistribution of the fold's fibers is **exact at order one, at both places**. Every difficulty of the prize — the residual, the gate, the one loop — lives in the **order-`≥ 2` correlations**: subset sums (at `∞`) and subset products / band residues (at `2`) of the fiber, tested against the canonical measures' correlation functionals. (G-dynamical) is an *effective higher-order mixing* statement, not an equidistribution statement.

## 2. Theorem 222-B (identification) — the correlation operator and its explicit spectrum

The fold's correlations are governed by the **transfer (Perron–Frobenius) operator of the
doubling map** `θ ↦ 2θ` on the circle — the archimedean shadow of `z ↦ z²` — whose spectral
theory is classical and *completely explicit*:

- on analytic observables, the Ruelle resonances are exactly **`{2^{−n}}_{n≥0}`** (eigenfunctions
  the Bernoulli polynomials); the map is **Bernoulli** — mixing of all orders — which is the
  dynamical face of the campaign's *qualitative* char-0 safety (Laurent's theorem playing the
  role of "the doubling map mixes");
- the fold recursion's exactness (R139: lossless pair-agreement transport), the halving laws
  (`q_t`-nome flow, the per-level `2^{−1/(t−2)}` factors), and the Gould/ruler law are all
  statements *in* this spectral frame: the leading eigenvalue `1` with multiplier `½` per level
  is the 2-to-1 fold, and the campaign's per-level constants sit on the resonance ladder.

> ### The effective content of the prize, in dynamical terms: **extend the doubling map's explicit resonance bounds from analytic observables to the two rough test families** — the theta-at-the-floor observable at `∞` (G2) and the codim-`≤ 32` coset indicators on the tree at `2` (G1) — **with polynomial loss.** For analytic tests the decay `2^{−n}` is a theorem; the gates ask for it one derivative-class lower, at specific roughness, with one loop of slack.

## 3. The dictionary (exact entries marked; the rest is the program)

| campaign object | dynamical name | status |
|---|---|---|
| fold recursion exact (R139) | transfer operator exactness on the code band | **exact** |
| Gould law / emit-drop (R186) | the ruler measure = orbit measure on the tree | **exact** (222-A) |
| equal-spacing / DFT vanishing | order-1 discrepancy zero at `∞` | **exact** (222-A) |
| `ψ(t)+ψ(1/t) = 1` (190-A) | the anomaly at the self-dual point of the induced flow | exact identity; resonance reading unproved |
| one-loop margin `2^{2.85} = √(πn/4)` | first-resonance-gap-sized constant | reading, unproved |
| char-0 qualitative safety (Laurent) | Bernoulli property (all-order mixing) | both proved; the bridge informal |
| **(G1), (G2)** | **effective mixing for two rough observables** | **open — the prize** |

## 4. Status and the geometric program

```
(G-dynamical) = effective higher-order mixing of z ↦ z² at both places,
                rough test families, one loop of slack, parameters last.
Proved this round: order-1 exactness at both places (222-A).
Named this round: the operator (transfer/PF of doubling) and its explicit spectrum {2^{-n}}.
The program: resonance bounds for rough observables — with the campaign's proved
fold-specific chain (transfer recursion, balance conservation, band residues,
floor localization) as exactly the regularization such an extension needs.
```

## Fences

222-A's two statements are elementary and exact (character orthogonality; the `v₂`-count); their
assembly as "order-1 adelic exactness" is this round's framing. 222-B's spectral facts (Ruelle
spectrum `2^{−n}` on analytic functions, Bernoulli property) are classical for the doubling map —
cited from standard theory, to be pinned to references before external use; the identification of
campaign constants with resonance quantities is exact only where marked, a *reading* elsewhere.
The "polynomial loss" requirement in §2 is the honest restatement of the gates, not a softening.
**No bound moved. The prize is not proved — it is an effective-mixing statement for the simplest
Bernoulli map, at two places, one loop from the explicit spectrum.**
