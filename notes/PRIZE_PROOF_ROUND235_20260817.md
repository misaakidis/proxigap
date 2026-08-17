# THE PRIZE — ROUND 235 (analytic): the reflection form — **235-A: `B(w) = A(−w)`**, so the gate reads *"how many split polynomials share values with their own reflection at 16 prescribed pairs"*; the exact **Pell identity `E² − σG² = (σ−y₀²)·∏(σ−y²)`** in clean coordinates; **235-B: the quadratic-residue gate** (planting forces the modulus to be a square at every node — Legendre subset-products, exact symmetric-function counting, and the honest pricing of where the wall relocates); the offered frames priced

**2026-08-17.** Frames on offer: `p`-adic absolute value, extension field, local ring, complex,
torsion subgroup, harmonic analysis, two's complement, Van Hamme supercongruences, Ramanujan
graphs / Bruhat–Tits buildings. Two produced theorems (the involution and the Pell/QR
structure); the rest are priced at the end.

---

## 1. Theorem 235-A (proved) — the reflection form and the Pell identity

Let `A(w) := (w + y₀)·P_K(w)` — the marked configuration polynomial, monic of degree 64, roots
`{−y₀} ∪ K`. Then the second half of the criterion polynomial is **its reflection**:

> ### `(w−y₀)P_K(−w) = −A(−w)`, hence `2wG_K(w²) = A(w) − A(−w)` — **the band residue is the odd part of `A`**, and the gate in seven words: *how many split `A` share values with `A∘(−1)` at 16 prescribed antipodal pairs?* The crystal is exactly the locus `A` even (`A = (σ−y₀²)Q(σ)` — value-sharing everywhere).

Writing `A(w) = E(σ) + w·G(σ)` (`σ = w²`; `E` = even part, monic of degree 32, `G = G_K`),
multiplying `A(w)·A(−w)` two ways gives the **exact Pell/norm identity**:

> ### `E(σ)² − σ·G(σ)² = (σ − y₀²)·∏_{y∈K}(σ − y²) =: M_K(σ)`,

