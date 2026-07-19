# An open problem: the ℓ∞ mass of power-sum fibers on a multiplicative subgroup

*A self-contained open problem in additive combinatorics / analytic number theory,
equivalent to the list-decodability of Reed–Solomon codes on a smooth domain above
the Johnson bound (Arnon–Boneh–Fenzi, "Open Problems in List Decoding and
Correlated Agreement", ePrint 2026/680), and to the soundness margin of FRI-based
STARK proofs. Updated 2026-07-19 with the Track A status of this repository.*

## The problem

Let `p` be prime and `μ_s ⊆ 𝔽_p^×` the multiplicative subgroup of order `s | p−1`.
For an integer `w ≥ 1` define the **truncated power-sum map** on `m`-element
subsets,

  `E_w : \binom{μ_s}{m} → 𝔽_p^w,  E_w(M) = \big(\textstyle\sum_{a∈M} a,\ \sum_{a∈M} a^2,\ …,\ \sum_{a∈M} a^w\big),`

and its fiber counts `X_z = \#E_w^{-1}(z)`. The average fiber is
`A = \binom{s}{m}/p^w`.

> **Conjecture (smooth-domain list bound).** For all `p, s | p−1, m ≤ s` and
> `1 ≤ w ≤ m`,
> `\displaystyle \max_{z∈𝔽_p^w} X_z \ \le\ (m\,s)^{O(1)}\cdot \max\!\big(1,\ A\big).`

Equivalently: *no low-moment pattern is achieved by more than polynomially many
`m`-subsets, beyond what a uniformly random map would give.*

The interesting and open regime is a **small subgroup with several constraints**:
`s ≈ √p`, `w ≥ 2`, and `m = Θ(s)` (equivalently code dimension `k = m − w = Θ(s)`);
and one may take `s = 2^v` (the FFT/FRI-native case), which is where the
application and the cleanest structure live. There `A` can be `≪ 1` (so the bound
asserts `poly(s)`) or `≫ 1`.

## Three equivalent faces

Let `ζ` be a primitive `s`-th root of unity in `𝔽_p`. The following count the same
`X_z`, up to explicit bijection.

1. **Vanishing sums of roots of unity.** By the symmetry `E_w(ζM) = (ζ^j z_j)_j`
   every fiber is a translate of `X_0`, and
   `X_0 = \#\{M ⊆ μ_s : |M|=m,\ \sum_{a∈M} a^j = 0\ (1 ≤ j ≤ w)\}` —
   the number of weight-`m` **simultaneous vanishing sums** of `s`-th roots of
   unity in `𝔽_p`.

2. **Reed–Solomon cosets.** With `H_{j,i} = ζ^{ij}` the `w×s` Vandermonde,
   `X_z = \#\{v∈\{0,1\}^s : \mathrm{wt}(v)=m,\ Hv=z\}` — the number of
   weight-`m` binary vectors in a fixed coset of the `[s,\,s−w,\,w+1]` MDS
   Reed–Solomon code `C = \ker H`. So `\max_z X_z` is the maximum, over cosets,
   of the number of constant-weight binary words.

3. **A subgroup-curve collision count.** The dominant term reduces to
   `\sum_{A} Y_A`, `Y_A = \#\{c : \prod_{a∈A}(x−a)=c \text{ splits into } w{+}1
   \text{ roots in } μ_s\}`, and `Y_A ≤ E(A)/(w(w+1))` where
   `E(A) = \#\{(x,y)∈μ_s^2 : \prod_A(x)=\prod_A(y)\}` is the number of
   `μ_s×μ_s`-points on a plane curve of degree `w+1`.

## What is known

- **Interior (`s > w√p`).** `\max_z X_z ≤ A + \binom{w√p + m − 1}{m}`, by Weil on
  the subgroup (`|\sum_{a∈μ_s} e_p(k·φ(a))| ≤ w√p` for a degree-`≤w` phase `φ`)
  plus the Newton identity. This is `poly·A` in the deep interior.
- **Average.** `X_z = X_{ζ⋆z}`; the generic fiber averages to exactly `A`.
- **The extremal configurations.** The over-represented (`X_z ≫ A`) fibers are the
  cosets of the prime subgroups `μ_d ⊆ μ_s` (`\prod_A = x^d − c`) — the classical
  Lam–Leung / (for `s = 2^v`) Sivek vanishing sums. They are **exactly countable
  and polynomial** in number. The conjecture is thus: *only these structured
  fibers are large.*
- **Second moment.** `\sum_z X_z^2` is `poly·A^2 p^w` (annealed), provable via a
  `w`-dimensional dual character sum whose main-dominance uses that
  `\int \log|1+2\cosθ|\,dθ = 0` (Mahler measure of `1+z+z^2` is 1) and Weil.
- **Fixed `w` (any bounded number of constraints), all `m` — settled.** The joint
  energies `R_k = \#\{a∈μ_s^{2k} : \sum a_i^j = \sum b_i^j,\ j≤w\}` are
  *diagonal-exact* for `k ≤ w` (trivially: `w` power sums determine `w` points).
  Feeding the diagonal-exact 4th moment into a **tilted Littlewood–Offord / Halász
  large-deviation** bound (tilt `ε_a` to Bernoulli(`m/s`), a layer-cake on the
  resonances, then decouple `X_z·q^m(1−q)^{s−m} ≤ ρ_{\mathrm{tilt}}`) gives
  `\max_z X_z ≤ C_{w,ρ}·(p^w/s)·\max(1,A)` — hence `\mathrm{poly}(s)·\max(1,A)`
  whenever `p = \mathrm{poly}(s)`, for **every fixed `w` and code dimension
  `k = Θ(s)`**, with *no* Weil bound and *no* `√p`. So the conjecture holds up to
  `δ` within `O(1/s)` of capacity. (Also, subgroup-points-on-a-curve bounds —
  García–Voloch, Corvaja–Zannier, Makarychev–Vyugin `≪ D^3|H|^{2/3}` — give the
  bounded-`w` case independently, via face (3).)

### Track A progress in this repository (2026-07-19)

Analytic engine aimed at the Vinogradov face of the same conjecture, at the
seed `w=2`, then upward. Status:

| claim | status |
|---|---|
| Twist Gram **(G)**: non-paired triple products \(T_J=\prod f_{j_i}\) are near-orthogonal on \(\mathbb F_p^\times\), uniformly in twist order \(d\le p^{1/2+\varepsilon}\) | **[THM]** `notes/theorem_G_tame.md` (selection rule → Katz on the smooth quadric) |
| **B2_weak**: (G) ⇒ \(R_3=(1+o(1))(D_3+N_3)\) for \(d\le p^{1/4-\varepsilon}\) | **[THM]** triangle inequality on Gram entries |
| **B2_MM**: \(R_3\ll s^{4-1/9}\) for \(s\ll\sqrt p\) | **[THM]** Mansfield–Mudgal (QJM 2024) — power saving, not sharp |
| **B2_assemble**: \(R_3=(1+o(1))(D_3+N_3)\) at prize \(d\sim\sqrt p\) | **[OPEN]** = seed subgroup Vinogradov |
| A3 / all \(k\); B4 packaging; B5 ⇒ list / \(N_t\) | **[OPEN]** after seed |

**Important correction.** (G) does **not** automatically give prize-scale \(R_3\).
Summing the twist Gram over non-paired classes collapses, by a Fourier identity,
onto the matching variety **inside the cosets of \(\ker\rho\cong\mu_s\)** — i.e.
onto the Vinogradov count itself (`notes/prove_B2_assemble.md` §3). So the
remaining seed gap is ordinary (untwisted) quadratic Vinogradov on \(\mu_s\), not
a further Deligne corollary of (G).

## Where the difficulty actually lives

The recurring `p^{w/2}` "`√q` wall" is an artifact of the **assembler**, not of the
arithmetic. Cauchy–Schwarz (energy `→` ℓ∞) loses `p^{w/2}`; but the energies are
diagonal-exact at low order (above), and the large-deviation assembler (Halász)
does not pay that loss — which is why fixed `w` closes. What remains open is the
regime where the *number of constraints grows*, `w = ηs` with `η = Θ(1)` (a
constant gap `η` below capacity — the bulk of the above-Johnson zone). There the
tilted-Halász prefactor `p^w` is super-polynomial, and the layer-cake needs the
**higher joint energies `R_k` for `k > w`**, where diagonal-exactness fails and the
*accidental* (characteristic-`p`, non-coset) coincidences first appear.

> **The crux is therefore a subgroup higher-energy estimate:** bound
> `R_k = \#\{a∈μ_s^{2k} : \sum a_i^j=\sum b_i^j\ (j≤w)\}` for `k > w` — after
> removing the structural (Lam–Leung/Sivek coset) family — closely enough that the
> Halász layer-cake still returns `\mathrm{poly}·\max(1,A)` at `w = Θ(s)`.

At the first cohomological stratum (`w=2`, `k=3`, `s\sim\sqrt p`) this is exactly
**B2_assemble** above: need \(R_3=(1+o(1))(D_3+N_3)\), where Mudgal–Mansfield
already give the weaker \(R_3\ll s^{4-1/9}\). The twist-Gram theorem (G) is
proved and useful for medium \(d\), but the prize seed is Vinogradov, not Gram.

This is Vinogradov / Bourgain–Chang / Wooley territory (mean values and additive
energies of subgroups), not a rigidity barrier. It is genuinely open at
`w = Θ(s)` — the higher subgroup energies at this scale are [NOT FOUND] in the
literature — but it is a *specific, studied kind* of question, and the "second
moment is not enough" difficulty is now understood as the price of the wrong
assembler rather than an intrinsic ℓ∞ obstruction.

*(Aside: the multiplicative fold `x ↦ x²` — which underlies the subgroup tower and
FRI — reduces a curve's degree only when the curve is already fold-invariant, i.e.
exactly on the condensate `\prod_A = f(x²)`; so the fold-based Stepanov route is
blind to the generic "gas". This is why the correct assembler is Halász, which uses
the diagonal-exact energy directly and never forms the fold-sensitive curve.)*

## Entry points

- **Sharpen Mudgal–Mansfield at \(r=3\)** from \(s^{4-1/9}\) to \(D_3+N_3\sim s^3\)
  (or \(s^{3+\varepsilon}\)) for \(A=\mu_s\), \(s\sim\sqrt p\). That is B2_assemble
  and the first Halász input past fixed \(w\).
- **Joint monodromy / Larsen for the twist family** \(\{T_j\}\) of the subgroup
  exponential sum \(P=\sum_{a\in\mu_s}\psi(\xi_1 a+\xi_2 a^2)\): one big-monodromy
  theorem would give all moments \(R_k\) at once (A3-mono), bypassing per-\(k\)
  Vinogradov.
- **Poly-slack Halász:** feed \(R_3\ll s^{4-1/9}\) (or B2_weak for medium \(d\))
  into a tilted assembler that tolerates polynomial slack — weaker constants,
  possibly still enough for a nontrivial list radius above Johnson.
- **Prove `E(A) ≤ C(w)` for a *fixed generic* `A` at `s ≈ √p`** by a two-variable
  Stepanov argument, identifying precisely the degenerate locus (`\prod_A = x^{w+1}
  − c`) that must be excluded. This settles bounded `w` cleanly and isolates the
  condensate.
- **Count the accidental (characteristic-`p`) vanishing sums** — those that vanish
  mod `p` but not over `ℚ` — and show they are annealed after removing the
  Lam–Leung/Sivek structural family. This is face (1) of the problem.
- **Bounded-height Reed–Solomon codewords.** Bound `|C ∩ \{−1,0,1\}^s|` *by weight*
  (face (2)): the maximum number of weight-`m` ternary vectors in a coset. Even the
  unweighted count `|C ∩ \{−1,0,1\}^s| ∼ 3^s/p^w` is provable by the dual character
  sum; the weight-resolved maximum is the open piece.

Pointers in this repo: `notes/program_frame_680_G.md`, `notes/theorem_G_tame.md`,
`notes/prove_B2_assemble.md`, `notes/boneh_to_gram.md`, `notes/CORPUS.md`.

## Scope

The Johnson bound is proved unconditionally, so this problem is *not* about the
soundness of currently deployed proximity tests; it is the barrier to pushing
Reed–Solomon list decoding — and hence FRI/STIR/WHIR rate — from the Johnson bound
up to capacity on a worst-case smooth domain. A positive answer would resolve the
list-decoding challenge of ePrint 2026/680 for smooth domains; a
counterexample (a genuinely accidental, non-coset family of `n^{Ω(1)}` vanishing
sums) would refute it and locate the true list-decoding radius.
