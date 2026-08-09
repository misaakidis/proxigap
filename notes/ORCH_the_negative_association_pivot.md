# THE NEGATIVE-ASSOCIATION PIVOT: congruence-Rogers tops out at k = 2 in the literature — but the
# measured sub-Poisson residual has a MECHANISM (the weight gate forbids close pairs), and negative
# association + the k = 2 formula that EXISTS would replace the k = 5 formula that does not

*My adjudication of the sonnet scanner's Kelmer–Yu follow-up, plus the reasoning it forced.
The scan is a clean negative on the route I named last round; the pivot below is the response.
Verification delegated (opus experimentalist, reused); nothing here is asserted as measured.*

---

## 1. The scan's verdict: the transfer route I named is closed at exactly our moment

I had named Kelmer–Yu as "the closest published precedent" for Rogers on a congruence family.
Fetched and read:

| paper | family | moments proved |
|---|---|---|
| Kelmer–Yu, arXiv:1802.09645 (IMRN 2021) | **symplectic** lattices, not congruence | **k = 2 only** |
| **Ghosh–Kelmer–Yu, arXiv:1911.04739** (IMRN 2022) | *"certain **congruence quotients** of `SL_n(ℝ)`"* — verbatim | **k = 2, explicitly** |
| Han–Lee, arXiv:2507.05905 (2025) | congruence-conditional, **dimension 2 only** | k ≤ 2 |

> **The state of the art on congruence-restricted Siegel-transform moments is `k = 2`. We need
> `k = 5`.** Ghosh–Kelmer–Yu is the real precedent — a second-moment formula on congruence
> quotients, called out in their own abstract as "of independent interest" — but it stops three
> moments short. "Cite Rogers for the thin family" is **not available**, and saying so now saves a
> round.

Two further honest negatives from the same scan: **no Siegel/Rogers moment formula exists for ideal
or module lattices at all** (the Ring-LWE literature is algorithmic — log-unit lattices, short
generators — not probabilistic); and **no citable statement of the roots-of-unity correction to the
Gaussian heuristic** was found, so our `1/2m` intensity stays **the corpus's own observation**.
Nearest lead, unverified and flagged: the HAWK paper (van Gent–Pulles, NIST PQC 2025) on
automorphism-induced shortest-vector multiplicity.

## 2. THE PIVOT: we may not need k = 5 — negative association would do

The orbit verdict changed what the architecture actually requires, and I did not re-derive the
requirement until the scan closed the k = 5 door. Re-derived now:

The `r ≥ 3` patterns need `E[X^{(r)}] ≤ E[X]^r` — the *independence* value. **That is not an exact
moment formula; it is an inequality.** A family of indicator variables satisfying it is
**negatively associated**, and the measurement says our orbits are:

  orbit-binned factorial-moment ratios `0.92, 0.80, 0.70, 0.64` at `k = 2…5` — **all below 1,
  monotonically decreasing.**

> **Restated lemma (better-posed than any earlier form): the orbit-indicator variables
> `{1[orbit O ⊆ L_𝔭]}` are negatively associated. Then every `r`-wise pattern is bounded by its
> independence value, the architecture closes, and the only quantitative input needed is the FIRST
> and SECOND moments — the second being exactly what Ghosh–Kelmer–Yu prove for congruence
> quotients.**
>
> **A `k = 2` theorem plus a structural inequality replaces a `k = 5` theorem that does not exist.**

## 3. And the negative association has a mechanism — the weight gate forbids close pairs

This is why I believe the inequality rather than merely hoping for it. Suppose `v, w ∈ L_𝔭` are
ternary relations in different orbits. Then `v − w ∈ L_𝔭`, and **if `v − w` is ternary and nonzero
it is itself a relation — so it must obey the weight gate `wt ≥ p^{2/φ}`.**

> **Configurations in which two relations are close (ternary difference of weight below the gate)
> are FORBIDDEN.** Relations therefore repel: the gate that makes each one hard to have also makes
> pairs of nearby ones impossible. The ternary relation set is, in effect, **a ternary code whose
> ternary-difference distance is bounded below by the gate** — and packing constraints on such a
> code are exactly negative correlation.

**Why the mechanism is active at the prize, checked rather than assumed.** The effect needs
relations to be *dense* (sparse ones have heavy differences and the gate never binds). Two
independent reasons they are: the measurement at `m = 16` found mean support 10.0–13.0 of 16; and
entropically, ternary vectors of weight `w` number `C(m,w)2^w`, maximised at `w ≈ 2m/3` — so typical
relations sit near `2m/3`, i.e. `≈ 85` of 128 at the prize, deep in the dense regime where
differences are light and the gate bites. **The `m = 16` measurement and the prize sit in the same
regime on this axis** — unlike the `m = 8` height artifact the experimentalist already corrected me
on.

## 4. What this does to the proof map

The architecture's obligations, restated after this round:

1. **Pair term** — proved, `2^{539.2}`, 92 bits under. Unchanged.
2. **`r ≥ 3` patterns** — was "Rogers transfers at `k = 5`" (now known unavailable); **is now
   "orbit indicators are negatively associated"**, with a derived mechanism (§3), a measured
   signature (`0.92 → 0.64`), and a literature-supported second moment (GKY) as the only
   quantitative input.
3. **The falsifier target** — moved 18.7 bits further out last round (`≈425,000` relations, not 5);
   verification in flight.

That is a strictly better position than "we need an unproved generalisation of Rogers", and it
arrived by the scan closing a door rather than opening one — which is the correct use of a scan.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves; §2–§3 restate an open lemma and give it a mechanism.

Owned: the **verified closure of the congruence-Rogers route at `k = 2`** (three papers, quoted,
with GKY identified as the genuine precedent and its limit stated); the two accompanying honest
gaps (no ideal-lattice moment formula; no citable roots-of-unity correction — `1/2m` remains ours,
HAWK flagged unverified); the **pivot from an exact `k = 5` moment formula to negative association**,
which is an inequality, is implied by the measured residual, and needs only the `k = 2` formula that
exists; and the **derived mechanism** for that inequality — the weight gate forbids close pairs, so
relations repel — together with the density check showing the mechanism is live at prize scale.

**Not claimed:** negative association itself (open — this is now *the* lemma); the packing bound's
strength (I have not quantified how much negative correlation the gate buys, only that it is
signed); anything about the residual `0.64`'s exact value, which remains unexplained.
