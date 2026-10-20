# Conjecture A as a free-fermion problem (2026-10-20, night)

**Gate corrections (lane R, round note §186 addendum):** Pauli blocking is equivalent to "bad, or correlated agreement, or `γ = ∞`" (a Schubert incidence); the padding lemma covers free single points only; the predicted random-wave numbers are a model `[D]`. Established names: Schubert incidence, bialternant, antipodally symmetric, `σ`-anti-invariant part, polyphase class.

Read with `notes/DIRECTION_FIVE_STATEMENTS_20261020.md` (Statement 4 and its restated programme) and round note §186 (harness
`experiments/o026uu_pauli_blocking.py`). Prior: the peer's one-line identification of margin-2 bad sets with lattice nodes of a Slater
determinant (`notes/CONJECTURES_A_B_STRATEGY_20261020.md`, "Free fermions"), and the August note `notes/dirac_slater_wick_ncg_gc.md`.
Conjecture B's physics (diffraction, structure factors) is in the peer's note; this note is the characteristic-zero side. Every entry of
§1 is an identity, not an analogy; §3 states which physics heuristics were tested and how they fared.

## 1. Dictionary (exact) `[P]`

| coding object | free-fermion object |
|---|---|
| evaluation domain `μ_N`, `N = 2^k` | ring of `N` sites, positions `a ∈ Z/N`, `x = ζ^a` |
| syndrome indices `0, …, D − 1`, `D = N − k` | a band `B` of `D` momentum modes |
| parity-check column `ν(x) = (x^m)_{m∈B}` | band-projected position orbital at site `a` |
| error set `T`, `|T| = t` | Slater determinant `|T⟩ = c†_{ν(x₁)}⋯c†_{ν(x_t)}|0⟩` of `t` fermions at the error sites |
| minor `det[x^r]_{x∈T, r∈R} = V(T)s_λ(T)` | amplitude `⟨R|T⟩` of `t` plane-wave fermions with momenta `R` at positions `A` |
| syndrome of a word | a one-fermion state in the band |
| line `(u, w)`, syndrome plane `Π` | two-fermion probe `c†_{s(u)}c†_{s(w)}` |
| `T` bad (incl. correlated agreement), Statement 3 | **Pauli blocking**: `c†_{s(u)}c†_{s(w)}|T⟩ = 0` |
| bad challenge `γ` | the probe direction `s(u) + γs(w)` already occupied by `|T⟩` |
| margin `a = D − t` | number of empty band modes; `a ≤ 1`: the band is full and every probe is blocked (the trivial row of the count table) |
| margin-2 coordinate line `x^{k+c₁}, x^{k+c₂}` | the two-hole eigenstate `B ∖ {c₁, c₂}` of nearest-neighbour hopping; bad sets are its exact lattice nodes |
| Chebotarev (prime `N`) | no lattice nodes of any plane-wave Slater determinant on a prime ring |
| parity split `T = T_e ⊔ ζT_o`, Galois `σ: ζ ↦ −ζ` | the two sublattices of the bipartite ring; `σ` is the sublattice (chiral) sign `(−1)^a` |
| pull-back along `x ↦ x^P` | configurations periodic under translation by `N/P` (zone folding) |
| class congruence `e_t(T) = const` ("charge") | fixed centre of mass `Σ a mod N` |

## 2. The mechanisms are selection rules

* **Spectators (padding lemma) `[P]`.** Pauli blocking is monotone: adding fermions never unblocks. So a family "core + `s` free points"
  lies in the bad set at margin `a` iff the core alone is bad for the same line (at margin `a + s`). The free single points of every
  positive-dimensional coset are spectators; this is the "all extensions" case of `\lemOnePoint`, integrated, and lane T's
  "every certificate is a padded core".
