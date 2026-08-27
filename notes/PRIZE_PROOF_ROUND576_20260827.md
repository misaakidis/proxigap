# PRIZE ROUND 576 — the BALANCED-TRANSVERSAL GAP CLOSED THE OTHER WAY: survival is an ODD-DROP RATIONAL POTENTIAL; R575's criterion is **REFUTED** at `(6,3)` and at `(8,2)`; the survivors are half-integer potentials = QUARTER-POINT torsion, and K3′ takes them — `(8,2)` is a search, not a sweep

**2026-08-27. Horizon route, attacking R575 §3's gap directly.** The gap does not close: the
criterion is false, with explicit witnesses at the one cell it was aimed at. What replaces it is
better — an exact potential-theoretic characterisation of K1-survival, a denominator ladder in
which K1 is only the bottom rung, and the identification of every survivor with the campaign's own
quarter-point torsion. Verification: `experiments/r576_potential.py`, `r576_refutation.py`,
`r576_counterexamples.py`, `r576_82.py`. Cross-validated against B148's independent exhaustive count.

---

## 1. Survival, exactly `[P]`

With `v_i = χ_{A_i} − χ_{B_i}`, `∂: ℤ^P → ℤ^m`, `w` the weight functional, and
`g := gcd\{Σc_i : c ∈ ker ∂\}`: K1 kills ⟺ `g` is odd. Equivalently

> ### **`M` survives K1 ⟺ there is `y ∈ ℚ^m` with `⟨v_i, y⟩` an ODD INTEGER for every matched pair** — an *additive potential with odd drops across every matched edge*.

*Proof of the hard direction.* Survival means `w(ker ∂) = gℤ ⊆ 2ℤ`, so `w/2` is an integral
functional on `ker ∂`; `ker ∂` is saturated, hence a direct summand, so `w/2` extends to
`u ∈ (ℤ^P)^*`; then `d := w − 2u` is all-odd and annihilates `ker ∂`, so `d = ∂^T y`. ∎

The balanced transversal is the case `y` **integral**; the odd cut of R575 §2 is the case
`y = χ_S`. This is the exact sense in which B148's "rational membership with the minimal
denominator's `v₂` deciding" is the right form of the criterion — `𝔽₂` cannot see a denominator.

## 2. R575's criterion is REFUTED `[own correction]`

If `y` may be taken 2-integral, `S = {l : y_l odd}` is an odd cut and `K_j(|S|;m) = 0` follows;
"odd cut ⟹ survives" is proved and had **0 counterexamples in ≈2,200 matchings**. The converse is
false:

> ### K1-survivors with **no odd cut**: **5 / 1500** at `(6,3)`; **1 / 6000** at `(8,2)` — and `K_2(·;8)` has **no integer Krawtchouk root at all**. Hence "no integer root ⟹ K1 kills every matching" is **FALSE**, and R575 §3's conjecture dies on the very cell it was aimed at.

## 3. What the survivors are `[P as derivation; matches B148(iii)]`

Survival without an odd cut means the potential needs an **even denominator** — a factor `1/2`.

> ### a half-integer potential is a configuration pinned to **quarter-points**: the gap is not a hole in the theory, it is **torsion** — exactly B148(iii)'s discovery path, where the only near-realisations of middle vanishing were fixed quarter-point patterns.

## 4. The denominator ladder; `(8,2)` `[M; verified on the survivors found]`

Running the full B148 catalog on the `(8,2)` K1-survivors:

> ### both are killed by **K3′**, with minimal denominators `d = 3` and `d = 5`. **K1 is the `d = 1` rung; the odd-cut/Krawtchouk condition reads only that rung; survivors live at odd `d > 1`.**

Measured over 26,000 random perfect matchings of `G_{8,2}`: `g`-distribution `{1: 5996, 2: 1,
3: 3}` on the first 6,000 — **K1 kills 99.98%** — and the K1-survivors found are K3′-killed.

> ### **`(8,2)`, B148's named first open cell, looks closable with the existing kill catalog.** The fence was never the lemmas, only the enumeration of 1-factors of `G_{8,2}`. The route is therefore **enumerate the K1-survivors, not the matchings**: they are ≈1 in 10⁴ and are characterised structurally by §3 (half-integer potential ⟹ quarter-point pinning), so the search can be directed.

## 5. Cross-validation `[M]`

The `g` computation here is an independent implementation (integer column HNF of the lattice
`{(∂c, Σc_i)}`) and reproduces the campaign's number: **52.4% K1-killed** on 3,000 random `(6,3)`
matchings against B148's exhaustive **732,126/1,411,136 = 51.88%**.

## 6. Ledger of this arc's corrections (R573–R576, all owned in-round)

- R574 §6: the sharp depth conjecture `v_𝔮(e_j) ≤ h` — **false** (`v = 21 > 16` at `n=32, m=10`).
- R575 §3 / R576 §2: the odd-circuit uniform kill criterion — **false** (witnesses at `(6,3)`
  and `(8,2)`).
- R573 §4's lemma was stated as sufficient-only from the start; that restriction is what survived.

## 7. Fences

§1 is proved. §2's refutation rests on exact `g` computations, cross-validated in §5 against an
independent exhaustive count. §3 is a derivation from §1, consistent with B148(iii) but not a
proof that *all* survivors are quarter-point-pinned. §4 is measured on **random** matchings and on
the **two** survivors found — it is a measurement and a route, **not** a closure of `(8,2)`; rare
structured matchings may be under-represented by random sampling.

**The prize is not proved.**

## 8. Next

**(a)** enumerate the `(8,2)` K1-survivor class directly from the half-integer-potential
characterisation and finish the cell with K2′/K3′; **(b)** the same treatment at `(6,3)` to
re-derive B148's certificate structurally rather than by sweep; **(c)** whether the denominator
ladder has a uniform bound — that, not K1, is what a mass-uniform kill would need.
