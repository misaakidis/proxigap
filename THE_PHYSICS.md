# THE_PHYSICS
### The framing transferred to physics: partition functions, Bragg peaks, forbidden symmetries, and the one theorem physics never proves
**2026-08-19, round 345.** Companion to `THE_TORSION.md`, `THE_OBJECTS.md`, `THE_ADDRESS_ROWS.md`.
The campaign has carried physics readings since R111 (fugacity, REM, condensate, midgap states);
this document collects them and then transfers the *new* framing — address rows, the Merkle
collapse, the involution correlation, `(H)` — where the translation turns out to be exact enough
to name the open problem's genre. Tags: **[cited]**, **[fresh]** (this round's transfer).

---

## 1. The standing dictionary [cited]

| program object | physics object | round |
|---|---|---|
| the gate `\sum 2^{-w(ε)}` over `𝔮𝔭` | a **lattice-gas partition function** at fugacity `x = 1/2`, constrained by a conservation law (membership in the relation lattice) | R111, INSIGHTS #10 |
| fugacity `1/2` | simultaneously the positivity threshold, the Plancherel point of the model set, and the Perron–Frobenius boundary; **Lee–Yang zeros** enter the unit circle exactly there | INSIGHTS #10 |
| the crystal | a **Bose condensate** occupying one mid-dimensional flat; equivalently the **model set** (cut-and-project) whose diffraction is pure-point | GEOMETRIC_PRIZE §2 |
| the margin `\sqrt{πn/4} = 2^{3.83}` | the **one-loop determinant** around the antipodal saddle; the prize asks whether the semiclassical expansion of the fold instanton is one-loop exact | GEOMETRIC_PRIZE §5 |
| the certificate | a **spectral gap** `[16, 126]` in the shell spectrum | GEOMETRIC_PRIZE §4 |
| the 512 torsion units | **symmetry-protected midgap states** — in-gap levels that are *allowed* because a symmetry pins them | GEOMETRIC_PRIZE §4 |
| a char-`p` accident | an **unprotected impurity level** — a bound state in the gap with no symmetry to its name; `THE_TORSION.md`'s *counterfeit torsion*, verbatim | R281-C + [fresh naming] |
| the fold | an exact **block-spin RG step** (Maschke = losslessness); the tower is the flow; the crystal is the covariant (fixed-point) solution | R139, R148 |
| RSD | "**no accidental impurities**": among stable flat tori the cubic torus is hottest — Kac's question in the needed category | GEOMETRIC_PRIZE §4 |
| quenched vs annealed | the **frozen REM**: annealed mass `2^{-114}` sits in typically-empty shells; the named prime is the quenched sample — no moment method crosses from density to the point | R138, GEOMETRIC_PRIZE §4 |
| `\Theta_𝔭(x)` | the **weight enumerator as a Gibbs sum**, `x = e^{-β}`, energy `= ℓ^0` weight, `β_c = \log 2`; heat capacity `d/dx\log\Theta` | R284, R286 |
| transfer operator `\mathcal{L}_x` | a **positivity-preserving quantum transfer matrix** on `𝔽_p` exactly for `x ≤ 1/2`; Grover-shaped, Perron–Frobenius below criticality | R286 |
| half-orbit phase `\Phi(λ)` | a **Bohr–Sommerfeld action**; `(−1)^{M(λ)}` is its **Maslov index** (turning points = Lee–Yang crossings) | R286 |
| relation set `𝔭 ∩ \{0,\pm1\}^h` | a **cut-and-project model set** with a `p`-adic window; diffraction = R284's character sum; Ammann–Beenker at `n = 8` | R285 |
| horizon partition function | **2-sparse**: `\prod_{t∈μ_n}(1+xt) = 1-x^n`; the first non-sparse cyclotomic is `Φ_3`, which *is* the ternary kernel | R289 |
| Esseen at `x ≤ 1/2` | the classical Littlewood–Offord bound becomes an **identity** exactly at the Lee–Yang/Plancherel threshold | R309 |
| Johnson, rung 53 | the **packing-to-covering window's lower edge** (`s = \sqrt{nk}`); counting stops proving safety | R333, GRAPH_PRIZE §4 |
| Elias, rung 1 | the **volume-to-structure handoff**: the generic fiber dies, only torsion remains inhabited | R341 |

