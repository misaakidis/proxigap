# THE PRIZE — ROUND 676 (2026-08-29): **THE MECHANISM, SYMBOLICALLY** — the universal operator `Ψ_j = Σ e_{j−l}σ_l`, its contraction property, its flow to the coboundary, and safety as a nonzero class in a `(2κ−1)`-bit space

**Symbolic round — no computations run.** Consolidates the mechanism derivations following R675.
§8 lists the asserts owed. One free cross-check is noted in §1.

---

## 1. THE UNIVERSAL OPERATOR `[P]`

From `e_r(S∖p) = Σ_i e_{r−i}(S)y^{ip}`, summing the leave-one-out columns:

> ### `Ψ_j = Σ_{l=1}^{j} e_{j−l}·σ_l`,  `σ_l(d) = d(y^l)` the `l`-th power (Adams) operation.

At `j = 3`: `Ψ = e₂σ₁ + e₁σ₂ + σ₃ = e₂d + e₁d² + σ₃(d)` (over `𝔽₂`, `σ₂` = Frobenius). **Free
cross-check:** this reproduces the banked `j=5` census row
`e₄y^s + e₃y^{2s} + e₂y^{3s} + e₁y^{4s} + y^{5s}` verbatim — the harnesses were computing this
operator before it had a name.

## 2. THE CONTRACTION THEOREM `[P]`

The extreme terms `σ_j(d)` and `e_{j−1}d` tie in valuation when `e_{j−1}` is a unit, and their
leading coefficients are `1` and `ε(e_{j−1})` — so they **cancel** iff `ε(e_{j−1}) = 1`, i.e.
`C(m, j−1)` odd. At `j = 3` that is `m ≡ 2,3 (4)`; the phase law gives `m ≡ 1,2 (4)`; the banked
mass sieve leaves `m ≡ 2 (4)` — the mass of every census member ever found. Hence on the phase:

> ### `v(Ψ(d)) ≥ v(d) + 1` for all `d` — **Ψ strictly deepens.**

Expanding with `d = w^v u`, `e₂ = 1 + ê`:

> ### `Ψ(d) = w^{v}·[ c(u) + (τ^{v}−1)σ₃(u) + ê·u ] + e₁d²`

so the **gain** is the min of four quantized quantities: the defect depth `v(c(u))`, the ruler
stamp `2^{v₂(v)}`, the carry defect `v(e₂+1)`, and `v(e₁)`. This is R664's precision-window
ledger, now *derived from the operator* rather than assembled per family.

## 3. THE FLOW `[P-shape; per-family P]`

Under folding `e₁ → 0` (crowd balances) and `e₂ → 1` (carry folds to its augmentation), so

> ### `Ψ ⟶ σ₃ + 1 = c`, the ⟨3⟩-coboundary — one fixed point for every family.

## 4. SAFETY IS A NONZERO COHOMOLOGY CLASS `[P]`

`im(σ₃+1)` is the space of **coboundaries** for `Γ = ⟨3⟩`. `R_g` is a **permutation module**
(the action permutes positions), so `R_g = ⊕_O 𝔽₂[O]` and

> ### `R_g / im(σ₃+1) ≅ 𝔽₂^{#orbits}`, the class of an element being its **vector of orbit-sums**; `#orbits = 2log₂g − 1` (`g ≥ 4`; `g = 2` is degenerate with 2 orbits).

> ### **Safety at the root = the carry's class is nonzero.** The whole obstruction is a `(2κ−1)`-bit vector — 39 bits at the prize's conductor, a few bits at the bottom rings where the test actually runs.

**Why the certificate fires only at the bottom `[P]`:** applying an orbit-sum `λ_O` (which is
`σ₃`-invariant) to the node equation gives `λ_O(C) = λ_O(d) + λ_O(e₁d²) + λ_O(e₂d)` — a
*constraint* at a general level, an *obstruction* exactly when `e₁ → 0`, `e₂ → 1`. The pushdown is
not a convenience; it is what turns the constraint into an obstruction.

## 5. THE PHASE AS A FINGERPRINT IDENTITY `[P]`

`σ₃(e₁) = e₁(e₂+e₁²)` says `Λ(e₁) = e₂ + e₁²`, i.e. **`Θ(e₁) = e₂`** with `Θ(f) = σ₃(f)/f + f²`;
and

> `v(D) = min( v(e₁) + v(1+e₂+e₁²), g )`,  `v(1+Λ(e₁)) = min( 2^{v₂(v(e₁))}, v(c(u)) )`

— the ruler stamp against the unit part's defect depth. The ⟨3⟩-invariant stratum is exactly where
the sum reaches `g` and the precision window closes.

## 6. THE MECHANISM IN ONE PARAGRAPH

On the phase the mass law makes `e₂` a unit, so the operator's two leading terms tie and cancel:
routing/sign freedom is a **contraction** — it can only express differences, one level finer than
itself. The debt it must repay (the wrap carry) is set by the coarse data. Collisions are the
configurations that make all four gains large at once — orbit unions carrying a single anchor —
and they exist because the coboundary *can* absorb the first carry: that is the Boolean phase,
`c(f) = f(1+f²+e₂)`. The kill is that the coboundary **cannot** absorb the second: the wrap carry
is not a coboundary, and one odd orbit-sum proves it.

> ### The record's coboundary absorbs the carry once, never twice: digit 0 admits the cohomological solution, digit 1 does not — and the two carries are different animals (the Frobenius carry the builder can shape; the wrap carry it cannot).

## 7. WHAT THIS REORGANIZES

The precision-window ledger, the anchor law's unit-carry anchors, the ruler identity, the root
certificate and the mass sieve are no longer five findings — they are one operator's contraction
constant, fixed point, and obstruction space.

## 8. FENCES — asserts owed

(i) `Ψ_j = Σ e_{j−l}σ_l` against the banked census rows, `j = 3,5,7,9`;
(ii) the contraction `ε(e₂)=1 ⟹ v(Ψd) > v(d)` on random `d`;
(iii) the gain formula's four terms and their minima;
(iv) `#orbits = 2log₂g − 1` and the coinvariant identification (banked at `N = 4..128`, restate);
(v) `λ_O(C) = λ_O(d)+λ_O(e₁d²)+λ_O(e₂d)`;
(vi) `v(D) = min(v(e₁)+v(1+e₂+e₁²), g)` and the ruler/defect split;
(vii) R675's still-open `g = 8` prediction.

**Safety(3) is not proved; the prize is not proved.**
