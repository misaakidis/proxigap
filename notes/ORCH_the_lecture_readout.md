# Readout: what the crystallography lecture does and does not inform

*Source added at `refs/crystal_lecture_structure_and_symmetry.md` (external transcript,
auto-transcribed, heavily garbled in names — flagged in its own header, not citable).
It **confirms and names** most of last round's categorization, hands us **two exact new
structures** (Wyckoff orbits = the dyadic shells; the symmorphic question), and
**corrects one argument I made last round**. It yields no bound.*

**No corpus claims this round** — deferred to the dedicated round with the handoff.

---

## 1. What it corrects

Last round I derived, from the slide, that *"the point group is abelian, so all irreps are
1-dimensional, so no degeneracy can be symmetry-protected"* — and presented it as an
independent re-derivation of `ACC.ACCIDENTAL.DEGEN`. **The lecture's own material shows
that argument is incomplete.**

The lecture's second half is precisely about this: quantum states are defined only up to
phase, so the relevant objects are **projective representations**, and those of a group are
the linear representations of a larger (covering / double) group. Abelian ⇏ all *projective*
irreps 1-dimensional. Checking our case:

> Point group `(ℤ/2^t)^× ≅ ℤ/2 × ℤ/2^{t−2}`. Its **Schur multiplier** is
> `ℤ/gcd(2, 2^{t−2}) = ℤ/2` — **nontrivial**, for `t = 4, 5, 8, …, 408` alike. So the
> crystal has a genuine **double group**, and its nontrivial projective class carries
> **2-dimensional irreps**.

**So there is a symmetry-protected 2-fold degeneracy — in the projective (double-group)
sector.** My "no protected degeneracy" line holds only for *linear* representations and
needs that scope stamp.

**What is not affected:** `ACC.ACCIDENTAL.DEGEN` itself. Its proof runs through `𝒩` being a
`G`-invariant that *differs* between the two degenerate ground states — and any symmetry,
linear or projective, preserves `𝒩`. The banked theorem stands untouched; it was my
categorization-round re-derivation that over-reached.

*This is the fourth self-correction this session, and the first supplied by an external
source rather than by a computation.*

## 2. Two exact structures it hands us

**(a) The Wyckoff positions are the dyadic shells.** The lecture makes Wyckoff positions —
site coordinates and their site-symmetry groups — the input to everything downstream (mode
counting, selection rules). For our crystal the "sites" are the index positions `j ∈ ℤ/u`
and the point group acts by `j ↦ bj`. Computed:

| `u = 2^8` orbit size | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 | 1 |
|---|---|---|---|---|---|---|---|---|---|
| `v₂(j)` on the orbit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| site-symmetry order | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 128 |

> **The orbits are exactly the level sets of `v₂(j)`**, with orbit size `2^{t−1−s}` and
> site-symmetry order `2^s` at `v₂ = s`; there are `t+1` of them (9 at the prize, 409
> cosmologically). Verified at `t = 4, 5, 8`.

That is the corpus's banked dyadic-shell decomposition (`FoldNetwork`: depth-`k` sector =
`v₂ ≥ k` shells) **arriving as the Wyckoff classification**. The general position (trivial
site symmetry) is `v₂ = 0`, the odd indices; the two fixed points are `j = 0` and `j = u/2`.

**(b) The symmorphic question, and it is convention-dependent in an informative way.**

- Taking translations to be `⟨S⟩ ≅ ℤ/u`: the space group is the semidirect product
  `ℤ/u ⋊ (ℤ/u)^×`, so the point group *is* a subgroup — **symmorphic**.
- Taking the physical translations to be the index shifts `ℤ/m`: then `−1 = S^m` is a
  point-like operation (inversion) that **cannot be realized without a half-period
  translation** — **non-symmorphic**, with `S` a screw of order `u` projecting to order `m`.

The lecture's locomotive picture — *"if I flip this piece of paper upside down I have to
shift it by half a lattice vector"* — is exactly the second reading, and the second is the
physically meaningful one: the negacyclic sign is a **glide**, not a free inversion. This
gives the banked antiperiodic / flux-π sector its crystallographic name.

