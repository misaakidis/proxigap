# EXACT SHAPE II: the flatness theorem — free energy, gratings, prime forms, and the automaton
**2026-08-14.** Continuation of `EXACT_SHAPE_20260814.md`, taking the offered lenses where they
bite exactly: free energy, light/crystallography, cellular automata, prime families, octaves,
ultrametric filtration. The centerpiece is a new unconditional theorem — **the support-stratified
flatness bound** — which *resolves yesterday's P_max scaling fork analytically*: the true norm
ceiling is the square root of the naive one, by Parseval + AM-GM, and the observed
`P_max ≈ bound^{0.41–0.48}` was measuring exactly the missing square root. All claims verified
against the full M=16 catalogue and the three closed cells
(`notes/data_exact_shape_ii.txt`). Two concurrent-session resets were recovered mid-round
(fast-forward from origin, nothing lost). HANDOFF untouched.

---

## 1. The flatness theorem (free energy face) — proved, verified, fork resolved

> **Theorem.** Let `w` be a ternary vector with support size `s` and `W(x) = Σ w_c x^c`. Then
> **`|Norm(W(ζ_M))| ≤ s^{φ(M)/2}`**, with equality iff the spectrum is **flat**:
> `|W(ζ^u)|² = s` for every embedding `u`.
>
> *Proof.* The matrix `(ζ^{uc})` (u over `(ℤ/M)^×`, c over the power basis) has orthogonal rows
> of squared norm `φ(M)`, so Parseval gives `Σ_u |W(ζ^u)|² = φ(M)·s` exactly (ternary ⟹
> `Σ w_c² = s`). AM-GM on the `φ(M)` nonnegative reals `|W(ζ^u)|²` gives
> `|Norm|² = Π_u |W|² ≤ (s)^{φ(M)}`. Equality iff all `|W|²` equal. ∎

**Consequences, all checked:**
- **The naive bound collapses by a square root**: at M=16, `8⁴ = 4096` replaces `8⁸ ≈ 1.7·10⁷`.
  Verified stratum-by-stratum on all 6560 nonzero ternary vectors: bound holds everywhere,
  **attained at s = 1, 2, 3, 7**, global max `2401 = 7⁴` — at support **7**, not 8 (the
  full-support/Littlewood stratum tops out at 2176 < 4096: full flatness is unreachable there).
- **`P_max(M) ≤ (M/2)^{φ(M)/2}`**, and the closed cells sit at fractions 0.815 (M=16) and
  **0.955 (M=32)** of this bound in log — nearly attained. The empirical scaling law is retired:
  it was the derived bound all along.
- **The exact energy identity**: `log|Norm| = (φ/2)(log s − D_B)` where `D_B = log(AM/GM)` of
  the `|W|²` — energy = support entropy minus Burg deficit, *exactly*, per configuration. Pillar
  IV's rate function is this identity's ensemble average; the identity itself is not statistical.
- **The equality cases are the "perfect" objects**: flat spectrum = perfect-autocorrelation
  ternary sequence = a grating with uniform diffraction intensity. The verified flat example at
  `s = 7`, `w = (−1,−1,−1,0,−1,1,−1,−1)`, has `|W|² ≡ 7` at all eight embeddings; the flat
  `s = 3` example has even support — it is the M=8 perfect vector `(1,1,1,0)` (norm 9 = 3²)
  pulled back along the fold, exactly as the inheritance theorem demands.
- **Program consequence**: every mass/audit estimate that used `log Norm ≤ φ·log(M/2)` (T2's
  Markov step, the audit-reach constants) improves by an exact factor 2 in the exponent.

## 2. The Gauss face: the spectrum as a prime family of a form — verified

The degree-`φ(M)` cyclotomic norm form `N(w) = Norm(Σ w_c ζ^c)` on the ternary cube defines a
prime family in Gauss's sense (primes represented by a form). Checked at M=16:

> **10 of the 11 accident primes are *exactly represented*: `p = |N(w)|` for some ternary `w`.**
> The single exception is 577, which appears only as a divisor — and the catalogue closes the
> case: the `s = 6` stratum's maximal norm is `1154 = 2·577`. So
> `Spec(16) = {primes ≡ 1 (16) represented by N on the cube} ∪ {577}`, the union's second term
> being one cofactor-2 representation.

