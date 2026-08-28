# PRIZE ROUND 633 — **THE KILL LAYER COLLAPSES TO SIX DIGITS AND RANK TWO**: the digit-1 columns are shifted records `D_s = Σ_{i=1}^{j} x^{is}·e_{j−i}(S)`; truncating at `w^8` (where `𝔽₂[w]/w^8 = 𝔽₂[ℤ/8]` because `x^8 = 1+w^8`) turns the whole `m`-unknown, `h`-equation system into **one `𝔽₂`-LINEAR operator on an 8-dimensional space** — `Φ_j(P) = Σ_i e_{j−i}·σ_i(P)`, which is **the node equation's own operator**, with `π_8(f)` in its kernel by Newton — and the kill becomes **`x̄ mod w^6 ∉ Φ(Λ_S) mod w^6`**: a vector in `𝔽₂^6` avoiding a subspace of dimension `≤ 2`, with no conductor, no scale parameter and no regime. The certifier law of R628/R629 is this statement's *coset shadow*

**2026-08-28. Symbolic round, following the R628–R632 arc.** Everything below is derived; the
verification (`experiments/r633_operator.py`, plus a general-`j` check) confirms each step at
`h = 32, 64` over the full co-ball habitat with zero exceptions. The round's point is that layer 4
never needed a scale parameter: the apparatus of windows, half-ball indices and per-regime value
laws was an artefact of restricting the certificate functionals to **cosets**.

---

## 1. The columns are shifted records `[P]`

The digit-1 system is `Σ_s ε_s·D_s = x̄`, `x̄ := e₃/2 mod 2`, and `D_s` is the column of the point
`s`. Directly from the definition `D_s = x^s·e₂(S∖s)`. Now use the deletion identity — from
`E(S∖s; u) = E(S;u)·(1 + u x^s)^{-1}` and `(1+z)^{-1} = Σ z^i` in char 2:

> ### `e_k(S∖s) = Σ_{i=0}^{k} x^{is}·e_{k−i}(S)`, hence **`D_s = Σ_{i=1}^{j} x^{is}·e_{j−i}(S)`**, at `j = 3`: `D_s = x^s e₂ + x^{2s} f + x^{3s}`.

*(Verified: `j = 3` on the whole habitat, and `j = 3,5,7` on 240 random supports — zero violations.)*

**Corollary `[P]`.** Summing over `S`: `Σ_s D_s = f e₂ + σ₂(f)·f + σ₃f = f e₂ + f³ + σ₃f = e₃` by
Newton mod 2. **On a collision the columns sum to zero** — so the all-ones functional, i.e. the
*root* class, is in the system's left kernel because the collision equation says so. R610's
accounting ladder is that sentence.

## 2. Truncation: `𝔽₂[w]/w^8` is the group algebra of `ℤ/8` `[P]`

`x^8 = (1+w)^8 = 1 + w^8`, so **`x` has order 8 in `(𝔽₂[w]/w^8)^×` and `𝔽₂[w]/w^8 = 𝔽₂[ℤ/8]`
canonically.** By Lucas, `x^s = Σ_{k ⊆ s} w^k`, so `x^s mod w^8` depends only on `s mod 8`; the
same for `x^{2s}` and `x^{3s}`. Hence

> ### `D_s mod w^8` depends only on `s mod 8` — the `m ≈ h` columns collapse to **at most 8 vectors**.

*(More generally: mod `w^{2^r}` everything depends only on `s mod 2^r`, for every `j`.)*

## 3. The operator, and it is the node equation's own `[P]`

Write `E := e₂ mod w^8`, `F := f mod w^8`, and for `α ∈ 𝔽₂^{ℤ/8}` put `P = Σ_c α_c x^c`. Then
`Σ_c α_c·(x^c E + x^{2c} F + x^{3c}) = E·P + F·P² + σ₃(P)` (using `Σα_c x^{2c} = P²`, Frobenius).
So with `Λ_S := span_{𝔽₂}\{x^c : c ∈ S \bmod 8\} ⊆ Λ_8 := 𝔽₂[ℤ/8]`:

> ### **`M \bmod w^8 = Φ(Λ_S)`**, where **`Φ(P) := σ₃(P) + E·P + F·P²`** — and `Φ` is **`𝔽₂`-LINEAR**, because squaring is additive in characteristic 2.

`Φ` is not a new object: it is the collision equation `σ₃(f) = f·(e₂ + f²)` read as an operator, at
conductor 8. **Layer 4 is layer 2's equation, reproduced at the bottom of the tower and linearised
by the characteristic.** In general `Φ_j(P) = Σ_{i=1}^{j} e_{j−i}(S)·σ_i(P)`, linear for every `j`
since each `σ_i` is additive.

## 4. The canonical kernel vector `[P]`

Newton mod 2 for odd `j` reads `Σ_{i=1}^{j} e_{j−i}·p_i = j·e_j = e_j`, and `p_i = σ_i(f)`, so

> ### `Φ_j(π_8 f) = e_j \bmod w^8 = 0` on a collision — **the pushed-forward configuration is in the kernel.**