**And it flags something to check.** The lecture is explicit that non-symmorphic space
groups force degeneracies the point group cannot explain — *"the X point in silicon is
always doubly degenerate and that has to do with something that comes from the space group
not from the point group."* Combined with (1), there are now **two** independent mechanisms
that could protect a 2-fold degeneracy here (the projective class, and non-symmorphic
zone-boundary sticking). Whether either is realized in our spectrum is **unchecked** — a
clean ticket, and one that must be run against the fact that the observed ground-state pair
is *not* protected (different `𝒩`).

## 3. What it names that we already had

| lecture | ours | status |
|---|---|---|
| Bravais lattice, periodic BC → cyclic translation group | `⟨S⟩ ≅ ℤ/u`, antiperiodic (`S^m = −1`) | banked |
| abelian translations ⇒ 1-dim reps ⇒ Bloch | crystal momentum = row index `r`; `p_r = V(ζ^r)` | banked |
| Brillouin zone, Umklapp by reciprocal vectors | `r ∈ ℤ/u`; Umklapp = reduction mod `u`, with sign | banked |
| crystal-field splitting | band cutoff `q` breaks Gal down to conjugation | `ACC.SPEC.SPLIT` |
| selection rules, allowed/forbidden transitions | `f_q = ord_u(q) ∣ v_q(𝒩)`; `f = 1` primes appear alone | `ACC.LEVELS`, `ACC.SPLITFACE` |
| systematic extinctions in diffraction | squareness of `𝒩` = fundamental vs superlattice | `ACC.SQUARENESS` |
| degeneracy = dimension of an irrep | ground-state pair, *accidental* | `ACC.ACCIDENTAL.DEGEN` |

**One new naming, offered as a naming and not a theorem.** The lecture's IR/Raman split is
by *degree*: IR-active modes transform like the coordinates (linear), Raman-active ones like
quadratic forms. Our objects split the same way — the accident condition `V(ω) ≡ 0` is
**linear** in `v`, while every observable the program has used (`𝒩`, `E`, `H`, `I_r`, `Δ`) is
**quadratic or higher**. That single line unifies three banked results:
`ACC.WRONGSIGN` ("the cap is on the *signed* trace; radial floors are blind to it"),
`ACC.SPEC.SPLIT`, and `ACC.VANISH1`. **The program has been working in the quadratic sector
while the target lives in the linear one.**

*Not a theorem, and I will not dress it as one.* The place where this would be a theorem —
the **rule of mutual exclusion**, which in a centrosymmetric crystal forbids a mode from
being both IR- and Raman-active — does **not** transfer, because our accident *set* is
inversion-symmetric (`V(ω)=0 ⟺ V(−ω)... ` the condition is preserved under `v ↦ −v`), so
there is no parity obstruction to an even observable detecting it. The value here is
vocabulary that explains a pattern, not a new constraint.

## 4. One concrete computation it makes available

The lecture gives the standard mode-counting algorithm: for each symmetry operator `R`,
`χ(R) = n_R · χ_vec(R)` with `n_R` the number of invariant atoms, then decompose into
irreps via the character table. Our sites carry a **scalar** degree of freedom (the
coefficient `v_j`), not a 3-vector, so `χ_vec ≡ 1` and the vibrational representation is
just the **permutation representation of `(ℤ/u)^×` on `ℤ/u`** — which, by §2(a), decomposes
over the dyadic shells. That decomposition is exact, cheap, and has not been computed;
it would give a shell-by-shell mode census with its own selection rules. **Registered as a
ticket, not run this round.**

## 5. Standing

**BIT-GAIN 0.0000** on the wall. A source addition and a readout; no attack.

**Corrected:** my last-round claim that an abelian point group forces every degeneracy to
be accidental — true for linear reps, false for projective ones (Schur multiplier `ℤ/2`,
2-dimensional projective irreps, at every `t`). `ACC.ACCIDENTAL.DEGEN` itself is untouched.

**Derived and verified here:** Wyckoff orbits = level sets of `v₂(j)`, sizes `2^{t−1−s}`,
site symmetry `2^s`, `t+1` orbits (checked `t = 4,5,8`); Schur multiplier `ℤ/2` for all `t`.

**Not claimed:** that either protection mechanism (projective class, non-symmorphic
zone-boundary sticking) is realized in our spectrum — unchecked; that the IR/Raman naming
is more than vocabulary; anything sourced to the transcript, which is garbled and is
flagged in its own header as non-citable.

**Deferred to the dedicated round:** corpus claims for §2 and §3, the scope stamp on the
categorization note, and the handoff.
