# FOLD / UNFOLD: THE TOWER AS THE MECHANISM (2026-10-21, session f8)

Discussion note, parametric throughout in `(N, ρ, δ, b, λ)`. No subfamilies, no censuses. Status tags as in the round note:
`[P]` proved (with the section that proves it), `[D]` derived reading, `[C]` conjecture, `[M]` measured. Terms are the
established ones: fold = the squaring map and its polyphase decomposition (FRI folding), Graeffe iteration, Forney erasure,
renormalization group, Frobenius lift. "Horizon" and "singularity" are defined in §1 and used only in that sense.

The claim of the note: the one mechanism is fold and unfold along the 2-adic tower of `μ_N`. Statements at the singularity
are proved by folding down to the horizon; statements at the horizon are read off by unfolding the limit. The count of bad
sets obeys an exact recursion along the tower; its fixed point is the structured law; the prize threshold is the crossing of
that fixed point with the field size.

---

## 0. The parametric skeleton (2026-10-21, latest) `[D]`

Eight mechanisms, each with its one-line reason; `(N, ρ, δ, b, λ)` free, `g = 1 − ρ − δ`, `a = gN`, `t = δN`.

1. **One object** `[P]` (tube reduction): `ε(δ) ≤ poly(N)·max_j #{A ⊂ μ_N : |A| = j, e_1(A) = ⋯ = e_h(A) = 0}`. Lines are gone.
2. **Count law** `[P]`: for fixed `T` the map `(u, w) ↦ (H_uσ_T, H_wσ_T) ∈ F_p^{2a}` is onto, and rank `≤ 1` pairs number `p^{a+1} + p^a − p`,
   so `Pr_line[T bad] = p^{−(a−1)}(1 + O(1/p))` exactly; `E L = C(N, t)·p^{−(a−1)}`.
3. **Pair law** `[P]`: `span_T ∩ span_{T′}` has dimension `max(0, |T ∩ T′| − (t − a))`, so two sets are exactly independent iff they
   overlap in at most `t − a` points; Johnson is `t²/N = t − a`; random lines are Poisson above it.
4. **Fold law** `[P]`: a line that is a function of `x^M` keeps only the rows `j ≡ 0 mod M`, so level `N` with margin `a` is level `N/M`
   with margin `a/M`; `log L / a` is invariant; the random exponent flows as `b − D/2^j`, `D = ab − NH(δ)`.
5. **Alphabet law** `[D]`, lower bound `[P]`: for an isotropy group `H` of the dihedral group, distinct challenges are words over the
   orbit alphabet `A_H` with silent completions, `h_H = |H|^{−1} min_Y log₂ P_H(Y)/Y^{s(ρ)}`, base margin `b_H` where the `H`-fixed row space
   is one-dimensional; `c*(ρ) = max_H 2 b_H h_H(ρ)`, `(5/2)log₂3` at rate ½ from Klein-even `1 + Y + Y²`.
6. **Threshold** `[D]`: `b − λ ≥ c*(ρ)/(2g)`, i.e. `δ* = 1 − ρ − c*(ρ)/(2(b − λ)) + O(log b/b)`, the log term from the `N_h^{−1/2}` of the
   horizon coefficient.
7. **Characteristic zero** `[P]` in parts: isolated zeros are antipodal balances (Lam–Leung), accidents at small primes obey the budget
   `N𝔩 ≤ N_odd(E)` from the product formula, mirror forms have square odd norm, the budget is a monotone function of the fold profile.
8. **Field prime** `[C]` = Conjecture B: torsion points within `1/p` of `X_h` number `2^{o(N)}·C(N, j)·p^{−h}` beyond those on it;
   mechanism: a prime field has no additive subspaces (sum-product at `|μ_N| ≈ p^{0.08}`); must be an incidence proof.

**The one sentence.** The list of a line is the free energy of its isotropy group: every term of `L(u, w)` is a fold (rows killed), an
alphabet (orbit spins), or the random rate, and the two conjectures say there is nothing else, in characteristic zero (A) and at `p` (B).

**Generalization** `[D]`: for any evaluation set and field, `c* = max_H 2 b_H h_H` over window-preserving isotropy subgroups `H` of
`Aut(code) ⋊ ⟨Frobenius⟩` with a one-dimensional fixed row space. A chain of subgroups (`μ_{2^k}` over a prime field) gives a finite
`c*`; the Frobenius of an extension field adds families; a Gaussian-binomial lattice of subspaces (characteristic 2) gives `log L ≍ N` just
past Johnson. The structured exponent is monotone in the automorphism group, which is the structural content of "prime fields are
different".

## 1. The tower, fold, unfold, horizon, singularity

**The tower.** `π : μ_N → μ_{N/2}`, `π(x) = x²`, kernel `{±1}`. Iterated, `μ_N → μ_{N/2} → … → μ_2 → μ_1`. The levels are the
octaves: one octave = one squaring.

**Fold acts on every object of the problem.**
- *Words.* `f(x) = f₀(x²) + x·f₁(x²)`: the polyphase decomposition. `RS[μ_N, k]` folds to two interleaved copies of
  `RS[μ_{N/2}, k/2]`. This is the FRI fold.
- *Locators.* `σ_T(X)·σ_T(−X) = ±σ_{π(T)}(X²)` as multisets: the Graeffe root-squaring step. The gcd `h(X²) = gcd(F(X), F(−X))`
  of the lending theorem (§223) is the fold-invariant part of `F`.
- *Sets.* Every `T ⊂ μ_N` decomposes uniquely as `T = π⁻¹(Ū) ⊔ S`, `Ū ⊂ μ_{N/2}` the folded bulk and `S` the defect, which
  contains no antipodal pair. (§215)
- *Pencils.* A pencil `(u, w)` with margin `a` and a defect `S` fold to the stacked pencil `Π_S = (P_{u,r}, P_{w,r})_{r<2}` at
  level `N/2`: two Hankel blocks, `a` rows in total, words twisted by `σ_S` (the Forney erasure of `S`). (§215, §216)

**Unfold is the inverse direction.**
- A `2^j`-block stacked pencil at level `N/2^j` is the polyphase form of exactly one ordinary pencil at level `N` (interleaving).
  So the class `𝒞(a)` of stacked pencils of total margin `a` is the class of ordinary pencils seen at a lower octave. `[P]`, by
  definition of the polyphase decomposition.
- A set `Ū` at level `N/2` unfolds to the single coset-closed set `π⁻¹(Ū)`, and to the sets `π⁻¹(Ū) ⊔ S` once a defect is
  chosen. The choice of defect is the only freedom in unfolding, and it is what the defect entropy `H(ε)` counts.

**Horizon and singularity.** Fix a pencil of margin `a` at level `N` and fold it; each octave halves `N` and, for a pencil whose
words are functions of `x²`, halves the margin. The fold stops being informative when the margin reaches 2. Call that level the
**horizon** of the pencil:
> `N_h = 2N/a = 2/(1 − ρ − δ)`.

The horizon is a conductor, and it depends on the gap `g = 1 − ρ − δ` only. The **singularity** is `g → 0`, equivalently
`N_h → ∞`, equivalently the pole of the count at capacity. So:
- the singularity is far from the horizon exactly when the gap is small, which is the prize regime;
- at the prize threshold the horizon conductor is `N_h ≈ (b − λ)/H(δ)`, a few hundred points (see §4). The prize at `N ≈ 2^{24}`
  is decided at conductor a few hundred, seen through `a/2 ≈ 2^{14}` unfoldings.

---

## 1½. The one object at three places (2026-10-21, later) `[D]`

**The line can be removed.** By the tube reduction (corpus `M.mca_bounded_by_gapped_set_count`, the AG chain's step 0), the worst case
over all lines is controlled by one line-free count:
> `ε(δ) ≤ poly(N)·max_j N(p; N, j, h)`, `N(p; N, j, h) = #{A ⊂ μ_N : |A| = j, e_1(A) = ⋯ = e_h(A) = 0 over F_p}`.
So the general object is the set of `N`-torsion points of `G_m^j`, modulo permutation, on the single variety
`X_h = {e_1 = ⋯ = e_h = 0}`, read at each place:
- **archimedean / characteristic 0**: torsion points *on* `X_h`. Laurent: torsion cosets (the fold and orbit families, the Landau list)
  plus isolated points; at 2-power `N` isolated points are decided by Lam–Leung antipodal balance, since the relation module of
  2-power roots of unity has no exotic vanishing sums.
- **the prime above 2**: the valuations of the records, exact by Lucas and Kummer through `e_m(T) = Σ_k C(t−k, m−k) e_k(T − 1)`; the
  fold is the Frobenius lift; the ultrametric tree is the only invariant of the orbit monoid.
- **the field prime `p`**: torsion points *near* `X_h`, within `𝔭`-adic distance `1/p`. Qualitatively Tate–Voloch (torsion cannot be
  `p`-adically close to a variety it does not lie on); quantitatively, the count at rate `p^{−h}`, which is Conjecture B.
- **all primes**: the product formula ties the places (budget, square norm), Chebotarev places each prime at its rung, the prime number
  theorem governs the tail.

**Survival rule** (corpus `K.cyclotomic.rank_core_and_k_are_torsion_on_and_near_the_variety`): a statement holds over `F_p` iff its proof
is pure incidence; over `Q` iff it uses the product formula. Every all-primes law in this note is of the second kind and is slack by
`p^{h−1}` at the field prime; B needs the first kind. Its physical mechanism is the one the deployed system itself names
(`L.cghll26_stwo`, Appendix A.5): a prime field has no additive subspaces, so the small multiplicative subgroup `μ_N` cannot be additively
structured, which is the sum-product phenomenon at `|μ_N| ≈ p^{0.08}`, where the known bounds (Bourgain–Glibichuk–Konyagin) save
`7·10^{−4}` bits of the needed hundreds. The amplification lemma does not rescue this: its baseline `r^{−j}(1 − r)^{−N}` is itself
exponentially above `C(N, j)`, so it needs a constant-factor saving `η < 1 − τ`, not a relative one.

## 2. Octaves and orbits: are they a symmetry?

The endomorphisms of `μ_N` are `x ↦ x^m`, `m ∈ Z/N`, the monoid `(Z/N, ·)`. It splits:
- **units** `m` odd: the Galois automorphisms; with the rotations `x ↦ ζx` they form `Aff(Z/N)`, the automorphism group of the
  pair (code, evaluation set). Its orbits on `t`-sets are the **orbits**.
- **non-units** `m = 2^j·m′`: the **octaves** composed with units. They are not invertible: an octave is not a symmetry of a
  level.

**Answer.** Orbits are the symmetry of each level. Octaves are the symmetry of the tower, not of a level: they are the structure
maps of the inverse system `(μ_{2^j})_j`. Two facts make them behave like a symmetry anyway:

1. **They commute with the orbits.** `π(ζx) = ζ²·π(x)` and `π(x^m) = π(x)^m`. So `Aff(Z/N)` acts on the whole tower compatibly,
   and every tower-statement can be made orbit-wise. `[P]`, trivial.
2. **They become invertible in the limit.** On the Tate module `T_2 μ = Z_2(1)` the octave is multiplication by 2, an
   isomorphism after inverting 2. So the octave is a genuine symmetry of the limit object and a symmetry "up to isogeny" at
   every finite level. This is the sense in which the fold is the Frobenius lift of the cyclotomic tower: `ζ ↦ ζ²` is the
   canonical `δ`-ring structure on `Z[ζ_{2^∞}]`, and the mod-fold-plane lane's "fold = Frobenius lift" is this fact.

**The invariant of the full monoid.** The orbit of a set under all of `(Z/N, ·)` is determined by its **fold profile**: how much of
`T` is coset-closed at each octave, equivalently the 2-adic tree of the exponent differences. This is the ultrametric structure
of `μ_N`, and it is the *only* invariant of the pair (code, evaluation set) beyond the orbit itself. Every statement that is
not an orbit-statement is a statement about the fold profile. `[D]`

**The operators.** Fold and unfold act on functions on sets: `π_*π^* = 2` (degree of the cover) and `π^*π_*` = averaging over
the antipodal fibre, with eigenvalues `0` and `2` on the odd and even parts. The "fold doubling" `H_I = K ⊕ K` of the apolar
note is the splitting of `π^*π_*` into these two eigenspaces. So the octaves generate an operator algebra on the counts, and
the constants in the laws below (`κ = 2`) are its eigenvalues. `[D]`

---

## 2½. Radix-2, Pascal and the fold calculus: the same tower at the prime 2 `[D]`

The earlier lanes (fold calculus, radix-2 framework, mod-fold plane, carry layers) are the exact theory of the place above 2. The
dictionary to this note:
- **butterfly = descent.** The polyphase split `f = f₀(x²) + x f₁(x²)` is the Cooley–Tukey radix-2 step; §215's descent is the butterfly
  applied to the key equation. The entropy factorisation `(1 + Y)^N = ((1 + 2Y) + Y²)^{N/2}` is Pascal's triangle folded once.
- **Pascal mod 2 = the fold profile.** `e_m(T) ≡ C(t, m)` modulo `(1 − ζ)`, and `e_m(T) = Σ_k C(t−k, m−k) e_k(T − 1)` gives
  `v(e_m(T)) ≥ min{k : C(t−k, m−k) odd}` (Lucas); Kummer's carries are the rungs. The radix-2 framework's "sheet bits", "sections",
  "crystal", "pin" are this note's sign vectors, antipodal alphabets, antipodally closed stratum and class congruence.
- **alphabets are merged Pascal rows.** The full orbit alphabet of `H` is `(1 + Y)^{|H|}`; silence and the pin merge coefficients:
  `(1+Y)² → 1 + 2Y` (antipode), `(1+Y)⁴ → 1 + Y + Y²` on pairs (Klein-even). Merging costs entropy and buys base margin; `2b_Hh_H` is the
  trade.
- **what the 2-adic calculus cannot do.** Its statements are valuations, i.e. product-formula statements at one place; the window
  condition does not descend the fold over `F_p` (the Graeffe cross term `2γX^l` survives in odd characteristic) and `F_p[Z/N]` is
  semisimple, so turns, Lucas layers and digits have no analogue at the field prime. This is the survival rule again: the 2-adic lane
  proves the place-2 and characteristic-0 halves and is silent on B, exactly as this note's archimedean half is.
- **pairs are 2-adic, triples are not `[P]`.** `Res(σ_T, σ_{T′}) = Π(x − y)` over roots of unity has 2-power norm, so the gcd structure
  of two locators, hence the pair law and the Johnson radius, is identical over `Q` and over every odd `F_p`; a `k`-configuration of
  locators with `k ≥ 3` has Sylvester-type minors of general norm, and mod-`p` rank drops begin there.

## 2¾. Every limit continued `[D]`+`[C]`

Where the framing stops, the next structure in the same direction:

1. **Pairs → k-configurations: Gabriel's ladder.** The `k` locator spans `V_i = σ_{T_i}·F[X]_{<a}` are `k` subspaces of `W = F[X]_{<t+a}`,
   a representation of the star quiver with `k` arms. `k = 2`: the only invariant is `dim V_1 ∩ V_2 = (|T_1 ∩ T_2| − (t − a))⁺`, discrete and
   field-free since resultants of locators are 2-units. `k = 3`: finite type (`D_4`), discrete isomorphism types, a mod-`p` rank drop is a
   type change at a prime dividing one determinant, so averaged over primes it is controlled up to a polynomial factor by heights.
   `k = 4`: tame (`D̃_4`), the first continuous modulus, a cross-ratio `λ ∈ F_p`, with exceptional orbits at `λ = −1` (harmonic, 2-torsion)
   and `λ = −ω` (equianharmonic, 3-torsion). This is the first place where the odd torsion of `F_p^×` can act, invisible in `Q(ζ_{2^K})`,
   which has no `ω`. `k ≥ 5`: wild. Conjecture B lives in the wild regime, which is the structural reason it is hard. "Triples mod 3" is
   right one step later: 3-torsion enters at quadruples.
2. **The 2-tower → `q`-towers.** For a `μ_q`-symmetric line the surviving rows are `j ≡ 0 mod q`, base margin `q`, and the orbit alphabet
   is the proper subsets of a `q`-orbit modulo silence, `2^q − 1` symbols at the uniform point: `c ≈ 2·log₂(2^q − 1)`, i.e. `3.17` for
   `q = 2` (the antipode) and `5.6` for `q = 3`, `9.9` for `q = 5`. **The structured exponent grows with the largest prime factor of `N`**:
   2-smooth domains are the safest smooth domains. `[C]`, needs the `q`-term extremal line (the three-term analogue of the two-term line).
   **`[X]` as stated (G4, 2026-10-21):** at `N = 24` the 7-symbol alphabet per 3-orbit is realised on the line `s_u = e(2) + βe(K−2)`, but
   margin 3 forces a second condition, `e_1(T)` a root of unity (`0.57 %` of signatures), and orbits `c`, `c + 4` have identical
   contribution sets so `e_2` takes only `19²` values: `Λ = 76` at `t = 9` against `7^8`; best line found `Λ = 80`. The extra rows of a
   `q`-tower are genuine conditions, not congruences; the `2^q − 1` entropy is not collected. The monotonicity claim is withdrawn.
3. **Two words → `k + 1` words.** Batching `u_0 + Σ γ_i u_i` gives a `(k+1) × a` window with codimension `a − k`; the Landau rule asks for a
   `k`-dimensional fixed row space, `b_H^{(k)} ≈ k·b_H`, so `δ*_k ≈ 1 − ρ − k·c*(ρ)/(2(b − λ))`: each batched word costs one more `c*/(2b)`.
4. **The prize prime's hypothesis, refined.** Beyond "no additive subspaces": the odd Sylow towers of `F_p^×` act on configuration moduli
   of order `k` through their `k`-torsion; `p − 1 ≡ 2 mod 3` removes the equianharmonic structure, and a small odd factor `q | p − 1`
   is a potential source of `q`-configuration families with no characteristic-zero shadow. The TOY32 prime has `p ≡ 2 mod 3`.

## 2⅞. The classification that does not go wild: Forney indices of the locator row `[P]`+`[D]`

The spans `V_i = σ_{T_i}·F[X]_{<a}` are not arbitrary subspaces: they are shift-modules of a polynomial in one variable, and `F[X]` is a
principal ideal domain. So the configuration of any number of them is classified for every `k`, by the invariant factors of a module,
and the star-quiver wildness of §2¾ does not apply. Concretely, `Σ_i V_i` is the image of `(A_i) ↦ Σ A_iσ_{T_i}` on `(F[X]_{<a})^k`, its
kernel is the part of the syzygy module `Syz(σ_{T_1}, …, σ_{T_k})` of row degree `< a`, and the syzygy module of a `1 × k` polynomial row is
free of rank `k − 1` with a row-reduced basis of degrees `d_1 ≤ ⋯ ≤ d_{k−1}`, the **Forney indices** (minimal indices) of the row. By
the predictable-degree property,
> **`dim(V_1 + ⋯ + V_k) = k·a − Σ_{i<k} (a − d_i)⁺`**, with `Σ_i d_i = t − deg gcd(σ_{T_1}, …, σ_{T_k})`.
So a `k`-configuration of error sets is classified, over every field, by a partition of `t − deg gcd` into `k − 1` parts. The pair law is
the case `k = 2`, `d_1 = t − |T_1 ∩ T_2|`. Generic tuples have the most balanced partition, `d_i ≈ t/(k−1)`, hence full rank iff
`k − 1 ≤ t/a ≈ b`; structured tuples have unbalanced partitions (pull-backs have indices divisible by `M`); and a mod-`p` accident
of a configuration is a change of the partition at `p`, which happens iff `p` divides a subresultant of the row, i.e. a maximal minor of
the degree-`d` Sylvester matrix of `(σ_{T_i})`. For `k = 2` these minors are products of root differences, 2-units; for `k ≥ 3` they have
general norm. The `k`-th moment over lines is a sum over partition types with explicit weights `p^{−rank}`; the structured count of a line
is the unbalance of the partition of its whole bad family. Conjecture B in this language: **the Forney partition of a configuration of
locators is the same over `F_p` as over `Q` except at the random rate**, uniformly in `k`. The classification is complete; the arithmetic
statement is unchanged.

## 3. The two inductions

### 3.1 Descent (fold): the exact recursion `[P]`

By §215/§216, over **any** field containing `μ_N` and with challenges preserved:
> **`bad_N(Π) = ⨆_S bad_{N/2}(Π_S)`**, the disjoint union over defects `S` of the bad sets of the twisted stacked pencils.

Consequences, all `[P]` modulo the identity:
- *Counts.* `#bad_N(Π) = Σ_S #bad_{N/2}(Π_S)`, and the same for distinct challenges per defect.
- *Random rates match.* `Σ_S #{Ū avoiding π(S), |π⁻¹(Ū) ⊔ S| = t} = C(N, t)` by uniqueness of the decomposition. So if every
  twisted pencil at level `N/2` has accidents at its own random rate `#Ū / p^{a−1}`, the pencil at level `N` has accidents at
  `C(N, t)/p^{a−1}`. **Conjecture B descends exactly**: B at level `N` for all pencils is implied by B at level `N/2` for all
  twisted two-block pencils, uniformly over the twist.
- *Exponents.* `h_E(a, δ) ≤ H(ε) + h(a, [δ − ε, δ])/2`: a defect extension carries half the exponent of one octave down plus the
  defect entropy (§215(b)).
- *Iterated to the horizon.* B at level `N` is implied by B at the horizon `N_h = 2N/a`, for `a/2`-block stacked pencils whose
  words are Forney twists of the polyphase components of `u, w`, **uniformly over all twists**. This is the honest residual of
  B in tower form: not a large conductor, but a small conductor with a large family of words. `[P]` for the reduction, `[C]`
  for the residual.

So "prove at the singularity by folding to the horizon" is a theorem for the *reduction*. What the fold cannot do is remove the
uniformity over twists; that is where the arithmetic of the prime must enter.

### 3.2 Lift (unfold): structure comes from below `[P]` locally, `[C]` globally

- Every coset-closed family at level `N` is the unfolding of a family at level `N/2` (trivial direction of the decomposition).
- The tie lemma (§213) says that on every positive-dimensional coset of bad sets the window degrees are tropically rank one and
  every lost degree is a tie or a charge; the affine ties are free points, free cosets `Z^M − s` and mirror pairs. Free cosets are
  unfoldings; mirror pairs are the dihedral part of the orbits. The local statement is therefore: **positive-dimensional
  structure is generated by unfolding and by the orbits.** `[P]`
- The global assembly, that every positive-dimensional component of the bad locus over `C` is such an unfolding, is the
  structure half of Conjecture A. In torus language it is Laurent's theorem for the determinantal variety; in tower language it
  is: **the only fixed points of the fold are the folds.** `[C]`

### 3.2½ The global assembly for product ties: rotating groups are pull-backs of pair-free patterns `[P]`, and what remains

**Setting.** A product tie moves disjoint groups of points of `T` by independent parameters: `T(y) = B ⊔ ⊔_i ω_{G_i}·y_i`, with a fixed core
`B`, patterns `ω_{G_i} ⊂ μ_N`, and `y_i` on a torus. By §213(b) (Segre), rank `≤ 1` along a product tie reduces to **linear windows**: on a
silent tie one word `g = c_w u − c_u w` has all `a` rows zero, on an active tie each word has `a − 1` rows zero. So it suffices to treat one
linear window `L(T) = Σ_m β_m e_m(T)`, with shifts `L^{(k)} = Σ_m β_m e_{m−k}` (for pencil rows, the shift moves the row up the Hankel
matrix: `E_j^{(k)} = E_{j−k}`, the extended window).

**Coproduct `[P]`.** `e_m(B ⊔ X) = Σ_r e_r(X)e_{m−r}(B)`, hence `L(B ⊔ X) = Σ_r e_r(X)·L^{(r)}(B)`, and for rotating groups
`e_r(ω_G y) = y^r e_r(ω_G)`:
> `L(T(y)) = Σ_{r_1,…,r_k} y_1^{r_1}⋯y_k^{r_k} · Π_i e_{r_i}(ω_{G_i}) · L^{(r_1+⋯+r_k)}(B)`.
It vanishes identically iff every coefficient does. Write `F(B) = {r : L^{(r)}(B) = 0}` for the **free shifts** of the core and
`R_i = {r : e_r(ω_{G_i}) ≠ 0}` (always `0, |G_i| ∈ R_i`). The family condition is
> **`R_1 + ⋯ + R_k ⊆ F(B)`**:
the core must be free at every sum of nonzero-record indices of the patterns. In particular `0 ∈ F` (the core is bad) and `Σ|G_i| ∈ F`.

**Classification of one pattern `[P]`.** `e_{g−1}(ω_G) = e_g(ω_G)·e_1(ω_G^{−1})`, and a vanishing sum of `g` distinct 2-power roots of
unity is a union of antipodal pairs (Lam–Leung). So `g − 1 ∉ R` iff `ω_G` is antipodally closed, `ω_G = π^{−1}(ω_1)`, and then
`e_r(ω_G) = 0` for odd `r` and `e_{2r′}(ω_G) = ±e_{r′}(ω_1)`: the condition descends one octave with `R ↦ R/2`. Induct:
> every rotating pattern is `ω_G = π_M^{−1}(ω′)` with `ω′ ⊂ μ_{N/M}` **pair-free**, `M = 2^j`, and `R(ω_G) = M·R(ω′)`.
The rows killed by the fold (`r ∉ MZ`) cost the core nothing; the surviving shifts `M·R(ω′)` must be free shifts of the core. Three cases:
- `ω′` a single point: `R = {0, 1}`, `ω_G` is a full coset of `μ_M`, the core must be free at shifts `0, M`: the **fold** (source D).
- `ω′` record-free (all `e_{r′} ≠ 0`, the generic pair-free set): the core must be free at `0, M, 2M, …, M|ω′|`: `|ω′|` extra rows one
  octave down: **free points / defects** (sources A, E), each point of `ω′` costing one row.
- `ω′` pair-free with interior record zeros: the **sporadic patterns**, isolated by Laurent, no exponential families.
A mirror pair `{xy, x′/y}` gives `L(B) + (xy + x′y^{−1})L^{(1)}(B) + xx′L^{(2)}(B) ≡ 0`, i.e. `L^{(1)}(B) = 0` and `L(B) = −xx′·L^{(2)}(B)`: a
**charge** between shifts 0 and 2, which the palindromic lines of §188(b) satisfy identically; this is the reflection source with its
class condition.

**Checked exhaustively at `N = 32`, `g ≤ 8` (proxigap-d0, 15 033 172 sets exact) `[T]`, with one correction.** Lam–Leung holds (all `2516`
sets with `e_{g−1} = 0` are antipodally closed) and the pull-back law `Z(G) = {r : M ∤ r} ∪ M·Z(G′)` holds for every set, with `M` the
largest 2-power such that `G` is a union of `μ_M`-cosets. **Pair-free sets never have a vanishing record** (none for any `g ≤ 8`): the
pair-free interior carries no sporadic zeros at this conductor. The case analysis above missed the class **partially paired `G′`**:
antipodal pairs `X` plus a pair-free part `F`, not antipodally closed, whose records vanish by cancellation in the peeling identity
`e_r(G′) = Σ_i (−1)^i e_i(X²)e_{r−2i}(F)`. All of these are charges: `F` mirror-symmetric with centre a pair square (`9968` sets, e.g.
`{x, −x} ∪ {y, z}` with `yz = x²` gives `Z = {2}`), mirror with another centre (`4416`), two pairs forming a `μ_4`-coset with the product
condition `ΠF = 1` (`2816`, seven orbits, `Z = {4}`), and exactly two sporadic orbits (`384` sets, `g = 8`: `[0,1,2,4,8,17,18,22]` and
`[0,1,2,3,9,16,18,23]`). So the third case of the classification reads: **the free part of a pattern is record-free unless a charge
relation ties it to the pairs**, and charges are codimension-one relations among the pattern's points, polynomial in count.

**Consequence `[D]`.** On product ties the positive-dimensional part of the bad locus is generated by three mechanisms and nothing else:
folds, free points with their row cost, and charges between shifts; the patterns' only freedom beyond these is the sporadic layer. The
count of a family is `#{cores with the required free shifts} × #{patterns}`, which is the variational problem of §189 with the deficit
accounting of §4: the fold is the only mechanism that removes rows without cost, which is why the alphabets sit at the horizon. The
proof uses the coproduct, Lam–Leung and induction on the octave only.

**What remains for the full global assembly `[C]`.** Ties whose coordinates carry mixed characters (`x_i = ω_i y^{v_i}` with the `v_i`
not along axes): the coproduct still gives a Laurent polynomial in `y`, but its coefficients collect several `(r_i)` with the same
monomial, so the condition is a cancellation among core shifts rather than a product of vanishing conditions. §213(e) calls these
barycentric charges of size `≥ 3`. Laurent's theorem says these cosets exist in finite number for a given pencil; whether any carries
positive entropy is the open half, and the Venn forcing of §2⅞ (a syzygy with `|E_i| ≥ a` kills `A_i`) is the tool to try on them.

### 3.2¾ What the sporadics are: the horizon relation unfolded rung by rung `[P]` on the two orbits, `[D]` in general

Both sporadic orbits at `N = 32` are telescopes of the single relation `ζ^{16} = −1` through fold and arc identities. Write
`G = X ⊔ F` (pairs, free part); the vanishing record is `e_4(G) = e_4(F) − e_1(X²)e_2(F) + e_2(X²)` by peeling.

**Orbit 1, `G = [0,1,2,4,8,17,18,22]`**: pairs `{1,17}, {2,18}` with squares at exponents `2, 4` (an arc of step 2), free part
`F = {0,4,8} ⊔ {22}`, an arc of step 4 plus a point. Then `e_1(A) = 1 + ζ⁴ + ζ⁸ = (1 − ζ^{12})/(1 − ζ⁴)` for the arc `A`,
`e_2(F) = e_1(A)(ζ⁴ + ζ^{22})`, `e_4(F) = ζ²`, `e_1(X²) = ζ²(1 + ζ²)`, `e_2(X²) = ζ⁶`, and the vanishing is the identity
> `(1 + ζ²)(1 − ζ²)·(1 + ζ⁴ + ζ⁸)·ζ⁴ = (1 − ζ⁴)(1 + ζ⁴ + ζ⁸)ζ⁴ = ζ⁴(1 − ζ^{12}) = ζ⁴ − ζ^{16} = 1 + ζ⁴`,
a Graeffe step `(1 − ζ²)(1 + ζ²) = 1 − ζ⁴`, an arc telescope `(1 − ζ⁴)(1 + ζ⁴ + ζ⁸) = 1 − ζ^{12}`, and the horizon `ζ^{16} = −1`.

**Orbit 2, `G = [0,1,2,3,9,16,18,23]`**: pairs `{0,16}, {2,18}`, squares at `0, 4`; free part two mirror pairs `{1,9}, {3,23}` with antipodal
centres (`ζ^{10}`, `ζ^{26} = −ζ^{10}`). Then `e_2(F) = (ζ + ζ⁹)(ζ³ + ζ^{23}) = ζ⁴(1 + ζ⁸)(1 − ζ⁴)`, `e_4(F) = ζ⁴ = e_2(X²)`, `e_1(X²) = 1 + ζ⁴`, and
> `(1 − ζ⁴)(1 + ζ⁴)(1 + ζ⁸) = 1 − ζ^{16} = 2`,
two Graeffe steps ending at the horizon.

**General law `[D]`.** Records of arcs are Gaussian binomials at `ζ`, products of the cyclotomic numbers `1 − ζ^m` (corpus
`M.arc_records_are_gaussian_binomials`). The multiplicative relations among the `1 − ζ^m` for 2-power conductor are generated by the
distribution relations `Π_{k<d}(1 − ζ^m ζ_d^k) = 1 − ζ^{md}` and conjugation (Bass, Ennola); for `d = 2` the distribution relation is
the Graeffe step `(1 − ζ^m)(1 + ζ^m) = 1 − ζ^{2m}`, i.e. the fold. So **a sporadic zero is a vanishing sum whose antipodal balance is not
termwise but appears after regrouping the set into arcs across rungs, so that the product of their Gaussian binomials telescopes by
distribution relations to the horizon relation.** Structured zeros are the termwise balances (cosets and mirrors), sporadic zeros the
telescoping ones, and both are the one relation `1 + ζ^{N/2} = 0` unfolded: cosets unfold it by whole rungs, arcs by partial rungs.
This is the induction from the horizon the fold/unfold calculus predicts: every rung contributes one Graeffe factor, every arc one
geometric series. It also predicts that sporadic orbits are indexed by chains of arc steps compatible across rungs, hence polynomially
many per record, while charges on products of records (the minors) can combine them exponentially.

**Checked at `N = 64`, all `5.13·10⁹` sets with `g ≤ 8` (proxigap-d0) `[T]`.** The pull-back law holds on all `350 984` sets with a vanishing
record, pair-free sets never vanish, the charge taxonomy covers everything except `5` orbits (`3840` sets, `g = 8`, `Z = {4}`): two are the
`N = 32` orbits embedded by doubling, two are the same two shapes with the pair offset at `32`, one is new (`[0,1,5,21,32,37,43,45]`).
The agent's termwise certificate for all seven orbits: after cancelling the `56` of `70` terms that meet a pair in one point, the `14`
survivors live in `Z[ζ_{N/2}]` and cancel as one **half-mirror** (a 2-subset of `F` whose product is a pair square, e.g. `f_0f_4 = y_2`) plus
a five-pair antipodal **transfer** `y_i f_af_b = −y_j f_cf_d`, entirely one level down. That is the termwise form of the telescoping above:
the half-mirror is the arc's end, the transfer is the Graeffe step. Sporadic orbits so far: `2` at `32`, `5` at `64`, consistent with
polynomial growth by arc chains.

### 3.2⅞ Mixed-character ties: the relation lattice of the characters, pins, and the entropy ordering `[P]`+`[D]`

**The general tie criterion `[P]`.** Group the moving points by character: tied groups `G_v` with patterns `ω_{G_v}`, characters `v ∈ Z^m`
(distinct across groups). Every subset `S` of the moving part is `⊔_v S_v`, with weight `Σ_v |S_v|·v`, so the coproduct gives
> `L(T(y)) = Σ_μ y^μ · Σ_{r : Σ_v r_v v = μ} Π_v e_{r_v}(ω_{G_v}) · L^{(|r|)}(B)`, `|r| = Σ_v r_v`.
For product ties the characters are independent and each `μ` has one `r`: the §3.2½ criterion. For mixed ties several `r` share a `μ`
exactly when `r − r′` lies in the **relation lattice** `Λ = {n : Σ_v n_v v = 0}` of the characters, and then terms at shifts `|r|` and
`|r| + |n|` can cancel: a **charge of size `|n|`**. Relations with `|n| = 0` are tied groups (already classified); the mirror pair is the
relation `n = (1, 1)` on characters `(v, −v)`, size 2; the barycentric triple is `(1,1,1)` on `v_1 + v_2 + v_3 = 0`, size 3.

**Pins need geometric lines `[P]`.** A charge of size `s` cancels the weight-`μ` coefficient only if `L^{(|r|+s)}(B)/L^{(|r|)}(B)` equals a
fixed ratio of pattern records. For this to hold on a positive-dimensional family of cores, the two shifted windows must be
proportional as linear forms, `β_{m+s} = κβ_m`, i.e. the word's syndromes are geometric with period `s`: the word is a sum of point
masses over a fibre of `x ↦ x^s`, a `μ_s`-coset, so `s = 2^j`. For a single core the pin can hold by coincidence, which is the isolated
layer. On an `s`-geometric line a pinned `s`-tuple (characters summing to zero, product `= −1/κ`) requires the core to be free at shifts
`1, …, s − 1` and nothing at shift 0; the single points and sub-tuples force the odd shifts but not `L(B)` precisely because their weights
are distinct from `0`. Sub-relations kill the pin: a 4-tuple on a 2-geometric line has pair sub-weights that force `L(B) = 0`.

**Entropy ordering `[D]`.** Rows bought per point, in the three mechanisms: a full coset (fold) costs no row per point; a pinned
`2^j`-tuple costs `(2^j − 1)` rows for `2^j` points, `½` per point at `j = 1`, rising to one per point as `j` grows; a free point costs one row.
So folds dominate, then mirror pairs, then larger barycentric charges, then free points. This is why the maximal families are generated
by the dihedral group: folds and size-2 relations. Together with §3.2½ it gives the completeness of the Landau list at the exponent
level, conditional on the strictness of the ordering in §189's variational currency `2·b_H·h_H`, which is computed only for `j = 1`.

**The exponential "sporadic" counts resolved `[D]`.** Isolated zeros of a single record are arc telescopes, polynomially many (§3.2¾). The
earlier measured `2^{0.4N}` non-coset zeros of the minor are not isolated points: by descent, `T = π^{−1}(Ū) ⊔ F` is bad iff `Ū` is bad for the
`F`-twisted pencil one octave down, so they are the defect source (E), families at lower level with a varying twist, whose exponent §215
already bounds by `H(ε) + h/2`. Laurent's finiteness therefore applies to a polynomially small set, and `A_spor′` in the form "the
0-dimensional part is `2^{o(N)}`" is the statement that isolated zeros of minors are telescopes too.

**What is still unclear.**
1. The exact `(b, h)` of pinned `2^j`-tuple families for `j ≥ 2`, to make the entropy ordering a strict inequality in `2bh`.
2. Relation lattices of rank `≥ 2` (a mirror pair inside a pinned quadruple, nested relations), where several charges share weights.
3. Nested cores: when the core is itself a positive-dimensional coset, the ratios of its shifted windows are rational functions on it,
   and the pin condition becomes a tie condition one level in; the recursion should close by induction on `t`, not written.
4. Isolated zeros of two-column minors: whether every one is a product of distribution relations (the test queued with the agent).
Venn forcing was the wrong tool for cosets: it classifies configurations of several sets; for one family the right invariant is the
relation lattice of the characters, which is what produced the criterion above.

### 3.2.9 The nested-core recursion in general: every record is the radix-2 convolution of its rung defects `[P]`, and the one base conjecture

**The canonical decomposition.** Every set has one tower decomposition: `B_0 = T`, and at each rung `B_j = S_j ⊔ π^{−1}(B_{j+1})` with `S_j`
the pair-free part of `B_j` (the rung-`j` **defect**, a subset of `μ_{N/2^j}`) and `B_{j+1}` the squares of its antipodal pairs. No core,
no moving part: the "core" at each rung is the next bulk, and nesting is the tower itself.

**The identity `[P]`.** Iterating the peeling identity `e_m(B_j) = Σ_i (−1)^i e_i(B_{j+1}) e_{m−2i}(S_j)` down the tower gives
> **`e_m(T) = Σ_{r_0 + 2r_1 + 4r_2 + ⋯ = m} (−1)^{r_1 + r_2 + ⋯} · Π_j e_{r_j}(S_j)`**:
the record of a set is the radix-2 convolution of the records of its rung defects, the index `m` read in binary with digit `r_j` at rung
`j` (digits may exceed 1; they are the record indices). A linear window is then
`L(T) = Σ_{(r_j)} ± β_{Σ 2^j r_j} Π_j e_{r_j}(S_j)`, a multilinear form in the defect records with the syndromes read in radix 2.
Special cases: `S_0 = ∅` gives `e_m(T) = ±e_{m/2}(B_1)` for even `m` and `0` for odd `m`, the fold law; one rung gives the descent lemma;
the sporadic identity `e_4 = e_4(F) − e_1(X²)e_2(F) + e_2(X²)` is the two-rung case.

**The mechanism, once `[D]`.** Along a family only defects move. The window vanishes identically iff, for each moving defect, the
rotating-group criterion holds against the twisted window formed by the other rungs. Hence there are exactly three ways a window
vanishes on a family, and they are the three mechanisms found piecemeal above:
1. **absent digits**: a defect is empty at a rung, so every index with a nonzero digit there is killed: the fold, free of rows;
2. **vanishing twisted windows**: a moving defect with nonzero records forces the other rungs' convolution to vanish at every index it
   touches: free points, one row each;
3. **cross-rung identities**: cancellation inside the convolution between products of records from different rungs: charges when the
   line is geometric (the pins), telescopes when the defects are arcs (the sporadics), both distribution relations of cyclotomic units.
Within one rung no cancellation is available if the defect is pair-free and record-free, which is the next point.

**The base conjecture `[C]`, with its standing.** *Pair-free records are nonzero:* for `G ⊂ μ_{2^K}` with no antipodal pair,
`e_r(G) ≠ 0` for `0 ≤ r ≤ |G|`. Equivalently (bialternant) a specific minor of the `2^K`-point DFT with fold-injective rows is nonzero, which
is Chebotarev's theorem at 2-power order on the fold-injective locus; the corpus notes it is false off that locus (combs) and that
Frenkel's `p`-adic proof fails here because the residue field is `F_2`. It holds when `C(|G|, r)` is odd (reduce modulo `1 − ζ`), and
exhaustively for all `G` with `|G| ≤ 8` at `N = 32, 64` and all sizes at `N ≤ 16`. It is a statement about one set, one record, no line
and no prime, and it is the base case of the whole recursion: given it, mechanisms 1–3 are the complete list of ways a family can be
bad in characteristic zero, and the structured theorem reduces to the entropy accounting of §189 plus the finiteness of telescopes.

### 3.2.10 On proving the base conjecture: what is proved, what the corpus already knows, and why congruences cannot do it

**Identification.** The base conjecture is the corpus's `(K1)` on the fold-injective locus: `M.no_pair_free_zero_record_at_conductor_32`
(exact for sizes 4, 6, 8), `M.pair_free_extreme_layers_nonvanishing` (`e_1, e_2, e_{g−2}, e_{g−1} ≠ 0` for every pair-free set, proved),
`M.one_tick_law` (the radix split `e_j = P + ζQ`, `P, Q ∈ Z[ζ_{N/2}]`, with `e_j = 0` iff `P = Q = 0`), and the measured depth laws of the
sections (`K.padic.the_depth_saturates_at_two`: the maximal valuation of a pair-free record reaches `5h/2 − 6` with `h = N/2 = v(2)`).

**Two layers proved here in one line each.** `e_1(G) ≠ 0`: in `F_2[w]/(w^M)` with `z^b = (1+w)^b = Σ_{k⊆b} w^k`, the coefficient of `w^k` in
`Σ_i z^{b_i}` is `#{i : k ⊆ b_i}`, which is `1` for a bitwise-maximal `b_i`. `e_{g−1}(G) = e_g(G)·e_1(G^{−1}) ≠ 0` by the mirror law.

**A necessary condition, and why it is not sufficient `[P]`+`[X]`.** Write a pair-free `G` as `{s_iζ^{b_i}}` with `b_i ∈ [0, N/2)` distinct
and signs `s_i`; the `ζ^c`, `c < N/2`, are a `Z`-basis, so
> `e_r(G) = 0 ⟹ e_r(G) ∈ 2Z[ζ_N] ⟹` every `r`-subset-sum count of the folded set `B = {b_i} ⊂ Z/(N/2)` is even,
equivalently `e_r(z^{b_1}, …, z^{b_g}) = 0` in the group algebra `F_2[Z/(N/2)]`. For `r = 1` this is the maximal-bit argument; for
`g ≤ 4`, `r = 2` a coincidence count shows it fails (the three parallelogram relations force two points equal). But as a route to the
conjecture it is dead: records of pair-free sets can be divisible by `4` (depth `5h/2 − 6 > 2h`), so the "parity lemma" that would be
needed, `e_r(G) ∉ 2Z[ζ]`, is false in general. No congruence argument modulo a fixed power of 2 can prove `(K1)`; the corpus's
`K.cyclotomic.generic_point_arguments_cannot_prove_core2` says the same for ultrametric and Mahler-measure arguments: it is an equality
case, decided by an identity. The fold recursion modulo 2, `e_r(B)² = Σ_{i+2j=r} e_i(S̄)e_j(X̄²)`, is lossy for the same reason: squaring
kills the top half of the digits.

**What the structured theorem actually needs `[D]`.** Not `(K1)` exactly, but its counting form: pair-free `g`-sets with a vanishing
`e_r` are `2^{o(N)}` in number. A positive-dimensional family of such zeros would be a tie for the monomial window `e_r`, and by the
rotating-group criterion with `L^{(k)} = e_{r−k}` a rotating pair-free pattern `G′` against a core `B` needs `e_{r−k}(B) = 0` for
`0 ≤ k ≤ |G′|`, i.e. a core with `|G′| + 1` consecutive vanishing records, which is a smaller instance; so by induction on size the
pair-free zeros of one record form no positive-dimensional family, and Laurent makes them finite per conductor. The exact nonvanishing
remains open; its counting form is what the exponent-level theorem uses, and it is within reach of this recursion.

### 3.2.11 The counting form made explicit: the two-record reduction, the charge cores, and the sheet-balance form of `(K1)`

**Two-record reduction `[P]`.** Let a product torsion coset of pair-free zeros of `e_r` have patterns `ω_v` (pair-free, since subsets of
pair-free sets) and core `B`. The coproduct with `L = e_r`, `L^{(k)} = e_{r−k}`, gives `Π_v e_{r_v}(ω_v)·e_{r−Σr_v}(B) = 0` for all `(r_v)`.
Taking all `r_v = 0` gives `e_r(B) = 0`; taking one `r_v = 1` and using `e_1(ω_v) ≠ 0` for pair-free patterns (the maximal-bit argument,
proved) gives `e_{r−1}(B) = 0`. So **every product family of pair-free zeros of one record has a strictly smaller pair-free core with two
consecutive vanishing records**, and nesting families adds one consecutive vanishing record per level, bounded by `e_1 ≠ 0`. Hence the
statement "no pair-free set has two consecutive vanishing records" (a special case of `(K1)`) already forbids all product families of
pair-free zeros; the extreme-layer theorem forbids them when `r ≤ 3` or `r ≥ g − 2`.

**Charge cores for mixed families `[P]`.** With character relations, the weight-zero coefficient acquires extra terms: for a mirror pair
of product `c`, `e_r(B) + c·e_{r−2}(B) = 0`. So mixed families of pair-free zeros need cores satisfying a two-term window with a
root-of-unity coefficient, a pinned ratio `e_r(B)/e_{r−2}(B) ∈ −μ_N`. The recursion therefore does not close on records alone; it
closes on the class of **short linear windows with cyclotomic coefficients**, which is the general tie problem of §3.2⅞. This is the
precise sense in which the base conjecture and the global assembly are one induction: on the size of the set and the length of the
window.

**Isolated points.** Laurent makes the isolated pair-free zeros of `e_r` finite per conductor, but the known effective bounds
(Aliev–Smyth, `c_1(g)·d^{c_2(g)}` with `c_2` exponential in the number of variables `g ≈ N/2`) are far beyond `2^{o(N)}`. So the counting
form rests on the exact statement after all, unless the telescope classification (§3.2¾) is proved complete for pair-free sets, where no
example is known.

**The sheet-balance form of `(K1)` `[P]` as a reformulation.** Write a pair-free `G = {ζ^{b_i + (N/2)ε_i}}`, `b_i ∈ [0, N/2)` distinct,
`ε ∈ F_2^g`. For an `r`-subset `S` the exponent sum is `Σ_S b_i + (N/2)Σ_S ε_i`, so its sheet (which half of `μ_N` it lands in) is
`β(S) = carry(S) + ⟨1_S, ε⟩ mod 2`, with `carry(S) = ⌊Σ_S b_i/(N/2)⌋ mod 2` depending on `B` alone. Lam–Leung then reads:
> **`e_r(G) = 0` iff on every fibre `F_c = {S : |S| = r, Σ_S b ≡ c mod N/2}` of the folded subset-sum map, the twisted carry
> `carry(S) + ⟨1_S, ε⟩` takes the values 0 and 1 equally often.**
`(K1)` says no linear twist `ε` balances the carry on all fibres at once. The parity route of §3.2.10 is the case of an odd fibre; the
open case is when every fibre is even and the carry pattern itself must be shown unbalanceable. This is the corpus's sheet-bit picture
(records as Reed–Muller codewords in the sheet bits) in its sharpest form, and it is a finite combinatorial statement about one set
`B ⊂ [0, N/2)` and the carries of its subset sums: no roots of unity remain in it.

### 3.2.12 The formula sheet: two decimations, one divisibility, and the alternating sheet sum `[P]`

Let `E_T(X) = Π_{x∈T}(1 + xX) = Σ_r e_r(T)X^r` be the record polynomial. Three exact identities organise everything above.

**Decimation in frequency (the butterfly).** Split `G` by exponent residue mod `2^k`: `G = ⊔_ρ ζ^ρ H_ρ` with `H_ρ ⊂ μ_{N/2^k}`. Then
> `E_G(X) = Π_{ρ<2^k} E_{H_ρ}(ζ^ρ X)`, and for `k = 1`: `e_r(G) = Σ_j ζ^j e_j(H_1) e_{r−j}(H_0)`.
`G` is pair-free iff every `H_ρ` is pair-free in `μ_{N/2^k}`. Since `{1, ζ}` is a `Z[ζ²]`-basis, `e_r(G) = 0` iff both parity-class sums
`Σ_{j even}(ζ²)^{j/2}e_j(H_1)e_{r−j}(H_0)` and `Σ_{j odd}(ζ²)^{(j−1)/2}e_j(H_1)e_{r−j}(H_0)` vanish: the one-tick law's `P = Q = 0`, two
equations one octave down in the records of two pair-free sets. For a window, `L(G) = Σ_j ζ^j e_j(H_1)L^{(j)}(H_0)`.

**Decimation in time (the tower, §3.2.9).** `e_m(T) = Σ_{Σ2^j r_j = m} ± Π_j e_{r_j}(S_j)` over the pair-free rung defects, with Graeffe
`E_G(X)E_G(−X) = E_{G²}(−X²)`, i.e. `e_k(G²) = e_k(G)² + 2Σ_{i<k}(−1)^{i+k}e_i(G)e_{2k−i}(G)`, as the one-step version. The two decimations
are the two radix-2 FFTs of the same polynomial; the first splits by residue of the exponent, the second by antipodal structure.

**The divisibility form of `(K1)`.** Write a pair-free `G = {s_iζ^{b_i}}`, `b_i ∈ [0, M)` distinct, `M = N/2`, `s_i = ±1`, and let
> `Ψ_r(z) = Σ_{|S|=r} s^S z^{Σ_S b_i} = [u^r] Π_i (1 + s_i u z^{b_i}) ∈ Z[z]`,
the signed integer subset-sum polynomial (no reduction). Then `e_r(G) = Ψ_r(ζ)`, so
> **`(K1)` ⟺ `Φ_N(z) = z^M + 1` never divides `Ψ_r(z)`** for distinct `b_i < M`, any signs, `1 ≤ r ≤ g − 1`.
Split `Ψ_r` into sheets by the integer carry, `Ψ_r(z) = Σ_q z^{qM} A_q(z)` with `deg A_q < M`, `A_q(z) = Σ_{S : ⌊Σ_S b/M⌋ = q} s^S z^{Σ_S b − qM}`.
Then `e_r(G) = Σ_q (−1)^q A_q(ζ)` and, the `ζ^c` (`c < M`) being a basis,
> **`e_r(G) = 0` ⟺ `Σ_q (−1)^q A_q(z) = 0` as a polynomial**: the alternating sum of the sheet polynomials vanishes identically.
This is the sheet-balance form of §3.2.11 with the signs built in. Its proved cases are degree arguments: `Ψ_1` and `Ψ_{g−1}` (after the
monomial factor `z^{Σb}`) have degree `< M` and are nonzero, so they sit on one sheet and cannot vanish at `ζ`; `Ψ_g` is a monomial.
The middle layers have `r` sheets, and the statement is that no choice of signs makes the alternating sheet sum cancel. The necessary
condition of §3.2.10 is its reduction modulo 2, where the signs disappear.

**What the formula sheet gives and does not give.** Every mechanism of the structured theorem is one of these identities applied along
a tie; the base conjecture is the one statement that is not an identity but the absence of one. Its honest standing: extreme layers
proved, all sizes `≤ 8` at `32` and `64` exhaustive, the alternating-sheet form as the object on which an invariant has to be found.

### 3.2.13 The technique to invent: a carry calculus at the horizon (Kummer for pair-free sets) `[P]` for arcs, `[C]` in general

**The thinking model in one sentence.** A record of a set of `2^K`-th roots of unity is divisible by the uniformiser `π = 1 − ζ` once
for every carry in a binary addition, each carry at rung `j` costing `2^(j−1)`; the record vanishes only when a carry reaches the
horizon rung `K`, whose cost is infinite; a pair-free set is exactly a set with no horizon rung. The elegant proof of `(K1)` is the
calculus that makes the first clause true for every pair-free set and not only for arcs.

**The arc theorem, proved.** Let `ζ` be a primitive `N = 2^K`-th root of unity, `M = N/2`, `π = 1 − ζ`, so `v_π(2) = M` and
`v_π(1 − ζ^b) = 2^(v_2(b))` for `b ≢ 0 (N)`. For the arc `A_n = {1, ζ, …, ζ^(n−1)}` the `q`-binomial theorem gives
`e_r(A_n) = ζ^(r(r−1)/2) [n choose r]_ζ`, and the cyclotomic factorisation
`[n choose r]_q = ∏_d Φ_d(q)^(ε_d)`, `ε_d = ⌊n/d⌋ − ⌊r/d⌋ − ⌊(n−r)/d⌋ ∈ {0,1}`, evaluated at `q = ζ`, has `Φ_d(ζ)` a `π`-unit unless
`d = 2^j`, where `v_π(Φ_(2^j)(ζ)) = 2^(j−1)` for `1 ≤ j ≤ K−1` and `Φ_(2^K)(ζ) = 0`. Since `ε_(2^j) = 1` exactly when the binary
addition `r + (n−r)` carries into bit `j`,

    v_π(e_r(A_n)) = Σ_(j=1)^(K−1) 2^(j−1) · c_j(r, n−r),      c_j = carry into bit j,      e_r(A_n) = 0  ⟺  c_K = 1  ⟺  n ≥ N.

Three readings. (i) It is Kummer's theorem with the integer weight of a carry, `v_π(C(n,r)) = M · Σ_j c_j`, replaced by the fold weight
`2^(j−1)`: the integer binomial sees every carry at horizon weight `M = 2^(K−1)`, the record at `ζ` sees rung `j` at weight `2^(j−1)`,
the two agree at the horizon, and the ratio `2^(K−j)` is the fold multiplicity of rung `j`. (ii) The rung weights form the geometric
series `1 + 2 + … + 2^(K−2) = M − 1 = v_π(2) − 1`: a pair-free arc (`n ≤ M < N`) can carry at every rung below the horizon and its
record is then exactly one step short of being even, `e_1(A_M) = 2/(1−ζ)`; summed to infinity the series is the 2-adic zero. This is the
geometric-series thesis of the campaign in valuation form. (iii) Chebotarëv at prime order `p` is the one-rung case: `v_π(1 − ζ_p^b) = 1`
for every `b ≢ 0`, all root differences sit on the same rung, and Frenkel's expansion has a single leading form, a Vandermonde in
exponents that are distinct mod `p`. At `2^K` the differences `x/x_0 − 1`, `x ∈ G`, sit on rungs `1, …, K−1` (valuations
`1, 2, …, M/2`), the leading form at rung 1 is a Vandermonde in exponents mod 2, which vanishes, and one has to descend the ladder.
That is the whole difficulty of the prime-power case, and the reason the pair-free condition is the right hypothesis: it says the
ladder stops one rung below the horizon.

**The scale lemma `[P]`.** For pair-free `G` and any base point `x_0 ∈ G`, every `x ∈ G ∖ {x_0}` has `v_π(x/x_0 − 1) = 2^(v_2(b−b_0))
≤ M/2`, and at most `M/2^j − 1` points have valuation `≥ 2^j`. Proof: pair-free means the exponents are distinct mod `M`, so
`v_2(b − b_0) ≤ K−2`, and residues mod `2^j` have at most `M/2^j` representatives among exponents distinct mod `M`. So the Newton
polygon of `E_G` expanded at any of its own roots is known exactly: its slopes are the rung weights, none is the horizon, and the
roots of a pair-free set are all closer to one another than `2` is to `0`.

**The twisted convolution and the tie problem.** Decimation in frequency (§3.2.12) writes `G = G_0 ⊔ ζ G_1` with `G_0, G_1 ⊂ μ_M`
pair-free in `μ_M`, and

    e_r(G) = Σ_i e_i(G_0) · ζ^(r−i) · e_(r−i)(G_1).

By induction every term is nonzero; the record vanishes only if the terms of minimal valuation cancel. The twist `ζ^(r−i)` is a unit,
so it does not move valuations; it moves leading digits, and `ζ^j − 1` has valuation `2^(v_2(j))`: two tied terms with twists `ζ^j`,
`ζ^j'` are separated at depth `2^(v_2(j−j'))`, one rung down. This is the unfold step: a tie at rung `j` is decided at rung `j−1`.

**The two lemmas the proof needs.** (S) the scale lemma, proved; (NT) the no-tie lemma `[C]`: in the twisted convolution of a pair-free
set, the terms of minimal valuation either are unique or are separated by the twist strictly before the horizon, so that
`v_π(e_r(G)) < ∞`. When `G` has an antipodal pair the tie is exact and is never separated, which is the fold identity
`e_r = e_r(G') − x² e_(r−2)(G')`; (NT) says pair-freeness is the only way a tie survives to the horizon.

**What the general carry calculus has that the arc does not.** Writing `e_r(G) = Σ_m c_r(m) ζ^m`, a multiplicity `c_r(m) ≥ 2`
(two `r`-subsets with the same exponent sum) is an integer carry of weight `M`; the arc hides these in its product formula, which is why
its depth stays below `M`, while the corpus has pair-free records divisible by 4, depth `≥ 2M`, for non-arcs. So the formula to
invent has two kinds of carries, cyclotomic carries at weights `2^(j−1)` from the exponent arithmetic and integer carries at weight `M`
from coincident subset sums, and the statement to prove is that their total is finite exactly when no exponent coincidence is antipodal.
The right coordinates are the sheet polynomials of §3.2.12: the 2-adic digits of `Ψ_r(z) mod (z^M + 1)` reduced mod 2 are polynomials
in `F_2[z]`, `z^M + 1 ≡ (1+z)^M`, and `v_π(e_r(G)) = min_k [kM + v_(1+z)(digit_k)]` as long as the minimiser's digit is not divisible by
`(1+z)^M`; a digit divisible by `(1+z)^M` is a carry into the next 2-adic digit. The pair-free arc is the case where no digit beyond the
first is ever needed.

**Status.** Arc theorem `[P]` (it is the cyclotomic factorisation of the Gaussian binomial, read at `q = ζ`); scale lemma `[P]`;
the no-tie lemma `[C]` is the one technique to invent, and it is a statement about one rung at a time, so it is the kind of statement
the fold/unfold induction can carry. The prize is not proved.

### 3.2.14 The fibre form: the condition becomes a symmetry, and the only forbidden locus is the diagonal `[P]` identities, `[C]` target

**The move.** A pair-free set is a condition on a subset of `μ_N`; conditions breed families. Replace it by a symmetry. Fix the base
`S = G² ⊂ μ_M`, `|S| = g`, with square roots `y_i` fixed once. The pair-free sets with base `S` are exactly the `2^g` points
`εy = (ε_1 y_1, …, ε_g y_g)`, `ε ∈ {±1}^g`, of the fibre of the fold `μ_N → μ_M` over `S`, and every subset `S ⊂ μ_M` has such a fibre.
So `(K1)` is a statement about all subsets of `μ_M` with no condition at all: the record `e_r` has no zero on any fibre. Equivalently,
in the Kummer algebra `A_S = Z[ζ_M][y_1, …, y_g]/(y_i² − s_i)`, whose points are the fibre, the element `e_r(y)` is never a zero
divisor.

**The identities on a fibre `[P]`.** With `|y_T| = 1` and `y_T² = s_T`,

    Σ_ε e_r(εy) · conj(e_r'(εy)) = 2^g · C(g, r) · δ_(r r')          (records are orthogonal on the fibre, mean square C(g, r))
    Σ_ε e_r(εy) · e_r'(εy)       = 2^g · e_r(S) · δ_(r r')            (the second moment of a record is the record of the base)
    Π_ε E_(εy)(X)                = E_S(−X²)^(2^(g−1))                 (the fibre product of the record polynomials)
    σ_(1+M)(e_r(G))              = e_r(ε^∘ y),  ε^∘_i = (−1)^(b_i)    (the Galois element ζ ↦ −ζ is the butterfly sign flip)

The last line says half of the fibre symmetry is arithmetic: the Galois group of `Q(ζ_N)/Q(ζ_M)` flips the signs of the odd-exponent
elements, and a zero of a record on a fibre comes with its flipped partner. The other sign flips are not Galois; they are the symmetry
the fibre form adds.

**The invariant.** The fibre norm

    R_r(S) = Π_(ε ∈ {±1}^g) e_r(ε_1 √s_1, …, ε_g √s_g) = det_(A_S)(multiplication by e_r(y)) ∈ Z[s_1, …, s_g]

is a symmetric polynomial with integer coefficients, one for each `(g, r)`, and `(K1)` for all `K` at once reads: `R_r` has no zero at a
point of `μ_(2^∞)^g` with distinct coordinates. For `r = 1` it is the norm of a sum of square roots, `R_1 = (s_1 − s_2)²` at `g = 2`
and the square of Heron's form `s_1² + s_2² + s_3² − 2s_1 s_2 − 2s_2 s_3 − 2s_3 s_1` at `g = 3`; its zeros at roots of unity are the
vanishing signed sums of square roots, which by Lam–Leung are the doubled multisets, so `R_1 ≠ 0` on sets is the proved layer `e_1`.
Complement symmetry: `R_(g−r)(S) = e_g(S)^(2^g) R_r(S^(−1))`.

**Why this is the right place.** The zero set of `R_r` in the torus is the image of `{e_r = 0}` under coordinatewise squaring; by
Laurent's theorem its torsion points lie on finitely many torsion cosets; `(K1)` says that the cosets carrying 2-power torsion all lie in
the diagonals `s_i = s_j`. There is nothing to classify: the diagonal is the only allowed locus, the sets with antipodal pairs are
exactly its 2-power torsion points, and every other torsion coset of `{R_r = 0}` must be 2-power-torsion-free (as the `μ_3` cosets of
`{e_1 = e_2 = 0}` are). The technique to invent is a formula for `R_r(S)`, or for its `π`-adic valuation, as a function of the base
alone, in the way Heron's form is a formula for `R_1` at `g = 3`: a cofactor `w_r ∈ A_S` with `e_r(y) w_r ∈ Z[ζ_M] ∖ 0`. The arc theorem
of §3.2.13 computes the valuation of one factor of `R_r` when the base is an arc of `μ_M` lifted to an arc; the fibre form asks for the
product over all lifts, which is a symmetric function of the base and so has no lifts to classify. The prize is not proved.

### 3.2.15 The fibre as a group of hyperbolic angles, the twisted cube, and the cofactor at `r = 2` `[P]`

**The hyperbolic form `[P]`.** Write `C(X) = E_S(−X²) = ∏ (1 − s_i X²)` for the base and, for a fibre point `εy`,
`Θ_ε(X) = Σ_i ε_i artanh(y_i X)`, an odd power series whose coefficients are the odd power sums
`q_j(ε) = Σ_i ε_i s_i^j y_i = p_(2j+1)(εy)`, `Θ_ε = Σ_j q_j X^(2j+1)/(2j+1)`. Then

    E_(εy)(X) = √C(X) · exp Θ_ε(X),      A = √C cosh Θ_ε,      X B = √C sinh Θ_ε,      A² − X² B² = C.

The Pell identity of the records is `cosh² − sinh² = 1`; the fibre is the set of `2^g` hyperbolic angles `Θ_ε`, and it is closed under
addition on agreeing coordinates: `exp(Θ_ε + Θ_ε') = E(εy|agree)(X)/E(εy|agree)(−X)`, `Θ_(−ε) = −Θ_ε`. The even power sums of a
fibre point are base quantities, `p_(2k)(εy) = p_k(S)`; the odd ones are the fibre coordinates `q_j`. By Newton, `e_r(εy)` is a fixed
polynomial in `q_0, …, q_(⌊(r−1)/2⌋)` with coefficients in the base: `e_1 = q_0`, `2 e_2 = q_0² − P_1`,
`6 e_3 = q_0³ − 3 q_0 P_1 + 2 q_1`, `24 e_4 = q_0⁴ − 6 q_0² P_1 + 3 P_1² + 8 q_0 q_1 − 6 P_2` with `P_k = p_k(S)`, and the recursion
`(r+1) e_(r+1) = Σ_k q_k e_(r−2k) − Σ_k P_(k+1) e_(r−2k−1)`. So `(K1)` says: on the fibre, the odd power sums never satisfy any of
these base-coefficient relations. Fibre averages: `2^(−g) Σ_ε exp Θ_ε = 1/√C` (so the average of `E_(εy)` is `1`) and
`2^(−g) Σ_ε exp 2Θ_ε = E_S(X²)/E_S(−X²)` (so the average of `E_(εy)²` is `E_S(X²)`, the second-moment identity of §3.2.14).

**The cofactor at `r = 2` `[P]`.** `2 e_2(εy) = q_0(ε)² − e_1(S)`, hence

    R_2(S) = 2^(−2^g) · Q_S(e_1(S))²,      Q_S(T) = ∏_(ε mod ±) (T − (Σ_i ε_i √s_i)²),

where `Q_S(T²) = ∏_ε (T − Σ ε_i √s_i)` is the Swinnerton-Dyer polynomial of the base, the norm form of a sum of square roots. So a record
`e_2` vanishes on the fibre iff the base record `e_1(S)` is the square of a signed sum of square roots of `S`, the Pythagorean condition
`(Σ ε_i y_i)² = Σ y_i²`. Check at `g = 2`: `Q_S(s_1 + s_2) = −4 s_1 s_2`, `R_2 = s_1² s_2²`. The layer `e_2` of the corpus is the
statement that a signed sum of distinct 2-power roots of unity never squares to the sum of their squares.

**The norm forms of the base `[P]` for `g ≤ 4`.** With `e_k = e_k(S)`: `R_1 = e_1² − 4e_2` at `g = 2`; `R_1 = (e_1² − 4e_2)²` at
`g = 3` (Heron); `R_1 = (e_1² − 4e_2)² − 64 e_4` at `g = 4` (checked at `S = (1,1,1,1)`, `(1,1,4,4)`, `(1,4,9,16)`, all zero as they
must be). The last is a difference of two squares over the half-fibre ring `Z[ζ_M][√e_4]`, `e_4 = (y_1 y_2 y_3 y_4)²`: the fibre norms
factor along the subgroup lattice of the sign group, each factor a norm from a smaller Kummer extension. That is the structure the
cofactor formula for general `r` has to follow.

**The twisted cube `[P]`.** In the monomial basis `y_U`, `U ⊂ [g]`, multiplication by `e_r(y)` has matrix
`M_r[U,V] = s_(U∖V)` if `|U Δ V| = r`, else `0`: the distance-`r` adjacency operator of the `g`-cube, twisted by the base. Its
eigenvalues are the fibre values `e_r(εy)` and `R_r(S) = det M_r`. At the collapsed base `S = (1, …, 1)` the eigenvalues are the
Krawtchouk values `K_r(k; g)` with multiplicity `C(g, k)`, whose integer zeros are Lloyd's theorem and an open problem in general; the
collapsed base is the deepest point of the diagonal, where every fibre point is a multiset of `±1`. `(K1)` is the statement that the
twist by a base of distinct 2-power roots of unity moves every Krawtchouk zero off `0`: the diagonal is where the zeros live, and
distinctness is what resolves them. The prize is not proved.

### 3.2.16 Ratio rigidity: the exact equivalent of `(K1)`, and the mirror theorem `[P]`

**The one-step form `[P]`.** For any `G'` and `x`, `e_r(G' ∪ {x}) = e_r(G') + x e_(r−1)(G')`. So a pair-free `G = G' ∪ {x}` has
`e_r(G) = 0` iff `x = −e_r(G')/e_(r−1)(G')`. Hence, by induction on `g`,

    (K1)  ⟺  (RR) for every pair-free G' and every r: if e_r(G')/e_(r−1)(G') is a root of unity, it lies in ±G'.

(If the ratio is `ω ∈ μ_N ∖ ±G'`, then `G' ∪ {−ω}` is pair-free with a vanishing record; if `ω ∈ ±G'`, adding `−ω` repeats a point or
creates a pair.) By Kronecker, "the ratio is a root of unity" is the same as "the two consecutive records have the same absolute value
at every embedding", a statement with no roots of unity in it. `(RR)` has no families: it asks where, on a pair-free set, two
consecutive records can have equal size at all places.

**The mirror theorem `[P]`.** Let `G` be mirror-symmetric, `G = c/G` for some `c ∈ μ_N`. Then `∏_(x∈G)(1 + (c/x)X) = E_G(X)` gives
the palindromic law `e_r(G) = c^r e_(g−r)(G)/e_g(G)` for all `r`. If moreover `G` is pair-free of odd size `g = 2r − 1`, the mirror has
exactly one fixed point `x_f ∈ G` (the two square roots of `c` are antipodal), `e_g = c^(r−1) x_f`, and

    e_r(G) / e_(r−1)(G) = c / x_f = x_f  ∈ G.

So the middle ratio of an odd mirror-symmetric pair-free set is a root of unity, namely the fixed point of the mirror, and the unique
point whose addition kills the record is its antipode `−x_f`. This is the whole content of the mirror ties of the structured theorem
in one line, and it is exactly the case `(RR)` allows. For an arc `A_n` the ratio `ζ^(r−1)[n−r+1]_ζ/[r]_ζ` is a root of unity iff
`n − r + 1 ≡ ±r (mod N)`, precisely iff `n + 1 = 2r`, the mirror case; no other arc ratio is torsion.

**The closing statement `[C]`.** Strong ratio rigidity: for pair-free `G ⊂ μ_(2^K)`, `e_r(G)/e_(r−1)(G)` is a root of unity only when
`G` is mirror-symmetric of size `2r − 1`, and then it is the fixed point. This is `(K1)` plus a converse, a rigidity theorem of
Kronecker type one level up: a torsion ratio of consecutive records forces a symmetry of the set, as unit-modulus conjugates force
torsion. It is the statement a closing proof of `(K1)` would prove, and the first thing to test, since a single non-mirror torsion
ratio at `N = 16` or `32` would show that the mechanism is not symmetry alone. The prize is not proved.

### 3.2.17 Two measurements: the no-tie lemma is false, and torsion ratios live only at complementary positions `[M]` + `[P]`

**(NT) of §3.2.13 is retracted `[X]`.** Exhaustive at `N = 16` (6 560 sets) and `N = 32` (all 43 046 720 pair-free sets, every `r`),
sampled at `N = 64` (133 537 sets plus 59 665 arc unions), exact arithmetic (experiment agent, scratch `nt_notie/`): the twisted
convolution identity holds everywhere and `e_r ≠ 0` everywhere, but the minimal-valuation terms of the convolution cancel exactly in
128 (`N=16`), 156 160 (`N=32`) and 151 (`N=64`) cases, and in a quarter of all tied cases the excess exceeds the twist separation; when
the tie cancels, finiteness comes from the untied terms. So the mechanism of `(K1)` is not dominance of a term in any rung-indexed
expansion; the valuation of a record is a global quantity. Smallest instance: `B = {3, 4, 6, 15} ⊂ Z/16`, `r = 2`, two tied terms
`ζ² , −ζ²` cancel, the untied term has valuation 6. Maximal depth `v_π(e_r(G))`: `8 = M` at `N = 16` (`g = 6`), `30 < 2M` at `N = 32`
(`g = 10`), `64 = 2M` at `N = 64` (`g = 30`, `r = 15`, `B = {15, …, 45} ∖ {30}`, the 31-arc without its midpoint, a fixed-point-free
mirror-symmetric set), so records of pair-free sets are divisible by 4 from `N = 64` on; depth `≥ M` always comes with two `r`-subsets
of equal integer exponent sum, but pigeonhole forces that in almost every case, so it is not a criterion.

**Ratio rigidity, measured `[M]`.** Exhaustive at `N = 16, 32`, sampled at `64` (scratch `rr/`): every torsion ratio
`e_r(G)/e_(r−1)(G) ∈ μ_N` on a pair-free set has (i) `g = 2r − 1`, a middle ratio, never otherwise, at even `g` none at all; (ii) the
root of unity in `G`, never in `−G`, never outside; (iii) the set mirror-symmetric with the ratio its fixed point, except for exactly four
affine orbits at `N = 32`, `g = 9`, `r = 5` (`2048` sets): `G = C ∪ {ω}` with `C` one of the two charge cores of size 8
(`{0,1,2,3,4,6,8,13}`, `{0,2,3,5,10,11,14,17}`) and `ω² = e_5(C)/e_3(C)` their pinned ratio. Counts at `N = 32` by `g = 3, 5, …, 15`:
`448, 2688, 8960, 19968, 21504, 14336, 4096`, of which non-mirror only the `2048` at `g = 9`.

**The law behind (i) `[P]` for the position, `[C]` for the exclusion.** Complex conjugation is inversion, `e_r(G^(−1)) = conj(e_r(G))`,
and `e_(g−r)(G) = e_g(G) · conj(e_r(G))`. Hence `e_r/e_(g−r) = (e_r/conj(e_r))/e_g` is a root of unity iff the record `e_r` lies on one
of the `2N` rational lines `R · μ_(2N)` through the origin. A torsion ratio between consecutive records at `g = 2r − 1` is this
statement for the middle record; a torsion ratio at any other pair of positions `(r, r')` would be equality of `|e_r|` and `|e_r'|` at
every place, archimedean and finite, which never occurs in the data. So the step `g → g + 1` of `(K1)` is exactly: **the middle record
of an odd pair-free set lies on a rational line only if the line's root of unity is a point of the set**, and the two ways it happens are
the two mechanisms of the structured theorem, a mirror (the fixed point, §3.2.16) and a charge core (the pinned ratio). Torsion ratios
at non-complementary positions would give two vanishing records at once in `G ∪ {−ω}`, the two-record situation of §3.2.11.

**Status.** `(K1)` is confirmed exhaustively to `N = 32` by both measurements; the rung-indexed route is closed; the closing statement
is the rational-line law for the middle record, whose two known sources are symmetries. The prize is not proved.

### 3.2.18 The two exact targets: the complementarity law and the middle record as a cosine sum `[P]` reductions, `[C]` targets

**Complement symmetry `[P]`.** `e_(g−r)(G) = e_g(G) · e_r(G^(−1)) = e_g · conj(e_r)` at the identity embedding, and the same at every
embedding. So complementary records always have equal size at every place, archimedean and finite, and a zero record always comes
with its complement: a zero of a set of size `g'` at `r ≠ g'/2` is two zeros.

**The reduction `[P]`.** Write `(CL)` for the complementarity law: *two consecutive records of a pair-free set have equal size at every
place only if they are complementary, `r − 1 = g − r`*; and `(RR_mid)` for: *if the middle record of an odd pair-free set lies on a
rational line, the ratio `e_r/e_(r−1)` is a point of the set*. Then

    (K1)  ⟺  (CL) + (RR_mid).

Proof. A zero of a pair-free `G'` at `r ≠ g'/2`: remove any point `x`; the ratio `e_r/e_(r−1)` of `G' ∖ x` is the root of unity `−x`,
at positions that are not complementary since `g' ≠ 2r`; `(CL)` forbids it (a torsion ratio is a unit with all conjugates of modulus one,
so equality of sizes at every place). A zero at `r = g'/2`: remove any `x`; `G' ∖ x` is odd with a torsion middle ratio `−x`;
`(RR_mid)` puts `−x` in `G' ∖ x`, so `G'` has the pair `{x, −x}`. Conversely `(K1)` gives both by the one-step identity. `(CL)` is
measured with no exception and no near miss at `N ≤ 32` exhaustively (§3.2.17: torsion consecutive ratios occur only at `g = 2r − 1`);
`(RR_mid)` holds there with the two sources mirror and charge core.

**The middle record of an even set is a cosine sum `[P]`.** Let `|G| = 2r`, `x_i = e^(iθ_i)`, and for a balanced bipartition
`T ⊔ T^c` of `G` let `D(T) = Σ_T θ − Σ_(T^c) θ` be its angular dipole, a rotation-invariant quantity. Then

    e_r(G) = e_g^(1/2) · Σ_({T, T^c}) 2 cos(D(T)/2),        e_g^(1/2) = e^(i Σ θ_i / 2),

so the middle record is a root of unity times a totally real algebraic integer of `Q(ζ_(2N))^+`, the sum over the `C(2r, r)/2`
bipartitions of the cosine of half the dipole. The dipoles are lattice angles, `D(T)/2 ∈ (π/N) Z`, and the numbers `2 cos(πκ/N)`,
`0 ≤ κ < M`, are a `Z`-basis of `Z[ζ_(2N)]^+` (they are the Chebyshev polynomials of `2cos(π/N)`), while `cos(π(κ+N)/N) = −cos(πκ/N)`
and `cos(π/2) = 0`. Hence the real Lam–Leung law: *the middle record of an even set vanishes iff the dipole distribution of its balanced
bipartitions is balanced class by class*, `#{T : D(T)/2 ≡ ±κ (2N)} = #{T : D(T)/2 ≡ ±κ + N (2N)}` for every `κ < M`. This is the
sheet-balance form of §3.2.11 in the coordinates where complement symmetry is built in: every term is already paired with its
complement, and the only relations among the terms are the sign flips `cos(θ + π) = −cos θ`. The pair mechanism in these coordinates:
a pair `{x, −x} ⊂ G` matches each bipartition with the one obtained by swapping the pair, which changes the dipole by `±2π`, hence
the sign of the cosine; the matching is fixed-point-free, so the sum vanishes. `(K1_even-mid)` says that no other involution of the
bipartitions of a pair-free set shifts every dipole by an odd multiple of `π`.

**What the closing proof now has to be.** Two rigidity statements about sizes of records at all places, `(CL)` and `(RR_mid)`, or one
statement about the dipole distribution of balanced bipartitions. Neither is a congruence, neither is a dominance, and neither is
indexed by a rung. The prize is not proved.

### 3.2.19 The two-point law: an involution of the line, the circle lemma, and phases as ideals `[P]`

**Two-point extensions `[P]`.** For any `G''` with `e_(r−2)(G'') ≠ 0` put `α = e_(r−1)(G'')/e_(r−2)(G'')`, `β = e_r(G'')/e_(r−2)(G'')`. Then

    e_r(G'' ∪ {x, y}) = 0   ⟺   xy + α(x + y) + β = 0   ⟺   (x + α)(y + α) = α² − β   ⟺   y = μ(x) := −(αx + β)/(x + α).

`μ` is a Möbius map of trace zero, hence an involution of the projective line; its fixed points are `−α ± √(α² − β)`; its antipodal
solutions `y = −x` are `x² = β`, the pinned ratio of the charge mechanism. The zeros of a record are therefore described, two points
at a time, by one involution of `P¹` attached to three consecutive records of the rest, and a zero set `G` at position `r` is a set every
two of whose points are exchanged by the involution of the other `g − 2`.

**The circle lemma `[P]`.** For `x` on the unit circle, `μ(x)` is on the unit circle iff `|αx + β| = |x + α|`, that is

    |e_r|² − |e_(r−2)|² + 2 Re(H_r x) = 0,        H_r(G'') := e_(r−1) conj(e_r) − conj(e_(r−1)) e_(r−2),

a line in the `x`-plane. Hence: if `H_r(G'') ≠ 0`, at most two points of the unit circle are sent to the unit circle, forming at most
one unordered pair `{x, μ(x)}`; if `H_r = 0` then `|e_r| = |e_(r−2)|` follows and `μ` preserves the circle, so every `x` on it has
`μ(x)` on it. At the even middle, `|G''| = 2r − 2`, complement symmetry gives `e_(r−2) = e_(g'') conj(e_r)` and
`e_(r−1) = e_(g'') conj(e_(r−1))`, so `H_r = 0` identically: the middle zeros of even sets come in one-parameter circle families, and
torsion is a question of which points of `μ_N` the involution keeps in `μ_N` (a Möbius map not in the dihedral group `x ↦ ηx^(±1)` keeps
only finitely many). Off the middle, `H_r ≠ 0` generically and a two-point zero extension on the circle is unique if it exists at all:
this is why `(CL)` shows no near miss in the data while `(RR_mid)` has whole families (mirror: `μ(x) = c/x` keeps all of `μ_N`).

**Phases are ideals `[P]`.** For `0 ≠ z ∈ Z[ζ_N]`, `z/conj(z)` has modulus one at every archimedean place, so by Kronecker it is a root
of unity iff it is an algebraic integer, iff `(z) = (conj z)` as ideals, iff `v_𝔭(z) = v_(conj 𝔭)(z)` for every prime `𝔭`. The prime
above 2 is conjugation-stable; a prime `𝔩_a = (ℓ, ζ − a)`, `ℓ ≡ 1 (N)`, has conjugate `𝔩_(a^(−1))`, and `e_r(G) mod 𝔩_a` is the
record of the reduced set `{a^(b_i)} ⊂ F_ℓ`. Since `e_(g−r)(G) = e_g conj(e_r(G))`, the ideal `(e_r(G))` is conjugation-stable iff
`e_r` and `e_(g−r)` have equal valuation at every finite prime. So every "rational line" statement of §3.2.17–18 is an exact statement
about valuations of records at finite primes, and the base conjecture reads: **(i) off the middle, two consecutive records of a pair-free
set never generate the same ideal while having equal archimedean sizes; (ii) at the odd middle, if `e_r` and `e_(r−1) = e_(g−r)`
generate the same ideal, the resulting root of unity `e_r/e_(r−1)` is a point of the set.** At an inert prime `ℓ ≡ −1 (N)`, where
Frobenius is complex conjugation and the residue field is `F_(ℓ²)`, the hypothesis of (ii) says the residue of the middle record lies in
the subgroup `μ_((ℓ−1)N)` of index `(ℓ+1)/N`, a power-residue condition; the mirror sets satisfy it identically because
`e_r = x_f e_g conj(e_r)` there.

**Status.** Three exact structures, no proof: the involution describes all zeros two points at a time; off the middle the circle lemma
makes a zero extension rigid; and the obstruction in every case is the equality of valuations of two records at all finite primes. The
prize is not proved.

### 3.2.20 Corrections and three exact forms: angle doubling on the dipole distribution, the Hankel inversion, the rotation sum `[P]`

**Correction to §3.2.18 `[X]`.** The sentence "the matching is fixed-point-free, so the sum vanishes" is wrong for `r ≥ 2`. The swap
involution of a pair `{x, −x} ⊂ G` is fixed-point-free only on the bipartitions that separate the pair; those cancel, and what remains
is the fold identity `e_r(G) = e_r(G') − x² e_(r−2)(G')`, `G' = G ∖ {x, −x}`, which vanishes only under the further pinned-ratio
condition `e_r(G') = x² e_(r−2)(G')`. Check: `G = {x, −x, y, z}` has `e_2 = yz − x² ≠ 0`. A single pair does not kill a middle
record; a pair plus a pinned ratio does (the charge), and a mirror of odd size plus the antipode of its fixed point does (§3.2.16).

**Angle doubling `[P]`.** For `|G| = 2r` with integer exponents `b_i` and dipoles `d(T) = Σ_T b − Σ_(T^c) b` over the `r`-subsets `T`,
let `n(d) = #{T : d(T) ≡ d (mod 2N)}`, the dipole distribution on `Z/2N`, symmetric and supported on one parity class. Then for every
rung `j = 0, 1, …, K`

    e_r(G^(2^j)) = e_g(G)^(2^(j−1)) · Σ_T ζ_(2N)^(2^j d(T)) = e_g^(2^(j−1)) · n̂(2^j),

the Fourier transform of one fixed combinatorial object at the frequencies `2^j`. At `j = K` the right side is `± C(2r, r)`; at `j = 0`
it is the top record. The fold tower acting on a set is angle doubling acting on its dipole distribution, and the base conjecture at the
even middle says the top character `n̂(1)` is nonzero when `G` is pair-free, equivalently `n` is not `N`-periodic. This is the
sheet-balance form once more, now with the whole tower in one line.

**The Hankel inversion `[P]`.** With `m = −e_(r−1)(G'')/e_(r−2)(G'')` and `Δ_r = e_(r−1)² − e_r e_(r−2)`, the two-point law reads

    e_r(G'' ∪ {x, y}) = 0   ⟺   (x − m)(y − m) = Δ_r / e_(r−2)²,

an inversion centred at the Newton midpoint `m` with radius² the Turán determinant of three consecutive records; equivalently `x, y` are
harmonic conjugates with respect to the two roots `(−e_(r−1) ± √Δ_r)/e_(r−2)` of `e_(r−2) t² + 2 e_(r−1) t + e_r = 0`, the condition
`e_r(G'' ∪ {t, t}) = 0` for a double point. The mirror is the case `m = 0`, impossible for pair-free `G''` since `e_(r−1)(G'') ≠ 0` by
induction, so for pair-free `G''` the inversion is never centred at the origin. At the even middle the inversion preserves the unit circle
and is of hyperbolic type (two fixed points on the circle) iff `|e_(r−1)(G'')| ≤ |e_(r−2)(G'')|`, of elliptic type (a half-turn about an
interior point, no fixed point on the circle) iff the middle record of `G''` dominates its neighbours.

**The rotation sum `[P]`.** For any `G` and `r`, from `e_r = N^(−1) Σ_c ζ^(−rc) E_G(ζ^c)` and `1 + ζ^a = ζ_(2N)^a · 2cos(πa/N)`,

    e_r(G) = (ζ_(2N)^(b(G)) / N) · Σ_(c ∈ Z/N) ζ_N^((g/2 − r) c) · W(c),        W(c) = ∏_(i=1)^g 2 cos(π (b_i + c)/N) ∈ R.

So the records of `G` are the discrete Fourier transform of the real sequence `W` of cosine products over the `N` lattice rotations of
`G`, and the middle record of an even set is the plain sum `Σ_c W(c)`. `W` vanishes exactly at the `g` rotations `c ∈ M − B`, has sign
`(−1)^(#(ζ^c G in the open left half-plane))`, and is band-limited to `g + 1` frequencies: as a trigonometric polynomial of degree `g/2`
it has the maximal number `g` of real zeros, all at lattice points, a pair-free set of them. Real-rootedness alone allows vanishing
coefficients (`sin(rφ)`), whose zero sets are the coset structures; the arithmetic of the lattice zero set is what the base conjecture
is about.

**Status.** The base conjecture now has four equivalent exact forms with no families in them: dipole distribution not `N`-periodic;
no torsion harmonic pair for the Hankel quadratic of a pair-free set off the trivial ones; the rotation sum of cosine products nonzero;
equal ideals of consecutive records only at the mirror and charge configurations. None is proved. The prize is not proved.

### 3.2.21 The Frégier point: every zero of the even middle is a chord through one point `[P]`, and the corpus cross-references

**What the corpus already had.** The circle lemma of §3.2.19 is in the orthocentre note (§252, geometry lane G27, reviewer R14),
where it refuted `(Inv)`, "no record-ratio involution has three incidences off the dihedral cases": a Möbius involution with three
incidences on the unit circle is real, hence the Frégier involution of a point, and three incidences are three concurrent chords, whose
census (Theorem O) contains the altitude family (orthocentres `a + b + c` of lattice triangles, chords `{a, −bc/a}`) and the mirror
family. The one-point and two-point shift recursions are §169 of the round note ("a Littlewood–Offord problem on a conic"). The
endgame shape of every closed layer is one mechanism (round note audit): the pair equations plus duality force a symmetric function of
a half to have unit modulus at every place, Kronecker makes it a root of unity, and pair-freeness computes its coordinate norm above 1;
it fires when a half's record is a unit (`j = 3`, the split `(3,6)`), not when both halves have size `≥ 4`. `(TOE)`, nonvanishing of
all Toeplitz minors of records, is refuted by a parity-imbalance rectangle, but its `Q = 2` cells need `|G| ≥ M − 1`, so the Turán
determinant `Δ_r` of §3.2.20 is unconstrained by that refutation for smaller sets. Archimedean positivity is TERMINAL (vanishing middle
hafnians on real lines). The two-lemma shape (dominant term after one Frobenius layer) is REFUTED, matching §3.2.17.

**The Frégier point `[P]`.** Let `|G''| = 2r − 2` be pair-free, so the involution `μ` of §3.2.19 preserves the unit circle. A projective
involution of a conic is the Frégier involution of a point: its pairs are the chords through one point `P`. Writing the chord through
`x, y` on the unit circle as `z + xy · conj(z) = x + y` and substituting `x + y = −(xy + β)/α` gives, for all `xy` at once,

    P = −β/α = −e_r(G'')/e_(r−1)(G''),

the consistency condition `conj(P) = −1/α` being exactly `β = α/conj(α)`, the circle-preserving condition. So:

* the one-point zero of `e_r` is the point `P` itself (`e_r(G'' ∪ {x}) = 0 ⟺ x = P`);
* the two-point zeros of `e_r` are exactly the chords of the unit circle through `P`;
* the antipodal solution `x² = β` is the diameter through `P` (`P` lies on the ray of `−√β`, since `α/√β` is real);
* the mirror family is `P = ∞` (parallel chords), excluded for pair-free `G''` because `e_(r−1)(G'') ≠ 0`;
* `P` is on the circle iff `|e_(r−1)(G'')| = |e_(r−2)(G'')|` (then `Δ_r = 0`, the map degenerates to the constant `P`), and
  `P ∈ μ_N` is a torsion ratio at non-complementary positions, which `(CL)` forbids.

For a fixed-point-free mirror set `G''` the point `P` lies on the diameter through the mirror's fixed directions `±x_f` (because
`e_k ∈ x_f^k R` for every `k`), and the diameter gives the mirror zero `G'' ∪ {x_f, −x_f}`; the mirror pairs `{x, c/x}` themselves are
not zeros.

**The chord form of the base conjecture `[P]` equivalence.** `(K1)` at the even middle, size `2r`, is the statement

    for pair-free G'' of size 2r − 2, the point P(G'') = −e_r(G'')/e_(r−1)(G'') lies on no chord of the N-gon
    whose two endpoints both avoid ±G'' and are not antipodal with x² = β.

A lattice chord `{ζ^a, ζ^b}` with `a + b ≡ s` is one of the parallel family perpendicular to `ζ_(2N)^s`, so `P` is on it iff its
projection on that direction is a lattice cosine: `Re(P ζ_(2N)^(−s)) = cos(π(a − b)/N)`. Clearing denominators, with `k = a − b`:

    e_r conj(e_(r−1)) ζ_(2N)^(−s) + conj(e_r) e_(r−1) ζ_(2N)^(s) + e_(r−1) conj(e_(r−1)) (ζ_(2N)^k + ζ_(2N)^(−k)) = 0,

a vanishing sum of `2 C(g'', r) C(g'', r−1) + 2 C(g'', r−1)²` roots of unity of order `2N`, to which Lam–Leung applies: the terms
`ζ^(b(T) − b(T'))ζ_(2N)^(∓s)` and `ζ^(b(T') − b(T''))ζ_(2N)^(±k)` must match into antipodal pairs. This is the base conjecture written
on `G''` alone, with two integer parameters `s, k` in place of the two added points. The structured solutions are: `k ≡ M` with the
chord a diameter (the charge), and chords with an endpoint in `±G''`. Poonen–Rubinstein's classification of concurrent diagonals of
the regular `N`-gon (via Conway–Jones on vanishing sums of roots of unity) is the classification of points on *several* lattice chords;
the base conjecture needs the finer statement that the specific points `P(G'')` are on *none*. The prize is not proved.

### 3.2.22 The Frégier sequence, the Blaschke step, the mirror reduction to cosine coordinates, and a uniform theorem at size 6 `[P]`

**The Frégier sequence `[P]`.** For a set `A` of size `n` put `P_k(A) = −e_k(A)/e_(k−1)(A)`, `k = 1, …, n`. Then
`e_k(A) = (−1)^k P_1 P_2 ⋯ P_k`, complement symmetry reads `P_(n+1−k) = 1/conj(P_k)` (the sequence is symmetric under inversion in
the unit circle; for odd `n` the middle point lies on the circle), and adding a point `z` updates every level by one rule,

    P_k(A ∪ {z}) = P_(k−1)(A) · (P_k(A) − z) / (P_(k−1)(A) − z).

`(K1)` says that for pair-free sets no `P_k` is ever `0` or `∞`: the point added never coincides with a current Frégier point
(`P_k(A ∪ z) = 0 ⟺ z = P_k(A)`, `= ∞ ⟺ z = P_(k−1)(A)`).

**The Blaschke step `[P]`.** For even `A` with central pair `Q = P_(n/2+1)(A)`, `P_(n/2)(A) = 1/conj(Q)`, the new middle point of
`A ∪ {w}` is

    P_mid(A ∪ {w}) = (Q − w)/(1 − conj(Q) w) = −B_Q(w),

minus the Blaschke factor with zero at `Q`, a hyperbolic isometry of the disc; and by the chord equation `z + wy conj(z) = w + y` the
second endpoint of the chord through `Q` and `w` is exactly `−B_Q(w)`. So the Frégier involution of §3.2.21 on the circle is
`w ↦ −B_Q(w)`, its fixed points are `w² = β` (the charge), and `(K1)` at the even middle says: for `w ∈ μ_N ∖ ±A`, `−B_Q(w) ∈ μ_N` only
when `−B_Q(w) = −w` or `−B_Q(w) ∈ ±A`.

**Cosine coordinates for mirror-symmetric sets `[P]`.** Let `G = c/G`, `c = e^(iφ_c)`, `|G| = 2r`, pair-free, hence fixed-point-free
with `r` mirror pairs `{x_i, c/x_i}`. Put `γ_i = cos(θ_i − φ_c/2) ∈ R`, a lattice cosine (`θ_i − φ_c/2 ∈ (π/N)Z`). Then
`(1 + x_i X)(1 + cX/x_i) = 1 + 2c^(1/2) γ_i X + cX²`, and with `Y = c^(1/2)X + c^(−1/2)X^(−1)`,

    E_G(X) = (c^(1/2) X)^r ∏_i (Y + 2γ_i),      e_r(G) = c^(r/2) · ⟨∏_i (2cos ψ + 2γ_i)⟩_ψ = c^(r/2) Σ_(j even) 2^(r−j) C(j, j/2) e_(r−j)(γ),

the mean over the circle of a product of `r` shifted cosines: the records of a mirror set are the cosine-moment transform of the
elementary symmetric functions of its cosine coordinates (the real Pell/Chebyshev form of the campaign). In these coordinates
*pair-free* is exactly: `γ_i ∉ {0, ±1}` and `|γ_i|` pairwise distinct (`γ_i = 0` is `x_i = −c/x_i`, `|γ_i| = |γ_j|` is `x_j = −x_i`
or `x_j = −c/x_i`, `γ_i = ±1` is a fixed point). For a general set, pairing its `2r` points arbitrarily gives
`W(φ) = ∏_k (2cos(φ + m_k) + 2γ_k)` with `m_k` the pair midpoints and `γ_k` the cosine of the half-separation; the mirror case is
`m_k` all equal, and then the midpoint sums of balanced sign patterns collapse to `0` and the `C(2r, r)` bipartitions fall into words
with weights `C(j, j/2)`.

**Theorem (mirror sets of size 6) `[P]`, uniform in `N`.** A pair-free mirror-symmetric subset of `μ_(2^K)` of size 6 has
`e_3 ≠ 0`. Proof. `e_3 = 4c^(3/2) (2γ_1γ_2γ_3 + γ_1 + γ_2 + γ_3)`, and with `A = e^(ia_1)`, `B = e^(ia_2)`, `C = e^(ia_3)`
(`γ_i = cos a_i`), `8γ_1γ_2γ_3 + 4(γ_1+γ_2+γ_3) = Σ_(ε ∈ {±1}³) A^(ε_1) B^(ε_2) C^(ε_3) + 2 Σ_(U ∈ {A,B,C}) (U + U^(−1))`, a sum of
20 roots of unity of 2-power order. By Lam–Leung it vanishes only if the multiset is a union of antipodal pairs. The element `A`
has multiplicity at least 2. Its antipode `−A` is not `A^(−1)` (that is `cos a_1 = 0`), not `B^(±1)` or `C^(±1)` (that is
`|γ_1| = |γ_2|` or `|γ_1| = |γ_3|`), not `A B^(±1) C^(±1)` (that is `|γ_2| = |γ_3|`), so it can only be `A^(−1) B^(ε_2) C^(ε_3)`,
and two different `(ε_2, ε_3)` would give `B^(±2) = 1`, `C^(±2) = 1` or `(BC^(±1))^(±2) = 1`, each excluded. Hence `−A` has
multiplicity at most 1, the multiset is not balanced, and `e_3 ≠ 0`. ∎ The same computation shows that the only solutions of
`2γ_1γ_2γ_3 + γ_1 + γ_2 + γ_3 = 0` in lattice cosines are the paired ones, which is `(K1)` at size 6 on the mirror class for every `N`.

**What the proof used, and why it does not extend as it stands.** The symmetry collapsed the `C(6,3) = 20` bipartitions into words of
length 3 (weight 1) and length 1 (weight 2); Lam–Leung then compares multiplicities of an element and its antipode, and the weight
imbalance between word lengths is the obstruction. For general `r` the mirror system is
`2^r F_r = Σ_(j even) C(j, j/2) Σ_(|S| = r−j) Σ_(ε) e^(i Σ_S ε a)`, with weights `1, 2, 6, 20, …`, and from `r = 4` on the heaviest
weight can be matched by several lighter words, so the argument needs the coincidence structure of the words. For a set with no
symmetry every bipartition is its own word with weight 1 and no imbalance exists at all; that is the precise sense in which the general
case is harder than every symmetric case, and the reason the Klein configurations (two pairs with one midpoint) are the first
non-mirror structures to appear in the alphabet law of §4. The prize is not proved.

### 3.2.23 Measurement: the circle lemma is sharp and the complementarity law is archimedean `[M]`

Experiment agent, scratch `ci_circle/`, exact arithmetic, `N = 16` and `32` exhaustive (all pair-free sets), `N = 64` sampled
(`10^5`). Three results.

* **`H_r` vanishes only at the even middle.** `H_r = (e_(r−1) e_(g−r) − e_(g−r+1) e_(r−2))/e_g` is `0` in every one of the
  `21 523 360` even-middle cases at `N = 32` and in none of the off-middle cases at any `N`. So off the middle the two-point zero
  extension of a pair-free set is rigid (at most one chord of the circle), and at the middle it is always a Frégier family.
* **Ideal equality without torsion exists, archimedean equality never.** At non-complementary consecutive positions,
  `(e_r) = (e_(r−1))` as ideals happens (`31 808` of about `4·10^8` positions at `N = 32`, mostly unit pairs, some with norm up to
  `4096`, e.g. the arc `{0, …, 8}` at `r = 3`), but in none of them is `|e_r| = |e_(r−1)|`, and the torsion ratio `e_r/e_(r−1) ∈ μ_N`
  never occurs off the complementary position. Since `|e_r|² − |e_(r−1)|² = e_r conj(e_r) − e_(r−1) conj(e_(r−1))` is an algebraic
  number, equality at one embedding is equality at all; so the content of `(CL)` is archimedean: *two consecutive records of a
  pair-free set never have the same modulus unless they are complementary*. For arcs this is the strict monotonicity of `sin` on
  `(0, π/2)`, since `|e_r/e_(r−1)| = sin(π(n−r+1)/N)/sin(πr/N)`.
* **Torsion pairs at the even middle.** Every torsion pair `(x, μ(x))`, `μ(x) ≠ −x`, of the involution of a pair-free set of size
  `2r − 2` has `x` or `μ(x)` in `G ∪ −G` (all `21 523 360` cases at `N = 32`), which is `(K1)` at size `2r` in the chord form of
  §3.2.21. Pairs per set at `N = 32`: `0` for `96%` of sets, at most `6` against `N − 2` for a dihedral involution: the Frégier
  involution of a pair-free set is far from dihedral.

So the two targets of §3.2.18 now read: `(CL)` is the archimedean statement `|e_r| ≠ |e_(r−1)|` off the complementary position, with
the ideal half known to fail on its own; `(RR_mid)` is the chord statement above. The prize is not proved.

### 3.2.24 Two routes closed by measurement, and the base conjecture in Frégier form `[M]` + `[P]`

**Closed `[M]`.** (i) Fibre norms (scratch `fn_fibre/`): for `g ≤ 5` and every `1 ≤ r < g`, `R_r(S) = F_r(S)²` with `F_r` a single
irreducible polynomial over `Z` of degree `2^(g−2)` in each `s_i`, no discriminant factors for `g ≥ 3`; `F_1` is the Cayley–Menger
form at `g = 3` and an iterated resultant of Heron forms at `g = 4, 5`; the complement law is `R_(g−r)(S) = (∏s)^(2^(g−1)) R_r(1/S)`.
At `M = 8, 16` (all subsets) and `M = 32` (sampled) no fibre norm vanishes, `v(R_r(S)) ≥ 2^(g−1) κ(g,r)` with
`κ = min{k : C(g−k, r−k) odd}` attained for every `g < M`, and the valuation vector is determined by nothing short of the affine
orbit (not by size, pair count, gap multiset, 2-adic distances or tree shape). So the cofactor route of §3.2.14 is closed: there is
no product formula for the fibre norm, and `(K1)` cannot be read factor by factor. (ii) Coordinate norms (scratch `cn_arch/`):
`|e_r|² = |e_(r−1)|²` as algebraic numbers happens only at the complementary position (`0` exceptions at `N = 16, 32`, exhaustive),
but the coordinate norm `Q_k = (1/M) Σ_σ |e_k|_σ²` ties off the complementary position in `2 293 504` set-positions at `N = 32` and
`k ↦ Q_k` is not unimodal for `20–40%` of sets from `g = 10` on; `E[Q_k] = C(g, k)` exactly over the sign fibre. So `(CL)` is exact
and archimedean but does not follow from any mean-square counting.

**The base conjecture in Frégier form `[P]`.** With `P_k = −e_k/e_(k−1)` and `P_(g+1−k) = 1/conj(P_k)`,
`e_k e_(g−k)/(e_(k−1) e_(g−k+1)) = P_k conj(P_k) = |P_k|²`, so

    (CL)  ⟺  no Frégier point of a pair-free set lies on the unit circle, except the forced middle point of an odd set;
    (RR_mid)  ⟺  the middle Frégier point of an odd pair-free set is an algebraic integer only when it is the antipode of a point of the set.

For `(CL)`, adding `z` gives `|P_k(A ∪ z)| = |P_(k−1)(A)| · |P_k(A) − z| / |P_(k−1)(A) − z|`, so `|P_k(A ∪ z)| = 1` iff `z` lies on
the Apollonius circle of `(P_k(A), P_(k−1)(A))` with ratio `1/|P_(k−1)(A)|`; that circle is the unit circle exactly when the two points
are inverse in it, the central pair of an even `A` (the Blaschke step), and otherwise meets the unit circle in at most two points.
So off the centre at most two points of the circle can put a Frégier point on the circle, and `(CL)` says they are never lattice points
outside `±A`; all such intersection points lie in `Q(ζ_N)` with every conjugate of modulus one, so each is a root of unity iff it is an
algebraic integer. For `(RR_mid)`, `P_mid conj(P_mid) = 1` and conjugation preserves `π`, so `v_π(P_mid) = 0` always: **the prime
above 2 never decides the middle statement**; integrality of `P_mid` can fail only at odd primes `𝔩 ≠ conj(𝔩)`, i.e. `(RR_mid)`
says that for a non-symmetric odd pair-free set the finite-field zero set of the middle record is conjugation-asymmetric at some
odd prime. Equivalently: writing `e_r(A') = η ρ` whenever the middle record is real up to a phase `η ∈ μ_(2N)`, one has
`P_mid = −η²/e_g`, and the statement is `η²/e_g(A') ∈ A'`. By Lam–Leung, "real up to the phase `η`" means the `r`-subsets of `A'`
can be perfectly matched so that each matched pair has `y_T = −y_(T')` or `y_T y_(T') = η²`: internal antipodes or `η²`-mirror pairs
of subsets. The mirror set realises the second kind with `η² = c^r`, the charge core the first kind plus one point. The prize is not
proved.

### 3.2.25 The primes at the rungs: what each place of `Q(ζ_N)` can and cannot see of the base conjecture `[P]`

**The place above 2 is the tree.** `v_π(x − y) = 2^(v_2(b − b'))` for `x, y ∈ μ_N`: the 2-adic ultrametric on the set *is* the
fold tree, pair-free means no two points at the horizon distance `M`, and the records' depths are the subject of §3.2.13 and §3.2.17.
But `P_mid · conj(P_mid) = 1` and conjugation preserves `π`, so `v_π(P_mid) = 0`: **the 2-adic place is blind to `(RR_mid)`**. The
same holds for every statement of the form "a torsion ratio", because torsion ratios are units.

**An odd prime sits at a rung and is a fold-fibre rotation.** For an odd prime `ℓ`, put `j = v_2(ℓ − 1)` if `ℓ ≡ 1 (4)` and
`j = v_2(ℓ + 1)` composed with the mirror if `ℓ ≡ 3 (4)` (§6¾). The decomposition group is `D_ℓ = ⟨ℓ⟩ = 1 + 2^j Z/N` (times `−1` in the
mirror case), the residue field `F_(ℓ^f)` with `f = 2^(K−j)` contains `μ_N`, and Frobenius `x ↦ x^ℓ = x · ζ^(b(ℓ−1))` rotates each
fold fibre of depth `K − j`, so its orbits on `μ_N` are the fibres of `μ_N → μ_(2^j)`; the tower `F_ℓ ⊂ F_(ℓ²) ⊂ …` adds one rung per
squaring. The primes above `ℓ` are `𝔩_u`, `u ∈ (Z/N)^*/D_ℓ ≅ (Z/2^j)^*`, with `v_(𝔩_u)(e_r(A)) = v_𝔩(e_r(σ_u A))`: the valuations at
the rung-`j` primes are the vanishing orders, at one prime, of the records of the rung-`j` Galois conjugates of the set. Conjugation
acts as `u ↦ −u`; `𝔩_u = conj(𝔩_u)` iff `−1 ∈ D_ℓ` iff `ℓ ≡ −1 (mod N)`. So the **mirror primes `ℓ ≡ −1 (N)` are blind to `(RR_mid)`**
too, and every other odd prime can see it. No odd prime sees the tree: distinct roots of unity are distinct mod `𝔩`.

**What `(RR_mid)` says place by place.** `(e_r(A)) = (e_(r−1)(A))` for odd `A` ⟺ the ideal `(e_r(A))` is ambiguous,
`𝔟 = conj(𝔟)` ⟺ at every rung `j` and every non-mirror prime `ℓ` at that rung the asymmetry `a_ℓ(u) = v_(𝔩_u)(e_r) − v_(𝔩_(−u))(e_r)`
vanishes on `(Z/2^j)^*`. The rung-`j` relative norm `N_j(e_r) = N_(Q(ζ_N)/Q(ζ_(2^j)))(e_r(A)) ∈ Z[ζ_(2^j)]`, the record folded down to
rung `j` multiplicatively, sees the coarse-grained asymmetry `Σ_(u ≡ 1 (2^j)) a_ℓ(u)` at the completely split primes of the rung-`j`
field; at rung 2 it is a Gaussian integer and ambiguity means `N_2(e_r)` is real or imaginary up to powers of `1 + i`. The two middle
records of an odd set always have equal norms (`N(e_r) = ±N(e_(r−1))`), equal archimedean size at every embedding (`(CL)` is the
statement that this never happens elsewhere), and by the product formula equal total finite mass; `(RR_mid)` says the finite mass is
distributed asymmetrically between `𝔩` and `conj(𝔩)` at some non-mirror prime unless the set is a mirror or a charge core plus its
point. So the structured theorem's last statement is: **a non-symmetric odd pair-free set has, at some rung `j ≥ 2`, a prime at which
exactly one of its two middle records vanishes modulo the prime.** Ultrametricity at that prime is the whole content of "vanishes":
the record is a sum of `C(g, r)` units of `F_(ℓ^f)`, and `|e_r|_𝔩 < 1` is a cancellation, the accident of Conjecture B seen at a
single prime; the base conjecture asks for one accident at one prime that its conjugate does not share.

**What is missing, named.** Gauss sums have a rung formula: Stickelberger, in Gross–Koblitz form, gives `v_𝔩(g(χ^a))` as an `ℓ`-adic
digit sum, a carry count, and that formula is never conjugation-symmetric, which is why Gauss-sum ideals are never ambiguous. Records
have no multiplicative structure and no such formula, and that absence is exactly the gap: the experiment of task OP measures which
rung and which prime first witness the asymmetry, and a proof of `(RR_mid)` is a reason that some rung must. The prize is not proved.

### 3.2.26 The witness measured, and the square criterion: the middle statement is a statement about one integer `[M]` + `[P]`

**Measured (task OP, scratch `op_witness/`, exhaustive by affine orbits at `N = 16, 32`).** Every non-torsion odd pair-free set has
an odd prime at which exactly one of its two middle records vanishes; `2` is never a witness and `ℓ ≡ −1 (N)` is never a witness,
both as predicted in §3.2.25 (such `ℓ` do divide the norms, always to an even power). The witness is `≡ 1 (mod N)` in `96%` of sets at
`N = 32`, otherwise at a lower rung (`17, 15, 7, 3, 23 mod 32`), and it is the smallest odd prime of the norm in `99.2%` of sets; the
primes it skips are `≡ −1 (N)` or split primes with symmetric valuations, always squared. The odd part of `|N(e_r)|` is a single prime
power in every orbit at `N = 16` and has on average `1` to `2.2` distinct prime factors at `N = 32`, often a single large prime
(`≈ 2^60` at `g = 15`), so a witness below `N²` exists in only `42%` of sets: the witness is not small, it is *structural*.

**The square criterion `[P]`.** Let `𝔟 = (e_r(A))` for odd pair-free `A`. If `𝔟` is ambiguous, `𝔟 = conj(𝔟)`, then its prime
factorisation pairs every non-self-conjugate prime with its conjugate, and the self-conjugate primes are `π` (norm `2`) and the primes
above `ℓ ≡ −1 (N)` (norm `ℓ²`). Taking norms,

    (e_r(A)) ambiguous   ⟹   |N(e_r(A))| = 2^(v_π(e_r)) · (an odd perfect square).

Since `(RR_mid)` fails at `A` only when `(e_r(A))` is ambiguous (§3.2.19), we get a sufficient condition for the middle statement:
**if the odd part of the integer `N(e_r(A)) = Res(Φ_N, Ψ_r)` is not a perfect square, then the middle Frégier point of `A` is not a
root of unity, and `A` admits no pair-free one-point zero extension at the middle.** The torsion sets (mirrors, charge cores plus
point) necessarily have square odd norms. In the measured data the odd part of the norm is typically a prime to the first power, hence
not a square. The statement to prove therefore becomes: *for a non-symmetric odd pair-free set the odd part of `N(e_r)` is not a
square* (stronger than `(RR_mid)`, to be tested), and its tools are those of one integer: the unit part `N(e_r)/2^(v_π)` modulo 8,
which is a function of finitely many `π`-adic digits of the record (a square is `≡ 1 (8)`, and that is the whole 2-adic square test),
and Jacobi symbols at auxiliary primes. The prize is not proved.

### 3.2.27 The square criterion is sufficient only, and the 2-adic square test is empty `[M]` + `[P]`

**Measured (task SQ, scratch `sq_square/`, exhaustive at `N = 16, 32`).** Torsion ⟹ square odd norm holds in every case. The converse
fails: `157 760` non-torsion sets at `N = 32` (`0.74%`) and `672` at `N = 16` (`23.6%`) have a square odd part of `|N(e_r)|`, by two
mechanisms: a prime of even residue degree (`ℓ ≢ 1 (N)`, every prime above it has norm `ℓ^f` with `f` even), or a split prime hit by
two different degree-one ideals on `e_r` and two others on `e_(r−1)`. So the stronger statement proposed in §3.2.26 is refuted `[X]`,
and the square criterion covers `99.26%` of the non-torsion sets at `N = 32` without being a proof. Jacobi symbols of the odd part at
auxiliary primes behave like a random quadratic character (smallest non-residue prime `3` in half the cases, halving thereafter).

**The 2-adic square test is empty `[P]`.** `N(e_r)/2^(v_π(e_r)) ≡ 1 (mod N)` for every set, torsion or not. This is local class field
theory: the norm group of `Q_2(ζ_(2^K))/Q_2` is `⟨2⟩ × (1 + N Z_2)` and `N(π) = 2`, so the norm of every `π`-unit of `Z[ζ_N]` is
`≡ 1 (mod N)`. In particular the unit part of the norm is always `≡ 1 (8)`, and no `π`-adic digit of a record can decide squareness.
This is the exact 2-adic form of the fact that the place above 2 is blind to the middle statement (§3.2.25).

**Where the middle statement stands.** By Hilbert 90, `P_mid = −e_g^(−1) · e_r/conj(e_r)`, so `(RR_mid)` is precisely: *the phase of
the middle record of a non-symmetric odd pair-free set is not in `(π/2N) Z`*; equivalently `(e_r(A))` is not an ambiguous ideal;
equivalently some non-mirror prime divides `e_r(A)` asymmetrically. For Gauss sums the analogous irrationality of the phase is a theorem
because Stickelberger gives the prime factorisation; for records no factorisation is known, the witnessing prime is structural (often a
single prime of size `2^60` at `N = 32`), and every invariant coarser than the factorisation itself (depth, norm, squareness of the
norm, residues mod 8) has now been shown not to decide it. The structured part of Conjecture A therefore closes modulo two statements
about the records of pair-free sets, `(CL)` archimedean and `(RR_mid)` arithmetic, both exact, both verified exhaustively to `N = 32`,
neither proved. The prize is not proved.

### 3.2.28 Squared balance: multiplicities for every set from the doubling, and the two-line proof at size 4 `[P]`

**The problem with the plain balance.** `e_r(G) = 0` is, by Lam–Leung, a perfect antipodal matching of the `C(2r, r)` subset
products `y_T`, all with weight one; the mirror theorem of §3.2.22 closed because the symmetry collapsed subsets into words of
different weights. The doubling supplies weights for every set: `e_r(G)² = Σ_(T,T') y_T y_(T')`, and the monomial `x^m`,
`m ∈ {0,1,2}^(2r)`, `|m| = 2r`, is reached by `C(|U|, |U|/2)` ordered pairs, `U = {i : m_i = 1}`.

**Theorem (squared balance) `[P]`.** Let `|G| = 2r` and, for disjoint `t`-subsets `T_0, T_2 ⊂ G`, let `R_t(v) = #{(T_0, T_2) :
y_(T_2)/y_(T_0) = v}` (so `R_0(v) = [v = 1]`, `R_1(v)` the quotient multiplicity `#{(j,i) : x_i = v x_j}`, and `R_t(v) = R_t(1/v)`).
Put

    F(v) = Σ_(t=0)^(r) C(2r − 2t, r − t) · R_t(v),      v ∈ μ_N.

Then `e_r(G) = 0  ⟺  F(v) = F(−v) for every v  ⟺  F factors through the fold μ_N → μ_N/±1`. (The weight of `x^m` is
`F(x^m/y_G)` with `|T_0| = |T_2| = t` the zero and two positions of `m`; apply Lam–Leung to `e_r² = Σ_m wt(m) x^m`, all weights
positive, and use `e_r² = 0 ⟺ e_r = 0`.) In words: *a zero of the middle record requires the weighted quotient-representation profile
of disjoint subset pairs to be the same on the two lifts of every base quotient*; the weights fall from `C(2r, r)` at `t = 0` by a
factor about `4` per step.

**The top equation `[P]`.** At `v = ±1`, with `A_t` (resp. `E_t`) the number of ordered disjoint `t`-pairs with antipodal (resp.
equal) products,

    Σ_(t=1)^(r) C(2r − 2t, r − t) · (A_t − E_t) = C(2r, r),

and for pair-free `G` the `t = 1` terms vanish. **Size 4 in two lines:** for pair-free `{a, b, c, d}` the equation reads
`A_2 − E_2 = 6`, so all three bipartitions into pairs are antipodal, `ab = −cd`, `ac = −bd`, `ad = −bc`; multiplying the first two
gives `a² = d²`, a pair or a repeat. Hence `(K1)` at the even middle of size 4, for every `N`, from the top equation alone. At the
quotient points `v = x_a/x_b ≠ 1` the equation is `C(2r−2, r−1) R_1(v) = Σ_(t≥2) C(2r−2t, r−t)(R_t(−v) − R_t(v))`, so every
quotient of two points must be compensated by antipodal relations among larger disjoint subsets; summing over the `2r(2r−1)`
quotients gives a counting contradiction at `r = 2` for sets with no antipodal 2-products, and no contradiction by counting alone
from `r = 3` on, where the compensating terms are more numerous than the quotients.

**What the doubling tower gives and does not.** The identity `e_r(G)² = e_r(S) + 2X`, `S = G²`, `X ≡ P(r) (mod π)` with `P(r)` odd
iff `r` is a power of 2, forces `v_π(e_r(S)) = M` exactly for a zero `G` when `r` is a power of two and `≥ M + 1` otherwise; iterated
down the tower it reproduces only the parity `2 | C(2r, r)` at the bottom and never a contradiction, in agreement with the corpus.
The squared balance is therefore a new exact system with weights, closing size 4 uniformly and giving the necessary condition above
for every size; it is not a proof of `(K1)`. The prize is not proved.

### 3.2.29 Correction: the squared balance is Parseval; and the uniform mechanisms that remain `[X]` + `[D]`

**Correction `[X]`.** At the even middle `e_r = e_g conj(e_r)`, so `e_r² = e_g |e_r|²` and the weighted profile `F` of §3.2.28 is
the coefficient function of `|e_r|² = Σ_k c_k ζ^k`: `c_0 = C(2r,r) − Σ_t C(2r−2t, r−t)(A_t − E_t) = Q_r` (the coordinate norm) and
`c_k = F(ζ^k) − F(−ζ^k)` (experiment agent, exact, every even pair-free set at `N = 16, 32`). The "top equation" is `Q_r = 0 ⟺ e_r = 0`,
the two-line proof at size 4 is the computation `Q_2 > 0`, and nothing in §3.2.28 is a mechanism beyond Parseval. Measured for the
record: `Q_r/C(2r,r)` has minimum `2/70, 4/252, 4/924, 24/3432, 118/12870` at `g = 8, …, 16` (`N = 32`), attained at sets whose
`|e_r|²` is nearly a rational integer; charge zeros have `Σ = C(2r,r)` exactly.

**What a mechanism must be.** By §3.2.18–3.2.19 the base conjecture is `(CL)` + `(RR_mid)`, and both are statements of the form
"an algebraic quantity attached to a pair-free set by its consecutive records (a Frégier point, a Hermitian line, a middle phase) avoids
the lattice except through a symmetry". Every route that classifies by `r`, by rung, or by family is excluded by construction; every
coarse invariant (depth, norm, squareness, residues, coordinate norm, fibre norm, mean square) is measured not to decide it. The
uniform mechanisms that are not killed are these, each with the exact statement it needs:

1. **Induction on size through the Frégier sequence.** The rule `P_k(A ∪ z) = P_(k−1)(A)(P_k(A) − z)/(P_(k−1)(A) − z)` and
   `P_(g+1−k) = 1/conj(P_k)` are uniform in `k` and `g`; the ambiguity defect of every record is a product of central Frégier points,
   `(e_k/conj(e_k)) = (P_(k+1) ⋯ P_(g−k))^(−1)`. Needed: an invariant of pair-free sets, monotone or conserved under adding a point,
   that is incompatible with `|P_k| = 1` off the centre and with `P_mid ∈ μ_N ∖ (−A)`. Not found.
2. **Induction on the conductor through the fibre.** `G = G_0 ⊔ ζ G_1` with `G_0, G_1` pair-free in `μ_M`, and a zero at level `N` is
   the pair of level-`M` equations `Σ_(j even) e_(r−j)(G_0) ζ_M^(j/2) e_j(G_1) = 0 = Σ_(j odd) e_(r−j)(G_0) ζ_M^((j−1)/2) e_j(G_1)`,
   conjugate to each other when `|G_0|, |G_1|` are odd. Needed: a level-`M` theorem about twisted convolutions of two record
   sequences, i.e. `(K1)` for the two-set object `A ⊔ τB` with `τ² ∈ μ_M`, `τ ∉ μ_M`; it is the same statement one level up, so
   the induction closes only with a strengthening that is not yet formulated.
3. **Generalisation to every prime power.** `(K1)_p`: a subset of `μ_(p^k)` containing no coset of `μ_p` has all records nonzero.
   For `k = 1` it is Chebotarëv (the only coset is `μ_p` itself); for `p = 2` it is `(K1)`; arcs satisfy it for every `p` by the
   `q`-Lucas factorisation; Lam–Leung for prime powers has the same shape (minimal vanishing sums are cosets). If it holds for odd `p`
   the mechanism is uniform in `p` and cannot use anything special to signs; if it fails, the proof must use the degree-two Kummer
   algebra. Decided by one experiment (`p = 3, N = 27`: `7^9` coset-free sets, exhaustive; `p = 5, N = 25`: `31^5`).
4. **A Stickelberger-type factorisation of records.** `(RR_mid)` is the non-ambiguity of `(e_r(A))`; Gauss sums have it from an
   explicit factorisation. Needed: any formula or lower bound for `v_𝔩(e_r(A))` at a non-mirror prime that is not symmetric under
   `𝔩 ↦ conj(𝔩)`. No such formula is known for sums without multiplicative structure.
5. **A depth bound by tower induction**, the pattern that proved `v(e_2(A)) ≤ H/2 − 4` in the corpus. Needed: `v_π(e_r(G)) ≤ Λ(N)`
   for all pair-free `G` (measured maxima `M, 2M−2, 2M` at `N = 16, 32, 64`). The doubling identity gives only lower bounds for the
   base from the top, and the corpus records that its minimal terms always tie, so the step is a cancellation; no mechanism.

The prize is not proved.

### 3.2.30 Mechanism 3 set up: the base conjecture at every prime power, what transfers and what disappears `[P]` + `[C]`

**Statement.** `(K1)_p`: a subset `G ⊂ μ_(p^k)` containing no coset of `μ_p` has `e_r(G) ≠ 0` for every `r`. For `k = 1` the only coset is
`μ_p` itself and the statement is Chebotarëv, which at prime order is nothing but Lucas: a proper subset has `g ≤ p − 1`, so no binomial
`C(g, r)` is divisible by `p`, and `e_r ≡ C(g, r) ≢ 0 (mod π)`. For `p = 2` it is `(K1)`. The two hypotheses "no full coset" and "at most
one point per coset" (fold-injective) coincide at `p = 2` and differ for odd `p`; task KP tests both.

**What transfers verbatim (no use of `p = 2`) `[P]`.** Complement symmetry `e_(g−r) = e_g conj(e_r)`; the one-step and two-point laws,
the involution `μ`, the circle lemma, the Frégier point `P = −e_r/e_(r−1)` and the Blaschke step; the Frégier sequence and its inversion
symmetry; the equivalence `(K1)_p ⟺ (CL)_p + (RR_mid)_p` with the same proof; Lam–Leung in its prime-power form (a vanishing sum of
`p^k`-th roots of unity with non-negative coefficients is a sum of rotated `μ_p`-cosets), so a zero record is a partition of the subset
products `{y_T}` into cosets and the subset-sum distribution mod `N` is `N/p`-periodic; the arc theorem with fold weights
`v_π(Φ_(p^j)(ζ)) = φ(p^j)`, `j < k`, giving `v_π(e_r(arc_n)) = Σ_(j<k) φ(p^j) c_j(r, n−r)` with base-`p` carries, maximum
`p^(k−1) − 1 < v_π(p) = (p−1)p^(k−1)`, zero iff a carry reaches the horizon iff `n ≥ N`, and every coset-free arc has `n ≤ (p−1)N/p`;
and the truncation law: `Z[ζ_(p^k)]/π^(p^j) ≅ F_p[t]/(t^(p^j) − 1)` with `ζ ↦ t`, so `e_r(G) mod π^(p^j)` is the image of the
`r`-subset-sum distribution of the exponents mod `p^j` in the group algebra `F_p[Z/p^j]`, for every `p^j ≤ v_π(p)`: the first `p^j`
digits of a record see only the fold tree to depth `j` from the bottom, and `v_π(e_r) ≥ p^j` iff all `r`-subset-sum counts mod `p^j`
are divisible by `p`.

**What disappears for odd `p` `[P]`.** `−1 ∉ μ_N`. Hence: there are no antipodal pairs and no charge zeros (the diameter solution
`y = −x` of the involution leaves `μ_N`); a mirror `G = c/G` has exactly one fixed point `x_f = c^(1/2)` (squaring is a bijection of
`μ_N`), the mirror theorem still gives `e_r/e_(r−1) = x_f ∈ G` at the middle of an odd mirror set, but the one-point zero `−x_f` lies in
`−μ_N`, outside the lattice, so mirrors produce no zeros either; a torsion ratio produces a zero in `μ_N` only if it lies in `−μ_N`, a
root of unity of even order `2p^j`. **The only structured zeros at an odd prime power are the folds**, `G ⊇ x μ_p`, where
`E_G = (1 + x^p X^p) E_(G')` and `e_r(G) = e_r(G') + x^p e_(r−p)(G')` vanishes under the pinned ratio `e_r(G')/e_(r−p)(G') = −x^p`.
So `(K1)_p` for odd `p` has no near-miss families at all, and the Frégier form reads: *the Frégier point of a coset-free even set lies on
no lattice chord whatsoever*, the diameter being the one exception that exists only because `−1 ∈ μ_(2^K)`. Also, for odd `p` the
self-conjugate primes (blind to `(RR_mid)_p`) are all `ℓ` of even order mod `N`, a positive-density set, against the single class
`ℓ ≡ −1 (N)` at `p = 2`.

**Reading.** If `(K1)_p` holds for odd `p` (task KP), the base conjecture is a prime-power Chebotarëv theorem on the coset-free locus
and its proof cannot use signs, the Kummer algebra of degree 2, or antipodes; the diameter/charge and mirror zeros of `p = 2` are then
the artefacts of `−1 ∈ μ_N`, and the right proof treats them as the unique exception forced by the group, not as mechanisms. If it fails,
the failure exhibits a new vanishing mechanism beyond folds, and `(K1)` at `p = 2` is a statement about signs. Either outcome removes
the ambiguity about which structure the proof must use. Cross-reference: the conditional theorem note §9.6–9.8 places the same tree of
primes (rungs `r(ℓ) = v_2(ℓ ∓ 1)`, non-split primes see only ball windows, the leaf statement `(U)`) on the Conjecture-B side; §3.2.25
here is the Conjecture-A side of the same tree. The prize is not proved.

### 3.2.31 Mechanism 3 decided: the hypothesis is fold-injectivity at every prime, zeros are two points in one fibre `[T]` + `[P]`

**Measured (task KP, scratch `kp_oddprime/`).** `(K1)_p` with the coset-free hypothesis is **false**: at `p = 3`, `N = 27`, exhaustively,
there are `1944` zero records, all middle records of even sets of size `10` and `12`, e.g. `{0,1,2,3,4,5,6,10,15,20}` (`e_5 = 0`) and
`{0,1,2,3,4,5,6,7,10,13,15,20}` (`e_6 = 0`), every one with two elements in some `μ_3`-coset (profiles `(2,2,2,1,1,1,1)` and
`(2,2,2,2,1,1,1,1)`), none reflection-symmetric; they lift to every `3^k`, `k ≥ 3`, by `j ↦ 3j`; `N = 9` has none. The fold-injective
hypothesis (at most one point per coset, i.e. `x ↦ x^p` injective on `G`, which is pair-freeness at `p = 2`) has **no zero anywhere
tested**: exhaustive at `p = 3, N = 27`; `p = 5, N = 25`; `p = 7, N = 49` (`2 097 151` sets); sampled at `p = 3, N = 81`. Moreover in
every exhaustive odd case the fold-injective records have `v_π < φ(N) = v_π(p)`: no fold-injective record is divisible by `p` there
(maxima `8` of `18`, `4` of `20`, `6` of `42`; sampled `30` of `54` at `N = 81`).

**The corrected statement.** `(K1)_FI`: *if `x ↦ x^p` is injective on `G ⊂ μ_(p^k)`, then `e_r(G) ≠ 0` for every `r`.* The zeros of
coset-free sets at `p = 3` are the odd-prime form of the pair mechanism: two points of one fibre of the fold, `{x, xω}` in place of
`{x, −x}`, and the agent's reading of them is the middle-record mechanism of §3.2.17–3.2.18 (`e_(g−r) = e_g conj(e_r)` makes the middle
record real up to a phase and halves the number of conditions). So the universal statement is: **a zero needs two points in one fibre of
the single fold; a section of the fold has no zeros.** This settles the branch of §3.2.29: the proof cannot be a prime-power Chebotarëv
theorem on the coset-free locus, and it cannot rest on signs or antipodes either; it must use fold-injectivity as such, i.e. the structure
of `G` as a section over its base `S = G^p ⊂ μ_(N/p)` with fibre coordinates in `Z/p`.

**The fibre-distribution form, uniform in `p` `[P]`.** Write `b_i = β_i + (N/p) τ_i` with `β_i ∈ [0, N/p)` distinct (this is
fold-injectivity) and `τ_i ∈ Z/p`, `w = t^(N/p)` the generator of the fibre subgroup `H ≅ Z/p`, `δ = w − 1`. In `F_p[Z/N]`, a free
`F_p[H]`-module on `{t^β : β < N/p}`, the subset-sum element is

    Ψ_r = Σ_(m < N/p) t^m · f_m(w),      f_m(w) = Σ_(c ∈ Z/p) n_m(c) w^c,      n_m(c) = #{T : |T| = r, β(T) ≡ m (N/p), τ(T) + ⌊β(T)p/N⌋ ≡ c (p)},

the fibre distribution over the base class `m`, with the carry of the integer base sum. Then: `e_r(G) = 0` over `Z` iff every `n_m` is
uniform (Lam–Leung); `Z[ζ_N]/(p) = F_p[Z/N]/(δ^(p−1))` with `δ = −π^(N/p)`, so for `1 ≤ j ≤ p − 1`,
`v_π(e_r(G)) ≥ j N/p` iff every `f_m` is divisible by `(w − 1)^j` iff every fibre distribution has its first `j` moments
`Σ_c n_m(c) c^i`, `i < j`, zero mod `p`; and `e_r(G) ≡ 0 (mod p)` iff every fibre distribution is constant mod `p`. At `p = 2` the
fibre has two points and `p − 1 = 1`: the mod-`p` analysis stops at depth `M` (the parity condition) and everything beyond is the
2-adic carry structure of the counts. At odd `p` it reaches depth `(p−1)N/p = v_π(p)`.

**Why `p = 2` is the hard prime, and a caution for odd `p`.** Counting: fold-injective sets number about `(p+1)^(N/p)` and the mod-`p`
constancy of all fibre distributions is `(p−1)N/p` conditions mod `p`; at `p = 2` that is `3^M` against `2^M` (underdetermined, and
indeed pair-free records divisible by 2 and by 4 exist), at `p = 3` it is `4^(N/3)` against `3^(2N/3)` (overdetermined, and indeed no
fold-injective record divisible by 3 was found). But the corpus's middle-layer maximum law at `p = 2`, `v = (a+1)2^(k−1) − 2^a` for the
flipped wall pairs (`160` at conductor `128`, `M.K1pp_ceiling` refuted), gives pair-free depth of order `(M/2) log_2 M`: no fixed power
of `2` ever bounds it, so at `p = 2` the base conjecture is irreducibly `2`-adic to unbounded depth. If the same flip mechanism acts at odd
`p` the depth of fold-injective records would pass `v_π(p)` at `k` of order `2p`, and the mod-`p` statement `(S_p)` would be a small-`k`
accident; task FD tests this at `p = 3`, `N = 81, 243`, on sections over arcs with all fibre patterns. The prize is not proved.

### 3.2.32 The fibre-distribution form developed: the layer tower in the fibre coordinates, and the full-base theorem `[P]`

**Sections as points of a torsor.** Fix a prime `p`, `N = p^k`, `Q = N/p`, a base set `S̄ = {β_1, …, β_g} ⊂ Z/Q` (distinct) and fibre
coordinates `τ ∈ (Z/p)^g`; the section is `G_τ = {ζ^(β_i + Q τ_i)}`, and every fold-injective set is one `G_τ` over its base. With
`β(T) = Σ_T β_i ∈ Z`, `κ(T) = ⌊β(T)/Q⌋` the carry and `m(T) = β(T) mod Q` the base class,

    e_r(G_τ) = Σ_(|T| = r) ζ^(β(T)) · ζ_p^(⟨1_T, τ⟩),

the Fourier transform on `(Z/p)^g`, at the point `τ`, of the function `1_T ↦ ζ^(β(T))` supported on the weight-`r` slice of the cube.
`(K1)_FI` says this transform has full support for every base: an uncertainty principle on `(Z/p)^g` for functions on a Hamming slice
with multiplicative values `∏_(i∈T) x_i`. Two exact consequences: the `p`-th moment over the fibre is the base record,
`Σ_τ e_r(G_τ)^p = p^g e_r(S)`, `S = G^p` (only `T_1 = ⋯ = T_p` survives), and the Galois group of `Q(ζ_N)/Q(ζ_Q)` acts on sections by
`τ ↦ τ + c β̄`, `β̄_i = β_i mod p`, the bottom digit of the base exponent, so that

    e_r(G_τ) = Σ_(a ∈ Z/p) ζ^a E_a(τ),   E_a(τ) = Σ_(T : β(T) ≡ a (p)) ζ_Q^((β(T) − a)/p) ζ_p^(κ(T) + ⟨1_T, τ⟩) ∈ Z[ζ_Q],

and since `{ζ^a}_(a<p)` is a `Z[ζ_Q]`-basis, `e_r(G_τ) = 0` iff all `p` components `E_a(τ)` vanish: the record vanishes iff its
decimations by the bottom digit of the base sum vanish, each a sum of `Q`-th roots of unity twisted by the same characters of the fibre.
Iterating over the digits of `β(T)` ends at the base classes `𝒯_m = {T : m(T) = m}` and the fibre distributions
`n_m(c) = #{T ∈ 𝒯_m : κ(T) + ⟨1_T, τ⟩ ≡ c}` of §3.2.31.

**The layer tower `[P]`.** For `p` odd and `1 ≤ j ≤ p − 1`, `v_π(e_r(G_τ)) ≥ jQ` iff for every base class `m` the first `j` moments
`Σ_(T ∈ 𝒯_m) (κ(T) + ⟨1_T, τ⟩)^i`, `i < j`, vanish mod `p`. For `p = 2`, `v_π(e_r) ≥ jM` iff every sheet difference
`d_m(τ) = Σ_(T ∈ 𝒯_m) (−1)^(κ(T) + |T ∩ U|)` (`U = supp τ`, the flip set) is `≡ 0 (mod 2^j)`. In both cases **layer `j` is a system of
polynomial equations of degree `j − 1` in the fibre coordinates over `F_p`, one equation per base class**:

* layer 1: `|𝒯_m| ≡ 0 (mod p)` for every `m`, a condition on the base alone (the base's `r`-subset-sum distribution mod `Q` is
  identically `0` mod `p`; equivalently `Ψ̄_r(S̄) = 0` in `F_p[Z/Q]`, equivalently `v_π(e_r) ≥ Q` for one, hence every, section);
* layer 2: the linear system `⟨w_m, τ⟩ ≡ −K_m` (odd `p`), `⟨w_m, τ⟩ ≡ K_m + |𝒯_m|/2` (`p = 2`), with `w_m = Σ_(T∈𝒯_m) 1_T` the
  class–point incidence vector and `K_m = Σ_(T∈𝒯_m) κ(T)` the class carry, both read mod `p`; its solutions form an affine subspace of
  `(Z/p)^g`, and only sections in it can have depth `≥ 2Q`;
* layer `j`: forms of degree `j − 1` on that subspace; a zero of the record is a common solution of all layers.

So the zeros of a record over a fixed base are the points of a tower of polynomial systems in the fibre coordinates, one degree higher
per layer, and `(K1)_FI` says the tower is empty for every base. At `p = 2` the corpus's depth law (`(M/2) log_2 M` on flipped wall
pairs) shows that `Θ(log M)` layers can be consistent, so no bounded number of layers suffices there; at odd `p` the measured absence
of records divisible by `p` says layers `1..p−1` are already inconsistent at small `k` (task FD tests larger `k`).

**Theorem (full-base sections) `[P]`, every `p`, `k ≥ 2`, every `r`.** *Every section over the full base `S̄ = Z/Q`, i.e. every
fold-injective `G ⊂ μ_(p^k)` of maximal size `|G| = Q`, has `e_r(G) ≠ 0`, and in fact `v_π(e_r(G)) < Q`.* Proof. Translation by `1`
is a bijection `𝒯_m → 𝒯_(m+r)`, so `|𝒯_m|` is constant on the cosets of `⟨r⟩ = p^a Z/Q`, `a = v_p(r)`; there are `p^a` cosets of size
`Q/p^a`, and summing over one representative per coset gives `p^a C(Q, r)/Q`, whose `p`-adic valuation is `a + (k − 1 − a) − (k − 1) = 0`
by Kummer (adding `r` and `Q − r` in base `p` carries exactly `k − 1 − a` times). A sum of `p^a` integers prime to `p` has a term prime
to `p`, so some class has `|𝒯_m| ≢ 0 (mod p)`, its fibre distribution cannot be uniform, nor constant mod `p`, and layer 1 fails for
every `τ`. ∎ At `p = 2` these are the pair-free sets of size `M`, the sets with `G ∪ (−G) = μ_N`; the measured maxima agree
(`7 < 8` at `N = 16`, `15 < 16` at `N = 32`). More generally, **the layer-1 criterion**: if the base's `r`-subset-sum distribution mod `Q`
has any value prime to `p`, no section over that base has a vanishing `e_r`; the bases that escape it are the "`r`-null" ones, and the
deep records live over near-full arcs with two defects, where layer 1 holds and the carries decide.

**The zero mechanism in these coordinates `[P]`.** Two points of one fibre, `β + Qτ` and `β + Q(τ + 1)` (and their `p − 2` siblings),
give a fixed-point-free involution (a free `Z/p`-action) on the subsets that separate them, preserving `m(T)` and `κ(T)` and shifting
the fibre coordinate: every fibre distribution is balanced on the separating subsets exactly, leaving the fold identity on the rest. A
section has no two points in one fibre, so no local involution exists, and a zero would need a global matching of each class `𝒯_m` by
*base collisions*, distinct `r`-subsets of the set `S̄` with equal sums mod `Q`, arranged so that the carries and the flips make every
fibre distribution uniform. The additive structure of the base (its collision graph) is the only resource, and the full-base theorem is
the case where that structure is maximal and still insufficient by a parity. The prize is not proved.

### 3.2.33 Induction from the horizon in the fibre form: complete sections, defects, and what the step must be `[P]` + `[D]`

**The combinatorial statement, final form `[P]`.** Let `H = {0, Q, …, (p−1)Q}` be the subgroup of order `p` of `Z/N`. Fold-injective
means `G ⊂ Z/N` is a partial transversal of the `H`-cosets. Lam–Leung gives: `e_r(G) = 0` iff the `r`-subset-sum distribution
`c_r(m) = #{T ⊂ G : |T| = r, ΣT ≡ m (N)}` is constant on every `H`-coset. So

    (K1)_FI  ⟺  the r-subset-sum distribution of a partial transversal of the order-p subgroup of Z/p^k is never H-coset-constant.

Two points in one coset `{x, x+Q}` make the separating subsets `H`-balanced by the swap; a transversal has no swap and would need
global collisions. `H`-constancy on the coset of `m` with `c_r` summing to `|𝒯_(m mod Q)|` over the coset forces `p | |𝒯_m|` for
every base class (layer 1) and in particular `p | C(g, r)`: **whenever `C(g, r) ≢ 0 (mod p)` (Lucas: no carry adding `r` and
`g − r` in base `p`) every fold-injective set of size `g` has `e_r ≠ 0`, a `π`-unit.** This covers all `r` at `g = Q − 1` (`Q − 1` is all
ones in base... at `p = 2`; in general `C(Q−1, r) ≡ (−1)^r (mod p)`), so with the full-base theorem the two largest sizes are closed
for every prime, every `k`, every `r`.

**Complete sections and defects `[P]`.** At `p = 2` every pair-free `G` lies in `2^(M−g)` complete sections `Ĝ` (one point per antipodal
pair, `|Ĝ| = M`, `Ĝ ∪ (−Ĝ) = μ_N`), and `E_G = E_Ĝ / ∏_(δ ∈ D)(1 + x_δ X)` with `D = Ĝ ∖ G` the defect set, so

    e_r(G) = Σ_(n=0)^(r) (−1)^n h_n(x_D) e_(r−n)(Ĝ),

the complete homogeneous transform of the complete section's records by the defect points; all `e_k(Ĝ)` are nonzero of depth `< M`
by §3.2.32. For one defect, `e_r(G) = 0` iff `−x_δ` is a root of the reversed `r`-truncation of `E_Ĝ`; for `d` defects, iff the
`r`-truncation of `E_Ĝ` is divisible by the defect polynomial modulo `X^(r+1)`. The class sizes and layer data of a near-full base are
inclusion–exclusion sums over subsets `E ⊂ D` of the full-base data at sizes `r − |E|` and classes `m − β(E)`, and the full-base class
sizes are explicit by cyclic sieving, `N_s(m) = Q^(−1) Σ_(d | gcd(Q,s)) (−1)^(s + s/d) C(Q/d, s/d) c_d(m)` with Ramanujan sums `c_d`.
So the layer tower over a base with defect set `D` is an explicit finite object, uniform in `N` and `r`, built from binomials, Ramanujan
sums and the carries of `D`: this is the horizon induction (from `d = 0` upward in the defect size) in the fibre coordinates.

**What the closing proof must be, and why it is not yet one `[D]`.** `(K1)_FI` is the emptiness of the layer tower for every base. The
horizon (`d = 0`) is closed by a parity of orbit sums; `d = 1` by Lucas; at `d = 2` the flipped wall pairs already reach depth
`(M/2) log_2 M`, so the tower is `Θ(log M)` layers deep and the step `d → d + 1` cannot be a bounded-layer argument. Removing a point
is the inverse of the one-point extension of §3.2.16, so a step "all records of `G` nonzero ⟹ all records of `G ∖ x` nonzero" is the
ratio statement `(RR)` for `G ∖ x` and is circular; the step has to use the defect structure itself, i.e. the truncation
divisibility `E_Ĝ^(≤ r) ≡ (defect polynomial) · R (mod X^(r+1))`, against the known arithmetic of the complete section
(`E_Ĝ(X) E_Ĝ(−X) = 1 − X^N`, since `Ĝ ∪ −Ĝ = μ_N`: **the complete sections are exactly the square-root factors of `1 − X^N`**, and
`E_Ĝ(X) ≡ (1 + X)^M (mod π)`). That a `2^M`-element family of polynomials, all dividing `1 − X^N` in pairs `E(X)E(−X)`, has no
truncation divisible by any product of its own linear factors with a small quotient, is the statement in its most concrete form; it is
not proved. The prize is not proved.

### 3.2.34 The layer tower measured, and the horizon induction as Newton divided differences `[T]` + `[P]`

**Measured (task LT, scratch `lt_tower/`).** The three layer formulas of §3.2.32 hold with `0` counterexamples at `N = 16, 32, 64`
(every pair-free set at `32`; every base and section at `64` for `g ≤ 8`, every base for `g ≤ 10` and `g ≥ 27`, sampled between), and
the full base `Z/M` never reaches depth `M` (maxima `7, 15, 31`), the full-base theorem confirmed. Structure of the tower: layer 1 is rare
(`0.108%` of `(base, r)` pairs at `N = 32`, never at `g = 2^k − 1`); at `N ≤ 32`, and at `N = 64` for `g ≤ 10`, **every** layer-1 system
has an inconsistent layer 2 (ranks `3–9`), so no section reaches depth `2M`; consistent layer-2 systems occur **only at even `g ≥ 18` and
only at the middle `r = g/2`**, with ranks `6–14`, and then exactly `2^(g − rank)` sections reach depth `2M`; layer 3 is reached by
exactly one base at `N = 64` (`g = 24`, tower `2^24 → 2^15 → 32 → 0`, depth `102 = 3M + 6`), and every other consistent base dies at
layer 3 (`2^g → 2^(g−rank) → 0`). The deepest sections are the near-full middles: `Z/32 ∖ {15, 31}` at `r = 15` (depth `64`) and
`Z/32 ∖ {13, 27, 29, 31}` at `r = 14` (depth `78`). So at `p = 2` the whole difficulty sits in near-full bases at the middle record,
exactly the regime of the prize (`|T| ≈ M`), and everywhere else the tower is empty by layer 2 at the sizes tested.

**The horizon induction as divided differences `[P]`.** Let `Ĝ` be a complete section (`|Ĝ| = M`, a square-root factor of `1 − X^N`)
and `D ⊂ Ĝ` a defect set of size `d`. Partial fractions `1/∏_(δ∈D)(1 + δX) = Σ_δ λ_δ/(1 + δX)`, `λ_δ = δ^(d−1)/∏_(δ'≠δ)(δ − δ')`, give

    e_r(Ĝ ∖ D) = Σ_(δ ∈ D) λ_δ e_r(Ĝ ∖ δ) = f_r[D],      f_r(x) = x^(d−1) e_r(Ĝ ∖ x),

the `(d−1)`-th Newton divided difference over the nodes `D` of the one-defect record function, and
`e_r(Ĝ ∖ x) = Σ_n (−x)^n e_(r−n)(Ĝ) = (−x)^r E_Ĝ^(≤ r)(−1/x)`: **the one-defect records are the truncations of the complete
section's polynomial evaluated at its own roots `−1/x`**, and they are `π`-units because `C(M − 1, r)` is odd. Hence:

* `d = 0`: the full-base theorem (orbit parity), depth `< M`;
* `d = 1`: `e_r(Ĝ ∖ x) ≡ 1 (mod π)`, Lucas;
* `d = 2`: `e_r(Ĝ ∖ {x_1, x_2}) = (x_1 e_r(Ĝ∖x_1) − x_2 e_r(Ĝ∖x_2))/(x_1 − x_2)`, so `(K1)` at size `M − 2` is the statement that
  **`x ↦ x^(r+1) E_Ĝ^(≤ r)(−1/x)` is injective on `Ĝ`** for every complete section and every `r`; equivalently the polynomial
  `P_(r+1)(y) = Σ_(k ≤ r+1) e_k(Ĝ) y^(r+1−k)` takes distinct values at the points `−δ`, `δ ∈ Ĝ`. This is the regime of the deepest
  records (flipped wall pairs), open;
* general `d`: `e_r(Ĝ ∖ D) = 0` iff the interpolation polynomial of `f_r` at the `d` nodes has degree `≤ d − 2`, i.e. iff `d` points of
  `Ĝ` see the degree-`(r+d−1)` polynomial `x^(d−1)(−x)^r E_Ĝ^(≤ r)(−1/x)` as a polynomial of degree `d − 2`.

So the induction from the horizon is an induction on the defect size through Newton divided differences of one proved object, the
truncations of a complete section at its own roots, and its first open step is an injectivity statement at `d = 2`. The complete sections
carry the arithmetic `E_Ĝ(X) E_Ĝ(−X) = 1 − X^N`, `E_Ĝ ≡ (1 + X)^M (mod π)`, and `e_k(Ĝ)` of depth `< M`; the step has to turn these into
a separation of the values of a truncation at distinct roots. The prize is not proved.

### 3.2.35 Odd primes measured along the tower: the mod-`p` statement survives, with a two-thirds margin `[T]` + `[M]` + `[P]`

**Measured (task FD, scratch `fd_depth/`, `p = 3`).** No fold-injective record is divisible by 3 anywhere: exhaustive over all `4^27`
fold-injective sets at `N = 81`, and in `≈ 4·10^8` annealer evaluations plus exact near-full-base searches at `N = 243` and `729`. The
maximal depth is `2, 8, 30` (exact at `N = 9, 27, 81`) and `102, 318` (best found at `243, 729`), i.e. `(4/9)N − 6 = (2/3)φ(N) − 6`
from `N = 81` on, attained by the full base minus two points `9` apart at `r = (Q − 3)/3` with `τ = 0`, and never above `0.654 φ`;
the `×3` lift multiplies depth by `3`, so `max v/φ` is non-decreasing in `k` and the conjectured law is `v ≤ (2/3)φ − 6` for `k ≥ 4`
`[C]`. Arc bases are `τ`-blind (every fibre pattern over an arc has the same depth, `≤ N/p − 1`, by the Kummer formula), so the deep
records are not arcs with flips but near-full bases. For comparison at `p = 2` the pair-free depth passes `M = v_π(2)` from `N = 16`
(`3, 8, 30, ≥ 64, ≥ 102` at `N = 8..128`, the corpus value `160` at `128`). So the odd-prime and the `p = 2` behaviours differ, and the
theorem candidate at odd `p` is the mod-`p` statement

    (S_p)   for p odd and x ↦ x^p injective on G ⊂ μ_(p^k):   e_r(G) ≢ 0 (mod p)   for every r,

`[T]` for `p = 3, N ≤ 81`, `[M]` at `243, 729`, which implies `(K1)_FI` at `p = 3` outright.

**The mod-3 structure is affine-linear in the fibre coordinates `[P]`.** In `Z[ζ]/(3) = F_3[s]/(s^(2Q))`, `ζ = 1 + s`, the fibre
generator `u = s^Q = ζ_3 − 1` satisfies `u² = 0`, so `ζ^(β + Qτ) = (1+s)^β (1 + τu)` and

    e_r(G_τ) ≡ e_r(x) + u · Σ_i τ_i x_i e_(r−1)(x ∖ x_i)      (mod 3),   x_i = ζ^(β_i) the τ = 0 section,

with `e_r(x) = Ψ̄_r(S̄) + u·K`, `Ψ̄_r(S̄) = Σ_m |𝒯_m| t^m` the base's subset-sum element and `K = Σ_m K_m t^m` the class-carry element,
both in `F_3[Z/Q] = F_3[s]/s^Q`. Hence `3 | e_r(G_τ)` iff layer 1 (`Ψ̄_r = 0`, all class sizes `≡ 0 (3)`) and the linear system
`K + Σ_i τ_i V_i = 0`, `V_i = Σ_(T ∋ i) t^(m(T))`, `Q` equations over `F_3` in `g ≤ Q` unknowns. In the basis of binomial moments
`φ_j(f) = Σ_m C(m, j) f_m`, equation `j` reads `Σ_T C(m(T), j) σ(T) ≡ 0` with `σ(T) = κ(T) + τ(T)`; by Lucas the equations
`j = 0, 1, 2` are the first moments of the fibre coordinate on the three bottom-digit classes `β(T) ≡ a (3)` and involve the unknowns
only through the three sums `σ_b = Σ_(β̄_i = b) τ_i`, equation `3` first involves the second digit, and so on up the digits of the base
class. The measured satisfiable prefix is `J = 3` at `N = 81` but `21` at `243` and `75` at `729`, i.e. `J ≈ Q/3 − 6`: the obstruction
to divisibility by `3` is **not** at bounded depth but a margin of two thirds of the equations, growing with `Q`. So `(S_3)` is a
statement that the class-carry element `K` lies at distance about `2Q/3` from the span of the class–point incidence vectors `V_i`, a
rank-type statement about one matrix over `F_3` built from the base's subset sums and carries, uniform in `k`.

**Reading.** At `p = 2` the fibre has no room: `u² = 0` kills the `τ`-dependence mod 2 entirely (`(1 + τu)` with `u = s^M`, and
`Z[ζ]/(2) = F_2[s]/s^M` does not even contain `u`), which is why divisibility by 2 depends on the base alone and the problem is pushed
to the 2-adic digits. At odd `p` the first digit already carries a linear layer in `τ`, and the data say that layer is never fully
solvable. The base conjecture therefore has two faces: at odd primes a linear-algebra statement over `F_p` with a large structural
margin, at `p = 2` an unbounded 2-adic tower. The prize is not proved.

### 3.2.36 The mod-`p` statement in the polynomial ring: four exact forms of `(S_p)` and the structure of the layer-2 map `[P]`

**Form 1, divisibility.** Let `b_i ∈ [0, N)` be the exponents of a fold-injective set (distinct mod `Q`) and
`Ψ_r(t) = Σ_(|T|=r) t^(b(T)) ∈ Z[t]`. Since `Z[ζ_N]/(p) = F_p[t]/Φ_N(t)` and `Φ_N(t) ≡ (t − 1)^(φ(N)) (mod p)`,

    (S_p)   ⟺   ord_(t=1) Ψ_r(t) < φ(N) = (p − 1)Q   in F_p[t].

The order of vanishing at `t = 1` is the first `j` with a nonzero binomial moment `Σ_T C(b(T), j) (mod p)`, and by Lucas these moments
for `j < N` depend on `b(T) mod N` only; the moments with top digit `j_(k−1) ≤ p − 2` are exactly those required, and the functions
`c ↦ C(c, e)`, `e ≤ p − 2`, span the complement of the constants on `Z/p`, so **`ord ≥ φ(N)` iff every fibre distribution
`c ↦ c_r(m' + Qc)` is constant mod `p`**, the criterion of §3.2.31 recovered from the polynomial side.

**Form 2, the two-variable expansion.** With `b_i = β_i + Q τ_i`, `T := t^Q`, `T − 1 = (t−1)^Q` in `F_p[t]`, and `τ(T) = Σ_(i∈T) τ_i`
as an integer,

    Ψ_r(t, T) = [u^r] ∏_i (1 + u t^(β_i) T^(τ_i)) = Σ_(j ≥ 0) (T − 1)^j A_j(t),      A_j(t) = Σ_T C(τ(T), j) t^(β(T)),

and writing each `A_j` in base `t^Q − 1` with digits `A_(j,i)` of degree `< Q`, the `(t^Q − 1)`-adic digits of `Ψ_r` are
`B_n = Σ_(i+j=n) A_(j,i)`; layer `n + 1` of §3.2.32 is `B_0 = ⋯ = B_n = 0`. In particular `B_0 = Ψ̄_r(S̄)` (the base's subset-sum
element), the class-carry element is the second digit of the base polynomial, `K = A_(0,1) = (Π_r/(t^Q − 1)) mod (t^Q − 1)` where
`Π_r = Σ_T t^(β(T))`, and `B_1 = K + Π_r^τ mod (t^Q − 1)` with `Π_r^τ = Σ_T τ(T) t^(β(T))`. For `p = 3`: `(S_3) ⟺ (t^Q − 1)²` never
divides `Π_r + (t^Q − 1) Π_r^τ`.

**Form 3, the Frenkel expansion mod `p`.** With `t = 1 + s` and `δ_i = (1+s)^(b_i) − 1`, `ord_s δ_i = p^(v_p(b_i)) =: ν_i`,

    Ψ_r(1 + s) = Σ_(k=0)^(r) C(g − k, r − k) e_k(δ_1, …, δ_g)   in F_p[s],

where the binomial coefficients are `0` or units. Fold-injectivity in these terms: at most `Q/p^a` of the `ν_i` are `≥ p^a` for
`a ≤ k − 2`, and at most one is `≥ Q`. The leading form of `e_k(δ)` at its minimal order is the `k`-th elementary symmetric function of
the leading digits of the minimal-order points, `[u^k] ∏_(c=1)^(p−1) (1 + cu)^(n_c) (mod p)` with `n_c` the number of such points with
leading digit `c`: a Krawtchouk value mod `p` (`(1+u)^(n_1)(1−u)^(n_2)` at `p = 3`). Ties between different `k` are the whole
difficulty, exactly as at `p = 2`, but the target here is only `ord < (p−1)Q`, not finiteness.

**Form 4, the layer-2 map.** `Σ_i τ_i V_i = Σ_(n ≥ 1) (−1)^(n−1) Ψ̄_(r−n)(S̄) · p_n^(τ)`, with `p_n^(τ) = Σ_i τ_i t^(n β_i) ∈ F_p[Z/Q]`
the `τ`-weighted power sums of the base. The kernel of `τ ↦ Σ τ_i V_i` contains the all-ones vector (`Σ_i V_i = r Ψ̄_r = 0` under
layer 1) and the Galois vector `β̄` (bottom digits), and the spaces of `n`-th powers shrink along the tower,
`dim span{t^(n β_i)} ≤ Q/p^(v_p(n))`. `(S_p)` says the class-carry element `K` is never in the image for a fold-injective base with
layer 1; task RK measures the rank and the distance. The prize is not proved.

### 3.2.37 Consolidated status of the base conjecture, and the two exact targets that remain `[P]`/`[T]`/`[C]` as marked

**The statement.** `(K1)_FI`: if `x ↦ x^p` is injective on `G ⊂ μ_(p^k)` then `e_r(G) ≠ 0` for every `r`. At `p = 2` this is the
pair-free base conjecture; the coset-free weakening is false at `p = 3` (§3.2.31). Equivalent forms: `(CL) + (RR_mid)` (§3.2.18,
§3.2.24); the Frégier point of an even fold-injective set lies on no lattice chord but the forced diameter (§3.2.21); the subset-sum
distribution of a partial transversal of the order-`p` subgroup is never coset-constant (§3.2.33); the layer tower in the fibre
coordinates is empty for every base (§3.2.32); `Φ_N ∤ Σ_T t^(b(T))` in `Z[t]` (§3.2.12).

**Proved this session, uniform in `N` (and in `p` where stated).** Arc theorem (Kummer with fold weights, every `p`, §3.2.13, §3.2.30);
scale lemma; mirror theorem and palindromic law (§3.2.16); one-step, two-point and Frégier laws, circle lemma, Blaschke step
(§3.2.19–22); fibre identities and the `p`-th moment law (§3.2.14, §3.2.32); the truncation law `Z[ζ]/π^(p^j) ≅ F_p[Z/p^j]` and the
layer tower with its explicit layers 1 and 2, verified exactly (§3.2.32, §3.2.34); **the full-base theorem**, every section of
maximal size `N/p` has all records nonzero with depth `< N/p`, every `p`, every `k`, every `r` (§3.2.32); **the size `N/p − 1` case**
by Lucas, and every `(g, r)` with `p ∤ C(g, r)` (§3.2.33); mirror sets of size 6 at `p = 2` (§3.2.22); the divided-difference form of
the defect induction (§3.2.34); the four polynomial forms of the mod-`p` statement (§3.2.36).

**Measured, exhaustive unless stated.** `(K1)` at `p = 2` to `N = 32`; `(K1)_FI` at `p = 3, 5, 7` to the sizes of §3.2.31; no
fold-injective record divisible by `3` to `N = 81` (sampled to `729`), depth law `(2/3)φ − 6`; at `p = 2` depth passes every fixed
power of 2 (corpus law `(M/2) log_2 M`); torsion ratios only at complementary positions, only mirror and charge cores; the circle lemma
sharp; ideal equality without torsion exists but never with equal moduli; fibre norms irreducible squares; layer 2 consistent only at
even `g ≥ 18` at the middle at `N = 64`, tower dead by layer 4 there.

**Closed routes (do not retry).** Rung dominance and the two-lemma shape; archimedean positivity; coordinate norms and mean squares;
fibre-norm factorisation; squareness of the norm and all residue tests mod 8; the squared balance (it is Parseval); the coset-free
hypothesis at odd `p`; Chebotarëv-at-prime-order methods (they are Lucas); bounded-layer arguments at `p = 2`.

**The two targets.**
1. **Odd `p`, `(S_p)`:** for a fold-injective base in layer 1, the class-carry element `K` (the second `(t^Q − 1)`-adic digit of the
   base polynomial `Σ_T t^(β(T))`) is not in the `F_p`-span of the class–point incidence vectors `V_i = Σ_(T ∋ i) t^(m(T))`. A sufficient
   condition in `s`-adic terms: `min_i D(B̄ ∖ β_i, r − 1) > D(B̄, r) − Q`, where `D(B, r) = ord_(t=1) Σ_(|T|=r) t^(β(T))` in `F_p[t]`
   is the intrinsic depth of an integer set, since `v_s(K) = D(B̄, r) − Q` and `v_s(V_i) = min(D(B̄∖β_i, r−1), Q)`; the measured margin
   (two thirds of the equations) says the true obstruction is a rank statement about the map `τ ↦ Σ_(n≥1) (−1)^(n−1) Ψ̄_(r−n) p_n^(τ)`.
   Proving `(S_3)` closes `(K1)_FI` at `p = 3` outright; the same shape at every odd `p`.
2. **`p = 2`, defect two:** for every complete section `Ĝ` (every square-root factor of `1 − X^N`) and every `r`, the map
   `x ↦ x^(r+1) E_Ĝ^(≤ r)(−1/x)` is injective on `Ĝ`; equivalently `e_r(Ĝ ∖ {x_1, x_2}) ≠ 0`. This is the regime of the deepest
   records and the first rung of the defect induction that is open; its `d`-defect generalisation is that `d` points of `Ĝ` never see
   `x^(d−1)(−x)^r E_Ĝ^(≤r)(−1/x)` as a polynomial of degree `d − 2`.

Neither target is proved. What is now settled is that any proof must use fold-injectivity as the section structure over the base, not
signs, not antipodes, not coset-freeness, not any invariant coarser than the layer tower; and that at odd primes the whole statement
lives in the finite ring `Z[ζ]/(p)` while at `p = 2` it does not. The prize is not proved.

### 3.2.38 Fold-injectivity pushed by hand: the first two conductors at every prime, and the nullity tower `[P]`

**Theorem (conductor `p²`, every prime).** `(K1)_FI` holds at `N = p²` for every `p`, in the strong form `e_r(G) ≢ 0 (mod p)`. Proof.
The base lives in `Z/p`, so a fold-injective `G` has `g ≤ p`; if `g < p` then `C(g, r) ≢ 0 (mod p)` and `e_r ≡ C(g, r) (mod π)` is a unit;
if `g = p` the base is full and the full-base theorem (§3.2.32) applies. ∎

**Theorem (`p = 3`, conductor `27`), by hand.** Every fold-injective `G ⊂ μ_27` has all records `≢ 0 (mod 3)`, hence nonzero. Proof. The
base is a set `B̄ ⊂ Z/9`. Sizes `g = 9, 8` are the full-base theorem and Lucas. For `g ≤ 7` the pairs `(g, r)` with `3 | C(g, r)`, the only
ones where layer 1 can hold, are `(3, 1), (3, 2), (4, 2), (6, 1), (6, 2), (6, 4), (6, 5), (7, 2), (7, 5)`; `r = 1` never has layer 1
(class sizes are `0` or `1`), and `r = g − 2` is the complement of `r = 2`. For `r = 2` the class of sum `s` consists of pairs
`{β, s − β}`, which are pairwise disjoint (two pairs with one common element and the same sum coincide), so `|𝒯_s| ≤ ⌊g/2⌋` and layer 1
forces `|𝒯_s| ∈ {0, 3}`: at `g = 3, 4` impossible (`C(g,2) = 3, 6` would need a class of three disjoint pairs among `≤ 4` points); at
`g = 6` all `15` pairs fall into five classes of size `3`, each a perfect matching of `B̄` by a reflection `β ↦ s_j − β`, and two such
reflections compose to a translation by `s_1 − s_2 ≠ 0` under which `B̄` is invariant, so `B̄` is a union of two cosets of `3Z/9`, whose
reflections preserving it all have `s ∈ a + b + 3Z`, three values, not five; at `g = 7` the seven classes of size `3` are matchings of
six points each, again giving a translation invariance incompatible with `|B̄| = 7`. So layer 1 never holds for `g ≤ 7` and every
record is a unit or of depth `< 9 = Q`. ∎ (This matches the measured maximum depth `8` at `N = 27` exactly.)

**The mechanism exposed: nullity descends the tower.** Layer 1 is "`B̄` is `r`-null mod `p`": `Ψ̄_r(B̄) = e_r(t^(β_1), …, t^(β_g)) = 0` in
`F_p[Z/Q]`. Frobenius is a ring endomorphism in characteristic `p`, so `e_r(t^(pβ_1), …) = Ψ̄_r^p = 0`: **the fold of an `r`-null set is
`r`-null** (as a multiset in `F_p[pZ/Q] ≅ F_p[Z/(Q/p)]`), down to the bottom, where it reads `p | C(g, r)`. So an `r`-null base carries a
whole tower of nullity conditions, one per level, the bottom one being Lucas and the next one a finite system on the bottom-digit profile
`(n_0, …, n_(p−1))` of the base (e.g. at `p = 3`: `3 | C(g,r)`, `C(g−1, r−1) Σ_i β̄_i ≡ 0`, and a third condition in `C(g−2, r−2)`).
The known `r`-null sets are the full base minus a coset or a partial coset of a subgroup (`Z/8 ∖ {3, 7}` at `r = 3`, `Z/M ∖ {0, M/2}`,
`Z/27 ∖ {a, a + 9}`), i.e. defects aligned with the tower, which is the structural reason the deep records live over near-full bases.

**What this does and does not give.** It proves `(K1)_FI` at `N = p²` for all primes and at `N = 27` by a mechanism (disjointness of
equal-sum pairs ⟹ reflections ⟹ translations ⟹ coset structure ⟹ size contradiction) rather than by enumeration; the same
disjointness gives, for odd `p` and `g < 2p`, that layer 1 fails at `r = 2` outright. It does not give a general argument: from `r = 3` on
equal-sum subsets are not disjoint and no reflection appears, and at `p = 2` the parity version of the pair argument has no size
contradiction. The closing proof is not found; the nullity tower is the right object to attack layer 1 with, and layer 1 is only the first
of the layers. The prize is not proved.

### 3.2.39 The layer-2 map measured at `p = 3` and `p = 2`: not a rank bound, the carry element is simply never in the image `[M]`

Task RK (scratch `rk_rank/`), exact over `F_p`, conventions cross-checked by an independent DP (`0` failures on `22 626` layer-1 pairs
at `p = 3`). (i) `V β̄ = 0` in every case, at both primes: the Galois vector is in the kernel, as proved in §3.2.36. (ii) At `p = 3` the
class-carry element `K` is **never** in `col(V)` (all `1620` pairs at `N = 81`, exhaustive over bases; `4482` near-full pairs at `243`;
`16 524` at `729`), with exact distance `4` to `11` at `N = 81`. (iii) The rank is **not** bounded by `Q/3`: `rank/Q` has minimum `0.26,
0.37, 0.35` and maximum `0.63, 0.82, 0.88` at `N = 81, 243, 729`; along the deepest family (full base minus two points `9` apart,
`r = (Q − 3)/3`) the rank is exactly `Q/3 + 3`, the folded matrix has rank `1`, the satisfiable prefix is `J = Q/3 − 6`, and the kernel has
dimension `g − Q/3 − 3`. So at `p = 3` the obstruction is not "too few equations are independent" but "the carry element lies outside a
column space of substantial rank", and the deepest records come from the lowest-rank systems. (iv) At `p = 2` the minimal `rank/Q`
falls with the conductor (`0.19, 0.13, 0.09` at `N = 32, 64, 128`, minimum `6` of `64` at `g = 60, r = 30`), and these low-rank systems are
exactly where consistent layer-2 sections appear (§3.2.34): the 2-adic tower is deep because the layer-2 map degenerates, the 3-adic one
is shallow because it does not. (v) The folded identity (rows `m, m + Q/3, m + 2Q/3` sum to the class matrix of the folded base) holds
and is automatic; `rank(V)` exceeds the folded rank by `6–14, 29–50, 83–155` at the three conductors, so no induction on the rank
through the fold is available.

**Consequence for target 1 of §3.2.37.** `(S_3)` is the statement `K ∉ col(V)` with `V` of rank about `Q/3` to `0.9 Q`; the proof has
to be about `K` and `V` jointly, through their common origin in the base polynomial `Π_r(t) = Σ_T t^(β(T))` (`K` its second
`(t^Q − 1)`-adic digit, `V_i = t^(β_i) Π_(r−1)^((i))` the first digits of the punctured polynomials), not about the rank. The family where
everything is explicit, the full base minus a partial coset, has `rank = Q/3 + 3` and `J = Q/3 − 6` exactly, and is the place to find the
mechanism. The prize is not proved.

### 3.2.40 The mechanism in the deepest family, and the depth-increment law that would close the odd-prime case `[T]` + `[P]` + `[C]`

**Measured (task XF, scratch `xf_family/`).** In the family `B̄ = Z/Q ∖ {0, Q/3}`, `r = (Q−3)/3`, at `N = 81, 243, 729`: the class sizes
depend only on `v_3(m)` and are all divisible by 3 (closed form by inclusion–exclusion from the cyclic-sieving counts); in the `s`-basis
the carry element `c = PK` is zero up to degree `Q/3 − 7` and nonzero at degree `j* = Q/3 − 6`, with the same leading digit pattern at all
three conductors; **every column of the layer-2 matrix has `s`-depth `≥ Q/3 − 2`**, so the first `j* + 1` rows of `W` are identically
zero, the obstruction is the single equation `e_(j*)` with `λ·c = 1`, and `v_π(e_r(G_τ)) = Q + Q/3 − 6` for **every** `τ`: the fibre
coordinates cannot reach the carry's leading digit. The full-coset defect `{0, Q/3, 2Q/3}` behaves the same (columns `≥ Q/3 − 3`, carry at
`Q/3 − 6`, `λ·c = 2`); the one-point defect is not in layer 1. At `p = 2` the wall pair `Z/M ∖ {0, M/2}` has layer-2 right-hand side
`K_m + |𝒯_m|/2 ≡ 0` identically, so `τ = 0` solves layer 2 and the solution set is the whole kernel (`2^24` at `N = 64`, `2^52` at `128`):
same geometry, carry zero, tower climbs.

**The criterion, exact `[P]`.** Under layer 1, `V_i = t^(β_i) Ψ̄_(r−1)(B̄∖β_i) = −Ψ̄_r(B̄∖β_i)` (from `Ψ̄_r(B̄) = Ψ̄_r(B̄∖β_i) +
t^(β_i) Ψ̄_(r−1)(B̄∖β_i) = 0`), so `v_s(V_i) = min(D(B̄∖β_i, r), Q)` and `v_s(K) = D(B̄, r) − Q`, where
`D(B, r) := ord_(t=1) Σ_(|T|=r) t^(β(T))` in `F_p[t]` is the depth of the canonical section of `B`. If

    (G*)      D(B̄, r)  <  Q + min_(β ∈ B̄) D(B̄ ∖ β, r),

then no `τ` cancels the leading digit of `K`, layer 2 is inconsistent, and `e_r(G_τ) ≢ 0 (mod p)` for every section over `B̄`; the depth
is then exactly `D(B̄, r)` for every `τ`, as measured in the family. **The fibre coordinates disappear:** `(G*)` is a statement about the
canonical sections alone. Rewritten through the one-point recursion with `d_β = D(B̄∖β, r) = D(B̄∖β, r−1)` (equal when the leading
parts cancel, which layer 1 forces): `D(B̄, r) = d_β + ord_s(ρ_β + t^β)`, `ρ_β = Π_r(B̄∖β)/Π_(r−1)(B̄∖β)` a unit power series, so

    (G*)  ⟺  for every β ∈ B̄ the consecutive-record ratio of the punctured base is not ≡ −t^β modulo (t − 1)^Q,

the mod-`(t−1)^Q` form of the torsion-ratio rigidity `(RR)` of §3.2.16, now in `F_p[[s]]` and with no sign structure. In words: *adding
one point to a set raises the depth of its `r`-record by less than `Q`*, a Lipschitz law for depth under one-point extension.

**Status.** `(G*)` is verified in the deepest family at three conductors and is consistent with every measured prefix (`J = v_s(K)`);
whether it holds for every layer-1 base at odd `p` is task GC; at `p = 2` the analogous right-hand side can vanish identically (the wall
pair), so the law there must be false or must take the `|𝒯_m|/2` term into account, which is exactly the extra 2-adic digit. If `(G*)`
holds at odd `p`, then `(S_p)` and hence `(K1)_FI` at odd `p` reduce to one `τ`-free inequality about subset-sum polynomials of integer
sets in `F_p[t]`. The prize is not proved.

### 3.2.41 The depth-increment law holds at `p = 3` everywhere tested and fails at `p = 2`: the odd-prime case is now one `τ`-free lemma `[T]` + `[P]`

**Measured (task GC, scratch `gc_increment/`).** `(G*)`, `D(B̄, r) < Q + min_β D(B̄∖β, r)`, holds in every `p = 3` pair: all `1620`
layer-1 pairs at `N = 81` (margin `1–4`), the `4482` near-full pairs at `243` (margin `3–6`), the `16 524` at `729` (margin exactly `4`),
and `10^6` random bases at `N = 81` across all `r` (off layer 1 it is automatic, since layer 1 is `D ≥ Q`). In every pair
`J = v_s(K) = D − Q` and `min_β D(B̄∖β, r) = min_i v_s(V_i)`: the carry is shallower than every column, which pins the depth of every
section over the base to `D(B̄, r)`. At `p = 2` the same inequality fails in most layer-1 pairs (`408` of `564` at `N = 32`, including
the wall pairs, where the right-hand side `K + |𝒯|/2` vanishes identically and the tower climbs), and even where it fails the true
criterion is membership of the mod-4 right-hand side in the column space, so `(G*)` is specific to odd `p`, as predicted.

**The puncture ladder `[M]`.** For a layer-1 base at `p = 3`, `D(B̄∖β, r)` is never constant in `β`: it equals `D_0 · 3^(v_3(β))`
capped at `D(B̄, r)`, with `D_0 = min_β D(B̄∖β, r)` attained on the `2Q/3` points prime to `3` (`7, 21, 30` at `N = 81` in the deepest
family; `25, 75, 99–102` at `243`; `79, 237, 315–318` at `729`). Removing a point multiplies the puncture depth by the `p`-adic size of the
point, the order of `ζ^β − 1`, the same quantity that governs the Frenkel expansion of §3.2.36.

**Where the odd-prime case stands `[P]` for the reduction.** By §3.2.40, `(G*)` ⟹ layer 2 inconsistent for every section over every
layer-1 base ⟹ `(S_p)` ⟹ `(K1)_FI` at odd `p`. So the base conjecture at odd primes is reduced to a single statement with no fibre,
no signs and no `τ`:

    (G*)   for a set B ⊂ [0, Q) of integers (Q = N/p, p odd) and any β ∈ B:   D(B, r) < Q + D(B ∖ β, r),

`D(·, r)` the order at `t = 1` in `F_p[t]` of the `r`-subset-sum polynomial; equivalently, *adding a point of the sector to a canonical
section raises the depth of its `r`-record by less than `Q`*; equivalently, the consecutive-record ratio of a set is never
`≡ −t^β (mod (t − 1)^Q)` for a point `β` outside it. It is a Lipschitz law for depth under one-point extension, the mod-`(t−1)^Q` shadow of
the ratio rigidity `(RR)`, and it is exactly the statement that at odd `p` the carry digit is never reachable by the fibre. The known
inputs for a proof are the one-point recursion `Π_r(B) = Π_r(B∖β) + t^β Π_(r−1)(B∖β)`, the equality `D(B∖β, r) = D(B∖β, r−1)` forced
by cancellation, the truncation law (digits below `Q` are the fold), the arc depths `v_π([Q choose j]_ζ) = Q − p^(v_p(j))`, and the
puncture ladder. The prize is not proved.

### 3.2.42 The two-defect sector sets in closed form, the ratio form of `(G*)`, and where the odd-prime proof now stands `[P]` + `[T]`

**Proposition (two defects in the sector) `[P]`.** Let `B = [0, Q) ∖ {a, b}`, `δ = a − b`, `p` any prime. By partial fractions
`S_r(B) = Σ_(j=0)^(r) (−1)^j h_j(t^a, t^b) S_(r−j)([0, Q))`, where `S_s([0,Q)) = t^(s(s−1)/2) [Q choose s]_t` has
`ord_(t=1) = Q − p^(v_p(s))` for `0 < s < Q` (the arc theorem in `F_p[t]`: `Φ_(p^i)(t) ≡ (t−1)^(φ(p^i))`, every other `Φ_d(1)` is a unit),
hence `≥ Q − Q/p` for `0 < s < Q`, while the `j = r` term is the `q`-integer `t^(br) [r+1]_(t^δ)` of order
`p^(v_p(δ)) (p^(v_p(r+1)) − 1)`. Therefore

    D(B, r) = p^(v_p(δ)) · (p^(v_p(r+1)) − 1)      whenever this is  < Q − Q/p,

and otherwise `D(B, r) ≥ Q − Q/p` is decided by cancellation among the `q`-binomial terms (the carry regime). Measured at `p = 3`,
`N = 81`: the formula holds for every pair `(a, b)` and every `r` with value below `Q` (`8721` values), and the sole carry-regime case,
`v_3(δ) = 2`, `r ∈ {8, 17}`, is exactly the deepest family with `D = Q + Q/3 − 6`. So the deep records of the sector arise when both
the defect separation and `r + 1` are highly `p`-divisible, the `q`-integer term sinks below the `q`-binomial floor, and the depth is
set by the carries of the `q`-binomials: the `q`-integer analogue of the arc depth `Q − p^(v_p(r))`.

**The ratio form, measured to be exact `[T]`.** In every `(pair, β)` at `p = 3` (`26 352` at `N = 81`, `350 730` at `243`,
`3 982 284` at `729`), `ord S_r(B∖β) = ord S_(r−1)(B∖β)`, so `ρ_β = S_r(B∖β)/S_(r−1)(B∖β)` is a unit power series and
`ord_s(ρ_β + t^β) = D(B, r) − D(B∖β, r)` exactly; its maximum is `0.963Q, 0.963Q, 0.984Q`, always below `Q`: this is `(G*)`, with
margin `Q − max`. The puncture ladder holds exactly after re-centring at a defect point on near-full bases (`D(B∖β, r) = D_0 p^(v_p(β−a))`
until capped at `D`), and not on small bases where the minimum spreads over several `p`-adic classes; the margin at `N = 81` depends only
on the `(g, r)` class, takes the values `1, 2, 3, 4`, and `D_0 = g mod 9` in every class. So the only general statement is margin `≥ 1`,
and `1` is attained (`g = 22`).

**Where the odd-prime proof stands.** `(K1)_FI` at odd `p` ⟸ `(S_p)` ⟸ `(G*)`: *for `B ⊂ [0, Q)` and `β ∈ B`,
`ord_(t=1) S_r(B) < Q + ord_(t=1) S_r(B ∖ β)` in `F_p[t]`*, equivalently `ord_s(ρ_β + t^β) < Q`. It is proved in the formula regime of
the two-defect sector sets (there `D < Q`), it is measured without exception to `N = 729`, its sharp constant is `1`, and the structure
behind it in the explicit families is the competition between a `q`-integer term carrying `p^(v_p(δ))(p^(v_p(r+1)) − 1)` and the
`q`-binomial floor `Q − Q/p`. A proof for every `B` would have to control `ord(ρ_β + t^β)` for a unit ratio of consecutive records of
an arbitrary sector set; the inputs are now all exact: one-point recursion, equal punctured depths at `r` and `r − 1`, the arc depths, the
truncation law, the ladder on near-full bases. The prize is not proved.

### 3.2.43 Frobenius descent: the one-defect theorem in one line, the two-defect dichotomy at every prime, the Frobenius horizon `Q − Q/p`, and the Newton form `[P]` + `[D]`

**The companion summary `[D]`.** `concise_research_summary_cyclotomic_nonvanishing.md` (24 Oct) is a compression of this programme:
its identities (1)–(26) are the fold identity, Graeffe, the partial fractions of §3.2.42, the injectivity form of §3.2.33, the
divisibility/carry tower of §3.2.32 and the sheet balance; its `v_π(c_k) = M − 2^(v_2 k)` for complete sections is the full-base theorem
through the truncation law; its open target is ours (two defects at `p = 2`). It contains no technique outside §3.2.13–3.2.42, and its
"strict resonance" remark is an `r`-classification, not used. What it prompts is to read the quotient recurrence `a_r = Σ_s (−1)^s
H_s(u,v) c_(r−s)` through the fold instead of through valuations of its terms. That gives the following.

**Lemma (a nonzero `q`-integer at a `p`-power root of unity is never divisible by `p`) `[P]`.** Let `q = ζ_N^d`, `N = p^k`, `p^a ∥ d`
(`a < k`), `n ≥ 1` with `q^n ≠ 1`, i.e. `a + v_p(n) ≤ k − 1`. With `π = 1 − ζ_N`, `v_π(1 − ζ_N^j) = p^(v_p j)` for `v_p(j) < k`, so
`v_π([n]_q) = v_π(q^n − 1) − v_π(q − 1) = p^(a + v_p n) − p^a < p^(k−1) ≤ p^(k−1)(p − 1) = v_π(p)`. ∎

**Theorem (Frobenius descent) `[P]`.** For every finite multiset `A` of roots of unity and every prime `p`, `(1 + aX)^p ≡ 1 + a^p X^p
(mod p)` gives `E_(A^p)(X^p) ≡ E_A(X)^p (mod p)`, hence `e_r(A^p) ≡ e_r(A)^p (mod p)` and `e_r(A) = 0 ⟹ p | e_r(A^p)`. If
`A ⊂ μ_N` (`N = p^k`) is fold-injective with fold `A^p = μ_Q ∖ Y` (`Q = N/p`; `Y` = the missing fold points, `|Y| = d` = the defect
number), then `E_(μ_Q)(X) = 1 − (−X)^Q` gives `e_r(A^p) = (−1)^r h_r(Y)` for `r < Q`, with `h_r` the complete homogeneous symmetric
function. So **a zero record of `A` forces `p | h_r(Y)` in `Z[ζ_Q]`**.

(i) `d = 1`: `h_r(y) = y^r` is a unit. Every record of a one-defect transversal is nonzero at every prime and every `r`; the Lucas
argument of §3.2.32 is replaced by one line.

(ii) `d = 2`: `h_r(y_1, y_2) = y_2^r [r+1]_(y_1/y_2)`, so by the lemma `e_r(A) = 0 ⟹ (y_1/y_2)^(r+1) = 1 ⟺ y_1^(p^ν) = y_2^(p^ν)`
with `p^ν ∥ r + 1`: **the two missing fold points collide `ν` rungs further down the tower.** Equivalently the fold's own `r`-record
vanishes, `e_r(A^p) = 0`. With `y_1/y_2 = ζ_Q^δ`, `p^α ∥ δ`, the condition is `α + ν ≥ k − 1`, which is exactly the complement of the
formula regime of §3.2.42 (`p^α(p^ν − 1) < Q − Q/p ⟺ α + ν ≤ k − 2`): the sector two-defect proposition and its boundary are a
two-line consequence of Frobenius descent, at every prime, and the hard regime is intrinsic. At `p = 2` every even `r` has `ν = 0`, so
**all even records of a two-defect set are units** (`v_π = 0`, `≡ C(M−2, r) ≡ 1 (mod π)`), and the hard regime is `r` odd with
`(y_1/y_2)^(r+1) = 1`; the wall pair `Y = {1, −1}` is hard at every odd `r`, and at `p = 3` the hard pairs `δ = Q/3`, `3 | r + 1`
are precisely the deepest family of §3.2.42.

(iii) **The Frobenius horizon `[P]`.** Let `ē_r(A)` be the reduction of `e_r(A)` in `Z[ζ_N]/p ≅ F_p[t]/(t − 1)^(Q(p−1))`. Since
`x ↦ x^p` is `t − 1 ↦ (t − 1)^p` on this ring, `p | e_r(A)^p ⟺ ord_(t−1) ē_r(A) ≥ Q − Q/p`. So Frobenius descent sees exactly the
first `Q − Q/p` of the `Q` digits of layer 1 and nothing beyond: the `q`-binomial floor of §3.2.42 **is** the horizon of the mechanism
"nullity descends the tower" of §3.2.38. This is why that mechanism closes `d = 1`, the easy half of `d = 2`, and the full base, and
cannot by itself reach the hard regime, where the depth exceeds `Q − Q/p` by construction.

**The hard regime at `p = 2`, exact `[P]`.** For two defects with `(y_1/y_2)^(r+1) = 1` (`r` odd), Graeffe with `e_r(A²) = 0` reads
`a_r² = 2 Σ_(i ≥ 1) (−1)^(i+1) a_(r−i) a_(r+i)`. The odd-`i` terms are products of even records, hence of units; so
`v_π(a_r) = M/2 + ½ v_π(U + 2U′)` with `U = Σ_(i odd) a_(r−i) a_(r+i)` and `U′` the even-`i` part, and the Hankel determinant
`Δ_r = a_(r−1) a_(r+1) − a_r²` is a unit. The two-defect statement at `p = 2` is therefore the bilinear statement `U + 2U′ ≠ 0` on the
record sequence of `A` itself; its leading digit is the parity of the number of odd `i ≤ min(r, M−2−r)`, i.e. the first digit beyond the
horizon, and the deeper digits are the layer tower in these coordinates. No new information, one cleaner coordinate.

**Newton form `[P]` + `[D]`.** For pair-free `A ⊂ μ_N` (`p = 2`) the even power sums are fold data, `p_(2i)(A) = p_i(A²)`, and the odd
ones are one Galois orbit: `p_j(A) = σ_j(P)` for odd `j`, `P := p_1(A) = Σ_(a ∈ A) a`. By Newton, `r e_r = Σ_(j=1)^r (−1)^(j−1) e_(r−j)
p_j`, every record is a universal polynomial with rational coefficients in `P, σ_3 P, σ_5 P, …` and the fold data, and `P` determines
the signs (distinct exponents in `[0, M)` are part of a `Z`-basis). For two defects, `p_(2i)(A) = −(y_1^i + y_2^i) =: −π_i` for
`0 < i < M`, so `e_1 = P`, `2 e_2 = P² + π_1`, `6 e_3 = P³ + 3π_1 P + 2 σ_3(P)`. At the wall pair (`π_1 = 0`): `e_3(A) = 0 ⟺ P³ =
−2 σ_3(P)`, with `v_π(P) = v_π(u + v) = 2^α = M/2`, so both sides have valuation `3M/2`: tied exactly in the hard regime, as the
identity must be. `[D]` The Newton form puts the whole sign vector into one algebraic integer and its conjugates, and a zero record is a
twisted polynomial relation on the Galois orbit of `P`; whether this carries a mechanism (a height or a Galois-module argument on `P`)
is open.

**Status `[D]`.** Proved here: the `q`-integer lemma, Frobenius descent with the explicit fold records `(−1)^r h_r(Y)`, the one-defect
theorem at every prime, the two-defect dichotomy at every prime with the hard regime characterised intrinsically, the Frobenius horizon
`Q − Q/p`, the unit even records and unit Hankel determinant in the hard regime at `p = 2`. Open: the hard regime (`U + 2U′ ≠ 0` at two
defects; `(G*)` beyond the two-defect formula regime at odd `p`). The prize is not proved.

### 3.2.44 Two defects at `p = 2`: a zero forces `u^(r+1) = v^(r+1)`, the open regime is exactly "layer 1 passes", the tie structure there, and the sheet determinant `[P]` + `[D]`

**Setting.** `G ⊂ μ_N` a complete section, `u ≠ v ∈ G`, `A = G ∖ {u, v}`, `a_r = e_r(A)`, `ω = u/v` (a `2`-power root of unity, `ω ≠ ±1`),
`2^ν ∥ r + 1`, `2^α = v_π(u − v)`. Quotient recurrence: `a_r = Σ_(k=0)^r (−1)^(r−k) H_(r−k)(u, v) c_k`, `H_s = v^s [s+1]_ω`,
`c_k = e_k(G)` with `v_π(c_k) = M − 2^(v_2 k)` for `0 < k < M` (full-base theorem, sign-independent), `c_0 = 1`.

**Theorem `[P]`.** If `u^(r+1) ≠ v^(r+1)` then `a_r ≠ 0`, and for every sign vector
`v_π(a_r) = v_π(u^(r+1) − v^(r+1)) − v_π(u − v)`.
Proof. The `k = 0` term is `H_r = (u^(r+1) − v^(r+1))/(u − v) ≠ 0`. Case `ω^(r+1) ∉ {±1}`: `v_π(H_r) = 2^α(2^ν − 1) < M/2 ≤` every
other term (§3.2.42, §3.2.43). Case `ω^(r+1) = −1` (`ω` of order exactly `2^(ν+1)`, `α + ν = m`): `H_r = 2u^(r+1)/(u − v)`,
`v_π(H_r) = M − 2^α`. A term `k ≥ 1` has valuation `v_π(H_(r−k)) + M − 2^(v_2 k)`; if `v_2(k) < ν` then `v_2(r+1−k) = v_2(k)` and
`v_π(H_(r−k)) = 2^(α + v_2 k) − 2^α > 2^(v_2 k) − 2^α` since `α ≥ 1`; if `v_2(k) ≥ ν` then `ω^(r+1−k) ∈ {±1}`, so `H_(r−k)` is `0`
or has valuation `M − 2^α`, and the term is absent or deeper by `M − 2^(v_2 k) > 0`. So `k = 0` is the unique minimum. ∎

Hence **a zero two-defect record forces `u^(r+1) = v^(r+1)`**, i.e. `ω ∈ μ_(2^ν) ∖ {±1}` (so `ν ≥ 2`, `r ≡ 3 (mod 4)`), and not only
the fold collision `y_1^(2^ν) = y_2^(2^ν)` of §3.2.43: the boundary sub-case `ω` of order `2^(ν+1)` (the wall pairs at `r ≡ 1 (mod 4)`,
depth exactly `M/2`; `ω = ζ_8` at `r = 3`, depth `M − 4`) is closed by the unique minimum. In the one-defect map
`Φ(g) = e_(r+1)(G ∖ g) = (−g)^(r+1)(1 + O(π^(M/2)))`, equal values force equal leading terms exactly. At odd `p` the analogous boundary
(`ω^(r+1) ∈ μ_p ∖ {1}`) is **not** closed this way: there `v_π(H_r) = Q − p^a ≥ Q − Q/p` ties with the `q`-binomial floor, and the
deepest family of §3.2.42 (`δ = Q/3`, `3 ∥ r + 1`) lives exactly there. The `p = 2` statement is special because `v_π(−1 − 1) = v_π(2) = M`
is the largest value a difference of roots of unity can take.

**The open regime is exactly "layer 1 passes" `[P]`.** Let `ω` have order `2^j`, `2 ≤ j ≤ ν`, so `H_s = 0 ⟺ 2^j | s + 1 ⟺ 2^j | k`
(`k = r − s`, using `2^j | r + 1`). The surviving terms have `v_2(k) < j ≤ ν`, hence `v_2(r+1−k) = v_2(k)` and valuation
`M − 2^α + 2^(v_2 k)(2^α − 1)`, with `α = m − j + 1 ≥ 2`. So: **all odd `k` tie at `M − 1`** (there `H_(r−k) = v^(r−k)[odd]_ω` is a
unit and `c_k = (1 − ζ)^(M−1) · (1 + O(π))`), their number `(r+1)/2` is even, so they cancel modulo `π^M`; every even `k` is at
`≥ M + 2^α − 2 ≥ M + 2`. Therefore `D(B, r) ≥ M` in the open regime and `< M` outside it: for two defects at `p = 2`,
**layer 1 passes ⟺ `u^(r+1) = v^(r+1)`**, and the whole difficulty is the second and later digits of the tied odd-`k` sum
`U_1 = Σ_(k odd ≤ r) v^(r−k) [r−k+1]_ω c_k`, whose sign dependence enters from digit `M` on (`c_k = c_k^(0) + π^M·(flip terms)`,
`c_k^(0) = ζ^(k(k−1)/2) [M choose k]_ζ` the Gaussian binomial of the canonical section). This is the exact form of the refuted no-tie
lemma of §3.2.13: the ties are precisely the odd `k`, always an even number of them.

**Sheet determinant `[P]`.** Choose the signs of `u, v` so that `a, b ∉ F` (`a_r` does not depend on them). With `f = E_(ζ^F)`,
`g = E_(ζ^(B∖F))` (canonical records of the two sheets, `B = Z/M ∖ {a, b}`), `E_A(X) = g(X) f(−X)` and `E_(A_0)(X) = g(X) f(X)`
for the canonical two-defect set `A_0 = ζ^B`. Writing `f = f_e(X²) + X f_o(X²)` etc.,
`E_o^(A) = f_e g_o − f_o g_e`, `E_o^(A_0) = f_e g_o + f_o g_e`, `E_e^(A) = f_e g_e − Y f_o g_o`, `E_e^(A_0) = f_e g_e + Y f_o g_o`,
so the odd records of `A` are the coefficients of a `2 × 2` determinant of the sheets' Pell coordinates, and
`a_r = a_r^(0) − 2 Σ_(n odd) e_n(ζ^F) e_(r−n)(ζ^(B∖F))`, `a_r = −a_r^(0) + 2 Σ_(n even) e_n(ζ^F) e_(r−n)(ζ^(B∖F))`.
The two-defect statement in the open regime is therefore the sign-free statement
**`2 Σ_(n odd) e_n(ζ^F) e_(r−n)(ζ^(B∖F)) ≠ e_r(ζ^B)` for every bipartition `F ⊔ (B ∖ F)` of the base**: the canonical record of the
base is never twice the odd cross-correlation of the canonical records of a bipartition. The Gram form: with `W_f = f_e² − Y f_o²`,
`W_g = g_e² − Y g_o²`, `W_f W_g − (E_e^(A))² = −Y (E_o^(A))²`; the `2 × 2` matrix `Ω = [[f_e, f_o], [g_e, g_o]]` has `det Ω = E_o^(A)`
and permanent `E_o^(A_0)`.

**Status `[D]`.** Two defects at `p = 2` are now closed outside the regime `u^(r+1) = v^(r+1)`, with the exact sign-independent
valuation; inside it layer 1 passes, the leading ties are the odd-`k` terms, and the statement is the bipartition inequality above.
The closing mechanism for that inequality is not found. The prize is not proved.

### 3.2.45 The open regime at `p = 2` is a coset problem: `i`-doubled quarter-transversals, the Pell-coordinate Wronskian for the wall case, and the group-ring form `[P]` + `[D]`

**Coset structure `[P]`.** By §3.2.44 a two-defect pair `{u, v} ⊂ G` is open for `r` iff `u/v ∈ μ_(2^ν)`, `2^ν ∥ r + 1`, i.e. iff `u, v`
lie in the same coset `K = u μ_(2^ν)`. Since `−1 ∈ μ_(2^ν)`, `G ∩ K` is a complete section of `K` (`2^(ν−1)` points), and **every pair
inside `G ∩ K` is open, every pair across cosets is closed.** So the two-defect statement at `p = 2` is: for every complete section `G`,
every `r`, and every coset `K` of `μ_(2^ν)`, the one-defect map `Φ_G(x) = e_(r+1)(G ∖ x)` is injective on `G ∩ K`. On `K` the leading
term `(−x)^(r+1) = x^(r+1)` is constant, so with `T = E_G^(≤ r+1)` and `T(ηy_0) = Σ_(ρ mod 2^ν) T_ρ(y_0) η^ρ`, `T_ρ = Σ_(k ≡ ρ, k ≤ r+1)
c_k y_0^k`, the statement is the injectivity of a polynomial of degree `< 2^ν` in `η ∈ μ_(2^ν)` on a complete section of `μ_(2^ν)`.
Each `T_ρ`, `ρ ≢ 0`, is a sum of exactly `(r+1)/2^ν` terms (an **odd** number), all at valuation `M − 2^(v_2 ρ)` with leading digit `1`,
so `v_π(T_ρ) = M − 2^(v_2 ρ)` exactly; `T_0 = 1 + O(π^(M − 2^ν))`. The difference `T(ηy_0) − T(η′y_0)` has its `2^(ν−1)` odd-`ρ` terms
tied at `M + 2^(m+1−i) − 1` (`η′/η` of order `2^i`), an even number, which is the odd-`k` tie of §3.2.44 seen on the small group.

**`i`-doubled transversals `[P]`.** In every `μ_4`-coset `C ⊂ μ_N` a complete section is an adjacent pair `{x_C, i x_C}` for a unique
`x_C ∈ C`. Hence, for an open pair with `u/v ∈ μ_4` (the wall pairs up to rotation, the only open pairs when `ν = 2`, i.e. `r ≡ 3 (mod 8)`):
`A = G ∖ {u, v} = S ⊔ iS`, `S = {x_C : C ≠ uμ_4}` a **`μ_4`-transversal** of `μ_N ∖ uμ_4` (`|S| = M/2 − 1`, `S⁴ = μ_(M/2) ∖ {u⁴}`
a one-defect set two rungs down, `S² = ` a complete section of `μ_M ∖ {±u²}`, a wall set one rung down); for a general open pair
(`u/v ∈ μ_(2^ν) ∖ μ_4`): `A = S′ ⊔ iS′ ⊔ {p_u, p_v}` with `S′` a `μ_4`-transversal of `μ_N` minus the two cosets and `{p_u, p_v}` =
the partners of `u, v`, itself an open pair. The sign bits become rotation classes: rotating `x_C` by `i` flips `x_C` in `A`, by `i³`
flips `i x_C`, by `−1` flips both. **All records of a `μ_4`-transversal are units**: `e_j(S) ≡ e_j(S_0) (mod 1 − i)` with `S_0` the
canonical arc of length `M/2` minus a point, whose `j`-record is `(−ζ^(a_0))^j + O(π^(M/4))`.

**The wall case as a Pell Wronskian `[P]`.** With `E_S = E_e(X²) + X E_o(X²)` (so `E_e² − Y E_o² = E_(S²)(−Y)`), and `E^((c))` the
decimations of `E_S` by `j mod 4`, `E_A = E_S(X) E_S(iX)` gives for `k ≡ 0, 1, 2, 3 (mod 4)`:
`e_k(S ⊔ iS) = [X^k](E^((0))² − E^((2))²)`, `(1+i)[X^k](E^((0))E^((1)) − E^((2))E^((3)))`, `i[X^k](E^((1))² − E^((3))²)`,
`(1−i)[X^k](E^((0))E^((3)) − E^((1))E^((2)))`. For `r = 2s + 1 ≡ 3 (mod 4)` the last is the determinant of the `2 × 2` matrix of
decimations, and in Pell coordinates
`(1 + i) a_r = [Y^s] ( E_e(−Y) E_o(Y) − E_e(Y) E_o(−Y) ) = 2 Σ_(k=0)^s (−1)^k e_(2k)(S) e_(r−2k)(S)`,
equivalently `(1+i) a_r = 2 [X^r] E_S(X) E_e(−X²)`. So the wall problem at conductor `N` is: for a square-root factorisation
`E_e² − Y E_o² = E_(S²)(−Y)` of a wall set `S²` at conductor `M`, the odd coefficients of the Wronskian-type form `E_e(−Y)E_o(Y)` do not
vanish. All `e_j(S)` are units, the `(r+1)/2` terms of the alternating sum have leading digit `1`, their number is even, and the
cancellation of the first digit is layer 1. For `r ≡ 1 (mod 4)` the corresponding form `E^((0))E^((1)) − E^((2))E^((3))` is a unit
(§3.2.44, depth exactly `M/2`).

**Group-ring form `[P]` + `[D]`.** For a base `B` of size `g`, `Θ_r := e_r(ζ^(β_1) x_1, …, ζ^(β_g) x_g) ∈ O[x]/(x_i² − 1)`,
`O = Z[ζ]_((π))`, has evaluations `a_r(τ)` at `x_i = (−1)^(τ_i)`, so `(K1)` at `p = 2` says **`Θ_r` is a non-zero-divisor of the Boolean
group algebra** (a unit of `Q(ζ)[F_2^g]`). In `y_i = x_i − 1` (`y_i² = −2 y_i`): `Θ_r = Σ_(S ⊂ B) Ψ_r(⊇ S) y^S` with `Ψ_r(⊇ S) =
ζ^(σ(S)) e_(r−|S|)(ζ^(B∖S))` the canonical records of the punctured base, the flip-set expansion `a_r(F) = Σ_(S ⊂ F) (−2)^|S| Ψ_r(⊇S)`
being Möbius-invertible. With the weight `w(y_i) = M = v_π(2)` the relation is homogeneous, `gr_w` is `F_2[π̄, ȳ]/(ȳ_i(ȳ_i + π̄^M))`
(reduced, not a domain), and `v_π(a_r(τ)) = w(Θ_r) = min_S (D(B∖S, r−|S|) + M|S|)` exactly when the number of minimising `S ⊂ F` is
odd, deeper otherwise: the layer tower is the initial-form filtration of `Θ_r`, and `Θ_r` is a unit of `O[F_2^g]` iff `C(g, r)` is odd
(the Lucas case); otherwise it lies in the maximal ideal and the question is zero-divisor or not.

**Status `[D]`.** The open two-defect regime at `p = 2` is now a problem on `μ_4`-transversals with unit records, in the wall case the
non-vanishing of odd coefficients of `E_e(−Y)E_o(Y)` for Pell coordinates of a square root of a wall set one rung down. This is a genuine
descent in the conductor (`S² ` is the same kind of object at `M`), but the induction hypothesis (records of `S²` nonzero) constrains
`E_e² − Y E_o²`, not `E_e(−Y)E_o(Y)`; the step is not found. The prize is not proved.

### 3.2.46 The open regime as a deformation: symmetric doublings of a quarter-transversal, the record as a value at `w = 2` of a polynomial with unit leading coefficient, and the `2`-adic series around the antipodal point `[P]` + `[D]`

**Correction to §3.2.45 `[X]`.** For `A = S ⊔ iS` the set `S²` is a complete section of `μ_M ∖ {±1}`, i.e. a **one-defect** set at
conductor `M` (its fold is `μ_(M/2) ∖ {1}`), not a wall set; by §3.2.43(i) all its records are units, so `E_(S²)(−Y)` has unit
coefficients and the "induction hypothesis one rung down" is empty. The whole difficulty is the choice of square roots, i.e. `S` itself.

**The doubling family `[P]`.** For a finite `S ⊂ μ_N` and an angle `θ` put `D_θ(S) = e^(iθ) S ⊔ e^(−iθ) S`. Then
`E_(D_θ(S))(X) = Π_(x ∈ S) (1 + c·xX + x²X²)`, `c = 2 cos θ`,
and the wall two-defect set is the doubling at `θ = π/4` up to rotation: `E_A(X) = E_(D_(π/4)(S))(ζ_8 X)`, since `1 + (1+i)xX + ix²X²`
becomes `1 + √2·xX + x²X²` under `X ↦ ζ_8^(−1) X`. Expanding the product,
`e_r(D_θ(S)) = Σ_(j ≡ r (2)) c^j Λ_j^((r))(S)`, `Λ_j^((r)) = Σ_(J ⊂ S, |J| = j) (Π J) · e_((r−j)/2)((S ∖ J)²)`,
(the points of `J` contribute the linear term, the others the quadratic one), so for odd `r ≤ |S|`
`a_r(A) = ζ_8^r · √2 · λ_r(2)`, `λ_r(w) := Σ_(l=0)^s Λ_(2l+1)^((r)) w^l`, `s = (r−1)/2`,
a polynomial in `w = c² = 4cos²θ` of degree `s` with **unit leading coefficient `Λ_r^((r)) = e_r(S)`** (§3.2.45: all records of a
`μ_4`-transversal are units) and constant term `Λ_1^((r)) = Σ_(x ∈ S) x · e_s(S² ∖ x²) = Σ_(j=0)^s (−1)^j e_(s−j)(S²) p_(2j+1)(S)`,
a pairing of the (unit) records of the one-defect set `S²` with the Galois orbit `p_(2j+1)(S) = σ_(2j+1)(Σ_(x∈S) x)`. Records of
`D_θ(S)` for `|r| > |S|` follow from the Hermitian symmetry. **So the wall two-defect record is the value at `w = 2` of `λ_r`, whose
values at `w = 4cos²θ` are the `r`-records of the other doublings**: `w = 4` is `S ⊔ S`, `w = 0` is the antipodal set `iS ⊔ −iS`
(all odd records zero), `w = 2` is the two-defect set. A zero record means `2` is a root of `λ_r`.

**The `2`-adic series `[P]`.** Since `v_π(√2) = M/2`, `λ_r(2) = Λ_1 + 2Λ_3 + 4Λ_5 + …` is the expansion of the record around the
antipodal point `θ = π/2` in the `2`-adically small parameter `c² = 2`: `Λ_(2l+1)` collects the configurations in which exactly
`2l+1` points of `S` enter linearly. Layer `1` of `a_r` is `(1+i) | Λ_1`; layer `2` is `v_π(Λ_1) ≥ M` together with
`Λ_1/2 + Λ_3 ≡ 0 (mod 1+i)`; the depth law `(M/2) log₂ M` of the corpus says that for the extremal `S` the first about `½ log₂ s`
terms of this series cancel and no more. For the middle record `r = |S|`, dividing by the unit `Π S`,
`λ_(|S|)(w)/ΠS = w^s + D_1(S) w^(s−1) + … + D_s(S)`, `D_t(S) = Σ_(P, Q ⊂ S disjoint, |P| = |Q| = t) (ΠP)(conj ΠQ) ∈ Z[ζ + ζ̄]`,
a **monic** polynomial with real coefficients (the disjoint `t`-autocorrelations of `S`; `D_0 = 1`, `D_1 = |Σ_(x∈S) x|² − |S|`), and
`a_mid = unit · Σ_t 2^(s−t) D_t(S) = unit · ∫_0^(2π) Π_(x∈S) (√2 + 2cos(φ + arg x)) dφ/2π`.
At `N = 16` this is `|Σ_(x∈S) x|² − 1`, nonzero by Lam–Leung (`1` would have to pair with a `−1` that no `x x̄′` with
`x, x′` in distinct `μ_4`-cosets can supply).

**The fibre at `1` `[D]`.** `Σ_t 2^(s−t) D_t` is a nonnegative integer combination of roots of unity, the configuration `(∅, ∅)`
contributing `2^s` to the fibre of `1`. By Lam–Leung a zero needs the fibre of `−1` to carry the same weight, i.e. with
`c_t^± = #{(P,Q) : ΠP = ±ΠQ}` (disjoint, `|P| = |Q| = t`, `c_1^± = 0` since `S` is pair-free and has distinct points),
`Σ_(t ≥ 2) 2^(−t) (c_t^− − c_t^+) = 1`: the antipodal balanced pairs, weighted by `2^(−t)`, must outweigh the equal ones by exactly
one. This is one of the `M` sheet-balance equations (the one at the trivial fibre) in the doubling coordinates; whether it alone is
impossible is open (pairs with `ΠP = −ΠQ` exist from `N = 32` on).

**Status `[D]`.** The wall case of the open regime is: `2` is never a root of `λ_r(w)`, a polynomial of degree `(r−1)/2` with unit
leading coefficient whose values on `[0, 4]` are the records of the doubling family of `S`. Not proved. The prize is not proved.

### 3.2.47 HR data: depth levels are a flag of parity conditions on flip classes, organised by the `2`-adic valuation of the exponents; the parity-digit lemma; the shape of a rung-by-rung proof `[T]` + `[P]` + `[D]`

**Task HR (experiment agent, scratch `hr_hard/`, `REPORT_HR.txt`) `[T]`.** Two defects, `p = 2`, hard regime. Sanity checks S1–S4
of §3.2.43–44 hold in every instance (`N = 32`: 13.8M, 11.5M, 2.2M, 2.2M checks; `N = 64` subsamples); the Hankel determinant `Δ_r` is
a `π`-adic unit always but a global unit almost never (`|N(Δ)| = 1` in 29 of 34 814 at `N = 32`, 0 of 23 361 at `N = 64`), so §3.2.44's
"unit" is to be read `π`-adically. Findings:
(1) At `N = 32` the depth histogram over all `2^14` sign vectors depends only on `(α, r)`: `α = 1, r = 7`: `14` constant; `α = 2`:
`12` (`r = 3, 11`), `20` (`r = 7`); wall `α = 3`: `8` at `r ≡ 1 (4)`, `16` at `r = 3, 11`, `22` or `24` (half each) at `r = 7`. On the
boundary `α + ν = m` the formula `2^α(2^ν − 1)` holds with constant depth (§3.2.44 confirmed).
(2) **The maximisers are not structured.** They form an affine subspace of `F_2^(M−2)` of large dimension (`N = 32`: all of the cube or
a hyperplane; `N = 64` wall `r = 15`: exactly the layer-2 solution space, dim `24`, all `2^24` points at depth `64 = 2M`; `N = 128`
wall `r = 31`: dim `40`, codim `22`, all sampled points at depth `160 = 2.5M`, the corpus value), with hundreds to millions of
symmetry orbits. Symmetrisation is dead as a mechanism.
(3) **The levels nest as a flag of affine subspaces**, each cut by sign-parity equations over unions of the classes
`{x, −x, M/2 + x, M/2 − x}` (orbits of the stabiliser `x ↦ ±x + c`, `c ∈ {0, M/2}`, of the wall pair), **first on the odd exponents,
then on the exponents `≡ 2 (mod 4)`, …**: the depth climbs by one rung of the `2`-adic valuation of the exponent classes at a time
(`N = 64`, wall `r = 15`, depth `≥ 60`: even parity on each of `{1,15,17,31}, {3,13,19,29}, {5,11,21,27}, {7,9,23,25}`). Inside each
hull the depth is constant. The canonical section is the minimiser except at the wall (`N = 32, r = 7`: a maximiser for four of the
eight wall pairs; `N = 128, r = 31`: depth `154`, not a maximiser), so some equations are inhomogeneous.
(4) At `N = 256`, wall, `r = 63`, the refinement reached `406 = 3M + 22` and the top level is no longer affine: beyond `3M` the
quadratic terms of layer 3 decide.

**Parity-digit lemma `[P]`.** Let `G_1` be a complete section of `μ_M` with flip set `F` relative to the canonical section
`{ζ_M^a : a < M/2}`. Then for every `1 ≤ j ≤ M/2`,
`e_j(G_1) ≡ e_j(G_1^((0))) + 2·(|F| mod 2) (mod 2π_M)`.
Proof: mod `4`, `e_j(G_1) = e_j^((0)) − 2 Σ_(x∈F) x e_(j−1)(G_1^((0)) ∖ x)`, and mod `π_M` each summand is `C(M/2 − 1, j − 1) ≡ 1`
(Lucas, `M/2 − 1` all ones). ∎ So the first sign-dependent digit of **every** record of a complete section is the flip parity,
uniformly in `j`. With the frequency decimation `A = A_0 ⊔ ζG_1` (even/odd exponents; for the wall pair `A_0 = G_0 ∖ {1, i}` is a wall set
at conductor `M` and `G_1` is complete), `e_r(A) = Σ_j ζ^j e_j(G_1) e_(r−j)(A_0)` gives
`e_r(A) = e_r(A_0 ⊔ ζG_1^((0))) + 2 ε_1 Ξ(A_0) + O(2π_M)`, `Ξ(A_0) = Σ_(j=1)^r ζ^j e_(r−j)(A_0) = [X^r] E_(A_0)(X) ζX/(1 − ζX)`,
`ε_1 = |F| mod 2`: the odd-exponent flip parity enters through the explicit multiplier `Ξ`, whose reduction mod `π` is
`#{k < r even} = (r+1)/2`, a unit for `r ≡ 1 (4)` and `0` for `r ≡ 3 (4)`. The `O(2π_M)` term carries the finer data of `F`
(which points, by class), and the recursion continues inside `A_0` at conductor `M`: `A_0 = A_(00) ⊔ ζ_M G_(11)` with `G_(11)` a complete
section of `μ_(M/2)` whose flip parity is the parity on exponents `≡ 2 (mod 4)`, and so on down to the `μ_4`-level. This is the flag
of (3), read as the decimation tower.

**Shape of the proof `[D]`.** The data say the depth of a two-defect record is a function of the flip vector through class parities,
rung by rung in the `2`-adic valuation of the exponents, with constant depth on each hull; a proof must (i) at each rung isolate the
digit at which the rung's parity (and, beyond `3M`, its pair data) enters, with its canonical multiplier (`Ξ` at rung one), (ii) show
the multipliers' valuations are what they are (`q`-binomial arithmetic of the canonical sets `A_0, A_(00), …`), and (iii) exhibit the
`τ`-independent digit left after the last rung. The depth is then bounded by a sum over the `log₂ M` rungs, which is the depth law
`(M/2) log₂ M`, and the record cannot vanish. None of (i)–(iii) is done beyond rung one. The prize is not proved.

### 3.2.48 New technique: the defect-completion calculus. Exact layer-2 columns of the wall base as products of `q`-integers; the rung structure, the classes and the first digits of HR are theorems `[P]` + `[T]` + `[D]`

**The calculus `[P]`.** For a canonical base with defect set `D` (the removed points as roots of unity) and flip set `F`, the flip-set
expansion of §3.2.45 reads `a_r(F) = Σ_(S ⊂ F) (−2)^|S| Ψ_r(⊇S)`, and by partial fractions
`Ψ_r(⊇S) = ζ^(σ(S)) Σ_(t ≥ 0) (−1)^t h_t(D ∪ ζ^S) c^((0))_(r−|S|−t)`, `c^((0))_k = ζ^(k(k−1)/2) [M choose k]_ζ`,
so **modulo `π^(M/2)` every coefficient is a complete homogeneous symmetric polynomial of the defects together with the flipped points**,
`Ψ_r(⊇S) ≡ ζ^(σ(S)) h_(r−|S|)(D ∪ ζ^S)`, the Gaussian-binomial corrections starting at `M/2`. When `D` lies in a coset `u μ_(2^j)`,
`1/Π_(d∈D)(1 − dX) = Π_(η ∈ μ_(2^j), ηu ∉ D)(1 − ηuX) / (1 − (uX)^(2^j))` (**coset completion**), which makes `h_t(D ∪ W)` a
`2^j`-periodic sum of products of `q`-integers. This is the technique the rung-by-rung proof of §3.2.47 needs: it turns every layer's
coefficients into explicit `q`-arithmetic.

**Theorem (layer-2 columns of the wall base) `[P]`.** `B = Z/M ∖ {0, M/2}`, `D = {1, i}`, `r ≡ 3 (mod 4)`, `2^ν ∥ r + 1`,
`n = (r+1)/4`. For `x ∈ B`, `V_x := ζ^x e_(r−1)(ζ^(B∖x))` satisfies
`V_x ≡ ζ^x · [n]_(ζ^(4x)) · (1 + ζ^x)(i + ζ^x) (mod π^(M/2))`.
Proof: `1/((1−X)(1−iX)) = (1+X)(1+iX)/(1−X⁴)`, so `h_(r−1)(1, i, w) = Σ_l (w^(r−1−4l) + (1+i) w^(r−2−4l) + i w^(r−3−4l)) =
(w+1)(w+i) Σ_(l<n) w^(4l) = (w+1)(w+i)[n]_(w⁴)`. ∎ Consequences, all for `v_2(x) + ν ≤ m`:
(i) `v_π(V_x) = 2^(v_2 x) · (2^ν − 2)`: **the valuation of a column depends only on the `2`-adic valuation of the exponent**, the
odd exponents being shallowest; for `v_2(x) + ν ≥ m + 1` the column vanishes mod `π^(M/2)`.
(ii) The leading digit of every `V_x` is `1` (each factor is `π^(2^(v_2 j))` times a unit `≡ 1`).
(iii) `V_(x+M/2) = −i V_x` exactly (rotation by `i` of `B ∖ x`) and `V_(−x) = conj(V_x)` exactly, so inside a class
`{x, −x, M/2 ± x}` the columns agree to `M/2` digits beyond the leading one across `x ↔ x + M/2` and in the leading digit across
`x ↔ −x`: these are the HR classes, and the first equation beyond the canonical depth is the **parity of the flips on the odd
exponents, at depth `M + 2^ν − 2`**, provided the carry element `K = Ψ_r(B)/2` is zero there.

**Check against HR `[T]`.** `N = 32`: `r = 7` (`ν = 3`): `M + 6 = 22`, the HR level `22`, with the hyperplane "even number of minus
signs on the odd exponents" and saturation at `24` because the next column digits are again class parities and `K` has digit `1` at
`8`; `r = 3` (`ν = 2`): the canonical depth is `M`, `K` is a unit while every column is `≡ 0 (mod π²)`, so the depth is `16` for all
`τ`. `N = 64`: `r = 7, 23` (`ν = 3`): `32 + 6 = 38`, the HR first level; `r = 15` (`ν = 4`): `32 + 14 = 46`, the HR first level.
`N = 128, r = 31` (`ν = 5`): columns at `30`, `60`, `≥ 120` while `v_π(K) = 154 − 64 = 90 ≥ 64`, so layer 2 is homogeneous (HR:
`τ = 0 ∈ S2`, `dim 52`), consistent. The digits at which the rungs of HR open are therefore theorems of the calculus.

**The remaining technique `[D]`.** Reduced mod `2`, the columns are explicit polynomials of `F_2[t]/(t−1)^M`,
`V̄_x = t^x [n]_(t^(4x)) (1 + t^x)(1 + t^(x+M/2)) + (Gaussian-binomial corrections beyond degree M/2)`, the carry element `K̄` is
explicit, and layer 2 is the statement `K̄ ∈ span_(F_2){V̄_x}`; layer 3 adds `4 Σ_(pairs ⊂ F) Ψ_r(⊇{x, x′})` with
`Ψ_r(⊇{x,x′}) ≡ ζ^(x+x′) h_(r−2)(1, i, ζ^x, ζ^(x′))` again a coset-completed `q`-expression. What is missing is a **digit-matrix
theorem**: the `F_2`-span of the column digits, rung by rung, has an explicit basis indexed by the `2`-adic classes, its dimension grows
by a bounded amount per rung, and the carry element's digit sequence leaves the span at a computable depth (the saturation level, where
HR sees constant depth on the top hull). That theorem, with the same calculus applied to the quadratic layer, is the two-defect proof at
`p = 2`; and since every pair-free set is a complete section with a defect set `D`, the same calculus with `D` of any size is the base
conjecture. The prize is not proved.

### 3.2.49 The carry element in closed form, the kernel identity between carry and columns, and the bitmask calculus in `F_2[s]` `[P]` + `[D]`

**Gaussian binomials of the canonical section `[P]`.** With `c_k = ζ^(k(k−1)/2) [M choose k]_ζ` and `ζ^M = −1`,
`c_k = 2 Π_(l=1)^(k−1) (1 + ζ^l) / Π_(j=1)^k (1 − ζ^j)`, i.e. `c_k / 2 = R_k / (1 − ζ^k)`, `R_k = Π_(l<k) (1 + ζ^l)/(1 − ζ^l) =
Π_(l<k) (1 + 2ζ^l/(1 − ζ^l))`, a unit with `R_k ≡ 1 (mod π^(M/2))` (and `≡ 1 + 2 Σ_(l<k) ζ^l/(1−ζ^l) (mod π^M)`). On the unit circle
`(1 + ζ^l)/(1 − ζ^l) = i cot(πl/N)`: the half-Gaussian-binomial is a cotangent product over `1/(1 − ζ^k)`.

**Theorem (carry element of the wall base) `[P]`.** For `r ≡ 3 (mod 4)`, `2K := a_r(A_0) = Σ_(k ≡ 3 (4)) c_k + i Σ_(k ≡ 1 (4)) c_k −
(1+i) Σ_(k ≡ 2 (4)) c_k` (sums over `k ≤ r`), hence
`K ≡ Σ_(k odd, k ≤ r) ε_k / (1 − ζ^k) (mod π^(M/2 − 2))`, `ε_k = 1` for `k ≡ 3`, `ε_k = i` for `k ≡ 1 (mod 4)`,
the `k ≡ 2` part having valuation `≥ M/2 − 2` and the `R_k` corrections `≥ M/2 − 1`. The `(r+1)/2` terms each have valuation `−1`
and leading digit `1`; their even number is the layer-1 cancellation.

**Kernel identity `[P]`.** Put `Φ(j) := ζ^j [n]_(ζ^(4j)) (ζ^(2j) + i)`, `j ∈ Z/N`, `n = (r+1)/4`. Then `V_x ≡ Φ(x) (mod π^(M/2))`
(the extra term `(1+i) ζ^(2x) [n]_(ζ^(4x))` of §3.2.48 is `≡ 0`), and, from `1/(1 − q) = −(1/N) Σ_(j<N) j q^j` and
`Σ_(k odd ≤ r) ε_k ζ^(kj) = Φ(j)`, `K ≡ −(1/N) Σ_(j ∈ Z/N) j Φ(j) (mod π^(M/2−2))`: **the carry element is the first moment of the
kernel whose values on the base are the layer-2 columns.** Layer 2 asks whether a `{0,1}`-combination of the kernel's values on `B`
can reproduce the kernel's first moment, digit by digit.

**Bitmask calculus `[P]`.** Reduce to `F_2[s]`, `t = ζ ↦ 1 + s`, `Z[ζ]/2 ≅ F_2[s]/(s^M)`. By Lucas, `1 + t^y = β_y(s) := Σ_(∅ ≠ j ⊂ y) s^j`
(sum over the nonzero binary submasks of `y`), and `1 + t^(2^v y) = β_y(s)^(2^v)`. So every `q`-integer and every factor of the
column and carry formulas is a product of Frobenius twists of submask polynomials, and all layer-2 digits are submask combinatorics.
With `b_y := β_y / s = Σ_(j ⊂ y) s^(j−1)` and `x̃ := M/2 − x` (for odd `x < M/2`: the bitwise complement of `x` in bits `1..m−2`, bit
`0` set), the relative digits of an odd column are
`ω_x(s) := V̄_x / s^(2^ν − 2) ≡ (1+s)^(2x) · b_x̃(s) / b_x(s)³ (mod s^(2^ν))`
(the `n′` part of `[n]` enters only at relative digit `2^ν`), and the carry is `s K̄ ≡ Σ_(k odd ≤ r) 1/b_k(s) (mod s^(M/2−1))`.
By hand: `ω_x ≡ 1 + s + 0·s² (mod s³)` for every odd `x` (digit one: `bit_1(x) + bit_1(x̃) = 1`; digit two: `C(2x,2) ≡ x ≡ 1` and the
`b` factors contribute `s + s²` with `b(1−b) = 0`), so the first three relative digits of all odd columns are universal and the only
equation they carry is the odd-flip parity; the first `x`-dependent digit is relative digit `≥ 3`.

**A falsifiable prediction `[D]`.** At `N = 64`, `r = 7`: `s K̄ ≡ 1 + 1/(1+s+s²) + 1/(1+s³+s⁴) + (1+s)/(1+s⁷) ≡ s^11 (mod s^12)`, so
`v_π(K) = 10` and the canonical wall section should have depth `M + 10 = 42`, the second HR level, with the odd-parity half at
`38 = M + 6 = M + v_π(V_x)` and the even-parity half at `≥ 42`; at `N = 32`, `r = 7`: `v_π(K) = 8` is required by HR (`24`). Sent to
the experiment agent as a check (DT addendum 2) together with the digit tables of `ω_x`.

**The digit-matrix theorem, now concrete `[D]`.** Within the window before the `x ≡ 2 (mod 4)` rung and the Gaussian corrections,
the depth of the record with flip set `F` is `M + ord_s( s K̄ − s Σ_(x∈F) V̄_x ) − 1`, both sides explicit in `F_2[s]`. Digit `d` of
`ω_x` is a function of the low bits of `x` (the submask structure of `b_x`, `b_x̃`, `(1+s)^(2x)`), so the row space of the digit matrix
up to digit `d` is spanned by indicator functions of residue classes `x mod 2^(b(d))` with `b(d) = O(log d)`: a bounded number of new
equations per doubling of the digit, which is the halving pattern of HR. What remains to prove is (a) the exact `b(d)` (the digit at
which each bit of `x` first enters), (b) that the carry's digit sequence `Σ_k 1/b_k(s)` leaves the span at a digit `d*` computable
from the submask structure, uniformly in `N`, (c) the same two statements for the next rungs (`x ≡ 2 (mod 4)` etc., which are
Frobenius twists of the odd rung) and for the quadratic layer `Ψ(x, x′) ≡ ζ^(x+x′) h_(r−2)(1, i, ζ^x, ζ^(x′))`. The prize is not proved.

### 3.2.50 The odd-rung digit matrix in closed form, the rungs as Frobenius twists, the pair identity for the carry, and the pairing principle `[P]` + `[D]`

Throughout: `t = 1 + s` in `F_2[[s]]` (the reduction of `ζ`), `β_y(s) = 1 + t^y = Σ_(∅≠j⊂y) s^j`, wall base, `r ≡ 3 (mod 4)`,
`2^ν ∥ r + 1`, `n″ = (r+1)/2^ν` odd, "window" = digits below `min(2^ν, M/2)` relative to the leading digit, where neither the Gaussian
corrections (absolute digit `≥ M/2`) nor the next rung enter.

**Columns `[P]`.** From §3.2.48, `V̄_x ≡ t^x [n]_(t^(4x)) (1 + t^x)(t^(M/2) + t^x)` and `t^(M/2) ≡ 1 (mod s^(M/2))`, so
`V̄_x ≡ t^x · β_(x n″)(s^(2^ν)) / β_x(s)²  (mod s^(M/2))`, and in the window, for odd `x = 1 + 2x_1`,
`ω_x := V̄_x / s^(2^ν − 2) ≡ t^x / [x]_(t²) = (1+s)(1+s²)^(x_1) / b_x(s²) = (1+s) / Σ_(j=−x_1)^(x_1) t^(2j)`, `b_x = β_x / s`:
the reciprocal of a characteristic-two Dirichlet kernel in `t²`. Checked by hand: `ω_1 = ω_7 = 1 + s`, `ω_3 = ω_5 = 1 + s + s⁴ + s⁵ + s⁶
+ s⁷ (mod s⁸)`, and `ω_x (mod s⁸)` depends on `x mod 8` only; in general digit `d` of `ω_x` depends on `x` through `x mod 2^(b(d))`
with `b(d) ≤ ⌊log₂((d+1)/2)⌋ + 2`, and the first `x`-dependent digit is `d = 4`, equal to `bit_1(x) + bit_2(x)`. For
`x = 2^a − 1`: `ω_x = (1+s)(1 + s^(2^a)) Σ_l s^(2(2^a−1) l)`, sparse.
**Rungs are Frobenius twists `[P]`:** for `x = 2x′` with `x′` odd, `V̄_x ≡ s^(2(2^ν−2)) ω_(x′)(s²)`, and inductively the
`x ≡ 2^i (mod 2^(i+1))` rung is `s^(2^i(2^ν−2))` times the `2^i`-th Frobenius power of the odd rung.

**Pairing principle `[P]`.** Every odd column in its window is `(1+s)` times a series in `s²`, so any `{0,1}`-combination of odd
columns has equal digits in each pair `(2j, 2j+1)` of relative positions; the `x ≡ 2 (mod 4)` rung is `(1+s²)` times a series in `s⁴`,
with quadruples; and so on. A carry digit pair that is unequal inside the odd-rung window cannot be matched by any flip set: the depth
is then bounded independently of `τ`.

**The carry by the pair identity `[P]`.** Pair `k ≡ 3 (mod 4)` with `r + 1 − k ≡ 1 (mod 4)`. Since `β_k β_(r+1−k) = β_k + β_(r+1−k)
+ (1 + t^(r+1))` and `1 + t^(r+1) = β_(n″)(s^(2^ν))`,
`1/β_k + 1/β_(r+1−k) = 1 + β_(n″)(s^(2^ν)) / (β_k β_(r+1−k))`, hence (with `(r+1)/4` pairs, even when `ν ≥ 3`)
`K̄ ≡ β_(n″)(s^(2^ν)) · Π(s)`, `Π(s) := Σ_(pairs) 1/(β_k(s) β_(r+1−k)(s))  (mod s^(M/2 − 2))`.
Each pair term has order `−2`, so `v_π(K) ≥ 2^ν − 2`: **the carry is never shallower than the odd columns**, which is why layer 2 is
consistent at its first digit for every wall record (HR: canonical depth `≥ M + 2^ν − 2` throughout; `= 46 = M + 14` at `N = 64, r = 15`
means `Π` has order exactly `−2` there). Columns and carry share the factor `β_(·)(s^(2^ν)) = s^(2^ν)(1 + O(s^(2^ν)))`.

**`N = 64, r = 7` reconstructed `[P]` + `[T]`.** `ν = 3`, window `8`. `sK̄ = Σ_(k ∈ {1,3,5,7}) 1/b_k ≡ s^11 + s^12 + s^13 + s^14 (mod
s^15)`, so `v_π(K) = 10`; odd columns have relative digits `(1,1,0,0,0,0,0,0)` for `x ≡ ±1 (mod 8)` and `(1,1,0,0,1,1,1,1)` for
`x ≡ ±3 (mod 8)` (absolute digits `6..13`); the `x ≡ 2 (mod 4)` columns start at absolute digit `12` with digit `1`. Hence: odd flip
parity odd → depth `38`; even parity and an even number of flips on `x ≡ ±3 (mod 8)` → `42`; otherwise the carry's digits `11, 12, 13`
(`1, 1, 1`) are matched automatically, the `x ≡ 2 (mod 4)` parity decides digit `12` → `44`, and the first `x`-dependent correction
(`β_(xn″)(s^8)` at relative digit `8`, absolute `14`) decides `46`, the rest `49`. This is HR's `38/42/44/46/49` with shares
`1/2, 1/4, 1/8, 1/16, 1/16`, derived. The canonical section sits at `42`.

**What the window cannot see `[D]`.** For the middle record `r = M/2 − 1` (`ν = m − 1`, `n″ = 1`) the odd columns have valuation
`M/2 − 2` and `K̄ ≡ s^(M/2) Π(s)` has valuation `≥ M/2 − 2`: both at the edge of the window. The deepest records are therefore decided
entirely by the Gaussian corrections (the terms `Σ_(t≥1) (−1)^t h_t(D ∪ ζ^S) c^((0))_(r−|S|−t)` of §3.2.48, absolute digits `≥ M/2`) and
by the quadratic layer. The next technique is the same calculus one level up: the `2`-adic expansion of the half Gaussian binomials
`c_k/2 = R_k/(1 − ζ^k)` beyond `R_k ≡ 1`, i.e. of the cotangent products `R_k`, which is where the depth `(M/2) log₂ M` is made. The
prize is not proved.

### 3.2.51 DT measured: the calculus is exact, the ladder is derived rung by rung, two corrections, and the mirror structure of the top hull at `N = 128` `[T]` + `[X]` + `[D]`

**Notation fix `[X]`.** In §3.2.49–50 the carry element is `K := e_r(ζ^B)/2` with `ζ^B` the **full** canonical wall set `A^((0))`
(size `M − 2`), not the even-exponent part `A_0` of §3.2.47 (size `M/2 − 2`, for which `e_r` is undefined or odd). The experiment agent
read it correctly.

**Task DT, parts D1–D12 (scratch `dt_tower/`, `dt_d6/`, `dt_d78/`, `dt_d912/`) `[T]`.**
(1) Parity-digit lemma (§3.2.47): no violation, exhaustive at conductors `8, 16, 32`, sampled at `64`; sharp, the `2·(|F| mod 2)` term is
needed. (2) Column formula (§3.2.48): `V_x ≡ ζ^x [n]_(ζ^(4x))(1+ζ^x)(i+ζ^x) (mod π^(M/2))` with no failure at `N = 32, 64, 128`; the
valuation law `2^(v_2 x)(2^ν − 2)`, the leading digit `1`, and `v_π(V_x) = 2(2^ν − 2)` on the `x ≡ 2 (mod 4)` rung all hold.
(3) Carry formula (§3.2.49): `K ≡ Σ_(k odd ≤ r) ε_k/(1 − ζ^k) (mod π^(M/2−2))` in all seven cases; the kernel identity `K ≡ −(1/N)
Σ_j jΦ(j)` holds, with `N | Σ_j jΦ(j)` in `Z[ζ]`. **The prediction `v_π(K) = 10`, canonical depth `42`, at `N = 64, r = 7` is confirmed**:
the canonical section sits on the second HR level, not the first. `v_π(K)` is `0, 8, 0` at `N = 32` (`r = 3, 7, 11`), `10, 32, 10` at
`N = 64` (`r = 7, 15, 23`), `90` at `N = 128` (`r = 31`); `π K` has digits `000000000001111` at `(64, 7)`, as computed by hand in §3.2.50.
(4) Digit tables (§3.2.50): the first three relative digits of every odd column are `1, 1, 0`; the closed form of `ω_x` matches every
digit; **bit `k` of `x` first enters at relative digit `2^k`** (digit `4` splits odd `x` by `x mod 8` into `{±3}` versus `{±1}`, digit
`8` by `x mod 16`, digit `16` by `x mod 32`).
(5) Ladders: each rung's total parity enters exactly at its floor `M + v_π(V_x)` (`46, 60, 72, 74` at `(64, 15)`; `38, 44, 56, 64` at
`(64, 7)`; `94, 124, 152, 154, 154` at `(128, 31)`); rungs with floor above the maximum are inert; inside a rung the later equations
advance by `4` digits on the odd rung and `8` on the next (`v_π(π_M²)` and `v_π(π_(M/2)²)`), then one shorter step to the top. The ladder
bottoms reproduce the HR maxima `64`, `49`, `160`. At `(64, 7)` the derived sequence `38/42/44/46/49` of §3.2.50 is the measured one.
(6) Quadratic layer: at `(64, 15)` `v_π(Ψ(x, x′)) ≥ 13` for every pair (a single value per class of `(v_2 x, v_2 x′, v_2(x−x′),
v_2(x+x′))`), so `4Ψ` sits at `≥ 77 > 64`: layer 3 never enters below saturation at `N = 64`; at `N = 128` the top `160 > 2M` is in
layer-3 territory, where HR's hull (dim `40`) exceeds the sequential ladder hull (dim `38`).
(7) On the top hull the record is constant modulo `π^(v_max + 2)` at `(64, 15)`, modulo `π^(v_max + 4)` at `(128, 31)`, then varies.
(8) `p = 3`, `N = 81`, deepest family: the depth is the same for every lift `τ` (no flag): the carry is shallower than the column space,
as §3.2.40 says; the `2`-adic flag is a `p = 2` phenomenon.

**Correction to §3.2.48(iii) `[X]`.** `V_(x+M/2) = −i V_x` is **not** exact: rotation by `i` maps the canonical section to a flipped one
(the exponents `≥ M/2` wrap), so the relation holds only modulo `π^(M + 2^ν − 3)`. `V_(M−x) = −conj(V_x)` is exact. The class structure
and all leading-digit statements are unaffected.

**The top hull at `N = 128` is the mirror locus `[T]` + `[D]`.** The sixteen odd-rung equations at `(128, 31)` are together equivalent
to `τ_x + τ_(−x) = 1` for every odd `x`: exactly one of each conjugate pair `{ζ^x, ζ^(M−x) = −conj ζ^x}` is flipped, i.e. **the odd-exponent
part of `A` is closed under complex conjugation**, and the remaining equations are rung-`2..5` parities. On that locus the records of the
odd part are real (`e_j(S) = conj e_j(S)` for `S = conj S`), which is the mirror structure of §3.2.16 appearing as the end of the ladder.
At `(64, 15)` the ladder is too short for this (codimension `6`, class parities only). This suggests the proof architecture: the shallow
digits of `τ_x V_x + τ_(−x) V_(−x)` see only `τ_x + τ_(−x)` because `V_(−x) − V_x` is deeper than `V_x`; the carry's digits force these pair
sums one by one; at full depth the configuration is mirror-symmetric rung by rung and the record is an explicit real quantity whose
valuation is computable. Whether the forced values are always `1` (mirror) rather than `0` (canonical) at every conductor is the next
measurement. The prize is not proved.

### 3.2.52 Theorem: two defects at `p = 2` are closed for every `r` with `v_2(r+1) ≤ 2`; the carry is the column sum over the exponents `≡ 3 (mod 4)`; the `2`-adic limit problem for fixed `r` `[P]` + `[D]`

**Theorem `[P]`.** Let `N = 2M ≥ 16`, `G ⊂ μ_N` a complete section, `{u, v} = G ∩ μ_4` (one of `±1`, one of `±i`), and `r ≡ 3 (mod 8)`,
`r ≤ M − 2`. Then `v_π(e_r(G ∖ {u, v})) = M` exactly, for every `G`. Consequently, with §3.2.44 (zero forces `u^(r+1) = v^(r+1)`) and
§3.2.45 (for `4 ∥ r+1` the open pairs are exactly `u/v ∈ μ_4 ∖ {±1}`, i.e. the wall pairs up to rotation):
**every two-defect record at `p = 2` with `v_2(r+1) ≤ 2`, i.e. `r ≢ 7 (mod 8)`, is nonzero.**
Proof. Rotating by `u^(−1)` (which multiplies `e_r` by a unit and keeps `G` a complete section) we may take `u = 1`, `v = ±i`; the sign of
`v` only changes the flip set. With `A^((0)) = ζ^B`, `B = Z/M ∖ {0, M/2}`, flip set `F`, the flip-set expansion gives
`a_r(F)/2 ≡ K − Σ_(x∈F) V_x (mod 2)`, `K = e_r(A^((0)))/2`, `V_x = ζ^x e_(r−1)(ζ^(B∖x))`.
(i) `v_π(V_x) ≥ 2`: by §3.2.48, `V_x ≡ ζ^x (1+ζ^x)(i+ζ^x)[n]_(ζ^(4x)) (mod π^(M/2))`, and `1 + ζ^x`, `i + ζ^x` are non-units since
`x ≢ 0, M/2 (mod M)`.
(ii) `v_π(K) = 0`: by §3.2.49, `K ≡ Σ_(k odd ≤ r) ε_k/(1 − ζ^k) (mod π^(M/2−2))`, `M/2 − 2 ≥ 2`. In `F_2[[s]]` (`ζ ↦ 1 + s`, `i ↦ 1 +
s^(M/2) ≡ 1`): `πK ↦ s Σ_(k odd ≤ r) 1/β_k(s)`, and the pair identity `1/β_k + 1/β_(r+1−k) = 1 + (1 + t^(r+1))/(β_k β_(r+1−k))` gives
`Σ_(k odd ≤ r) 1/β_k = n + (1 + t^(r+1)) Σ_(pairs) 1/(β_k β_(r+1−k))`, `n = (r+1)/4`. Here `n` is **odd** because `4 ∥ r + 1`, while
`1 + t^(r+1) = 1 + (1 + s⁴)^n ≡ s⁴ (mod s⁸)` and each pair term has order `−2`. So `πK ↦ s + O(s³)`, `v_π(K) = 0`.
(iii) Hence `v_π(K − Σ_F V_x) = 0` and `v_π(a_r) = v_π(2) = M`. ∎
Checks: HR/DT give depth `16` constant at `(32, 3)`, `(32, 11)`, `64` constant at `(128, 3)`, `128` constant at `(256, 3)`.

**The mechanism, and the carry as a column sum `[P]`.** For `ν ≥ 3` the number of pairs `n = 2^(ν−2) n″` is even and the constant
term disappears: `K̄ ≡ (1 + t^(r+1)) Σ_(pairs) 1/(β_k β_(r+1−k))`. Since `t^k β_(r+1−k) = β_k + (1 + t^(r+1))`,
`1/(β_k β_(r+1−k)) = t^k/β_k² · 1/(1 + (1+t^(r+1))/β_k)`, so to first order in `1 + t^(r+1) = s^(2^ν)(1 + …)`
`K̄ ≡ Σ_(k ∈ K_0) V̄_k`, `K_0 := {k ≤ r : k ≡ 3 (mod 4)}` (one member of each pair),
i.e. **in the window the carry is the sum of the columns over `K_0`, and layer 2 reads `Σ_(x∈F) ω_x ≡ Σ_(k∈K_0) ω_k`: the flip set must be
indistinguishable from `K_0` by the digit map.** Check at `(64, 7)`: `K_0 = {3, 7}`, `ω_3 + ω_7 = (0,0,0,0,1,1,1,1)`, so `v_π(K) = 6 + 4 =
10` and the equations are "`|F|` even" and "odd number of flips on `x ≡ ±3 (mod 8)`", the measured ladder. The residual
`K̄ − Σ_(K_0) V̄_k` is of second order in `s^(2^ν)`, and the equations beyond it are what the rest of the ladder matches.

**The `2`-adic limit problem for fixed `r` `[D]`.** For fixed `r` the window formulas do not involve `N`: `K̂_r := Σ_(k odd ≤ r)
1/β_k(s)`, `V̂_x := t^x β_(xn″)(s^(2^ν)) / β_x(s)²` for odd `x`, and their Frobenius twists on the even rungs, are fixed elements of
`F_2((s))`; `N` enters only through the window length `M/2 − 2`, beyond which the Gaussian corrections (and, at `≥ 2M`, the quadratic
layer) act. Define
`d*(r) := sup over finite sets `F` of positive integers of `ord_s( K̂_r − Σ_(x∈F) V̂_x )`.
If `d*(r) < ∞`, then for every `N` with `M/2 − 2 > d*(r)` every wall two-defect record at index `r` has depth `≤ M + d*(r)`, in particular
is nonzero, and by §3.2.44–45 so is every two-defect record at index `r`. This is the exact form, for fixed `r`, of the thesis that the
problem lives in the `2`-adic limit of the tower: the question is whether the fixed series `K̂_r` can be approximated to arbitrary order
by finite sums of the fixed column series. The theorem above is the case `ν = 2` (`d* = 0`). What this does not cover is `r` growing with
`N`: for the middle record `2^ν = M/2` and the window is empty, so the depth is made entirely by the Gaussian corrections (the cotangent
units `R_k`), where the law `(M/2) log₂ M` lives. The prize is not proved.

### 3.2.53 Fold rigidities: anadromy of the defect kernel, complete-section rigidity at every rung, and the wall recursion; the ladder floors are theorems and the depth law is `m` rungs times `M/2` digits `[P]` + `[D]`

**Three rigidities the fold provides.**
(R1) *Anadromy of the defect kernel.* In the open regime `u^(r+1) = v^(r+1) =: w`, the kernel `H_s = (u^(s+1) − v^(s+1))/(u − v)` of
`1/((1+uX)(1+vX))` is anti-palindromic with a geometric twist: `H_(r−s) (uv)^s = −w H_(s−1)` for `1 ≤ s ≤ r` (so `H_r = 0`). Hence for
**every** complete section `G`,
`a_r(G) = Σ_(k=1)^((r−1)/2) (−1)^(k−1) H_(k−1) · [ c_(r+1−k)(G) − w (uv)^(−k) c_k(G) ] + (middle term, present iff `u/v` has order exactly
`2^ν`)`:
the two-defect record is a weighted sum of anti-palindromic defects of the section's record sequence around `(r+1)/2`, i.e. it tests a
palindromy of `G` at the wrong centre (`(r+1)/2` instead of the Hermitian centre `M/2`). The pair identity of §3.2.52 is the canonical
case of this; the `ν = 2` theorem is its first consequence.
(R2) *Complete-section rigidity at every rung.* Every complete section of `μ_(M/2^j)` has sign-independent record valuations
(full-base theorem) and the sign enters first through the global flip parity, uniformly in the index (parity-digit lemma, §3.2.47).
(R3) *The wall recursion.* A wall set at conductor `N` is a wall set at conductor `M` plus a complete section of `μ_M` on the odd
exponents: `A = A_0 ⊔ ζG_1`, `A_0 ∈ 𝒲(M)`, `G_1 ∈ 𝒞(M)`, and `a_r(A) = Σ_j ζ^j e_j(G_1) a_(r−j)(A_0)`. The odd rung of `A` is `G_1`;
the deeper rungs of `A` are the rungs of `A_0`, Frobenius-doubled (§3.2.50).

**Theorem (floor of the ladder) `[P]`.** For every wall set at conductor `N` (`M ≥ 8`) and every open `r` (`2^ν ∥ r+1`, `ν ≥ 3`):
`v_π(a_r(A)) ≥ M + 2^ν − 2`, and if the carry satisfies `v_π(K) > 2^ν − 2` then equality holds iff the odd-exponent flip parity
`ε_1 = 1`. In particular for the middle record `v_π(a_mid(A)) ≥ 3M/2 − 2` for all signs.
Proof. `a_r/2 ≡ K − Σ_(x∈F) V_x (mod 2)`. By §3.2.52 (pair identity, `n` even), `K ≡ 0 (mod π^(2^ν − 2))` within the window, so
`v_π(K) ≥ 2^ν − 2`; by §3.2.48 `v_π(V_x) = 2^(v_2 x)(2^ν − 2)`, minimal exactly on odd `x`, all with leading digit `1`, so
`Σ_(x∈F) V_x ≡ ε_1 π^(2^ν−2) (mod π^(2^ν−1))`. ∎ (Measured: `46`, `94` as the minima at `(64, 15)`, `(128, 31)`; `38` at `(64, 7)`.)
Through (R3) the same statement holds one rung down for `A_0` in `π_M`-units, which after doubling is the rung-2 floor
`M + 2(2^ν − 2)` of `A`; inductively **every rung's floor is a theorem**, and each rung's parity enters at its floor with the unit
multiplier of §3.2.47 (`Ξ`, measured `v_π(Ξ) = 2^ν − 2`).

**Rung separation and the depth law `[P]` + `[D]`.** For the middle record, write `a_mid(A) = Σ_(j odd) + Σ_(j ≡ 2) + Σ_(j ≡ 0 (4))`
over `ζ^j e_j(G_1) a_(M/2−1−j)(A_0)`. Odd `j`: `v_π(e_j(G_1)) = M − 2` and `a_(even)(A_0)` is a unit congruent to `[M/2 − j]_i ∈ {1, i}`
modulo `π^(M/2)`, sign-independent modulo `π^M`; `j ≡ 2`: valuation `≥ 3M/2 − 4`; `j ≡ 0`: `≥ 3M/2`. So up to digit `2M − 3` the record
depends on the signs **only through the flips of `G_1`** (which enter `e_j(G_1)` at absolute digit `M`), while the flips of `A_0` first
enter at `(M − 2) + M = 2M − 2`, through the even records of `A_0`. Hence the odd rung of the ladder lives in the window
`[3M/2 − 2, 2M − 2)` of length `M/2`, and by (R3) the rung of `A_0` lives in the next window of the same length in `π_N`-units, and so
on through the `m` rungs: **the maximal depth is bounded by `M + m·M/2` if no rung's flips can carry the depth past the entry of the
next rung**, which is the depth law `(M/2) log₂ M` of the corpus read as `m` rungs of `M/2` digits each. The measured ladders fit
(`(64, 15)`: odd rung `46..62`, rung 2 from `60`; `(128, 31)`: odd rung `94..154`, rung 2 from `124`), with the windows overlapping
at their ends.

**The closing shape and the one missing lemma `[D]`.** A telescoping induction over the rungs: at each rung the parity enters at its
floor with a unit multiplier (proved), the flips of that rung act inside a window of `M/2` digits before the next rung's flips become
visible (proved), and at the bottom rung the remaining digit is the record of a canonical set in `μ_8`, sign-free and nonzero. What is
missing is the **within-rung exhaustion lemma**: that the flips of one rung cannot cancel the record beyond the window in which they
are the only sign-dependent data, i.e. that the odd-rung system `Σ_(x∈F) ω_x ≡ (carry digits)` of §3.2.50 is inconsistent before digit
`2M − 2` for every `F`, or else leaves a sign-independent nonzero digit there. In the limit language of §3.2.52 it is the finiteness of
`d*`; in the data it is the constancy of the depth on the top hull. The prize is not proved.

### 3.2.54 The limit columns are polynomials, the complete-section records are cotangent products, the pair-sum regime and the escape mechanism; correction to the rung-separation reading `[P]` + `[X]` + `[D]`

**Correction `[X]`.** §3.2.53 read the ladder as rungs acting in disjoint windows of `M/2` digits. The DT ladder at `(128, 31)` has
odd-rung equations from `94` to `154`, well past `2M − 2 = 126` where rung 2 (`A_0`'s flips) enters at `124`: the rungs **overlap**,
and the exhaustion is a joint statement, not rung by rung. The floors and the first-entry digits of §3.2.53 stand; the bound
`M + m·M/2` is a count of digits available, not a proof.

**Limit columns are polynomials `[P]`.** With `t = 1 + s` and `1 + t^(4x) = (1 + t^x)^4` in characteristic two, the window column of
§3.2.50 is `V̂_x = t^x (1 + t^(x(r+1)))/(1 + t^x)² = t^x (1 + t^(x(r+1)))/(1 + t^(2x)) = Σ_(j odd, 1 ≤ j ≤ r) t^(jx)`,
for every `x` (odd or even; the even rungs are the Frobenius twists automatically). Hence, with the indicator polynomial
`P_F(q) = Σ_(x∈F) q^x`, the layer-2 limit system of §3.2.52 is
`Σ_(j odd ≤ r) P_F(t^j) ≡ Σ_(k odd ≤ r) 1/(1 + t^k)` in `F_2[[s]]`:
**a sum of Adams operations of the indicator polynomial against the carry**, and `d*(r)` is the supremum of the order of contact at
`t = 1` between the polynomial space `T_r(qF_2[q])`, `T_r(P) := Σ_(j odd ≤ r) P(t^j)`, and the rational function `K̂_r`. Since
`1/(1 + t^k) = [r+1]_(t^k) / (1 + t^(k(r+1)))` and `[r+1]_q = (1+q)[(r+1)/2]_(q²)`, each carry summand is a column times the twist
`(1 + t^k)/(t^k (1 + t^(k(r+1))))`. For the middle record (`r + 1 = M/2`): `V̂_x = t^x (1 + t^x)^(M/2 − 2)`.

**Complete-section records are cotangent products `[P]`.** `(1 + ζ^l)/(1 − ζ^l) = i cot(πl/N)`, so the unit of §3.2.49 is
`R_k = i^(k−1) Π_(l=1)^(k−1) cot(πl/N)` and `c_k = 2R_k/(1 − ζ^k) = i^(k−1) C_k (1 + i cot(πk/N))`, `C_k := Π_(l<k) cot(πl/N)`:
every `cot(πl/N)` is a `2`-adic unit `≡ −i (mod π^(M − 2^(v_2 l)))`, and the real/imaginary parts of the half-records `c_k/2` in the
cotangent basis are `±C_k/2` and `±C_k cot(πk/N)/2`. The carry and all columns are explicit expressions in these cotangents.

**The pair-sum regime `[P]`.** `conj Φ(x) = −i ζ^(−x(r+1)) Φ(x)`, a unit multiple `≡ 1 (mod π^(min(M/2, 2^ν)))`; for the middle record and
odd `x`, `−i ζ^(−x(r+1)) = (−1)^((x+1)/2)`, so `Φ(x)` is real or purely imaginary and `V_(M−x) = −conj(V_x) ≡ V_x` modulo the Gaussian
corrections `2Γ_x` (`v_π ≥ 3M/4`). Hence in layer 2 the conjugate pair `{x, M − x}` enters only through the pair sum
`σ_x := τ_x + τ_(M−x)` up to `a_r`-digit `≈ 7M/4`, and the odd-rung system is a system in the `M/4` unknowns `σ_x`; at `(128, 31)` these
are the sixteen equations that end in `σ_x = 1` for all `x` (mirror). **Escape mechanism `[D]`:** once the `σ_x` are all determined, every
further digit in the pair-sum regime is sign-independent on the hull and must agree with the carry's digit; the ladder ends at the first
digit `d*` where the forced combination `Σ_x σ_x^(forced) V_x` differs from `K`, which is what DT sees as the constant depth on the top
hull (`160`, then four constant digits). The exhaustion lemma is therefore: **the forced pair-sum combination disagrees with the carry
before the fine structure (which element of each pair; the deeper rungs' fine flips) can enter**, a statement about the cotangent
expansions of `K` and of the `M/4` column classes. The prize is not proved.

### 3.2.55 Towards the general argument: reality of the middle wall record, the exact fine-flip identity through anti-mirror four-defect records, the pair-column budget, and what is left `[P]` + `[D]`

**Reality `[P]`.** For the wall set `A = G ∖ {1, ±i}` with flip set `F`, `Π A = (−1)^(|F|+1)`, so by `e_(g−k) = e_g · conj(e_k)` the middle
record is purely imaginary for `|F|` even and real for `|F|` odd: `a_mid(F) ∈ i·O⁺` or `O⁺`, `O⁺ = Z[ζ + ζ̄]`. Since the prime of `O⁺` has
`v_π = 2`, **the depth of every middle wall record is even**, as in all HR/DT data (`22, 24; 46…64; 94…160; 406`), while non-middle
records may be odd (`49` at `(64, 7)`). The flip-set expansion taken imaginary-part-wise is an identity in `O⁺` whose linear term is
`Σ_(pairs) σ_x · 2 Im V_x` with the **integer** pair sum `σ_x = τ_x + τ_(M−x) ∈ {0, 1, 2}`.

**Two exact identities `[P]`.** (i) `V_x − V_(M−x) = (ζ^x + ζ^(−x)) · e_(M/2−2)(ζ^(B ∖ {x, M−x}))`: the difference of the two columns of a
conjugate pair is `2cos(2πx/N)` (valuation `2` for odd `x`) times the **middle record of the canonical four-defect set** `B ∖ {x, M−x}`,
which is anti-mirror (`ζ^C = −conj ζ^C`) and hence has a real middle record. So "which element of the pair is flipped" enters the record
only through these canonical symmetric records, and the constancy of the depth `160` on HR's hull at `N = 128` (all `2^16` choices
present) forces `v_π(e_(M/2−2)(ζ^(B∖{x,M−x}))) ≥ 3M/2 − 1` for every odd `x`: the fine flips are screened by the depth of symmetric
canonical sets, fold rigidity one level up. (ii) `Φ(M−x) = i^(−x) tan(πx/N) Φ(x)` for the middle record, `tan(πx/N) = i(1−ζ^x)/(1+ζ^x)` a
unit `≡ 1 (mod π^(M−1))`; so `Φ(x)` and `Φ(M−x)` have opposite type (real/imaginary) yet agree to `M − 1` digits beyond the leading one.
The real/imaginary distinction is `2`-adically invisible to that order, which is why the pair-sum regime is long.

**The budget `[D]`.** Odd pairs: `M/4` unknowns `σ_x (mod 2)`, entering at the floor `3M/2 − 2`, one new independent equation every `4`
digits in the data (§3.2.51; the quadruple structure of `(1+s)F_2[[s²]]` under the conjugation pairing), so the odd rung is exhausted by
`3M/2 − 2 + 4·M/4 = 5M/2 − 2`; at `N = 128` this is `158` and the escape is `160`. Rung `j` has `M/2^(j+1)` pair unknowns from the floor
`M + 2^(j−1)(M/2 − 2)` with step `2^(j+1)`, a budget of `M` digits each, overlapping. At `N = 256` the top (`≥ 406 > 3M = 384`) is beyond
the range where the quadratic layer is silent, consistent with HR's non-affine top level there. So in the pair-sum regime the escape is
where the cumulative equations meet the unknowns and the carry's next digit mismatches; beyond `3M` the same must be shown with the
quadratic terms `4Ψ(⊇S)` (coset-completed `h_(r−2)`), whose valuations D8 found to be class functions.

**What remains for a proof `[D]`.** (a) The spacing law: the digit matrix of the odd pair columns (built from `Φ(x) + Φ(M−x)`, i.e. from
`t^x/[x]_(t²)` and its conjugate twist) has rank growing by one every `4` digits, from the floor; this is a statement about Lucas submasks
of `x` and `M − x` and should follow from §3.2.50's bit-entry law `2^k` together with the pairing. (b) Genericity of the carry: the digit
sequence of `K = Σ_(k odd) ε_k R_k/(1−ζ^k) − (1+i) Σ_(k≡2) R_k/(1−ζ^k)` (cotangent products) is not in the span of the pair columns beyond
the exhaustion digit; equivalently the forced pair-sum combination mismatches `K` within `O(1)` digits of `5M/2 − 2`. (c) The screening of
the fine flips, identity (i), reduces to lower bounds on the middle records of canonical anti-mirror four-defect sets, the same calculus
with `D = {1, i, ζ^x, −ζ^(−x)}`. (d) Beyond `3M`, the quadratic layer. None of (a)–(d) is proved; each is an explicit statement in the
defect-completion calculus. The prize is not proved.

### 3.2.56 PS measured: the pair-sum regime decides up to `N = 128` and its maximum is the mirror at `(M/2)(log₂M − 1)`, but at `N = 256` the deepest sections leave it; exact laws for the pair agreement and the anti-mirror four-defect records `[T]` + `[P]` + `[X]`

**Task PS (scratch `ps_pairs/`, `REPORT_PS.txt`; exact in `Z[ζ_N]`, the carry pieces exact mod `2^64`, the pair-sum solution space
enumerated exhaustively with exact records, so all quadratic and higher terms are included) `[T]`.**
(P1) `w_x := v_π(V_x − V_(M−x))` is the same for every odd `x`: for the middle record `w_x = M + 2^ν − 2 = M + v_π(V_x)` (`46, 94, 190` at
`N = 64, 128, 256`), far above the `3M/4` guessed in §3.2.54; for the non-middle `(64, 7)`, `(64, 23)`: `w_x = v_π(V_x) + 2^ν = 14`.
`conj Φ(x) = (−1)^((x+1)/2) Φ(x)` is exact for the middle record and false otherwise; `V_(M−x) = −conj V_x` is exact always.
(P2) For digits `< M` the pair-sum conditions are exactly linear mod `2`, one new independent equation every `4` digits from `2^ν − 2`.
Rank over the `M/4` odd pair unknowns: `5/8`, `9/16`, `17/32` at `N = 64, 128, 256`: **rank `M/8 + 1`**, not `M/4`, because the classes
`{x, −x, M/2 ± x}` pair two conjugate pairs. Exact depths over the full pair-sum solution space: `(64, 15)`: all `8` solutions at `32`,
`d* + M = 64 = ` HR; `(128, 31)`: `66 (64 solutions), 70, …, 90, 96 (1)`, `d* + M = 160 = ` HR, **unique maximum = the mirror
`σ ≡ 1`**; `(256, 63)`: `130 (16 384), …, 186, 256 (1)`, unique maximum the mirror, `d* + M = 384`, **but HR's sections at `≥ 406` are not
pair-sum sections**. Non-middle `(64, 7), (64, 23)`: inconsistent at digit `17`, top `49 = ` HR. `σ ≡ 0` reproduces `v_π(K)`
(`90`, `186`).
(P3) `v_π(V_x − Φ(x)) = M − 2` for every odd `x` (so the Gaussian corrections to the columns sit at `K`-digit `M − 2`, `a_r`-digit `2M − 2`,
as estimated in §3.2.55); the exact carry decomposition `K = S + Σ_(odd k) ε_k (R_k − 1)/(1 − ζ^k) − (1+i) Σ_(k ≡ 2 (4)) R_k/(1 − ζ^k)`
holds, with all three pieces of valuation `≥ M` for the middle record at `N ≥ 64` (`S`: `36, 84, 180`; `R`-part: `32, 88, 184`; even
part: `36, 84, 180`), so **layer 2 is homogeneous for the middle wall record** and the canonical depth is `≥ 2M` there.
(P4) `R_k = i^(k−1) Π_(l<k) cot(πl/N)` and `c_k = i^(k−1) C_k (1 + i cot(πk/N))` confirmed numerically; the identity `c_k = R_k + R_(k+1)`
(so `R_(k+1) = R_k (1 + ζ^k)/(1 − ζ^k)`) is the recursion form of §3.2.49.

**Exact law for the anti-mirror four-defect records `[P]` from P1 and §3.2.55(i).** `V_x − V_(M−x) = (ζ^x + ζ^(−x)) e_(M/2−2)(ζ^(B∖{x,M−x}))`
with `v_π(ζ^x + ζ^(−x)) = 2` gives, for every odd `x` and `N ≥ 64`,
`v_π( e_(M/2−2)(ζ^(B ∖ {x, M−x})) ) = 3M/2 − 4`:
the middle record of every canonical anti-mirror four-defect wall set has depth exactly `3M/2 − 4`, independent of `x`. (The bound
`≥ 3M/2 − 1` claimed in §3.2.55 from hull constancy is **retracted `[X]`**: the fine flip enters `a_r` at digit `5M/2 − 2 = 158` at
`N = 128`, and the constancy of the depth `160` across the choices of element must come from the quadratic terms, which the pair-sum
enumeration includes.)

**What this changes `[D]`.** (1) The corpus law `(k−2)N/4 = (M/2)(log₂M − 1)` is exactly the pair-sum maximum, attained uniquely by the
mirror section for `N ≥ 128`; the deepest sections from `N = 256` on are **not** mirror and use the fine flips and the quadratic layer
(`406 > 384 = 3M`). So the architecture "pair sums force the mirror, then an explicit real record" proves the depth bound only on the
pair-sum slice; the general argument must handle the full tower beyond `3M`. (2) The spacing law (one equation per `4` digits) and the
rank `M/8 + 1` are now data to prove from the Lucas structure of `t^x/[x]_(t²)` and the two symmetries; they give the pair-sum ladder
exactly. (3) The screening of the fine flips is an exact statement about four-defect canonical records (law above), i.e. the same
calculus one defect-level up, with `D = {1, i, ζ^x, −ζ^(−x)}` a union of two conjugate pairs. The prize is not proved.

### 3.2.57 Where the rigidity lives: the fold is the Frobenius of the ramified prime, the split prime makes the domain rational, and the norm of a record ties depth and collisions into one integer `[P]` + `[D]`

**Fold = Frobenius at the ramified prime `[P]`.** For `N = p^k` the prime `p` is totally ramified in `Q(ζ_N)`, with residue field `F_p`,
and for every multiset `A ⊂ μ_N`, `E_(A^p)(X^p) ≡ E_A(X)^p (mod p)` (§3.2.43). So **squaring the domain is the Frobenius of the residue
field at `2`**: the fold tower `A → A² → A⁴ → …` is the sequence of Frobenius images, the truncation law `Z[ζ]/π^(2^j) ≅ F_2[Z/2^j]` says
the first `2^j` digits of any record are the record of the `(m − j)`-fold fold reduced mod `2`, and every rigidity statement of this note
(full-base theorem, Frobenius descent and its horizon `Q − Q/p`, parity-digit lemma, the ladder) is a statement about the `2`-adic
expansion along this tower. This is what "smooth domain" buys: the domain is a `2`-group, its squaring map is the Frobenius of the one
prime that sees its tower, and the Galois group `(Z/N)^×` acts through the Frobenii of the primes at the rungs (`ℓ ≡ 1 + 2^j u`,
`u` odd, acting as the fibre rotation `x ↦ x · (x^(2^j))^u`; `j = K − 1` is the decimation conjugate `σ_(M+1)`, §3.2.25).

**The split prime is blind to it `[P]` + `[D]`.** At a prime `ℓ ≡ 1 (mod N)`, `μ_N ⊂ F_ℓ^×`, the Frobenius is trivial on the domain, and
the fold identity `E_A(X)E_A(−X) = E_(A²)(−X²)` holds in `F_ℓ[X]` as a bare algebraic identity with no congruence content: `2` is a unit,
so the Graeffe relation `e_r(A²) = e_r(A)² − 2e_(r−1)e_(r+1) + …` gives no divisibility. Nothing in `F_ℓ` distinguishes a record of
`2`-adic depth `(M/2) log₂ M` from a unit. The power-residue symbols of `F_ℓ` restricted to `μ_N` are the exponent classes
(`χ_(2^j)(ω^a) = ζ_(2^j)^(au)`, `ℓ − 1 = Nu`), so the decimation rungs are visible in `F_ℓ` as characters, but the sign of a point
(the top bit of its exponent, the choice of section) is not a character, and the sheet balance has no `F_ℓ`-shadow.

**The norm identity: one integer carries both `[P]`.** For `G ⊂ μ_N` pair-free and `a_r = e_r(G) ∈ Z[ζ]`, with `Q_r(T) = Σ_(|T|=r) s^T
T^(σ(T)) ∈ Z[T]` the signed partition polynomial (`a_r = Q_r(ζ)`),
`𝔑_r(G) := N_(Q(ζ)/Q)(a_r) = Π_(k ∈ (Z/N)^×) e_r(G^k) = Res(T^M + 1, Q_r(T)) ∈ Z`,
and: (i) `v_2(𝔑_r(G)) = v_π(a_r)`, the depth, since `π` is totally ramified; (ii) `|𝔑_r(G)| ≤ C(g, r)^M`; (iii) for a split prime `p`,
`𝔑_r(G) mod p = Π_(ω′ primitive) Q_r(ω′)` is the product of the records of the whole Galois orbit `{G^k}` in `F_p`, so **some conjugate of
`G` has a vanishing `r`-record in `F_p` iff `p | 𝔑_r(G)`**; (iv) `(K1) ⟺ 𝔑_r(G) ≠ 0 ⟺ Q_r` coprime to `Φ_N`. Hence the `2`-adic depth
(the structured part) is the `2`-part of this integer, the collisions at split primes (the random part) are its odd part, and the
archimedean size bounds both at once:
`#{ split primes p : some conjugate of G has e_r ≡ 0 in F_p } ≤ ( M log₂ C(g, r) − v_π(a_r) ) / log₂ 3`.
A deep record leaves less room for collisions; a zero record has infinite depth and collides at every prime (the coset-union
structured zeros). This is the precise content of "a geometric series over rungs, summed `2`-adically, with an exact collision count at
the prize prime": the rungs are the digits of the `2`-part, the collision count over the orbit is `v_p` of the same norm, and the two are
read off one integer whose size is fixed by the chord-product bound.

**What this does and does not give `[D]`.** It gives the right decoupling: the conditional theorem's structured half is a theorem about
`v_2(𝔑_r)` (finite for every pair-free `G`) and its random half a statement about the odd parts of the `𝔑_r` as `G` varies. It does not
by itself prove `(K1)`: the bound above is weak numerically (`M log₂ C ≈ M²` against depth `≈ (M/2) log₂ M`) and no split prime can
certify nonvanishing without a computation. The one new lever is (iv): `(K1)` is the coprimality of the signed partition polynomial
`Q_r` with `T^M + 1`, and `v_2 Res(T^M + 1, Q_r)` is computed by the expansion of `Q_r` at `T = 1 + s`, which is the digit calculus of
§3.2.48–3.2.50 in another coordinate. The prize is not proved.

### 3.2.58 The one integer, broken down: Galois product, negacirculant determinant, the tower factorisation of the circulant, Pell telescoping down the folds, the prime factorisation by rungs, and the pure `2`-power norm of the canonical section `[P]` + `[D]`

Fix `G ⊂ μ_N` pair-free, `|G| = g`, `r`, and the signed subset-sum counts `q_n := Σ_(|T| = r, σ(T) = n) s^T` (`n ∈ Z`, `σ(T) = Σ_(a∈T) a`
with exponents in `[0, M)`), their reduction to `Z/N` (`q_c`, `c ∈ Z/N`) and their sheet-balanced fold to `Z/M`,
`q̄_c := q_c − q_(c+M) = Σ_(σ(T) ≡ c (M)) s^T (−1)^(⌊σ(T)/M⌋)` (`c ∈ Z/M`), so that `a_r = e_r(G) = Σ_(c<M) q̄_c ζ^c`, and
`Q̄_r(T) := Σ_(c<M) q̄_c T^c`. Then `𝔑 := 𝔑_r(G) = N_(Q(ζ)/Q)(a_r)` has the following forms.

(F1) **Galois product, a CM norm.** `𝔑 = Π_(k ∈ (Z/N)^×) e_r(G^k) = Π_(k odd, k < M) |e_r(G^k)|² ≥ 0`: a product of `M/2` squared
moduli of records of sets in the same domain (the conjugate sets `G^k = {g^k}`); all have the same `2`-adic depth, so the depth is an
orbit invariant.

(F2) **Resultant and determinant.** `𝔑 = Res(T^M + 1, Q̄_r(T)) = det Negacirc(q̄_0, …, q̄_(M−1)) = ± q̄_top^M Π_(Q̄_r(α) = 0) (α^M + 1)`:
the determinant of the `M × M` negacyclic matrix of the sheet-balanced counts, equivalently the product over the roots of the signed
partition polynomial of `α^M + 1`. `(K1) ⟺ 𝔑 ≠ 0 ⟺ Q̄_r` has no root among the primitive `N`-th roots of unity.

(F3) **Tower factorisation of the circulant `[P]`.** The full circulant determinant of the unfolded counts factors by the cyclotomic
divisors of `T^N − 1`, i.e. by the rungs of the fold:
`det Circ_N(q_0, …, q_(N−1)) = Π_(d | N) Res(Φ_d, Q_r) = Π_(j = 0)^(K) N_(Q(ζ_(N/2^j))/Q)( e_r(G^(2^j)) ) =: Π_j 𝔑^((j))`,
since `Q_r(ζ_(N/2^j)) = e_r(G^(2^j))` is the record of the `j`-fold fold (a multiset). `𝔑 = 𝔑^((0))` is the primitive factor; the
bottom factors are `𝔑^((K−1)) = [X^r](1+X)^(n_+)(1−X)^(n_−)` and `𝔑^((K)) = C(g, r)`. In the hard two-defect regime the fold's record
vanishes exactly (`e_r(A²) = ±h_r(y_1, y_2) = 0`), so `𝔑^((1)) = 0` and the circulant of the signed counts is singular while the primitive
factor must not be: the whole difficulty sits in the top factor of a determinant whose next factor is zero.

(F4) **Pell telescoping down the folds `[P]`.** With `a_r = E + ζ O`, `E = Σ_(c′) q̄_(2c′) ζ_M^(c′)`, `O = Σ_(c′) q̄_(2c′+1) ζ_M^(c′)` (the
even and odd decimations of the counts), `N_(Q(ζ_N)/Q(ζ_M))(a_r) = a_r σ_(M+1)(a_r) = E² − ζ_M O²`; iterating the same decimation
on the result in `Z[ζ_M]`, and so on, `𝔑 = N_(Q(i)/Q) ∘ … ∘ (x² − ζ_(M/2^j) y²) ∘ … (a_r)`, ending with `x² + y²`: the integer is computed
from the counts by one binary quadratic form per rung, each in the even/odd decimation of the previous level. This is the arithmetic
form of "telescoping both ways": up the tower the record is the convolution of the levels' records, down the tower its norm is the
composition of the Pell forms of the levels.

(F5) **Prime factorisation by rungs `[P]`.** `𝔑 = 2^(v_π(a_r)) · Π_(p odd) p^(f_p m_p)`, with `f_p` the order of `p` modulo `N`
(`f_p = 1` for the split primes `p ≡ 1 (mod N)`; `f_p = 2^(K − j)` for a prime at rung `j = v_2(p ∓ 1) < K`, so `f_p = 2` for the mirror
primes `p ≡ −1 (mod N)`) and `m_p = Σ_(𝔭 | p) v_𝔭(a_r) ≥ 0` the number of collisions of the Galois orbit at the primes above `p`, counted
with multiplicity. The exponent of `2` is the structured depth; the exponent of a prime at rung `j` is a multiple of `2^(K−j)`, because
its Frobenius moves a colliding conjugate around a fibre of the `j`-fold fold; only the split primes have unconstrained exponents.

(F6) **Size.** `Σ_(k odd < M) |e_r(G^k)|² = (M/2) ‖q̄‖²` (Ramanujan sums kill every `d ≢ 0, M`), with `‖q̄‖² = Σ_(c<M) (n_c^+ − n_c^−)²` the
total squared sheet imbalance; hence by AM–GM `𝔑 ≤ ‖q̄‖^M ≤ C(g, r)^M`, with equality in the first step iff all conjugate records have
equal modulus. The depth and the collisions divide this budget between them (§3.2.57).

(F7) **The canonical section has a pure `2`-power norm `[P]`.** For `G_0 = {ζ^a : a < M}`, `e_k(G_0) = ζ^(k(k−1)/2) [M choose k]_ζ` is a
ratio of products of `(1 − ζ^j)`, and `N(1 − ζ^j) = 2^(2^(v_2 j))`, so `𝔑_k(G_0) = 2^(M − 2^(v_2 k))` exactly: **no odd prime ever divides
it**; the canonical complete section and all its Galois conjugates have nonvanishing records at every split prime, for every `k`. The odd
part of `𝔑`, the random part, is created entirely by the flips. For the canonical wall set `a_r^((0)) = Σ_s (−1)^s [s+1]_i c_(r−s)` is a
sum, not a product, and its norm has odd factors in general; their rung structure is task NF.

(F8) **Reductions.** `𝔑 ≡ Π_(ω′ primitive) Q̄_r(ω′) (mod p)` for split `p` (the orbit's collision product); `𝔑 ≡ 0 (mod 2) ⟺ C(g, r)`
even (Lucas, the first digit); and `v_2(𝔑) = v_π(a_r)` is the full ladder.

**Status `[D]`.** The breakdown is complete and exact; the content of `(K1)` is that the primitive factor `𝔑^((0))` of the circulant of the
signed counts is nonzero for every pair-free `G`, i.e. that the negacirculant of the sheet-balanced counts is nonsingular. The prize is
not proved.

### 3.2.59 MR measured: the mirror is neither necessary nor sufficient; what is necessary at depth is the sign-free symmetry of the odd rung; the symmetric loci are plateaus at the canonical depth; a canonical law `5M/2 − 6` `[T]` + `[X]` + `[P]` + `[D]`

**Task MR (scratch `mr_mirror/`, exact `mr.c`, reproduces HR and every canonical depth) `[T]`.** Wall pair, `P_x := τ_x + τ_(M−x)` the
integer pair sum, `M_odd = {P_x = 1 ∀ odd x}` (odd part conjugation-closed), `M_all = {P_x = 1 ∀ x}` (`conj(A) = A`), anti-mirror
`= {P_x ∈ {0,2} ∀ x}` (`conj(A) = −A`; contains `τ = 0`).
(1) **No single pair sum is constant on any exact top level**, at any `(N, r)`. DT's reading "`τ_x + τ_(−x) = 1` for all odd `x`" at
`(128, 31)` was an artefact of fixing the even rungs canonical: **retracted `[X]`** in §3.2.51 and §3.2.56. What is constant on the top
levels are relations among pair sums: at `(32, 7)` the odd total; at `(64, 15)` `P_x = P_(M/2−x)`, the odd class total and the rung-2
total (six equations, the whole top level); at `(128, 31)` all twenty-two equations are pair-sum relations: **all sixteen odd `P_x` equal**
(fifteen relations), five in rung 2, one in rung 3, and the coupling `P_8 + P_16 + P_24 + P_31 = 1`.
(2) **Necessity.** In the middle regime every point of depth `≥ D_can − 2` has all odd pair sums equal, i.e. `conj(A_odd) = ± A_odd`
(threshold `152` at `N = 128`, `312` at `N = 256`, both `= D_can − 2`); on all `4518` points found at `406` at `N = 256` this holds, the
strict mirror on about half. It is not sufficient.
(3) **Sufficiency fails.** Depth on `M_odd`: `60 (1/2), 64` at `(64, 15)`; `124, …, 160 (1/128)` at `(128, 31)`; `252, …, ≥ 372` at
`(256, 63)`. **Depth on `M_all` is constant and equals the canonical depth** (`24, 42, 64, 42, 154, 314`), with no further parities, and
`τ = 0` (anti-mirror) and the half-rotation (in `M_all`) have equal depths everywhere. In the quarter regime (`(64, 7)`, `(64, 23)`,
`(256, 31)`) mirror symmetry and maximal depth are incompatible (`42` on the mirror loci against `49`; `216` on a hull disjoint from all
symmetric loci against canonical `186`).
(4) Pair flips (both bits of a pair) leave the depth unchanged in the middle regime for `N ≤ 128`, fail at the `46 → 49` step of the
quarter regime and at depth at `N = 256` (`360/1024` kept): the `N = 256` top is not a pair-sum object.
(5) `N = 256`, `r = 63`: three independent chains stall at `406 = 3M + 22`, still a lower bound; `r = 31`: top `216` on an affine hull of
dimension `45`.

**Theorem sketch: the symmetric loci are plateaus at the canonical depth `[P]` + `[D]`.** For a symmetric flip set `F = −F`
(anti-mirror), group the flip-set expansion by `S ↔ −S`: since `conj Ψ(⊇S) = −Ψ(⊇ −S)`, a pair `{S, −S}` contributes
`(−2)^|S| (Ψ(⊇S) − conj Ψ(⊇S)) = (−2)^|S| · 2i·Im Ψ(⊇S)`, and a self-paired `S = −S` contributes an imaginary `Ψ(⊇S)`. Every
sign-dependent term therefore gains the factor `2` and the imaginary part: for `|S| = 1`, `v_π(V_x − conj V_x) = v_π(V_x + V_(M−x)) = 2M`
at `(64, 15)` (P3: `Γ_x` real to order `M` for `x ≡ 3 (mod 4)`), so the linear symmetric terms sit at `3M`, far above `D_can`; the quadratic
ones at `2M + v_π(Ψ − conj Ψ)`. Whenever all these exceed `D_can`, `v_π(a_r(F)) = v_π(2K) = D_can` for every symmetric `F`, and the same
argument around the half-rotated base point gives `M_all = F_h + (anti-mirror)`. This is the content of (3): **full conjugation symmetry
freezes the record at the canonical depth**; the mechanism is the reality of the canonical punctured records. The general proof needs
`v_π(Ψ(⊇S) − conj Ψ(⊇S)) > D_can − M|S|` for all `S`, which at `N = 128` is borderline for `|S| = 2` and is what the constancy measures.

**A canonical law `[D]`.** The canonical middle depths are `24, 64, 154, 314` at `N = 32, 64, 128, 256`: `D_can = 5M/2 − 6` at `N = 128`
and `256` (`154 = 160 − 6`, `314 = 320 − 6`), `2M` at `N = 64`, `3M/2` at `N = 32`. Conjecture: `D_can = 5M/2 − 6` for `N ≥ 128`, i.e. the
canonical wall record's depth is `4` digits below the entry `5M/2 − 2` of the fine flips, which is exactly the margin that makes the
symmetric loci plateaus. To be tested at `N = 512` (prediction `634`).

**The architecture, corrected `[D]`.** Depth beyond `D_can − 2` requires the odd rung to be conjugation-symmetric up to a global sign
(sign-free mirror), and then the extra depth is created by **asymmetric** configurations of the even rungs (and at `N = 256` by
coordinates outside the pair sums): symmetry at the finest scale, broken symmetry below it. Fully symmetric sets gain nothing. The
closing argument must therefore bound the depth of odd-symmetric sets with free even rungs, recursively the same problem one rung down
with the odd rung frozen, which is the fold recursion of §3.2.53 with the symmetric odd rung as the induction's constant. The prize is not
proved.

### 3.2.60 The odd-symmetric reduction: phases cancel, the quarter-set form, the recursion term `ρ_(M/4) · e_mid(A_0)`, and the corpus law as the fixed point of `D(N) = M/2 + 2D(M)` `[P]` + `[T]` + `[D]`

**Setting.** Middle record `r = M/2 − 1` of a wall set `A = A_0 ⊔ ζG_1` (§3.2.53), with the odd rung symmetric as MR requires at depth:
`conj(ζG_1) = ε ζG_1`, `ε = ±1`, i.e. `conj(G_1) = ε ζ_M G_1`. The involution `ι(z) = ζ_M^(−1) conj(z)` of `μ_M` (`ι(ζ_M^b) = ζ_M^(−1−b)`)
has no fixed points and commutes with `z ↦ −z`, so the `ε = 1` symmetric complete sections are `G_1 = H ⊔ ι(H)` with `H` one point from
each `ι`-orbit of antipodal pairs: `2^(M/4)` of them (the sixteen free odd bits at `N = 128`); `ε = −1` is `G_1 = H ⊔ −ι(H)`.

**Phases cancel `[P]`.** `conj(e_j(G_1)) = e_j(ε ζ_M G_1) = ε^j ζ^(2j) e_j(G_1)`, so `ρ_j := ζ^j e_j(G_1)` satisfies `conj(ρ_j) = ε^j ρ_j`:
real for `ε = 1`, and for `ε = −1` real or imaginary with the parity of `j`. Hence
`e_r(A) = Σ_j ζ^j e_j(G_1) e_(r−j)(A_0) = Σ_(j=1)^(M/2) ρ_j · e_(r−j)(A_0)`,
**a combination of the records of the even part `A_0 ∈ 𝒲(M)` with real (or `i^j`-twisted) coefficients**: the symmetric odd rung
contributes no phase. In quarter-set form, with `Q = ζH` (`M/4` odd-exponent points) and `A_odd = Q ⊔ ε conj(Q)`,
`Σ_j ρ_j X^j = E_Q(X) · E_(ε conj Q)(X)`, so `ρ_j = Σ_i e_i(Q) · ε^(j−i) conj(e_(j−i)(Q))` is the (twisted) autocorrelation of the
quarter set's records, and `E_A = E_(A_0) · E_Q · E_(ε conj Q)`.

**Valuations of the terms `[P]`.** `v_π(ρ_j) = v_π(e_j(G_1)) = M − 2^(v_2 j + 1)` for `0 < j < M/2` (full-base theorem at conductor `M`),
`ρ_(M/2)` a unit. The index `r − j = M/2 − 1 − j` of `A_0`'s record is even for odd `j` (unit records), `≡ 1 (mod 4)` for `j ≡ 2 (mod 4)`
(valuation `M/2`), and `≡ 3 (mod 4)` for `j ≡ 0 (mod 4)` (the open records of `A_0`, its own ladder). The term `j = M/4` is distinguished:
`ρ_(M/4) · e_(M/4−1)(A_0)`, **the quarter record of the symmetric odd rung times the middle record of the even part**, with
`v_π(ρ_(M/4)) = M − M/2 = M/2`. So `e_mid(A) = ρ_(M/4) e_mid(A_0) + Σ_(j ≡ 0 (4), j ≠ M/4) ρ_j e_(r−j)(A_0) + (odd and ≡ 2 terms)`.

**The recursion in the data `[T]` + `[D]`.** MR's exact flag on `M_odd` at `(128, 31)` has levels `124, 132, 140, 148, 152, 156, 160` (and
`154`), and the `(64, 15)` ladder has levels `46, 50, 54, 58, 60, 62, 64`: **`level_128 = 2 · level_64 + 32 = 2 · level_64 + M/2`** for every
listed level except `154`, and the flag on `M_odd` is "the `(64, 15)` odd-rung flag moved up one rung", i.e. the depth on the symmetric
locus does not depend on the quarter set `Q` and reads the ladder of `A_0`. This is the statement
`v_π(e_mid(A)) = M/2 + v_π(e_mid(A_0))` (`π = π_N` on both sides; `v_(π_N) = 2 v_(π_M)`),
i.e. the recursion term dominates and the other `j ≡ 0 (mod 4)` terms (which individually can be shallower, e.g. `j = M/4 ± 4` at
`v_π(ρ_j) + v_π(e_(r−j)(A_0)) = (M − 8) + 2M′` with `A_0`'s quarter-type records at their constant depth `M′`) cancel among themselves.
Iterating, `D(N) = M/2 + 2 D(M)` with `D(32) = 24` gives `D(64) = 64`, `D(128) = 160`, `D(256) = 384`: **the corpus law
`(M/2)(log₂ M − 1)` is the fixed point of the symmetric recursion**, the maximum over the pair-sum slice (PS), attained with `A_0`
maximal at the lower conductor. At `N = 256` the true maximum `≥ 406` exceeds `384`: there the recursion term no longer dominates for the
deepest sets, which are odd-equal but reach further through the `j ≡ 0 (mod 4)` terms with `A_0` not maximal, the non-pair-sum
coordinates of MR. So the recursion is the structure of the pair-sum slice, exact there through `N = 128`, and the general argument
has to control the full sum over `j ≡ 0 (mod 4)` of `ρ_j e_(r−j)(A_0)`: the autocorrelation of the quarter set against the open records
of the even part, one rung down. The prize is not proved.

### 3.2.61 NF and C1–C2 measured: the norms factor as predicted, the canonical law `5M/2 − 6` holds to `N = 1024`, the symmetric pair column equals the carry in depth by an exact identity, the plateau theorem is proved modulo two canonical inputs, and only rungs one and two can pass the canonical depth `[T]` + `[P]` + `[D]`

**Task NF (scratch `nf_norms/`, exact, python-flint) `[T]`.** F1: `𝔑_k(G_0) = 2^(M − 2^(v_2 k))` for `N = 16, 32, 64` and all `k`, no odd
factor (53/53). F4: the circulant factorisation `det Circ_N(q) = Π_j N(e_r(G^(2^j)))` holds (250/250 at `N = 16, 32`); on the canonical
wall set the `j = 1` factor vanishes for **every odd `r`**, since `A_0² = μ_M ∖ {±1}` has generating polynomial `1 + X² + … + X^(M−2)`. F5:
the Pell descent `E² − ζ_M O²` down to `x² + y²` reproduces `𝔑` (125/125). F2, canonical wall norms: `v_2 = ` the canonical depth in every
case (`24; 42, 64, 42; 74, 90, 154`); the `v_2`-pattern by `r` at `N = 64` is `16 0 32 0 16 0 42 0 16 0 32 0 16 0 64`, i.e. `M/2` at
`r ≡ 1 (4)` (§3.2.44), `M` at `r ≡ 3 (8)` (§3.2.52), `M + 10` at `ν = 3`, `2M` at the middle; **every odd prime of a canonical wall norm
lies on the top rung (`p ≡ ±1 (mod N)`) and appears squared** (`a_r(A^((0)))` is real up to a unit, so the norm is a square in the real
subfield); the norms are tiny (`86` digits at `(128, 31)` against `≈ 1140` for the bound). F3, 320 random sections: odd primes almost
only on the top rung, split primes with exponent `1`, lower rungs only `3⁴, 7², 7⁴, 17², 31²`; `𝔑 = 0` never. The rule "exponent `∈ f_p Z`"
of §3.2.58 (F5) is automatic for unramified primes (`v_p(𝔑) = Σ_(𝔭|p) f_𝔭 v_𝔭`) and is a consistency check, not a constraint `[X]`.

**Tasks C1–C2 (scratch `c12_canon/`) `[T]`.** C1: the canonical middle wall depth is `24, 64, 154, 314, 634, 1274` at `N = 32, …, 1024`:
**`D_can = 5M/2 − 6` from `N = 128` on**, the conjecture of §3.2.59. C2: for every odd `x`, `v_π(V_x + V_(M−x)) = v_π(V_x − conj V_x) =
D_can` exactly (`64, 154, 314`), not `2M`; `w_x = v_π(V_x − V_(M−x)) = 3M/2 − 2`; the quadratic coefficients have a single valuation per
`2`-adic class, `min v_π(Ψ) = M/2 − 3`, `min v_π(Ψ ± conj Ψ) = M/2 − 2`, and `Ψ(x, M−x)` is purely imaginary with `v_π ≥ M/2 − 2`.

**The identity behind `v_π(V_x + V_(M−x)) = D_can` `[P]`.** With `C = B ∖ {x, M−x}` (anti-mirror, `ζ^C = −conj ζ^C`), the one-point
formulas give `2K = e_r(ζ^B) = e_r(ζ^C) + (ζ^x − ζ^(−x)) e_(r−1)(ζ^C) − e_(r−2)(ζ^C)` and `V_x + V_(M−x) = (ζ^x − ζ^(−x)) e_(r−1)(ζ^C) −
2 e_(r−2)(ζ^C)`, hence
`V_x + V_(M−x) = 2K − e_r(ζ^C) − e_(r−2)(ζ^C)`,
and `V_x − V_(M−x) = (ζ^x + ζ^(−x)) e_(r−1)(ζ^C)` (§3.2.55). The odd records of the anti-mirror set are purely imaginary; C2 says the
sum of its two records adjacent to the middle is deeper than `D_can`, so the symmetric pair column is the carry to leading order.

**Plateau theorem `[P]` modulo two canonical inputs.** Let `F = −F` (anti-mirror flip set; the mirror locus is its translate by the
half-rotation). Grouping the flip-set expansion by `S ↔ −S` (§3.2.59): the linear terms are `−2 Σ_(pairs ⊂ F) (V_x + V_(M−x))`, of
valuation `≥ M + D_can`; the quadratic terms are `4(Ψ(⊇S) − conj Ψ(⊇S))` and the self-conjugate `4Ψ(⊇{x, M−x})`, of valuation
`≥ 2M + M/2 − 2 = 5M/2 − 2`; every term with `|S| ≥ 3` has valuation `≥ 3M`. If `D_can = 5M/2 − 6` (C1, `N ≥ 128`; `2M` at `N = 64`), all of
these exceed `D_can`, so `a_r(F) = 2K + O(π^(D_can + 1))` and **`v_π(a_r(F)) = D_can` for every symmetric `F`**, which is MR's constancy on
`M_all` and on the anti-mirror locus. The two inputs are `τ`-free statements of the calculus: the canonical law, and `v_π(Ψ(⊇S) ± conj
Ψ(⊇S)) ≥ M/2 − 2` for `|S| = 2`.

**Who can pass the canonical depth `[P]` + `[D]`.** For arbitrary `F`, split each conjugate pair's contribution as
`τ_x V_x + τ_(M−x) V_(M−x) = (P_x/2)(V_x + V_(M−x)) + ((τ_x − τ_(M−x))/2)(V_x − V_(M−x))`: pairs with `P_x ∈ {0, 2}` contribute only the
symmetric column (`≥ M + D_can` in `a_r`), pairs with `P_x = 1` contribute a single column `V_x` or `−conj V_x`, at `a_r`-valuation
`M + v_π(V_x)`: `3M/2 − 2` on the odd rung, `2M − 4` on rung `2`, `3M − 8` on rung `3`, and deeper beyond. Since `D_can = 5M/2 − 6` and
the quadratic terms sit at `≥ 5M/2 − 3`, **a record can exceed the canonical depth only if the `P = 1` columns of rungs one and two
cancel the carry's three digits `5M/2 − 6, −5, −4`**, having first cancelled among themselves (the odd ladder from `3M/2 − 2`, the rung-2
ladder from `2M − 4`); rungs `≥ 3` and the quadratic layer cannot reach `D_can`. Above `5M/2 − 3` the quadratic terms join, which is why
pair flips stop being invisible there (MR) and why the `N = 256` top is not a pair-sum object. So the structure above the plateau is: a
linear matching problem in the pair sums of the first two rungs against three digits of the carry, followed by the full quadratic
layer. The prize is not proved.

### 3.2.62 NM measured: the four-defect law is exact, and above the plateau the record is a Boolean quadratic in the flips whose top is the quadratic layer cancelling the element-choice part of the linear layer `[T]` + `[P]` + `[D]`

**Task NM (scratch `nm_anatomy/`, exact) `[T]`.**
(1) The four-defect law of §3.2.55–56 is exact: `V_x − V_(M−x) = (ζ^x + ζ^(−x)) e_(M/2−2)(ζ^(B∖{x,M−x}))` in every case, and for every odd `x`
`v_π(e_(M/2−2)(ζ^(B∖{x,M−x}))) = 3M/2 − 4` (`44, 92, 188`); on the even rungs the value is constant per rung (`N = 256`: `248, 304, 308,
308, 308` for rungs `1..5`), giving the pair-agreement depths `w = v + 2^(v_2 x + 1)` (`252, 312, 324, 340, 372`).
(2) The `4518` sections found at depth `406` at `N = 256` have pair-sum vectors in one `8`-dimensional affine family. Odd rung: all
`32` pairs share one `P` (mirror or not, half each; element choices `50/50`). Even rungs: **exactly half the pairs of each rung are
mirror**, in a rigid class pattern (rung `1`: two of the four classes `{±2}, {±6}, {±10}, {±14} (mod 32)` with `a_2 + a_14 = 1`; rung `2`:
units locked with an odd number mirror; rung `3`: `P_8 + P_56 = 1`, `P_24 + P_40 = 1`; rung `4`: `P_16 = P_48`; rung `5`: `P_32 = 1 − P_odd`).
(3) Loci: `σ ≡ 1` on every rung (`M_all`) gives `314 = D_can` for every element choice (the plateau); PS's section (odd rung mirror,
even rungs canonical) gives `384` or `380` by one choice parity; at a fixed `406` pair pattern the element choices give `364 (1/2), 372, …,
404, 406 (1/64)`: six choice parities.
(4) Layers: with `L_k := Σ_(|S| = k) (−2)^k Ψ(⊇S)`, `v_π(L_3) ≥ 444` and `v_π(L_4) ≥ 572` on every section at `N = 256`, so
`a_r ≡ L_0 + L_1 + L_2 (mod π^444)`; `L_0 + L_1` is wrong from digit `318–388` on (`= v_π(L_2)`); at the canonical mirror `L_2` enters at
`378` and lifts `378 → 384`; at the `406`-sections `L_2` and the choice part of `L_1`, `−2 Σ_(P_x = 1) ±(V_(M−x) − V_x)`, both enter at
`318–388` and **cancel each other through digit `405`**; digits `384..405` of every `406`-section are `0`; the canonical PS mirror is
`π^384 (1 + O(π^28))`.

**Reading `[P]` + `[D]`.** Above the plateau the record is, modulo the cubic cut-off `v_π(L_3) ≥ 3M + 60`, the Boolean quadratic
`a_r(τ) ≡ 2K − 2 Σ_x τ_x V_x + 4 Σ_(x<y) τ_x τ_y Ψ(x, y)` on `{0,1}^(M−2)`, with canonical coefficients: `K` (two defects), `V_x` (three
defects), `Ψ(x,y) = ζ^(x+y) e_(r−2)(ζ^(B∖{x,y}))` (four defects), all `τ`-free objects of the defect-completion calculus. Writing the linear
layer per conjugate pair (§3.2.61), the part that survives the pair sums is `L_1^(choice) = −Σ_(P_x=1) χ_x (ζ^x + ζ^(−x)) e_(M/2−2)
(ζ^(B∖{x,M−x}))`, `χ_x = ±1` the element choice: **the fine flips enter through the anti-mirror four-defect middle records, and the
quadratic layer through the general four-defect records**, so the game above `5M/2 − 2` is a cancellation between two families of
four-defect canonical records with `±1` and `0/1` coefficients. NM says this cancellation reaches `88` digits at `N = 256` and is never
helped by the cubic layer. The closing statement is therefore: **the maximum over the cube of `v_π(2K − 2⟨τ, V⟩ + 4 τ^T Ψ τ)` is finite**,
with the cubic layer provably below it; both `L_1^(choice)` and `L_2` live one defect-level up (`d = 4`) in the same calculus, which is the
recursion in the number of defects: the `τ`-dependent depth at `d` defects is governed by the `τ`-free structure of the canonical records
at `d + 1` and `d + 2` defects. The prize is not proved.

### 3.2.63 The quadratic layer is the divided difference of the linear one: `Ψ(x,y) = V_x − ζ^x V[x,y]`, the Cayley form of the flipped record, and the Newton functional with sign-independent targets `[P]` + `[D]`

**Divided-difference identities `[P]`.** With `V_x = ζ^x e_(r−1)(ζ^(B∖x))` and the one-point formulas `e_(r−1)(ζ^(B∖x)) = e_(r−1)(ζ^(B∖{x,y}))
+ ζ^y e_(r−2)(ζ^(B∖{x,y}))`,
`Ψ(x, y) := ζ^(x+y) e_(r−2)(ζ^(B∖{x,y})) = (ζ^y V_x − ζ^x V_y)/(ζ^y − ζ^x) = V_x − ζ^x V[x,y] = V_y − ζ^y V[x,y]`, `V[x,y] := (V_x − V_y)/(ζ^x − ζ^y)`,
exactly. So **the quadratic coefficients of the flip expansion are the first divided differences of the column function `x ↦ V_x`** at the
nodes `ζ^x`, and the four-defect law of §3.2.55 is the case `y = M − x`: `V[x, M−x] = e_(M/2−2)(ζ^(B∖{x,M−x}))` (anti-mirror middle
record, depth `3M/2 − 4`), since `ζ^x − ζ^(M−x) = ζ^x + ζ^(−x)`. Inductively `Ψ(⊇S)` for `|S| = k` is the `(k−1)`-st divided difference of
`V` on `ζ^S` up to the factor `ζ^(σ(S)−…)`: the whole flip expansion is the Newton series of one function on the base. In this
language the quadratic layer reads
`L_2 = 4 Σ_(x<y ∈ F) Ψ(x,y) = 2(|F| − 1) Σ_(x∈F) V_x − 2 Σ_(x<y ∈ F) (ζ^x + ζ^y) V[x,y]`,
so, modulo the cubic layer,
`a_r(F) ≡ 2K + 2(|F| − 2) Σ_(x∈F) V_x − 2 Σ_(x<y ∈ F) (ζ^x + ζ^y) V[x,y]`;
for `|F|` even the surviving linear term is divisible by `4`, and the element-choice part of `L_1` for a pair with `P_x = 1` is
`∓(ζ^x + ζ^(−x)) V[x, M−x]` while a doubly flipped pair contributes `−2(ζ^x − ζ^(−x)) V[x, M−x]` through `L_2`: **everything above the
plateau is the pairing of the divided differences `V[x,y]` (four-defect canonical records) with the cosine and sine weights
`ζ^x ± ζ^(−x)`**, which is NM's "`L_2` cancels the choice part of `L_1`" in exact form.

**Cayley form `[P]`.** Summing the flip expansion as a product, `a_r(F) = [X^r] E_(G_0)(X) · Π_(a∈F) (1 − ζ^a X)/(1 + ζ^a X) /
((1+X)(1+iX))` exactly, the flips entering through the Cayley transforms `(1 − z)/(1 + z) = −i tan(πa/N)` of the flipped points
(§3.2.49's cotangents are the same objects). The window reduction `E_(G_0) → 1` (§3.2.48) gives
`a_r(F) ≡ (−1)^r [X^r] Π_(a∈F) (1 − ζ^a X) / ( (1+X)(1+iX) Π_(a∈F) (1 + ζ^a X) )  (mod π^(M/2))`:
modulo `π^(M/2)` the record depends on the flip set alone, through the Cayley product, with no reference to the rest of the base. In
the open regime the record is `≡ 0 (mod π^M)`, so this is a sheet-balance statement about Cayley products seen through the window.

**Newton functional `[P]` + `[D]`.** With `R_n(x) = Σ_(k≤n) (−1)^k c_k x^(n−k)` the Horner truncations of the canonical section's
polynomial and `[P; z_0, …, z_d]` divided differences, `Ψ(⊇S) = ± ζ^(σ(S)) [R_(r+1); 1, i, ζ^S]`, hence
`a_r(F) = Λ_F(R_(r+1))`, `Λ_F := Σ_(S⊂F) (−2)^|S| ζ^(σ(S)) [ · ; 1, i, ζ^S]`,
a linear functional on polynomials that depends only on the node set `{1, i} ∪ ζ^F`, **not on `r`**. Writing divided differences as
combinations of values, `a_r(F) = Σ_(z ∈ {1,i} ∪ ζ^F) λ_z(F) · R_(r+1)(z)` with `R_(r+1)(ζ^a) = ± e_(r+1)(G_0 ∖ ζ^a)`, the one-defect units of
the canonical section (§3.2.44, `= (−ζ^a)^(r+1)(1 + O(π^(M/2)))`): the sign dependence sits entirely in the universal weights `λ_z(F)`
(Lagrange weights of the node geometry on the circle), the index `r` entirely in the sign-free targets `e_(r+1)(G_0 ∖ z)`. The moments
`Λ_F(x^m) = Σ_(S⊂F, |S| ≤ m−1) (−2)^|S| ζ^(σ(S)) h_(m−1−|S|)(1, i, ζ^S)` are the window parts of the layers. The weights have negative
valuations (`1/Π(z − z′)`), so this is an exact but not a valuation-friendly decomposition; its use is structural: a zero record would be
a vanishing of a fixed geometric functional on the canonical one-defect data.

**Status `[D]`.** The four-defect calculus needed for the quadratic layer is the divided-difference calculus of the three-defect
columns, whose window form `t^x/[x]_(t²)` and corrections are known; the top above the plateau is the cancellation between the cosine-
and sine-weighted divided differences `V[x,y]` over the flipped pairs. The finiteness statement of §3.2.62 is now: the pairing of the
divided differences of the column function with the flip geometry cannot reproduce the carry's digits beyond a computable depth. Task QT
measures the exact top and the class tables of `V[x,y]` that this pairing is made of. The prize is not proved.

### 3.2.64 The quadratic coefficients in the window: the class law `v_π(Ψ(x,y)) = M/2 − 4 + 2^(v_2(x−y))` for odd pairs, `M/2 − 3` for mixed pairs, and the quadratic input of the plateau theorem as a window statement `[P]` + `[D]`

**Window form of the level-`(r−2)` column `[P]`.** For the middle record, `n := r − 2 = M/2 − 3 ≡ 1 (mod 4)`, and with the coset
completion `1/((1−X)(1−iX)) = (1+X)(1+iX)/(1−X⁴)`:
`h_n(1, i, w) = [M/8]_(w⁴) (w + 1 + i) + i w³ [M/8 − 1]_(w⁴)`, and since `[M/8]_(w⁴) = (1 − w^(M/2))/(1 − w⁴) = (1 − i^x)/(1 − w⁴)` for `w = ζ^x`,
`G(w) := w · h_n(1, i, w) = (1 − i^x) · P(w)/(1 − w⁴) − i^(x+1)`, `P(w) := i w⁴ + w² + (1+i) w`.
Expanding at `w = 1 + s′` (`s′ = ζ^x − 1`, `v_π(s′) = 2^(v_2 x)`): `P(w) = 2(1+i) + (3+5i) s′ + (1+6i) s′² + 4i s′³ + i s′⁴` with
`v_π(3+5i) = M/2` and `1 + 6i` a unit, so `v_π(P(w)) = 2 v_π(s′)`; and `1 − w⁴ = −s′⁴ (1 + O(π^(M−2)))` for odd `x`, so
`P(w)/(1 − w⁴) = −(1+6i)/s′² + …`. By §3.2.63, `Ψ(x, y) ≡ ζ^(x+y) (G(ζ^x) − G(ζ^y))/(ζ^x − ζ^y) (mod π^(M/2))`.

**Class law `[P]` (window, hence exact wherever the value is `< M/2`).** Using `v_π(ζ^x − ζ^y) = 2^(v_2(x−y))` and
`v_π((ζ^x − 1) + (ζ^y − 1)) = 2^(v_2(x−y))` (from `[x]_ζ + [y]_ζ = 2(…) + ζ^(min)[|x−y|]_ζ`):
- both `x, y` odd, `x ≡ y (mod 4)`: the unit parts `−i^(x+1)` cancel and `1 − i^x = 1 − i^y`, leaving `(1 − i^x)(1+6i)(1/s′² − 1/s″²)`;
  `v_π(Ψ) = M/2 + 2^(v_2(x−y)+1) − 4 − 2^(v_2(x−y)) = M/2 − 4 + 2^(v_2(x−y))` for `2 ≤ v_2(x−y) ≤ m − 2`;
- both odd, `x ≢ y (mod 4)` (`v_2(x−y) = 1`): the unit parts differ by `2` (deep) and `1 − i^x = ±i(1 − i^y)`, so no cancellation of the
  leading `1/s²` terms: `v_π(Ψ) = M/2 − 2 = M/2 − 4 + 2^1`, the same formula;
- one odd, one `≡ 2 (mod 4)`: `1 − i^y = 2` makes `G(ζ^y) ≡ i + O(π^(M−4))`, the odd side keeps its `π^(M/2−2)` part, `v_π(ζ^x − ζ^y) = 1`:
  `v_π(Ψ) = M/2 − 3`;
- both `≡ 2 (mod 4)`: `v_π(Ψ) = M − 8 + 2^(v_2(x−y))`.
Against D8 at `N = 64`: both odd `14, 16, 20` at `v_2(x−y) = 1, 2, 3` (formula `14, 16, 20`), mixed `13` (formula `13`), both `≡ 2 (4)`
`28, 32, 40` among the "higher classes"; against C2: `min v_π(Ψ) = M/2 − 3` at `N = 64, 128, 256` ✓. (At `v_2(x−y) = m − 1`, i.e. `y = x +
M/2`, the two nodes share `w⁴` and the class is special: `29` against `28` at `N = 64`.)

**The quadratic input of the plateau theorem `[P]` + `[D]`.** The theorem of §3.2.61 needs `v_π(Ψ(⊇S) ± conj Ψ(⊇S)) ≥ M/2 − 2` and
`v_π(Ψ(x, M−x)) ≥ M/2 − 2`. Since `conj Ψ(x,y) = −Ψ(M−x, M−y)` and `(M−x, M−y)` is in the same class as `(x, y)` with the same leading
digit (the window formula depends on `x` only through `x mod 4`, `v_2(x−y)` and the leading digits of `s′, s″`, all preserved by `x ↦ M−x`),
the symmetrised coefficient gains one digit over the class value, and the class minimum `M/2 − 3` becomes `M/2 − 2`; the self-conjugate
`Ψ(x, M−x)` falls in the classes `v_2(x − (M−x)) = v_2(2x − M) ≥ 1` with values `≥ M/2 − 2`. So **the quadratic input is a window
statement**, provable by the computation above, and the plateau theorem rests on a single unproved `τ`-free input, the canonical law
`D_can = 5M/2 − 6` (measured through `N = 1024`). The same window gives the valuations of the divided differences
`V[x,y] = (V_x − Ψ(x,y))/ζ^x`, the objects that carry the depth above the plateau (§3.2.63). The prize is not proved.

### 3.2.65 Exact closed form of the flipped record: `a_r(F) = 2K − 2 Σ_(a∈F) ρ_F(a) V_a` with cotangent-product weights; the record as a polynomial in the odd power sums of the flip set; QT-Q3 measured `[P]` + `[T]` + `[D]`

**Theorem `[P]`.** For the wall base and any flip set `F ⊂ B`,
`a_r(F) = 2K − 2 Σ_(a ∈ F) ρ_F(a) · V_a`, `ρ_F(a) := Π_(b ∈ F∖{a}) (1 + ζ^(b−a))/(1 − ζ^(b−a)) = Π_(b ∈ F∖{a}) i·cot(π(b−a)/N)`,
exactly, for every `r`. Proof. In the Cayley form `a_r(F) = [X^r] E_(G_0)(X) Π_(a∈F)(1 − ζ^a X)/(1 + ζ^a X) / ((1+X)(1+iX))` expand the Cayley
product in partial fractions: `Π_(a∈F) (1 − ζ^a X)/(1 + ζ^a X) = (−1)^|F| + 2 Σ_(a∈F) ρ_F(a)/(1 + ζ^a X)` (the residue at `X = −ζ^(−a)` is
`2 Π_(b≠a)(1 + ζ^(b−a))/(1 − ζ^(b−a))`). Since `[X^r] E_(G_0)/((1+X)(1+iX)(1+ζ^a X)) = e_r(ζ^(B∖a)) = 2K − V_a`, this gives
`a_r(F) = 2K[(−1)^|F| + 2 Σ_a ρ_F(a)] − 2 Σ_a ρ_F(a) V_a`; and evaluating the same partial fraction at `X = 0` gives the identity
`Σ_(a∈F) ρ_F(a) = (1 − (−1)^|F|)/2`, so the bracket is `1`. ∎ Checks: `|F| = 1`: `2K − 2V_a`; `|F| = 2`: `2K − 2ρ(V_a − V_b)` with
`ρ = (ζ^a + ζ^b)/(ζ^a − ζ^b)`, which equals `2K − 2V_a − 2V_b + 4Ψ(a,b)` by §3.2.63. The `2`-adic expansion `ρ_F(a) = Π_b (1 + 2q_(b−a))`,
`q_l = ζ^l/(1 − ζ^l)`, reproduces the layers: the `|S| = k` terms of the flip expansion are the `2^(k−1)`-fold products of the `q`'s.

**What the formula says `[D]`.** The weights `ρ_F(a)` are units, `≡ 1 (mod π^(M − 2^(v_2 (b−a))))` factor by factor, products of the same
Cayley ratios `i cot` that make up the half Gaussian binomials (§3.2.49) and the complete-section records; the targets `V_a` and `K` are
canonical, sign-free, with the class structure of §3.2.48–50 and §3.2.64. **The two-defect conjecture for the wall pair is exactly:
`Σ_(a∈F) ρ_F(a) V_a ≠ K` for every `F ⊂ B`**, and its depth is `M + v_π(K − Σ_(a∈F) ρ_F(a) V_a)`: the sign-dependent depth is the order of
contact between the carry and the column function weighted by the flip set's cotangent products. Equivalently, with
`Θ_F(X) := Π_(b∈F) (X + ζ^b)/(X − ζ^b) = Σ_k θ_k(F) X^(−k)` and `g(X)` the polynomial of degree `r − 2` with `g(ζ^a) = e_(r−1)(ζ^(B∖a))`
(a divided difference of the canonical Horner truncation), `Σ_a ρ_F(a) V_a = ½ [X^(−1)] Θ_F(X) g(X) = ½ Σ_j g_j θ_(j+1)(F)`, and
`Θ_F = exp(2 Σ_(m odd) p_m(ζ^F) X^(−m)/m)`: **the record is `2K` minus an explicit polynomial in the odd power sums of the flipped points**,
the Newton form of §3.2.43 with the canonical section as base point.

**Task QT, part Q3 (scratch `qt_q3/`) `[T]`.** (1) Two premises of NM corrected: the "`406`" dumps hold `406` pair patterns with random
element choices, of which about `1/64` reach `406` (`55` exact `406`-sections were used); and the choice part `Ch` and `L_2` cancel only
through digit `363` or `371`, the rest to `405` being supplied by the pair-sum part `L_0 + L_1^σ`. (2) In divided-difference coordinates,
`a_r = 2K + 2(|F|−2) S_1 − 2 S_2` holds modulo the cubic layer (`v_π ≥ 446` on the `406`-sections), `|F|` is even in all `55`, so the
`S_1` term is irrelevant, and **`v_π(2K) = v_π(2S_2) = 314` in every section, cancelling through digit `405`** (`383` at the mirror): the
climb above the plateau is the carry against the weighted divided-difference sum. By pairs: same-rung non-self-conjugate pairs carry the
`314` part; cross-rung pairs enter at `364/372`; self-conjugate pairs at `380–456` (absent at the mirror); the odd–odd classes start at
`254` and cancel among themselves down to `314`. (3) The choice columns `E_x = V_x − V_(M−x)` have rung valuations `190, 252, 312, 324,
340, 372` at `N = 256` (NM's four-defect values plus `2^(v_2 x + 1)`), their digit matrix over `318..406` has rank `23` growing every `4`
digits, `Ch` lies in its span on every section, `L_2` never does (it need not), and the quadratic window digits of the odd–odd classes
lie outside the `E`-span except for the self-conjugate class. (4) `Ψ = V_x − ζ^x V[x,y]` holds exactly on all pairs at `N = 64, 128, 256`.

**Status `[D]`.** With the closed form the problem for two defects is a statement about one unit-weighted sum against the canonical
carry; everything in it is explicit, and the layers are its `2`-adic expansion. The finiteness of the depth is the statement that the
cotangent products of a flip set, applied to the column function, cannot reproduce the carry's digits indefinitely. Q1–Q2 (exact top
and growth law) are still running. The prize is not proved.

### 3.2.66 V1–V2 measured: the closed form holds exactly, the carry and the weighted column sum agree to `278` digits on the deepest sections, and the weights obey an odd-multiplicity law on the `2`-adic distances inside the flip set `[T]` + `[P]` + `[D]`

**Verification (scratch `qt_v12/`) `[T]`.** `a_r(F) = 2K − 2 Σ_(a∈F) ρ_F(a) V_a` and `Σ_(a∈F) ρ_F(a) = [|F| odd]` hold exactly on
`260 + 580` random `(F, r)` at `N = 32, 64` (independent `80`-digit complex check, residuals `10^(−75)`, `10^(−67)`; double precision fails
by cancellation) and on all `55` exact `406`-sections and the PS mirror at `(256, 63)`. With `D(F) := K − Σ_(a∈F) ρ_F(a) V_a` and
`v_π(a_r) = M + v_π(D)`: `v_π(K) = v_π(Σ ρ V) = 186 = 3M/2 − 6` in every case; `v_π(D) = 278` on all `55` sections (`406 = 128 + 278`) and
`256` at the mirror (`384`); `K` and `Σ ρ V` agree digit for digit from `186` to `277`; the digits of `K` from `186` on are the same in every
section, `1111110011111111000000111111110000000011…`; `D` takes `12` distinct digit patterns over the `55` sections.

**Odd-multiplicity law for the weights `[P]`.** Write `u_d := (1 + ζ^d)/(1 − ζ^d) = 1 + 2 ζ^d/(1 − ζ^d)`; then `v_π(u_d − 1) = M − 2^(v_2 d)`
with leading digit `1` (as `2/π^M ≡ 1` and `(1 − ζ^d)/π^(2^(v_2 d)) ≡ 1 (mod π)`), and `ρ_F(a) − 1 = Σ_(∅ ≠ T ⊂ F∖a) Π_(b∈T) (u_(b−a) − 1)`.
The singleton terms at the top `2`-adic level of the differences `b − a` tie at valuation `M − 2^e` with leading digit `1`, and products
of two factors are deeper (`2(M − 2^e) > M − 2^(e−1)`), so
`v_π(ρ_F(a) − 1) = M − 2^(e*(a))`, `e*(a) := max { e : #{ b ∈ F∖a : v_2(b − a) = e } is odd }`,
exact in `3558/3558` instances at `N = 256` and at the mirror (my first guess, the largest level regardless of multiplicity, failed in
`576` cases, always on the deep side). Observed values `64, 96, 112, 120, 124, 126 = M − 64, …, M − 2`. The shallowest corrections,
`e* = m − 1`, come from a flipped quarter-turn partner `a + M/2`: this is the origin of HR's classes `{x, −x, M/2 ± x}`. The corrections
`(ρ_F(a) − 1) V_a` reach valuation `126 < 186 = v_π(K)`: the weighted sum `Σ ρ_F(a) V_a` first cancels internally from `126` to `186`
(sixty digits) and only then tracks the carry.

**Two-sequence form `[P]`.** Expanding the Cayley product as a series, `a_r(F) = Σ_(k=0)^r a_k^((0)) · c_(r−k)(F)`, with `a_k^((0))` the
canonical wall records (units for even `k`, valuation `M/2` for `k ≡ 1 (4)`, the canonical ladder for `k ≡ 3 (4)`) and
`c_m(F) := [X^m] Π_(b∈F) (1 − ζ^b X)/(1 + ζ^b X) = (−1)^m Σ_(T ⊂ F, 1 ≤ |T| ≤ m) 2^|T| ζ^(σ(T)) h_(m−|T|)(ζ^T) ≡ 2(−1)^m p_m(ζ^F) (mod 4)`
the Cayley coefficients of the flip set, all in `2Z[ζ]` for `m ≥ 1`: the record is the convolution of the canonical wall records with the
Cayley coefficients of the flips, and layer `2` in this form is `Σ_(m ≥ 1) (−1)^m a^((0))_(r−m) p_m(ζ^F) ≡ −K (mod 2)`, the columns being
`V_a = Σ_(m≥1) (−1)^(m−1) a^((0))_(r−m) ζ^(am)`.

**Status `[D]`.** The two-defect wall conjecture is `D(F) ≠ 0` with `D` explicit: canonical carry minus the column function weighted by
the cotangent products of the flip set, whose deviations from `1` are governed by the odd-multiplicity law. The deepest known sections
make `D` vanish to `92` digits beyond `v_π(K)` at `N = 256`. Q1–Q2 (exact top, growth law) are still running. The prize is not proved.

### 3.2.67 The canonical wall records as alternating sums of cotangent partial products: `2K = Σ_(j ≤ M/2) i^j R_j`, the `(M−1)`-arc as pure Cayley products, and the whole two-defect record inside the algebra of the Cayley units `[P]` + `[D]`

**The `(M−1)`-arc `[P]`.** With `u_l := (1 + ζ^l)/(1 − ζ^l) = i cot(πl/N)` and `R_j := Π_(l=1)^(j−1) u_l` (§3.2.49), the records of the arc
`{1, ζ, …, ζ^(M−2)}` are pure Cayley products: `[M−1 choose k]_ζ = Π_(l=1)^k (1 + ζ^(−l))/(1 − ζ^l) = ζ^(−k(k+1)/2) R_(k+1)`, so
`e_k(arc_(M−1)) = ζ^(k(k−1)/2) [M−1 choose k]_ζ = ζ^(−k) R_(k+1)`, a unit for every `k` (the arc is a one-defect set, §3.2.43).

**The canonical wall records `[P]`.** `A_0 = ζ · arc_(M−1) ∖ {ζ^(M/2)}`, and removing one point convolves with `(−i)^s`, so
`e_k(A_0) = Σ_(j=1)^(k+1) (−i)^(k+1−j) R_j` for every `k`, and for the middle record (`M/2 ≡ 0 (mod 4)`)
`2K = e_(M/2−1)(A_0) = Σ_(j=1)^(M/2) i^j R_j = −i Σ_(j=1)^(M/2) (−1)^j C_j`, `C_j := Π_(l=1)^(j−1) cot(πl/N)` (`C_1 = 1`):
**the carry is `−i/2` times the alternating sum of the cotangent partial products.** Check at `N = 16`: `1 − c_1 + c_1c_2 − c_1c_2c_3 =
−10.055` with `c_j = cot(jπ/16)`, and the symmetric arc `{ζ^a : 0 < |a| < 4} = −i A_0` has middle coefficient `[X³] Π_(a=1)^3 (1 + 2cos(πa/8)
X + X²) = 8c_1c_2c_3 + 4(c_1 + c_2 + c_3) = 10.055`, so `2K = −10.055 i` from both formulas; §3.2.49's form `c_3 + i c_1 − (1+i) c_2` gives the
same value. The canonical law of §3.2.59/61 becomes the `τ`-free statement
`v_2( Σ_(j=1)^(M/2) (−1)^j Π_(l<j) cot(πl/N) ) = 5M/2 − 6` (`N ≥ 128`; `2M` at `N = 64`, `3M/2` at `N = 32`),
an alternating sum of `M/2` real `2`-adic units with that much cancellation. Expanding `R_j = Π_(l<j)(1 + 2 q_l)` and summing the
`i`-geometric tails, `2K = −i Σ_(∅ ≠ T ⊂ [1, M/2)) 2^|T| q_T [max T]_i`, `q_T = Π_(l∈T) ζ^l/(1 − ζ^l)`, `[n]_i ∈ {0, 1, 1+i, i}`: the layers of
the carry by the size of `T`, the singletons giving the window formula of §3.2.49.

**Columns in the same algebra `[P]`.** Removing two points convolves with `h_n(p, q)`, so
`V_a = ζ^a e_(r−1)(A_0 ∖ ζ^a) = ζ^(a−r+1) Σ_(n ≥ 0) (−1)^n ζ^n h_n(i, ζ^a) R_(r−n)`,
and the weights are `ρ_F(a) = Π_(b ∈ F∖a) u_(b−a)`. Hence **the entire two-defect wall record is an explicit expression in the Cayley
units `u_l`**, `a_r(F) = 2K − 2 Σ_(a∈F) ρ_F(a) V_a`, with `K` and `V_a` built from the initial products `R_j = Π_(l<j) u_l` and the weights from
the difference products `Π_b u_(b−a)`; the relations of the units are `u_(−l) = −u_l`, `u_(l+M) = 1/u_l`, `u_l u_(M−l) = −1`, `u_(M/2) = i`,
`v_π(u_l − 1) = M − 2^(v_2 l)` with leading digit `1`, and for odd `l`, `u_l + 1 = 2/(π [l]_ζ)`.

**What this gives `[D]`.** Three `τ`-free statements now carry the structured half at two defects: the canonical law in cotangent form,
the quadratic bound (a window statement, §3.2.64), and the finiteness of the contact between `K` and the weighted column sums. The first
is the most concrete: an alternating sum of partial products of `2`-adic units whose valuation is `5M/2 − 6`; its digit string from
`3M/2 − 6` on, `1111110011111111000000…`, is the object to derive next, as the escape digit of the deepest sections is where the
achievable column patterns and this string part ways. Q1–Q2 are still running. The prize is not proved.

### 3.2.68 The closing proof, backtracked: what is proved, what is measured, what is missing, and the one technique that does not exist yet `[D]`

**Target.** `(K1)`: every record of every pair-free `G ⊂ μ_N` is nonzero (the structured half of Conjecture A; B stays a conjecture).

**Reduction by defects (proved).** Every pair-free `G` is a complete section `G_0^(flipped)` minus a defect set `D`; the record is the
flip-set expansion `a_r(F) = Σ_(S⊂F) (−2)^|S| Ψ_r(⊇S)` over the canonical `d`-defect base, exact, and (§3.2.65) for two defects the
closed form `a_r(F) = 2K − 2 Σ_(a∈F) ρ_F(a) V_a` with cotangent-product weights. Closed cases: `d = 0` (full-base theorem), `d = 1`
(one line, every prime), `d = 2` with `u^(r+1) ≠ v^(r+1)` (unique minimum, every sign vector, exact valuation), `d = 2` with `v_2(r+1) ≤ 2`
(pair identity, depth exactly `M`). **Open: `d = 2` with `v_2(r+1) ≥ 3`, i.e. pairs inside a coset of `μ_(2^ν)`; and `d ≥ 3`.** The
analysis since §3.2.47 treats the wall pair `u/v = ±i`; the other open pairs (`u/v` of order `8, 16, …`) need the same calculus with
`D = {1, ω}`, not yet done.

**Backtrack from `(K1)` at two defects, middle record, wall pair.** Depth `= M + v_π(D(F))`, `D(F) = K − Σ_(a∈F) ρ_F(a) V_a`.
(A) *Canonical law* `[M]`: `v_π(K) = 3M/2 − 6` for `N ≥ 128`, i.e. `v_2(Σ_(j ≤ M/2) (−1)^j Π_(l<j) cot(πl/N)) = 5M/2 − 6` (§3.2.67);
measured to `N = 1024`. In the `T`-expansion `2K = −i Σ_T 2^|T| q_T [max T]_i` only `|T| = 1, 2` lie below the target (`|T| = 3` sits at
`≥ 3M − 6`), so the law is a two-layer cancellation identity between `Σ_l [l]_i q_l` and `Σ_(l<l′) [l′]_i q_l q_(l′)`, `q_l = ζ^l/(1 − ζ^l)`.
Not proved; tractable.
(B) *Window laws* `[P]`: the columns `V_x ≡ Φ(x)`, the quadratic coefficients by class (§3.2.48, §3.2.64), the odd-multiplicity law for the
weights (§3.2.66), the floor theorem (§3.2.53). Proved.
(C) *Plateau* `[P mod A]`: every conjugation-symmetric flip set has depth exactly `D_can` (§3.2.61, §3.2.64). Proved modulo (A).
(D) *Escape* `[missing]`: `sup_F v_π(D(F)) < ∞` with an explicit bound. Sub-steps:
  (D1) pair-sum regime, linear mod `2`: rank `M/8 + 1` per rung, one new equation per `4·2^j` digits `[M]`; provable from `t^x/[x]_(t²)`
  and its Frobenius twists (Lucas submasks), not yet written out;
  (D2) the carry's digit string against that span `[M]`: at `N = 128` the pair-sum regime alone reaches the top `160`; needs the law of
  `K`'s digits (task CS) and (D1);
  (D3) the quadratic regime above `5M/2 − 3` `[missing]`: the Boolean quadratic `2K − 2⟨τ, V⟩ + 4 τ^T Ψ τ`, `Ψ` the divided differences of
  `V`, reaches `≥ 406 = 5M/2 + 86` at `N = 256` and its top is not a pair-sum object. **No technique exists in this note to bound the
  maximal `2`-adic valuation of an explicit Boolean quadratic over the cube**; every method tried (symmetrisation, mirror, rank of the
  linear layer, Parseval, norms) is either closed or stops at the quadratic layer.
  (D4) cubic cut-off `v_π(L_3) ≥ 3M + 60 > top` `[M]`; provable by the class valuations of five-defect canonical records in the window.
(E) *Other open pairs and `d ≥ 3`* `[missing]`: the same architecture one level up; the recursion in defects (§3.2.62) says the
`τ`-dependent depth at `d` defects is governed by the canonical records at `d + 1, d + 2` defects, so (A)–(D) recur at every level.

**What the missing technique must do.** Given an explicit element `K` and explicit vectors `V_a`, `Ψ(a,b)` of `Z[ζ]` (words in the
Cayley units `u_l` with the relations of §3.2.67), bound `max_(τ ∈ {0,1}^g) v_π(2K − 2⟨τ,V⟩ + 4 τ^T Ψ τ)` by a function of `N`. The linear
part is understood (digit matrices, ranks, Frobenius twists); the quadratic part is where the deepest sections live from `N = 256` on.
Candidate directions not yet tried: (i) linearise the quadratic layer in the pair variables `τ_a τ_b` and bound the rank of the joint
digit matrix of all `Ψ(a,b)` in the window, which gives an upper bound on the number of digits any `τ` can match before the system's
dimension is exhausted, a bound of the type `top ≤ 5M/2 + c·(dimension of the quadratic span)`; (ii) exploit that `Ψ` is the divided
difference of `V`, so the quadratic form is `−Σ_(a<b) (ζ^a + ζ^b) τ_a τ_b V[a,b]` up to a multiple of the linear layer, a Hankel-type form
in the column function, whose rank over `Z[ζ]/π^d` may be controlled by the degree of the polynomial `g` with `V_a = ζ^a g(ζ^a)`
(`deg g = r − 1`): a Boolean quadratic built from a polynomial of degree `r − 1` on `M − 2` nodes cannot match an arbitrary element to
more digits than its rank allows; (iii) the `2`-adic limit of §3.2.52 for fixed `r`, where all three objects are `N`-free series and
`d*(r)` is a question about `F_2[[s]]`.

**Honest status.** The structured half is not closed. What is closed: the reduction to `D(F) ≠ 0`, every statement about the linear
layer, the plateau, the floor, all cases with `v_2(r+1) ≤ 2` at two defects, and the identification of the exact object whose
nonvanishing is the conjecture. What is measured and credible: the canonical law, the rank laws, the cubic cut-off. What is missing is
(D3) and its analogues one defect-level up. The prize is not proved.

### 3.2.69 CS measured: the carry formulas hold exactly, the partial alternating cotangent sums climb a ruler in `v_2(J)`, the two-layer cancellation is confirmed, and the column formula of §3.2.67 is corrected `[T]` + `[X]` + `[P]`

**Correction `[X]`.** The column formula stated in §3.2.67 carried two spurious factors. Correct (CS4, exact for every `a` at `N = 64,
128`): `V_a = ζ^a Σ_(n=0)^(r−1) (−1)^n h_n(i, ζ^a) R_(r−n)`, from `e_(r−1)(A_0 ∖ x) = Σ_n (−x)^n e_(r−1−n)(A_0)` and `e_k(ζ·arc_(M−1)) =
R_(k+1)` (the shift `ζ` cancels the `ζ^(−k)` of the arc). Likewise `e_k(A_0) = Σ_n (−i)^n R_(k−n+1)`.

**Task CS (scratch `cs_canon/`, exact in `Z[ζ_N]`) `[T]`.** CS1: `e_k(arc_(M−1)) = ζ^(−k) R_(k+1)`, `e_k(A_0) = Σ_j (−i)^(k+1−j) R_j` and
`2K = Σ_(j ≤ M/2) i^j R_j = −i Σ_(j ≤ M/2) (−1)^j C_j` hold for every `k` at `N = 32, 64, 128` (and `2K` recomputed directly through `N = 256`).
CS2: `v_π(S(N)) = 24, 64, 154, 314, 634, 1274` at `N = 32, …, 1024`, the canonical depths. CS3, **the carry ladder**: with
`S_J := Σ_(j ≤ J) (−1)^j C_j`, `v_π(S_J)` depends only on `t = v_2(J)`:
`t = 0: 0;  t = 1: M/2;  t = 2: M;  3 ≤ t ≤ m − 2: M + 2^(t+1) − 6;  J = M/2: 5M/2 − 6`,
the last `M/2` above the ruler's continuation. `T`-expansion: the `|T| = 1` and `|T| = 2` parts each have valuation `D_can − 2` and cancel to
`D_can` (`152 | 152 → 154`, `312 | 312 → 314`); `|T| ≥ 3` enters `M/2` above the depth. Digits: the strings of `2K` stabilise as `N` doubles
(common prefix `M/2 − 2` digits of the smaller `N` from `N = 256` on); for `N ≥ 512` every run in the first `160` digits has even length, so
the expansion is effectively in `π²`; the halved run lengths at `N = 1024` are built from blocks `1, 3, 4, 7` with no period in `160` digits.

**Reading `[P]` + `[D]`.** Truncating the `T`-expansion at `J` gives, exactly,
`S_J = −[J]_i R_J + Σ_(∅≠T⊂[1,J)) 2^|T| q_T [max T]_i`,
and `[J]_i ∈ {1, 1+i, 0}` with valuation `0, M/2, ∞` for `J` odd, `≡ 2`, `≡ 0 (mod 4)`: this is the `t = 0, 1` part of the ladder, the
unit term `−[J]_i R_J` dominating. For `4 | J` the ladder is the valuation of the truncated `T`-sum, a ruler `M + 2^(t+1) − 6` in the
`2`-adic valuation of the cut-off, the same shape as the column valuations `2^(v_2 x)(2^ν − 2)` and the Kummer carries: the canonical
law is the statement that the full sum `J = M/2` gains an extra `M/2` over the ruler, which must come from a symmetry of the complete
range `[1, M/2)` absent from every proper initial segment. So the `τ`-free target (A) of §3.2.68 is now two statements: the ruler for
`4 | J < M/2` (a structural law of the truncated `T`-sums, presumably provable from `v_π(q_l) = −2^(v_2 l)` and the `[·]_i` weights by the
same tie-and-cancel argument as the odd-multiplicity law) and the extra `M/2` at the full sum. The prize is not proved.

### 3.2.70 D3 attempted: the Hankel structure of the quadratic layer, the Pell structure of the Cayley sequence, the class-weighted convolution form, and the two channels below depth `2M − 1` `[P]` + `[D]`

**Exact product form `[P]`.** `E_(A_F) = E_(A_0) · Θ′_F` with `E_(A_0) = (1 + Σ_(k≥1) c_k^((0)) X^k)/((1+X)(1+iX))`, `c_k^((0)) = 2R_k/(1 − ζ^k)`,
and `Θ′_F(X) = Π_(b∈F)(1 − ζ^b X)/(1 + ζ^b X) = exp(−2P_F(X))`, `P_F(X) := Σ_(n odd) p_n(F) X^n/n`, `p_n(F) = Σ_(a∈F) ζ^(an)`. Since
`1/((1+X)(1+iX)) = Σ_m κ_m X^m` with `κ_m = 1, −(1+i), i, 0` for `m ≡ 0, 1, 2, 3 (mod 4)`,
`a_r(F) = Ξ(W)`, `Ξ(W) := Λ_3(W) + i Λ_1(W) − (1+i) Λ_2(W)`, `W := c^((0)) * c(F)`,
where `Λ_c(W) = Σ_(j ≡ c (4), j ≤ r) W_j`, `c(F)` is the Cayley sequence `c_m(F) = [X^m] exp(−2P_F)` and `*` is convolution: **the record is
the class-weighted sum of the convolution of the canonical section's records with the flip set's Cayley coefficients**; `F = ∅`
gives §3.2.49's carry formula. The Cayley sequence is Pell-structured: `Θ′_F(X) Θ′_F(−X) = 1`, so with `Θ′_F = E(X²) + X O(X²)`,
`E² − Y O² = 1`, `E = cosh(2P_F)`, `XO = −sinh(2P_F)`: the even Cayley coefficients are determined by the odd ones,
`c_(2j) = Σ_(k≥1) (−1)^(k−1) (C(2k,k)/(2k−1)) [Y^(j−k)] (O/2)^(2k)` (`2`-adic weights `s_2(k)`), and `c_(2i+1)/2 = −p_(2i+1)/(2i+1) + …`.
All odd power sums are Galois conjugates of `p_1(F)`, so `a_r(F)` is a universal polynomial in the Galois orbit of `Σ_(a∈F) ζ^a`.

**Hankel structure of the quadratic layer `[P]`.** `Ψ(a,b) = ζ^(a+b) Σ_(m≥0) (−1)^m a^((0))_(r−2−m) h_m(ζ^a, ζ^b)`, so
`4 Σ_(a<b∈F) Ψ(a,b) = 2 Σ_(i′,j′ ≥ 1) (−1)^(i′+j′) a^((0))_(r−i′−j′) p_(i′)(F) p_(j′)(F) − 2 Σ_m (−1)^m (m+1) a^((0))_(r−2−m) p_(m+2)(F)`:
the genuinely quadratic part is `2 p^T 𝓗̃ p` with the **Hankel matrix `𝓗̃_(i′j′) = (−1)^(i′+j′) a^((0))_(r−i′−j′)` of the canonical wall
records**. Its `2`-adic structure: entries with `i′ + j′` odd are units `≡ [r − i′ − j′ + 1]_i ∈ {1, i} (mod π^(M/2))`, a symbol of period
`4` in `i′ + j′`, so **`𝓗̃ ≡ (rank ≤ 4) (mod π^(M/2))`**; entries with `i′ + j′ ≡ 2 (4)` are `(1+i)(1 + O(π^(M/2−1)))`, adding rank `≤ 2`
at valuation `M/2`; entries with `i′ + j′ ≡ 0 (4)` are the canonical records of index `≡ 3 (4)`, whose depths are the canonical ladder
(`D(B, j) = M + 2^(v_2(j+1)+1) − 6` for `3 ≤ v_2(j+1) ≤ m − 2`, `5M/2 − 6` at the middle, consistent with `42, 74, 90` and the carry ladder of
§3.2.69 `[D]`), a "ruler" symbol whose rank grows with precision, reaching order `M/2` by precision `2M`. In the Vandermonde picture
the column function is `V_a = ζ^a g(ζ^a)` with `deg g = r − 1`, so `(V[a,b])_(a,b) = W H W^T` with `H` the Hankel matrix of the coefficients
of `ζ g(ζ)`: the degree bound caps the rank at `r + 1` over the field, and the `2`-adic refinement is the structure above.

**The two channels below `2M − 1` `[P]`.** Since `c_k^((0)) − [k+1]_i` (even `k`) and `c_k^((0))` (`k ≡ 1 (4)`) have valuations `≥ M − 1`
and `M/2`, while `c_m(F) ∈ 2Z[ζ]`, expanding `Ξ(c^((0)) * c(F))` gives, modulo `π^(2M−1)`,
`a_r(F) ≡ 2K − 2 L(F) + (1+i) Σ_(j odd, 2j ≤ r) u_(2j) · c_(2j)(F)`, `L(F) := Λ_3(p(F)) + i Λ_1(p(F))`,
with `u_(2j) = a^((0))_(r−2j)/(1+i) ≡ 1 (mod π^(M/2−1))`: **below depth `2M − 1` the flip set enters the record through exactly two
channels, the complex linear form `L(F)` in the odd power sums of classes `1, 3 (mod 4)`, and the even Cayley coefficients of class
`2 (mod 4)`, which are the Pell expressions in the odd ones.** To leading order the quadratic channel is `2(1+i)(Q_1² + Q_3²)` with
`Q_c := Σ_(n ≡ c (4)) p_n/n`, so the record's digits below `2M − 1` are `2K` against `−2L + 2(1+i)(Q_1² + Q_3²) + …`.

**Assessment `[D]`.** The Hankel degree bound confines the quadratic layer to rank `≤ 6` only up to precision `M/2`, after which the
ruler entries of the canonical records enter and the rank grows to order `M/2` by precision `2M`; the depths at issue (`160 > 2M − 1`
at `N = 128`, `406 > 3M` at `N = 256`) lie beyond the two-channel regime, where the products of the canonical Gaussian corrections with
the flip Cayley series and the ruler part of `𝓗̃` all act. So neither tool bounds the top by itself. What they do give is the exact
object to bound: `Ξ(c^((0)) * c(F))`, a fixed linear functional of the convolution of two explicit sequences, the first canonical with
the ruler valuations, the second the Cayley sequence of the flip set with its Pell structure and `2`-adic weights `s_2`. A bound would
follow from a rank statement for the convolution operator `c(F) ↦ Ξ(c^((0)) * c(F))` on the set of Cayley sequences modulo `π^d`,
i.e. from the `2`-adic rank of the Hankel-type matrix of the canonical records at precision `d` (known in pieces: `4, +2, ruler`)
against the dimension of the Cayley sequences modulo `π^d`. Not done. The prize is not proved.

### 3.2.71 HK measured: the canonical ladder is exact, the two-channel formula holds with the classes swapped, and the truncated Hankel matrix is unimodular, which closes the Hankel-rank route as stated `[T]` + `[X]` + `[P]` + `[D]`

**HK1, the canonical ladder `[T]`.** For the canonical wall set, `v_π(a_j^((0)))` depends only on `t = v_2(j+1)`, with `v_π(a_j) =
v_π(a_(M−2−j))`: `0, M/2, M, M + 2^(t+1) − 6` for `t = 0, 1, 2, 3 ≤ t ≤ m − 2`, and `5M/2 − 6` at the middle `t = m − 1`; exact at
`N = 128, 256, 512` (`0, 32, 64, 74, 90 | 154`; `0, 64, 128, 138, 154, 186 | 314`; `0, 128, 256, 266, 282, 314, 378 | 634`), the only deviation
being the middle at `N = 64` (`2M`). So the canonical depth at index `j` is `M + v_π(K_j)` with `v_π(K_j) = 2^(t+1) − 6`, which exceeds
the odd-column valuation `2^t − 2` by `2^t − 4`: the room between the floor and the carry on the first rung is `2^t − 4` digits, e.g. `4`
at `t = 3` (`38 → 42` at `(64, 7)`). Together with §3.2.69 this is now one `τ`-free law, the ruler of the canonical records, with the
middle `M/2` above the ruler.

**HK2, correction `[X]`.** The Hankel matrix `𝓗̃_(i′j′) = (−1)^(i′+j′) a^((0))_(r−i′−j′)` with `i′ + j′ ≤ r` carries `a_0 = 1` on the
anti-diagonal `i′ + j′ = r` and zeros below it: it is **unimodular** (Smith form all units, rank `r` at every precision), so the bound
"rank `≤ 4` modulo `π^(M/2)`" of §3.2.70 is false for it; that bound applies to the untruncated periodic-symbol matrix, which the agent
also measured: the record Hankel `((−1)^(i+j) a_(i+j))_(0 ≤ i,j < M/2)` has invariant factors `0, 0, M/2, …, M/2`, rank `2` for `d ≤ M/2` and
full beyond (no plateau at `6`). Since the quadratic layer in power-sum coordinates is `2 p^T 𝓗̃ p` with the truncated, unimodular
matrix, **the Hankel degree bound gives no `2`-adic rank reduction of the quadratic form**; whatever structure bounds the depth must
come from the power-sum vectors `p(F)` of actual flip sets, not from the coefficient matrix.

**HK3, the two-channel formula `[T]` + `[P]`.** Modulo `π^(2M−1)`, `a_r(F) = 2K − 2L(F) + (1+i) Σ_(j odd, 2j ≤ r) u_(2j) c_(2j)(F)` holds on
`1000` random flip sets at `N = 64` and `128` (minimum excess `7` and `15` digits) and on the `55` exact `406`-sections and the mirror at
`N = 256`, **with `L(F) = Λ_1(p(F)) + i Λ_3(p(F))`** (the classes of §3.2.70 were conjugated `[X]`), i.e. `L(F) = Σ_(a∈F) λ(a)`,
`λ(a) = Σ_(n ≡ 1 (4)) ζ^(an) + i Σ_(n ≡ 3 (4)) ζ^(an) = ζ^a [M/8]_(ζ^(4a)) (1 + i ζ^(2a))`, `v_π(λ(a)) = M/2 − 2` for odd `a`, `λ ≡ V_a`
modulo the deep part. On random sections the quadratic channel never reaches the depth: **`v_π(a_r(F)) = M + v_π(L(F))`** in every
one of `2000` cases, the quadratic channel first entering at `2M − 4` on the shallowest class; on the deep sections at `N = 256`,
`v_π(2K) = v_π(2L) = 314`, `v_π(2K − 2L) = 316–320`, the quadratic channel sits at `380/388`, and the climb to `384` and `406` is carried by
terms outside the formula, as it must be beyond `2M − 1 = 255`.

**Reading `[D]`.** Below `2M − 1` the problem is the linear system `Σ_(a∈F) λ(a) ≡ K` in the explicit column function `λ`, the
layer-2 system of §3.2.48–50 in power-sum coordinates, and for a typical flip set the depth is simply `M + v_π(L(F))`: the record of a
random flipped wall set is governed by one linear form in the flips. The deep sections are those with `v_π(L(F)) ≥ v_π(K)` and the
right digits thereafter, and above `2M − 1` the Gaussian corrections of the canonical section multiply the Cayley series of the flips.
The D3 question is therefore about the vectors `p(F)` (equivalently the Cayley sequences) of flip sets, in a unimodular quadratic form,
and the Hankel route is closed. The prize is not proved.

### 3.2.72 End of session 2026-10-24: intuitions for the closing proof and the route to it `[D]`

**What the problem is, after this session.** For two defects at `p = 2` (the first open rung of the structured half) the record of a
flipped wall set is, exactly, `a_r(F) = 2K − 2 Σ_(a∈F) ρ_F(a) V_a` (§3.2.65): a sign-free carry `K` against the sign-free column function
`V` weighted by the cotangent products `ρ_F(a) = Π_(b∈F∖a) i cot(π(b−a)/N)` of the flip set. Every ingredient is a word in the Cayley
units `u_l = i cot(πl/N)` with `v_π(u_l − 1) = M − 2^(v_2 l)` (§3.2.67), and `(K1)` at this rung says the carry is never reproduced.
Depth is `M + v_π(K − Σ ρ_F(a) V_a)`.

**Intuition 1: the depth is a digit budget read along the dyadic tree.** The achievable agreement with the carry is bought with
`F_2`-conditions on the flips, organised by the `2`-adic spheres around the two gaps: the odd exponents first (floor `M + 2^ν − 2`,
one new condition every `4` digits), then the next sphere (Frobenius twist, every `8`), and so on. There are `M − 2` bits, the
conditions have geometric spacing, and the carry's digit string is incompressible relative to this structure (blocks `1, 3, 4, 7` in
`π²`, no period, stabilising as `N` doubles). The depth law `(M/2)(log₂ M − 1)` is the fixed point of the fold recursion
`D(N) = M/2 + 2D(M)` on the one-sided (pair-sum) slice (§3.2.60), where it is exact through `N = 256`; the true top exceeds it from
`N = 256` on by using the fine flips and the quadratic layer (§3.2.56, §3.2.62). So the closing proof is a budget argument whose
only hard part is to show the carry's digits leave the span of the achievable patterns at a computable depth.

**Intuition 2: the sign-free laws are Kummer carries of the Cayley units.** The canonical ladder `v_π(a_j^((0))) = M + 2^(v_2(j+1)+1) − 6`
(§3.2.71), the carry ladder of the truncated alternating cotangent sums (§3.2.69), the column valuations `2^(v_2 x)(2^ν − 2)` (§3.2.48)
and the odd-multiplicity law of the weights (§3.2.66) are all the same mechanism: products of units congruent to `1` modulo
`π^(M − 2^(v_2 l))`, summed in dyadic blocks, cancel to a ruler. The constants (`−6`, `5M/2 − 6`, the extra `M/2` at the full range) are
the signature of the defect pair `{1, i}` through the coset completion of `μ_4`. These laws are provable by block-pairing induction and
are the right first targets, because the plateau theorem (§3.2.61) and the floors (§3.2.53) hang on them.

**Intuition 3: the quadratic layer is not a new object.** It is the divided difference of the column function with cosine and
sine weights (§3.2.63); its coefficient matrix is unimodular (§3.2.71), so no rank bound on coefficients helps; what is small is the set of
power-sum vectors `p(F)` of the deep flip sets, which are forced into rigid class patterns (all odd pair sums equal, half-mirror even
rungs, §3.2.59, §3.2.62). The bound must be a rank count on those vectors, not on the matrix. Below `2M − 1` the record has two channels
only, the linear form `L(F) = Σ_(a∈F) λ(a)` and the even Cayley coefficients of class `2 (mod 4)`, and for a random flip set the depth is
`M + v_π(L(F))` outright (§3.2.71).

**Intuition 4: why `2` and why this domain.** The fold is the Frobenius at the one ramified prime (§3.2.57); the smooth domain makes the
tower of folds a tower of Frobenii; a split prime sees only the odd part of the norm `Res(T^M + 1, Q_r)`, whose `2`-part is the depth
(§3.2.58). The structured half lives entirely at `2`; the collisions at the prize prime are the other factor of the same integer.

**The route (what gets us there), in order.**
1. Prove the canonical ladder and the carry ladder (`τ`-free) by block-pairing induction on the Cayley units; this proves the plateau
   theorem outright and fixes `v_π(K)` at every index.
2. Prove the pair-sum rank law (one new equation per `4·2^j` digits, rank `M/8 + 1` per rung) from the window series `t^x/[x]_(t²)` and
   its Frobenius twists by Lucas submask combinatorics; this proves the linear ladder and the tops for `N ≤ 64`.
3. Prove the odd-symmetric recursion lemma: on the one-sided slice the term `ρ_(M/4) e_mid(A_0)` dominates (§3.2.60); by induction on
   the conductor this gives the pair-sum top `(M/2)(log₂ M − 1)` as a theorem.
4. Use the exact top from QT (Q1–Q2, still running: `N = 256`, `512`) to learn the growth of the excess over the pair-sum top. If it is
   `O(M)`, bound the quadratic layer by a rank count on the rigid class patterns of the deep sections; if it grows faster, the
   recursion must be rerun with the fine flips included, i.e. the recursion in defects (§3.2.62) with four-defect canonical records as
   the new carries.
5. Extend from the wall pair to the other open pairs (`D = {1, ω}`, `ω` of order `2^j`, coset completion of `μ_(2^j)`) and from two
   defects to `d ≥ 3`, where the `τ`-dependent depth at `d` is governed by the sign-free records at `d + 1, d + 2`; every tool of this
   session is uniform in `d`.
6. Only then the other primes (`(G*)` at odd `p`, where the carry is shallower than the columns and the depth is `τ`-free, §3.2.51) and
   the conditional theorem's assembly; B stays a conjecture.

**Do not repeat.** Symmetrisation and the mirror as extremal configuration (§3.2.59); Hankel rank bounds on the coefficient matrix
(§3.2.71); positivity, norms, Parseval; bounded-layer arguments (depth is unbounded in `N`); reading the tops from chain refinements as
exact (they are lower bounds). The prize is not proved.

### 3.2.73 New technique: the one-unit calculus and the energy identity. The whole record sequence of a wall section is generated by one unit `γ_F`; the Pell relations hold on the whole multiplicity lattice; the Boolean constraint is reciprocity alone; at the middle index Pell and reciprocity combine into `|e_r|² = 2 Σ_(a<r) (−1)^a |e_a|²` `[P]` + `[D]`

**Setting.** Wall section `G = {s_j ζ^j : j ∈ B}`, `B = Z/M ∖ {0, M/2}`, `N = 2M ≥ 16`, flip set `F = {j : s_j = −1}`, `r = M/2 − 1`,
`P_G(X) = Π_(j∈B) (1 + s_j ζ^j X) = Σ_k e_k X^k`, `e_k = e_k(G)`. The two defects are `1` and `i = ζ^(M/2)`.

**(I1) One unit generates everything `[P]`.** The first power sum `g_1 := p_1(G) = Σ_(j∈B) s_j ζ^j` satisfies `v_π(g_1) = M/2` for
*every* sign vector: `g_1 = (u_1 − i) − 2 p_1(F)` with `u_1 − i = (1−i)(1 + iζ)/(1 − ζ)` and `v_π(1 + iζ) = v_π(1 − ζ^(3M/2+1)) = 1 =
v_π(1 − ζ)`, while `v_π(2 p_1(F)) ≥ M`. Hence
`g_1 = (1 − i) γ_F`, `γ_F := γ_0 − (1 + i) p_1(F)`, `γ_0 := (1 + iζ)/(1 − ζ) ∈ Z[ζ]^×`, `p_1(F) = Σ_(a∈F) ζ^a`,
and for odd `m`, since `σ_m(1 − i) = 1 − i^m = (1−i) i^([m ≡ 3 (4)])`,
`p_m(G) = σ_m(g_1) = (1 − i) i^([m≡3(4)]) σ_m(γ_F)`.
The even power sums are sign-free: `p_m(G) = Σ_(h ∈ μ_M∖{±1}) h^(m/2) = −2` for `m ≡ 0 (4)`, `0` for `m ≡ 2 (4)` (`m < N`). So the whole
record sequence is a sequence of universal polynomials in the odd Galois conjugates of the single unit `γ_F`, and the sign vector enters
only through `p_1(F)`, the Boolean sum of the flipped points, shifted by `(1 + i)` (valuation `M/2`: the fine layer spacing).

**(I2) Newton in the one-unit form `[P]`.** For every `k < N`,
`k e_k = Σ_(m odd ≤ k) σ_m(g_1) e_(k−m) + 2 Σ_(j ≥ 1, 4j ≤ k) e_(k−4j)`.
The first terms: `e_1 = (1−i)γ`, `e_2 = g_1²/2 = −i γ²` (a unit, as every even record must be), `e_3 = i(1−i)(σ_3(γ) − γ³)/3`,
`e_4 = (3 − γ⁴ + 4 γ σ_3(γ))/6` (`γ = γ_F`). Two consequences: from `v_π(e_3) = M` (the `ν = 2` theorem, §3.2.52) **`v_π(σ_3(γ_F) − γ_F³) =
M/2` for every flip set**, i.e. `σ_3` acts as cubing on these units exactly modulo `(1 − i)`; from `e_4` a unit, `v_π(γ_F⁴ − 1) ≥ M + 1`
(indeed `γ_0⁴ − 1 = 4ζ[(1+i) − 3ζ + (1−i)ζ²]/(1−ζ)⁴` has valuation `2M − 4`, and `γ_F⁴ ≡ γ_0⁴ (mod 4)`). At an odd index `k = 2^ν − 1` the
correction indices `k − 4j` all have `v_2(k − 4j + 1) = 2 + v_2(j) < ν`: **the Newton step at the top of a rung involves only the twisted
partial trace `Σ_(m odd ≤ k) σ_m(g_1) e_(k−m)` of the one unit, weighted by the even records (units), plus twice the odd records of the
lower rungs.** In particular, below depth `2M` the depth of the middle record is `v_π` of that twisted partial trace.

**(I3) The Pell relations `[P]`.** `P_G(X) P_G(−X) = Π_(h∈μ_M∖{±1}) (1 − hX²) = (1 − X^N)/(1 − X⁴) = Σ_(k < M/2) X^(4k)`, so for
`n ≤ M − 2`: `Σ_(a+b=2n) (−1)^b e_a e_b = [n even]`, i.e.
`e_(2k)² = 1 − 2 Σ_(a<2k) (−1)^a e_a e_(4k−a)`, `e_(2k+1)² = 2 Σ_(a≤2k) (−1)^a e_a e_(4k+2−a)`.
(The first shows again that every even record is a unit and every odd one has `v_π ≥ M/2`.)

**(I4) Reciprocity and the energy identity `[P]`.** `P_G` is a polynomial of degree `M − 2` with `e_(M−2) = Π(G) = (−1)^(|F|) ζ^(M(M−2)/2) =
(−1)^(|F|+1)`, hence `e_(M−2−a) = (−1)^(|F|+1) · conj(e_a)` for all `a`. At the centre `a = r = M − 2 − r`: **`e_r` is real when `|F|` is
odd and purely imaginary when `|F|` is even**, uniformly over the Galois orbit (`|F_k| ≡ |F| (mod 2)` because `Π(G^k) = Π(G)^k`), so
`e_r²` is totally non-negative or totally non-positive. Inserting reciprocity into the Pell relation at `2n = M − 2 ≡ 2 (mod 4)`:
`e_r² = 2 (−1)^(|F|+1) Σ_(a=0)^(r−1) (−1)^a |e_a|²`, equivalently
**`|e_r(G)|² = 2 W(G)`, `W(G) := Σ_(a=0)^(r−1) (−1)^a |e_a(G)|²`, equivalently `Σ_(a=0)^(M−2) (−1)^a |e_a(G)|² = 0`.**
`W ∈ Z[θ]`, `θ = ζ + ζ^(−1)`, is totally non-negative, `depth(e_r) = M/2 + v_(π⁺)(W)` (`π⁺ = 2 − θ`), and
**`(K1)` at the wall-middle index is exactly `W(G) ≠ 0`: the energy of the even lower records strictly exceeds the energy of the odd lower
records.** Every index in `W` is below `r = 2^ν − 1`, i.e. on a lower rung (`v_2(a+1) < ν`). For a complete section `A` of `μ_N` the same
computation gives `e_(M/2)(A)² = ±2i Σ_(a<M/2) (−1)^a |e_a(A)|²`, so `e_(M/2)(A) ∈ (1 ± i)·R` and, by the full-base theorem, the
alternating energy of a complete section is a unit.

**(I5) What is Boolean and what is not `[P]` + `[D]`.** For an arbitrary multiplicity vector `n ∈ Z^B` put `P_n(X) := Π_(j∈B)
(1 + ζ^j X)^(1−n_j) (1 − ζ^j X)^(n_j)` (a rational function; `n ∈ {0,1}^B` are the sections) and `e_k(n) := [X^k] P_n`. Then
`P_n(X) P_n(−X) = Φ(X²)` **for every `n`**, `e_k(n)` is a polynomial in `n` of degree `≤ k`, and (I1)–(I3) and Newton hold verbatim with
`s_j = 1 − 2n_j`. Reciprocity fails off the cube (`P_n` has a pole). So **every identity that follows from the Pell relations alone is a
statement about the multiplicity lattice, and the one Boolean input is reciprocity; at the middle index the two combine into the energy
identity (I4).** Consequently a closing proof must either use the energy identity (or an equivalent use of reciprocity) or prove the
stronger statement that `e_r(n) ≠ 0` on the whole lattice — which is decidable by experiment at small `N` (task EG below) and would show
whether the Boolean structure is essential.

**The technique, stated.** *Energy descent on the rungs.* Prove `W(G) ≠ 0` by induction on the rung `ν` (`r = 2^ν − 1`): the records
entering `W` lie on lower rungs and, through the wall recursion (R3, §3.2.53) `e_a(G) = Σ_j ζ^(a−j) e_j(G_e) e_(a−j)(A″)` with `G_e ∈ 𝒲(M)`
and `A″ ∈ 𝒞(M)`, `W(G)` is a Hermitian quadratic form in the record vector of the level-`M` wall section `G_e` with coefficients from the
complete section `A″` (sign-independent valuations, §3.2.32). The induction hypothesis is the statement about the full record vector of
wall sections one level down; the step is the non-degeneracy of that Hermitian form on the record vectors the hypothesis allows. In the
one-unit coordinates the same step reads: the Hermitian polynomial `W = W(γ_F, conj γ_F, σ_m γ_F, …)` has no zero on the shifted Boolean
cube `γ_0 − (1 + i)·{p_1(F)}`. Compared with the Boolean quadratic of §3.2.68 (D3), the object is real, of half the dimension, totally
non-negative, built from lower-rung data only, and its vanishing locus is the only place where the Boolean constraint acts.

**Task EG (sent to the experiment session).** (1) Verify (I1)–(I4) and the `γ`-formulas for `e_1..e_4` on all sections at `N = 16, 32` and
samples at `64, 128`; check `v_π(σ_3 γ_F − γ_F³) = M/2` and `v_π(γ_F conj γ_F − 1)`, `v_π(σ_m γ_F − γ_F^m)` for other odd `m`. (2) The
lattice test: at `N = 16, 32`, search `n ∈ {−1, 0, 1, 2}^B` (and `{0, 2}^B`, `{0,1,2}^B`) for zeros of `e_r(n)` and record the depth
distribution on the lattice against the cube. (3) Compute `W(G)`, its `π⁺`-valuation and the valuations of `W_0 = Σ_(a even<r) |e_a|²`,
`W_1 = Σ_(a odd<r) |e_a|²` on the deepest sections at `64, 128` (and the `406`-sections at `256`), and the rank over `F_2` of the digit
matrix of the vectors `(|e_a(G)|² mod 2^j)_a` as `F` varies. The prize is not proved.

### 3.2.74 QT Q1–Q2 measured: the exact tops are `64, 160, 406, 880` at `N = 64..512`, the top hulls are affine pieces of constant depth, no digit is ever genuinely cubic, the last block starts at `3M` and climbs in steps of `4`; the fixed-point law `D(N) = M/2 + 2D(M)` is retracted beyond `N = 256` `[T]` + `[X]` + `[D]`

**Method (experiment session, scratch `qt_top/`, `REPORT_QT.txt`) `[T]`.** An exact digit-by-digit solver on the full record `a_r`, nothing
truncated: on an affine piece `τ = s_0 ⊕ uG` the `π`-digits of `a_r/2^j mod 2` are `F_2`-polynomials of degree `≤ j` (block 1, `v < 2M`,
affine; block 2 quadratic; block 3 cubic), built by Möbius interpolation from exact evaluations and validated on random points; a
depth-first search splits pieces by affine equations, reduces quadratic digits by Dickson's normal form, and branches on a variable for
cubic ones. Each run partitions the whole cube into affine pieces of known depth, the counts summing to `2^g`.

**Exact tops `[T]`.**
| `N` | `M` | `d_max` | `D_can` | `(M/2)(log₂M − 1)` | top set |
|---|---|---|---|---|---|
| 64 | 32 | 64 | 64 | 64 | all of `S_2` (dim 24); levels `46..62` halving at each step |
| 128 | 64 | 160 | 154 | 160 | one affine space of dim 40 (= HR's top hull); levels `130..156`, then `160`; every restricted equation affine |
| 256 | 128 | 406 | 314 | 384 | `2^65` points, 8 affine pieces of dim 62; 5 pieces (`2^70`) survive to `≥ 384`, one of dim 69 entirely at `384` (contains PS's mirror); the others step `388, 392, 396, 404, 406`; nothing reaches `407` |
| 512 | 256 | 880 | 634 | 896 | `2^116` points, 88 pieces of dims `109–111`; 37 pieces survive to `≥ 768`; all depth `≥ 788` in one affine survivor of dim 141; levels `768 → 880` in steps of `4`, `816` absent |

First genuinely quadratic digit: `332` (`N = 256`), `652` overall and `780` within block 3 (`N = 512`). **No digit is ever genuinely cubic.**
`v_π(L_3) ≥ 3M` holds identically; on sampled top points `v(L_3) = 444–470` (`256`) and `896–932` (`512`), so the truncation to
`L_0 + L_1 + L_2` gives the same tops with margins `38` and `16`. At `N = 64, 128` the tops are below `3M`, so `v(L_0 + L_1 + L_2)` is the
top exactly. All `4518` known `406`-points lie inside the 8 pieces, odd pair sums are equal on each piece, and the top is closed under
rotation by `i`, under `−1` and under the Galois maps. `D_can = 5M/2 − 6` holds for `N ≥ 128` and fails at `N = 64` (`64`, not `74`).
(V1)–(V2) re-checked exactly in `Q(ζ)` with rational arithmetic; floating point is useless from `N = 128`.

**Retraction `[X]`.** §3.2.56/§3.2.60 read the pair-sum maximum `(M/2)(log₂M − 1)` as the fixed point of `D(N) = M/2 + 2D(M)` and the
corpus law. It is exact at `N = 64, 128, 256` (`64, 160, 384`) and **fails at `N = 512`: the exact global maximum is `880 < 896`**, so
nothing at `N = 512` attains the recursion's value. The excesses over `D_can` are `0, 6, 92, 246`; over `(M/2)(log₂M − 1)` they are
`0, 0, +22, −16`; in units of `M` the tops are `2, 2.5, 3.17, 3.44`. No law of the form `D_can + c`, `D_can + aM + b` or the fixed point
fits all four values. What is stable: the leading order `(M/2) log₂ M`, i.e. `m` rungs of `M/2` digits (§3.2.53), with an `O(M)` term of
either sign.

**Reading for the closing proof `[D]`.** (1) Through `N = 512` the depth structure is a flag of affine subspaces: every digit that
decides the depth is affine on the current piece or a quadratic form that Dickson's normal form resolves into affine pieces, and the
cubic layer never decides. This is the shape the budget argument needs: each split costs one dimension, a free digit (identically `0` on
the piece) costs nothing, a digit identically `1` on the piece ends it, and the top pieces are exactly the places where the first
non-free digit is identically `1`. (2) The last block starts at `3M` at both `N = 256` and `512` (`384`, `768`) and climbs in steps of `4`,
the spacing of the odd rung's Frobenius twists: the final climb is a chain of affine conditions on the odd flips, `5.5` steps at `256`
and `28` at `512`. (3) In the one-unit calculus of §3.2.73 the affine digits are the digits of the twisted partial trace `Σ_(m odd ≤ r)
σ_m(g_1) e_(r−m)(G)` with the even records frozen at their sign-free residues, the quadratic digits come from the sign parts of the even
records (themselves linear in `p_1(F)` to first order), and the absence of cubic digits is `v(L_3) ≥ 3M` above the top. (4) **The closing
statement in these coordinates:** on every affine piece the chain of affine digit functionals `⟨w_d, τ⟩ = c_d` must end in an
inconsistency, i.e. once the rows `w_d` lie in the span of the earlier rows (after at most `dim` new rows), the carry digits `c_d` must
violate the induced relation within a bounded number of further digits. The rows are the digits of the columns and of the Galois
conjugates of the one unit; the constants are the digits of the carry `K`. The energy form `W` of §3.2.73 is the same object one level
down, built from lower-rung records. The prize is not proved.

### 3.2.75 EG measured: every identity of §3.2.73 is exact; `depth = M/2 + v_(π⁺)(W)` on every section; the conjugates of the one unit obey `σ_m(γ_F) ≡ γ_F^m` to an `F`-independent order; on deep sections the even and odd energies share the valuation `2·v(e_(M/4−1))`; the lattice test is automatic below `2M` and must be rerun at `N = 64, 128` `[T]` + `[P]` + `[D]`

**Coverage (experiment session, scratch `eg_energy/`, `REPORT_EG.txt`) `[T]`.** All sections at `N = 16, 32`; `2000` random plus the `30`
depth-`64` sections at `N = 64`; `2000` random plus `165` deep ones (`132–160`) at `N = 128`; the `55` depth-`406` sections and the mirror
at `N = 256`. Exact arithmetic in `Z[ζ]` throughout. No identity failed.

**Upgraded to `[P]` by the exact checks (the proofs are in §3.2.73).** (I1) `v_π(g_1) = M/2`, `γ_F = γ_0 − (1+i)p_1(F)` a unit; (I2) Newton for
`k ≤ M − 2` and the formulas for `e_1..e_4`; (I3) Pell for `n ≤ M − 2`; (I4) reciprocity, the reality law, and the **energy identity
`|e_r|² = 2W`, with `v_π(W) = 2·depth − M` on every section, i.e. `depth = M/2 + v_(π⁺)(W)`.** The Pell product holds factor by factor
on the multiplicity lattice; reciprocity fails at every off-cube point tested.

**Three laws of the one unit, `F`-independent `[T]`, with the reductions `[P]`.**
(a) `v_π(γ_F⁴ − 1) = 2M − 4` for every `F` (not only `F = ∅`): proved, since `γ_F⁴ ≡ γ_0⁴ (mod 4)` and `v(γ_0⁴ − 1) = 2M − 4` (§3.2.73).
(b) `v_π(γ_F · conj γ_F − 1) = M/2`: `|γ_F|² ≡ 1` exactly modulo `(1 − i)`.
(c) `v_π(σ_m(γ_F) − γ_F^m) = M/2` for `m ≡ 3 (mod 4)` and `= M/2 + 2^(v_2(m−1)) − 2` for `m ≡ 1 (mod 4)` (`N = 128`: `34, 38, 46, 62` at
`m = 5, 9, 17, 33`). Reduction: writing `γ_F = γ_0 − (1+i)p_1(F)`, the `F`-dependent parts of `σ_m(γ_F)` and `γ_F^m` agree to first order
modulo `π^(M/2 + 2^t)` (`t = v_2(m−1)`) because `ζ^(a(m−1)) ≡ 1 ≡ m γ_0^(m−1) (mod π^(2^t))` by (a), and the second-order parts are
`≡ 0 (mod 2)`; so (c) is equivalent to the same congruence for the single canonical unit `γ_0 = (1 + iζ)/(1 − ζ)`, a finite identity in
`Q(ζ)` not yet written out. **The one unit is Frobenius-like: its odd conjugates are its odd powers to the ramification order**, which is
the reason the twisted partial trace of §3.2.73 (I2) has the digit structure of a single element's powers rather than of `M/4` independent
elements.

**The energies on deep sections `[T]`.** `v_(π⁺)(W) = 48, 128, 342` at the tops `64, 160, 406` (`N = 64, 128, 256`), `320` at the mirror
(`384`). On shallow sections `v(W) = v(W_0) < v(W_1)` (`W_0 = Σ_(a even<r)|e_a|²`, `W_1 = Σ_(a odd<r)|e_a|²`); **on deep sections `W_0` and
`W_1` share the valuation `84, 180, 372 = 2·v_π(e_(M/4−1)(G))`, twice the depth of the record at the top index of the previous rung, and
cancel against each other down to `2·depth − M`.** The `π⁺`-digits of `W` on deep sections vanish at the odd positions for about `30`
digits (all `40` printed digits at `406`); the mirror's `W` is `1` followed by `39` zeros. Digit-matrix ranks of the even energies over the
sections (basis `{1, ζ^k + ζ^(−k)}`): constant modulo `2` (no constraint), exactly `M/4 − 1` affine conditions from the second digit (`7`,
`15`), then `43`, `157` from the third (`N = 64, 128`; sample lower bounds).

**The lattice test, and why it must be rerun `[T]` + `[P]`.** At `N = 16` (all of `{−2..3}^6`) the depth is `8` everywhere; at `N = 32` (all
of `{−1,0,1,2}^14`, cross-checked exactly) there is no zero, the depth takes the values `22, 24` on every class with maximum `24 =` the cube
maximum, and the depth appears to be a function of `n mod 2`. **This is a theorem below `2M`, hence automatic at these sizes:** for
`n ≡ n′ (mod 2)`, `P_n/P_(n′) = Π_a c_a^(n_a − n′_a)` with `c_a = 1 − 2q_a`, so `e_r(n) ≡ e_r(n′) (mod 4) = (mod π^(2M))`, and the tops at
`N = 16, 32` are `8 < 16` and `24 < 32`. So the lattice says nothing new until the top reaches `2M`: `N = 64` (top `64 = 2M` exactly) and
`N = 128` (top `160 > 2M = 128`, the quadratic layer active in `128..160`). **Task EG2:** at `N = 64` and `128`, for sections `τ*` on the
top pieces, compute the depth at lattice points `n ≡ τ* (mod 2)` (`n = τ* + 2δ`, `δ` sparse and dense in `{−1,0,1}^B`, and coordinates
replaced by `−1, 2, 3`), and at random `n ∈ {−1,0,1,2}^B`: whether the lattice depth exceeds the cube top, whether any point reaches a
zero modulo `2^64`, and whether the depth is a function of `n mod 4`. Also tabulate `v(W_0) − 2v(e_(M/4−1))` on random and deep sections
to test the recursive energy law above. The prize is not proved.

### 3.2.76 EG2 measured: at `N = 64, 128` no lattice point is deeper than the cube top and none is a zero; the only off-cube effect is a drop of `2` by one parity on the odd exponents, which is the diagonal column; the even energy is a unit multiple of the previous rung's top energy exactly on sections of depth `≥ 2M − 4` `[T]` + `[P]` + `[D]`

**Lattice around the tops (experiment session, scratch `eg2_lattice/`, `REPORT_EG2.txt`) `[T]`.** Points `n = τ + 2δ`, `e_r(n)` computed as
`P_τ` times the Cayley factors, modulo `2^64` (exact modulo `π^(64M)`), cross-checked with exact arithmetic on the section depths and on
random lattice points. `N = 128`: `30` sections of depth `160` on the dim-`40` hull and `30` controls (`132–156`); `230,640` sparse points
(`δ` on one or two coordinates) and `30,000` dense points per group. **No zero; the maximal lattice depth is `160`; every control keeps its
depth; on the top sections `depth(τ + 2δ) = 160` when an even number of odd exponents `a` have `δ_a` odd and `158` otherwise**, the same
rule on all `30` sections, all single and pair moves (`drop(a,b) = drop(a) ⊕ drop(b)`) and `9000` dense points. `N = 64`: the `30`
depth-`64` sections and `30` controls, `174,000` points including coordinates in `{−1..3}`: every point keeps exactly its section's depth,
maximum `64`, no zero. At both sizes the depth agreed on every pair of points with equal `n mod 4`.

**What is automatic and what is content `[P]` + `[D]`.** `c_a^4 = (1 − 2q_a)^4 ≡ 1 (mod 8)` as a power series, so `e_r(n) ≡ e_r(n′)
(mod π^(3M))` whenever `n ≡ n′ (mod 4)`; the tops `64 < 96` and `160 < 192` lie below `3M`, so "depth is a function of `n mod 4`" is a
theorem at these sizes, as "function of `n mod 2`" was at `N ≤ 32` (§3.2.75). The content is in the second Mahler layer: off the cube the
expansion `P_(G_0) Π_a c_a^(n_a)` acquires the diagonal terms `4·C(n_a, 2)·Ψ_(aa)`, `Ψ_(aa) := [X^r] P_(G_0) q_a² = ζ^(2a) [X^(r−2)]
P_(G_0∖a)/(1 + ζ^a X)`, the record of the canonical set with the point `a` removed twice, which the cube never sees (`C(n_a, 2) = 0` for
`n_a ∈ {0, 1}`). The drop rule says exactly that on the top piece the digit `158` is `0` on the cube and that `Σ_(a∈S) Ψ_(aa)` has valuation
`158 − 2M = 30 = 2^ν − 2` with leading digit `1` for every odd-size set `S` of odd exponents: **the diagonal columns have the same window
law as the columns `V_a` (§3.2.48), `v_π(Ψ_(aa)) = 2^ν − 2` on odd `a`, leading digit `1`.** So through `N = 128` the lattice adds nothing
to the cube's depth; the Boolean question of §3.2.73 (I5) is still open only above `3M`, i.e. from `N = 256` (top `406 ∈ [3M, 4M)`), where
the third layer with its diagonal terms `8·C(n_a, 3)·Ψ_(aaa)` and `8·C(n_a,2) n_b Ψ_(aab)` acts; task EG3 below.

**Recursive energy law `[T]`.** With `t = M/4 − 1` (the top index of the previous rung) and `W_0, W_1` as in §3.2.75: on sections of depth
`≤ 2M − 10`, `v(W_0) < v(W_1) < 2v(e_t)` (e.g. offsets `−16, −2` at depth `46`); at depth `2M − 6`: `v(W_0) = 2v(e_t) + 2`, `v(W_1) = 2v(e_t)`;
**at depth `≥ 2M − 4`: `v(W_0) = v(W_1) = 2v(e_t)` and `W_0 ≡ u·|e_t|²` to leading order**, the gain of `v(W_0 − u|e_t|²)` over `2v(e_t)`
being `4–12` (`N = 64`), `4–32` (`128`) and `50` on the `406`-sections; below gain `M/2` the four units `u = ±1, ±i` are indistinguishable,
and where the gain reaches `M/2` the choice `u = ±i` fits (`52` against `32`, `116` against `64` at the mirror). (A real `W_0/|e_t|²
≡ ±i (mod π^(M/2+k))` is consistent, since `i ≡ 1 (mod π^(M/2))` and `2i ≡ 0 (mod π^M)`.) Reading: **above `2M − 4` the even lower
records carry, to leading order, exactly the energy of the previous rung's top record, and the depth is made by the cancellation of
`W_0 − W_1` beyond that common level** — the energy identity one rung down, entering through `W_1 ∋ |e_t|²`. The counts (`294/2030`,
`178/2165` at depth `≥ 2M − 6`) also measure the mass above the second layer boundary.

**Task EG3.** `N = 256`: lattice points `n = τ + 2δ` around the `55` depth-`406` sections and `30` controls at `384–404`, sparse (`1–2`
coordinates) and `5000` dense per section, plus coordinates in `{−1..3}`: maximal lattice depth against `406`, zeros modulo `2^64`, and
the rule (if any) for the drop or gain in terms of `δ mod 2` and `δ mod 4`. This is the first test of the Boolean constraint above `3M`.
The prize is not proved.

### 3.2.77 EG3 measured and derived: above `3M` no lattice point exceeds the cube top (`406`, `880`) and none is a zero; the off-cube depth obeys one closed rule, `min(depth(τ), 5M/2 − 4 + v(T_1), 3M − 8 + v(T_2))` with `T_c` the real traces of the moved points; the rule is the window law of the doubled defect, sign-free and section-independent, so the lattice is the cube plus universal perturbations and the Boolean constraint is not the obstruction `[T]` + `[P]` + `[D]`

**Measured (experiment session, scratch `eg3_lattice/`, `REPORT_EG3.txt`) `[T]`.** `N = 256`: the `55` depth-`406` sections and `30` controls
(`384`–`404`, mirror included); all `252` single moves and `20,000` pair moves per section, `1000` dense and `1000` `{−1..3}` points per
section with same-`n mod 4` twins; `30` further sections at `314–380` with sparse moves. `N = 512`: `10` sections at `880`, `10` controls
at `768–876`. Exact cross-checks in `Z[ζ]` agree. **No zero modulo `2^64` anywhere; the maximal lattice depth is `406` at `256` and `880`
at `512`.** With `S = {a : δ_a odd}`, `θ_a = ζ^a + ζ^(−a)`, `T_1 = Σ_(a∈S, a odd) θ_a`, `T_2 = Σ_(a∈S, a≡2(4)) θ_a`:
`depth(τ + 2δ) = min(depth(τ), 5M/2 − 4 + v_π(T_1), 3M − 8 + v_π(T_2))`,
exact on all `1,113,860` sparse moves and `110,000` dense points of the top sections at `256`, and on all `25,080` sparse moves and `1000`
dense points at `512`. Single moves: `a` odd gives `5M/2 − 2`, `a ≡ 2 (4)` gives `3M − 4`, `4 | a` no change; two odd moves give `5M/2 − 2 +
2^m`, `m = max(v_2(b−a), v_2(b+a))`, an antipodal pair being neutral; depth is a function of `δ mod 2` on every twin tested. Controls at
`388` and `396` are lifted by pair moves to `392, 396, 404, 406` and never higher; at `512` only a `780`-control is lifted, to `784`.

**Derivation of the rule `[P]`.** A move `n_a = τ_a + 2δ_a` with `δ_a` odd multiplies `P_τ` by `c_a^(±2)` or `c_a^(±2)·c_a^(…)`, and since
`c_a ≡ 1 (mod 2)`, `c_a^(±2) − 1 ≡ c_a² − 1 = −4q_a + 4q_a² (mod 8)`. So modulo `8 = π^(3M)`,
`e_r(τ + 2δ) − e_r(τ) ≡ 4 Σ_(a∈S) [X^r] P_τ · q_a(q_a − 1) = −4 Σ_(a∈S) ζ^a [X^(r−1)] P_τ/(1 + ζ^a X)²`,
and `P_τ/(1 + ζ^a X)²` is the complete section `A = G ∪ {1, i}` divided by `(1+X)(1+iX)(1+ζ^aX)²` (times `(1 − ζ^aX)` when `a ∈ F`, which
only adds a term of valuation `≥ M − 4`). By the defect-completion lemma (§3.2.48: `e_k(A)` has `v ≥ M/2` for `k > 0`) the coefficient is
`≡ ± h_(r−1)(1, i, ζ^a, ζ^a) (mod π^(M/2))`, and with `h_k(1,i) = [k+1]_i`, `1/(1 − ζ^aX)² = Σ (k+1) ζ^(ak) X^k`, `k + 1 ≡ [k even] (mod 2)`,
`r ≡ 3 (mod 4)`:
`h_(r−1)(1, i, ζ^a, ζ^a) ≡ (i + ζ^(2a)) [n]_(ζ^(4a)) (mod 2)`, `n = (r+1)/4`,
against the column `V_a ≡ ζ^a(1 + ζ^a)(i + ζ^a)[n]_(ζ^(4a))`. For odd `a`: `v(i + ζ^(2a)) = v(1 − ζ^(2a + M/2 + M)) = 2`, `v([n]_(ζ^(4a))) =
v(1 − i^a) − 4 = M/2 − 4`, so **the doubled-defect column has valuation `M/2 − 2 = 2^ν − 2` and the single odd move has depth exactly `2M +
M/2 − 2 = 5M/2 − 2` for every section** (`318`, `638`). For `a ≡ 2 (4)` the same computation gives `v(i + ζ^(2a)) = 4` and the `2 (mod 4)`
window one rung down, `3M − 4`. For sums, `ζ^a(i + ζ^(2a))[n]_(ζ^(4a)) = (1−i) i^([a≡3(4)]) ζ^a (1 + ζ^(2a−M/2))/(1 − ζ^(4a))` and
`(1 + ζ^(2a−M/2))/(1 + ζ^(2a)) ≡ 1 (mod π^(M/2−2))` uniformly in `a`, so modulo `π^(5M/2 − 4 + M/2 − 2)`
`e_r(τ + 2δ) − e_r(τ) ≡ −4(1 − i) Σ_(a∈S, a odd) i^([a≡3(4)]) ζ^a/(1 − ζ^(2a)) = −4(1−i) Σ_(a∈S, odd) i^([a≡3(4)]) q_(2a)`,
a **sign-free, section-independent** element. Its valuation for pairs is `v(q_(2a) ± q_(2b)) = 2^(v_2(b−a)) + 2^(v_2(b+a)) − 4`, the same
as `v(θ_a + θ_b) − 4` (checked for `(1,3), (1,5), (1,7)` by hand), which is the measured pair law; the two linear forms agree in valuation
on all sparse moves and on dense moves of small valuation, which is the tested range. So the rule holds with `T_1` read either way; which
form is exact at large `v(T_1)` is open and immaterial.

**What this settles `[D]`.** (1) **The lattice is the cube plus universal perturbations.** Off the cube the record changes by elements that
do not depend on the section to leading order (the doubled-defect columns, with the ruler `5M/2 − 2, 3M − 4, 7M/2 − 8, …` over the
rungs), so `depth(n) = min(depth(n mod 2), universal)` except when the universal term hits the section's depth exactly and the digits
cancel, which is how the `388`-controls are lifted and is the only way a lattice point can beat its cube point. (2) Hence the Boolean
constraint of §3.2.73 (I5) is **not** what prevents zeros: the Pell torsor on `Z_2^B` has the cube's depth structure, and the reciprocity-
free statement `e_r(n) ≠ 0` on `Z_2^B` is equivalent in difficulty to `(K1)` on the cube (neither easier nor harder in any test). The
energy identity remains the sharpest exact tool because it is the only identity that ties the middle record to lower-rung data, not
because reciprocity is the obstruction. (3) **The tree formulation on `Z_2^B`.** Since `c_a^(2^j) ≡ 1 (mod 2^(j+1))`, `e_r(n) mod 2^(j+1)`
is a function of `n mod 2^j`; a zero in `Z_2^B` is an infinite nested chain of classes `C_j ⊂ (Z/2^j)^B` on which `e_r ≡ 0 (mod 2^(j+1))`,
and `(K1)` on the lattice is the finiteness of this tree. Its branching off the cube is governed by the valuations of the real Boolean
sums `Σ_(a∈S) θ_a = Σ_(a ∈ S ∪ −S) ζ^a`, i.e. by Lucas: `v = min{d : #{a ∈ S ∪ −S : d ⊂ a bitwise} odd}`; the branching inside the cube is
the column calculus. (4) The deciding digit at the top (`406`, `880`) is never touched by a move: no sparse `T_1, T_2` reaches the top's
valuation, and no dense point tested did. The prize is not proved.

### 3.2.78 The smooth-domain form of the problem (sections as real trigonometric polynomials with `Q(θ)Q(θ+π) = −sin(Mθ)/sin(2θ)`, the record as a mean, the energy identity as `χ = 0` of a Poincaré-duality sequence, the fold-norm on the moduli of kernels), and the energy form written in the level-`M` record vector: `W = x^† E x` with the diagonal killed by the lower energy identity and the bands by the lower Pell autocorrelations `[P]` + `[D]`

**A. The smooth domain.** Put `X = e^(iθ)` and `Q_G(θ) := e^(−irθ) P_G(e^(iθ)) = Σ_a e_a e^(i(a−r)θ)`. Reciprocity `e_(M−2−a) = (−1)^(|F|+1) conj e_a`
says exactly that **`Q_G` is a real trigonometric polynomial of degree `r` when `|F|` is odd and `i` times one when `|F|` is even**, and
the middle record is its mean: `e_r(G) = (1/2π) ∫_0^(2π) Q_G(θ) dθ = ∫ Q_G ∧ *1 / 2π` (the Hodge star of the circle, `*1 = dθ`). The Pell
relation `P_G(X)P_G(−X) = (1 − X^N)/(1 − X⁴)` becomes, with `Y^(−r)Φ(Y) = Σ_(j odd ≤ r)(Y^j + Y^(−j))` and `e^(−irπ) = −1`,
**`Q_G(θ) · Q_G(θ + π) = − Σ_(j odd ≤ r) 2cos(2jθ) = − sin(Mθ)/sin(2θ)`,**
a fixed real kernel whose zeros are exactly `μ_N ∖ μ_4`. So the `2^(M−2)` sections are *all* the real (or imaginary) trigonometric
polynomials of degree `r` whose product with their own half-turn is this kernel (the roots of `Q·ι*Q` are the kernel's zeros, one from
each antipodal pair goes to `Q`), and `(K1)` at the wall-middle index says **none of them has zero mean**. The half-turn `ι: θ ↦ θ + π` is
the deck transformation of the fold `z ↦ z²` (the smooth double cover `S¹ → S¹`), `Q·ι*Q` is the norm along the cover, and two
solutions differ by a norm-one function `u = w/ι*w` (Hilbert 90 for the `Z/2`-cover): `c_a(X) = (1 − ζ^aX)/(1 + ζ^aX) = w/ι*w` with
`w = 1 − ζ^aX`. The energy identity is the statement **`⟨Q_G, ι*Q_G⟩_(L²(S¹)) = ∫ Q_G · conj(Q_G(θ+π)) dθ = 0`: every section is
`L²`-orthogonal to its own half-turn**, because the kernel has no constant term (`M − 2 ≡ 2 (mod 4)`); in coefficients this is
`Σ_a (−1)^a |e_a|² = 0`. Reading it as topology: with `b_a := |e_a(G)|²` the sequence satisfies Poincaré duality `b_a = b_(M−2−a)` (reciprocity),
its Euler characteristic `Σ(−1)^a b_a` vanishes (Pell at the centre), the "dimension" `M − 2 ≡ 2 (mod 4)` makes the middle degree odd, the
middle class is self-dual (`e_r` real, `|F|` odd) or anti-self-dual (`e_r` imaginary, `|F|` even), and `(K1)` is **"the middle Betti number
is positive"**, `b_r = 2Σ_(a<r)(−1)^a b_a > 0`. Field-independent form: `e_r(G) = Res_(X=0) P_G(X) dX/X^(r+1)` is the de Rham class of the
form `ω_G = P_G dX/X^(r+1)` in `H¹_dR(G_m) = C·dX/X`, so `(K1)` says `ω_G` is never exact on the punctured line; the fold is `[2]: G_m → G_m`,
`P_G · ι*P_G = [2]*Φ` is the norm along `[2]`, and all of this makes sense over every field.

**Answers to the three questions.** (1) *Does the smooth domain give a smooth manifold?* Yes: the circle `S¹ ⊃ μ_N`, with the fold tower as
the tower of smooth double covers `S¹ → S¹`; the sections are literally sections of the cover `z ↦ z²` over the finite base set
`μ_M ∖ {±1}`. (2) *The prime domain?* `μ_N ⊂ F_p^×` is a finite set, not a manifold; its manifold is the `p`-adic one: by Teichmüller
`μ_N ⊂ Z_p^×` (for `p ≡ 1 (mod N)`), a one-dimensional `p`-adic Lie group on which `z ↦ z²` is analytic, and the record is the same
algebraic residue; the prize collisions are `v_p(e_r(G)) ≥ 1`, the `2`-adic depth is `v_π`, the archimedean size is `|e_r|`, and the
product formula ties the three. (3) *Is a moduli manifold a thing?* The moduli of sections of a fixed kernel is finite (`2^(M−2)` points,
reduced), so zero-dimensional. The moduli that is a manifold is the **space of kernels** `Ψ` (polynomials of degree `M − 2` with `Ψ(0) = 1`,
i.e. `C^(M−2)`), with the fold map `P ↦ P(X)P(−X) = Ψ(X²)` a finite map of degree `2^(M−2)` from the moduli of sections `C^(M−2)` onto it
(roots `g ↦ g²`). The locus `H_r = {e_r = 0}` is a hyperplane upstairs; its image downstairs is the hypersurface `{R_r(Ψ) = 0}` cut out by the
**fold-norm `R_r(Ψ) := Π_(P : P·ι*P = Ψ) e_r(P)`**, a polynomial in the coefficients of `Ψ`; and `(K1)_N` is the single statement
`R_r(Φ_N) ≠ 0` for the cyclotomic kernel `Φ_N(Y) = Σ_(k<M/2) Y^(2k)`. Equivalently: among the `2^(M−2)` Pell representations `Φ_N = E² − Y·O²`,
none has `O` with vanishing middle coefficient. `R_r(Φ_N) = Π_G e_r(G) ∈ Z` is the product of all the records, with `v_2 = Σ_G depth(G)`.
Over the base of the fold the problem is a statement about one algebraic point of a moduli space avoiding one hypersurface; nothing here is
proved, but it fixes what "moduli" means in this problem: kernels, not sections. (The Hodge star proper, on the circle, is only the pairing
of functions with densities; the duality that carries content is reciprocity, which is Poincaré duality for the coefficient sequence.)

**B. The energy form in the level-`M` record vector `[P]`.** Write `G = G_e ⊔ ζA″` (wall recursion, §3.2.53), `x_j := e_j(G_e)` (`0 ≤ j ≤ M/2 − 2`,
the level-`M` wall section), `y_k := e_k(A″)` (`0 ≤ k ≤ M/2`, the level-`M` complete section), `ỹ_k := ζ^k y_k`. Then `e_a(G) = Σ_j x_j ỹ_(a−j)`
and `W(G) = Σ_(a<r)(−1)^a |e_a(G)|² = x^† H x` with `H_(jj′) = Σ_(a<r) (−1)^a ỹ_(a−j) conj(ỹ_(a−j′))`. For a complete section of `μ_M`,
`P_(A″)(X)P_(conj A″)(−1/X) = Π(A″)^(−1)(X^(−M/2) − X^(M/2))`, so **every alternating autocorrelation `Σ_l (−1)^l y_(l+d) conj(y_l)`, `|d| < M/2`,
vanishes**; hence the untruncated sum over all `a` is zero and `H` is minus the tail `a ≥ r`. Using reciprocity `y_(M/2−m) = Π(A″) conj(y_m)`,
`Π(A″) = ±i`, the tail becomes a sum over the *lowest* records of `A″`:
`H_(jj′) = −(−1)^j ζ^(j′−j) Σ_(m = max(0, j−j′))^(j+1) (−1)^m conj(y_m) y_(m + j′ − j)`.
Its `m = 0` diagonal part is `−(−1)^j`, and `Σ_j (−1)^j |x_j|² = 0` is the energy identity of the level-`M` wall section `G_e` (valid for
`N ≥ 16`). Therefore
**`W(G) = x^† E x`, `E_(jj′) := H_(jj′) + (−1)^j δ_(jj′)`,** a Hermitian form whose entries are products of two low records of the
complete section `A″`, `v_π(y_d) = M − 2^(v_2 d + 1)` (sign-independent, §3.2.32), arranged in bands `d = j′ − j` with the Hankel ruler
(the band `d = M/4` is the shallowest, valuation `M/2`). Expanding in `(d, m)`:
`W = −2 Re Σ_(d ≥ 0) ζ^d Σ_(m ≥ 0) (−1)^m conj(y_m) y_(m+d) · [ c_d(G_e) − Σ_(j < m−1) (−1)^j conj(x_j) x_(j+d) ]` (diagonal counted once),
where `c_d(G_e) := Σ_j (−1)^j conj(x_j) x_(j+d)` is the alternating autocorrelation of the level-`M` wall section, which by its own Pell
relation `P_(G_e)(X)P_(conj G_e)(−1/X) = Π(G_e) X^(−(M/2−2)) Φ_M(X²)` equals **`Π(G_e) = ±1` for `d ≡ 2 (mod 4)` and `0` otherwise**. So:
(i) the `m = 0` stratum of `W` is sign-free up to the parity `Π(G_e)`: `−2 Re Π(G_e) Σ_(d ≡ 2 (4)) ζ^d y_d`, a class sum of the complete section
(valuation `≥ M` is forced by the floor); (ii) **the sign-dependence of `W` enters only through the truncation tails
`Σ_(j<m−1)(−1)^j conj(x_j) x_(j+d)`, i.e. through the lowest wall records `x_0, …, x_(m−2)` first, weighted by `conj(y_m) y_(m+d)` of
valuation `≥ M`**; the stratum `m` sees the level-`M` wall section only through its first `m − 1` records. This is the energy descent in
explicit form: an induction on the index of the lower wall section, with the complete section's records as the known weights.
What remains is the non-degeneracy: that the strata cannot cancel to arbitrary order, i.e. that the tails `(x_0, …, x_(m−2))` of a level-`M`
wall section, which are themselves governed by one unit (§3.2.73), cannot be tuned against the fixed weights indefinitely. Task EW (below)
measures the strata. The prize is not proved.

**Task EW.** At `N = 64, 128`: for random and deep sections compute the strata `W^((m))`, the `m`-th term of the `(d, m)`-expansion summed
over `d`, their valuations, and the valuation of the partial sums `Σ_(m ≤ m_0) W^((m))` against `v(W) = 2·depth − M`; check `W = x^†Ex`
exactly; check the class-sum identity `v(Σ_(d≡2(4)) ζ^d y_d) ≥ M` for complete sections of `μ_M`; and report at which `m_0` the partial sums
reach the true `v(W)` as a function of the depth.

### 3.2.79 The one unit is a cyclotomic unit, and its Frobenius law is an identity: `σ_m(γ_0) − γ_0 = ζ(1+i)(ζ^(m−1) − 1)/((1 − ζ^m)(1 − ζ))` for `m ≡ 1 (mod 4)`, `conj(γ_0) = iγ_0`; for a flipped section the conjugation defect is the real trace sum of the flip set, zero exactly on mirror-symmetric sets; Newton in class-sum form `[P]` + `[D]`

**The canonical unit `[P]`.** `1 + iζ = 1 − ζ^(3M/2 + 1)`, so `γ_0 = (1 + iζ)/(1 − ζ) = (1 − ζ^a)/(1 − ζ)` with `a = 3M/2 + 1`: **a cyclotomic unit**,
`γ_0 = Σ_(j<a) ζ^j`. Conjugation: `conj(γ_0) = (1 − ζ^(−a))/(1 − ζ^(−1)) = ζ^(1−a) γ_0 = ζ^(−3M/2) γ_0 = i γ_0`. Galois: for odd `m`,
`σ_m(γ_0) − γ_0 = [(1 − ζ^(am))(1 − ζ) − (1 − ζ^a)(1 − ζ^m)] / ((1 − ζ^m)(1 − ζ))`, numerator
`ζ(ζ^(m−1) − 1) + ζ^a(1 − ζ^(a(m−1))) + ζ^(a+m)(ζ^((a−1)(m−1)) − 1)`. Since `(a − 1)(m − 1) = (3M/2)(m − 1)` and `ζ^M = −1`:
`ζ^((a−1)(m−1)) = (−1)^(3(m−1)/2) = +1` when `m ≡ 1 (mod 4)` and `−1` when `m ≡ 3 (mod 4)`. For `m ≡ 1 (mod 4)` the numerator collapses to
`(ζ^(m−1) − 1)(ζ − ζ^a) = ζ(1 + i)(ζ^(m−1) − 1)`, hence
**`σ_m(γ_0) − γ_0 = ζ (1 + i) (ζ^(m−1) − 1) / ((1 − ζ^m)(1 − ζ))`, `v_π = M/2 + 2^(v_2(m−1)) − 2`,**
which is EG's measured law (`34, 38, 46, 62` at `N = 128` for `m = 5, 9, 17, 33`), now exact and in closed form. For `m ≡ 3 (mod 4)` apply
`σ_(−1)`: `σ_m(γ_0) − iγ_0 = σ_(−1)(σ_(−m)(γ_0) − γ_0)`, valuation `M/2 + 2^(v_2(m+1)) − 2`. So **the odd conjugates of the canonical unit
are `γ_0` (class `1 mod 4`) and `iγ_0` (class `3 mod 4`) to the ramification order shifted by `M/2 − 2`**; the previously stated comparison
with `γ_0^m` is the same statement, because `γ_0⁴ ≡ 1 (mod π^(2M−4))` makes `γ_0^m ≡ γ_0^(m mod 4)`.

**The flipped unit `[P]`.** `γ_F = γ_0 − (1 + i) p_1(F)`. For `m ≡ 1 (mod 4)`, `σ_m(1+i) = 1+i`, so `σ_m(γ_F) − γ_F = (σ_mγ_0 − γ_0) − (1+i)(p_m(F) −
p_1(F))` with `v((1+i)Σ_(a∈F) ζ^a(ζ^(a(m−1)) − 1)) ≥ M/2 + 2^(v_2(m−1))`: the law holds for every flip set with the same valuation, as
measured. For conjugation, `conj(1+i) = 1 − i` and `conj(p_1(F)) = p_(−1)(F)`, so
**`conj(γ_F) − i γ_F = −(1 − i) Σ_(a∈F) (ζ^a + ζ^(−a)) = −(1 − i) T(F)`,** `T(F) := Σ_(a∈F) θ_a`,
the real trace sum of the flip set (the same linear form that governs the lattice rule of §3.2.77). Since `ζ^(−a) = −ζ^(M−a)`,
`T(F) = p_1(F) − p_1(M − F)`, which vanishes **iff `F` is mirror-symmetric** (`F = −F` in `Z/M`): the conjugation defect of the one unit
is the symmetry defect of the flip set, and the plateau theorem (§3.2.61, symmetric sets at depth `D_can`) is the case `conj(γ_F) = iγ_F`
exactly. In general `v(conj γ_F − iγ_F) = M/2 + v(T(F))`, with `v(T(F))` the Lucas parity of the symmetric set `F ∪ −F` (§3.2.77).

**Newton in class-sum form `[P]`.** With `σ_m(g_1) = (1−i) i^([m≡3(4)]) σ_m(γ_0)` and the law above, for the canonical section
`σ_m(g_1) = (1 − i)(γ_0 + ρ_m)` (`m ≡ 1`), `(1 − i)(−γ_0 + iρ′_m)` (`m ≡ 3`), `ρ_m := ζ(1+i)(ζ^(m−1) − 1)/((1−ζ^m)(1−ζ))`, `ρ′_m := σ_(−1)(ρ_(−m))`,
so for every `k`
`k e_k^((0)) = (1 − i) [ γ_0 (Σ_(m≡1(4), m≤k) e_(k−m) − Σ_(m≡3(4), m≤k) e_(k−m)) + Σ_(m≡1) ρ_m e_(k−m) + i Σ_(m≡3) ρ′_m e_(k−m) ] + 2 Σ_(j≥1) e_(k−4j)`
(all records canonical). Check: `k = 1` gives `e_1 = (1−i)γ_0`; `k = 3` gives `3e_3 = (1−i)[γ_0(e_2 − 1) + iρ′_3] = i(1−i)(σ_3γ_0 − γ_0³)` as in
§3.2.73. **The canonical wall records are generated by one cyclotomic unit and the explicit ruler elements `ρ_m` (valuation `M/2 +
2^(v_2(m∓1)) − 2`), through a recursion whose `γ_0`-term is a difference of two class sums of the lower records.** The canonical ladder
`v(e_j^((0))) = M + 2^(v_2(j+1)+1) − 6` (§3.2.71, measured) is a statement about this recursion; proving it is route step 1 of §3.2.72 and
is now a finite computation in the `ρ_m` rather than a computation in `M/4` independent conjugates. For a flipped section the same
recursion holds with `γ_0 ↦ γ_F` and `ρ_m ↦ ρ_m − (1+i)(p_m(F) − p_1(F))`, i.e. the flip set enters through the differences of its odd power
sums from `p_1(F)`, which are `≡ 0 (mod π^(M/2 + 2^(v_2(m−1))))`. The prize is not proved.

### 3.2.80 The inductive step in pairing form: the middle record at level `N` is the Hermitian pairing of the level-`M` wall record vector with the shifted level-`M` complete record vector, `e_r(G) = iΠ(A″)ζ^(−1) Σ_j e_j(G_e) conj(ζ^j e_(j+1)(A″))`; on the circle `Q_G(θ) = ζ_8 Q_(G_e)(θ) Q_(A″)(θ + 2π/N)`; Newton at the middle index in Frobenius form and the class-sum law `v(Λ_2 − Λ_0) ≥ M/2 + 2` `[P]` + `[D]`

**The pairing `[P]`.** With `G = G_e ⊔ ζA″` (`G_e ∈ 𝒲(M)`, records `x_j = e_j(G_e)`, `0 ≤ j ≤ M/2 − 2`; `A″ ∈ 𝒞(M)`, records `y_k = e_k(A″)`,
`0 ≤ k ≤ M/2`): `e_r(G) = Σ_j x_j ζ^(r−j) y_(r−j)`, and level-`M` reciprocity `y_(M/2−1−j) = Π(A″) conj(y_(j+1))`, `Π(A″) = ±i`, gives
**`e_r(G) = i Π(A″) ζ^(−1) · Σ_(j=0)^(M/2−2) e_j(G_e) · conj( ζ^j e_(j+1)(A″) )`.**
The map `𝒲(M) × 𝒞(M) → 𝒲(N)`, `(G_e, A″) ↦ G_e ⊔ ζA″`, is a bijection, so **`(K1)` at the wall-middle index of level `N` is exactly: no
wall record vector of level `M` is orthogonal to any shifted, `ζ`-twisted complete record vector of level `M`.** The complete factor is
rigid (full-base theorem: `v_π(y_k) = M − 2^(v_2 k + 1)` for `0 < k < M/2`, sign-free modulo `2`); the wall factor is the object of the
induction. On the circle, with `Q_(G_e)(θ) = e^(−i r′θ) P_(G_e)(e^(iθ))` (`r′ = M/4 − 1`, real or imaginary) and `Q_(A″)(φ) = e^(−i(M/4)φ)
P_(A″)(e^(iφ))` (`∈ ζ_8^(±1)·R`), since `−r + r′ + M/4 = 0` and `e^(i(M/4)(2π/N)) = ζ_8`:
**`Q_G(θ) = ζ_8 · Q_(G_e)(θ) · Q_(A″)(θ + 2π/N)`, `e_r(G) = (ζ_8/2π) ∫_0^(2π) Q_(G_e)(θ) Q_(A″)(θ + 2π/N) dθ`:**
the record is the `L²` pairing of the lower wall polynomial with the lower complete polynomial rotated by one `N`-th of a turn (the
unfold step, half the smallest rotation of level `M`). `(K1)_N` says the two families are never orthogonal after that rotation.

**Valuation anatomy of the pairing `[P]`.** Put `u_j := ζ^(−j) conj(y_(j+1))`, `v(u_j) = M − 2^(v_2(j+1)+1)`. Even `j`: `x_j` a unit, `v(u_j) =
M − 2`: `M/4` terms at `M − 2`. Odd `j`: `v(x_j) ≥ M/2` (the level-`M` odd records in `π`-units: exactly `M/2` for `j ≡ 1 (4)`, `≥ M` for
`j ≡ 3 (4)`, the lower middle `j = r′` at `2·depth_(π′)(G_e)`), `v(u_j) = M − 4` for `j ≡ 1 (4)`, `M − 8` for `j ≡ 3 (8)`, …, `M/2` at `j = r′`.
So the even terms must cancel among themselves from `M − 2` to the floor `3M/2 − 2`, the `j ≡ 1 (4)` terms enter at `3M/2 − 4` (the floor and
its parity), `j ≡ 3 (8)` at `2M − 8`, and the lower middle record enters at `M/2 + 2·depth_(π′)(G_e) ≥ 2M − 4`: **the depth of the lower
wall section is one contribution among several, not the carrier of the depth**, which explains why `D(N) = M/2 + 2D(M)` (§3.2.60) is
exact only while the top is made on the one-sided slice and fails at `N = 512` (§3.2.74). The sign-dependence of the even block enters
through the complete factor at relative digit `2` (`y_(j+1) ≡ y^((0))_(j+1) (mod 2)` with `v(y_(j+1)) = M − 2`) and through the wall factor
at relative digit `M`; the flip layer of the complete factor is `η_(j+1) = (y_(j+1) − y^((0))_(j+1))/2 ≡ −Σ_(a∈F″) ζ_M^a e_j(A″_0 ∖ a) (mod 2)`,
one-defect complete records, units at even `j`.

**Newton at the middle index in Frobenius form `[P]`.** By §3.2.79, for every odd `m`, `σ_m(g_1) = χ(m) g_1 + ϱ_m − 2 D_m(F)` with
`χ(m) = ±1` for `m ≡ ±1 (mod 4)`, `ϱ_m := (1−i)ρ_m` (`m ≡ 1`) or `(1+i)ρ′_m` (`m ≡ 3`), sign-free of valuation `M + 2^(v_2(m∓1)) − 2`, and
`D_m(F) := p_m(F) − χ(m) p_1(F) = Σ_(a∈F) ζ^a (ζ^(a(m−1)) − χ(m))`, `v(D_m) ≥ 2^(v_2(m−1))` (`m ≡ 1`), `≥ 2` (`m ≡ 3`). Newton at `k = r` becomes
**`r e_r(G) = g_1 (Λ_2 − Λ_0) + Σ_(m odd ≤ r) ϱ_m e_(r−m)(G) − 2 Σ_(m odd ≤ r) D_m(F) e_(r−m)(G) + 2 Σ_(j≥1) e_(r−4j)(G)`,**
`Λ_c := Σ_(j ≡ c (4), j ≤ r−1) e_j(G)` the class sums of the even records (units). The last three sums have valuations `≥ M + 2`, `≥ M + 2`,
`≥ 2M`; since `v(e_r) ≥ 3M/2 − 2` and `v(g_1) = M/2`, **`v(Λ_2(G) − Λ_0(G)) ≥ M/2 + 2` for every wall section**: the two class sums of the
even records agree to `M/2 + 2` digits. Below `2M` the depth is `v(g_1(Λ_2 − Λ_0) + Σ ϱ_m e_(r−m) − 2Σ D_m(F) e_(r−m))`, in which the flip set
enters through `g_1 = (1−i)γ_F`, through the even records inside `Λ_2 − Λ_0` and `e_(r−m)`, and through the explicit differences `D_m(F)`
of its odd power sums; the sign-free skeleton is the pair `(ϱ_m)` of ruler elements and the canonical class sums.

**What the induction must prove `[D]`.** `P(M)`: for every `G_e ∈ 𝒲(M)` and every `A″ ∈ 𝒞(M)`, `Σ_j e_j(G_e) conj(ζ^j e_(j+1)(A″)) ≠ 0`. The
complete factor can be reduced by its own tree `A″ = A′_1 ⊔ ζ² A′_2` and is generated by one element `δ_(A″)` with `p_1(A″) = 2δ_(A″)`,
`δ_(A″) = 1/(1 − ζ_M) − p_1(F″)` of valuation `−1` (a simple pole, so that `v(e_k(A″)) = v(2) − 2^(v_2 k)` in `π_M`-units); the wall factor is
generated by its unit `γ_(G_e)`. The statement is a non-degeneracy between the pole element and the unit element one level down. Task EP
measures which factor carries the depth on the exact top sections of §3.2.74. The prize is not proved.

### 3.2.81 Towards P(M): the carry has `v(K) ≥ M/2 − 1` at the middle index, so the floor is attained exactly on odd flip parity and P(M) holds for half of all pairs; the running class-sum law; the depth structure is a single affine flag exactly below `5M/2 − 3`; what remains is the inconsistency lemma `[P]` + `[D]`

**Status of P(M).** `P(M)`: `Σ_j e_j(G_e) conj(ζ^j e_(j+1)(A″)) ≠ 0` for all `G_e ∈ 𝒲(M)`, `A″ ∈ 𝒞(M)` (§3.2.80), equivalent to `(K1)` at the
wall-middle index of level `N`. It is the open conjecture; the three theorems below are what is provable today.

**Theorem 1 (the carry's first digit) `[P]`, `N ≥ 32`.** `v_π(K) ≥ M/2 − 1`, where `2K = e_r(G_0)`. Proof. With `A_0` the canonical complete
section, `e_k(A_0) = 2R_k/(1 − ζ^k)` (§3.2.67, `R_k = Π_(l<k) u_l`, `u_l = (1+ζ^l)/(1−ζ^l)`), and `e_r(G_0) = Λ_3 + iΛ_1 − (1+i)Λ_2` (class sums
of `e_k(A_0)` over `0 < k ≤ r`, §3.2.70), so
`K = Σ_(k odd ≤ r) R_k/(1 − ζ^k) + (i − 1) Σ_(k ≡ 1 (4)) R_k/(1 − ζ^k) − (1 + i) Σ_(k ≡ 2 (4), k ≤ r) R_k/(1 − ζ^k)`.
(i) `v(u_l − 1) = M − 2^(v_2 l) ≥ 3M/4` for `l < M/2`, so `R_k ≡ 1 (mod π^(3M/4))` and the first sum is `≡ Σ_(k odd ≤ r) 1/(1 − ζ^k)
(mod π^(3M/4 − 1))`. The exact pair identity `1/(1−ζ^k) + 1/(1−ζ^(r+1−k)) = 1 + (1 − i)/((1−ζ^k)(1−ζ^(r+1−k)))` (`ζ^(r+1) = i`) gives
`Σ_(k odd ≤ r) 1/(1−ζ^k) = M/8 + (1 − i) Σ_(pairs) 1/((1−ζ^k)(1−ζ^(r+1−k)))`; the `M/8` pair terms each have valuation `−2` with leading
digit `1`, and `M/8` is even, so the pair sum has valuation `≥ −1` and the whole is `≡ 0 (mod π^(M/2 − 1))` (`v(M/8) ≥ M` for `N ≥ 32`).
(ii) The second sum has every term of valuation `≥ M/2 − 1`. (iii) In the third, each term `(1+i)R_k/(1−ζ^k)` has valuation exactly
`M/2 − 2` with leading digit `1` (`(1 − ζ^k)/π²` and `(1+i)/π^(M/2)` are `≡ 1 (mod π)`), and there are `M/8` of them, an even number. ∎
**Corollary (floor with equality) `[P]`, `N ≥ 32`.** For every wall section, `v_π(a_r) ≥ 3M/2 − 2`, with equality **iff** the number of
flipped odd exponents is odd (the hypothesis `v(K) > 2^ν − 2` of §3.2.53 is now proved at the middle index). In pairing terms: **`P(M)`
holds, with depth exactly `3M/2 − 2`, for every pair `(G_e, A″)` in which the complete factor `A″` has an odd number of flips relative to
the canonical complete section of `μ_M`** — half of all pairs, and all of them at the floor.

**Theorem 2 (running class-sum law) `[P]`.** For a wall section `G` and `k ≡ 3 (mod 4)` put `Δ_k := Σ_(j ≡ 2 (4), j < k) e_j(G) − Σ_(j ≡ 0 (4),
j < k) e_j(G)` (class sums of the even records below `k`). Then `v(Δ_k) ≥ M/2`, with equality iff `k ≡ 3 (mod 8)`; and `v(Δ_r) ≥ M/2 + 2`.
Proof. Newton in Frobenius form (§3.2.80) at index `k`: `k e_k = g_1 Δ_k + Σ ϱ_m e_(k−m) − 2Σ D_m(F) e_(k−m) + 2Σ e_(k−4j)`, the last three
of valuation `≥ M + 2`, `≥ M + 2`, `≥ 2M`; `v(g_1) = M/2`; `v(e_k) = M` exactly for `k ≡ 3 (mod 8)` (§3.2.52), `≥ M + 6` for `k ≡ 7 (mod 8)`
(floor, `ν ≥ 3`), `≥ 3M/2 − 2` at `k = r`. ∎ Consequences: `e_(k+3) − e_(k+1) = Δ_(k+4) − Δ_k` has valuation `≥ M/2` for every such `k`
(consecutive even records agree to `M/2` digits), and at `k = 3`, `Δ_3 = e_2 − 1 = −iγ_F² − 1`, so **`v(γ_F² − i) = M/2` exactly for every
flip set**.

**Theorem 3 (the affine range) `[P]`, modulo the class law of §3.2.64.** Let `L_d := {τ : v_π(a_r(τ)) ≥ d}`. For `M ≤ d ≤ 5M/2 − 3` the sets
`L_d` form a single flag of affine `F_2`-subspaces of the cube, each of codimension `0` or `1` in the previous one. Proof. For `d < 2M`:
`a_r/2 ≡ K − Σ_a τ_a V_a (mod 2)` is `Z`-affine in `τ`, and reduction to `Z[ζ]/2 = F_2[π]/π^M` is a ring map in which `π`-digits add without
carries, so every digit at a position in `[M, 2M)` is an affine `F_2`-function of `τ`. For `2M ≤ d < 5M/2 − 3`, expand around a base point
`s_0 ∈ L_(2M)`: `a_r(s_0 ⊕ δ) = a_r(s_0) − 2Σ_(a∈δ) V_a^((s_0)) + 4Σ_(a<b∈δ) Ψ^((s_0))(a,b) + 8(…)`, with `V_a^((s_0))` the columns of the
section `s_0` (`≡ V_a (mod 2)`) and `Ψ^((s_0))` its divided differences; `a_r(s_0 ⊕ δ)/4 (mod 2)` is affine in `δ` except for the quadratic
term `Σ_(a<b∈δ) Ψ^((s_0))(a,b)`, whose valuation is `≥ M/2 − 3` by the class law (the minimum is the mixed pairs), so every digit at a
position `< 2M + M/2 − 3` is affine in `δ`. ∎ Remarks. (a) In the `τ`-parametrisation the second block looks quadratic because
`(Σ_a τ_a V_a)/2 (mod 2)` is not `F_2`-linear; relative to a base point it is affine with the signed columns of the base point, which is why
the solver (§3.2.74) sees degree `≤ 2` in general and affine pieces in fact. (b) The rows of the flag are the digits of the canonical
columns in `[M, 2M)` and the second-layer digits of the base point's columns in `[2M, 5M/2 − 3)`. (c) Measured: the first genuinely
quadratic digit is `5M/2 + 12` at both `N = 256` (`332`) and `N = 512` (`652`), i.e. the quadratic form stays affine on the deep pieces for
exactly `15` digits past the theorem's range at both sizes; this constant is a fact about `Ψ` restricted to the deep pieces and is the
first thing a proof of the quadratic regime should explain. (d) `D_can = 5M/2 − 6` (measured) sits three digits below the end of the
affine range.

**What remains, stated as a lemma `[D]`.** *Inconsistency lemma.* There is a function `D(N)` such that on every affine piece `L` of the
flag (affine below `5M/2 − 3`, Dickson-reduced above) some digit at a position `≤ D(N)` is identically `1` on `L`. Equivalently the tree of
pieces is finite; equivalently `P(M)` for the remaining half, the pairs with even flip parity of the complete factor. In the pairing form
the piece structure is inherited from the two factors: the rows below `2M` are the digits of `u_j = ζ^(−j) conj(y_(j+1)(A″))` against the
even wall records (units), and the even-parity condition is the first row. The sign-free skeleton of the whole flag is the pair `(K, ϱ_m)`:
the carry's digits (Theorem 1 gives the first; the canonical law `3M/2 − 6` is task EL's target) and the ruler elements of §3.2.79. The
prize is not proved.

### 3.2.82 The sign-free skeleton to `π^(3M/4)`: the canonical columns and the carry in closed form beyond the window, `v(K) ≥ M/2`, and the first quarter of the flag past the floor as `N`-independent series in `F_2((s))` `[P]` + `[D]`

**Columns beyond the window `[P]`.** `V_x = ζ^x e_(r−1)(ζ^(B∖x)) = ζ^x [X^(r−1)] P_(A_0)(X)/((1+X)(1+iX)(1+ζ^xX))` with `A_0` the canonical
complete section, so `V_x = ζ^x [ h_(r−1)(1, i, ζ^x) + Σ_(n<r−1) (−1)^n h_n(1, i, ζ^x) c_(r−1−n) ]`, `c_k = e_k(A_0) = 2R_k/(1 − ζ^k)`. For
`1 ≤ k ≤ r − 1 ≤ M/2 − 2`, `v(c_k) = M − 2^(v_2 k) ≥ 3M/4`, so **`V_x ≡ ζ^x h_(r−1)(1, i, ζ^x) (mod π^(3M/4))`**, not only modulo `π^(M/2)`
as in §3.2.48. With `[n]_(ζ^(4x)) = (1 − i^x)/(1 − ζ^(4x))` and `1 − ζ^(4x) = (1 − ζ^x)(1 + ζ^x)(1 + ζ^(2x))`:
`V_x ≡ (1 − i)·i^([x ≡ 3 (4)])·ζ^x (i + ζ^x)/((1 − ζ^x)(1 + ζ^(2x)))` for odd `x` (valuation `M/2 − 2`);
`V_x ≡ 2 ζ^x (1 + ζ^x)(i + ζ^x)/(1 − ζ^(4x))` for `x ≡ 2 (mod 4)` (valuation `M − 4`);
`V_x ≡ 0 (mod π^(3M/4))` for `4 | x`.
In `F_2((s))` (`ζ = t = 1 + s`, `i = 1 + s^(M/2)`, `1 − i = 1 + i = s^(M/2)`, `β_x = 1 + t^x`, `1 + ζ^(2x) = β_x²`): for odd `x`,
**`V̄_x ≡ s^(M/2) · t^x/β_x² (mod s^(3M/4))`**, i.e. the digits of the odd columns from the floor position `M/2 − 2` to `3M/4 − 1` are the
first `M/4 + 2` coefficients of the fixed Laurent series `t^x/(1 + t^x)²`, independent of `N` — the limit columns of §3.2.52/54, now valid
at the middle index for a quarter of a block rather than in an empty window.

**The carry beyond the window `[P]`.** From `2K = Σ_(k ≤ r) w_(r−k) c_k` (§3.2.70) and `R_k ≡ 1 (mod π^(3M/4))`,
**`K ≡ Σ_(k odd ≤ r) i^([k ≡ 1 (4)])/(1 − ζ^k) − (1 + i) Σ_(k ≡ 2 (4), k ≤ r) 1/(1 − ζ^k) (mod π^(3M/4 − 2))`.**
In `F_2((s))`, with the exact pair identity `Σ_(k odd ≤ r) 1/β_k = M/8 + s^(M/2) P̄`, `P̄ := Σ_(k odd < M/4) 1/(β_k β_(M/2−k))`, and `M/8` even:
**`K̄ ≡ s^(M/2) · [ P̄ + Σ_(k ≡ 1 (4), k ≤ r) 1/β_k + Σ_(k ≡ 2 (4), k ≤ r) 1/β_k ] (mod s^(3M/4 − 2))`.**
The bracket `𝔟_M ∈ F_2((s))` has order `≥ −2`; its coefficient at `s^(−2)` vanishes (Theorem 1 of §3.2.81, three contributions of `M/8` terms
each), and its coefficient at `s^(−1)` vanishes because `1/(β_k β_(M/2−k)) ≡ s^(−2)(1 + s)` and `1/β_k ≡ s^(−2)` (`k ≡ 2 (4)`), `≡ s^(−1)`
(`k` odd) modulo one more digit, each class again with an even count. Hence **`v(K) ≥ M/2` for `N ≥ 32`.** The canonical law `v(K) = 3M/2 − 6`
(`N ≥ 128`, measured) requires `𝔟_M ≡ 0 (mod s^(M/4 − 2))`: the carry's digits from `M/2` to `3M/4 − 3` must all vanish, an identity in
`F_2((s))` between the pair sum and the two class sums, provable by the bitmask calculus (Lucas: `β_k = Σ_(j ⊂ k) s^j`). By hand at `M = 16`
(`N = 32`): `𝔟_16 ≡ 1 (mod s²)`, so there `v(K) = M/2 = 8` exactly and the canonical depth is `3M/2 = 24` `[D]`, to be checked by the
experiment session; for `M ≥ 64` the law predicts `𝔟_M ≡ 0 (mod s^(M/4−2))`.

**Consequence: the flag is `N`-independent for the first quarter past the floor `[P]` + `[D]`.** In the first block the digit at relative
position `p` of `a_r/2 ≡ K − Σ_(x∈F) V_x (mod 2)` is, for `M/2 − 2 ≤ p < 3M/4 − 2`, the `s^p`-coefficient of
`s^(M/2) [ 𝔟_M − Σ_(x ∈ F, x odd) t^x/β_x² ] − Σ_(x ∈ F, x ≡ 2 (4)) V̄_x`,
with the `2 (mod 4)` columns entering only from `p = M − 4`, i.e. not at all in this range for `M ≥ 16`. So **for absolute depths in
`[3M/2 − 2, 7M/4 − 2)` the flag is the affine system over `F_2` whose rows are the coefficients of the fixed series `t^x/(1 + t^x)²`, `x` odd,
and whose constants are the coefficients of `𝔟_M`**; the even rung is invisible there. This is the `2`-adic limit problem of §3.2.52 at the
middle index with a window of length `M/4`: the rank law of (D1) in this range is the statement that the coefficient vectors of
`t^x/(1 + t^x)²` over odd `x < M` span `F_2`-rank `M/8 + 1` on each run of `4` digits, which is now a finite Lucas computation, and the
carry's digits in this range are `𝔟_M`'s. Beyond `7M/4 − 2` the corrections `R_k − 1` enter (the first at `l = M/4`, valuation `3M/4`),
and beyond `2M − 4` the even rung. The prize is not proved.

### 3.2.83 The bracket is a square: `𝔟_M ≡ Q² (mod s^(M/2−3))` with `Q = M/16 + s^(M/2)·(pair sum)`, hence `v(K) ≥ 3M/4 − 1` for `N ≥ 64` and `v(K) = M/2` at `N = 32`; every depth is even; in the first quarter block the depth is `3M/2 + ord_s(λ_F² + λ_F)` with `λ_F = Σ_(x ∈ F odd) 1/(1 + t^x)`, an Artin–Schreier law whose kernel is empty `[P]` + `[D]`

**Theorem 1 (the bracket) `[P]`.** Put `m = M/2`, `β_k = 1 + t^k ∈ F_2((s))`, `t = 1 + s`, so `β_m = s^m`, `β_(2k) = β_k²`. Let `B := Σ_(k≡1(4), k<m)
1/β_k`, `B′ := Σ_(k≡3(4), k<m) 1/β_k`, `C := Σ_(k≡2(4), k<m) 1/β_k`, `O(n) := Σ_(k odd < n) 1/β_k`, `A := Σ_(k odd < m/2) 1/(β_k β_(m−k))`, and
`𝔟_M = A + B + C` as in §3.2.82. (i) `C = O(m/2)²` (Frobenius). (ii) The exact pair identity `1/β_k + 1/β_(m−k) = 1 + s^m/(β_k β_(m−k))` gives
`A = s^(−m)(O(m) + m/4) = s^(−m)(B + B′)` (`m/4` even). (iii) Since `k ↦ m − k` maps class `1` onto class `3`, and `1/β_(m−k) = t^k/(β_k + s^m) =
(1/β_k + 1)·Σ_(j≥0)(s^m/β_k)^j`, summing over the `m/4` (even) values of `k ≡ 1 (4)`:
`B′ = B + s^m(B² + B) + O(s^(2m−3))`. (iv) Hence `𝔟_M = s^(−m)(B + B′) + B + C = B² + C + O(s^(m−3)) = (B + O(m/2))² + O(s^(m−3))`.
(v) `Q := B + O(m/2) = Σ_(k≡1(4), m/2<k<m) 1/β_k + Σ_(k≡3(4), k<m/2) 1/β_k = Σ_(k≡3(4), k<m/2) (1/β_k + 1/β_(m−k)) = m/8 + s^m Σ_(k≡3(4), k<m/2)
1/(β_k β_(m−k))`. So **`𝔟_M ≡ Q² (mod s^(m−3))`, `Q = M/16 + s^(M/2)·A_3`** with `ord(A_3) ≥ −2`. For `M ≥ 32`, `M/16` is even and `ord Q ≥ M/2 − 2`,
hence **`𝔟_M ≡ 0 (mod s^(M/2−3))`**; for `M = 16`, `Q ≡ 1` and `𝔟_16 ≡ 1 (mod s^5)`. ∎
**Corollary `[P]`.** With `K ≡ Σ_(k odd ≤ r) i^([k≡1(4)])/(1 − ζ^k) − (1+i) Σ_(k≡2(4), k≤r) 1/(1 − ζ^k) (mod π^(3M/4 − 1))` (the odd terms carry the
binding error `(R_k − 1)/(1 − ζ^k)`, `v ≥ 3M/4 − 1`) and `K̄ ≡ s^(M/2) 𝔟_M`: **`v_π(K) ≥ 3M/4 − 1` for `N ≥ 64`**, and **at `N = 32`, `v_π(K) =
M/2 = 8` exactly, so the canonical depth there is `3M/2 = 24`.** The first correction to the skeleton is `u_(M/4) − 1`, of valuation exactly
`3M/4`, entering the `R_k` with `k > M/4`; the canonical law `3M/2 − 6` is the cancellation of the explicit skeleton `K^((0))` (which by (iv)
has `v ≥ M − 3`) against the `|T| ≥ 1` terms of the `T`-expansion, now a computation modulo `4` (two `2`-adic digits, the Kummer carries)
rather than modulo `2`; task EL's table is its guide.

**Theorem 2 (every depth is even) `[P]`.** `e_r(G) = i^ε y` with `y ∈ Z[θ]` real (§3.2.73), and `π⁺ = 2 − θ` has `v_π(π⁺) = 2`, so
`v_π(e_r) = v_π(y) = 2 v_(π⁺)(y)` is even for every section. (All measured depths — `46..64`, `160`, `318, 380, 388, …, 406`, `158`, `880` — are
even.) So on every piece the digit at an odd position after an even one is forced to agree, and the flag advances in steps of `2`.

**Theorem 3 (the quarter-block law) `[P]`.** For a wall section with flip set `F`, `F_o := {x ∈ F : x odd}`, let `λ_F := Σ_(x∈F_o) 1/(1 + t^x) ∈
F_2((s))`. By §3.2.82 the digits of `a_r/2 ≡ K − Σ_(x∈F) V_x (mod 2)` at relative positions `p ∈ [M/2 − 2, 3M/4 − 1)` are those of
`−Σ_(x∈F_o) V̄_x = s^(M/2) Σ_(x∈F_o) t^x/β_x²` (the carry's digits vanish there by Theorem 1, the even columns are invisible), and
`t^x/β_x² = (1 + β_x)/β_x² = 1/β_x² + 1/β_x`, so `Σ_(x∈F_o) t^x/β_x² = λ_F² + λ_F`. Hence
**`depth(F) = 3M/2 + ord_s(λ_F² + λ_F)` whenever the right side is `< 7M/4 − 1`,** and `depth ≥ 7M/4 − 1` otherwise. Explicitly:
`ord(λ_F) = −1` iff `|F_o|` odd (then depth `3M/2 − 2`, the floor); if `|F_o|` is even, `λ_F = c + s^e u` with `c ∈ F_2`, `u` a unit, and
`λ_F² + λ_F = s^e u + s^(2e) u²`, so **`depth = 3M/2 + ord_s(λ_F − λ_F(0))`**: the depth beyond `3M/2` is the order of contact of the odd flip sum
with its own constant term. Checks: the `s^1`-coefficient of `1/β_x` is `C(x,2) + C(x,3) ≡ 0` for every odd `x` (Lucas), so depth `3M/2 + 1`
never occurs, as Theorem 2 demands; depth `3M/2 − 1` never occurs since the `s^(−1)` and `s^(−2)` coefficients of `λ² + λ` are both `|F_o|`.
**The kernel is empty:** `λ_F ∈ F_2` would force `Σ_(x∈F_o) 1/(1 + t^x)` to be a constant rational function of `t`; its residue at a primitive
`d`-th root of unity (`d` odd) is `#{x ∈ F_o : d | x} (mod 2)`, and for `d = max F_o` this count is `1`. So no nonempty odd flip set has
infinite depth in the quarter-block model, and the depth there is bounded by the degree of the common denominator, `≤ Σ_(x∈F_o) x`.
This is the pair-sum regime of §3.2.54–56 in closed form at the middle index, with the Artin–Schreier map `λ ↦ λ² + λ` as its mechanism:
the first block of the flag is the `F_2`-linear system "the Laurent coefficients of `λ_F − λ_F(0)` vanish", one coefficient per two digits.

**What this changes `[D]`.** (1) The sign-free constants of the flag are zero from the floor up to `5M/2 − 7` (given the canonical law), so
below `5M/2 − 6` the whole system is the homogeneous condition `Σ_(x∈F) V_x ≡ 0`, block by block with the base-point corrections; the
canonical section is the first point where the carry's digit `1` appears, and the deep sections are those that reproduce the carry's digits
from `5M/2 − 6` on — `92` of them at `N = 256`, `246` at `N = 512`. (2) The quarter-block law replaces the measured rank law (D1) on its range
by a theorem, and the inconsistency lemma of §3.2.81 is now needed only beyond `7M/4 − 2`, where `R_k − 1` and the even rung enter. (3) In
the pairing form the quarter-block law reads: for `A″` with even flip parity, the depth up to `7M/4 − 2` is determined by `λ_(F″)` alone and
does not see `G_e` at all. The prize is not proved.

### 3.2.84 EW and EL measured: the energy form is exact but its cancellation is global (the deciding stratum is the top one), so the stratum-by-stratum descent is retracted; in the canonical recursion exactly one piece carries each rung and the middle is carried by `2C_r` alone; the skeleton `K^((0))` reaches `3M/2 − 8` and `ord_s 𝔟_M = M − 8`; the odd columns are exact to `M − 2`, so the Artin–Schreier law holds through the whole first block `[T]` + `[X]` + `[P]` + `[D]`

**EW (scratch `ew_strata/`) `[T]` + `[X]`.** `W = Σ_(j,j′) x_j E_(jj′) conj(x_(j′))` holds exactly on all sections at `N = 32` and on `2000 + 30`,
`2000 + 165` sections at `64`, `128` (the conjugation sits on the right factor; §3.2.78's `x^†Ex` and the tail term `conj(x_j)x_(j+d)` are to be
read as `x_j conj(x_(j+d))`); the three ingredients — vanishing alternating autocorrelations of `A″`, the lower energy identity, and
`c_d(G_e) = Π(G_e)[d ≡ 2 (4)]` with `Π(G_e) = (−1)^(|F_e|+1)` — hold on every section. **Retraction `[X]`:** the partial sums of the strata sit on a
plateau at `2v(y_2) = 2(M − 4)` and fall to `v(W) = 2·depth − M` only when the last strata enter; the deciding stratum is `m_0 = M/2 − 1` in
every depth class, so `W` involves every wall record but the last and the cancellation is global. The energy identity stays exact and
useful as a statement (reality, even depth, §3.2.83 Theorem 2), not as a descent. Class sums of complete sections of `μ_M`: with `ζ_M`,
`v(Σ_(d≡2(4)) ζ_M^d y_d) = 16, 48, 128` at `M = 16, 32, 64`, sign-free; with the `ζ_N`-twist, minimum `3M/2 − 4`, sign-dependent.

**EL (scratch `el_ladder/`) `[T]`.** (1) All identities of §3.2.79 are exact at `N = 32..256`, including `σ_m(γ_0) − γ_0 = ρ_m` for every odd `m`
and the conjugation defect `−(1−i)Σ_F θ_a`, which vanishes exactly on the mirror-symmetric sets. (2) The class-sum recursion is exact for all
`k ≤ M − 2` at `N = 32..512`. **In the canonical recursion exactly one piece attains the minimum at every odd `k`, and the pieces never
cancel:** `k ≡ 1 (4)`: `v(e_k) = M/2` from `P_1 = (1−i)γ_0(A_k − B_k)` (`A − B` a unit); `k ≡ 3 (8)`: `v = M` from `P_1` with `v(A − B) = M/2`;
`v_2(k+1) = t ∈ [3, K−3]`: `v = M + 2^(t+1) − 6` from `P_2 = (1−i)R_k` alone, `v(R_k) = v(e_k) − M/2`; **the middle `k = r`: `v = 5M/2 − 6` from
`P_3 = 2C_r = 2Σ_(j≥1) e^((0))_(r−4j)` alone** (`314` against `384` for `P_1` and `416` for `P_2` at `N = 256`, so `v(A_r − B_r) = 5M/2` for the
canonical section). Leading digits of `A_k − B_k` at `k = 7, 15, 31` are recorded in the report. (3) The flipped recursion is exact with the
corrections `ρ_m − (1+i)(p_m − p_1)` (`m ≡ 1`) and `ρ′_m − (1−i)(p_m + p_1)` (`m ≡ 3`); on deep flipped sections the middle is carried by the
flip-corrected `P_2` while `2C_r` stays at the canonical `5M/2 − 6` and is undercut. (A1) The column congruences of §3.2.82 hold, and the true
first correction is at `M − 2` for odd `x` (`30, 62, 126`), `3M/2 − 5` for `x ≡ 2 (4)`, while `v(V_x) ∈ {3M/2 − 8, 3M/2 − 6}` for `4 | x`. (A2)
`v(K) = 32, 90, 186, 378` at `N = 64..512` (`M`, then `3M/2 − 6`), and `v(K − K^((0))) = 32, 88, 184, 376`: **the skeleton `K^((0))` agrees with the
carry to `3M/2 − 8` and itself has valuation `3M/2 − 8` for `N ≥ 128`, two below `v(K)`.** (A3) `𝔟_16 = 1`, and **`ord_s 𝔟_M = M − 8` for `M =
32..512`** (`24, 56, 120, 248, 504`), far beyond the proved `M/2 − 3`. (A4) The canonical depth at `N = 32` is `24 = 3M/2` as derived in §3.2.83,
and all `2^14` sections there have depth `22` or `24`, `8192` each.

**Consequences `[P]` + `[D]`.** (i) The exact form of the bracket, from §3.2.83 (iii) carried to all orders, is
`𝔟_M = Q² + s^m(B_3 + B_2) + s^(2m)(B_4 + B_3) + …`, `B_j := Σ_(k≡1(4), k<m) 1/β_k^j`, `Q = m/8 + s^m A_3`,
so `ord 𝔟_M = M − 8` says `B_3 + B_2 = Σ_(k≡1(4), k<m) t^k/β_k³ ≡ 0 (mod s^(m−8))`: a Frobenius-twist identity (pair `k ↔ k + m/2`, `β_(k+m/2) =
β_k + t^k s^(m/2)`, which reduces it to the class-`1` sums of `t^k/β_k⁴` one level down), the next Lucas lemma to prove. With it,
`v(K^((0))) ≥ 3M/2 − 8` becomes a theorem, and the canonical law is the cancellation of two digits between `K^((0))` and the `|T| = 1`
corrections `Σ_l 2q_l Σ_(k>l) w_k/(1 − ζ^k)`, both at `3M/2 − 8`. (ii) In the recursion the canonical law is the single statement
`v(Σ_(j=1)^(M/8) e^((0))_(M/2−1−4j)) = 3M/2 − 6`: the sum of the lower canonical odd records of class `3 (mod 4)`, each at its ladder value
`M + 2^(v_2(M/8−j)+3) − 6`, climbs from `2M + 2` to `5M/2 − 6` — the carry ladder of §3.2.69 read inside Newton. (iii) Since the odd columns are
exact modulo `π^(M−2)` and the carry's digits vanish below relative position `3M/2 − 7` (canonical law; proved below `3M/4 − 1`), **the
Artin–Schreier law `depth = 3M/2 + ord_s(λ_F² + λ_F)` of §3.2.83 holds for every depth `< 2M − 4`, i.e. on the whole first block**, the
even flips entering only at `2M − 4` through the `2 (mod 4)` columns (exact there to `3M/2 − 5`). (iv) For flipped sections below the
canonical depth the middle record is carried by the flip-corrected `P_2`, i.e. by `Σ_m D_m(F) e_(r−m)` with `D_m(F) = p_m(F) − χ(m)p_1(F)`: the
depth of a deep section is the valuation of a sum of differences of its odd power sums weighted by the even records, which is the
pairing form of §3.2.80 seen from the `γ`-side. The prize is not proved.

### 3.2.85 The Frobenius-twist recursion closes the skeleton: `ord_s 𝔟_M = M − 8` and `v_π(K^((0))) = 3M/2 − 8` are theorems; the carry is the skeleton plus a first correction cancelling two digits. The problem in bra-ket language, the half-turn as parity, the fold as the spin cover, sections as splittings of a non-split central extension, and the Platonic (McKay) cousins `[P]` + `[D]`

**A. The Frobenius-twist lemma `[P]`.** Notation of §3.2.83: `m = M/2`, `β_k = 1 + t^k`, `B_j(m) := Σ_(k ≡ 1 (4), 0<k<m) β_k^(−j)`. For `m ≥ 8`,
`k ↦ k + m/2` is a bijection of class `1` in `(0, m/2)` onto class `1` in `(m/2, m)` and `β_(k+m/2) = β_k + ε_k`, `ε_k := t^k s^(m/2)`. In `F_2((s))`,
`(1 + u)^(−3) = (1 + u)/(1 + u⁴)`, `(1 + u)^(−4) = 1/(1 + u⁴)`, `(1+u)^(−2) = 1/(1 + u²)`, so for `g = β^(−4) + β^(−3)`:
`g(β + ε) + g(β) = ε β^(−4) + ε⁴(β^(−8) + β^(−7)) + ε⁵ β^(−8) + …`, hence, since `t^k β_k^(−4) = β_k^(−4) + β_k^(−3)`,
**`(B_4 + B_3)(m) = s^(m/2) (B_4 + B_3)(m/2) + O(s^(2m−8))`.** The base is `(B_4 + B_3)(8) = g(β_1) + g(β_1 + t s⁴) = t s⁴·s^(−4) + O(s⁸) = 1 + s + O(s⁸)`,
and induction gives **`(B_4 + B_3)(m) = s^(m−8)(1 + s + …)`, `ord = m − 8` for every `m ≥ 8`.** Likewise, for `f = β^(−3) + β^(−2)`,
`f(β + ε) + f(β) = ε β^(−4) + ε² β^(−4) + O(s^(2m−7))`, so `(B_3 + B_2)(m) = s^(m/2)(B_4 + B_3)(m/2) + s^m (B_4 + B_2)(m/2) + O(s^(2m−7))`, where
`(B_4 + B_2)(m/2) = B_1(m/2)⁴ + B_1(m/2)²` has order `≥ 0` because `B_1(m/2)` is a sum of `m/8` (even) terms of order `−1`. Hence
**`ord_s (B_3 + B_2)(m) = m − 8` for `m ≥ 16`, with leading digits `1, 1`.** With the exact expansion of §3.2.84 (i),
`𝔟_M = Q² + s^m(B_3 + B_2)(m) + s^(2m)(B_4 + B_3)(m) + O(s^(3m−4))`, `ord Q² ≥ 2m − 4`, this gives **`𝔟_M = s^(M−8)(1 + s + …)`, `ord_s 𝔟_M = M − 8`
for `M ≥ 32`**, exactly EL's `24, 56, 120, 248, 504`.

**B. The skeleton of the carry `[P]`.** In characteristic zero the pair identity reads `Σ_(k odd ≤ r) 1/(1 − ζ^k) = M/8 + (1 − i)P` with
`P = Σ_(k odd < m/2) 1/((1−ζ^k)(1−ζ^(m−k)))`, so the skeleton factors **exactly** as
`K^((0)) = M/8 + (1 − i)·𝔅_ζ`, `𝔅_ζ := P − Σ_(k≡1(4)) 1/(1 − ζ^k) − i Σ_(k≡2(4)) 1/(1 − ζ^k)` (sums over `k ≤ r`),
and `𝔅_ζ ∈ π^(−2) Z[ζ]` reduces modulo `2` to `𝔟_M` (`i ≡ 1`, signs irrelevant; no Frobenius identity is used in this step). Since `π² 𝔅_ζ`
is integral and its reduction `s² 𝔟_M` has order `M − 6 < M`, the reduction determines the valuation: `v_π(𝔅_ζ) = M − 8`, and as
`v(M/8) ≥ 2M` for `N ≥ 64`, **`v_π(K^((0))) = M/2 + M − 8 = 3M/2 − 8` for `N ≥ 64`, with leading digits `1, 1`** — EL's A2 (`88, 184, 376` at
`N = 128..512`; at `N = 64` the value `40` lies above `v(K) = 32`, consistent with `v(K − K^((0))) = 32` there). The earlier bounds `3M/4 − 1`
(§3.2.83) and `M − 2` were limited by reducing before factoring out `1 − i`. **The canonical law `v(K) = 3M/2 − 6` is now the statement that
the first correction `K_1 = Σ_(l<m) 2 q_l Σ_(l<k≤r) w_(r−k)/(1 − ζ^k)` (the `|T| = 1` part of `R_k = Π_(l<k)(1 + 2q_l)`) has the same two leading
digits `1, 1` at `3M/2 − 8, 3M/2 − 7` as `K^((0))`, and that `K_2` and the carry of the addition land at `3M/2 − 6` with digit `1`** (task EL2 (3)).
Everything in it is explicit: `q_l = ζ^l/(1 − ζ^l)`, the tails of the skeleton sum, and the cotangent ruler.

**C. The framing questions `[D]`.** *Bra-ket.* The pairing form (§3.2.80) is literally `e_r(G) = ζ_8 ⟨Q_(G_e)| T_(2π/N) |Q_(A″)⟩`: bra = the lower
wall state, ket = the lower complete state, sandwiching the smallest translation of the circle. The records are the momentum amplitudes
`⟨k|P_G⟩` of the section's wavefunction on the ring; the middle record is the zero mode `⟨0|Q_G⟩`; the Pell relation is a fixed two-point
function `Q_G(θ)Q_G(θ+π)`; and the energy identity is **`⟨Q_G| ι |Q_G⟩ = 0`, the half-turn `ι` acting as the parity operator: every section
is an equal superposition of the `π`-periodic and `π`-antiperiodic sectors** (Floquet multipliers `±1` of the half-period). `(K1)` says no
section is orthogonal to the ground state `|0⟩ = 1`. *Schrödinger operator.* Newton's identity `X d/dX P_G = 𝒫(X)·P_G` says the momentum
operator `p̂ = −i d/dθ` acts on the section's wavefunction by multiplication by the power-sum series: `p̂ log P_G = 𝒫`, the logarithmic
derivative `Σ_g g/(1 + gX)` with simple poles at the complementary section, i.e. `P_G` is the zero-energy state of `−∂² + V` with
`V = P_G″/P_G` (a Darboux/SUSY superpotential `W = P_G′/P_G`); the half-turn is the `Z/2` of Hill's equation with period `π` on a ring of
length `2π`, whose spectrum splits into the two sectors above. The one-unit calculus is the statement that the whole spectrum of
amplitudes is generated by the single matrix element `p_1(G) = ⟨…⟩ = (1 − i)γ_F`. *Platonic solids.* `μ_N ⊂ U(1) ⊂ SU(2)` is the cyclic
(type `A_(N−1)`) case of the McKay list, and **the fold `z ↦ z²` is the spin double cover `SU(2) → SO(3)` restricted to the maximal torus**:
the antipodal pairs `{g, −g}` are the fibres of `Spin → SO`, a complete section is a set-theoretic splitting of the central extension
`1 → {±1} → μ_(2M) → μ_M → 1`, which is **non-split** for `M` even, and the carry `(−1)^(κ(T))` of §3.2.32 is exactly the extension cocycle
of the canonical splitting, `c(j, j′) = (−1)^([j + j′ ≥ M])`; flipping changes the splitting by a `1`-cochain and the cocycle by its coboundary.
The records are the twisted elementary symmetric functions of a splitting, and the `2`-adic depth measures how far a splitting is from a
homomorphism through its `r`-subset sums. The binary dihedral, tetrahedral, octahedral and icosahedral groups (types `D`, `E_6`, `E_7`, `E_8`;
vertices of the `24`-cell and `600`-cell) are the non-abelian cousins: a "section" there is a hemi-choice of vertices of the polytope,
one from each antipodal pair, i.e. a splitting of `2G → G`; their maximal tori are our problem at `N = 4, 6, 8, 10` only, and the genuinely
new object would be a record for a non-abelian splitting (e.g. the characteristic polynomial of `Σ_(g∈G) g` in a representation), whose
`2`-adic depth at the prime `2` of the icosian ring is a different arithmetic (`2` is inert in `Q(√5)`). No part of the prize touches these;
they are the right generalisation to state, not to pursue now. The prize is not proved.

### 3.2.86 EL2 measured: the first-block Artin–Schreier law is exact on every section, the whole first block is the affine system `K̄ + Σ V̄_x = 0`, the `2 (mod 4)` columns enter at `2M − 4` with the parity of `F_(2 mod 4)` as the first even digit, `ord(B_(j+1) + B_j) = m − 6 − 2⌊j/2⌋`, and the canonical law is the two-digit cancellation `K^((0)) + K_1` with explicit digit strings; the odd columns are exact modulo `π^(M−2)` by the class computation `[T]` + `[P]` + `[D]`

**EL2 (scratch `el2/`) `[T]`.** (2) **First block.** `depth(F) = 3M/2 + ord_s(λ_F² + λ_F)` is exact on `1898/1898`, `2020/2020`, `2060/2060` sections
below `2M − 4` at `N = 64, 128, 256`, and every section predicted at `≥ 2M − 4` is there (`162, 130, 145`). For all depths `< 2M`:
`depth(F) = M + ord_π(K̄ + Σ_(x∈F) V̄_x)` (bars = reduction modulo `2`), affine in the indicator of `F`, on `2006 + 2057 + 2090` sections, and
every section of depth `≥ 2M` has `K̄ + Σ V̄_x = 0`. The `2 (mod 4)` columns equal `2ζ^x(1+ζ^x)(i+ζ^x)/(1 − ζ^(4x))` exactly modulo `π^M`, have
order `M − 4`, and enter at depth `2M − 4`; the `4 | x` columns vanish modulo `2`. **Depth `= 2M − 4` exactly when `|F_(2 mod 4)|` is odd**
(`72/72, 21/21, 15/15`), every section at `2M − 2` has it even, and depth `≥ 2M − 4 + j` is `j` further affine conditions on `F_(2 mod 4)` given
`F_odd`. (1) **Lucas lemma:** `ord_s(B_(j+1) + B_j)(m) = m − 6 − 2⌊j/2⌋` exactly for `j = 1..6`, `m = 8..256`; the pairing `k ↔ k + m/2` and the
recursion to level `m/2` are confirmed (difference of order `2m − 12`). (3) **The carry:** `K = Σ_(k≥1) w_(r−k) R_k/(1 − ζ^k) = e_r/2` exactly;
`(v(K); v(K^((0))), v(K_1); v(K^((0)) + K_1); v(K_2)) = (90; 88, 88; 90; 112)`, `(186; 184, 184; 186; 248)`, `(378; 376, 376; 378; 504)` at `N = 128,
256, 512`. **π-digits from position `3M/2 − 8`:** `K^((0)) = 11000000 11000000 11000000` at every `N`; `K_1 = 11111111 11111111 00000000` at
`N ≥ 256` (`11111111 01111111 00000000` at `128`); the sum `00111111 00111111 11000000` (digits add modulo `2` inside a window shorter than
`M`, carries landing `M` positions up). So **the canonical law `v(K) = 3M/2 − 6` is exactly: `K_1` has leading digits `1, 1, 1` at `3M/2 − 8, −7,
−6`, and `v(K_2) > 3M/2 − 6`.** The `16`-digit run of ones in `K_1` is the same at `N = 256` and `512`: an `N`-independent limit object.

**Theorem (odd columns to `M − 2`) `[P]`.** `V_x = ζ^x[h_(r−1)(1,i,ζ^x) + Σ_(k=1)^(r−1) (−1)^(r−1−k) h_(r−1−k)(1,i,ζ^x) c_k]`, `c_k = e_k(A_0)`,
`v(c_k) = M − 2^(v_2 k)`. For `j ≡ 2 (mod 4)` the class computation of §3.2.77 gives `h_j(1,i,ζ^x) = [(j+2)/4]_(ζ^(4x)) (1+ζ^x)(i+ζ^x)`, so for odd `x`,
`v(h_j) = v(1 − ζ^(x(j+2))) − 4 + 2 = 2^(v_2(j+2)) − 2`; with `k = r − 1 − j`, `j + 2 = M/2 − k`, this is `2^(v_2 k) − 2` and the term `h_j c_k` has
valuation exactly `M − 2` for every `k ≡ 0 (mod 4)`, `k < M/2`. For `k ≡ 2 (mod 4)` (`j ≡ 0`) and odd `k` (`j` odd), `v(h_j) ≥ 0` and `v(c_k) ≥ M − 2`.
Hence **`V_x ≡ ζ^x h_(r−1)(1,i,ζ^x) (mod π^(M−2))` for odd `x`, with the first correction exactly at `M − 2`** (EL's `30, 62, 126`). The same
computation for `x ≡ 2 (mod 4)` puts the first correction at `≥ 3M/2 − 5`. So the Artin–Schreier law is `[P]` wherever the carry's digits are
known to vanish: below `7M/4 − 1` outright (§3.2.83), and through the whole first block modulo `v(K) ≥ M − 2`, which is the carry ladder of
§3.2.69 (`[T]`; `v(K_1) ≥ M − 2` is not a termwise estimate, since `2q_(M/4) T_(M/4)` alone sits near `M − 8`).

**Where the canonical law stands `[D]`.** `K = K^((0)) + K_1 + K_2 + …` with `K^((0))` proved at `3M/2 − 8` with digits `1, 1, 0, …` (§3.2.85),
`K_1 = Σ_(l<m) 2 q_l T_l`, `T_l := Σ_(l<k≤r) w_(r−k)/(1 − ζ^k)` the tails of the skeleton sum (the partial-sum ruler of §3.2.69), measured at
`3M/2 − 8` with a run of `16` ones. The proof to write: the valuations and leading digits of the tails `T_l` by the class of `v_2 l` (the
same pairing calculus as for the full sum, now with a cut at `l`), the convolution with the ruler `v(2q_l) = M − 2^(v_2 l)`, and `v(K_2) ≥
3M/2 − 5` (two `q`'s, `v ≥ 3M/2`, times a doubly cut tail). With it: the canonical law, the plateau theorem unconditional, the constants of
the flag zero below `5M/2 − 6` and known there, and `(K1)` for the mirror-symmetric sections outright. The prize is not proved.

### 3.2.87 The first-block flag in closed form: the odd flip sum `λ_F` is `F_2`-linear in the flip set, the readout is Artin–Schreier, and the rank law of (D1) is the symmetry `1/β_x` under `x ↦ M − x` (constant term only) and `x ↦ x + 2^j` (to order `2^j − 3`): at most one new condition per four digits; the deep sections' rigid class patterns are the balance conditions; what the second block needs `[P]` + `[D]`

**The first block as a linear system `[P]`.** By §3.2.83–86, for `d < 2M − 4`: `depth(F) ≥ d` iff `λ_F² + λ_F ≡ 0 (mod s^(d − 3M/2))`, and for `|F_o|`
even this is `λ_F ≡ λ_F(0) (mod s^(d − 3M/2))`, i.e. **the coefficients `c_p(λ_F)` of `s^p`, `1 ≤ p < d − 3M/2`, vanish.** Since `λ_F = Σ_(x∈F_o) 1/β_x`
is `F_2`-linear in the indicator of `F_o`, the conditions are linear: `Σ_(x∈F_o) c_p(1/β_x) = 0`. The even flips are free below `2M − 4`. So
`L_d ∩ {|F_o| even}` is the kernel of the `(d − 3M/2 − 1) × (M/2)` matrix `[c_p(1/β_x)]_(p, x odd)` (times the free even cube), and the rank law of
(D1) is the rank of this matrix as a function of `P = d − 3M/2 − 1`.

**Two symmetries `[P]`.** (i) `β_(M−x) = β_x/t^x + s^M t^(−x)`, so `1/β_(M−x) ≡ t^x/β_x = 1/β_x + 1 (mod s^(M−2))`: **`x` and `M − x` have the same
coefficients `c_p` for all `1 ≤ p < M − 2`; they differ only in the constant term.** (ii) `β_(x+2^j) = β_x + t^x s^(2^j)`, so `1/β_(x+2^j) = 1/β_x +
t^x s^(2^j)/β_x² + …`: **`x` and `x + 2^j` agree to order `2^j − 3`**, and two odd `x, x′` with `v_2(x − x′) = j′` differ first at order exactly
`2^(j′) − 2`. Since `2^j | M`, (i) and (ii) together say that for `P ≤ 2^j − 3` the vector `(c_1(x), …, c_P(x))` depends only on the class of
`±x` in `(Z/2^j)^×`, of which there are `2^(j−2)`. Hence
**`rank(P) ≤ 2^(j−2)` for `P ≤ 2^j − 3`: the number of independent conditions on the odd flips grows by at most one every four digits,**
which is the measured law "one new equation per `4` digits, rank `M/8 + 1` on the odd rung" (§3.2.50–51, §3.2.68 (D1)) as an upper bound;
equality (the `2^(j−2)` class vectors independent) is measured and is the statement that no even sum of class representatives
`Σ_(x∈S) 1/β_x` has order `> P`. Frobenius twists give the even rungs: `1/β_(2x) = 1/β_x²` doubles every order, so the `2 (mod 4)` columns (which
enter at `2M − 4`) obey the same law with spacing `8`, and so on down the rungs — the Frobenius-twist structure of §3.2.50.

**Dimension of the first-block flag `[P]` + `[M]`.** With `rank(P) = ⌈(P+3)/4⌉`-type growth, `dim L_(3M/2 + P) = (M/2 − 2) + (M/2 − rank(P)) − 1`
(even flips free, odd flips constrained, the parity `|F_o|` even), reaching about `7M/8 − 2` at `2M − 4`; the four digits `2M − 4 .. 2M − 1`
add the parity of `F_(2 mod 4)` and three more affine conditions (§3.2.86), so `dim L_(2M) ≈ 7M/8 − 6` (`≈ 106` at `N = 256`), to be compared with
the measured `69` at `384` and `62` at `406`: the second block costs about `40` dimensions over `150` digits, i.e. the quadratic regime takes
roughly one condition per four digits as well.

**The rigid patterns of the deep sections `[P]` + `[D]`.** `λ_F ≡ λ_F(0) (mod s^(M/2 − 4))` means: for every `j ≤ log₂(M/2) − 1`, the odd flips are
balanced on every class `±x (mod 2^j)` in the sense that the class sums of the vectors `c_p(1/β_x)` cancel; by (ii) the leading
obstruction between two classes with `v_2(x − x′) = j′` is at order `2^(j′) − 2`, so the conditions are ordered by the dyadic distance: first
the parity of `|F_o|` (order `−2`), then equal counts on `{x ≡ 1 (4)}` and `{x ≡ 3 (4)}` up to sign (order `2`), then the classes mod `8` (order
`6`), and so on. This is exactly the measured necessary structure of the deep sections, "all odd pair sums equal, mirror on half of each
even rung" (§3.2.59, §3.2.62, §3.2.74): **the deep sections are those whose odd flip set is balanced on the dyadic tree of residue
classes, read through `1/(1 + t^x)`.** The plateau sections (`F = −F`) satisfy every balance condition trivially by (i), which is the first
block's part of the plateau theorem.

**What the second block needs `[D]`.** On `L_(2M)` the digit at relative position `p` of the second block is the `s^p`-coefficient of
`(K − Σ_(x∈F) V_x)/2 + Σ_(a<b∈F) Ψ(a,b) (mod 2)`. The first term needs the second `2`-adic digit of the carry and of the columns, i.e. `K` and `V_x`
modulo `4`: the carry's second digit is `K` at positions `M .. 2M − 1`, zero below `3M/2 − 6` and then the string `00111111 00111111 11 …`
(§3.2.86, a mod-`4` lift of the skeleton beyond the reach of the `F_2` model, the next thing to derive); the columns' second digits are the
corrections `h_j c_k` of §3.2.86 (odd `x`, from `M − 2`) and the exact forms for even `x`. The quadratic term is the divided-difference form
`Ψ(x,y) = V_x − ζ^x V[x,y]` (§3.2.63) with the class law of §3.2.64, restricted to the pieces, where it is measured to stay affine for `15`
further digits. The inconsistency lemma lives in this block and the next; the first block is now closed. The prize is not proved.

### 3.2.88 EL3 measured: the anatomy of the first correction. `K_1 ≡ −Σ_l 2q_l S_l` is the convolution of the cotangent ruler with the partial-sum ruler; the tails are `N`-independent by class of `l`; the classes `v_2 l = t` cancel to `3M/2 − 6 − 2^(t+1)` and the lone top term `l = M/4` cancels their sum to `3M/2 − 8` with digits `1, 1, 1`; hence `v(K) = 3M/2 − 6`, and the canonical law is reduced to two explicit class cancellations `[T]` + `[P]` + `[D]`

**Exact bookkeeping `[P]`.** `K = Σ_(k=1)^(r) w_(r−k) R_k/(1 − ζ^k)` (the `k = 0` term has `w_r = w_3 = 0`), `R_k = Π_(1≤l<k)(1 + 2q_l)`, so
`K = Σ_(T ⊂ [1, r−1]) 2^(|T|) q_T · T_(max T)`, `T_l := Σ_(l<k≤r) w_(r−k)/(1 − ζ^k)`, `T_0 = K^((0))`,
and `K_1 = Σ_(l=1)^(m−2) 2q_l T_l`. With the partial sums `S_J := Σ_(k=1)^(J) w_(r−k)/(1 − ζ^k)`, `T_l = K^((0)) − S_l`, and since `v(2K^((0)) Σ_l q_l) ≥
9M/4 − 8`, **`K_1 ≡ −Σ_(l=1)^(m−2) 2 q_l S_l (mod π^(9M/4 − 8))`: the first correction is the convolution of the cotangent ruler `v(2q_l) = M − 2^(v_2 l)`
with the partial-sum ruler of the skeleton.**

**Measured (scratch `el3/`), identical at `N = 128, 256, 512` `[T]`.** *Tails* (valuation; first eight `π`-digits): `l ≡ 1, 2 (16)`: `−1`; `10000000`.
`l ≡ 5, 6 (16)`: `−1`; `11000001`. `l ≡ 9, 10 (16)`: `−1`; `10000001`. `l ≡ 13, 14 (16)`: `−1`; `11000000`. `l ≡ 3, 4 (8)`: `0`; `10110110`.
`l ≡ 2^u − 1, 2^u (mod 2^(u+1))`, `u ≥ 3`: `2^(u+1) − 6`; `11111100`. (Pairs `2j − 1, 2j` agree because they differ by the term `w_(r−2j)/(1 − ζ^(2j))`,
of valuation `M/2 − 2` or absent.) *Partial sums*: `v(S_J)` depends on `t = v_2(J+1)` of the odd member of the pair: `−1` (`t = 1`), `0` (`t = 2`),
`2^(t+1) − 6` (`t ≥ 3`), and `v(S_r) = 3M/2 − 8 = v(K^((0)))`; for `t ≥ 3` this is the CS ruler of §3.2.69 shifted down by exactly `M`. *Single
terms*: `v(2q_l T_l) = v(T_l) + M − 2^(v_2 l)`, all between `M − 4` and about `3M/2`, none at `3M/2 − 8`. *Class sums* `K_1^((t)) := Σ_(v_2 l = t) 2q_l T_l`:
`t = 0` at `≥ 2M + 8`; `t = 1` at `3M/2 − 12`; `2 ≤ t ≤ K − 4` at `3M/2 − 6 − 2^(t+1)`; the top class `t = K − 3` is the single term `l = M/4`, at
`5M/4 − 6`, the same valuation as class `K − 4`. *Partial sums over classes* (`N = 256`): `296, 180, 178, 170, 154`, then `184`: **the lower classes
sum to `5M/4 − 6` and the lone term `l = M/4` cancels them to `3M/2 − 8`.** *Higher parts*: `v(K_2) = 112, 248, 504` (`3M/2 + M/2 − 8` from `N = 256`),
`v(K_3) = 164, 336, 696`, `v(K − K^((0)) − K_1) = v(K_2)`. *Digits from `3M/2 − 8`*: `K_1 = 1111111111111111 00000000 11111111 0` (`N`-independent
from `256`, differing at `N = 128` in the ninth digit only); `K^((0)) = 11000000 11000000 11000000 000000000` (three periods, then zeros, so
not periodic); `K^((0)) + K_1 = 00111111 00111111 11000000 11111111 0`. **Therefore `v(K) = 3M/2 − 6` exactly, and the statement is: `K^((0)) + K_1`
has digits `0, 0, 1` at `3M/2 − 8, −7, −6` and `K_2` lies at `3M/2 + M/2 − 8`.**

**The canonical law reduced `[D]`.** Two cancellations remain to be proved, both of the class-pairing type of §3.2.85 (twists `l ↦ l + 2^j`,
`β_(l+2^j) = β_l + t^l s^(2^j)`), now applied to the products `2q_l S_l` with `S_l` the partial sums rather than to `1/β_l` alone:
(C1) within each class `v_2 l = t`, `Σ_(v_2 l = t) 2q_l S_l` climbs from its termwise level `≈ M + 2^t − 6` to `3M/2 − 6 − 2^(t+1)`;
(C2) across classes, `Σ_(t ≤ K−4) K_1^((t)) ≡ −2 q_(M/4) S_(M/4) (mod π^(3M/2 − 8))` with the residual's digits `1, 1, 1`.
The `N`-independence of all tails, class levels and digit strings says that (C1)–(C2) are identities in the `2`-adic limit (fixed `l`,
`N → ∞`): the elements `T_l`, `S_l`, `q_l` and the digit strings of `K_1` are limit objects, and the law holds at every `N ≥ 256` with the same
strings. With (C1)–(C2): the canonical law `[P]`, the plateau theorem unconditional, `(K1)` for all mirror-symmetric sections, the flag's
constants known to `5M/2 + 24`, and the second block's carry digits available. The prize is not proved.

### 3.2.89 The general mechanism, parametrically: the tower is the cyclotomic `Z_2`-extension, every sign-free object is a pseudo-measure in the Iwasawa algebra `Λ = Z_2[[s]]`, depth is `μM + a·M/2 − c` (`μ` = `2`-adic digit = block, `a` = power of the level's augmentation element `ω = 1 − i`, `c` = pole order at the trivial character), the fold is the Frobenius `φ: s ↦ (1+s)² − 1`, the Galois group is `Γ`, the flip set enters through its Haar coefficients times the Mazur–Coleman pseudo-measures `1/(1 − (1+s)^x)`, and the readout is Artin–Schreier in block one and Witt carries beyond `[P]` + `[D]` + `[C]`

**The identification `[P]`.** Put `t = 1 + s` and read `ζ_N ↦ t` for every `N`: the ring `Λ = Z_2[[s]]` is the completed group ring `Z_2[[Z_2]]` of the
exponents (`t^x` is the group element `x ∈ Z_2`), the level-`N` field is its specialisation `s ↦ π_N = ζ_N − 1`, and `v_(π_N)(f(π_N)) = μ(f)·M + λ(f)`
for `f = 2^μ s^λ·(unit)` as long as `λ < M`: **the block of a depth is the `μ`-invariant and the position inside the block is the
`λ`-invariant.** The Galois group `(Z/N)^× = Γ` acts by `s ↦ (1+s)^u − 1`; its ramification filtration is the `2`-adic distance of `u` from `1`,
which is the law `σ_m(x) ≡ x` to order `2^(v_2(m−1))` used throughout. The fold `ζ ↦ ζ²` is the Frobenius `φ(s) = (1+s)² − 1 = s² + 2s`, which modulo
`2` is `s ↦ s²` and doubles every `λ` (the Frobenius twists of the rungs). The level's augmentation elements are `ω_n := (1+s)^(2^n) − 1`, with
`ω_n(π_N) = ζ^(2^n) − 1` of valuation `2^n`; in particular `ω_(K−2)(π_N) = i − 1`, valuation `M/2`. **Every constant that appeared in this note is
one of three things: a power of `2` (`μ`), a power of `ω_(K−2)` (the `M/2`'s), or a pole order at `s = 0` (the `−2, −4, −6, −8`).**

**The dictionary `[P]`/`[T]`.** Floor `3M/2 − 2 = (μ, a, c) = (1, 1, 2)`: `2·ω_(K−2)·s^(−2)`, the first layer times an odd column `V_x = ω_(K−2)·t^x(i + t^x)
/((1 − t^x)(1 + t^(2x))) = ω_(K−2) s^(−2)·unit` (§3.2.82). Odd column `(0, 1, 2)`; `2 (mod 4)` column `(1, 0, 4)`: `2·s^(−4)`. Canonical ladder `M +
2^(t+1) − 6`, `t = v_2(k+1)`: **`e_k^((0)) = 2·ω_t²·s^(−6)·unit`**, i.e. `(1, 0, 6)` times `ω_t²` with `ω_t(π_N) = 1 − ζ^(k+1)` up to a unit — the Pell square
of the level-`t` augmentation element. Carry skeleton `3M/2 − 8 = (0, 3, 8)`: `K^((0)) = ω_(K−2)³ s^(−8)·u_0` (`v(𝔅) = M − 8`, §3.2.85, with `ω_(K−2)·2 ≡ ω³`
in valuation); carry `3M/2 − 6 = (0, 3, 6)`: `K = ω_(K−2)³ s^(−6)·u_K`, the two-digit cancellation `K^((0)) + K_1` being the statement that the
pole order drops from `8` to `6`; canonical middle `5M/2 − 6 = (1, 3, 6)`. The bracket's order `M − 8 = Σ_(j=3)^(K−2) 2^j`, the floor's `M/2 − 2 =
Σ_(j=1)^(K−3) 2^j`, the class levels `3M/2 − 6 − 2^(t+1)`: **all are `λ = (ruler from level `j_0` to the top) − c`, the ruler being the Hasse-derivative
gain `2^j` of the pairing `x ↦ x + 2^j` at each level of the dyadic tree, and `j_0`, `c` set by the pole order of the summand at `s = 0`.** The
`N`-independence of every digit string measured (tails, `K_1`, `K^((0))`, the limit columns `t^x/(1 + t^x)²`) is the statement that the units
`u_0, u_K, …` are fixed elements of `Λ^×`.

**The flip set `[P]`.** The sign-dependent part of block one is `λ_F = Σ_(x∈F_o) 1/(1 + t^x)`, a `Z`-linear combination of the pseudo-measures
`1/(1 − (1+s)^x) ∈ s^(−1)Λ` — the elements of Coleman's theory of cyclotomic units and of the Mazur–Kubota–Leopoldt construction (`E_c = 1/s −
c/((1+s)^c − 1)`); the one unit `γ_0 = (1 − ζ^(3M/2+1))/(1 − ζ)` is a cyclotomic unit with Coleman power series `((1+s)^a − 1)/s`, which is why it
obeys the Frobenius law exactly (§3.2.79, §3.2.85). Expanding the indicator of `F_o` in the Haar basis of dyadic cosets of `Z_2^×/±1`,
`λ_F = Σ_C c_C(F)·Φ(C)` with `Φ(C)` the coset sums, `λ(Φ(C)) = (ruler of the coset)`, so the depth in block one is set by the coarsest level at
which `F_o` is unbalanced (§3.2.87): **deep sections are flip sets whose Haar expansion begins at a fine level.** The readout in block one
(`μ = 1`) is the Artin–Schreier map `℘(λ) = λ² + λ` of `F_2((s))`, the characteristic-`2` shadow of the Pell square; between blocks the
characteristic-zero pairing identities carry their doubled terms (`β_(2k) = β_k(2 − β_k)`, `1/β_(−x) = 1 − 1/β_x`) to the next `2`-adic digit — the
Witt-vector structure — and the quadratic layer is the divided difference of the column pseudo-measure in two variables. The plateau theorem is
`1/β_x + 1/β_(−x) = 1`: a mirror-symmetric flip set has `λ_F ∈ Q`, so its sign-dependent part vanishes identically and only the canonical
pseudo-measures remain.

**`(K1)` in this language `[D]`.** The record of a section is the specialisation at `s = π_N` of
`𝓡_F = Σ_(blocks μ) 2^μ Σ_(Haar data of F at the levels block μ can see) (coefficient)·(fixed pseudo-measure)`,
and the conjecture is that the leading term is never cancelled past a bounded depth: **the fixed units `u_K, u_0, …` of the carry are not
reproduced, digit for digit, by Boolean Haar combinations of the fixed column pseudo-measures.** The fold recursion `D(N) = M/2 + 2D(M)`
(exact to `N = 256`) is `depth = v(ω_(K−2)) + v(φ(·))`: one more balanced level buys one `ω`, and the Frobenius doubles the rest; its failure at
`512` is the quadratic layer, the two-variable pseudo-measure, contributing before the next `ω`. The `log M` factor in `(M/2) log₂ M` is the
number of levels of the tree; the budget argument of §3.2.72 is the count of Haar coefficients per level against `ω`'s per level.

**Parametric conjectures to test (task ΛA) `[C]`.** (Λ1) For `3 ≤ v_2(k+1) = t ≤ K − 3`: `e_k^((0))/(2(1 − ζ^(k+1))² π^(−6))` is a unit whose leading digits
do not depend on `k` or `N`. (Λ2) `K/((1 − i)³ π^(−6))` and `K^((0))/((1 − i)³ π^(−8))` have `N`-independent digit strings (against the alternative
normalisation `2(1−i)π^(−6)`, same valuation, different unit). (Λ3) For fixed odd `x`, `V_x/((1 − i) π^(−2))` has an `N`-independent string, the
expansion of `t^x(i + t^x)/((1 − t^x)(1 + t^(2x)))·s²/ω`. (Λ4) The second-block rows: `(K − Σ_(x∈F) V_x)/2 (mod 2)` on `L_(2M)` as a function of the
Haar data of `F`, is `F_2`-affine in the Haar coefficients at the levels `≥ 2`, with rows given by the second Witt coordinates of the same
pseudo-measures. If (Λ1)–(Λ3) hold, the sign-free skeleton of the whole flag is a finite list of fixed elements of `Λ[1/s]`, and the
inconsistency lemma becomes a statement about fixed elements. The prize is not proved.

### 3.2.90 EL4 measured: the in-class cancellation uses every level of the twist tree (the full Hasse ruler), the lone top term and the lower classes share an `N`-independent prefix of `M/4 − 2` digits, and the tails are rational functions of `s` (periodic digit strings): the Λ-adic picture of §3.2.89 confirmed in the pieces `[T]` + `[D]`

**Measured (scratch `el4/`), exact in `Z[ζ_N]` `[T]`.** `K_1 + Σ_(l ≤ m−2) 2q_l S_l` has valuation exactly `9M/4 − 8`, so the `S`-form of §3.2.88 is
sharp. (C2) `D := Σ_(t ≤ K−4) K_1^((t)) + 2q_(M/4) S_(M/4)` has `v = 3M/2 − 8` with digits `111111111111` (`N ≥ 256`); the lone term and the lower-class
sum both sit at `5M/4 − 6` and agree on exactly `M/4 − 2` digits (`14, 30, 62`), the shared prefix `11111100 11111111 000000 11111111 00000000 11…`
being `N`-independent. (C1) Inside a class `v_2 l = t`, every subclass `l ≡ c (mod 2^(t+j))` has one valuation, twist pairs merge level by level,
and **the class reaches its final level only at the whole class: all `log₂|L_t|` levels of the binary tree take part** (`N = 256`, `t = 1`: `125
→ 155 → 171 → 179 → 180`; `t = 2`: `124 → 152 → 168 → 178`; `t = 3`: `130 → 154 → 170`); the final levels are `3M/2 − 6 − 2^(t+1)` for `t ≥ 2` and
`3M/2 − 12` for `t = 1`; the leading digits of the class sums are `N`-independent (`10011001`, `11110011`, `11111100`). (3) The first `24` digits of
`T_l` and `S_l` are identical at `N = 256, 512, 1024`, and periodic: `l = 3, 4`: `101101101…` (period `3`), `l = 12`: period `3` for `18` digits then
broken, `l = 1, 2`: `1` then zeros, `l = 5, 6`: `110000011001110010000011`, `l = 7, 8` (`v = 10`): `11111100001010011010100`, `l = 16` (`v = 26`):
`11111100111111111…`.

**Reading `[D]`.** The periodic strings are the expansions of rational functions of `t` (`1/β_3 = (1+s)/(s(1 + s³))`, period `3`), as the
pseudo-measures `1/(1 − (1+s)^x)` must be; the merge-by-merge climb of a class is the Hasse-derivative ruler of §3.2.85 applied to the products
`2q_l S_l` rather than to `1/β_l`, every level contributing; and the `M/4 − 2`-digit agreement between the lone term `l = M/4` and the rest is the
statement that both are specialisations of fixed elements of `Λ[1/s]` that agree modulo `s^(M/4 − 2)·(…)`, the difference being the pole-order
drop from `8` to `6`. Nothing here is a subfamily law: the same three parameters `(μ, a, c)` and the same tree govern every piece. The proofs
of (C1)–(C2) are therefore not class computations but one Λ-adic statement about the fixed elements `u_0, u_K`; task ΛA tests their
existence. The prize is not proved.

### 3.2.91 EP measured, read parametrically: block one is the complete factor alone; the fold recursion `D(N) = v(ω) + φ(D(M))` is the lone lower-middle term `ω·φ(e_(r′)(G_e))` of the pairing and is an identity on the even-flip family at small `N`; the even-flip family attains the global maximum through `N = 256`, so the level-`N` problem contains its own Frobenius pullback; the pairing decomposes along the dyadic classes of the index, and the tops are cancellations between classes; the top's complete factor is rotation-symmetric `[T]` + `[P]` + `[D]`

**Measured (scratch `ep_pairing/`; `≈ 10,700` sections, `N = 32..512`, exact spot checks) `[T]`.** The pairing identity of §3.2.80 and its circle form
hold exactly (`e_r = (1/2π)∫Q_G`, relative error `≤ 5·10^(−14)`). (a) **Fixed-factor scans at `N = 64`:** a random complete factor `A″` gives one
and the same depth for all `2^14` wall factors `G_e` — the levels below `2M − 4` are fixed by `A″` alone — which is the first-block law of §3.2.83
seen from the other side; the canonical and the `20` mirror `A″` reach `64`, their partners at `64` being exactly the level-`32` top half. (b) **The
complete factor of every top section is rotation-symmetric:** `conj(A″) = ±ζ_M^w A″` with `w ∈ {1, M/2 + 1}` (MR's "all odd pair sums equal"), on
`100%` of the tops at `N = 128..512` against `0/2000` random sections; `|F″|` peaks at `M/4`. (c) **The one-factor families (exact maxima by the QT
solver):** `A″` canonical, `G_e` free: `64, 160, 406` at `N = 64, 128, 256` — **the even-flip family alone attains the global maximum through
`N = 256`**; `G_e` canonical, `A″` free: `64, 160, 384`. (d) With `A″` canonical, `depth = M/2 + d_e` on every section at `N = 64` and on `98.5%` at
`N = 128`, `d_e := v_(π_N)(e_(r′)(G_e)) = 2·depth_M(G_e)`; on the tops `d_e = 128, 292, 628` at `N = 128, 256, 512` (the level-`M` top only at `128`;
the level-`M` canonical depth at `512`). (e) **Blocks of the pairing** (`c = v_2(j+1)`, `Π_c := Σ_(v_2(j+1)=c) x_j conj(ζ^j y_(j+1))`): off the tops
`Π_0 = T_even` carries the depth (`95.6%, 99.9%, 100%, 100%`); on the tops the class `c = 1` and the lower-middle term (the top class) always
enter together at `M/2 + d_e` and cancel, and the depth is carried by the lower-middle term alone at `128`, by `Π_0` at `256` (`406`, the odd
classes cancelling to `≥ 408`), by the odd classes at `512` (`880`, `Π_0 ≥ 950`). (f) The class-sum law `v(Λ_2 − Λ_0)` is `≥ 3M/2 − 4` on random
sections (bound `M/2 + 2`) and far below the depth on the tops: the even class sums are not the mechanism of the deep sections.

**Reading in the Λ-adic language of §3.2.89 `[P]` + `[D]`.** Level-`M` objects are Frobenius pullbacks: `π_M = φ(π_N)` up to a unit, so every
level-`M` valuation doubles in `π_N`-units, and the pairing is `e_r(G) = Σ_j φ*(x_j)·t^(−j)·conj(φ*(y_(j+1)))·(unit)`: **the unfold step is one factor
of `t` (the translation by `2π/N`) between two Frobenius pullbacks.** The lower-middle term is `φ*(e_(r′)(G_e))·conj(ζ^(r′) y_(M/4))` with `v(y_(M/4)) =
M/2 = v(ω)`, i.e. **`ω·φ(e_(r′)(G_e))`, and the fold recursion `D(N) = M/2 + 2D(M)` is exactly "this term carries"** — an identity on the whole
even-flip family at `N = 64` and almost all of it at `128`, exact for the global top through `256`, and false from `512` because the other
classes cancel against it (e). So the recursion is not a law of the maximum but a law of one term of the pairing, and the depth of the
tower is `depth = v(ω) + φ(depth one level down)` plus whatever the class cancellations add. (c) says the level-`N` wall problem contains the
level-`M` wall problem through `φ`, with the complete factor canonical: **the escape above the recursion at `256` is made entirely inside the
even flips, i.e. inside the pulled-back lower problem**, which is where the quadratic layer of §3.2.62 lives (the pairing of `φ*(x)` with
`φ*(y^((0)))` is bilinear in the lower flips). (b) says the complete factor of a top is a `w`-twisted reflection-symmetric set, so its
pseudo-measure `λ_(F″)` is a sum of pair terms `1/β_x + 1/β_(w−x) = t^(w−x) β_(2x−w)/(β_x β_(w−x))` and the first block is passed cheaply; (a) is the
first-block law. **Parametric statement of the pairing:** `e_r(G) = Σ_(c ≥ 0) Π_c`, a sum over the dyadic classes of the index `j + 1`, each class a
sub-pairing of fixed pseudo-measures (for canonical factors) with its own `(μ, a, c)` data, the tops being the sections for which the leading
classes cancel; the inconsistency lemma is the statement that the classes `Π_c`, as Λ-elements with Haar coefficients, cannot cancel to
arbitrary order. The data to make this parametric is the `(μ, a, c)` of each `Π_c` for canonical factors (added to task ΛA). The prize is not
proved.

### 3.2.92 ΛA (5) measured: the class pairings of the canonical section are fixed Λ-elements — every class string is `N`-independent, with valuations `5M/2 − 6`, `3M − 12`, `7M/2 − 24`, `7M/2 − 28`, `7M/2 − 12 − 2^(c+1)`, and the top class `3M − 12 = v(ω) + φ(5M′/2 − 6)` settling from `N = 512`; the canonical depth is the even class; on a top section the odd classes are the wall factor's and only the even class sees both factors `[T]` + `[D]`

**Measured (scratch `lam_a5/`, in `Z[X]/(X^M + 1)` modulo `2^64`, digits from `Π_c/2^J (mod 4)`) `[T]`.** For the canonical section, `Π_c := Σ_(v_2(j+1) = c)
x_j conj(ζ^j y_(j+1))`, at `N = 128, 256, 512, 1024` (valuation; `16`-digit string):
`c = 0`: `5M/2 − 6`; `1000001010000000` at all `N` — **the canonical depth is the even class.**
`c = 1`: `3M − 12`; `1111111111110000` at all `N`.
`c = 2`: `7M/2 − 24`; `1100001100001100` at all `N`.
`c = 3`: `7M/2 − 28`; `1111111100001111` from `256`.
`4 ≤ c ≤ K − 4`: `7M/2 − 12 − 2^(c+1)`; `1111111111110000` from each class's first non-top appearance.
Top class `c = K − 3` (the lower-middle term): `3M − 12` for `N ≥ 256` (`160` at `N = 128`, where the level-`64` canonical depth is `64`, not `74`);
string `1111111111110000` from `512`. **For `N ≥ 512` the classes `c = 1` and `K − 3` share valuation and string and cancel by `≥ 16` further
digits.** The only `N`-dependence is at the horizon and in the top class before it settles. One-factor variants on three `406`-sections at
`N = 256`: the odd classes `c = 1..5` depend only on `G_e` to `16` digits (`(top G_e, canonical A″)` matches the full top; `(canonical G_e, top A″)`
matches the canonical table, the full-base theorem again), with valuations `356, 376, 392, 388, 356` against the canonical `372, 424, 420,
404, 372`, `Π_1` and `Π_5` sharing `356` and their string and cancelling; **only `c = 0` sees both factors**: `(canonical G_e, top A″)` keeps `v = 314`
but changes the string from digit `8` (and on one section `Π_0 = 0` exactly), `(top G_e, canonical A″)` reaches `v = 406` with a string differing
from the full top's from digit `8`; on the full top, `depth = 406 = v(Π_0)`, the odd classes cancelling among themselves above it.

**Reading `[D]`.** (1) **The picture of §3.2.89 holds for the class pairings:** each `Π_c` of the canonical section is a fixed element of `Λ[1/s]`
times the level's `ω`-powers, and its valuation is `μM + a·M/2 − c′`: `Π_0 = (2, 1, 6)`, `Π_1 = (3, 0, 12)` or `(2, 2, 12)`, `Π_c = (3, 1, 12 + 2^(c+1))` for
`c ≥ 3` — a pole order `12 + v(ω_(c+1))`, i.e. **`Π_c ∝ 8·ω·s^(−12)/ω_(c+1)`, a pseudo-measure with poles at the characters of conductor `≤ 2^(c+1)`**
(the class `c` of the index is the conductor `2^(c+1)` of `j + 1`); `c = 2` is off this pattern by `4` and should be understood. (2) The top class
is `ω·φ(e_(r′)(G_e^((0))))` with `v = M/2 + 2(5M′/2 − 6) = 3M − 12` — the fold recursion applied to the lower canonical law, confirming the
Frobenius pullback reading of §3.2.91 and explaining the horizon exception at `N = 128` (the lower canonical law fails at `N = 64`). (3) The
canonical record is `Σ_c Π_c` with `Π_0` shallowest: the canonical law `5M/2 − 6` is the even class alone, consistent with EL's "`2C_r` alone"
and with `K = ω³ s^(−6) u_K` (`Π_0/2`). (4) On a top section the wall factor changes every odd class and the complete factor only the even
one, so the two factors act on disjoint parts of the class decomposition except at `c = 0`: **the inconsistency lemma for the pairing is a
statement about the even class `Π_0(G_e, A″)`, bilinear in the two factors, against the odd classes, which are functions of the wall factor
alone** — a cleaner object than the Boolean quadratic of (D3). The prize is not proved.

### 3.2.93 Formulas that are identical elsewhere: Lee–Yang partition functions and Fisher/Loschmidt zeros, spectral factorisation and zero flipping, the Dirichlet kernel and array factors, the Cayley transform `S = (1+iK)/(1−iK)` and CDD factors, the fermion/boson Newton identities and the TBA kernel, the vanishing supertrace and spin structures (R/NS), the doubling map `x ↦ x² − 2` as transfer-matrix period doubling, and the dyadic tree as the Bruhat–Tits tree `[D]`

A dictionary of places where the same algebra appears. Each line names the identical formula, then what it buys or does not buy.

1. **Lee–Yang.** `P_G(X) = Π_(g∈G)(1 + gX)` is the grand partition function `Ξ(z)` of a hard-core system whose Lee–Yang zeros `−1/g` lie on the
unit circle; the records `e_k` are the canonical partition functions `Z_k`; reciprocity `e_(M−2−a) = ±conj(e_a)` is the self-inversiveness that
unit-circle zeros force. With `g = ζ^j`, `Π_(j<M)(1 + ζ^j X) = (−X; ζ)_M` is the `q`-Pochhammer symbol and `e_k(A_0) = ζ^(k(k−1)/2)[M choose k]_ζ`
is the partition function of `k` free fermions in `M` equally spaced levels at the imaginary inverse temperature `β ε_0 = −2πi/N`: a Loschmidt
amplitude, whose zeros are the Fisher zeros of a dynamical quantum phase transition. `(K1)` says that for these sign-twisted
free-fermion systems the `r`-particle canonical partition function never vanishes. Jensen's formula `∫ log|P_G| dθ = 0` (Mahler measure `1`) is
the zero free energy averaged over the imaginary field; the product formula then says `Σ_k log|e_r(G^k)|² ≥ depth·log 2`: **`2`-adic depth is
archimedean largeness of the record averaged over the Galois orbit.** Buys intuition and the self-inversive/Cohn literature; no theorem there
gives a nonvanishing middle coefficient (`X² + 1` is a counterexample in general).

2. **Spectral factorisation, phase retrieval, filter banks.** `P(X) = E(X²) + X·O(X²)` is the polyphase decomposition and `P(X)P(−X) = E(X²)² −
X²O(X²)² = Φ(X²)` is the product-filter identity of two-band filter banks; the `2^(M−2)` sections are **all spectral factors of one product
filter**, obtained from each other by flipping zeros to their antipodes, exactly as the phase-retrieval ambiguities flip zeros `z ↦ 1/conj z`
(Walther, Akutowicz; Smith–Barnwell, Daubechies' extremal-phase versus least-asymmetric factors). The flips of this note are zero flipping,
and the middle record is the middle tap of the factor. Buys the vocabulary (minimum-phase factor = canonical section) and the knowledge that
the ambiguity is combinatorial, not continuous; the filter-bank literature does not study `2`-adic depth of taps.

3. **Diffraction and antennas.** `Q_G(θ)Q_G(θ+π) = −sin(Mθ)/sin(2θ) = Σ_(k<M/2) e^(i(4k−M+2)θ)` is the array factor of a half-grating (a Dirichlet
kernel); the one unit `γ_0 = Σ_(j<a) ζ^j = [a]_ζ` is the array factor of a uniform linear array of `a = 3M/2 + 1` elements, i.e. a `q`-integer at a
root of unity (and `|[n]_ζ|` is the quantum dimension of `SU(2)_(N−2)`); the Cayley units `u_l = i cot(πl/N)` are the kernel of the discrete
Hilbert transform on `Z/N`. The sections are the "pupil functions" whose half-turn autocorrelation is the fixed grating pattern.

4. **Scattering.** `u_l = (1 + ζ^l)/(1 − ζ^l)` is the Cayley transform `S = (1 + iK)/(1 − iK)` between a unitary `S` and a Hermitian `K`: `u_l = i/K` for
the phase shift `πl/N`. The Cayley factors `(1 − ζ^aX)/(1 + ζ^aX)` are CDD factors, `c(X)c(−X) = 1` is unitarity under `X ↦ −X`, the Pell
relation `Q(θ)Q(θ+π) = kernel` is a crossing relation at half the period, and Newton's identity `X d/dX log P_G = 𝒫(X)` says the power-sum
series is the TBA kernel (the logarithmic derivative of the `S`-matrix). Newton's identities themselves are the fermion/boson correspondence:
`Π(1 + gX)` is the fermionic, `Π(1 − gX)^(−1)` the bosonic partition function of one spectrum, `p_m` its single-particle partition function at
inverse temperature `m`, and the odd exponential `exp(Σ_(m odd) p_m X^m/m) = √(Z_F(X)/Z_F(−X))` is the square root of the ratio of the two
spin-structure sectors.

5. **Spin structures, R/NS, Kasteleyn.** The fold `z ↦ z²` is the double cover; a complete section is a splitting of `{±1} → μ_(2M) → μ_M`, the
lattice version of a spin structure on the circle, with the carry `(−1)^(κ)` as its cocycle (§3.2.85); the half-turn `ι` separates the periodic
(Ramond) from the antiperiodic (Neveu–Schwarz) sector, and the energy identity `Σ_a (−1)^a |e_a|² = 0` is a **vanishing supertrace** with
`(−1)^F` the particle-number parity: every section has equal weight in the two sectors. The norm `Res(T^M + 1, Q̄) = Π_(k odd) |e_r(G^k)|²` is a
product over the NS momenta, and the tower factorisation of the circulant determinant is the iterated R/NS split, as in Kasteleyn's
four-Pfaffian formula and the Jacobi identity among the theta functions `θ_3⁴ = θ_2⁴ + θ_4⁴`, a Pell relation among spin structures.

6. **The doubling map.** On the real subfield coordinate `Δ = ζ + ζ^(−1) = 2cos θ` the fold is `Δ ↦ Δ² − 2`: the Chebyshev map, the period-doubling
of a unimodular transfer matrix (`Tr T² = (Tr T)² − 2`), and the conjugate of the logistic map at full chaos. Archimedeanly it is maximally
chaotic (Lyapunov exponent `log 2`, the dyadic angles equidistribute, the Lee–Yang zeros spread); `2`-adically it is the Frobenius `φ(s) = s² +
2s`, superattracting at the trivial character (`φ ≡ s² (mod 2)`), and every point of the tower converges to `1`. **The same map is the most
expanding on the circle and the most contracting at the ramified prime; the product formula is the balance between the two,** and the
tower `μ_(2^K)` is the preimage tree of the fixed point (dyadic external angles land at tips, odd-denominator angles at periodic points: the
ramified/unramified split of the Mandelbrot set's angles mirrors depth versus collisions at odd primes).

7. **The dyadic tree.** The tree of residue classes of exponents, on which the Haar expansion of the flip set lives, is the Bruhat–Tits tree of
`Q_2`, the bulk of `p`-adic AdS (Gubser–Knaute–Parikh–Samberg–Witaszczyk); the depth of a section is how far into the bulk its first nonzero
Haar coefficient sits, and the Iwasawa algebra `Λ` with its pseudo-measures is the ring of functions on the boundary. The adelic product
formula of `p`-adic string amplitudes (Freund–Witten) is the same product formula that ties the `2`-adic depth to the archimedean sizes.

8. **Artin–Schreier and Arf.** The first-block readout `λ ↦ λ² + λ` is the Artin–Schreier map, whose quadratic refinement is the Arf invariant
that classifies spin structures; the floor digit `|F_o| (mod 2)` is the Arf-type `Z/2` index of the odd rung.

None of these identifications proves anything by itself; items 2, 4 and 5 are the same algebra and supply exact vocabulary (spectral factors,
CDD factors, R/NS sectors), item 1 supplies the physical meaning of the record, item 6 explains why `2` and why the smooth domain, and item 7 is
the setting in which the `Λ`-adic mechanism of §3.2.89 is a boundary–bulk statement. The prize is not proved.

### 3.2.94 Ledger of the session 2026-10-24/25 (§3.2.73–3.2.93): what is proved, what is measured, what is retracted, what is identified; and whether black-hole and holographic physics help `[P]`/`[T]`/`[X]`/`[D]`

**Proved `[P]`.** (1) One-unit calculus: `p_1(G) = (1 − i)γ_F`, `γ_F = γ_0 − (1+i)p_1(F)` a unit, `γ_0 = (1 − ζ^(3M/2+1))/(1 − ζ) = [3M/2 + 1]_ζ` a cyclotomic
unit; every record is a universal polynomial in the odd conjugates of `γ_F` (§3.2.73, 79). (2) Frobenius law: `σ_m(γ_0) − γ_0 = ζ(1+i)(ζ^(m−1) −
1)/((1−ζ^m)(1−ζ))` for `m ≡ 1 (4)`, `conj γ_0 = iγ_0`, and `conj(γ_F) − iγ_F = −(1−i)Σ_(a∈F)θ_a`, zero iff `F = −F` (§3.2.79). (3) Pell and reciprocity;
`e_r` real iff `|F|` odd; the energy identity `|e_r|² = 2Σ_(a<r)(−1)^a|e_a|²`; every depth is even (§3.2.73, 83). (4) The pairing form `e_r(G) =
iΠ(A″)ζ^(−1)Σ_j e_j(G_e)conj(ζ^j e_(j+1)(A″))` and the circle form `Q_G = ζ_8 Q_(G_e)(θ)Q_(A″)(θ + 2π/N)` (§3.2.80). (5) The lattice is the cube plus
universal perturbations: a move by `2` changes the record by the doubled-defect column, `≡ (i + ζ^(2a))[n]_(ζ^(4a))`, sign-free (§3.2.77). (6)
Newton in Frobenius form; `v(Λ_2 − Λ_0) ≥ M/2 + 2`, running law `v(Δ_k) ≥ M/2` with equality at `k ≡ 3 (8)`; `v(γ_F² − i) = M/2` (§3.2.80, 81). (7) The
carry: `v(K) ≥ M/2 − 1`, then `≥ M/2`, then the skeleton `K^((0)) = M/8 + (1−i)𝔅_ζ` with `v(𝔅_ζ) = M − 8`, i.e. `v(K^((0))) = 3M/2 − 8` (`N ≥ 64`), by the
Frobenius-twist recursion `(B_4 + B_3)(m) = s^(m/2)(B_4 + B_3)(m/2)` (§3.2.81–83, 85). (8) Columns: odd `x` exact modulo `π^(M−2)`, `2 (mod 4)` exact
modulo `π^M`, `4 | x` zero modulo `π^(3M/4)` (§3.2.82, 86). (9) The affine range: the depth sets form one affine flag below `5M/2 − 3` (§3.2.81). (10)
The first-block Artin–Schreier law `depth = 3M/2 + ord_s(λ_F² + λ_F)`, `λ_F = Σ_(x∈F_o)1/(1+t^x)`, with empty kernel, and the rank law of (D1)
from the two symmetries of `1/β_x` (§3.2.83, 87). (11) Half of P(M): depth exactly `3M/2 − 2` iff the complete factor has odd flip parity (§3.2.81).
(12) The class-sum law and the mechanism of the `160 → 158` drop (§3.2.76).

**Measured `[T]`.** Exact tops `64, 160, 406, 880`; affine top hulls; no cubic digit; last block from `3M` in steps of `4` (§3.2.74). Canonical law
`v(K) = 3M/2 − 6` with the digit strings of `K^((0))`, `K_1`, their sum, and `K_2` at `3M/2 + M/2 − 8` (§3.2.86, 88). The canonical recursion carried
by one piece per rung, the middle by `2C_r` (§3.2.84). `ord_s 𝔟_M = M − 8`, `ord(B_(j+1) + B_j) = m − 6 − 2⌊j/2⌋` (§3.2.84, 86). The class pairings of
the canonical section as fixed elements with valuations `5M/2 − 6`, `3M − 12`, `7M/2 − 24`, `7M/2 − 12 − 2^(c+1)`, top class `3M − 12` (§3.2.92). The
recursive energy law `v(W_0) = v(W_1) = 2v(e_(M/4−1))` above `2M − 4` (§3.2.76). The even-flip family attains the global maximum through `256`;
the top's complete factor is rotation-symmetric; the fold recursion is the lone lower-middle term (§3.2.91). No lattice zero and no lattice
depth above the cube top to `N = 512` (§3.2.75–77).

**Retracted `[X]`.** The fixed-point law `D(N) = M/2 + 2D(M)` as the law of the maximum (fails at `512`; it is one term of the pairing, §3.2.74,
91). The stratum-by-stratum energy descent (the cancellation is global, §3.2.84). The reading of the small-`N` lattice scans as a test of the
Boolean constraint (automatic below `2M` and `3M`, §3.2.75–76). `v(K^((0))) ≥ 3M/4 − 1`, `≥ M − 2` as the best bounds (superseded by the exact
`3M/2 − 8`).

**Identified `[D]`.** The Λ-adic mechanism: `Λ = Z_2[[s]]`, depth `= μM + a·M/2 − c`, fold `= φ`, Galois `= Γ`, constants `=` pole orders, rulers `=`
Hasse gains, flip set `=` Haar coefficients times Mazur–Coleman pseudo-measures, readout `=` Artin–Schreier then Witt carries (§3.2.89); the
smooth-domain form (sections as real trigonometric polynomials with a fixed crossing kernel) and the moduli of kernels with the fold-norm
(§3.2.78); the bra-ket, spin-cover and McKay readings (§3.2.85); the dictionary of identical formulas (§3.2.93). **Open:** the inconsistency
lemma beyond the first block, in its sharpest form the bilinear even class `Π_0(G_e, A″)` against the wall factor's odd classes (§3.2.92).

**Do black holes and the holographic universe help? `[D]`.** As tools, no; as the right counting, partly. (a) *The entropy bound is the digit
budget.* On the dyadic tree (the Bruhat–Tits bulk), the flip set has `M/2^(j+1)` bits at level `j`, shrinking inward, and the data say that
balancing one more level buys about `M/2` digits (one `ω`). A holographic-type bound "depth `≤ M/2 ×` (number of levels) `+ O(M)`" is exactly
the budget `(M/2) log₂ M + O(M)` the tops obey; what it needs is the arithmetic statement that no level can be bought twice, which is the
inconsistency lemma itself. Physics names the inequality; it does not prove it. (b) *Scrambling.* The fold is the doubling map with Lyapunov
exponent `log 2`; the tower height `log₂ M` is its scrambling time for `M` bits, and the budget reads "half the bits times the scrambling time".
This is a consistent picture of why the maximal depth is `Θ(M log M)`, not a mechanism for a proof. (c) *Bulk reconstruction.* The record's
digits at depth `d` are a boundary observable determined by the Haar coefficients up to level `≈ 2d/M`; the inconsistency lemma says the
carry's fixed unit is not in the "code subspace" generated by the bulk operators of the available levels. The `p`-adic holographic codes
(Heydeman–Marcolli–Saberi–Stoica) give exact tensor-network statements on this very tree, and the quadratic layer is a bulk interaction;
if any transfer is possible it is here, as a statement that free bulk fields on the Bruhat–Tits tree give the linear budget and interactions
add `O(1)` per level. (d) *Black-hole thermodynamics proper* (Hawking, Page curve, area laws of horizons) has no counterpart here: there is no
horizon, no thermal state, and the "temperature" of the Lee–Yang reading is imaginary. The prize is not proved.

### 3.2.95 ΛA measured: the normalised skeleton, ladder and columns are fixed elements (`200` digits), and the data sharpen the mechanism — the base field is `Q_2(i)`, the uniformiser is `ϖ = 1 − i`, every sign-free object is `f(π_N)` for a fixed `f = ϖ^a s^(−c)·u(s) + ϖ^(a+1)(…)` in `Z_2[i][[s]][1/s]`, and depth `= a·M/2 − c`; the ladder's unit depends on `t` only through `ω_t`, entering at digit `2^t`; Λ4 was mis-specified (block two is affine only below relative position `M/2 − 3`) `[T]` + `[P]` + `[D]`

**Measured (scratch `lam_a/`, exact, Teichmüller digits) `[T]`.** (Λ2) `K^((0))/((1 − i)³ π^(−8)) = 11000000 11000000 11000000 00000000…` at every
`N`, agreeing on `112` digits between `256` and `512` and on all `200` between `512` and `1024`; the alternative normaliser `2(1 − i)` breaks at
`M/2`. `K/((1−i)³π^(−6))` is `N`-independent on exactly `M/2 − 2` digits (`11111100 11111111 00000011 111111…`), the dependence entering through the
tail of `K_1`. (Λ1) `e_k^((0))/(2 ω_t² π^(−6))`, `t = v_2(k+1)`, is a unit whose string depends only on `t`, the same for every `k` with that `t` and for
`N = 256, 512`: `t = 3`: `11111100 00101001 10101000 11110010`; `t = 4`: `11111100 11111111 11111111 00101001`; `t = 5, 6`: `11111100 11111111 00000011
11111100`, identical to `K`'s normalised string. **The `t`-dependence enters exactly at digit `2^t`** (`8` for `t = 3`, `16` for `t = 4`), so the unit is
`U(s, ω_t)` with `ω_t` of valuation `2^t`, and `ω_t` (not `1 − ζ^(k+1)`) is the right normaliser. `t = 2` has pole order `8`, a different unit. (Λ3) For odd
`x`, `V_x/((1−i)π^(−2))` equals the `F_2((s))`-element `s² t^x/β_x²` on all `32` digits at `N = 256..1024`; the `2 (mod 4)` columns `V_x/(2π^(−4))` have fixed
strings (`x = 2`: `101` then zeros). (Λ4) A global affine model for all `M` digits of block two on `385` and `619` sections of depth `≥ 2M` fails
(`0` held-out hits, rank jumps of `10` and `18`).

**The sharpened mechanism `[P]` + `[D]`.** The tower `Q_2(ζ_N)` is the cyclotomic `Z_2`-extension of `Q_2(i)`, totally ramified of index `e = M/2`,
with uniformiser `ϖ = 1 − i` of the base and `2 = −iϖ²`. Every sign-free object measured is the specialisation at `s = π_N` of a fixed element
`f = Σ_(a ≥ a_0) ϖ^a f_a(s)`, `f_a ∈ s^(−c_a) Z_2[[s]]`, and
**`depth = v_(π_N)(f(π_N)) = e·a_0 − c_(a_0) = a_0·M/2 − c_(a_0)`:** the base-field valuation times the ramification index, minus the pole order
in the tower variable. The earlier triple `(μ, a, c)` collapses to the pair `(a, c)` with `2^μ ω^a ↦ ϖ^(2μ+a)`: floor `ϖ³s^(−2)`, odd column
`ϖ s^(−2)`, `2 (mod 4)` column `ϖ² s^(−4)`, canonical middle `ϖ⁵ s^(−6)`, carry `K = ϖ³ s^(−6) u_K + ϖ⁴ s^(−8) u_4 + …` (the `ϖ⁴` term is the
`N`-dependence at relative position `M/2 − 2`), skeleton `K^((0)) = ϖ³ s^(−8) u_0` exactly, ladder `e_k^((0)) = ϖ² ω_t² s^(−6) U(s, ω_t)` for `3 ≤ t ≤
K − 3` with `ω_t = 1 − ζ^(2^t)` the level-`t` augmentation element and `U(s, 0) = u_K`. The **blocks are ϖ-adic, of length `M/2`,** which is the fine
layer spacing seen in the flip expansion since §3.2.65; the residue field is `F_2` and the first ϖ-block's readout is the Artin–Schreier map.
The fold is still `φ`; the Galois group `Γ = 1 + 4Z_2` acts on `s`, and `σ_(−1)` (conjugation) acts on the base by `ϖ ↦ conj ϖ = 1 + i = iϖ`.

**Λ4 corrected `[P]`.** By §3.2.81 (Theorem 3) block two is affine on `L_(2M)` only at relative positions `< M/2 − 3`, in the ϖ-adic reading the
first half of the third ϖ-block; beyond, it is quadratic with the canonical divided differences `Ψ(a,b) (mod 2)` as kernel. The global affine
fit over all `M` digits had to fail. The test to run is: digits at relative positions `< M/2 − 3` affine in `τ` (rows the second Witt coordinates
of the column pseudo-measures), and digits beyond fitted by `Y_0 + Σ τ_a ρ_a + Σ_(a<b) τ_a τ_b Ψ̄(a,b)` with `Ψ̄` known and only `ρ_a` free.

**What this gives `[D]`.** The sign-free skeleton of the flag is a finite list of fixed elements of `Z_2[i][[s]][1/s]`, each known by two integers
and a unit; the canonical law is the statement `K = ϖ³ s^(−6)·(unit)`, now a question about the first two coefficients of the fixed series
`f_3 = s^(−8)(u_0 + u_1′)` of the carry. The conjecture `(K1)` is a non-degeneracy between these fixed elements and the ϖ-adic Haar expansion
of the flip set; the natural inductive variable is the ϖ-block. The prize is not proved.

### 3.2.96 The closing proof, backtracked a second time (2026-10-25): the architecture is a budget over the ϖ-rungs — depth `≤ Σ_j (bits of rung j) × (digits per condition at rung j) + O(M)` — and it rests on three lemmas, of which the base is trivial, block one is proved up to a Lucas recursion, and the run lemma beyond block one is the single missing statement `[P]`/`[T]`/`[D]`

**Do I see it?** The shape, yes; the proof, no. Everything measured since §3.2.68 fits one architecture, and the architecture reduces `(K1)` at
the wall-middle index to one lemma about fixed elements. What follows is the backtrack from the target to that lemma.

**Target.** `a_r(F) ≠ 0` for every wall section, equivalently `depth(F) < ∞`; the data say `depth ≤ (M/2)log₂M + O(M)` with exact tops `64, 160,
406, 880`.

**The budget (elementary, given the lemmas) `[P]`.** The flips split into rungs `j = 0, …, K − 3` (`x` with `v_2 x = j`), rung `j` having `b_j =
M/2^(j+1)` bits. The depth sets form a tree of pieces (affine below `5M/2 − 3`, Dickson-reduced above, §3.2.74, 81); a digit on a piece is
*free* (identically `0`), *terminal* (identically `1`) or a *split* (an affine or quadratic condition, which cuts the piece's size by a factor
`≤ 3/4`). Suppose the **run lemma**: *on every piece, between two consecutive non-free digits, and before the terminal digit, there are fewer
than `W_j = 4·2^j` free digits, where `j` is the lowest rung with free bits on the piece.* Then every digit of depth is paid for by a condition on
some rung at the rate of at most `W_j` digits per condition, a rung has at most `b_j` independent conditions (and at most `log_(4/3) 2 · b_j`
quadratic ones), so
`depth ≤ Σ_j b_j·W_j + O(W_(K−3)) = Σ_j (M/2^(j+1))·4·2^j + O(M) = 2M(K − 2) + O(M)`,
finite, of the measured order `M log₂ M`, and four times the measured constant (the true rate is one condition per `4·2^j` digits only in the
pair-sum regime). The base of the tree is sign-free: once every rung is spent the digits are those of a canonical record of a set in `μ_8` or
`μ_16`, nonzero (§3.2.53). So **`(K1)` at this index follows from the run lemma.**

**Block one (ϖ-order `1`, depth `< 2M − 4`) — proved, equality a Lucas recursion `[P]` + `[T]`.** The digits are the coefficients of the
Artin–Schreier image `λ_F² + λ_F`, `λ_F = Σ_(x∈F_o) 1/β_x`, linear in the odd flips, with constants zero (§3.2.83, 86). The rows are the coefficient
vectors of `1/β_x`, which depend only on `±x (mod 2^j)` to order `2^j − 3` (§3.2.87): this is the run lemma for rung `0` in block one with `W_0 = 4`
*as an upper bound on the rank*; the run lemma proper needs the equality, i.e. that the `2^(j−2)` class vectors are independent. By the twist
identity `1/β_(x+2^(j−1)) = 1/β_x + s^(2^(j−1)) t^x/β_x² + …` the new rows at level `j` are, to leading order, the coefficient vectors of the
Artin–Schreier images `t^x/β_x² = (1/β_x)² + 1/β_x` of the level-`(j−1)` rows, shifted by `2^(j−1)`: **the rank at level `j` is the rank at level
`j − 1` plus the rank of the Frobenius-plus-identity image of the level-`(j−1)` family**, a Sierpiński-type recursion in which independence
propagates if the map `v ↦ v² + v` (coefficientwise Frobenius plus identity on `F_2((s))`) is injective on the span modulo constants, which it
is since its kernel is `F_2`. Writing this out is the next theorem; it closes block one.

**Order `2` — explicit, non-degeneracy open `[P]` + `[D]`.** On `L_(2M)` the digits at relative positions `< M/2 − 3` are affine in the flips with
rows the second Witt coordinates `ψ_x` of the odd columns (explicit: `Σ_(k ≡ 0 (4)) h_(r−1−k)(1,i,ζ^x) c_k`, §3.2.86), the `2 (mod 4)` columns
(`ϖ² s^(−4)`, fixed strings, §3.2.95), and the pair terms `iϖ V_x` for `{x, x + M/2} ⊂ F`; beyond, quadratic with the known kernel `q_(b−a) φ_a`
(the divided differences `Ψ`). The run lemma here is the statement that these fixed elements, read in windows of `4·2^j` digits, keep producing
new conditions while rung-`j` bits remain. Task ΛB tests the affine part; the non-degeneracy is not proved.

**Order `3` — the carry, and why free runs exist `[P]` + `[T]`.** `K = ϖ³ s^(−6) u_K + ϖ⁴ s^(−8) u_4 + …` with the skeleton `ϖ³ s^(−8) u_0` proved
(§3.2.85) and the canonical law `3M/2 − 6` measured as the two-digit cancellation `K^((0)) + K_1` (§3.2.88). In the window `K ≡ Σ_(k∈K_0) V_k` with
`K_0 = {k ≡ 3 (4), k ≤ r}` (§3.2.52): **the carry is the order-`3` residual of a balanced column sum**, which is why its digits are consistent with
the row relations and the pair-sum regime has three free digits in four. The terminal digit of a piece is the first digit at which this residual
is not reproduced by the rows still available; since the rows of rung `j` are Frobenius pullbacks supported on positions `≡ 0 (mod 2^j)` while
the residual's string (`11111100 11111111 00000011 …`) is dense, a piece on which rungs `< j` are spent terminates within `2^j` digits unless the
residual is itself a rung-`j` combination. This is the content of the run lemma at orders `≥ 3`.

**Orders `≥ 4`.** Higher Witt coordinates of the columns and the `ϖ^(≥4)` terms of the carry: fixed elements in principle (§3.2.95), none
written out.

**The pairing view.** Block one is the complete factor alone; half of `P(M)` is proved (odd flip parity of the complete factor gives the floor,
§3.2.81); the single bilinear piece is the even class `Π_0(G_e, A″)`, the odd classes being the wall factor's (§3.2.92); the fold recursion is the
top class (§3.2.91). The run lemma in this view: the even class cannot track the odd classes' cancellations beyond `W_j` digits per condition.

**The one lemma, parametrically `[D]`.** *Run lemma.* Let `𝒫` be the family of fixed elements of `Z_2[i][[s]][1/s]` consisting of the column
pseudo-measures and their Witt coordinates, `φ^j` their Frobenius pullbacks (rung `j`), and `u_K` the carry's unit. On any affine piece of the
flag on which rung `j` is the lowest rung with free bits, among any `4·2^j` consecutive digits of `a_r` restricted to the piece, at least one is a
split or terminal. Equivalently: *no element of the `F_2`-span of the rung-`≥ j` digit rows with Boolean coefficients agrees with the carry's
residual on `4·2^j` consecutive digits unless it agrees identically.* It is a non-degeneracy of a fixed family against a fixed unit, local in
windows, uniform in `N` because every object in it is a fixed element; it is proved in block one modulo the Lucas recursion above, measured at
every rung in the pair-sum regime (§3.2.50–51, 56, 74), and open at orders `≥ 2`.

**Status.** Proved: the reduction of `(K1)` to the run lemma via the budget; block one; the skeleton of the carry; the fixed-element structure of
every sign-free object. Measured: the canonical law, the tops, the pieces, the windows. Missing: the run lemma at ϖ-orders `≥ 2`, and the
Lucas recursion for equality at order `1`. The prize is not proved.

### 3.2.97 ΛB measured: block two is exactly affine once the halving carry is subtracted, and the carry is the digitwise AND of the first-block digit vectors — the record's digits are the binary digits of integer linear forms `n_p(τ) = Σ_x τ_x d_x(p)` with carries displaced by `M`, a generalised Kummer carry count; the quadratic layer of (D3) is `C(n_p, 2) + Ψ̄` in closed form `[T]` + `[P]` + `[D]`

**Measured (scratch `lam_b/`, `385` and `619` sections of depth `≥ 2M` at `N = 128, 256`, exact) `[T]`.** (1) Restricted to relative positions
`p < M/2 − 3`, `Y(F) := (K − Σ_(x∈F) V_x)/2 (mod 2)` is affine in the flips: `rank[1|τ] = rank[1|τ|Y] = 53, 109`, held-out exact `193/193`, `310/310`;
the untruncated `Y` first breaks at `p = M/2 − 2`, as Theorem 3 of §3.2.81 says. (2) With the canonical `Ψ̄` as kernel the quadratic model fails
(`Ψ̄` is the kernel of `a_r/4`, not of `Y`: `a_r/4 ≡ Y + Σ_(x<y∈F) Ψ̄(x,y) (mod 2)`, checked). **The kernel of `Y` is the carry of halving:** writing
`V_x = T_x + 2W_x` with `T_x` the first-block digit polynomial (Teichmüller digits), and likewise `K = T_K + 2W_K`, on depth `≥ 2M`
`Y(F) = digits(W_K + Σ_(x∈F) W_x) + Σ_(x<y∈F) (d_x ∧ d_y) (mod 2)`,
`d_x` the digit vector of `T_x`, `∧` the digitwise AND; this reproduces `Y` **with no fitting** on `385/385` and `619/619` sections at all `M`
digits, and as a fit has `rank = rank[1|τ]` with every held-out section exact. `C(x,y) = d_x ∧ d_y` has order `≥ M/2 − 2`, which is the affine
threshold. (3) The block-two row is `Y_x = W_x (mod 2)`; the digits of `V_x` at positions `M..2M − 1` are those of `π^M ε W_x` (`ε = 2/π^M`), agreeing
with `W_x` to `M − 4` (`x = 1`) and about `M/2 + 2` digits; `V_x − (1 − i)π^(−2)u_x` has valuation `M − 3` for the truncated `u_x`, and `u′_1` is
`N`-independent from `256` (`101` then zeros); `η = π^M/2 ≡ 1 (mod π^16)` at every `N` tested.

**Reading `[P]` + `[D]`.** In `Z_2[ζ_N]` with Teichmüller digits `{0, 1}`, `1 + 1 = 2 = π^M·ε` with `ε ≡ 1 (mod π^16)`: **addition is binary addition
whose carries are displaced by `M` positions.** Hence for a sum of several digit-expanded elements the block-`k` digit at position `p` is the
`k`-th binary digit of the integer count of ones at position `p` (plus the summands' own block-`k` digits and the carries of carries). With
`n_p(τ) := Σ_(x∈F) d_x(p) ∈ Z`, a `Z`-linear form in the flip indicator whose coefficient matrix `D = (d_x(p))` is the fixed `0/1` matrix of the
first-block digits of the column pseudo-measures `s² t^x/β_x²` (§3.2.95), and `d_K` the carry's digits:
block one at `p`: `d_K(p) + n_p (mod 2)` — the Artin–Schreier law; block two at `p`: `w_K(p) + Σ_x τ_x w_x(p) + ⌊n_p/2⌋ (mod 2)` for `Y`, and the record
adds `Σ_(x<y) τ_xτ_y Ψ̄(x,y)(p)`. So **the Boolean quadratic of (D3) is `C(n_p(τ), 2) + Σ τ_xτ_y Ψ̄(x,y)`: the second binary digit of an integer linear
form plus the divided difference of the pseudo-measure, `Ψ̄(x,y) = (φ_x t^y + φ_y t^x)/(t^x + t^y)` with `φ_x = t^x/β_x²`,** both in closed form. The
depth is a **generalised Kummer carry count** (Kummer: `v_2 C(n,k)` = number of carries in `n − k + k`): the record vanishes to block `k` iff the
first `k` binary digits of all the integer forms `n_p(τ)`, corrected by the fixed Witt coordinates and the divided differences, are matched by
the carry's digits. This is the fibre-distribution form of §3.2.32 (sheet differences `≡ 0 (mod 2^j)`) transported from the power basis to the
digit basis, with the rows now explicit and `N`-independent. The ring is `Z_2[i][[s]]` with its displaced-carry digit arithmetic, not
`W(F_2[[s]])`: the carry is positionwise, not a convolution, because `π^M = 2ε`.

**For the run lemma `[D]`.** Everything beyond block one is now a statement about the fixed `0/1` matrix `D` (rows indexed by positions, with the
Frobenius structure `d_(2x)(2p) = d_x(p)` across rungs), the fixed vectors `w_x`, `w_K`, `d_K`, and the fixed kernel `Ψ̄`: the integer forms
`n_p(τ)` over the cube and their binary digits. The run lemma asks that the binary digits of `Dτ` cannot track the carry's digit string for
`4·2^j` consecutive positions on a piece with rung-`j` bits free. Task ΛC: the matrix `D` in closed form (its rank profile by windows, which is
the rank law), and the depth of random and top sections recomputed from `(D, w, d_K, Ψ̄)` alone through block three, to certify that no further
ingredient exists below `3M`. The prize is not proved.

### 3.2.98 The general case, stated without subfamilies: `(K1)` for every `N = 2^K`, every pair-free `G` and every `r` is "no fold-injective set has a fibre-uniform `r`-product distribution"; the general mechanism in three parametric statements valid for every base and index; the one idea at that level — the Frobenius-defect expansion — and what it would have to deliver `[P]` + `[D]`

**The general statement `[P]`.** For `N = p^K`, `Z[μ_N]/(fibre norm) = Z[ζ_N]` and the only vanishing sums of `N`-th roots of unity with integer
multiplicities are the fibre-uniform ones (Lam–Leung for prime powers; for `p = 2`: antipodally balanced). Hence, for a pair-free (fold-injective)
`G` and any `r`, with `c_j(G, r) := #{S ⊂ G : |S| = r, Π_(s∈S) s = ζ^j}`:
**`e_r(G) = 0` iff the multiset of `r`-fold products of `G` is uniform on every fibre of `μ_N → μ_(N/p)` (for `p = 2`: `c_j = c_(j+M)` for all `j`).**
`(K1)` in full generality is the statement that a fold-injective set never has a fibre-uniform `r`-product distribution. This is the whole open
problem for all defect numbers, all indices and all levels at once; the wall pair at the middle index is the first case where the fibre
distribution is uniform to depth `Θ(M log M)` without being uniform.

**The general mechanism, parametrically (every base `B̄`, every index `r`, every level) `[P]`.**
(G1) *One element.* `g_1 := p_1(G) = Σ_(g∈G) g`; the even power sums `p_(2m)(G) = p_m(G²)` are fixed by the base alone, and the odd ones are
`σ_m(g_1)`; so **every record is a universal polynomial over `Q(ζ)` in the odd Galois conjugates of `g_1`**, with base-dependent coefficients.
With `A_0 = ζ^(B̄)` canonical and `D̄` the defects, `g_1 = 2/(1 − ζ) − Σ_(d∈D̄) ζ^d − 2p_1(F)`, so **`v_π(g_1) = v_π(Σ_(d∈D̄) ζ^d)` whenever this is
`< M − 1`: the first power sum of a pair-free set has the valuation of its defect sum**, which is `0` for one defect, `M/2 = v(1 + i)` for the wall
pair, `2M/2^j` for a pair inside a coset of `μ_(2^j)` — the open regime of §3.2.44 is exactly "deep defect sum".
(G2) *Frobenius law.* For every odd `m`, `σ_m(g_1) = χ(m)·g_1 + ϱ_m^(B̄) − 2 D_m(F)`, `χ(m) = ±1` for `m ≡ ±1 (mod 4)`, with the sign-free **ruler
elements** `ϱ_m^(B̄) := Σ_(b∈B̄)(ζ^(bm) − χ(m)ζ^b)` (for the wall base these are `(1−i)ρ_m`, `(1+i)ρ′_m` of §3.2.79, of valuation `M + 2^(v_2(m∓1)) − 2`)
and the **Frobenius defects of the flip set** `D_m(F) := Σ_(a∈F) ζ^a (ζ^(a(m−1)) − χ(m))`, which vanish to order `2^(v_2(m−1))` for `m ≡ 1 (4)` and
`2^(v_2 a + 1)` for `m ≡ 3 (4)` by construction (`v(1 − ζ^(a(m−1))) = 2^(v_2(a(m−1)))`). The conjugates of the one element are tied to it by the
ramification filtration; the only freedom is the Boolean set `F` through its Frobenius defects.
(G3) *Newton with the law inserted.* For every `k`,
**`k e_k(G) = g_1·(Λ_k^+ − Λ_k^−) + Σ_(m odd ≤ k) ϱ_m^(B̄) e_(k−m)(G) − 2 Σ_(m odd ≤ k) D_m(F) e_(k−m)(G) + Σ_(j ≥ 1) (−1)^(2j−1) p_(2j)(G²) e_(k−2j)(G)`,**
`Λ_k^± := Σ_(m ≡ ±1 (4), m ≤ k) e_(k−m)(G)`: a one-element term, a sign-free ruler term, a Frobenius-defect term, and a fold term (the base's even
power sums, sign-free). This holds for every pair-free set at every prime power (with `χ` replaced by the characters of `(Z/p)^×` and the
fold `G^p`). Everything proved in §3.2.73–96 for the wall pair is this identity read at the middle index.

**The one idea at the general level `[D]`.** A zero `e_r(G) = 0` says, by (G3) applied at `k = r` and recursively at every lower index, that the
Frobenius-defect terms `2Σ_m D_m(F) e_(r−m)` reproduce the sign-free skeleton (ruler terms plus fold terms plus the one-element term) at
every order of the ramification filtration. The Frobenius defects of a Boolean set are rigid: `D_m(F) ≡ 0 (mod 2^(v_2(m−1)))`-type congruences
hold identically, and `D_m(F) = σ_m(p_1(F)) − χ(m)p_1(F)` is the deviation of the single element `p_1(F)` from being `Γ`-covariant, zero
exactly for the `Γ`-covariant (plateau) sets. **The general closing statement is therefore: the map `F ↦ (D_m(F))_m` from Boolean subsets of the
base to the ramification-filtered module of Frobenius defects is injective modulo the skeleton — no Boolean set has Frobenius defects that
match, in the recursion (G3), the sign-free elements `ϱ^(B̄)_m` and the fold terms to all orders.** It is one statement for every base and index.
For the wall pair at the middle index it is the run lemma of §3.2.96 (the digits are its shadow); its content is a non-degeneracy between the
Boolean lattice `{p_1(F)}` in `Z[ζ]` and the `Γ`-action, i.e. between the cube and the Galois group — the two structures that every proved case
(full base: a class count odd; one defect: a unit leading term; two defects off the coset: a unique minimum; `ν ≤ 2`: the carry unit) uses in
the degenerate form "a sign-free leading term exists". What the open regime needs, and what no section of this note yet supplies, is the
non-degenerate form: a reason, valid for every `F`, why the Frobenius defects cannot track the skeleton. It would have to come from the
`Γ`-structure of the Boolean lattice itself (the orbit of `p_1(F)` under `Γ` is a set of Boolean sums of the conjugate sections, and the defects
are its differences), not from digits. The prize is not proved.

### 3.2.99 The `Γ`-structural reading: depth is a conductor. All Frobenius defects of `F` vanish modulo `π^(2^j)` iff the parity pattern of its class counts modulo `2^j` is `Γ`-invariant; the first-block depth is `3M/2 − 2` plus the parity conductor of `F`; the floor theorem is the deepest ramification level `u = M + 1`; termination is a mismatch of scales between the fixed dense unit of the carry and the late action of high-conductor flips `[P]` + `[D]`

**Frobenius defects and class parities `[P]`.** For `F ⊂ Z/M` and `j ≥ 1` let `n_c(F) := #{a ∈ F : a ≡ c (mod 2^j)}`. Since `ζ^x (mod π^(2^j))` depends
only on `x (mod 2^j)`, `p_u(F) ≡ Σ_(c ∈ Z/2^j) n_c ζ^(cu) (mod π^(2^j))`, so (Lucas) **`p_1(F) ≡ 0 (mod π^(2^j))` iff every class of `F` modulo `2^j` has even
size,** and for the Frobenius defects `D_u(F) = p_u(F) − χ(u)p_1(F)`:
**`D_u(F) ≡ 0 (mod π^(2^j))` for all `u ∈ Γ` iff the parity pattern `c ↦ n_c(F) (mod 2)` on `Z/2^j` is invariant under multiplication by units, i.e.
constant on each set `{c : v_2(c) = v}`.** The balanced sets of §3.2.87 are the sets whose parity pattern is trivial to level `j`; the
`Γ`-invariant patterns are the next larger class, and the Frobenius-defect map `F ↦ (D_u(F))_u` is, level by level, the map from parity patterns
to their `Γ`-orbits. The automatic vanishing `D_u ≡ 0 (mod π^(2^(v_2(u−1))))` for `u ∈ Γ_j := 1 + 2^j Z` is the ramification filtration; the content
is at `u ∉ Γ_j`.

**Depth as a conductor `[P]` (block one) + `[D]` (general).** Define the **parity conductor** `𝔣(F) := 2^(ℓ(F))`, `ℓ(F)` the smallest `j` at which the
parity pattern of `F_o` modulo `2^j` is not all-even (`ℓ = 0` iff `|F_o|` odd). By the Artin–Schreier law and the twist identity (§3.2.83, 87), the
first unbalanced level sets the order of `λ_F − λ_F(0)`, so **in block one `depth(F) = 3M/2 − 2 + (an explicit function of `𝔣(F)` of size `𝔣(F)`)**:
the depth is the conductor of the odd flip set's parity pattern. The general principle this instance suggests, and which every proved case
satisfies: **the depth of a record is the level in the ramification filtration down to which the `Γ`-orbit of the one element `g_1 = p_1(G)`
agrees with the `Γ`-covariant skeleton — the conductor of the Frobenius defects** `(D_u(F))_u` measured against the ruler elements `(ϱ_u)_u`
in the recursion (G3) of §3.2.98. At the deepest level `u = M + 1` (`σ_(M+1): ζ ↦ −ζ`, the generator of the last ramification quotient),
`D_(M+1)(F) = −2 p_1(F_o)` and `ϱ_(M+1) = −2 Σ_(b ∈ B̄, b odd) ζ^b`: the matching condition at this one `u` is the parity `|F_o|`, and the floor theorem
(§3.2.81) is **the conductor principle at the bottom of the filtration**. The one-defect theorem and the two-defect cases off the coset are the
principle at the top (the skeleton has a unit leading term and no `u` can match it); the open regime is where the skeleton is deep (`v(g_1) =
v` of the defect sum, §3.2.98 (G1)) and the matching proceeds level by level down the filtration.

**Termination as a mismatch of scales `[D]`.** Two facts, both about fixed elements: (a) by the twist identity, a flip of ramification level
`j` (an element of a class modulo `2^j` not shared with its partner `a + 2^(j−1)`) changes the record's digits only from a position that grows
like `2^j` at every ϖ-order — at order one this is the rank law, and for the Witt coordinates and the divided differences it is the same
identity `f(t^(a+2^j)) − f(t^a) = s^(2^j) t^a f′(t^a) + …` applied to the fixed elements `ψ_x`, `Ψ̄(x,y)`, `d_x ∧ d_y`; (b) the carry's unit `u_K` and
the skeleton's units are fixed, and their digit strings are dense (`11111100 11111111 00000011 …`). On a piece of the flag at depth `d`, every
flip of level `< j(d)` is determined, since its conditions were imposed before `d`; the digits of the record on the piece below the first
action position of level `j(d)` are therefore frozen, equal to the carry's residual there; **the piece terminates at the first `1` of that
residual, which exists within a bounded window because the residual is dense while the action positions of the remaining levels are spaced
by `2^j`.** This is the run lemma of §3.2.96 in `Γ`-language: a conductor–discriminant mismatch between the sign-free skeleton (coarse, dense)
and the high-conductor flips (fine, late). What it needs as theorems: (a) for the fixed elements at every order — a finite statement about
explicit series, provable by the twist identity, not yet written; (b) the density of the residual on every piece — a statement about `u_K`
modulo the span of the determined rows, which is the one genuinely open point. The data (every top piece ends within `≤ 8` digits of its last
split, §3.2.74) say (b) holds with small windows.

**Status.** The general case is the fibre-uniformity statement of §3.2.98; its mechanism is the conductor principle above; the closing
step is the density of the carry's residual against the rows of the remaining conductors. No part of this depends on a subfamily; the next
thing to write is (a), the first-action law of the fixed elements at every order, as one theorem about `f(t^(a+2^j)) − f(t^a)`. The prize is
not proved.

### 3.2.100 ΓA measured: the parity conductor is a sharp lower bound on the first-block depth, not its value (retracted: "depth is the conductor", "tops are high-conductor"); the exact depth is the flag position `4k` with the `k`-th condition at class level `⌈log₂k⌉ + 2`; what is forced on the tops is the evenness of every rung but the last and cross-rung equalities; the first-action law is exact for `φ_x` (`2^j − 2`) and `Ψ̄` (`2^j − 4`) and fails for the `2`-adic second Witt coordinate, which must be taken ϖ-adically `[T]` + `[X]` + `[P]` + `[D]`

**Measured (scratch `gam_a/`) `[T]`.** `5000` random sections at `N = 64, 128, 256`, all QT top pieces at `64..512` with samples of every level, `500`
chain sections at `406`, the EG3 lists, and mirror sets `F = −F`. With `F_j := {x ∈ F : v_2 x = j}` and `a = x/2^j` odd, the parity conductor
`f_j = 2^t` is the least `t` at which some class of `a (mod 2^t)` is odd (`f_j = 1` iff `|F_j|` odd; `f_j = 2` never; `f_j = ∞` iff `F_j = ∅`).
(1A) **Block one.** `f_0 = 1` gives exactly `3M/2 − 2`. For `f_0 = 2^t`, `t ≥ 2`: `depth ≥ 3M/2 − 2 + max(4, 2^(t−1))`, attained (random minima `194, 194,
198, 206` at `N = 256` for `t = 2..5`), and each class spreads over many depths (`194..234` for `f_0 = 4`). **Exact mechanism:** the set `{depth ≥
3M/2 − 2 + 4k}` is affine of codimension `k`, its equations involve only odd coordinates and lie in the span of the class indicators of `F_o`
modulo `2^(s(k))`, `s(1) = 0`, `s(k) = ⌈log₂ k⌉ + 2` for `k ≥ 2`, identically at `N = 64..512`. So `f_0 = 2^t` fixes the conditions of class level `≤
t − 1` (there are `2^(t−3)` of them, hence the bound `2^(t−1)`) and the finer conditions inside level `≥ t` decide the rest. The `g`-tuples (levels of
`Γ`-invariance of the parity pattern) do not organise the depth. (1B) **Tops.** `f_0` has exponents `2–6` on the tops, distributed like random
even sections (slightly heavier at `4, 5`); the top level is never reached; `f_1` alike; `g_j ∈ {2..5}`. **What is forced:** `|F_j|` even on every rung
except the last (`755/755` at `256`, `88/88` at `512`, against `147/5000` random); at `512`, `f_0 = f_1` and `g_0 = g_1` on all `88` tops; at `256`, `g_3 = 2` on
all `755`. The conductors do not separate the tops from the controls. (1C) **Mirror sets** have finite conductors on every non-empty rung
(`t = 2..6`), always even rungs, and constant depth equal to the canonical `64, 154, 314, 634`.
(2) **First-action law, exact in `F_2((s))`.** (a) `ord(φ_(x+2^j) − φ_x) = 2^j − 2` for all `j ≥ 2` and all odd `x` (proof: for `f = u/(1+u)²`, `f(u+δ) − f(u)
= [δ(1+u)² + uδ²]/[(1+u)²(1+u+δ)²]`, numerator orders `2^j + 2` and `2^(j+1)`, separating iff `j ≥ 2`); at `j = 1` it is `x`-dependent (`2, 6, 2, 14`). The
leading term is `s^(2^j) φ_x` and the remainder has order exactly `2^(j+1) − 4`. (c) `ord(Ψ̄(x+2^j, y) − Ψ̄(x, y)) = 2^j − 4` for all `j ≥ 1`, independent
of `x, y`. (d) Digit vectors: `ord(d_(x+2^j) − d_x) = M/2 + 2^j − 2` (`φ`'s law at the column floor); the AND kernel `≥ M/2 + 2^j − 2` with equality where
`d_y` has a `1`. (b) The `2`-adic second Witt coordinate `ψ_x = W_x (mod 2)` of ΛB obeys **no law** and is `N`-dependent: `W_x = (V_x − T_x)/2` uses
the digits of `V_x` beyond its `N`-independent part (about `M/2` digits).

**Retractions `[X]`.** "Depth is the parity conductor" (§3.2.99): the conductor is a sharp lower bound, `depth ≥ floor + 2^(t−1)`, not the value;
the value is the flag position. "Deep sections are flip sets whose Haar expansion begins at a fine level" (§3.2.87, 89, 99): the tops have
ordinary conductors; what distinguishes them is the parity of every rung and relations between rungs, i.e. structure across the Frobenius
twists, not balance within a rung. "The second Witt coordinates are fixed elements" as defined `2`-adically (§3.2.95, 97): the split must be
ϖ-adic (blocks of length `M/2`), where the first coordinate is the full fixed unit `u_x^((1))` and the second is defined against it.

**What stands `[P]` + `[D]`.** The Frobenius-defect/parity-pattern equivalence (§3.2.99, first paragraph). The floor theorem as the level-`0`
case. The rank law in its exact form: the `k`-th condition of the first-block flag lives at class level `⌈log₂ k⌉ + 2` — one new condition
every four digits, with the levels filling in the order `0, 3, 4, 4, 5, 5, 5, 5, …` — which is the Lucas recursion of §3.2.96 made explicit. The
first-action law for the fixed elements of orders one and two (`φ`, `Ψ̄`, `d`, `∧`): a flip of conductor `2^j` acts from position `2^j − c`. The
termination mechanism of §3.2.99 is therefore correct in its ingredients and wrong in its account of the tops: a top piece is not
"fine-conductor"; it is a piece on which the rung parities and a set of cross-rung conditions hold, and the frozen window before its terminal
digit comes from the first-action law of whatever directions remain. The general invariant that organises the depth is the **position in the
flag**, equivalently the number of independent conditions satisfied, ordered by the class level at which each condition first appears; the
conductor only counts the conditions implied by evenness. The prize is not proved.

### 3.2.101 A simple prediction: phase rigidity. A zero of a two-defect record at the centre forces the punctured set's lower-middle record to have a root-of-unity phase (one line, via reciprocity and Kronecker); the prediction is that the phase of a record of an odd-cardinality pair-free set is a root of unity only when the set is a rotated mirror image of itself; with a finite check on the symmetric sets this would prove `(K1)` at the centre for every two-defect set `[P]` + `[C]`

**The one-line reduction `[P]`.** Let `G ⊂ μ_N` be pair-free with `|G| = n` even and centre `r = n/2 − 1` (the wall pair: `n = M − 2`), `g ∈ G`, `H := G ∖ {g}`
(`|H| = n − 1` odd). Then `e_r(G) = e_r(H) + g·e_(r−1)(H)`. Reciprocity for `H` (zeros on the unit circle) pairs its two middle records:
`e_r(H) = e_(n−1−(r−1))(H) = Π(H)·conj(e_(r−1)(H))`, `Π(H) = Π_(h∈H) h ∈ μ_N`. Hence, with `e := e_(r−1)(H) ≠ 0`,
**`e_r(G) = 0 ⟺ e / conj(e) = −Π(H)/g ∈ μ_N`.**
The phase `e/conj(e)` is an element of `Q(ζ)` all of whose conjugates have modulus `1` (complex conjugation commutes with the abelian Galois group),
so by Kronecker it is a root of unity, necessarily in `μ_N`, **iff it is an algebraic integer, iff the ideal `(e)` is stable under complex
conjugation** (`(e) = (conj e)`, i.e. the exponents of every split prime `𝔭` and `conj 𝔭` in `e` agree; the ramified prime is automatically
symmetric). So: *a zero of a two-defect record at the centre requires the lower-middle record of the punctured three-defect set to have a
conjugation-symmetric ideal, and then its phase to hit one of the values `−Π(H)/g` with `g` in a missing class of `H`.* The same reduction
holds at every index `r` with "phase" replaced by the ratio `e_r(H)/e_(r−1)(H)` (no reciprocity then), and at every level of the defect count.

**Why symmetric sets have root-of-unity phases `[P]`.** If `H = λ·conj(H)` for some `λ ∈ μ_N` (a rotated mirror image of itself), then
`e_a(H) = λ^a e_a(conj H) = λ^a conj(e_a(H))`, so every record of `H` has phase `λ^a ∈ μ_N`. For such `H`, writing `H = λ^(1/2) H′` with `H′ =
conj(H′)` (all records real), the zero condition becomes `g = −λ·Π(H′)·(±1)`: **a finite check**, since `g` must lie in one of the three missing
antipodal classes of `H`. Reciprocity itself makes the *central* record of an even-cardinality set phase-rigid (`e_r(G)/conj = Π(G) = ±1`,
the reality of §3.2.73), which is why the prediction is stated for odd cardinality and for the lower-middle index.

**Prediction (phase rigidity) `[C]`.** *For a pair-free `H ⊂ μ_N` of odd cardinality and a record index not forced by reciprocity, `e_a(H)/conj
e_a(H) ∈ μ_N` only if `H = λ·conj(H)` for some `λ ∈ μ_N`.* Equivalently: the ideal generated by a record of an asymmetric odd set is never
conjugation-symmetric — **the record of an asymmetric configuration always has an asymmetric factorisation at the split primes.** If true,
`(K1)` at the centre for every two-defect set follows from the reduction above and the finite check on the symmetric sets; and the statement
ties the structured half (zeros at `2`) to the collision primes (the split primes) in the simplest possible way. It is the kind of rigidity one
expects: a sum of roots of unity whose phase is again a root of unity should be forced to be symmetric, as `1 + ζ^a = ζ^(a/2)·2cos(πa/N)` is.
It is false as stated for indices forced by reciprocity and may need the exception list enlarged by the Galois orbits of symmetric sets; the
test says. Task PR: at `N = 32` all `3`-defect sets `H = G ∖ g` (`2^14 × 14`), at `N = 64` a sample, compute the phase of `e_(r−1)(H)` and decide
exactly whether it is a root of unity (integrality of `e²/|e|²` in `Z[ζ]`); list every `H` for which it is and whether it is a rotated mirror
image; for those, verify the finite check (`−Π(H)/g ∉ μ_N ∩ G`-admissible positions). Then the same for other odd-cardinality pair-free sets
(one and three defects in general position) and other indices. The prize is not proved.

### 3.2.102 ΓB measured: the `(1 − i)`-adic second coordinates of the columns and of the carry are not fixed elements (retracted: only the leading coefficient of each sign-free object is `N`-independent); on every top section every rung saturates the first-block flag of its own level, saturation is necessary but not sufficient, and the saturated first-block budget `S(N) = 162, 386, 898` is within `5%` of the exact tops `160, 406, 880` `[T]` + `[X]` + `[D]`

**Measured (scratch `gam_b/`) `[T]`.** (1) Canonical `ϖ`-adic expansion (`e = M/2` digits per block, `w = 1 − i`) at `N = 256, 512, 1024`: for the
columns, `X_0` agrees with `s²t^x/(1 + t^x)²` on `e − 1` digits only (the last digit of the block is `N`-dependent), `X_1` is not `N`-independent
(common prefixes `0`–`32`, the strings differing along their whole length), and `ord(X_1(x + 2^j) − X_1(x))` follows no `2^j` law; for the carry,
`Y_0` is fixed to `e − 2` digits (`111111001111111100000011111111000000001100000011111111001111…`), `Y_1` and `Y_2` to `6`–`24` digits only.
**Retraction `[X]`:** the claim of §3.2.95 that every sign-free object is a fixed series `Σ_a ϖ^a f_a(s)` with `N`-independent `f_a`; only the
leading coefficient `f_(a_0)` is fixed (to about one ϖ-block), and the higher coefficients depend on the level. The dictionary of valuations
`(a, c)` stands, as does everything proved about first blocks; the "finite list of fixed elements" for the whole flag does not.
(2) Per-rung first-block flags: at level `N′` the flag has `M′/8 − 1` conditions with step `4` (`31, 15, 7, 3` at `N′ = 512..64`), one condition with
step `2` at `N′ = 32`, none at `16, 8`. Placing the odd parts of the rung-`j` flips on the odd coordinates of level `N/2^j`, **every top section has
every rung saturated: `(k_j) = (7,3,1,0,0)`, `(15,7,3,1,0,0)`, `(31,15,7,3,1,0,0)` at `N = 128, 256, 512`** (`200/200`, `755/755`, `88/88`). The EG3 controls
and `343/636` QT points from all levels are saturated too: **saturation is necessary for the top and not sufficient.** Random sections at `256`:
`240` distinct vectors, none saturated, each rung's marginal halving, `k_0 = k_1` at the independence rate. Below saturation the depth is fixed
by `k_0` alone (`depth = 3M/2 − 2 + 4k_0`, no failures). The saturated budget `S(N) := 3M/2 − 2 + Σ_j (step_j)·k_j = 162, 386, 898` against
`d_max = 160, 406, 880`: `d_max − S(N) = −2, +20, −18`.

**Reading `[D]`.** (i) The tops are the sections on which **all** per-rung Artin–Schreier flags are full — the Frobenius-pulled-back first-block
law at every level of the tower — and the last `±5%` of the depth is decided by the conditions outside these flags (cross-rung and even-
coordinate conditions of blocks two and three). The budget architecture of §3.2.96 is therefore quantitatively right to leading order:
`d_max = S(N) + O(M)` with `S(N) = (M/2)log₂M − M + O(1)`, and the run lemma is needed only for the `O(M)` correction. (ii) Since the higher
ϖ-coefficients are not fixed elements, the Λ-adic description of blocks `≥ 2` must be level-dependent; what is uniform is the leading
coefficient of each object and the first-block flags. (iii) None of this bears on the phase-rigidity prediction of §3.2.101, which is a
statement in characteristic zero about ideals and symmetry; it is the pending task PR. The prize is not proved.

### 3.2.103 PR measured: at the lower-middle index of a punctured wall section the phase is a root of unity exactly on the rotated mirror images (exhaustive at `N = 32`, sample and all symmetric sets at `64`), which are the two quarter families, and their zero target is always the antipode of a point of `H`; the prediction fails only at low non-central indices (`128` sporadics at `k = 2, 3`, `N = 32`); three equivalent forms of the statement and what a proof needs `[T]` + `[P]` + `[C]`

**Measured (scratch `pr_phase/`, exact in `Z[ζ]`, cross-checked by rational linear algebra) `[T]`.** (1) `N = 32`, all `114,688` punctured wall
sections `H = G ∖ g`: `e_6(H) ≠ 0` always; **`256` have a root-of-unity phase, and all `256` are rotated mirror images `H = λ·conj H` with `λ = ±i`** — the
two quarter families (missing class `M/4` with centre `M/2`, or `3M/4` with `3M/2`); direct enumeration of the symmetric sets gives exactly these.
Finite check: the zero target `g* = −Π(H)ζ^(−j)` always lies in the other quarter class, occupied, with `−g* ∈ H`: never admissible. (2) `N = 64`:
`60,900` punctures from random and deep sections: no root-of-unity phase and no symmetric set; all `65,536` rotated mirror images (again only
the two quarter families) have a root-of-unity phase and an inadmissible target. (3a) One-defect odd sets (all `524,288` at `32`, `20,000` at `64`):
a root-of-unity phase at any index `0 < k < |H|` occurs exactly on the `4096` symmetric sets; a ratio `e_k/e_(k−1) ∈ μ_N` only at the middle pair and
only for symmetric sets; no exceptions. (3b) Three-defect sets at other indices (`N = 32`, all): the ratio `e_k/e_(k−1) ∈ μ_N` only at the central
pair `k = 7` and only on the `256` symmetric sets; **but the phase is a root of unity on `128` asymmetric `H` at `k = 2` and `k = 3`** (with `k = 11, 10`
by reciprocity), all with missing classes `{0, 8, β}`, `β ≡ 2 (mod 4)`, none with an affine self-map; at `N = 64` no sporadics in the sample.

**Status of the prediction `[C]` → `[T]` at the needed index.** *Phase rigidity at the lower-middle index of a punctured even pair-free set holds
exhaustively at `N = 32` and on everything tested at `64`.* With §3.2.101 this gives, at those levels, a complete and elementary account of `(K1)`
at the centre for the wall pair: a zero needs a root-of-unity phase, which needs symmetry, which puts the required point on the antipode of
an occupied point. The general form at arbitrary indices is false (the sporadics), so the statement to prove is the central one.

**Three equivalent forms `[P]`.** For `G_± = H ∪ {±g}` (one record real, the other imaginary), the Kronecker condition `e/conj e ∈ μ_N` is
equivalent to each of: (i) **the ratio of the middle records of two sections differing by one flip is `±` an inverse Cayley unit:**
`e_r(G_−)/e_r(G_+) = −(1 − ζ^k)/(1 + ζ^k) = −i·tan(πk/N)` for some `k` (the zero being the pole `k = M`), since `e_r(G_−)/e_r(G_+) = (1 − w)/(1 + w)` with
`w = g(e/conj e)/Π(H)`; (ii) **`e_(r−1)(H)^(2N)` is totally positive;** (iii) by Lam–Leung for `2`-power order, writing `A := ζ^(−k/2)·{Π_(s∈S) s :
|S| = r − 1}` for the rotated multiset of `(r−1)`-fold products of `H` and `n_A` its multiplicity function, **`n_A(ω) − n_A(conj ω) = n_A(−ω) −
n_A(−conj ω)` for all `ω ∈ μ_(2N)`: the conjugation-asymmetry of the product distribution is antipodally symmetric.** A rotated mirror image has
`n_A(ω) = n_A(conj ω)` outright. So phase rigidity at the centre is a statement of the same kind as `(K1)` itself ("a product distribution of a
pair-free set has a forced asymmetry"), one defect further up and about conjugation instead of the antipode — the same structure that made
the fold the Frobenius makes conjugation the other involution of `Γ`.

**What a proof needs `[D]`.** Form (iii) is a statement about multiplicities of subset products, combinatorial and sign-free in its shape; the
symmetric sets satisfy it by an explicit involution (`S ↦ λ·conj S`), and the claim is that no other involution exists for the lower-middle index
— the same "no local involution" principle as the full-base theorem (§3.2.32), now for the conjugation symmetry. The low-index sporadics show
that at small `k` global coincidences can replace the involution; the central index is where the subsets are large enough that they cannot.
Task PR2: the sample at `N = 128` (phase at the lower-middle index of punctured top and random sections), and for the `128` sporadics at `N = 32`
the structure of their product distributions in form (iii), to see which coincidence replaces the involution there. The prize is not proved.

### 3.2.104 Towards central phase rigidity: the equal-depth lemma (a root-of-unity phase with `w ≠ ±1` forces the two one-flip neighbours to have equal depth and a Cayley-unit ratio, impossible for an odd puncture by the floor theorem), the `μ_8` constraint on the column's phase, and the reconstruction form of the statement, which identifies the low-index sporadics as the homometric (Selfridge–Straus, beltway) phenomenon `[P]` + `[D]`

**Equal-depth lemma `[P]`.** Let `H = G ∖ g`, `e = e_(r−1)(H)`, and suppose `e = ζ^j conj(e)`. With `w := g ζ^j/Π(H) ∈ μ_N`, the two neighbours
`G_± = H ∪ {±g}` have `e_r(G_±) = Π(H) conj(e)·(1 ± w)`. If `w ≠ ±1`, write `w = ζ^k` with `k ∉ {0, M}`; then `v(1 + w) = v(1 − w) = 2^(v_2 k)`, so
**`depth(G_+) = depth(G_−) = v(e) + 2^(v_2 k)` and `e_r(G_+)/e_r(G_−) = (1 + ζ^k)/(1 − ζ^k) = u_k`, a Cayley unit.** By the floor theorem with equality
(§3.2.81), if `g` has odd exponent then exactly one of `G_±` has odd flip parity and depth exactly `3M/2 − 2`, the other depth `≥ 3M/2`; so
**for an odd puncture `g`, a root-of-unity phase forces `w = ±1`, i.e. one of the two neighbours is a zero** (`w = −1`: `e_r(G_+) = 0`). This
explains why both quarter families of §3.2.103 have even `g` (`g` in the classes `M/4`, `3M/4`), and reduces the odd-puncture case of phase
rigidity to `(K1)` itself: for odd `g` the phase is a root of unity iff a neighbour is a zero. The even-puncture case is where the content is.
Also, from the flip expansion `e_r(G_+) − e_r(G_−) = 2ge`: in the equal-depth case the two neighbours agree to `M − 2^(v_2 k)` digits beyond
their common depth, i.e. the depth gap between a section and its one-flip neighbour is governed by `v(u_k − 1)` — a Cayley-unit ruler on
the cube's edges.

**The `μ_8` constraint `[P]`.** For any section, the column `V_g = g·e_(r−1)(G ∖ g)` satisfies `V_g ≡ C_g (mod π^(M−2))` for odd `g`, where `C_g = (1−i)
i^ε ζ^g (i + ζ^g)/((1 − ζ^g)(1 + ζ^(2g)))` is the canonical closed form (§3.2.86), and `C_g ∈ μ_(2N)·R` since each factor is a real multiple of a
`2N`-th root of unity (`i + e^(iφ) = e^(i(π/4 + φ/2))·2cos(π/4 − φ/2)`, etc.). If `V_g ∈ μ_(2N)·R` as well, then `V_g/C_g = 1 + O(π^(M/2))` is a real
multiple of some `ω ∈ μ_(2N)`, and comparing with the conjugate gives `ω² ≡ 1 (mod π^(M/2))`, hence `ω ∈ μ_8`: **the phase of a column relative to
the canonical column is an eighth root of unity whenever it is a root of unity at all.** The `2`-adic closeness of all columns to the
canonical one pins the archimedean phase to eight values.

**The reconstruction form `[P]` + `[D]`.** Since `e_k(λ·conj H) = λ^k conj(e_k(H))` for any `λ`, the phase condition `e_k(H) = ζ^j conj(e_k(H))` says
**`e_k(H) = e_k(λ·conj H)` for any `λ ∈ μ_(2N)` with `λ^k = ζ^j`** (such `λ` exists since `k = r − 1` is even). So phase rigidity at index `k` is the
statement that **two pair-free sets with the same `k`-th record, one a rotated reflection of the other, coincide** — a reconstruction
statement about the signed `k`-subset-product distribution, and it follows from the injectivity of `H ↦ e_k(H)` on the relevant class of sets
(sections of `μ_(2N)` with wall-type missing classes). Reconstruction of a set from its `k`-subset sums is the Selfridge–Straus problem: for
real sets, the multiset of `k`-subset sums determines the set except for finitely many sizes `n` depending on `k`, the exceptions for `k = 2`
being exactly `n = 2^m` (homometric sets, the beltway problem on `Z/N`). **The low-index sporadics of §3.2.103 (`k = 2, 3`, `N = 32`) are this
phenomenon**: small-`k` subset sums do not determine a set on a cyclic group of `2`-power order; the central index `k = (n − 1)/2` is where the
subset sums are a complete invariant, which is what the measured rigidity says. The proof of central phase rigidity is therefore a
reconstruction theorem for the central signed subset-product distribution of a pair-free set, and the `2`-adic input available for it is
the one-unit structure (`g_1(H) = (1 − i)γ_G − g`, a unit) and the fixed closed forms. Task PR3 (added to PR2): test the injectivity of
`H ↦ e_(r−1)(H)` on all punctured wall sections at `N = 32` (collisions `e(H) = e(H′)`, `H ≠ H′`), and on sections themselves `G ↦ e_r(G)`; if the
central record is injective the rigidity follows for `λ ∈ μ_N`, and the `μ_(2N) ∖ μ_N` case is the same question across the two cosets. The
prize is not proved.

### 3.3 Reading the horizon from the limit `[C]`

The isolated bad sets (sporadics) do not descend to structure. Their count is governed by the local-global mass law of the
strategy note: archimedean phase density times a product over primes of local densities, each prime entering at its rung
`v₂(ℓ − 1)`. The limit `N → ∞` of the tower is where the product is an Euler product over all rungs. A finite level is its
truncation at rung `log₂ N`, and the truncation error is a geometric series in the rung (Chebotarev gives density `2^{1−m}` to
rung `m`). This is the "unfold from the singularity" direction: the law is exact in the limit by self-similarity, and each
finite horizon is the limit cut at its rung. Stated, not proved.

---

## 4. The renormalization-group reading `[D]`

Treat one octave as one RG step and the count of bad challenges `L` as the observable.

**The invariant.** For a pencil whose words are functions of `x²`, one octave sends `(N, a, log L) ↦ (N/2, a/2, log L)`. So
> **`log L / a` is invariant under the fold.**

**The base value is set by the orbits, not by the margin alone** (corrected 2026-10-21 against §189(b), which is the exact
form). A structured family is a subgroup `G` of the orbit group acting on `μ_N`, with two numbers: its **base margin** `b_G`, the
margin at which every admissible pattern is bad for the symmetric line, and its **alphabet** `A_G`, the active configurations a set
can have on one `G`-orbit. By the tie lemma, full orbits inside `T` are silent ties and do not move the challenge, so the distinct
challenges at the horizon are the words over `A_G`, one symbol per orbit:
> `h_G(δ) = log₂|A_G| / |G|` when the size constraint is slack, the saddle-point entropy otherwise (§189(b)).

The horizon of the family is the level where the margin reaches `b_G`, `N_h = b_G/g`, and there `log L = N_h·h_G`. Carried up by
the invariant:
> **`log₂ L_worst(δ) = max_G b_G·h_G(δ) / (1 − ρ − δ) = c*(ρ)/(2g)`, `c*(ρ) = max_G 2·b_G·h_G(ρ)`.**

Values at `ρ = ½` (§189 table, `c(a)` over `a`): translation (`G` trivial, `b = 1`, `h = H(δ)`) gives `2.00`; antipode (`b = 2`,
three symbols `{0, +, −}` per diameter) gives `2·log₂3 = 3.17`; Klein even (`b = 5`, three symbols per 4-orbit) gives
`(5/2)·log₂3 = 3.96 = c*(½)`. So `c*` is **not** `4H(ρ)`; the closeness recorded earlier is numerical. Pure coset pull-backs alone
give only `c = 2H(ρ)`: the factor between `2H` and `c*` is the richer alphabets of the larger orbit groups, that is, the orbits are
what doubles the exponent. `[D]`, with the ingredients `[P]`/`[T]` in §189. Lower bound by explicit families; upper bound is
Conjectures A and B.

**Closed form at every rate `[D]`, checked against all sixteen entries of the §189 table.** With `P_G(Y)` the generating function of
the alphabet (`Y` marking the unit of size a symbol carries) and `s_G(ρ)` the size exponent per orbit,
> `h_G(ρ) = |G|^{−1}·min_{Y>0} log₂ [ P_G(Y) / Y^{s_G(ρ)} ]`, `c(a, ρ) = 2·b_G·h_G(ρ)` at `a = b_G·2^j`, `c*(ρ) = max_G 2·b_G·h_G(ρ)`.

- Trivial `G`: `P = 1 + Y` per point, `s = 1 − ρ`: `h = H(ρ)`, `c = 2H(ρ)` = `2.00, 1.62, 1.09, 0.67`.
- Antipode, `b = 2`, challenge `= e_1(T)`, badness = one class congruence (§177.2): a diameter is silent (empty or full, `e_1`
  unchanged) or signed; `k` signed diameters admit a size-`t` completion iff `k ≤ Nρ`. So `h₂ = ½[H₂(q) + q]` at `q = min(2ρ, ⅔)`,
  `c(2) = 2[H₂(q) + q]` = `3.17, 3.00, 2.12, 1.34`.
- Klein even, `b = 5`, challenge modulo `μ_N` = multiplicity vector over Klein orbits, `P₅ = 1 + Y + Y²` per 4-orbit (`Y` a pair),
  `s = 2(1 − ρ)`: the saddle point solves `(1 + 2Y)Y = 2(1−ρ)(1 + Y + Y²)`, giving `h₅ = ¼·log₂[(1+Y+Y²)/Y^{2(1−ρ)}]` at
  `Y = 1, (1+√13)/2, (3+√37)/2, (7+√109)/2` and `c(5) = (5/2)·log₂[…]` = `3.96, 3.25, 2.22, 1.41`.
- Klein mixed, `b = 3`, `P₃ = 1 + 3Y + Y²`: `h₃ = ¼·log₂5` at `ρ = ½`, `c(3) = 3.48`; the folds give `c(6) = 3.48`, `c(7) = c(8) = 3.17`,
  `c(4) = 3.17` (antipode folded once).

Every entry agrees to the printed precision. So the structured exponent is a Legendre transform of the orbit alphabets, one
line per subgroup, and the only inputs are `(b_G, P_G)`.

**The random field.** `log R = N·H(δ) − (a − 1)·b` is not invariant: one octave sends it to `(log R + b)/2`. Its fixed point is
`log R = b`, reached at margin 1, where every challenge is bad. The random field is irrelevant in the RG sense: it flows to the
field size and cannot set the exponent above the horizon; only the structured invariant can.

**The threshold** is the crossing of the invariant with the allowance:
> **`b − λ ≥ c*(ρ)/(2(1 − ρ − δ))`**, i.e. the worst family's horizon conductor `N_h = b_G/g` satisfies `N_h·h_G ≤ b − λ`.

In words: the proximity gap holds exactly while the horizon conductor of the worst family is below the field's bit length per
unit of its alphabet entropy. The two conjectures in this language:
- **A**: the only RG fixed points are the folds (no structured family other than unfoldings and orbits), so the invariant is
  the whole structured exponent.
- **B**: at one prime the random field takes its random value, uniformly over twists at the horizon.

**Three universality classes**, by the subgroup lattice of the evaluation set: a chain (`Z/2^k`) gives `log L ≍ 1/g`, the pole
in the exponent above; no subgroups (random codes) gives `log L ≍ log(1/g)`; a Gaussian-binomial lattice (`F_2^m`, the
Ben-Sasson–Kopparty–Radhakrishnan examples) gives `log L ≍ N` just past Johnson. Johnson itself is not a transition of the
object; it is where the pairwise argument (a positive-semidefinite Gram matrix) loses stability.

---

## 4½. One series for Johnson, capacity and the structured threshold `[D]` + `[C]`

**The deficit series (adversary side) `[D]`.** With `D = a·b − N·H(δ)` the slack below the counting bound in bits, a fold-symmetric line
folded `j` times is a generic pencil at level `N/2^j` with margin `a/2^j`, so its count is the random rate there:
> `log₂ L_j = b − D/2^j`: **the deficit halves per octave.** Rung 0 is the first moment over lines (the Elias side, `D ≥ λ`);
> the worst line is the deepest reachable rung, `log₂ L = b − D·b_G/a`; the gap holds iff `D ≥ λ·2^j` for every reachable rung,
> i.e. `D ≥ λ·a/b_G`. The limit `j → ∞` is `2^b = p`, every challenge bad; `D = 0` saturates every rung at once.

**The power-mean series (decoder side) `[D]`, literature.** The classical radii are power means of the multiset `(k, …, k, N)` with
`M − 1` copies of `k`:
- arithmetic, `((M−1)k + N)/M`: the generalized Singleton bound for list size `M − 1`, `δ = (1 − 1/M)(1 − ρ)`; `M = 2` is unique decoding;
- geometric, `(k^{M−1}N)^{1/M}`: the Guruswami–Rudra radius of folded Reed–Solomon with block size `M`, `δ_M = 1 − ρ^{1 − 1/M}`;
  `M = 2` is Johnson `1 − √ρ`, and the gap to capacity `g_M = ρ^{1−1/M} − ρ ≈ ρ·ln(1/ρ)/M` **halves per octave** `M = 2^j`;
- both tend to `k`, capacity, as `M → ∞`.
So Johnson is one fold on the decoder side exactly as it is pairs on the moment side and the antipodal fold on the adversary side,
and capacity is the infinite tower on every side.

**Where the structured threshold sits `[D]`.** Equating the conditional threshold `g* = c*(ρ)/(2(b − λ))` with the geometric series:
> `M* ≈ 2(b − λ)·ρ·ln(1/ρ)/c*(ρ)`, i.e. the field buys `M*` folds at `c*(ρ)/(2ρ ln(1/ρ))` bits per fold (`5.7` bits at rate ½, `M* ≈ 22`
> at the prize's `b − λ = 126.86`),
against the list-size series, which at `M = 2^{b−λ}` is capacity minus `2^{−127}`. The truth for `μ_N` lies on the geometric series
because the symmetric lines realize the folds.

**What would make it literally one series `[C]`.** A fold decoder for plain Reed–Solomon on `μ_N` whose radius at block size `M` is
`δ_M`, with the polyphase stacking (stacked key equations along the tower) replacing Guruswami–Rudra's Frobenius correlation, which
is unavailable over `F_p` with `p ≫ N`. Then achievability and converse would be the two sides of one statement: the code is
fold-decodable to the depth the field affords, and the orbit alphabets at that depth show it is not decodable beyond. The depths do
not yet match (`M* ≈ 22` against the adversary's horizon depth `a/b_G`), which is the content of the open item.

## 4¾. The Landau dictionary `[D]`

**Partition function and exact mean field.** The number of `t`-sets with window vector `c ∈ F_p^d` is the Fourier inversion over the
conjugate fields `ξ`:
> `𝒩(c) = p^{−d} Σ_ξ ψ(−ξ·c)·Z(ξ)`, `Z(ξ) = e_t(w_ξ) = [Y^t] Π_{x∈μ_N} (1 + Y·ψ(f_ξ(x)))`, `f_ξ(x) = Σ_j ξ_j x^{k+j}` (§218 V2).
The sites decouple at fixed `ξ`, so
> `−log Z(ξ)/N = F(Y; ξ) = −Σ_{k≥1} (−1)^{k+1} (Y^k/k)·m_k(ξ)`, `m_k(ξ) = N^{−1} Σ_x ψ(k f_ξ(x))`:
a **Landau expansion in the fugacity `Y`** (`δ = Y/(1+Y)` at the saddle) whose coefficients are the moments of the phase distribution on
`μ_N`. The `ξ = 0` term is the random rate (mean field); `Σ_{ξ≠0}` is the fluctuation sum. The order parameters conjugate to `ξ` are the
power sums `p_j(T)`, the Fourier coefficients of `1_T`.

**Landau's symmetry rule = the structured families.** `Z(ξ)` is large when the phases align, i.e. `f_ξ` is constant on the cosets of a
subgroup `H ≤ μ_N` (`ξ` in the `H`-isotropy subspace of the window): the soft modes. The families of §189 are the isotropy subgroups of the
dihedral group acting on the window rows; the base margin `b_H` is where the `H`-fixed row space is one-dimensional, which is Landau's
"single irreducible component" and is the same as `a_eff = 1` of §188(a). The alphabet `A_H` is a local order parameter per `H`-orbit
(spin-1 for the antipode, `{0, ±}`, and for Klein-even, `{0, 1, 2}` pairs), and `h_H` is its free energy at the saddle. **The wild Galois
part `x ↦ x^m` does not act on the window rows of an `F_p`-line at all**: it conjugates the field, so over a split prime it generates no
family. This closes the open item of §4 and §6.1 in the negative for the prize prime; at a non-split prime the Frobenius is a genuine
symmetry of Frobenius-rational lines (experiment E1).

**Exponents.** Johnson's `L ≤ 1/(1 − x)` is a Curie–Weiss divergence of `L` (`γ = 1`) at the pair radius; the structured law `log L = c*/(2g)`
is a Curie–Weiss divergence of `log L` at capacity, one exponential level up: an infinite-order singularity of Kosterlitz–Thouless type,
which no Landau expansion produces.

**Ginzburg criterion = the square-root barrier.** Mean field is justified iff `Σ_{ξ≠0}|Z(ξ)| ≪ Z(0)·2^{−λ}`. With square-root cancellation
per `ξ` the left side is `≈ p^{a−1}·√Z(0)`, and at the threshold `Z(0) ≈ p^{a−1}2^{b−λ}` this never holds: the problem is always below its
upper critical dimension, and the only known way through is the renormalization group, here the fold.

**Goldstone modes = silent ties; defects = charges.** One-parameter ties are flat directions of the window on the torus; silent ties
leave the challenge invariant (exact zero modes), active ties rotate it. Laurent's theorem is the statement that the flat directions of a
torus-invariant potential are subtori. The isolated zeros and the mod-`p` accidents carry no local order parameter: they are the
topological defects, charges with logarithmic energy (heights), neutrality (product formula) and screening (budget), bound in neutral
pairs `𝔩𝔩̄` for mirror-symmetric forms, and their unbinding at capacity is the non-Landau half of the problem.

**Johnson inside the same frame: the pair correlation is a gcd `[P]`+`[D]`.** The `a` window functionals of `T` on syndrome space are
the coefficient vectors of `X^jσ_T`, `j < a`, so their span is `{A·σ_T : deg A < a} ⊂ F[X]_{<t+a}`. For two sets the spans meet iff
`A σ_T = B σ_{T′}`, which with `g = gcd(σ_T, σ_{T′})` forces `σ_{T′}/g | A`, possible iff `deg g > t − a`:
> `dim( span_T ∩ span_{T′} ) = max(0, |T ∩ T′| − (t − a))`.
So the conditions "`T` bad" and "`T′` bad" on a random line are independent exactly when `|T ∩ T′| ≤ t − a`, and the pair correlation
function of bad sets is `g(s) = p^{max(0, s − (t−a))}` in the overlap `s`. A typical pair has `s = t²/N`, and it enters the correlated
region when `t²/N = t − a`, i.e.
> `(1 − δ)² = ρ`: **the Johnson radius is where the typical pair of sets becomes window-correlated.**
Below it, distinct-challenge bad sets must overlap less than random pairs do, which packing forbids in quantity; above it the second
moment equals the square of the first and says nothing. Define the pair deficit `D₂ = N((1 − δ)² − ρ)`, positive below Johnson. The two
deficits `D₂` (pairs, points) and `D = ab − NH(δ)` (first moment, bits) are the two coefficients that change sign; the first at Johnson,
the second at the counting threshold; the rung series lives between them.

**Consistency of the structured law with Johnson `[D]`.** `log L = b_G h_G/g` is the `g → 0` asymptotics of the exact horizon count
`[Y^{t_h/2}] P_G(Y)^{N_h/|G|}` with `N_h = b_G/g`. For `g` of order one the horizon is a bounded conductor, the coefficient is `O(1)`, and the
horizon pencil is itself a Johnson-regime pencil at the same `(ρ, δ)`, so its count obeys Johnson's bound. Hence no family can have `c`
growing without bound: a sequence of families with `c_M → ∞` would give unbounded lists at fixed `g > g_J`, contradicting Johnson.

**Base margins from the row action `[D]`, with one gap.** Rotation by `μ_M` kills the rows `j ≢ 0 mod M` (`⌈a/M⌉` survive; one survives
iff `a ≤ M`: the cyclic families, `b = M`, pull-backs, `c = 2H`). A reflection pairs row `j` with row `a − 1 − j` and kills the central
row when its sign is `−1`: one fixed direction iff `a ∈ {2, 3}`, so `b_R ≤ 3`. Klein: even rows then reflection, one direction iff
`⌈a/2⌉ ∈ {2, 3}`, i.e. `a ∈ {3, …, 6}`; the size parity (the even family needs even `t` at its level, and `a` fixes the parity of `t`) removes
`4` and `6`, leaving `3` (mixed) and `5` (even). For `D_M` with `M ≥ 4` the row count allows `b ≤ 3M`, but on the span of `μ_M`-closed
locators the joint rank-one condition with a point-mass `u` forces `Σ_i (s_{Mi+r} − x₀^r s_{Mi})·c_{Mi}(T) = 0` for all such `T`, hence
`s_{Mi+r} = x₀^r s_{Mi}`: `w` is itself point-mass-like at `x₀` up to words invisible on the span. At `M = 2` the invisible words are the
two-term words that supply the class congruence; whether any survive at `M ≥ 4` is the one gap. If none do, the Landau list is exactly
§189's, and Conjecture A's structure half reduces to the global assembly of ties.

**The Fourier barrier as an entropy identity `[P]`.** For unimodular `w` on `μ_N` with first power sum `η = Σ_x w(x)`, Cauchy on the
circle `|Y| = r` and Jensen applied to the concave function `u ↦ log(1 + 2ru + r²)` give
> `|e_t(w)| ≤ min_r r^{−t}·(1 + 2r·|η|/N + r²)^{N/2}`,
tight at `η = N` (it returns `r^{−t}(1+r)^N ≥ C(N,t)`), so unlike the amplification lemma it loses nothing at the baseline. At the saddle
`r = δ/(1−δ)` the saving from cancellation in the first moment alone is `−½log₂(1 − 2δ(1−δ)(1 − |η|/N))` bits per point, and at perfect
cancellation `|η| = 0` it equals `½·H₂(δ)`, half the collision (Rényi-2) entropy, since `δ² + (1−δ)²` is the collision probability. Hence
every termwise bound on the Fourier side has error at least
> `2^{N·(H(δ) − ½H₂(δ))} ≥ 2^{N·H(δ)/2} = √C(N,t)`,
the typical size of one conjugate `e_t(w_ξ)`, against an allowance `2^{b−λ}`: the square-root barrier of §219 as an identity, failing iff
`N·(H − ½H₂) > b − λ`. What B needs is therefore not cancellation inside the sums but **cancellation among the `p^h` Fourier terms**, which
are the Galois conjugates of `E = e_t(ζ_p^{c(x)} : x ∈ μ_N)` in the Gauss-period field: `p·#{T : P(T) = 0} − C(N,t) = Tr(E)`-type sums, and B is
square-root cancellation in that trace. The monodromy route to such cancellation (Deligne–Katz) needs a variety with few Betti numbers;
here the underlying variety is the Boolean cube in two hyperplanes, with `2^N` points, so that route is closed too.

## 5. Horizon ↔ singularity: what moves in which direction

| statement | where it is proved | direction | what transports it |
|---|---|---|---|
| exact recursion of bad sets, challenges included | every level `[P]` §215/216 | down | fold (polyphase + Forney twist) |
| exponent bound `h_E ≤ H(ε) + h/2` | every level `[P]` §215(b) | down | fold |
| B averaged over primes, B at bounded window degree | horizon `[P]` | needs up | heights do not survive unfolding past `N ≲ 2√b` |
| B at the threshold | open | down to horizon done; residual = uniformity over twists | fold `[P]`, residual `[C]` |
| local structure (ties, charges) | every level `[P]` §213 | up | unfold + orbits |
| global structure (fixed points are folds) | open `[C]` | up | Laurent / Manin–Mumford form |
| structured law `log L = 2H/g` | lower bound `[P]` §189 | invariant | RG invariant `log L / a` |
| sporadic count | horizon `[M]`, limit `[C]` | down from the limit | mass law truncated at the rung |

---

## 6. Open lemmas, in fold/unfold form (general and parametric)

1. **Base-margin law.** A formula for `(b_G, A_G)` from the orbit structure of `G ≤ Aff(Z/N)` alone, reproducing `b = 1, 2, 3, 5`
   for the trivial, antipodal, reflection and Klein-even groups, and extended to the wild Galois part `⟨5⟩ ≤ (Z/N)^×` which §189
   does not include. With it, `c*(ρ)` is a closed variational formula over subgroups, and Conjecture A is its completeness.
   (The earlier item here, "every set bad at margin 2 on a single block", is false: the margin-2 minor is
   `Σ_{p<q}(s_p s′_q − s_q s′_p)(e_{m_p}e_{m_q+1} − e_{m_p+1}e_{m_q})` and the quadratics are independent, so it vanishes on all sets only
   for a degenerate line.)
2. **Uniformity over twists at the horizon.** For every prime above its horizon and every Forney twist, the `a/2`-block stacked
   pencil at conductor `N_h` has accidents at its random rate up to `2^{o(N)}`. This *is* Conjecture B; the fold has moved it to
   a small conductor and a large family of words. Any proof must use `b ≫ log N_h`.
3. **Unfolding theorem.** Every positive-dimensional component of the bad locus over `C` is an unfolding composed with an orbit.
   Local half proved (§213); global half is Laurent's theorem specialised to the Hankel determinantal variety.
4. **Truncation law.** The sporadic count at level `N` equals the limit mass law truncated at rung `log₂ N`, with a geometric
   error in the rung. The local densities `d_ℓ` across all primes at conductors 16 and 32 are being measured for this
   (experiment lane, task of 2026-10-21).
5. **Density recursion.** Since the descent identity holds modulo every prime, the local density of a pencil at level `N`
   is the twist-average of the local densities of its folds at level `N/2`: `d_ℓ(Π, N) = Σ_S w_S·d_ℓ(Π_S, N/2)` with weights
   `w_S = #Ū_S / C(N, t)`. This is exact `[P]` and is the form in which the mass law should be proved: by induction on the
   octave, with the prime fixed.

---

## 6½. The budget law, from the local-density measurement of 2026-10-21 `[M]` + `[P]`

Experiment lane (proxigap-d0), line `e_7(T) = 0` at `N = 32` and `e_3(T) = 0` at `N = 16`, every odd prime `ℓ ≤ 2000` and fifty split
primes to `10^6`, exact in `Z[ζ_N]`, `Z_∞ = 723 280` and `392` matching §220. Findings, as reported:
- accidents never exceed the random rate; split primes `ℓ ≤ 2000` run at `0.87 ± 0.05` of it, and the ratio falls with `log ℓ`
  (`≈ 0.6` at `2^{13}`, `0.44` at `2^{15.5}`, `≈ 0` at `2^{19}`);
- below the horizon (`f > 1`) the ratio collapses to `0.0–0.4`; the charge primes `17` and `7` of §224 sit at the random rate;
- for `ℓ ≡ −1 mod N` the right rate is `ℓ^{−f/2}`, because `conj(e_7) = e_7/e_{14}` makes `e_7` real up to a root of unity;
- joint accidents at two primes are `0.41` of the product, more repelled for larger `ℓ₁ℓ₂`; the Poisson tail is cut at `k = 2`;
- cause: `log₂ N(e_7(T))` has mean `28.8` bits, of which the prime above 2 carries `9.9` (minimum `7`) and the odd part `18.9`.

**All of it is one law.** For `E ≠ 0` in `Z[ζ_N]`, the product formula `Σ_𝔩 v_𝔩(E)·log N𝔩 = Σ_σ log|σE|` says the nonarchimedean mass
equals the archimedean one. Split off the prime above 2:
> **`𝔩 | E ⟹ N𝔩 ≤ N_odd(E)`**, hence `d_𝔩 ≤ Pr_T[N_odd(E_T) ≥ ℓ^f]`, `d_{𝔩₁𝔩₂} ≤ Pr_T[N_odd(E_T) ≥ ℓ₁^{f₁}ℓ₂^{f₂}]`.

The deficit curve, the repulsion and the Poisson cut are this one distribution function of `log N_odd(E_T)` evaluated at `ℓ`, `ℓ₁ℓ₂`
and `Πℓ_i`. The random rate is the envelope approached when the budget is slack (small `ℓ`). `[P]` for the inequalities, `[M]` for the
agreement.

**The 2-adic part has a closed lower bound `[P]`.** Write `x = 1 + (x − 1)` and expand:
> `e_m(T) = Σ_{k≤m} C(t − k, m − k)·e_k(T − 1)`, with `v(e_k(T − 1)) ≥ k` since `v(x − 1) ≥ 1` on `μ_N ∖ {1}` (`v(1 − ζ) = 1`, `v(2) = N/2`).

So `v_𝔭₂(e_m(T)) ≥ min_k [k + (N/2)·v₂C(t − k, m − k)] = min{k : C(t − k, m − k) odd}`, which Lucas' theorem reads off the binary digits.
At `(t, m) = (14, 7)` every `C(14 − k, 7 − k)` with `k < 7` is even, so `v ≥ 7`: the measured minimum. The 2-adic mass of a window entry
is a carry statement, as in the carry-layer sections.

**Mirror descent `[P]`.** A window form fixed up to a root of unity by an element `s` of the orbit group lives in the fixed field of `⟨s⟩`,
and its local densities are those of that field: for `s = −1` and `ℓ ≡ −1 mod N` the residue degree halves. The orbits enter the mass
law as Galois descent of the form's field of definition.

**What it says about B.** Small-syndrome lines at small conductor are budget-limited, and the budget binds at every prime above about
`2^{19}`; this is the heights regime, not B's. For syndromes of size `p` the budget per entry is about `N(b + t)/2` bits and never binds, so
the toy regime for B is random lines over `F_ℓ`, not integer lines. The mass law's product over primes is therefore a **constrained**
product: factors multiply only while their combined norm fits the archimedean mass. `[D]`

## 6¾. Primes as orbit elements; the square-norm theorem; the budget is the fold profile (2026-10-21, later)

**Every prime is an orbit element `[P]`.** A prime `ℓ` acts on `μ_N ⊂ F_{ℓ^f}` by its Frobenius `x ↦ x^ℓ`, an element of the Galois
part of the orbit group, of order the residue degree `f = ord(ℓ mod N)`. For `ℓ ≡ 1 mod 4` with `v = v₂(ℓ − 1)`, `⟨ℓ⟩ = 1 + 2^vZ/N`, and
the Frobenius orbit of a primitive point `ζ^i` is `ζ^i·μ_{N/2^v}`: **the fibre of the fold down to the prime's horizon `2^v`.** For
`ℓ ≡ 3 mod 4` the orbits are fold fibres composed with the mirror `x ↦ 1/x`, horizon `2^{v₂(ℓ+1)}`. The prize prime, fully split, is
the unique case of trivial Frobenius: no fold is available to a decoder over it, which is why Guruswami–Rudra's correlation is absent
there. Chebotarev puts density `2^{1−v}` of primes at rung `≥ v`.

**Square-norm theorem `[P]`.** Let `E ∈ Z[ζ_N]` satisfy `σ_{−1}(E) = E/w` with `w ∈ μ_N` (every self-complementary window form, e.g.
`e_{t/2}` by the mirror law `e_j(T^{−1}) = e_{t−j}(T)/e_t(T)`). Pairing each Galois element with its composite with `σ_{−1}`,
> `N(E) = Π_{σ ∈ G⁺} σ(E)² / σ(w) = P²/W`, `P ∈ Z[ζ_N]`, `W ∈ μ_N`,
so `√(N(E)·W) ∈ Q(ζ_N)`; the only quadratic irrationalities of a 2-power cyclotomic field are `√−1, √2, √−2`, hence
**`N(E) ∈ {m², 2m²}` and the odd part of the norm is a perfect square.** Measured: all `470 712 320` nonzero `e_7(T)` at `N = 32` and all
`7616` at `N = 16` `[T]`. Consequence, the sharp budget: `𝔩 | E ⟹ 𝔩̄ | E`, so `ℓ^f | M := √N_odd(E)` for `𝔩 ≠ 𝔩̄` and `ℓ^{f/2} | M` for
conjugation-stable `𝔩` (`ℓ ≡ −1 mod N`): zero violations in `706 192` accident events `[T]`. Accidents of a mirror-symmetric form come
in neutral pairs; its anti-real divisor is trivial.

**The budget is the fold profile `[P]`+`[M]`.** By the peeling identity `e_j(T) = Σ_i (−1)^i e_i(X)·e_{j−2i}(F)` (`X` the squares of the
antipodal pairs, `F` the pair-free core), a set with `m` pairs has `e_7` built from records of a core of `14 − 2m` points; at `m = 6` it is
`±e_3(X)·(x + y)`, a level-16 record times a cyclotomic unit. Measured mean `log₂ N_odd` by pairs at `N = 32`: `27.7, 26.4, 23.1, 18.8,
14.5, 9.3, 2.2` for `0..6` pairs, and the pure-2-power fraction rises to `0.87`; by arcs the law is non-monotone and the arc prediction
(Gaussian binomials) holds only to about six arcs. So the odd norm, hence the number of primes within budget, is a monotone function of
how fold-closed the set is: the sporadic layer is small-prime because fold-closed sets are small-norm.

**The prime number theorem in the tail `[M]`+`[D]`.** Given the budget `M ≥ ℓ^{f⁺}`, the conditional accident rate exceeds `ℓ^{−f⁺}` by a
factor growing with `ℓ` (`1.3` at `97`, `2.0` at `5·10³`, `4.3` at `10⁵`, `8.6` at `9·10⁵`). Reading: far in the tail of `log M`, a set within
budget has `M` just above `ℓ^{f⁺}`, so its top prime-ideal factor has norm about `ℓ^{f⁺}` and the chance that it is the given one is the
inverse density of prime ideals in that window, which grows like `ln ℓ` and faster as the tail steepens. Two-prime repulsion is about
twice the budget prediction (`0.49` against `0.76–0.94`), and three-prime events four times rarer than budget: to be re-read with `M²`.

**Random lines over `F_ℓ` `[M]`.** `N = 32`, `t = 14`, margin 2, exhaustive, 20 lines per prime for ten primes `97 … 9857`: bad sets
divided by `C(32, 14)/ℓ` equal `0.9995 ± 0.0022`, spread at the Poisson level, no decay in `ℓ`. This is Conjecture B's regime at toy
scale: unstructured lines sit on the random rate exactly, and everything else in this note is about what structure adds.

## 6⅞. Experiments E1–E3 (proxigap-d0, 2026-10-21) and the question of bypassing B

**Frobenius descent law, exact `[M]`+`[P]`.** Over `F_q = F_{ℓ^f}` the code on `μ_32` is stable under `φ: u_y ↦ (u_{y^{1/ℓ}})^ℓ`, value
Frobenius composed with coordinate Frobenius, and the `φ`-fixed lines are those with syndromes in `F_ℓ`. For such a line and a set of
exact Frobenius period `d | f` the windows lie in `F_{ℓ^d}`, so the bad rate is `ℓ^{−d}`, an enhancement `ℓ^{f−d}` over the random rate.
Measured at `N = 32`, `t = 14`, margin 2, primes of residue degree 2, 4, 8 and both signs: ratios `0.94–1.09` throughout, exact over all
invariant sets where enumerable. Random lines over `F_q` show no preference for invariant sets and sit at the random rate for every
`f` and sign (`E2`, ratios `0.96–1.07`, Poisson spread). `F_ℓ`-valued words are not the right ensemble and show no enhancement. So
"every prime is an orbit element" is now measured: the Frobenius of a non-split prime enlarges the isotropy group of rational lines and
adds Frobenius families at exactly the residue-degree collapse, and the split prize prime is the case with none.

**`N = 24` `[M]`.** Random lines at `0.9995 ± 0.014`. Symmetric lines show pull-backs only, "full cosets carry the bottom code", no
reduced alphabet on 3-orbits for random symmetric lines (alphabets need extremal lines, as at `N = 32`). The line-free sets with
`det M_S = 0` are characteristic-zero objects (`3672` at `t = 9`, `612` with `e_2(S) = 0` at `t = 10`, the same at every prime).

**Repulsion revisited `[M]`.** Counting real primes with conjugates merged, two accidents at different `ℓ` are independent (`1.05×`),
two non-conjugate primes above the same `ℓ` are `1.48×` enhanced, and the cut is at `k ≥ 3` (`0.17×`, `0.004×`). The `M`-budget alone
over-predicts pair repulsion (`1.73×`); the budget is a constraint, not the whole distribution.

**Can B be bypassed? `[D]`** Three partial bypasses exist and no full one.
1. *All lines but a fraction, at every prime* `[P]` in shape: the pair law is pure incidence (resultants of locators have 2-power norm),
   so random lines are Poisson at every prime; Chebyshev gives MCA up to the structured threshold for all but a `2^{−(b−λ)}` fraction of
   lines. Higher moments over lines would shrink the exception, and the union bound closes at order `k ≈ 2^{30}`; but the `k`-th moment
   involves configurations of `k` locators whose Sylvester minors have general norm, and their rank drops at `p` are B again.
2. *All primes but a fraction, for integer lines*: heights; exact for structured families and specific pencils, slack by `p^{a−2}` for
   general lines, and undefined for `F_p`-lines, which have no canonical lift.
3. *The conditional theorem*: everything proved, B stated line-free as the single hypothesis.
A full bypass would need the prize statement not to depend on the field, which it does; the structured half is unconditional and
already an attack, the field half is B.

## 6.9. Reframing the field half `[D]`

**The quantifier lemma.** Two averaged statements are provable in shape: for every prime, all but a `2^{−(b−λ)}` fraction of lines
(pair law, Poisson); for every integer line, all but a small fraction of primes (heights, once the minors of a set are shown coprime on
average, the arithmetic degree of `G2`). The prize needs the corner "every prime, every line". No averaging reaches it: with `2^{2nb}`
integer lines of height below `2^b` and `2^b/(bN)` primes, a per-line exceptional fraction `f` allows every prime to own a bad line unless
`f < 2^{−2nb}`. So the corner is B, and it is reached only by structure (an inverse theorem) or by changing the question.

**Reframing 1, the mathematical content is characteristic zero.** Over `Q(ζ_N)`, with integer words of height `≤ H` and challenges in
`[0, 2^b)`, badness is an exact polynomial identity, so the bad challenges are the characteristic-zero zeros: Laurent's torsion cosets
and the Lam–Leung isolated points, nothing else. The proximity gap over `Q` is therefore exactly the structured theorem, Conjecture A
alone, with threshold `δ* = 1 − ρ − c*(ρ)/(2(b − λ))` and no field half. The statement over `F_p` equals this plus the reduction layer.
This is the theorem to state and prove in full generality; it is the information-theoretic content of the prize.

**Reframing 2, the reduction layer as a falsifiable assumption.** In the Forney language the field half is one property of the prime:
> `(Gen_p)`: no configuration of locators has a Forney partition over `F_p` more unbalanced than over `Q` by more than the random rate.
Equivalently the gapped counts `N(p; N, j, h)` equal their characteristic-zero part plus `C(N, j)p^{−h}·2^{o(N)}`. `(Gen_p)` is
line-free, stated for one explicit variety `X_h`, implied by B and implying it, and of the same type as the collision-resistance of
algebraic hashes over `F_p`: a property that is tested, not proved. For deployed security the computational form suffices: no efficient
algorithm finds a line whose bad-challenge count exceeds the structured bound, since an accidental excess has no structure to search by.
The TOY32 runs are tests of `(Gen_p)` at small conductor for a prize-shaped prime.

**What is not a reframing.** Extension fields (the trivial `p^{1−f}` for base-field words stops after one batching round), product
rings (coincident accidents still need a pointwise bound at each prime), moments over lines (the third moment is the problem), lifting
to a chosen integer line (every lift carries its own accidents).

## 6.95. The lattice register, and two corrections from the corpus `[D]`

**It is a lattice problem, in the sense the lattice lane already fixed.** The degree-one prime `𝔭 = (p, ζ_N − ω)` is, in the power
basis, the knapsack lattice `{v ∈ Z^{N/2} : Σ v_i ω^i ≡ 0 mod p}` of determinant `p`; an accident is a structured vector in it (a ternary
vector for a monomial line, the corpus's TIV; in this note's language the coefficient vector of a configuration subresultant). The
corpus states the field half in four registers, `ℓ∞`-SVP, cube emptiness, ternary Ring-SIS, density-½ knapsack, and in each the task is to
certify absence; it is decidable per prime by lattice reduction in dimension `N/2` up to `N ≈ 1024`, Minkowski certifies absence only
for `p > L^{L/2}`, and at the prize scale the Gaussian heuristic puts `λ_1(𝔭) ≈ √(N/4πe) ≈ 2^{11}`, so the ideal is full of short
vectors and the question is the count of a thin algebraic family among them, a regime where reduction, Minkowski and smoothing say
nothing. The lattice register is therefore a restatement, as the corpus itself records ("six languages, a table of contents").

**The sharpest exhibit of the gap, from the trace form.** For a monomial line the count is `(3^L + Tr_{K/Q}(u_0))/p` with
`u_0 = Π_{x∈μ_N}(1 + ζ_p^x + ζ_p^{−x})` a cyclotomic unit of the Gauss-period field (corpus `M.tiv_count_is_the_trace_of_one_unit`). Its
conjugates are `Π_{z∈yμ_N} (1 + 2cos(2πz/p))`, and since `∫ log|1 + 2cos θ| dθ = 0` (Mahler measure one), an equidistributed coset gives
`|u_0^σ| = 2^{O(√N)}` while the trivial bound is `3^N`. The count is random-rate as soon as `max_y Σ_{z∈yμ_N} log₃|1 + 2cos(2πz/p)| ≤ N(½ − ε)`,
which holds if every coset `yμ_N` is equidistributed on the circle `R/pZ` to within a constant factor at a fixed scale. So **B for one
condition is implied by: no coset of `μ_N` is lumpy at constant scale on the circle**, one line of geometry about `N` points, true in every
model, and open: the known Gauss-period bounds save `p^{−γ}` with `γ ≈ 10^{−6}`, not a constant. For `h ≥ 2` conditions even constant-factor
cancellation per term is insufficient (the entropy identity of §4¾), so the lattice form of the general B is the joint emptiness of `h`
coupled knapsacks, with no per-term route.

**Two corrections.** (i) The prize's quantity is information-theoretic, soundness against an unbounded prover, so a computational form of
`(Gen_p)` serves deployed security but not the prize (corpus `K.complexity.the_currency_is_a_count_with_a_threshold`). (ii) Reframing 1
is stronger than an analogy: the safety half is upper semicontinuous and a single first-order sentence, so the theorem over `C` gives the
theorem over `F_p` for every `p ≥ p_0(N)`, with `p_0` **ineffective** by compactness (corpus
`K.complexity.the_safety_half_transfers_from_characteristic_zero_but_ineffectively`). The characteristic-zero theorem is the `F_p` theorem
for all large primes at fixed conductor; the prize regime `N ≈ p^{0.1}` is where no effective threshold reaches.

## 6.97. G1–G4 at prize-shaped primes (proxigap-d0, 2026-10-21): the heights theorem at the toy, and everything characteristic zero

**The Parseval–AM–GM budget `[P]`.** For `A ⊂ μ_N` with `s` points not in an antipodal pair, `S_c = Σ_{a∈A} ζ^{ca}`, Parseval over the odd
characters gives `Σ_{c odd} |S_c|² = (N/2)·s`, the conjugates of `e_1(A)` are the `S_c`, and AM–GM over the `N/4` conjugate pairs gives
> **`|N(e_1(A))| ≤ s^{N/4}`.**
So for `p > s^{N/4}` no prime above `p` divides a nonzero `e_1(A)`: accidents in the first power sum are impossible, and the gapped counts
`N(p; N, j, h)` equal their characteristic-zero part for every `h ≥ 1`. At `N = 32`, `s ≤ 14` gives `2^{30.5} < 2^{32.3}`: at every TOY32 prime
the toy is exactly characteristic zero (measured: `0` accidents over 21 primes against `0.16–9.0` expected for `h = 1`; max `log₂ N_odd(e_1)`
`29.0` against the bound `29.46`). At `N = 64` the bound is `s^{16} ≤ 2^{48}` and one rotation class of accidents appears at a `2^{30}` prime
(`64` against `66.6` expected). The horizon of heights is therefore `N ≲ 4b/log₂N` for one power sum and shrinks with the degree of the
form: the TOY32 note's "smallest toy where safety needs structure" is exact, since at `N = 32` the field half is this theorem and the
whole question is A.

**Characteristic-zero gapped sets `[T]`.** At `N = 16, 32`, every zero of `e_1 = ⋯ = e_h = 0` is a union of `μ_d`-cosets with `d > h`;
no isolated zeros (stabiliser histograms in `g1_32.txt`). At `N = 64`, `j = 8`: `35960` (`h = 1`), `120` (`h = 2`), all coset unions.

**Arithmetic degree `[M]`.** Over all `471 435 600` fourteen-subsets of `μ_32`, `log₂ N(Z[ζ]/(e_1, e_2))` has mean `0.0416`; the ideal is `(1)`
for `99.51 %` of sets; the random-ideal prediction's split-prime part is matched at every split prime (`0.98–1.09`), and the whole
excess over the prediction is the primes `17` and `7` of §224. The 2-part vanishes identically because `e_2 ≡ C(14,2) = 91` is odd.
So the averaged field half, coprimality of the minors over primes, is random at split primes, with the small-prime charges as the
only deviation.

**Forney partitions are characteristic-zero invariants `[M]`.** `6.6·10⁶` k-tuples (`k = 2..5`) at `5 440 012 289 ≡ 2 mod 3` and
`5 574 230 017 ≡ 1 mod 3`: zero rank accidents; `2.4·10⁶` index vectors: zero partition changes between `Q` and either prime. Uniform tuples
are balanced given the gcd (`97.3 %`, `99.3 %`, `99.9 %` at `k = 3, 4, 5`); the only syzygies that depend on the points being roots of unity
rather than generic are characteristic-zero and clustered (e.g. `(2,4)` with gcd `8`: `12` of `164`). No cross-ratio excess at `p ≡ 1 mod 3`.

**Symmetric lines at field-size primes `[M]`.** `N = 24`, five primes `≡ 1 mod 24` near `2^{30}` with non-smooth cofactor: random lines
`0` bad sets in `100` lines; symmetric lines carry exactly the two structured families on every line, identical counts across primes
(`μ_3, t = 9`: `Λ = 852`; `μ_3, t = 10`: `Λ = 260`; `μ_2, t = 8`: `Λ = 495`), nothing else.

**The horizon of heights, measured `[M]`+`[P]` (proxigap-d0, later).** Parseval for any `v ∈ Z[ζ_N]`: `Σ_{c odd}|v(ζ^c)|² = (N/2)‖v‖²`, so
`log₂ N(v) ≤ (N/2)log₂‖v‖`. For `e_1` this gives `(N/4)log₂ t` and is nearly attained (climbed maxima `29.0, 76.0, 175.1, 394.8` bits at
`N = 32, 64, 128, 256` against bounds `29.5, 77.5, 189.5, 445.5`), so the field half for the first power sum is a theorem for
`N_h(b) ≈ 4b/log₂b` (`32, 32, 64, 128` at `b = 32, 64, 128, 256`). For `e_2` the horizon is about twice that. For the middle two-column minor
`D = e_me_{m+1} − e_{m−1}e_{m+2}`, the object that carries a general line's accidents, the measured maxima are `92, 376, 1233, 3604` bits,
growing like `0.22·(N/2)·t`, quadratically in `N`, and the naive bound (`389` at `N = 32`) is useless: **heights prove nothing about the
pencil minor at any conductor for `b ≤ 64`, and at `b = 256` only up to `N = 32`.** The minor's cancellation is invisible to Parseval.
Mean `log₂ N_odd` of `D` for a random set: `48, 220, 852, 3005` bits.

**Reading.** At every conductor the experiments can reach, with primes shaped like the prize's, the field half for gapped sets is a
theorem by heights, and for general lines it is random-rate as measured; the structured half is the whole content. The prize regime is the one where `N ≫ 4b/log₂N`, and nothing measurable at `N ≤ 64` can
speak to it; the toy's job is to test the structured theorem, which it does.

## 6.985. Random pencils at the TOY32 primes are Poisson (experiment lane, 2026-10-22) `[M]`

Requested by session f8 before it ended, delivered to the direction-space session. `RS[F_p, μ_32, 16]`, margin 2, `t = 14`, pencils
`s_u = s_{u0} + λ s_e` with `s_w` fixed; each of the `471 435 600` sets is bad for exactly one `λ_T = −D_0/D_1`, so one enumeration gives the bad-set
count of every line of the pencil. At `p_1 = 5 440 012 289` (two pencils) and `p_2 = 5 574 230 017` (one pencil), the number of lines with `k` bad sets
against `p·Poisson(k; μ)`, `μ = C(32,14)/p = 0.08666` and `0.08457`: ratios `1.000001` and `0.99997–1.00001` at `k = 0, 1`; `1.00034, 1.00033,
0.99994` at `k = 2`; `1.0009, 0.9992, 0.9992` at `k = 3`; `1.002, 1.010, 1.006` at `k ≥ 4`; maximum multiplicity `6` in each pencil (about `3` lines
expected). Colliding pairs against `C(D, 2)/p`: `1.00038, 1.00027, 0.99990` (`z = +1.7, +1.2, −0.4`); the two `p_1` pencils' `2·10^7` colliding pairs
have empty intersection (`0.004` expected); no degenerate sets; nothing different at `p ≡ 1 mod 3`. Validated against a full census at `p = 12289`
and a Python recheck of `10^5` sets. Random one-parameter families only, not adversarial lines. Report and code in the experiment lane's
scratchpad (`pencil_toy32/REPORT.txt`, `pencil.c`, `check.py`). The prize is not proved.

## 7. Status

The mechanism is fold/unfold; the recursion is exact at every level and over every field; the structured law is its RG
invariant evaluated at the horizon; the threshold is `b − λ ≥ 2H(δ)/(1 − ρ − δ)`. Conjecture A is the statement that the folds
are the only fixed points; Conjecture B is the statement that the random field is random at one prime, uniformly over twists at
the horizon. The prize is not proved.
