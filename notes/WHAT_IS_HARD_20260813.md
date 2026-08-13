# WHAT IS CAUSING THE PROBLEM — the one cause, why it quantizes, and the reframings that bypass it
**2026-08-13.** A step-back round answering four questions directly: what is the obstruction,
why is the excess quantized, does any reframing (tube → torsion → tower → …) dissolve or route
around it, and what hidden structure the diagonals point to. Two proofs and one exactly-solvable
model, code `experiments/quantization_ballgap_20260813.py`, data
`notes/data_quantization_ballgap.txt` — including one pre-registered guess **refuted by the data**
(the fine 2-power count is field-specific, not universal). HANDOFF untouched per instruction.

---

## 1. The one cause, in a sentence

> **The gap `[1, h]` is an interval of frequencies — a ball in the ordering/archimedean metric —
> and it is transverse to the domain's only symmetry, the 2-adic fold tower.**

Everything else is a consequence. Three faces of the same fact, now all made precise:

**(a) Decoupled equations, entangled feasibility.** Theorem T diagonalizes the `h` moment
conditions across the tower: the frequency `k = odd·2^ℓ` constrains the difference vector `d_ℓ`
*alone*. So the equations separate perfectly by scale — and we understand each scale in
isolation (Theorem S bounds it, char-0 rigidity kills it, Newton/BCH floors it). But the `d_ℓ`
are **not** independent variables: they are coupled by the reconstruction
`v_ℓ(±a) = (v_{ℓ+1}(a²) ± d_ℓ(a))/2` with `|d_ℓ| ≤ v_{ℓ+1}` and a parity constraint. The
conditions factor; the feasible domain does not. That gap — separable constraints over an
inseparable domain — is the whole open problem, and it is why no per-scale theorem finishes.