Older, exact, and *not this document*: `notes/THE_PHYSICS_IT_IS.md` identifies Conj:SA with
non-diffractive 3→3 scattering / the `L^6` Strichartz estimate on a ring. That dictionary is
closed. The transfer below is of the *address / Merkle / involution / `(H)`* framing.

---

## 2. The new framing, transferred [fresh]

The four nouns of R342–R344 (`THE_TORSION`, `THE_OBJECTS`, `THE_ADDRESS_ROWS`) already have
physics names in §1. What is new is that the *coordinate system* and the *collapsed seam* transfer
term by term — not as metaphor, as the same formulae under a different heading.

| program object (R334–R340) | physics object | why the match is exact |
|---|---|---|
| address rows = `\mathrm{Spec}` over `\{2,p\}` (337-A) | **reciprocal space, split into two modules** | odd rows = the 128 split primes = the **Bragg module** of the crystal (Galois orbit of `𝔭`); even rows = the `𝔮`-tower = the **inflation / phason module** of the model set (internal space of cut-and-project). A collision is a conservation law in one of the two momenta. There is no third module **[cited: 337-A; phason naming fresh]** |
| two odd rows | a **double Bragg condition** of intensity too small | two Galois rows put the same ternary in an ideal of norm `p^2`; 335-C says that channel is empty — two independent crystal-momenta cannot be conserved by a sparse relation |
| mixed signature `(odd, even)` at rung 2 | the only surviving **umklapp**: one Bragg peak plus one phason coordinate | Galois row + tree row; 335-C does not kill it; 337-B delegates the tree half to a clean child. The dangerous channel is phonon–phason coupling at the zone boundary of the last fold |
| Merkle collapse `θ_{128} = 1 + ξ_{128}` (337-C) | **the RG flow is free in the IR** | `ξ_h = 0` for every `h ≤ 64`: every block-spin step below the root is lossless *and relation-free*. The only relevant operator sits at the UV of the last fold — one coupling, the root glue |
| `T(λ) = \prod_{j<64}(1+\cos(2πλγ^j/p)) ≥ 0` | the **diffraction intensity** of one child orbit, Plancherel-normalized | `\|T\|_1 = p` *exactly* (337-B upgraded vanishing to a partition-function normalisation); `T(0) = 2^{64}` is the forward beam; spikes are **Bragg peaks** of the half-orbit model set **[cited: 338-A, R285]** |
| glue `θ = \frac1p\sum T\,T∘ι` (338-A) | a **two-copy correlator** of a positive field under a residual involution | `ι : λ⟨γ⟩ ↦ αλ⟨γ⟩` is fixed-point-free on orbit space — there is no momentum at which the two copies are the same copy. The `λ = 0` term `2^{-127}` is the disconnected product, now an identity, not a model |
| 338-B's no-gos | **max bounds and energy bounds cannot see a peak-coincidence** | pointwise cancellation false by 17 bits (trivial quadruples force spikes); `L^2` cannot distinguish the involution correlator from the autocorrelation. Spectroscopy of accidental degeneracy is an `L^1`-overlap of supports, not an `L^∞` or `L^2` statement |
| spikes as Mahler events (339-C) | **`ℓ^0`-corner resonances**, invisible to every quadratic functional | `T(λ) > O(1)` is a geometric-mean condition (`+63` bits over typical). Ridge (smooth `ℓ^2`) cannot certify Lasso (sparse `ℓ^0`) — Insight #11, now on the dual |
| `(H): T(α^{-1}Λ_{0.9}) ≤ p\cdot 2^{-64}` (339-B) | **64 bits of Bragg mass on the involution-shift of the spike set** | 287-B is this one mass statement, linearly. The trivial bound is the whole partition function `p`. The seam is a 64-bit saving on one explicitly characterized set of peaks |
| duplication `T\,\tilde T = 2^{-64}\tilde T(2λ)` (340-A) | **one spike geometry, doubled** | the two parity sectors (zone-centre peaks of `T`, zone-boundary peaks of `\tilde T`) are images under `λ ↦ 2λ`. Half the gate has **no forward beam** (`\tilde T(0) = 0`, 339-E) |
| two spheres `V ∩ (-α V)` (337-D) | two copies of one **powder pattern**, rotated onto each other | the ultrametric spheres (tree cells) kiss nowhere; the Euclidean shells of `𝔭` kiss only here; both have been transported into the rung-1 line. Accidents are overlapping rings on a Debye–Scherrer film, not hash collisions |

