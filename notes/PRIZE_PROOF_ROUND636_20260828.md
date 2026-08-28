# PRIZE ROUND 636 — **THE GAP IS CLOSED**: on the co-ball habitat one full parity class of `ℤ/h` lies inside `S`, which forces `f_e·f_o = 0`, hence **`e₂` is a square**, hence `η = e₂+1` has no odd `w`-digits; with `v(f) = 2^t` (R635) this pins the four digits of `Φ(P)` below depth 6 in closed form, and a two-case check gives **`v(Φ(P)) ∈ \{2,4\}` or `≥ 6` for every `P`** — so the pivots below 6 are exactly the `σ₃`-coboundary depths, and R635's "the kill is three digits" is **unconditional**

**2026-08-28. Symbolic round closing the gap left open by R635 §6.** The route is a parity-class
observation that had been sitting in plain sight since R617's census: the co-ball's defect lives in a
*single* parity class, so the other class is complete, so the two parity halves of `S` have
valuations summing past the ring's length and annihilate. Everything follows. Verification:
`experiments/r636_gapclosed.py` — every lemma, including the explicit digit formulas, exact at
`h = 16, 32, 64` over all 1040 habitat members and all 64 residues `P \bmod w^6`.

---

## 1. The parity split `[P]`

`S = ℤ/h ∖ M` with `M = B ∖ P`, `B = β + 2^aℤ`, `P = \{p,p'\}`, `t = v₂(p'−p) ≥ a+1`.

Every element of `B` is congruent mod `2^a` with `a ≥ 1`, so **`B` — hence `M` — lies in a single
parity class.** Write `f = f_e + f_o` for the even/odd halves of the indicator. Then:

- the parity class **not** meeting `M` is complete in `S`; its indicator is
  `x^{q}·Σ_i x^{2i} = x^{q}w^{h−2}`, so that half has `v = h−2`;
- the other half is `x^{q'}w^{h−2} + x^{β}w^{h−2^a} + x^p + x^{p'}` (for `a = 1` just `x^p+x^{p'}`),
  with depths `h−2`, `h−2^a`, `2^t`. Since `t ≥ a+1` and `a ≤ κ−2` give `2^t ≤ h/2 < \min(h−2, h−2^a)`,
  the minimum is **strict**, so by the ultrametric equality that half has `v = 2^t ≥ 4`.

> ### `v(f_e) + v(f_o) = (h−2) + 2^t ≥ h+2 > h`, hence **`f_e·f_o = 0`** in `𝔽₂[w]/w^h`.

## 2. `e₂` is a square `[P]`

In `e₂(S) = Σ_{u<v} x^{u+v}` the **odd**-exponent terms come exactly from pairs of opposite parity,
and each such pair is counted once by `f_e·f_o`. So the odd part of `e₂` *is* `f_e f_o`, which is `0`
by §1. Hence `e₂ ∈ 𝔽₂[2ℤ/h]` — and that subalgebra is precisely the set of squares
(`X² = σ₂(X)` is supported on even exponents, and the dimensions agree). Therefore

> ### `e₂` and `η := e₂ + 1` are **squares**, so their `w`-expansions have only even-degree terms: `η_1 = η_3 = η_5 = 0`.