the fold's norm form in its cleanest coordinates (this is R215-0's "automatic identity", now
with the right-hand side identified as the *marked square-configuration polynomial*; R212's
false Pell rigidity was an error about the field extension, not about this identity, which is
unconditional). Two further exact consequences: the equilibrium kernel of R233 satisfies
`S_K = (wD′ − 64D)/D` with `D = −A(−w)` — so the linearized equilibria are the **critical
points of `A(−w)/w^{64}`** (the 64-fold central charge at `w = 0` is the boundary/pole of the
torus: R199-B's boundary-hiding mechanism appearing as the central charge); and
`Ψ(w) := A(w)/A(−w)` satisfies `Ψ(−w) = Ψ(w)^{−1}`, so `Ψ` descends to a degree-64
correspondence from the fold quotient (`σ`-line) to the Joukowski quotient (`z + 1/z`-line)
with the gate as **the fiber over the Chebyshev point 2** — R170's fold/Chebyshev/Newton trio
realized inside the gate itself. ∎

## 2. Theorem 235-B (proved) — the quadratic-residue gate, its exact counting, and its price

**(a) The necessary condition.** Planting (`G(σ_j) = 0`) forces `E(σ_j)² = M_K(σ_j)`:

> ### at every node, the modulus is a square: `χ(M_K(σ_j)) ≠ −1`, i.e. `∏_{y∈K} χ(σ_j − y²) = χ(σ_j − y₀²)` — sixteen **Legendre subset-product equations**, one `±1`-valued condition per node. ∎

**(b) Exact counting, no wall in the count.** For sign constraints the count is a closed-form
symmetric function: with `c_J(y) := ∏_{j∈J} χ(σ_j − y²)`, the number of `±`-free `K` satisfying
the sign system is `2^{−16} Σ_J (±) e_{63}(c_J\text{-weights})`, and `e_{63}` of a `±1`-weight
system is an explicit binomial sum governed by the **imbalance** `m_J = \#\{y : c_J(y) = −1\}`.
The counting step has no character-sum wall; the entire question is whether the sign patterns
are balanced over the 256 torsion points.

**(c) The honest price.** Balance of `Σ_{y∈μ_256} c_J(y)` is an *incomplete character sum over
a 256-element subgroup* — 256 ≪ √p, Weil is vacuous, and this is R185's measured wall in a new
coat. Weil **in `σ`** does bound the number of unbalanced nodes (`Σ_σ |·|^{2k}`-moments are
complete sums), so unbalanced `σ` are provably rare — but the adversary needs only 16 of them.
And even granted balance, the 16 bits (`2^{187} → 2^{171}`) are **dominated by packing**
(`2^{116.2}`) and do not compose with the shadow argument (global sign constraints on `K` do
not shrink a 47-shadow universe). Verdict: **structure, not bits, today** — recorded because
`±1`-valued necessary conditions are the split-prime analogue of the `𝔮`-adic currency, and the
first counting frame in which the *only* unproved input is a balance statement, cleanly
isolated.

## 3. The `p`-adic mirror (Bruhat–Tits frame), what it shows

Lifting to `ℚ_p` (Teichmüller): the torsion cloud is **totally separated** (256 distinct
residue discs — the opposite geometry to the `𝔮`-side's single tree); each pole disc of the
kernel holds one pole with **unit residue equal to the pole itself** (`S_K = Σ w₀/(w − w₀)`),
so no equilibrium point falls into a pole disc, and mod-`p` planting = *reduction coincidences
of char-0 equilibrium points with 16 prescribed residues*. The Bruhat–Tits tree hosts this
faithfully but the reductions carry no forced clustering: the mirror **explains** the
place-separation of R234 (the `𝔮`-tree is where structure lives; the `p`-tree is where the
adversary lives) and yields no new bound.

## 4. The offered frames, priced

| frame | verdict |
|---|---|
| reflection/involution, complex & harmonic | **paid** (235-A: the odd-part form, Chebyshev fiber, critical-point formula) |
| local ring / torsion subgroup / `p`-adic absolute value | **paid** (§3: the mirror; Teichmüller separation; unit residues) |
| quadratic characters (extension-field norm form) | **paid as structure** (235-B; wall relocated to a 256-point balance) |
| Van Hamme / supercongruences | no Dwork/unit-root structure identified: the counts are `≪ p`, so mod-`p^k` congruences carry no extra content here |
| Ramanujan graphs / buildings | the needed spectral gap *is* the priced expander wall (R185/R225); the BT tree serves as geometry (§3), not as a bound |
| two's complement | notation for the exponent involutions (top-bit flip = antipode; flip+1 = negation); adopted, no content |

## 5. Status

```
The wall (mod-p, general nodes):  unchanged at 48 bits — but now carrying three exact
                                  structures on its face: the reflection form (value-sharing),
                                  the Pell identity (E² − σG² = M_K), and the QR gate
                                  (16 sign conditions with closed-form counting).
Everything else:                  as R234 (torsion strata closed; char-0 gcd gate = the
                                  electrostatic count; upstairs unchanged).
```

## Fences

235-A is complete and elementary (three identities, each one line from `A(w) = E + wG`); the
Chebyshev-fiber statement is the equivariance made explicit, no bound claimed. 235-B(a) is
exact; (b)'s closed form is the standard generating-function evaluation, stated at
formula level with the binomial tabulation deferred; (c) is the round's own pricing — the
relocation of the wall to torsion-incomplete character sums is an identification, and the
Weil-in-`σ` rarity of unbalanced nodes is stated at moment-method grade without constants. §3
is geometry, no bound. **No bound moved. The prize is not proved — the wall now has a name in
every coordinate system the campaign owns, and its face carries a Pell equation, a reflection,
and sixteen Legendre signs waiting for one balance theorem nobody can prove at 256 terms.**
