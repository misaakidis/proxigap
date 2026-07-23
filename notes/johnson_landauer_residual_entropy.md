# Johnson, Landauer, and residual entropy: a thermodynamic reading of C1 (and a two-Johnson pun guard)

*2026-07-23, orchestrator. Charge (user): "what do you think about Johnson and Landauer's principle?"
Synthesis tying `our_hamiltonian.md` (Λ_max = ground-state degeneracy), `FRI_TRANSFER.md` §1–2
(log₂Λ_max = min-entropy H_∞ = security bits lost), `natural_crystal_self_averaging_conjecture.md`
(crystal-vs-glass), and Landauer's principle. Grades the connection honestly: one part is a derivation,
one is analogy, and one is a name pun to refuse.*

**Tags:** `[DERIV]` exact from our objects · `[PHYSICS, cited]` · `[ANALOGY]` structural rhyme with
its currency named · `[FENCE]` refusal · `[OPEN]`.

---

## 0. The pun to clear first: there are TWO Johnsons `[FENCE]`

- **Johnson radius** (our "melting curve") = **Selmer M. Johnson**, 1962 — a *combinatorial*
  list-decoding bound `√ρ(1−√ρ)`. No temperature in it.
- **Johnson–Nyquist noise** = **John B. Johnson**, 1928 — *thermal* voltage fluctuations `4kTRΔf`,
  genuinely `kT`-scale, genuinely paired with Landauer in the thermodynamics of measurement.

"Johnson noise is `kT`, Landauer is `kT`, so they meet at our Johnson radius" is a **name pun**:
different people, and the coincidence is not a bridge. The honest connection to Landauer is **not
through thermal noise** — it is through **logical irreversibility**. Keep the noise-Johnson out of the
paper. `[FENCE]`

## 1. The real connection: past Johnson, decoding is logically irreversible `[DERIV + ANALOGY]`

- Below the Johnson radius: decoding is essentially injective (one codeword per ball) — reversible.
- Past it: the map is **many-to-one** (a list of size `Λ_max`). `log₂ Λ_max` is the **residual entropy**
  of that irreversibility — the bits about "which codeword" that cannot be recovered. `[DERIV]`
- This is already our object: `Λ_max = 2^{H_∞}`, the min-entropy of the fibre distribution
  (`FRI_TRANSFER.md §1`), and `log₂ Λ_max` is **subtracted bit-for-bit from the security level**
  (the adversary's residual entropy / bits of freedom). `[DERIV, corpus]`
- **Landauer's principle** (`[PHYSICS, cited: Landauer, IBM J. Res. Dev. 5, 183 (1961)]`): erasing one
  bit of information in a bath at temperature `T` dissipates `≥ kT ln 2`. It prices the entropy of a
  *logically irreversible* operation. **Same structural role as `log₂ Λ_max`; different currency:**
  Landauer in joules-per-bit (`kT ln 2`), ours in **security-bits-per-bit** (one bit of `Λ_max`
  entropy = one bit off `λ`). `[ANALOGY, currency named]`

## 2. The tight part: Λ_max IS a residual ground-state entropy `[DERIV]`

`our_hamiltonian.md`: `Λ_max` is the **ground-state degeneracy** of the circulant Dirichlet-coupled
spin Hamiltonian `H(δ)=Σ_{j≤w}|S_j(δ)|²` (its zero-energy manifold = the list). For any system with `g`
degenerate ground states the residual (`T→0`) entropy is *literally*
```
    S₀ = k_B · ln g   ⟹   S₀ = k_B · ln Λ_max .
```
This is **not analogy** — it is the definition of residual entropy applied to our Hamiltonian's ground
state, the Pauling residual entropy of a frustrated crystal (spin ice: `S₀ = k_B ln(3/2)/2 > 0`,
`[PHYSICS, cited: Pauling 1935; Ramirez et al., Nature 399, 333 (1999)]`). So `log₂ Λ_max` is
simultaneously (i) the coding list-size, (ii) the min-entropy `H_∞`, (iii) the security bits lost, and
(iv) the residual ground-state entropy `S₀/k_B ln2`. One quantity, four readings. `[DERIV]`

## 3. C1 gets a thermodynamic statement `[ANALOGY, sharp]`

The frozen-strip residual entropy is the **condensate** `ln Λ₀`, and `FRI_TRANSFER.md §2` computes it is
**sub-extensive**: `O(1)` bits at constant gap `γ` (3.8–8 near the provable region), diverging only as
`1/γ` toward capacity — never `∝ n`. C1 says it **stays** sub-extensive past the Johnson/melting
boundary. A **glass** would have **extensive** residual entropy (`Λ_max` exponential, `S₀ ∝ n`). Hence:

> **[ANALOGY, sharp] C1 = "the residual ground-state entropy stays sub-extensive past the melting
> boundary" = crystal, not glass.** This is the Nernst/third-law signature (a non-glassy crystal has
> `S₀ = o(n)`; a glass retains extensive `S₀`), and it is exactly the crystal-vs-glass dichotomy of
> `natural_crystal_self_averaging_conjecture.md`, now made quantitative through Landauer: the melting
> curve's worst-case list is the residual entropy, and C1 is the claim that erasing it costs only
> `O(log n)` bits, not `Θ(n)`.

Consistency check with the self-averaging verdict: `self_averaging_gate_after_two_tracks.md` found that
`Λ_max = max_z G(z)` is the arithmetic analogue of the *order parameter* `P(q)` (non-self-averaging in a
glass), and the residual entropy `ln Λ_max` is a function of exactly that extremal object — so the two
framings agree: C1 is a statement about the order parameter / the residual entropy, not the free energy.
`[ANALOGY, aligns]`

## 4. Fences (binding)

- **No literal heat.** The decode is software; no bath, no `kT ln 2` in joules is dissipated. Landauer
  supplies the *structure* (irreversibility ⟹ entropy cost), not a dissipation claim. The currency is
  **soundness bits**, and that is where the corpus already cashes `log₂ Λ_max`. Do not claim the prover
  or verifier dissipates `kT ln 2`. `[FENCE]`
- **Grade split.** `Λ_max = e^{S₀/k_B}` (residual entropy) is `[DERIV]`, tight, because our Hamiltonian
  is a genuine spin system. "Erasing it costs `kT ln 2`" is `[ANALOGY]` unless the spin system is
  physically instantiated (sequel-grade). C1-as-sub-extensive-`S₀` is `[ANALOGY, sharp]` — a faithful
  restatement, not a proof; it does not move `[OPEN = C1]`.
- **Two Johnsons** (§0): the radius (Selmer) is ours; the noise (John B.) is not. `[FENCE]`
- **Distinct from the other Landauer use.** `von_neumann_algebra_map.md` prices per-generator erasure
  (LOAD/STORE erase 1 bit, units erase 0) — Landauer on the *machine's operations*. THIS note prices the
  *list size / residual entropy* — Landauer on the *decode's irreversibility*. Two different applications
  of the same principle; cross-reference, do not conflate. `[FENCE]`

## 5. One-line answer

> The Johnson radius is where decoding turns logically irreversible; `log₂ Λ_max` is the residual
> ground-state entropy of that irreversibility (`= H_∞ =` security bits lost `=` the Hamiltonian's `S₀`);
> Landauer prices erasing entropy, and **C1 is exactly the statement that this residual entropy stays
> sub-extensive past the melting boundary — crystal, not glass.** No literal heat, one currency
> (soundness bits), and *not* the thermal Johnson. `[DERIV + ANALOGY; C1 OPEN]`