*(This also proves R634 §6's measured "`v(e₂+1)` is even".)*

## 3. The four digits, in closed form `[P; machine-verified exactly]`

By R635, `v(f) = 2^t`; write `f = w^{2^t}u` with `u` a unit, digits `u_0 = 1, u_1, …`. Then
`f_0 = … = f_3 = 0`, `f_4 = [t=2]` and `f_5 = [t=2]·u_1`. From the unit equation
`e₂ + f² = τ^{2^t}σ₃(u)/u` with `v(f²) = 2^{t+1} ≥ 8` and `v(τ^{2^t}−1) = 2^t ≥ 4`:

`η ≡ (σ₃u+u)/u ≡ u_1(w²+w³)(1+u_1w) ≡ u_1w² + u_1(1+u_1)w³ = u_1w² \pmod{w^4}`,

since `u_1(1+u_1) = 0` in `𝔽₂`. So **`η_2 = u_1`** (and `η_3 = 0`, consistent with §2). With
`w(τ+1) = w²+w³`, `w²(τ²+1) = w⁴+w⁶`, `w³(τ³+1) ≡ w⁴`, and `v(w^j(τ^j+1)) ≥ 6` for `j ≥ 4`, the
three parts of `Φ(P) = (σ₃P+P) + ηP + fP²` give, writing `P = Σ p_jw^j` and `T := [t=2]`:

> ### `d_0 = d_1 = 0`; `d_2 = p_1 + η_2p_0`; `d_3 = p_1(1+η_2)`; `d_4 = p_2+p_3+η_2p_2+η_4p_0+Tp_0`; `d_5 = η_2p_3 + η_4p_1 + T·u_1·p_0`.

*(Every formula verified exactly: 32/32, 176/176, 832/832 members × 64 residues.)*

## 4. The theorem `[P]`

> ### **`v(Φ(P)) ∈ \{2,4\}` or `≥ 6`, for every `P`.**

*Proof.* `d_0 = d_1 = 0` because all three parts of `Φ` have depth `≥ 2` (`σ₃P+P` is a coboundary,
`v(η) ≥ 2`, `v(f) ≥ 4`). For `d_3`: if `η_2 = 1` then `d_3 = 0`; if `η_2 = 0` then `d_2 = p_1`, so
`d_2 = 0` forces `p_1 = 0` and again `d_3 = 0`. So depth 3 is impossible. For `d_5`, assume
`d_2 = d_3 = d_4 = 0`:

- **`u_1 = 0`** (so `η_2 = 0`, `f_5 = 0`): `d_2 = p_1 = 0`, hence `d_5 = η_4p_1 = 0`.
- **`u_1 = 1`** (so `η_2 = 1`): `d_2 = p_1+p_0 = 0` gives `p_1 = p_0`; `d_4 = 0` gives
  `p_3 = (η_4+T)p_0`; then `d_5 = p_3 + η_4p_1 + Tp_0 = (η_4+T)p_0 + η_4p_0 + Tp_0 = 0`.

So depth 5 is impossible. ∎

*(Exhaustive check: over all 64 `P \bmod w^6` for every habitat member at three conductors,
`v(Φ(P))` took only the values 2 and 4 below 6 — 26,624 and 13,312 occurrences at `h = 64`, zero
violations.)*

## 5. What this settles

> ### The pivots of `Φ(V_S)` below depth 6 lie in `\{2,4\}` — **exactly the `σ₃`-coboundary depths** `\{k+\mathrm{lowbit}(k)\} ∩ [0,6)` (R635 §3). R635's gap is closed, and its conclusion is now unconditional:

> ### **THE KILL IS THREE DIGITS of `E/2` — depths 0, 4 and 5** — with depth 5 available precisely because coboundary depths are even and the record's second digit need not be.

Layer 4 on the co-ball habitat is therefore reduced to a closed-form check on three bits, proved
rather than measured, with no conductor, no scale parameter, no regime and no case list beyond the
two values of `u_1`.

## 6. Fences, and two dead ends owned

- `[P]`: §§1–4 in full. §3's digit formulas are derived and then machine-verified *as formulas*
  (not merely their consequences) on 1040 members × 64 residues, zero mismatches.
- **Owned.** The first pass at this argument used two false intermediate claims: that `f \bmod w^6`
  is always a square (it is not — only when the *even* class is the complete one, 144/176 at
  `h = 32`), and that `η_2 = 0` whenever `t = 2` (false, 32/64). The correct route keeps
  `f_5 = T·u_1` explicitly, and that term is exactly what makes the `u_1 = 1` case cancel in §4.
  Both were caught by measurement, not by reasoning.
- Still open, unchanged: **layer 3** — which supports have an even record (R627's realization
  theorem, the co-ball law's `⊆` direction) — and the per-prime side (R630–R632). This round says
  nothing about either.
- The theorem is stated for the co-ball habitat, because §1 uses its shape. Off the habitat digit 0
  already decides, so nothing is lost — but the statement is not a general one about `𝔽₂[w]/w^h`.

**The prize is not proved.**