This *is* §1's relation `Σ_s D_s = 0`, pushed forward: `π_8(f) = Σ_s x^{s \bmod 8}`. R629's Lemma 1
(records commute with `π_g`), which was used there to kill the *count* part of the second digit,
reappears here as the reason the *word module* collapses. *(Verified 176/176, 832/832.)*

## 5. The collapse, measured `[measured, zero exceptions]`

| | `h = 32` | `h = 64` |
|---|---|---|
| `dim im(Φ \bmod w^6)` over all of `Λ_8` | **2, always** | **2, always** |
| `dim Φ(Λ_S) \bmod w^6` | 1 (`a=1`), 2 (`a≥2`) | 1 (`a=1`), 2 (`a≥2`) |
| escape level `g_0 = min\{g : x̄ ∉ M + (w^g)\}` | 1 (tight), 5 or 6 (loose) | 1 (tight), 5 or 6 (loose) |
| reduced escape level `=` full escape level | 176/176 | 832/832 |

> ### **THE KILL, IN FINAL FORM.** `x̄ \bmod w^6 ∉ Φ(Λ_S) \bmod w^6` — one vector in `𝔽₂^6` avoiding a subspace of dimension `≤ 2`. **Six digits, rank two; no conductor, no scale, no regime.**

## 6. The root case, symbolically `[P]`

`ε` (augmentation) is a ring map and `ε(σ₃P) = ε(P)`, `ε(P²) = ε(P)`, so
`ε(Φ(P)) = ε(P)·(1 + ε(e₂) + ε(f)) = ε(P)·(1 + C(m,2) + m)`. On the habitat
`m = h − h/2^a + 2 ≡ 2 \pmod 4` (since `v₂(h − h/2^a) = κ−a ≥ 2`), so `C(m,2)` is odd and `m` even:

> ### `Φ ≡ 0 \pmod w` on the whole habitat. Hence the escape level is `1` **iff** `ε(x̄) = 1`, i.e. iff `C(m,3)/2 + W = 1`, i.e. (R629 §7) iff `W = 1`, i.e. iff `t = a+1`.

So R629's `W = [t = a+1]` is the `w¹`-truncation of §3's operator, in three lines.

## 7. What this supersedes and explains

- **The certifier law (R628 §5, R629) is the coset shadow.** The class functionals are exactly
  `x^ρ·w^{h−g}` (verified, zero mismatches at `h = 16,32,64`): the dual tree *is* the `w`-adic
  filtration, by Frobenius duality of the symmetric local algebra `𝔽₂[ℤ/2^κ]`, whose socle is
  `(w^{h−1}) = 𝔽₂·Z` — R628's socle identity, now with a reason. Restricting certificates to cosets
  is precisely what forces the certificate's scale to chase the defect depth `2^t`; drop the
  restriction and the requirement collapses to a constant.
- **R628's unexplained profile `ord_{y=1}(Ẽ₃) − h ∈ \{0,2,4,5\}` is `v(x̄)`** — the valuation of the
  half-record. R628 §8 item 4 is answered.
- **The system's size**: `m ≈ h` unknowns and `h` equations become an `8 → 6` linear map of rank `2`.

## 8. Generalisation

Everything in §§1–4 is `j`-uniform and `p`-uniform. For odd `j`: columns
`D_s = Σ_{i≤j} x^{is} e_{j−i}`, operator `Φ_j(P) = Σ_{i≤j} e_{j−i}·σ_i(P)`, kernel vector
`π_{2^r}(f)`, truncation at any `w^{2^r}`. For a `p`-smooth domain: `𝔽_p[w]/w^{p^r} = 𝔽_p[ℤ/p^r]`
by the same identity `x^{p^r} = 1 + w^{p^r}`, and `σ_3` is replaced by whichever `σ_i` the record
`j` supplies — the "ternary shadow" is not about 3, it is about the Galois generator.

**Handoff item 4 (odd `j = 5, 7`) is therefore reduced to its layer-3 half**: the digit-1 machinery
is already uniform; only the digit-0 classification is `j`-specific.

## 9. Fences

- `[P]`: §1 (both identities), §2, §3 (the operator identity and its linearity), §4, §6, and §7's
  duality statement (`𝟙_{ρ+gℤ} = x^ρ w^{h−g}`, checked with zero mismatches).
- `[measured]`: §5's three rows — `dim im(Φ \bmod w^6) = 2`, the escape levels `\{1,5,6\}`, and the
  agreement of reduced and full escape levels. Two conductors, full habitat, zero exceptions. **The
  constant 6 is measured, not derived**; §2 explains why *some* bounded truncation suffices (the
  columns collapse to `≤ 8` vectors mod `w^8`) but not why 6 is enough.
- Not claimed: that this closes layer 4 as a theorem — it restates it as a bounded, conductor-free
  linear-algebra condition and proves the root case. The loose case still needs `x̄ \bmod w^6` to be
  shown outside a rank-`≤2` subspace, which is now a finite, `j`-uniform computation rather than a
  family of value laws.
- Nothing here touches layer 3, R627's realization theorem, or the per-prime side.

**The prize is not proved.**
