# Our Hamiltonian: the melting curve is the ground-state degeneracy of a Dirichlet-coupled diluted spin chain

*2026-07-23. Charge (user): "find our Hamiltonian." Following the Sourlas bridge
(`magnetism_and_information.md`), decoding = finding a magnet's ground state — so write down the
specific magnet for OUR problem (worst-case RS list decoding on `μ_n ⊂ F_p^×`, past Johnson). This
is a DERIVATION from our own objects (exact, machine-verified in
`experiments/our_hamiltonian_verify.py`), not an analogy import. The spin language is a faithful
re-encoding of the collision quadratic form; the claim "you could physically build this magnet" is
sequel-grade and fenced in §4. Companions: `magnetism_and_information.md` (the general Sourlas/
Nishimori framework), `natural_crystal_self_averaging_conjecture.md` (why it is a crystal, not a
glass), `incomplete_splitting_delineation.md` (the Frobenius mechanism), `audit_norm_per_rung_
PROMOTED.md` §1 (Λ_max / the norm-rigidity quantization).*

**Tags:** `[DERIV]` exact algebra derivable from our objects · `[VERIFIED]` machine-checked this
session · `[THM]` an established corpus theorem invoked · `[BRIDGE]` exact structural bridge ·
`[ANALOGY]` physics-descriptor rhyme · `[SEQUEL]` build-a-physical-thing claim · `[OPEN]`.

---

## 0. The Hamiltonian, in one box

> **[DERIV, VERIFIED] Our Hamiltonian.** Let `n = 2^k`, `μ_n = ⟨ζ⟩ ⊂ F_p^×` the cyclic 2-power
> domain, `w` the window (excess). A candidate configuration is
> `δ = 1_M − 1_{M'} ∈ {−1, 0, 1}^n` — the signed difference of two agreement sets — a **diluted
> spin-1 chain on the ring `ℤ/n`** (`δ_i = 0` where `M, M'` agree; `δ_i = ±1` on the disagreement
> `M △ M'`). With syndromes `S_j(δ) = Σ_i δ_i ζ^{ij}`, define
> ```
>       H(δ)  :=  Σ_{j=1}^{w} |S_j(δ)|²   =   Σ_{i, i' ∈ ℤ/n}  K(i − i') · δ_i δ_{i'} ,
>       K(m)  =  Σ_{j=1}^{w} ζ^{m j}     (K(0) = w),
> ```
> a **real, nonnegative, circulant (translation-invariant) quadratic energy**. The effective real
> symmetric coupling is `J(m) = 2·Re K(m)` for `m ≠ 0`, on-site `J(0) = w`; explicitly
> ```
>       J(m)  =  2 Σ_{j=1}^{w} cos(2π m j / n)  =  the shifted Dirichlet kernel of width w,
> ```
> **long-range, oscillating, sign-changing** — structurally the RKKY interaction `[ANALOGY]`.
> The **ground states `H(δ) = 0` are exactly the collisions** `S_1 = … = S_w = 0` — i.e. the
> list-decoding degeneracies. So:
>
> - **`Λ_max` = the worst-case ground-state degeneracy** of `H` under the fixed-word constraint.
> - **The melting curve = `Λ_max` as a function of `γ = w/n`.** Past the Johnson radius (small `γ`)
>   the naive fear is exponential ground-state degeneracy; norm rigidity + C1 say it stays
>   polynomial.

Machine check (`experiments/our_hamiltonian_verify.py`, cells `(n,w) ∈ {(16,3),(16,4),(32,3),
(32,5)}`): (A) the two forms of `H` agree to `< 1e-12` on 2000 random configs each `[VERIFIED]`;
(B) `H = 0 ⟺ collision` on 4000/4000 configs each `[VERIFIED]`; (C) `J(m)` printed — on-site `w`,
oscillating and sign-changing off-diagonal `[VERIFIED]`.

---

## 1. Why this is the honest Hamiltonian (not a picked one)

The expansion is forced, not chosen:
```
   |S_j|² = Σ_{i,i'} δ_i δ_{i'} ζ^{(i−i')j}  ⟹  Σ_{j=1}^w |S_j|² = Σ_{i,i'} δ_i δ_{i'} Σ_{j=1}^w ζ^{(i−i')j}.
```
`[DERIV]` Two facts fall straight out and are exactly our physics:

- **Translation invariance ⟺ the cyclic symmetry of `μ_n`.** `K` depends only on `i − i'`, so `H`
  is circulant — a genuine *lattice* Hamiltonian on the ring, diagonalised by the DFT. Its normal
  modes are the characters; the "spectrum" is `{|Σ_{j=1}^w ζ^{jm}|²}_m` — the window's power
  spectrum. `[DERIV]` This is the same DFT/NTT that runs the whole domain (`THE_ROOT`).
- **Ground states = collisions = the list.** `H ≥ 0` (sum of squares) with equality iff every
  windowed syndrome vanishes — the exact list-decoding degeneracy condition. `[DERIV, VERIFIED]`
  The list-decoding "worst case past Johnson" is *literally* a worst-case ground-state degeneracy.

The `δ ∈ {−1,0,1}` alphabet is a **dilute / spin-1** chain, not spin-½: the vacancies are the
sites where the two codewords already agree. `[DERIV]`

---

## 2. Where the disorder lives — and why it is a CRYSTAL, not a glass

This is the load-bearing honesty point, and it is the same fence as
`natural_crystal_self_averaging_conjecture.md`.

