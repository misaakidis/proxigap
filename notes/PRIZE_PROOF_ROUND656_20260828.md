# THE PRIZE — ROUND 656 (2026-08-28): **THE AUGMENTATION CERTIFICATE** — an unconditional, all-conductor kill theorem for rung 3, proved in four lines from the defect identity; it kills 4/4, 32/40, 512/656 at `h = 8/16/32`, and the residue it leaves lies entirely inside the Gaussian stratum

**Script:** `experiments/r656_epscert.py` (assert-driven, 5 s; every hypothesis of the theorem is
checked on every Boolean survivor at three conductors). Builds directly on R655 §3's closed-form
mod-4 kill.

---

## 1. THE THEOREM `[P]`

Let `h = 2^κ ≥ 8`, `S ⊆ ℤ/h` with `|S| ≥ 3`, and suppose `e₃(S) = 0` in
`R_h = 𝔽₂[x]/(x^h−1) = 𝔽₂[w]/(w^h)` — i.e. `S` is in the Boolean phase. Write `n = |S|`,
`e_i = e_i(S)`, `ε = ` the augmentation (`= digit₀`), and let
`Ψ(d) = σ₃(d) + e₁d² + e₂d` be R655 §3's mod-4 kill operator on `V_S = span_{𝔽₂}\{x^s : s ∈ S\}`.

> ### **(i)** `e₂ + e₁²` is a **unit** of `R_h`.  **(ii)** `n ≡ 1` or `2 (mod 4)`.  **(iii)** `ε` annihilates the **entire** row space `Ψ(V_S)`.  **(iv)** Hence if `ε(F) = 1`, where `F = (e₃(S)_ℤ/2) mod 2` — equivalently **`v_𝔮(e₃(S)) = h` exactly** — then no sign vector achieves `e₃(U) ≡ 0 (mod 4)`, so **`e₃(U) ≠ 0` for every ternary configuration supported on `S`.**

**Proof.** *(i)* Mod 2 the merge determinant is the defect (R654 §2):
`Λ := e₁e₂ + e₃ = e₁³ + σ₃(e₁)`. With `e₃ = 0` this reads

> `e₁·(e₂ + e₁²) = σ₃(e₁)`.

`S ≠ ∅` gives `e₁ = Σ_{s∈S}x^s ≠ 0` (distinct monomials are `𝔽₂`-independent — R421's termination
lemma). `σ₃` is a ring automorphism of `R_h` (`3` invertible mod `h`) sending `w = 1+x` to
`w·(1+x+x²)` with `1+x+x²` a unit, so it preserves `v`; hence `σ₃(e₁) ≠ 0`, so `e₂+e₁² ≠ 0`, and
`R_h` being a **chain ring**, valuations add:
`v(e₁) + v(e₂+e₁²) = v(σ₃e₁) = v(e₁)`, so `v(e₂+e₁²) = 0`. ∎
*(ii)* `ε(e₂+e₁²) = C(n,2) + n² ≡ C(n,2)+n (mod 2)`, which equals `1` exactly for `n ≡ 1, 2 (mod 4)`. ∎
*(iii)* `Ψ(x^s) = e₂x^s + e₁x^{2s} + x^{3s}` and `ε` is a ring hom with `ε(x^j) = 1`, so
`ε(Ψ(x^s)) = ε(e₂) + ε(e₁) + 1 = C(n,2) + n + 1 = 0` by *(i)*. `Ψ` is additive, so `ε(Ψ(V_S)) = 0`. ∎
*(iv)* `F ∉ ker ε ⊇ Ψ(V_S)`. ∎

Nothing in the proof depends on `h`: **the certificate is uniform in the conductor.** It is,
as far as this arc's ledger shows, the campaign's first unconditional kill statement at rung 3
that is not a per-conductor certificate.

## 2. WHAT IT KILLS `[M, exhaustive at three conductors]`

| `h` | Boolean survivors | (i)(ii)(iii) hold | killed by `ε` | residue |
|---|---|---|---|---|
| 8 | 4 | all | **4** | 0 |
| 16 | 40 | all | **32** | 8 |
| 32 | 656 | all | **512** | 144 |

`|S| ≡ 2 (mod 4)` for every survivor at all three conductors — the theorem allows `1 (mod 4)` too,
and that case is simply not populated here.

## 3. THE RESIDUE `[M]`

> ### Every residue member has an **antipodally closed child**: a child support `B ⊆ ℤ/m` (`m = h/2`) with `B + m/2 = B`. **Zero exceptions** at `h = 16` (8/8) and `h = 32` (144/144). The converse is **false** — 32 of the `ε`-killed at `h = 16` and 224 at `h = 32` also have one — so this is a necessary condition, not a characterisation.

Translation by `h/2` on `ℤ/h` is multiplication by `x^{h/2} = ζ₄ = i` in `ℤ[ζ_{2h}]`, so an
antipodally closed part is an **`i`-invariant** part and contributes a factor `(1+i)`, of
`𝔮`-valuation `h/2` — exactly the extra depth that pushes `v(F)` off zero. The residue is therefore
the **Gaussian stratum**, and this arc's two rigidity islands (R651: the prize corner and the
Gaussian corner `8×ℤ[i]`) reappear here as the two cases of one kill.

**Why no digit functional finishes the job.** `ε = digit₀` and, more generally,
`digit_j(g) = τ(w^{h−1−j}g)` with `τ` the socle functional — these are all the "monomial"
functionals. On the residue, `min_s v(Ψ(x^s)) = 2` while `v(F) ≥ 2` as well, so every `digit_j`
either fails to annihilate the rows (`j ≥ 2`) or also vanishes on `F` (`j ≤ 1`). **The residue is
not a `w`-adic phenomenon; it needs the `(1+i)`-adic argument.** Measured `v(F)` on the residue:
`{1: 64, 2: 32, 4: 20, 5: 20, 10: 8}` at `h = 32`.

## 4. SAFETY(3), WHERE IT NOW STANDS

Safety at rung 3 = (Boolean phase) ∧ (mod-4 kill), and R655 §3 put the second half in closed form
as one additive operator. This round proves the kill outright on the complement of the Gaussian
stratum, at **every** conductor. What remains is exactly one statement:

> ### **THE RESIDUE PROBLEM.** For a Boolean survivor `S` with an `i`-invariant part and `v_𝔮(e₃(S)) > h`, show `F ∉ Ψ(V_S)`.

Verified true at `h = 8, 16, 32` (R655 §3: 4/4, 40/40, 656/656 killed overall). Two routes, in order:

1. **The `(1+i)`-adic certificate.** Work in `ℤ[i] ⊆ ℤ[ζ_{2h}]`; the `i`-invariant part carries a
   factor `(1+i)` and `σ₃` acts on `ℚ(i)` as complex conjugation, so the Galois trace to `ℤ[i]` is
   the natural non-monomial functional to test against `Ψ`.
2. **Import the Gaussian island.** R651/R652 proved rigidity at the Gaussian corner and reduced it
   to a finite check (`n ≤ 36`, parities killed). If the residue maps into that model, the two
   halves compose into safety(3) at every conductor.

**The prize is not proved.** Proved this round: the augmentation certificate, uniform in the
conductor, with `78%` / `80%` coverage measured at `h = 16` / `32` and the residue named exactly.