> ### **The translation in one sentence.** Reciprocal space *is* the address matrix; the
> diffraction of each child *is* `T`; the last fold *is* a residual involution with no fixed
> peak; and the seam *is* the question whether those two copies of one diffraction share a
> Bragg peak of enough mass. That question has a name in physics, and physics does not prove it
> for named samples. §6.

---

## 3. Partition functions [cited identities, fresh headings]

Four exact sums, one temperature:

1. **The lattice gas** (284-A). `\Theta_𝔭(x) = \frac1p\sum_λ\prod_i(1+2x\cos(2πλα^i/p))`.
   Factors nonnegative iff `x ≤ 1/2`. Lee–Yang zeros collide at `z = −1` at criticality and
   sweep to `μ_3` at `x = 1`. The campaign's Banaszczyk weight `q = 0.5052` is **0.0052
   supercritical** — positivity closed on both flanks because it was the wrong side of a phase
   boundary, by five thousandths **[cited: R284, R156, INSIGHTS #10]**.
2. **The child diffraction** (338-A). `T(λ)` is `\Theta` of one child, at `x = 1/2`, before
   pairing. Tower-cleanliness (`θ_h = 1` for `h ≤ 64`) makes `\|T\|_1 = p` an identity: the
   IR theory has partition function 1, and `T` is a probability density on `𝔽_p` times `p`.
3. **The two-copy sum** (339-A). `θ_{128}(1/2) = 1 + 2^{-127} + \mathrm{Cov}_ι + O(2^{-190})`.
   The disconnected piece is the vacuum; 287-B is a covariance bound on a centered spike field
   under a free involution. Splitting `f = f^+ - f^-` destroys the cancellation that makes the
   clean case work — the object is genuinely a correlator, not a Gibbs measure of a larger gas.
4. **The collapsed tower** (337-C). `θ_h = θ_{h/2}^2 + ξ_h` is Kadanoff's block-spin map with
   an interaction term; `ξ_h = 0` below the root says the flow is Gaussian (free) in the IR;
   `θ_{128} = 1 + ξ_{128}` says the whole UV content of the named prime is one coupling.

The frozen REM (R138) is why (1)–(4) do not finish: the annealed partition function is carried
by typically-empty shells (`m_{\mathrm{ann}} = 92 < m^* = 126`). Physics computes `E[Z]`; the
prize evaluates `Z` at one sample. That is the same sentence as Insight #14 (the wall is
selection), now with the sample named as a diffraction pattern.

---

## 4. Bragg peaks [fresh transfer of cited formulae]

A model set diffracts: its autocorrelation is positive-definite and its diffraction is a
positive measure, pure-point when the window is nice **[cited: R285]**. At fugacity `1/2` the
weighted count *is* that diffraction (Plancherel). Hence:

- **Allowed peaks** are the torsion orbit — the 512 midgap states, the first shell `N_1 = 2h`
  that cancels against `ℤ^h`, the crystal. These are the peaks the point group demands. They
  are Kramers / crystal-symmetry degeneracies: *protected*.
- **The forward beam** is `T(0) = 2^{64}`. In the two-copy sum it produces the identity term
  `2^{-127}`, which is not an accident.
- **Spikes of `T` off zero** are additional Bragg peaks of one child. 338-B proves they exist
  and are large (`\max|T_1| ≥ 2^{68}`): the half-orbit is *not* flat. A dirty prime is not
  "has peaks" — every admissible prime has peaks — it is **peaks of `T` that sit on peaks of
  `T∘ι`**.
- **`(H)`** is a mass bound on that coincidence: the involution-shift of the spike set
  `Λ_{0.9}` carries at most `2^{-64}` of the `T`-mass. In powder diffraction: the rotated film
  does not put a bright ring on top of another bright ring, up to 64 bits.

The two-sphere form (337-D) is the same film in direct space: `V` is the set of momenta a
clean child can carry; `-α V` is the involution copy; their intersection is the accidental
Bragg condition, weighted by sparsity. Heuristic emptiness is `|V|^2/p = 2^{-52}` of points,
`2^{-127}` of mass — the two arms of 335-D, now one Debye–Scherrer overlap.

---

## 5. Forbidden symmetries [fresh]

Three restriction theorems, already proved in other languages, become one crystallographic
picture.