- **The couplings are DETERMINISTIC.** `J(m)` is the fixed Dirichlet kernel of the window — no
  randomness in the interactions. A spin *glass* needs quenched-random, frustrated couplings; ours
  are clean and translation-invariant. So `H` is a **crystalline** long-range magnet, not a glass.
  `[DERIV + FENCE]`
- **The quenched disorder is the PRIME `p`, and it enters through quantization, not the couplings.**
  Over `ℂ` (char 0) `H(δ) > 0` for non-collisions; the arithmetic object is the integer norm
  `N(δ) = Res(Φ_n, f_D) = ∏_{c} f(ζ^c)` (the char-0 "action" of the config). A **collision mod `p`**
  is `p | N(δ)`. So the prime acts as a **quantization / modulus scale** that decides which nonzero
  char-0 energies collapse to exact mod-`p` ground states. `[DERIV + THM]`
- **Norm rigidity = "no spurious ground states appear mod `p`".** The rigidity theorem
  (`audit_norm_per_rung_PROMOTED.md` §1, `[THM]`) says: if `log₂ p` exceeds an explicit per-window
  threshold, the only mod-`p` ground states are the char-0 ones (coset-exchange condensate). In
  Hamiltonian language: **large `p` gaps the spectrum so the mod-`p` ground-state manifold =
  the char-0 one** — the melting curve does not spuriously proliferate. The prize box sits at
  `log₂ p ≈` threshold + 81–84 bits `[THM]`.
- **C1 = the ground-state degeneracy self-averages over the arithmetic disorder.** C1 says: over the
  prime ensemble, `Λ_max(p)` (worst-case ground-state degeneracy) equals the annealed value up to a
  sparse classified bounded exceptional family — *no glass phase on the prime axis.* `[CONJECTURE]`
  This is the crisp Hamiltonian restatement of C1.

---

## 3. Two structures the Hamiltonian form makes obvious

- **The fold is real-space RG (block-spin decimation).** The decimation `μ_n → μ_{n/2}`
  (`f ↦ f̄`, the norm map / `G4`) is a **block-spin transformation** of `H`: it halves the ring,
  halves the window `w₁ = ⌊w/2⌋`, and maps `F_{2j'}(δ) = 2 F̄_{j'}(δ̄)` `[THM]`. The **norm-per-rung
  theorem** — each decimation step contributes a full factor `log p` to the rigidity — is exactly the
  **RG recursion for the spectral gap** under this block-spin map. `[BRIDGE to THM]` A magnet whose
  coarse-graining is our fold: the RG flow *is* the FRI/decimation tower.
- **The normal modes are Frobenius orbits.** Diagonalising the circulant `H` groups the `n`
  characters into `p`-cyclotomic cosets of size `f = ord_n(p)` (`incomplete_splitting_delineation.md`).
  At `f = 1` (complete splitting, the prize) every mode is its own orbit — the flat, maximally
  degenerate case where the rank collapses to 1. `[DERIV + THM]` The "hardness of the prize" is the
  **maximal mode degeneracy** of the crystal at `f = 1`.

---

## 4. Fence

- **This IS a derivation, but "a magnet" is still the Sourlas re-encoding.** `H(δ) = Σ|S_j|²` is an
  exact quadratic form over `ℂ`/`F_p`; writing it as spins `δ_i` on a ring with coupling `J(m)` is a
  *faithful* (lossless, verified) re-encoding — legitimately "our Hamiltonian." But the further step
  "therefore build this physical magnet and read `Λ_max` off its ground state" is `[SEQUEL]`, and
  carries the analog-optimizer fence (`magnetism_and_information.md` §Fence): an Ising machine relaxes
  to *a* ground state, it does **not** enumerate the degenerate manifold or certify anything.
  Compute ≠ certify; analog ≠ exact.
- **The disorder is ARITHMETIC (primes), not thermal.** Do not import thermal-glass facts. There is
  no temperature; `p` is a modulus, not a `β`. The "self-averaging" of C1 is over primes, and its
  mechanism is Frobenius rank collapse — **not** the Nishimori gauge or the AT line (those are the
  *average-case* rhymes, fenced in `magnetism_and_information.md`). `[FENCE]`
- **The Hamiltonian REFRAMES the open problem; it does not solve it.** `Λ_max` past Johnson =
  worst-case ground-state degeneracy of this long-range diluted chain = exactly the open C1 / the
  convolution residual (`translate_cluster_hierarchy.md` §5). Writing `H` down does not bound its
  degeneracy. What it buys is a *precise, standard* language (circulant long-range spin energy,
  block-spin RG, mode degeneracy) for stating the conjecture and the theorems around it. `[OPEN]`
- **The RKKY label is a descriptor, not a claim.** `J(m)` is the Dirichlet kernel `[DERIV]`;
  calling it "RKKY-like" flags *oscillating long-range sign-changing*, which RKKY also is — a shape
  rhyme, not the RKKY mechanism (no conduction electrons). `[ANALOGY]`

---

## 5. One-line paper form

> The worst-case list size past the Johnson radius is the **worst-case ground-state degeneracy of a
> circulant, Dirichlet-coupled, diluted spin chain on the cyclic group `μ_n`**; the prime `p` is a
> quantization scale (norm rigidity gaps the spectrum), the fold is its block-spin RG, and C1 is the
> statement that this degeneracy self-averages over the arithmetic disorder — a **crystal, not a
> glass**, because the couplings are deterministic and the ring is unfrustrated. `[DERIV; C1 OPEN]`