**(b) Scale-invariant entropy margin.** Count as entropy: `log N = Σ_ℓ H(d_ℓ | v_{ℓ+1})` (chain
rule down the filtration). At level `ℓ` the raw configuration entropy is `≈ m_ℓ = n/2^ℓ` bits;
the conditions remove `≈ h_ℓ·log₂p ≈ (h/2^ℓ)·log₂p` bits. Accidental surplus at a scale needs
`m_ℓ > h_ℓ log₂p`, i.e. `n > h log₂p` — **the level-0 crossing is exactly `r_E`.** Below `r_E`
level 0 is in deficit; and because both `m_ℓ` and `h_ℓ` halve, *the deficit is identical at every
scale* (this is the no-go's scale-invariance, restated as information). So there is no privileged
scale where a surplus lives — the crystal is the unique configuration that pays **zero** entropy
on every scale above the gap depth (all `d_ℓ = 0`), and the question is whether anything else is
entropy-feasible by spreading tiny correlated contributions across a *band* of scales. Correlation
across scales is exactly what the interval-transversality creates and what every per-scale method
(Fourier floor, height scale-invariance, per-level mass gap) is structurally blind to.

**(c) The interval selects the non-degenerate frequencies.** The deepest, most tractable
frequencies are **degenerate**: on `μ_{16}`, `a^8 ∈ {±1}` (order 2), so `p_8(A)=0` is merely
"`A` is balanced across the two `μ_8`-cosets" — pure coset-counting, `C(16,8)` solutions
(measured: 12 869 vs `C(16,8)−1`). A low multiplicative-order frequency collapses the character
to a few values and the condition becomes combinatorial. **The interval `[1,h]` deliberately
avoids these** — it takes `1, 2, …, h`, the frequencies of *highest* multiplicative order
(injective characters), whose conditions are genuinely arithmetic, not combinatorial. This is
why Stepanov (which feeds on *low*-order subgroup structure) reaches only the shallowest triangle
cell and why the interval is the worst possible gap shape. **Transversality = the gap lives on
the high-order frequencies, the tractable structure lives on the low-order ones, and the two sets
barely intersect.**

## 2. Why it quantizes — Burnside, proved

The rotation group `ℤ/n` acts on solutions (`p_k(cA) = c^k p_k(A) = 0` for `c ∈ μ_n`).

> **Theorem Q.** An **asymmetric** solution (`A ≠ −A`) has rotation period exactly `n` — its
> orbit is free, of size `n`. Hence `n | N_asym`, and `n` divides the count at every
> rotation-invariant statistic (e.g. each value of `|S| = |A\(−A)|`).
>
> *Proof.* A period `P = n/2^s` with `s ≥ 1` divides `n/2`, so `A` is invariant under shift by
> `n/2` = multiplication by `w^{n/2} = −1`, i.e. `A = −A` — symmetric. Contrapositive. □

Verified exactly: `n | N_asym` in every cell (`n = 16`: 3600, 208, 480, 192, all `≡ 0 mod 16`;
`n = 32`: 10 496, 128, 341 248, all `≡ 0 mod 32`; orbit sizes all `= n`, giving 328, 4, 10 664
free orbits). **This is the origin of the quantization: solutions come in whole rotation orbits,
periodic orbits are exactly the crystals (period `< n` ⟺ symmetric ⟺ invariant under a `μ_{2^s}`),
so genuine accidentals are aperiodic necklaces counted with the orbit-size factor `n`.** The
crystal/accidental dichotomy *is* the periodic/aperiodic (Lyndon) dichotomy, and Möbius inversion
over `d | n` separates them — the clean combinatorial home of "what is not a crystal."

**Correction (pre-registered guess refuted).** I expected the finer counts (`#free orbits`
itself) to be powers of two. The `n = 16` data says no: 225, 13, 30, 12 free orbits — not
2-powers. The powers-of-two seen last round (`256, 64, 8` orbits at supports `8, 10, 13` for
`p = 786433`) are **per-support and field-specific**, a feature of that prime's dyadic structure
(`ord` relations), not a universal law. The robust, proved fact is divisibility by `n`.

## 3. Does another framing bypass the unknown?

Walking the frames tube → moment map → torsion points → tower, each *relocates* the coupling; the
tower makes it most explicit (the reconstruction inequality). Two reframings genuinely **route
around** it, and both are new:

**(i) The ball-gap model — exactly solvable, and it isolates the cost.** Replace the interval by
a 2-adic **ball** of frequencies `K_s = {nonzero multiples of 2^s}`. By Theorem T these conditions
touch only levels `≥ s` and force `v_s = fold^s(1_A)` **constant**, so `A` is any "equidistributed"
set (same count `c` per `fold^s`-fibre):

> `N(ball K_s) = Σ_{c=0}^{2^s} C(2^s, c)^{n/2^s} − 1`   **[closed form, verified exactly]**

(`n=16`: 257, 1809, 12 869 — exact). Now compare the interval gap with the **same number of
conditions** (data §B): 3, 15, 735. The ball carries a huge, exactly-counted accidental
population (partial-coset equidistributed sets); the interval collapses to near-crystals. **The
gulf between the two columns, at equal condition-count, is the entire remaining difficulty,
exhibited as a number.** The ball factors through the tower because its conditions are a *union of
whole scales*; the interval spreads one condition into every scale. This gives us a *control*:
a gap-shape family interpolating ball → interval, along which the count is exactly solvable at one
end and the prize at the other. **Registered program:** compute `N` along the interpolation
(gap = a 2-adic ball plus a few interval frequencies) and locate where exact solvability breaks —
that break point is a quantitative measure of the transversality, and the first interval frequency
added to a ball is the cleanest possible instance of "one non-degenerate condition on a
factorized background."

**(ii) The necklace/primitive framing — bounded window, clean induction.** Theorem Q turns the
count into aperiodic-necklace counting. Combined with the two-sided confinement — the mass gap
(Theorem S: any asymmetric level has `‖d_ℓ‖² ≥ p^{2h/n}`, so `2^ℓ ≥ p^{2h/n}/j`, asymmetry cannot
be too **shallow**) and deep-scale closure (Theorem D: asymmetry cannot be too **deep**,
`ℓ ≤ ℓ*`) — **asymmetry is confined to a band of scales `[ℓ_min, ℓ*]`**. At `δ_B` the band is
empty (one bit wide); mid-strip it is `≈ 5–10` scales; at `r_E` it is the whole tower. The open
problem is a *bounded-depth* coupling on a band, not an all-scales entanglement — a finite object
per solution, which is what an induction or a transfer operator on the band could reach.

**What does NOT bypass it** (recorded so it is not retried): the circle method (character
`e_p(t·moments)` does not factor over the tree → the Fourier floor); pure height (scale-invariant);
any single-level statement (Theorem S is Landau-sharp per level). Dilation by odd `q` is the void
lever. These are the three walls, now understood as "per-scale methods against a cross-scale
obstruction."

## 4. Hidden structure the diagonals point to

- **The band, and the transfer operator on it.** The real object is a constrained **flow on the
  binary tree** of depth `b`: root flow `|A| = j`, splitting `v_{ℓ+1}(a²) → (v_ℓ(a), v_ℓ(−a))` at
  each node, with the moment conditions as *global* linear constraints per level. It is a
  partition function `N = Tr(∏_ℓ T_ℓ)` of a transfer operator whose state is the running Fourier
  vector (`h_ℓ` coordinates mod `p`). The state space is large *because the constraints are
  global on each level* — but on the confined band `[ℓ_min, ℓ*]` it is finite-depth, and the mass
  gap bounds the per-level state. **This is the sharpest computational target: a bounded-depth
  weighted tree automaton counting the accidentals, exact on the band.**
- **The degeneracy spectrum.** Order the `n−1` frequencies by multiplicative order `ord(a↦a^k) =
  n/gcd(k,n)`. The tower is the sort by `v₂(k)`; the interval gap is the sort by magnitude; the
  two orders are "as different as possible," and the **degeneracy** (few distinct character
  values) lives at low order = deep tower = short interval-tail. A hidden invariant: the accidental
  count should depend on the gap only through its **degeneracy profile** `(#{k ∈ gap : ord(k) =
  2^t})_t`. Ball = concentrated on one `t`; interval = flat. Conjecture: the count is monotone in
  the profile's spread, minimized (crystals only) at the flat/interval end. If true, the interval
  is provably the extreme case and a bound there transfers everywhere.
- **Three metrics, one domain (a genuine trichotomy).** The domain `μ_{2^b}` carries three
  metrics: **2-adic** (the tower/ultrametric, on exponents), **archimedean** (the ordering, on
  frequencies/the gap interval), and **`p`-adic/Hamming** (the field embedding, the mass and the
  norm). The three theorems are one per metric — T is 2-adic (Haar-diagonal), the gap is
  archimedean (interval), S/SV are `p`-adic-and-∞ (mass gap, three-place squeeze). The prize is
  the point where **all three must be satisfied at once**, and each pair is transverse. The
  crystal is the unique point lying in all three "trivial" loci simultaneously. This is the
  problem's true shape: a triple transversality, not a single hard inequality.
- **Energy/entropy duality made exact.** Equipartition (each fold level carries exactly `n` of the
  2-adic pair energy) is the *budget*; the mass gap (each asymmetric level carries `≥ p^{2h/n}` of
  ℓ₂ mass) is the *floor*; the entropy chain rule is the *count*. Budget per shell, floor per
  shell, entropy per shell — three conservation laws along the same filtration. The **graded
  transversality conjecture** (`log N_asym(n/2^ℓ, h_ℓ) ≤ max(0, annealed_ℓ) + O(log n)` per scale)
  is their common refinement; its deep scales are Theorem D, its bottom is the crystal, its
  typical case is fold-balance — the whole open problem in one graded statement.
- **Codes/lattices, and a possible export.** The per-level condition set is a
  **partial-Vandermonde (PASS-type) cyclotomic lattice**; Theorem S is a proven `λ₁² ≥ p^{4|K|/m}`
  lower bound and char-0 rigidity says it has *no* ±1 vectors. The accidental count is that
  lattice's ±1-theta series in a `p`-scaled ball — a **short-vector counting** problem, the crypto
  dual of everything above. Flag both directions: import theta-series tools; export the rigidity
  bound (possibly new for PASS/PV-Knapsack).

## 5. The answer, assembled

**What is causing the problem:** a triple transversality on one domain — the gap interval
(archimedean) versus the fold tower (2-adic) versus the field mass (`p`-adic). Theorem T shows the
first two decouple the *equations* but not the *domain*; scale-invariance shows the entropy margin
is identical on every scale, so no scale carries a proof; the interval selects exactly the
high-order (non-degenerate) frequencies where the tractable low-order structure is absent.

**Why quantized:** Burnside (Theorem Q) — solutions are whole rotation orbits, asymmetric ones
free of size `n`, so `n | N_asym`; crystals are the periodic (Lyndon) orbits and accidentals the
aperiodic necklaces. The finer 2-power counts are field-specific, not universal (corrected).

**What bypasses it:** the ball-gap model is exactly solvable and pins the difficulty to
interval-vs-tower transversality as a measurable gulf; the necklace framing plus two-sided
confinement (mass gap below, Theorem D above) reduces the open problem to a **bounded-depth**
coupling on a band of scales — a finite weighted tree automaton, the concrete next target. The
prize is not yet solved; but the unknown is now localized (a band, not a tower), named (a triple
transversality), and modeled (the ball control).

**Fences.** Theorem Q and the ball closed form are proved above and verified exactly; the band
confinement combines Theorems S and D (both proven). The degeneracy-profile monotonicity and the
graded transversality conjecture are conjectures. The transfer-operator-on-the-band and the
gap-shape interpolation are registered programs, not results. §4's lattice export is a flagged
candidate. The prize remains open. HANDOFF untouched per instruction.