Two sharp structural facts recorded with it: **non-monotonicity** — `241 ∈ Spec, 257 ∉ Spec,
337 ∈ Spec` (and the Fermat primes split: 17 in, 257 out) — the `ℓ∞`-minimum locus is an
arithmetic condition, not a size condition; there is no interval structure and (checked mod 32)
no simple congruence characterization. And since `h(ℚ(ζ₁₆)) = 1` (cited from memory — flag for
source verification), every split ideal is principal, `𝔭 = (π)`, so exact representation means
`W(ζ) = unit·π` — the accident witnesses at the 10 represented primes are, up to cyclotomic
units, *the prime elements themselves*.

## 3. The cellular-automaton face — the whole catalogue is 410 free necklaces

The signed shift `σ: w ↦ (−w_{φ/2−1}?, …)` — precisely: shift with sign-flip at the wrap, the
companion matrix of `x^{φ(M)/... } + 1` — is a reversible linear cellular automaton of order `M`
on the ternary cube. By the integrality argument (`ζ^k − 1 ≠ 0` in a domain), **it acts freely
on all nonzero states**: the full catalogue decomposes as `3⁸ − 1 = 6560 = 16 × 410` free
necklace-orbits, and *every* witness set is a union of such orbits. The witness counts at all 11
primes — `{17: 384, 97: 64, 113: 64, 193: 32, 241: 16, 337: 16, 353: 32, 401: 16, 433: 16,
577: 16, 881: 16}` — are all multiples of 16. What was an empirical observation in the season's
data is now a two-line theorem, and the "automaton" is the right dynamical language: the
spectrum is a σ-invariant subshift of the ternary full shift, finite because of §1's bound.

## 4. The crystallography/light face — the two populations are the crystallographer's absences

`W(ζ^u)` *is* a structure factor (the diffraction amplitude of the mask `w` at frequency `u`),
and crystallography has always had exactly our dichotomy, with the same words: **systematic
absences** (reflections killed by space-group symmetry — our comb: symmetry-forced, char-0,
Lam–Leung-classified) versus **accidental absences** (reflections that happen to vanish without
a symmetry reason — our accident primes: not symmetry-forced, height-bounded, finite). The fold
is literally the **octave**: frequency doubling; the even-harmonic sector inherits the half-cell
(the verified even-support exclusion), so *each cell's new spectrum consists entirely of
non-octave harmonics*. The flat equality cases of §1 are the **perfect gratings** — uniform
intensity at every frequency — sitting at the top of each support stratum's energy range. The
2-adic filtration (`supp ⊆ 2^jℤ`) gives every accident a well-defined **birth level**, and at
M=16 every accident is born at level 0: the ultrametric tree's leaves carry the whole spectrum.

## 5. The names, only where exact

- **Newton**: the locator-prefix machinery (ours and Cho26's) is Newton's identities — power
  sums ↔ elementary symmetric functions; that bridge is what makes prefix ledgers `B`-valued.
- **Gauss**: §2 (primes represented by forms), and the flatness paradigm itself — the Gauss sum
  is the archetype flat object (`|τ|² = p`); our flat ternary sequences are its cube-constrained
  cousins, and they are the energy maximizers.
- **Galois**: the holomorph `ℤ/M ⋊ (ℤ/M)^×` as the full symmetry group; the spectrum's
  stratification by Galois stabilizer (symmetric witnesses inherit subfield spectra).
- **Riemann**: `log|Norm| = Σ_σ log|W|_σ` is a completed product over the archimedean places —
  the identity of §1 is an exact "local–global" balance at a single configuration; nothing
  deeper is claimed.
- **Ramanujan**: no exact identity found this round; recorded as such rather than forced.

## 6. Fences

The flatness theorem (§1) is unconditional and self-contained — the one result of this round
that is immediately formalizable (Parseval + AM-GM; a good `Lean` target, and note task-level
machinery for "NormBound: Parseval assembly + AM-GM" exists in the session's formalizer history
— worth checking whether that module already proves exactly this before duplicating).
`h(ℚ(ζ₁₆)) = 1` is cited from memory and flagged. The crystallography and CA faces are exact
*namings* of proved structures, not new mathematics. The non-monotonicity and representation
facts of §2 are finite computations, verified. Nothing here proves the prize; the D=1 → general
dimension gap stands where the trichotomy architecture left it, and this round's contribution to
that architecture is the halved height exponent (tighter audits, tighter mass constants) plus
the identification of the extremal accident configurations as flat sequences. HANDOFF untouched
per instruction.
