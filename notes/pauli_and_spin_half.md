# Pauli exclusion and half-integer spin: where they genuinely live here, and why neither helps

*2026-07-26. The corpus banks a `[MEASURED]` exclusion — "fermionic twist … `Exc^χ = Exc`",
`spin_statistics_no_fermionic_sector.md`, "`D₃` is a Bose artifact". This locates the physics
precisely and tests the one form that had not been tested: **restricting to distinct triples**,
which is Pauli exclusion literally. Script inline; see the commit.*

---

## 1. The mapping is exact, not analogical

| physics | here |
|---|---|
| **boson** (repetitions allowed) | **multiset** of `μ_n` — the corpus's object |
| **fermion** (Pauli exclusion) | **subset** of `μ_n` — distinct triples |
| bosonic diagonal | `D₃ = 6n³ − 9n² + 4n` |
| **fermionic diagonal** | `36·C(n,3) = 6n(n−1)(n−2) = 6n³ − 18n² + 12n` |
| **spin-½ / double cover** | the **fold** `μ_n → μ_{n/2}`: the fibre `{±√w}` is a spinor — one turn around `μ_{n/2}` flips the sign |
| the spin degrees of freedom | Formula 11's `ε ∈ {±1}⁶` and the `F₂⁶` `Surv` set — the corpus's "sign lifts", unnamed |
| bosonic (symmetric) sum | Formula 6: `Σ_ε e_p(uΣσᵢεᵢxᵢ) = ∏ 2cos(2πuxᵢ/p)` |
| **fermionic (signed) sum** | `Σ_ε (∏εᵢ) e_p(…) = ∏ 2i·sin(2πuxᵢ/p)` — a **sine** product |

> **The structural reason nothing can come of this, in one line:** both diagonals have leading
> coefficient **6**. `D₃^{Bose} = 6n³ − 9n² + 4n` and `D₃^{Fermi} = 6n³ − 18n² + 12n` differ only at
> order `n²`. Conj:SA is a statement about the `n³` coefficient, so **the statistics are invisible
> to it.** `[SHARPENS]` `spin_statistics_no_fermionic_sector.md`'s "`D₃` is a Bose artifact": the
> *subleading* corrections are a Bose artifact; the leading term is statistics-independent.

---

## 2. Pauli exclusion, measured `[MEASURED — the one form not previously tested]`

Restrict both sides to **distinct** triples and recompute against the fermionic diagonal:

| `(n,p)` | `Exc` (Bose) | `Exc` (Pauli) | ratio | collisions distinct×distinct | cross-sector |
|---|---|---|---|---|---|
| (16, 337) | 576 | **0** | **0.00** | 0 | 16 |
| (32, 1217) | 4 608 | 4 608 | 1.000 | 64 | 0 |
| (32, 2113) | 2 304 | 2 304 | 1.000 | 32 | 0 |
| (64, 7937) | 73 728 | 69 120 | 0.938 | 960 | 128 |
| (64, 15809) | 16 128 | 16 128 | 1.000 | 224 | 0 |
| (64, 14657) | 11 520 | 11 520 | 1.000 | 160 | 0 |

> **Pauli exclusion removes only the cross-sector collisions** (a *doubled* multiset colliding with
> a *distinct* one), and those are **0–6 % of the gas at `n ≥ 32`**. The gas lives almost entirely
> in the **fermionic sector already**.
>
> `[FENCE]` The `n = 16` row (`ratio 0.00`) is a small-`n` artifact: two hot primes, sixteen
> collisions, all of them cross-sector. It reverses completely by `n = 32`. **Do not quote it.**

**Verdict.** Pauli exclusion does not kill the gas — it deletes a sub-leading sector. This
*confirms and sharpens* the banked "no fermionic sector" exclusion rather than reopening it: the
reason is not that a fermionic sector is absent, but that it is **everything**, so restricting to
it changes nothing at leading order.

---

## 3. What is left untested, and why I expect little

The **signed** (antisymmetrised) moment: replacing Formula 6's cosine product by the sine product
`∏ 2i sin(2πuxᵢ/p)` gives a genuine fermionic analogue, and `Surv`'s `+1⁶`-closure `[THM]` does
**not** kill it (`∏εᵢ` is invariant under the global flip, since `(−1)⁶ = 1`). So it is a real,
uncomputed object.

**But §1's leading-coefficient argument applies to it too**, and §2 shows the sectors do not
separate the gas. Ranked as low-prior; recorded so it is not re-proposed as new.

---

## 4. Status

| item | tag |
|---|---|
| multiset ↔ boson, subset ↔ fermion; the fold is the **spin-½ double cover** and `ε ∈ {±1}⁶` are the spin d.o.f. | **[DERIV]** — exact mapping, not analogy |
| `D₃^{Bose}` and `D₃^{Fermi}` share the leading `6n³`; they differ only at `O(n²)` | **[THM]** — the structural reason statistics cannot matter |
| **Pauli exclusion removes 0–6 % of the gas at `n ≥ 32`** | **[MEASURED]** |
| the gas lives almost entirely in the fermionic (distinct) sector already | **[MEASURED]** |
| sharpens `spin_statistics_no_fermionic_sector.md` — the *subleading* terms are the Bose artifact | **[CORRECTION-adjacent]** |
| the sine-product (signed) moment | **[UNTESTED, low prior]** — recorded so it is not re-proposed |
