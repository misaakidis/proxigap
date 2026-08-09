# SPORADICS AT EXCEPTIONAL PRIMES: the λ normalization audit (my Poisson model was off by 2^53 —
# the dichotomy dissolves toward FOR-ALL-p), the Hecke-lattice frame, the closure detector
# X_p ≥ 242, and the repelling rational points

*My own reasoning round on exceptional primes, done as orchestrator; the verification and
measurement work is delegated (opus experimentalist reused; sonnet scanner reused) and I am not
polling — their reports will be folded in when they arrive. Everything below is derivation and
audit; the two numbered delegations at the end are what the agents own.*

---

## 1. THE AUDIT: which λ feeds the doubling model? My earlier round used the wrong one.

`ORCH_the_road_to_publication.md` §3 modeled sporadic abundance as Poisson with mean
`λ = 2^{256}/p` — subsets of `μ_256` with vanishing sum — concluding a prime-dependence dichotomy
(`2^{221}` exceptional primes near the card top; most primes failing below `log₂p ≈ 254.5`).
**Audit of the mechanism shows that normalization is wrong.**

What inflates the extremal fibre is a mod-`𝔭` **relation**: a nonzero ternary class vector `v`
(the classes ARE `{−1,0,1}^{128}`, proved in the pantheon round) with `σ_v ≡ 0 mod 𝔭`. The fibre
at the extremal sum is *exactly* `Σ_{v ∈ Rel_𝔭} f_{c₀+v}` — a sum over **class-level** relations.
Subsets enter only through the multiplicities `f`, which are already accounted. So the Poisson
mean for doubling agents is

> **`λ_rel = (3^{128} − 1)/p ≈ 2^{202.9}/2^{255.5} = 2^{−52.6}`, not `2^{256}/p ≈ 1`.**
> The subset-level count is larger by exactly the mean multiplicity `≈ 2^{53}` and counts each
> relation thousands of quintillions of times over. **The reduced instance is count-subcritical by
> 52.6 bits** (while norm-supercritical — the two axes are different, as the repulsion round
> measured).

Consequences, in order of importance:

- **The prime-dependence dichotomy dissolves.** `P[≥ 1 relation] ≈ 2^{−52.6}` per prime;
  `P[≥ 5] ≈ 2^{−270}`; expected exceptional primes across the whole `2^{228.5}` family:
  `≈ 2^{−41}` — **heuristically zero, not `2^{221}`.** Even the weighted Markov form is per-prime
  `≤ ℓ¹/p · 2^{−128} = 2^{−131.8}`, and the large-deviation truth (needing `≈ 28` heavy-class hits
  at `2^{−255.5}` each) is doubly exponentially small.
- **The for-all-`F` reading of `δ* = 520192/2^{20}` is heuristically TRUE after all** — my earlier
  almost-all-only caveat was built on the mis-normalized λ. Corrected in
  `ORCH_what_i_expect.md` with a dated note; the almost-all *proof strategy* (fifth-moment
  architecture) is unaffected — it never used the Poisson model, only divisor counting.
- About `2^{176}` primes of the family (a `2^{−52.6}` density) carry **one** relation — fibre
  `≤ 2^{124.17}`, still under budget. Relations are real and rare; *stacks* of them are the thing
  that heuristically never happens.

