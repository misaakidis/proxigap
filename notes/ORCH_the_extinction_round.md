# The extinction round: two theorems, and why the crystallographic thread cannot ever bound the wall

*The glide `S^m = −1` forces a **systematic extinction** — every even reflection is absent,
exactly. At the prize rung, no accident can sit at a **Galois-special position**, so every
accident is at the general Wyckoff position; this closes the short-orbit loophole in the
wall's "≤ 3 orbits" reading. And the thread ends with a principled no-go: **space-group
methods predict only systematic absences, while the accident is an accidental absence** —
which is why every structural tool the program has tried has returned Theorem 73.*

Data: `notes/data_crystal_final.txt`. **No corpus claims** — deferred to the dedicated round.

---

## 1. Theorem 181 — the systematic extinction **[P + M]**

Read `v ∈ ℤ[x]/(x^m+1)` as a function `f` on `ℤ/u` with the antiperiodicity `f(j+m) = −f(j)`
(the glide, §`ORCH_the_crystallographic_categorization`). Then

`f̂(r) = Σ_{j<m} f(j)ζ^{−jr}·(1 − ζ^{−mr})` and `ζ^{−mr} = (−1)^r`, so `1 − (−1)^r = 0` for
even `r`:

> **Every even-`r` reflection of the code crystal is systematically absent.** Confirmed:
> 0 nonzero even-row amplitudes in 200 random configurations.

This is a textbook non-symmorphic extinction — the glide erases half the Brillouin zone —
and it is the exact reason the *odd* (primitive) rows are the only live ones. It sharpens
last round's picture: `E` and `H_q` do **not** differ by which rows they see (on our
configurations the even rows contribute zero to both); they differ only in *which
functional* — band-sum versus symmetric nonlinear. `ACC.SPEC.SPLIT` is unaffected and
slightly cleaner.

## 2. Theorem 182 — at the prize, every accident is at the general position **[P + M]**

Suppose `v` is **Galois-special**: fixed by a subgroup `H ≤ Gal` of order `d > 1`. Then
`V(ζ)` lies in the fixed field `K`, `[ℚ(ζ_u):K] = d`, and

`𝒩(v) = Norm_{K/ℚ}(Norm_{ℚ(ζ)/K}(V)) = Norm_{K/ℚ}(V)^d` — **a perfect `d`-th power**.

So `p | 𝒩 ⟹ p | Norm_K(V) ⟹ p^d | 𝒩`, and the sparsity floor `w ≥ |𝒩|^{2/m}` gives

> **`w ≥ (p^{2/m})^d`** — the ordinary floor raised to the `d`-th power.

At the prize `p^{2/m} = 16`, so `d = 2` already demands `w ≥ 256`, against `w ≤ m = 128`:

| | floor `p^{2/m}` | `d=2` needs | `m` | |
|---|---|---|---|---|
| `m=8, p=17` | 2.031 | `w ≥ 4.12` | 8 | feasible |
| `m=8, p=881` | 5.448 | `w ≥ 29.7` | 8 | impossible |
| **prize, `m=128`** | **16.000** | **`w ≥ 256`** | **128** | **IMPOSSIBLE** |

> **At the prize rung no accident is fixed by any nontrivial Galois automorphism. Every
> accident sits at the general Wyckoff position of configuration space.**

**Validated in both directions**, which is what makes it trustworthy rather than plausible.
At `m=8`, `|G| = u·φ(u) = 128`, and the theorem *permits* short orbits only for the smallest
prime:

| `p` | `\|S_p\|` | orbit sizes | special? | `v_p(𝒩)` on short orbits |
|---|---|---|---|---|
| 17 | 2560 | `(64,×4), (128,×18)` | **yes** | **2** |
| 97…881 | 128–512 | all `128` | no | — |

Short orbits occur exactly where permitted (`p=17`, the only prime with `(p^{2/m})² ≤ m`),
they have size `|G|/2` i.e. `d=2`, and their norms carry `v_p(𝒩) = 2` **exactly** as
predicted. Every other prime has only full orbits. The mechanism is confirmed by the case
that breaks it, not just by the cases that agree.

**What it buys.** `u | N` was already banked, so this is not a bit-gain. What it does is
**close a loophole**: the wall's elementary form (`ACC.WALL.N1023`) reads `N ≤ 1023` as
"at most 3 negacyclic orbits", and that reading is only clean if no accident sits on a
short orbit. It now provably doesn't, so at the prize

> `N ∈ {0, 256, 512, 768}` and the first violation is exactly `N = 1024` — four full orbits.

## 3. The capstone: why this thread can name but never bound

Crystallography distinguishes two kinds of missing reflection:

- **Systematic absences**, forced by the space group (glides, screws). Theorem 181 is one.
  They are *predicted* by symmetry and carry no information about the contents of the cell.
- **Accidental absences**, where the structure factor happens to vanish at an allowed
  reflection. Not forced by symmetry; they depend on the actual atomic positions.

> **The accident is an accidental absence.** `V(ω) ≡ 0 mod p` is an extinction at an
> *allowed* (odd) row, not forced by any symmetry — the very definition of the accidental
> kind. And **space-group methods can only ever predict systematic absences.**

That is a principled reason the entire crystallographic frame cannot deliver a bound, stated
in crystallography's own vocabulary, and it explains the pattern this session has kept
hitting: `ACC.DESIGN` (Delsarte LP *is* Theorem 73), `ACC.RHSCREEN` (Theorem 73 is the
screen code's MacWilliams identity), `ACC.SPEC.SPLIT`, `ACC.TWOPLACE.DEAD`. Every structural
tool returns the identity the program started from **because structure is exactly what
Theorem 73 already encodes**, and the wall is about the residue.

**The frame's value was never a bound.** It supplied names that turned out to be exact —
Wyckoff = dyadic shells, selection rules = the residue-degree divisibility, extinction =
squareness, crystal field = the band cutoff, flat band = no free couplings — and two
theorems. That is what a good vocabulary does; it is not what closes 27.8 bits.

## 4. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 181 (all even reflections systematically absent, forced by the glide);
Thm 182 (Galois-special ⟹ `𝒩` a perfect `d`-th power ⟹ `p^d | 𝒩` ⟹ `w ≥ (p^{2/m})^d`;
at the prize `d ≥ 2` is impossible, so all accidents are at the general position, closing the
short-orbit loophole in the "≤ 3 orbits" reading).

**Measured [M]:** 0/200 nonzero even-row amplitudes; at `m=8` short orbits occur only at
`p=17` — exactly the one prime the bound permits — with size `|G|/2` and `v_p(𝒩) = 2`
exactly; all ten larger primes give only full orbits.

**Closed:** the crystallographic route as a source of bounds, with its reason —
space-group methods predict systematic absences, the accident is an accidental absence.

**Not claimed:** that Thm 182 gains bits (it does not; `u | N` was already banked, and this
removes a loophole rather than tightening a count); that Thm 181 is new mathematics (it is
the standard non-symmorphic extinction, here identified in our object).

**Deferred to the dedicated round:** corpus claims for Thms 179–182 and the crystallographic
identifications, the scope stamp on `ORCH_the_crystallographic_categorization` §5(i), and the
handoff.
