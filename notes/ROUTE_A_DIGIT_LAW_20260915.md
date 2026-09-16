# Route A: §89's cancellation rule, generalised, computes the middle layer exactly

*2026-09-15, on `main`. Harness `experiments/ns1003ed_digitlaw.py` (`PASS C1–C6`, 0.6 s). This is
the move that the bipartition obstruction left as the only one (`NEGATIVE_LEDGER_20260916.md` N5),
and it works.*

The bipartition obstruction (`NEGATIVE_LEDGER_20260916.md` N5) closed a class of attempts: at the self-dual layer **every** bipartition of the class set
carries the same complementation involution, so the minimiser count among the *terms* `τ_u` is always
even and `M.parity_dichotomy` returns only `v > min`. The remaining move was §89's cancellation rule
— go to the **next digit**. Taken here, it gives the middle layer exactly.

## 1. The rule, generalised from `ℤ[ζ_8]` to `ℤ[ζ_{2h}]` `[P]`

§89(a) states the rule where `v(2) = 4`. The same proof runs wherever the residue field is `𝔽_2`.
Every `x ≠ 0` in `ℤ[ζ_{2h}]` has a `π`-adic expansion `x = Σ_k d_k(x)π^k` with **digits in `\{0,1\}`**.
For `a_1,…,a_m` put

> `c_k := \#\{t : d_k(a_t) = 1\}` — a **non-negative integer**, not a bit.

Then `Σ_t a_t = Σ_k c_kπ^k`, and since `v(c_kπ^k) = k + h·v₂(c_k)`:

> **(E89)** `v(Σ_t a_t) = min_k\,(k + h·v₂(c_k))` when that minimum has odd multiplicity.

That is the **same shape as `M.binomial_form`, with digit counts in place of binomial moments**. And
inside any window of `h` consecutive positions the candidates `k + h·v₂(c_k)` are pairwise distinct —
they are distinct mod `h` — so **within a window there is no tie at all**:

> `v = min\{k ∈ [v_{\min},\ v_{\min}+h) : c_k \text{ odd}\}` whenever such a `k` exists.

§89's *"carries enter only at position `v_min + 4`"* is exactly this window closing at `v_min + h`.
Verified on 180 random sums, all decided in-window, no tie (C1).

## 2. Why this escapes `ns1003ec`'s obstruction `[P]`+`[M]`

The obstruction is that conjugation pairs the terms, so the count of *minimal terms* is even.
**Conjugation does not preserve `π`-adic digits.** `conj(π) = ζ^{h−1}π`, so

`conj(Σ_k d_kπ^k) = Σ_k d_k·ζ^{(h−1)k}·π^k`,

and the unit factors `ζ^{(h−1)k}` perturb every digit after the leading one (`v(ζ^s − 1) = 2^{v₂(s)} ≥ 1`).
So the pairing survives exactly at `k = v_min` — where `c_{v_min} = N` is indeed even, measured in
all 15 cells — and **breaks further out**.

> **Measured: the minimum of `k + h·v₂(c_k)` has multiplicity `1` in every cell tested.**

In digit coordinates the minimiser is **unique**. The complementation obstruction is a fact about
*term* coordinates, not about the problem.

## 3. The law is exact, including past the carry-free window

| `h` | `a` | section | `v_min` | `N` even | gap `= v − v_min` | gap `< h` | `min_k` form | exact |
|---|---|---|---|---|---|---|---|---|
| 16 | 2 | ground | 14 | yes | 6 | yes | 20 (×1) | ✔ |
| 16 | 3 | ground | 14 | yes | 10 | yes | 24 (×1) | ✔ |
| 32 | 3 | ground | 30 | yes | 20 | yes | 50 (×1) | ✔ |
| 32 | 4 | ground | 30 | yes | **34** | **no** | 64 (×1) | ✔ |
| 64 | 3 | ground | 62 | yes | 36 | yes | 98 (×1) | ✔ |
| 64 | 5 | ground | 62 | yes | **92** | **no** | 154 (×1) | ✔ |

15 cells, `h = 16, 32, 64`, ground and random sections: **law exact in 15, minimiser unique in 15**,
and the two cells whose gap exceeds `h` — where carries are live and the simple window form does not
apply — are still computed exactly by the `min_k(k + h·v₂(c_k))` form.

## 4. What it does to (D)

`(D)` is `v(e_j(T)) ≤ v(τ_{j'})`; write `t' := v(τ_{j'})`. Since `τ_{j'}` is one of the terms,
`d_{t'}(τ_{j'}) = 1`, so `c_{t'} ≥ 1`. By (E89), if some `k ≤ t'` has `c_k` **odd** then
`min_k(k + h·v₂(c_k)) ≤ k ≤ t'` and `(D)` holds. Contrapositive:

> **`(D)` fails `⟹` `c_k` is EVEN for every `k ≤ t'`.**

So `(D)` is now a **parity statement about digit counts on a bounded range of digits**, with no
reference to the terms' own valuations. Measured: the criterion holds in all 15 cells (C4).

The bookkeeping is exact. Splitting off the involution's fixed term,

> **`c_k ≡ d_k(τ_{j'}) + δ_k (mod 2)`,  `δ_k := \#\{\text{pairs disagreeing at }k\} \bmod 2`,**

verified position by position for every `k ≤ t'` (C5). So `(D)` fails only if the pairs **mimic the
fixed term's digits at every position up to `t'`** — `δ_k = d_k(τ_{j'})` for all `k ≤ t'`. That is a
much more rigid demand than anything (D) required before, and it is the shape a proof should now
attack.

## 5. Where route A stands after this

- **Recovered:** the exact law at the middle layer. `ns1003dk` banked (D) with *"no mechanism"*;
  `ns1003dz` supplied the parity half; `ns1003ec` showed no bipartition helps; this file supplies
  the engine that does. `v(e_j)` at the self-dual layer is computed exactly by the digit calculus.
- **Still open:** `(D)` itself. It is now *"some `c_k` with `k ≤ t'` is odd"*, equivalently
  *"`δ_k ≠ d_k(τ_{j'})` for some `k ≤ t'`"* — a statement about `≤ t'` digit positions, measured on
  15 cells and **not proved**.
- **The natural next target:** the digit law for a conjugate pair, i.e. a formula for `δ_k`. §89(a)
  gives it to second order (`P + M` parity) in `ℤ[ζ_8]`; the general second-order term is what would
  turn §4's criterion into a theorem.

## Fence

§1 is §89(a)'s proof with `4 → h`, given above and verified on 180 sums (C1). §2's mechanism
(`conj(π) = ζ^{h−1}π` perturbs digits past the leading one) is argued; its consequence — the
minimiser is unique — is **measured on 15 cells, not proved**. §3's exactness is measured on those
same 15 cells at `h ≤ 64`; nothing here shows it for all `h`, and the sample is small. §4's
implication and the `c_k ≡ d_k(τ_{j'}) + δ_k` identity are proofs, checked. `M.parity_dichotomy`,
`M.binomial_form` and §89(a) are cited from the repository at `PROVED` and used, not re-derived.
Nothing here proves `(D)`, `(K1)`, `(K2)` or `(2D)`; nothing touches `δ*`; nothing is banked in
`corpus/`.

**The prize is not proved.**
