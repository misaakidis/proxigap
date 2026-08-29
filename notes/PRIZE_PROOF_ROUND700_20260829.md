# THE PRIZE — ROUND 700 (2026-08-29): **ONE EQUATION, TWO MODULI** — §1 verified, §§3–4 REFUTED

> ### CORRECTION (R701, verified). §1 is **exact** (6432 exhaustive at `h=8`, plus random `h=16,32`).
> But §3's criterion is **vacuous**: `f·(N(H)−1) ≡ 0 (mod 4)` on **all 256** (support, sign-word)
> pairs at `h=8`, while `e₃ ≢ 0 (mod 4)` on all of them — the norm never detects the kill. Hilbert 90's
> converse fails and the obstruction lives in `H¹`, which the norm discards. §4's claim that the
> additive apparatus was "an artifact" is therefore **wrong** — that apparatus is what distinguishes
> the digits. — the kill is the phase mod 4, and safety is "the norm is 1 to first order but not to second"

**Symbolic round — no computations run.** Completes R697's norm form by carrying it to the second
Witt digit.

---

## 1. THE KILL IS THE PHASE, MOD 4 `[P]`

Newton gives `6e₃ = p₁³ − 3p₁p₂ + 2p₃`; substituting `p₂ = p₁² − 2e₂` yields the **integral**
identity `3e₃ = 3e₁e₂ − e₁³ + σ₃(e₁)` (banked as R660's carry identity). Since **`3·3 ≡ 1 (mod 4)`**,
multiplying by 3:

> ### `e₃ ≡ e₁e₂ + e₁³ − σ₃(e₁) \pmod 4`, hence `e₃(U) ≡ 0 \pmod 4 ⟺ σ₃(f) ≡ f·(e₂+f²) \pmod 4`.

So the two-digit architecture is **one equation at two moduli**:

> ### `σ₃(f) = f·H`, `H = e₂ + f²` — **mod 2 it is the phase; mod 4 it is the kill.**

No new object is introduced by the second digit; the same equation is simply asked with more
precision. (The corresponding statement for record `j` follows from the same Newton substitution
whenever `j` is invertible mod 4, i.e. for every odd `j`.)

## 2. HILBERT 90 AT BOTH LEVELS `[P]`

`(ℤ/4)[x]/(x^h+1)` is **local** (its mod-2 reduction is `𝔽₂[w]/(w^h)`), so `H` — a unit mod 2 — is a
unit mod 4. Iterating `σ₃^k(f) = f·∏_{i<k}σ₃^i(H)` with `σ₃^N = id` gives `f·(N(H) − 1) = 0`:

> ### **phase ⟺ `N(H) ≡ 1` in `Ann_2(f)`;  kill ⟺ `N(H) ≢ 1` in `Ann_4(f)`.**

## 3. THE CERTIFICATE IS THE NORM'S CARRY `[P]`

The phase gives `N(H) ≡ 1 (mod 2)`, so write `N(H) = 1 + 2Δ` over `ℤ/4`. Then

> ### **safety(3) ⟺ `Δ ∉ Ann(f)` — the norm of `H` is 1 to first order but not to second.**

`Δ` is the **carry of the norm**: a single mod-2 object, computed from one product of `N` conjugates.
This is family-free and conductor-free, and it is the natural completion of R697 (whose first-order
content was `Tr(G) ≡ 0`, the norm's leading term).

## 4. WHY THIS IS THE RIGHT SHAPE `[P]`

Every previous formulation of the kill introduced machinery the phase did not need — `Ψ`, its
kernel, the rank test, the orbit-sum classes (whose criterion is provably partial, R694/R699). §1
says none of that is intrinsic: **the kill is the phase's own equation at one more digit**, and the
apparatus was an artifact of writing the second digit additively instead of multiplicatively.

## 5. WHAT TO DO WITH IT `[C]`

- Expand `Δ` in the conjugates: with `H = 1 + G`, `N(H) = Σ_k e_k(σ^•G)` over `ℤ/4`, so `Δ` is the
  mod-2 reduction of `[Tr(G) + e₂(σ^•G) + …]/2` — the trace's carry plus the second elementary
  symmetric function of the conjugates (R698 §4).
- The obstruction group at the second digit is `H¹(⟨3⟩, (1+𝔪)^×)` over `ℤ/4`, a filtered abelian
  group whose graded pieces are the `𝔽₂[ℤ/h]` of R698 §2 — so the Shapiro computation extends.

## 6. STATUS

`[P]` §§1–4; `[C]` §5. Asserts owed **first**: `e₃ ≡ e₁e₂+e₁³−σ₃(e₁) (mod 4)` on the censuses — one
line, and it validates the whole round; then `N(H) ≡ 1 (mod 2)` and `Δ` against the banked kill.

**Safety(3) is not proved; the prize is not proved.**