*(Why the toy measurements looked supercritical: at `m = 16` the experiment CHOSE `p ≈ 3^{16}/18`
to sit above count-criticality. The prize does not get to choose; its `p` is `2^{52.6}` beyond the
ternary count. The `m = 8` total-repulsion regime is the prize's nearer analogue on this axis.)*

## 2. What an exceptional prime IS: a congruence lattice beating the Gaussian heuristic

`L_𝔭 = {v : Σv_i x^i ≡ 0}`, `det = p`, `dim 128`. Gaussian-heuristic first minimum (ℓ²):
`√(128/2πe)·p^{1/128} = 2.74 × 3.99 ≈ 10.93`. Ternary vectors have `ℓ² ≤ √128 ≈ 11.31`, and the
*dangerous* ones (support ~64) have `ℓ² ≈ 8 < 10.93` — **below the Gaussian heuristic**. So:

> **An exceptional prime is a congruence lattice whose ternary minima sit at-or-below the Gaussian
> heuristic with multiplicity ≥ 5 — an exceptionally good lattice packing arising by arithmetic
> accident.** The right statistical frame is Siegel–Rogers: mean and higher moments of short-vector
> counts over the space of lattices are *theorems* for random lattices (with explicit sublattice
> correction terms — which is what the measured "clustering" should be, quantitatively), and the
> `{L_𝔭}` family is a **thin Hecke-type family** attached to roots of `Φ_256 mod p`. Whether
> Rogers' moments hold for this thin family is exactly the `r ≥ 3` repulsion lemma, restated in
> the language where it has a literature (equidistribution of roots of polynomial congruences —
> proved for quadratics (DFI/Toth), open in general — scanner delegated to confirm state of art).

## 3. The closure detector: composable-5 forces `X_𝔭 ≥ 242`

For five relations to *compose* (inflate one fibre by `2^5`), the clean mechanism needs
disjoint-ish supports — and disjoint supports mean every `ε ∈ {−1,0,1}^5` combination
`Σ εᵢvᵢ` is again ternary and again in `L_𝔭`:

> **Five disjoint-support relations force `3^5 − 1 = 242` ternary lattice vectors.** So
> `X_𝔭 ≥ 242` is a *necessary condition* for the clean exceptional configuration — a cheap
> detector, and a structural reason the measured closure (3% pair rate at the toy worst prime,
> `X = 160`) is the signature to watch: exceptional primes, if any existed, would announce
> themselves with closure-saturated ternary sets, not scattered ones.

## 4. Repelling points: small rationals host NO sporadics

If the root reduces to a small integer, `x ≡ c mod p`, a sporadic needs
`p | Σ vᵢcⁱ` with `0 < |Σ vᵢcⁱ| ≤ 2c^{127}` — impossible when `2c^{127} < p`. At `c = 2` the
stronger statement is exact: `Σ vᵢ2ⁱ = 0` has **no** nonzero ternary solution (the top term
dominates: `|Σ_{i<k} vᵢ2ⁱ| ≤ 2^k − 1 < 2^k` — signed-binary uniqueness). So the "small rational"
points of the parameter space are **repelling** for sporadics — the height gate seen from the
`x`-side. Exceptional primes, if any, live at `x` of high arithmetic complexity; the toy
worst-prime characterization (delegated) tests what "high complexity" concretely looks like.

## 5. Delegations (dispatched; reports awaited, not polled)

**To the opus experimentalist (reused — census + repulsion context):**
(a) verify the class-level inflation formula empirically at `m = 16` (fibre excess `= Σ f_{c₀+v}`
over measured relations — the direct test of §1's normalization);
(b) extend the repulsion factorial-moment measurement to `m = 24, 32` for the k = 5 clustering
scaling exponent;
(c) characterize the worst primes: rank and support-disjointness of their ternary sets, closure
saturation vs the `3^r − 1` law, `X_𝔭` vs `2^{rank}`;
(d) compare measured moments against Rogers-corrected (not naive-Poisson) predictions.

**To the sonnet scanner (reused):** Siegel mean value theorem and Rogers' higher moments (exact
statements, which dimensions/moments are theorems); Södergren(–Strömbergsson) Poisson statistics
for random-lattice short vectors; Duke–Friedlander–Iwaniec and Toth on equidistribution of roots
of quadratic congruences, and the state of the art for higher-degree polynomials; any work on
short-vector statistics in *congruence/Hecke families* of lattices.

## 6. Standing

**BIT-GAIN 0.0000.** §1 is a heuristic-model audit (it corrects my own earlier model, moves no
bound); §2–§4 are frames and small lemmas; the measurements are delegated.

Owned: the **λ normalization audit** — the doubling agents are class-level relations, mean
`2^{−52.6}` not `Θ(1)`, off by the mean multiplicity `2^{53}`; the **dissolution of the
prime-dependence dichotomy** and the restoration of the for-all-`F` reading (heuristically), with
the dated correction planted in the prediction file; the **Hecke-lattice/Siegel–Rogers frame** for
exceptional primes with the thin-family equidistribution question named; the **`3^5 − 1 = 242`
closure detector**; and the **repelling-rational lemma** with the exact `c = 2` case.

**Not claimed:** any of this as proof — §1 is a corrected heuristic, and the architecture (which
never used the Poisson model) remains the proof path; the toy-scale verifications are with the
agents.