**5.1 What the lattice is allowed.** Periodic crystals admit 2-, 3-, 4-, 6-fold rotation;
8-fold is *crystallographically forbidden* and is the signature of the Ammann–Beenker
quasicrystal — which is the archimedean shadow of `ℤ[ζ_8]` **[cited: R285]**. The prize's
`n = 256 = 2^8` is that construction at the 2-power whose certificate floor, Elias gap, and
allowance coincide. The allowed symmetries of the domain are the torsion filtration and the
`1+n` dihedral involutions — turn and fold, the Clifford group, Gottesman–Knill
**[cited: INSIGHTS #5–6]**. Everything the adversary is allowed to do is a point-group
operation of this quasicrystal.

**5.2 What is incommensurable.** Johnson's rung 53 is the geometric mean `\sqrt{nk}`, the
Hoffman / Delsarte / pair-collision edge — and **it is not a node of the dyadic ladder**
(`a = d+1 ∈ \{2,3,5,9,17,33,65\}` jumps 33 → 65 across it) **[cited: GRAPH_PRIZE §4]**. In
the crystal, 53 is not a crystallographic direction: graph methods live along an axis the
torsion never sees, and the torsion lives on an axis the Johnson scheme never sees. That is
why the community's proofs sit at `a ≥ 53` and the prize at `a = 2, 3`. A forbidden symmetry
in the strict sense — a critical set that is not a lattice vector.

**5.3 What would be accidental.** A char-`p` accident is a Bragg peak not demanded by the
point group: occupancy of one odd address row by a ternary that 281-A, in characteristic 0,
has already classified as *impossible* except by antipodal symmetry. 281-C is the frontier
post: a symmetric value lands in `μ_n` either for the torsion reason (allowed peak) or for
the divisibility reason (impurity peak) — *and for no other reason*. "No third arm" (335-D,
corrected by 337-C) is the crystallographic restriction for this sample: the only place an
impurity can sit is the root-fold umklapp, one Galois row, one involution pairing.

Protected midgap versus unprotected impurity is the whole torsion economy of
`THE_TORSION.md` §4, in spectroscopic language. The 512 are allowed because `μ_{512}` pins
them. An extra shell vector at `w = 64` would be a level in the gap with nothing pinning it.

---

## 6. The one theorem physics never proves [fresh; the genre]

Physics *does* prove:

- **selection rules** — a symmetry forbids a transition, or pins a degeneracy (Kramers,
  crystal point groups, Landau's working rule that degeneracies come from symmetry);
- **typical spectra** — Wigner–von Neumann: accidental degeneracies of a real symmetric
  family have codimension 2, hence measure zero; Berry–Tabor for integrable systems;
  Hecke equidistribution of primes on `Pic^0` **[cited: GEOMETRIC_PRIZE §4]**;
- **ensemble averages** — the annealed REM, 143-A's density `≤ 2^{-101.7}` of exceptional
  fields, 288-A's average glue.

Physics does **not** prove, for a Hamiltonian you can write down:

> *this named sample has no accidental degeneracy.*

That sentence is never a theorem. It is a computation (diagonalize this matrix), a conjecture
about a class (RSD: the cubic torus is hottest), or a folk rule (Landau: there are no
accidental degeneracies). Wigner–von Neumann says the named matrix *probably* does not
cross; it does not say the prize's prime does not. Kac's question — can one hear the shape of
a drum; among stable flat tori is the cubic hottest — is the same sentence in spectral
geometry, and RSD is its lattice form **[cited: GEOMETRIC_PRIZE §4]**. The frozen REM says
why averaging cannot substitute: the annealed mass lives in typically-empty shells.

`(H)` is that sentence, with every constant written. The sample is one admissible prime. The
spectrum is the diffraction `T`. The residual symmetry is a fixed-point-free involution on
orbit space (so Kramers does not pin a coincidence — there is no momentum at which the two
copies are forced to share a peak). The demand is 64 bits of mass off the shifted spike set.
Almost all samples satisfy it with room **[cited: 288-A, 143-A]**; RSD bypasses it; the named
prime, unconditionally, is open. **The genre of the open problem is named-sample
accidental-degeneracy of a quasicrystal diffraction under a residual involution.**

That is also Insight #14, the selection wall, and `THE_TORSION.md`'s "does the named prime
mint counterfeit torsion," and `THE_ADDRESS_ROWS.md`'s "is one specific row of one specific
prime occupied." Three documents, one spectroscopic sentence.

---

## The square, in this language

Cells are the IR of an exact block-spin flow (clean below the root). The cheap fiber is the
one conservation law valued in the point group rather than in `𝔽_p`. The crystal is the
protected Bragg spectrum — the condensate, the model set, the midgap. The torsion is the
point group. The proved half of the campaign says: *the IR is free, the allowed peaks are
classified, the fibers are priced.* The open half says: *the named sample has no extra peak
under the last involution.* The prize is the second sentence.

---

## Fences

§1 is a dictionary of cited readings; the "unprotected impurity" name for 281-C is this
round's, the object is not. §2's Bragg / phason / umklapp / powder-pattern headings are
**[fresh] transfers** of identities proved in R284–R285 and R337–R340; they do not add bounds.
Cut-and-project and Plancherel at `x = 1/2` are R285's; identifying even address rows with
the phason module is a naming of 337-A, not a theorem in the quasicrystal literature.
§3's four sums are cited; the "Kadanoff / relevant operator" heading of 337-C is a reading.
§4–§6 are the genre claim: they classify the *kind* of statement `(H)` is, against named
theorems of physics (Lee–Yang, Wigner–von Neumann, Kramers, Kac, Landau's rule, crystallographic
restriction). None of those theorems is being applied as a lemma, and none would close `(H)`
without an input that distinguishes the designated prime. 338-B's no-gos and 339-B's conversion
are inherited as proved; `(H)` itself is not. The Conj:SA dictionary in
`notes/THE_PHYSICS_IT_IS.md` is a different identification and is not used here. No
computation was run.

**The prize is not proved.** Physics named the objects a hundred rounds ago — partition
function, condensate, midgap, frozen REM — and the new framing has named the *gap*: Bragg
coincidence of two copies of one diffraction, related by an involution that protects nothing.
That is the theorem physics never proves, and it is the theorem the prize is asking for.