* **Translations: Bloch sectors, universal `[P]`.** A core invariant under translation by `N/M` (a union of `μ_M`-cosets) has a
  block-diagonal partial DFT matrix, one block per crystal momentum `r mod M`, each a generalised Vandermonde in the `M`-th powers of the
  coset representatives (the quotient problem). Rank is additive over sectors, so the core blocks the probe whenever some sector has
  fewer probe modes than cosets: **Bloch-sector Pauli blocking**. It needs nothing of the probe beyond its momentum content. That is
  why coset families are universal and why the subgroup lemma "transports the problem to the quotient domain": inside a sector the
  rank question is the same problem one octave down. The `μ₄`-coset plus two free singles at `(16, 2)` is the case of two holes in
  one sector, `c₁ ≡ c₂ mod 4`.
* **Reflection: parity, line-specific.** A reflection `a ↦ c − a` maps momentum `R` to `−R`. It gives a selection rule only for a probe
  of definite parity, which is the anti-self-reciprocal syndrome condition of `\lemRowId`. That is why reflection families are
  line-specific.
* **Centre of mass: the charge.** The class congruence is a fixed total position. The two-term line's whole zero set is one
  centre-of-mass sector.
* **Sublattice sign: the parity descent.** The even and odd components of §182 and §185 are the chiral-even and chiral-odd parts of the
  amplitude. A closed odd sublattice configuration kills the chiral-odd part for every line with coefficients in `Q(ζ_{N/2})`.

## 3. Conjecture A in this language, and the tested heuristics

**Physics form `[C]`.** Every exact node of a two-fermion-blocking amplitude on the `2^k`-ring is a symmetric core, blocked by a
selection rule of a subgroup of the dihedral group (Bloch sectors, parity, centre of mass), plus spectators; accidental nodes are
`2^{o(N)}` up to symmetry. M1 and M2 of round note §179 are the **completeness of selection rules**: a core whose block structure is
not a union of dihedral orbits is never blocked for all positions of its tied parameters.

**Random waves fail on the descent targets `[T]`.** Berry's random-wave model, with the Minkowski covolume `(N/4)^{N/4}` of `Z[ζ_N]` and
Gaussian amplitudes of the empirical variance, predicts the accidental nodes. Applied to the zeros of `h₂` at `N = 32` with a closed odd
class, it predicts `546, 1642, 2593, 4236, 5016` solutions at `t = 7, 9, 11, 13, 15`. The exact counts are **`0, 0, 192, 0, 704`**. The
reason `[P]`: the target of the reduced equation is chiral-odd one octave down, so its chiral-even part is again a homogeneous node
problem. Protection propagates down the tower, and random-wave statistics apply only off the symmetry-constrained sets, as they do
for eigenfunctions on symmetry lines. The `896` survivors have neither sublattice closed at the next octave; they solve
`p₁(X_e)p₁(X_o) = −S`, the open step of §182.

**Renormalisation picture `[D]`.** One descent step maps a node problem at level `N` to a pair of problems at level `N/2`: a homogeneous
chiral-even node problem and a chiral-odd product equation. An accident must survive every octave. The suppression per octave is the
quantity to estimate, and the data above say it is far stronger than the random-wave factor.

## 4. What it suggests next

1. **Completeness of selection rules (M1, M2).** Prove that a partial DFT matrix `[x^r]_{r∈R, x∈C}`, with `R` a band minus a probe and `C` a
   tied core, drops rank only by a sector count or by a deficiency of a sector block, which is the quotient problem. This is a
   statement about singular submatrices of DFT matrices of 2-power order (literature to be checked: singular square submatrices of
   Fourier matrices).
2. **The per-octave suppression for accidents.** Count, at `N = 32` and `64`, the survivors of the chiral-odd product equation per octave,
   and compare with the factorisation counts of §182(f).
3. **Fermion observables as invariants.** The occupation of each Bloch sector of the probe is a line invariant. Tabulating it gives, for
   every line, the list of universal families it carries, before any census.

The prize is not proved.
