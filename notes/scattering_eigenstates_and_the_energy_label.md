# Scattering eigenstates: collisions are resonances, and the energy is a complete orbit label

*2026-07-26. Prompted by "eigenstates of the scattering Hamiltonian". Companions:
`our_hamiltonian.md`, `physics_transfers_with_the_hamiltonian.md`,
`torsion_coset_formulation.md` §3b (Proposition D), `exc_as_a_newton_fibre_count.md`.
Tags: `[THM]` proved · `[MEASURED]` this session · `[NO-BRIDGE]` refused.*

---

## 1. The Hamiltonian is a spectral projector `[THM]`

`our_hamiltonian.md` gives `H(δ) = Σ_{j=1}^{w} |S_j(δ)|²` with `S_j(δ) = Σ_i δ_i ζ^{ij} = α(ζ^j)`,
`α(X) = Σ_i δ_i X^i`. So `H` is *already diagonal in the character basis*:

```text
H  =  P_W ,     W = {1,…,w} ∪ conjugates ,     spec(H) = {0, 1} .
```

Eigenstates are the characters of `ℤ/n`; the spectrum is a projector's, with multiplicities `2w`
and `n − 2w`. Two consequences.

**(a) There are no bound states.** `H(δ) = 0` over `ℂ` is the characteristic-zero condition, and
**Proposition D** proved that set empty (the char-0 condensate is empty). So the objects we count
are not the ground states of `H`.

**(b) Collisions are resonances.** A char-`p` collision is `α(ζ) ≡ α(ζ²) ≡ 0 mod 𝔭` — the
`α_j` are **nonzero** algebraic integers that happen to lie in `𝔭`. In scattering language: not
bound (`E = 0`), but **on shell mod `p`**. This is exactly the norm-divisibility mechanism the
corpus keeps measuring, and it re-derives **Observation B**: `α₂ = α(ζ²)` *is* the fold.

> The scattering framing names the right thing: **`Exc` counts resonances of a projector, not bound
> states of a Hamiltonian.** Prop D is the statement that the bound-state sector is empty.

*(A coincidence worth not over-reading: at `w = 2` the frequency window `{1,2}` happens to equal the
first two levels of the fold tower `{1,2,4,…}`. They diverge at `w = 3`. Not a general principle.)*

---

## 2. The energy is translation-invariant `[THM]`

Translation `δ_i ↦ δ_{i+t}` multiplies `α_j` by `ζ^{jt}`, so each `|α_j|` is unchanged. Hence

```text
E(δ)  :=  |α₁|² + |α₂|²  =  |α(ζ)|² + |α(ζ²)|²
```

is a **well-defined function on translation-orbits of collisions** — i.e. a label on precisely the
objects `T` counts. It is explicitly computable and trivially bounded: `|α_j| ≤ Σ_i|δ_i| ≤ 6`, so
`0 < E ≤ 72`.

(Note `E` is *not* invariant under the scaling part of `Aut`: scaling `i ↦ ci` permutes frequencies
`j ↦ c^{-1}j` and need not preserve the window `{1,2}`.)

---

## 3. `E` is a complete invariant `[MEASURED 11/11, full windows]`

Across **every** window prime with `Exc ≠ 0` at `n = 16` and `n = 32`:

| `n` | `p` | collisions | transl-orbits | distinct `E` | complete | `E` |
|---|---|---|---|---|---|---|
| 16 | 257 | 8 | 1 | 1 | ✓ | 13.877 |
| 16 | 337 | 16 | 1 | 1 | ✓ | 6.140 |
| 32 | 1217 | 64 | **2** | **2** | ✓ | 2.879, 13.087 |
| 32 | 1249 | 32 | 1 | 1 | ✓ | 1.444 |
| 32 | 2017 | 32 | 1 | 1 | ✓ | 4.230 |
| 32 | 2113 | 32 | 1 | 1 | ✓ | 16.245 |
| 32 | 2273 | 32 | 1 | 1 | ✓ | 9.244 |
| 32 | 2593 | 32 | 1 | 1 | ✓ | 9.900 |
| 32 | 2689 | 32 | 1 | 1 | ✓ | 14.329 |
| 32 | 3137 | 32 | 1 | 1 | ✓ | 3.836 |
| 32 | 4001 | 32 | 1 | 1 | ✓ | 14.469 |

Two findings:

1. **`E` separates orbits exactly** — `#distinct E = #orbits` at all 11 primes. So
   **`T = #{values of E}`**, and the orbit count becomes a count of energy levels. This is the
   spectral handle the "attack `T = O(1)` directly" thread lacked.
2. **`T ∈ {1, 2}` throughout** — one orbit at every prime except `p = 1217` (two). Direct evidence
   for `T = O(1)` at the two `n` where the full window is enumerable.

---

## 4. What this does *not* yet give `[OPEN — the gap is explicit]`

`T = #{values of E}` is a **reformulation, not a bound.** The tempting step fails:

- `E ≤ 72` bounds the *range*, but bounded ≠ finitely many — `E` is a real algebraic number, and
  reals are dense.
- `E = α₁ᾱ₁ + α₂ᾱ₂` *is* an algebraic integer in the real subfield `ℤ[ζ_n]^+`, with every conjugate
  bounded by 72. Such elements do form a finite set — but of size `≈ 72^{φ(n)/2}`, **exponential in
  `n`**. No `O(1)` follows.
- The measured values `1.44 … 16.24` show **no visible quantisation**, so there is no cheap
  discreteness to exploit either.

> **What would close it:** a *separation* lower bound — that two distinct occurring `E` values differ
> by at least `c > 0` independent of `n` — or a discreteness statement placing `E` in a lattice of
> bounded covolume. Neither is in hand.

---

## 5. Scorecard

| scattering notion | verdict |
|---|---|
| eigenbasis diagonalises `H` | **exact** — `H = P_W`, eigenstates are the characters, `spec = {0,1}` |
| bound states | **empty**, and that *is* Proposition D |
| resonance (on shell but not bound) | **exact and clarifying** — a collision is `α_j ∈ 𝔭` with `α_j ≠ 0`; re-derives Observation B |
| energy as a state label | **useful and new** — `E` is translation-invariant and measured a *complete* orbit invariant (11/11), giving `T = #{E values}` |
| S-matrix, phase shifts, Levinson's theorem | `[NO-BRIDGE]` — these need a continuum spectrum and an asymptotic scattering region. `spec(H) = {0,1}` is finite and there is no asymptotic region on `ℤ/n`. A Levinson-style index formula for `T` would be attractive but there is no winding to compute. |
| resonance *width* / lifetime | `[NO-BRIDGE]` — widths come from coupling to a continuum; ours is absent |

---

## 6. Next

1. Re-run §3 at `n = 64` — does `E` stay complete, and does `T` stay `≤ 2`? (This is the same `n=64`
   run that `exc_as_a_newton_fibre_count.md` §6 needs, so one enumeration serves both.)
2. Measure the **separation** `min |E − E′|` over distinct occurring values as `n` grows. If it is
   bounded below, §4's gap has an empirical target; if it shrinks like `n^{-c}`, the route caps out.
3. Check whether `E` remains complete under the *full* `Aut` (scaling included) — `E` is not
   scaling-invariant, so the natural object is the orbit of the multiset `{|α_j|²}_{j}` rather than
   the window sum.
