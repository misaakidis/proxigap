# Lit review: crystallographic defects, Kröger–Vink, F-centres, and the third law

Scanned 2026-08-02 against the `w = 2` sporadic sector
(`notes/CONTEXT_w2_sporadic_sector.md`) and the residual-entropy result
`RESIDUAL.ENTROPY.TRANSFERS.EXACTLY...` (MEASURED).

Sources: Wikipedia *Crystallographic defect*, *Kröger–Vink notation*, *F-center*,
*Crystallographic defects in diamond*, *Schottky defect*, *Point defect*, *Residual
entropy*, *Third law of thermodynamics*, *Six-vertex model*, *Geometrical frustration*;
LibreTexts *Physical Chemistry* 21.02.

**Headline for part 1: of eight candidate transfers, ZERO survive as falsifiable and
non-contradicted. The value is entirely in the negatives, one of which is structural.
Part 2 (K-theory, below) is where the single surviving transfer is.**

---

## A. Defect chemistry — all four die, and one dies at the root

### A1. Kröger–Vink notation — DECORATIVE

The scheme is `M^C_S`: species `M`, site `S`, charge `C` "calculated by the charge on
the current site minus the charge on the original site", with three balance rules —
**mass, site, and charge must balance in every defect reaction**.

A map exists and is even tidy: species ↔ our two templates (`c = ζ^a λ₁` vs
`c = ζ^a (1−ζ) λ₁`), site ↔ the shift `a ∈ ℤ/32`, charge-neutrality ↔ the defining
ideal condition `Σ_r c_r ζ^r ≡ 0 mod p`.

But K–V is a **labelling grammar, not a law**. Its entire content, transported, is
"reactions must balance", which for us is the tautology that `Λ₁` is closed under
addition. It produces no number we do not already have. Filed decorative; the naming
scheme is available if we ever want a normal form for the template taxonomy, and
nothing more.

### A2. Defect association / clustering — CONTRADICTED AT THE ROOT

We measure super-Poissonian clustering that *grows* with `n` (Fano 1.03 → 2.12), so a
clustering law was the most promising ask. The pages carry **no quantitative
association law at all** — only the qualitative "if a vacancy encounters an impurity,
the two may bind together". The standard textbook form is mass-action pairing,
`[pair] ∝ exp(−ΔH_assoc/kT)`.

That is **already dead here**: `RESIDUAL.ENTROPY.TRANSFERS.EXACTLY...` measures the
excess as p-FLAT (`d log X / d log p = +0.42` against a baseline slope of `−1.37`), so
the defect population is *not* thermally activated. Any association law built on
`exp(−ΔH/kT)` inherits the same failure.

**This is the structural negative worth keeping: the p-flatness finding forecloses
point-defect thermodynamics at the root, not merely its concentration prediction.** The
literature offers no non-thermal, purely combinatorial clustering law to substitute, so
there is nothing left in this direction to dispatch.

### A3. F-centres and Mollwo–Ivey — UNSOURCEABLE, and the mechanism does not map

The motivating hook was real: an F-centre is an anion vacancy trapping an electron that
creates **an absorption band in a previously transparent crystal**, and we separately
measure a frequency comb with a dark passband below the first tooth (uniform to 2e-15).

But **the Mollwo–Ivey relation has no Wikipedia page (404) and the F-centre article
does not state `E = K a^{−n}` or any exponent.** No citable number was obtainable. Even
granting the textbook `n ≈ 1.8–2`, the mechanism does not transfer: Mollwo–Ivey is a
bound electronic state in a vacancy potential well with the **lattice constant as a
continuously tunable geometric parameter**, whereas our `n` is a discrete structural
order. Not dispatched further without a real textbook citation.

### A4. Diamond defects — NEGATIVE, as expected

A-centre `2N`, B-centre `4N + 1V`, N3 `3N + 1V`, H3 `2N–V`, H4 `4N–2V`. These are
discrete stoichiometric labels, but each is a **single fixed multiplicity**, not a
formula that scales with a size variable. No growth law, no generating function, no
binomial structure. Nothing to transfer.

---

## B. Third law and residual entropy — one important calibration, two absences

### B1. Pauling is close but NOT exact; ours is exact for a shallow reason

Pauling (1935): ice rule ⟹ `W ≈ 3/2` per vertex, `S₀ = Nk ln(3/2) = 3.4 J/mol/K`,
matching Giauque–Stout. Lieb (1967), square ice exactly: `W = (4/3)^{3/2} = 1.5396…`
So the mean-field product estimate is a **good approximation, not an identity**.

Our `Λ₀ = C(n/4, m/4)` is exact. The reason is shallow and worth stating so nobody
reads depth into it: ice's vertices **share edges**, so vertex choices are correlated
and the naive product needs correcting; our blocks are **disjoint** `μ₄`-cosets sharing
no coordinate, so the count is a literal binomial over non-interacting objects. Exact
by construction, not by a theorem.

**ABSENT:** no general criterion for *when* a Pauling product estimate is exact appears
in any source scanned. If the "shared-constraint-variable vs block-disjoint choice"
distinction has a name in the exactly-solvable-models literature, it did not surface.

### B2. CALIBRATION — extensive residual entropy in an ordered crystal is the TEXTBOOK
case, not a pathology

Third law, Planck form: `S → 0` requires a **non-degenerate** ground state — "the
entropy of a perfect crystal lattice is zero provided that its ground state is unique,
because ln(1) = 0".

Standard exception classes, all **extensive**: glasses; solid CO (`R ln 2 ≈
4.4 J/mol/K`); water ice (`Nk ln(3/2)`); spin ice; half-integer-spin systems (`≥ k ln 2`).

So a crystal with long-range order and extensive configurational degeneracy is the
*expected* behaviour whenever the constraint is locally satisfied and
coordinate-decoupled. **This deflates the framing of our `log₂ C(n/4, m/4)` as a
"third-law violation" — it is the normal case, and it should be stated as extensivity,
not as anomaly.** The prize-relevant content is unchanged and does not depend on the
framing: the target needs residual entropy `O(log n)` and the ground state alone
delivers `Θ(n)`.

### B3. ABSENT — no name for "frustration-free but extensively degenerate"

*Geometrical frustration* defines frustration as conflicting interactions producing
degenerate ground states, and classifies the ice rule and spin ice's 2-in-2-out under
it. **No source states a biconditional** "residual entropy extensive ⟺ ⟨local
condition⟩".

And this is a genuine **disanalogy, not a match**: the ice rule is frustrated (only 6
of 16 vertex configurations survive, and neighbours compete through shared edges),
whereas our block constraint is satisfied by symmetry at zero cost with no competition
between disjoint blocks. Our system is **frustration-free yet extensively degenerate**,
and the literature scanned has no name for that class — its named examples are all
frustrated. The corpus already owns our side of this via
`FRUSTRATION.FREE.IS.A.FOURTH.NAME` (argmin of `H` is the intersection of the local
argmins, so every local term is minimised simultaneously).

### B4. Exact counting methods — not retrievable at this depth

Lieb's transfer-matrix / Bethe-ansatz solution exists and was generalised (Sutherland,
Yang), but no mechanics were obtainable from the pages scanned, and **no source touches
a constraint of the form "a sum over a subset of roots of unity vanishes"** — expected,
since that is number-theoretic rather than statistical-mechanical. If this is worth
another pass it needs primary sources, not encyclopaedia pages.

---

## C. What this changes

1. **Point-defect thermodynamics is closed as a direction.** Not "unpromising" —
   foreclosed, by our own p-flatness measurement, at the root shared by concentration
   and association laws alike.
2. **Drop "third-law violation" as framing.** Say "extensive residual entropy", which
   is accurate, standard, and does not invite a reader to look for an anomaly that
   is not there.
3. **`Λ₀`'s exactness is a disjointness fact, not a deep one.** Record it that way.
4. Two clean absences worth remembering, since they mean no further scanning will
   help: no exactness criterion for Pauling-type products, and no name for
   frustration-free extensive degeneracy.

**BIT-GAIN ON `harith`: ZERO.**

---

# Lit review, part 2: K-theory, and arXiv 2402.04738

Scanned 2026-08-02. Sources: Wikipedia *K-theory*, *Algebraic K-theory*, *Cyclotomic
field* (class-number table), *Cyclotomic unit*; arXiv 2402.04738 (abs + v1).

**Headline: exactly ONE transfer lands — `K₀(R) = ℤ ⊕ Cl(R)` explains the template
family through principality. Everything else is decorative or already banked as a
no-bridge. And the landing one was settled by COMPUTATION, not citation:
`experiments/is_lambda1_a_generator.py` witnesses principality constructively at 22/23
primes without using a class number anywhere.**

## D. arXiv 2402.04738 — NOT RELEVANT

Liu, Elishav, Fu, Sakakibara, Yamanouchi, Hirshberg, Nakamuro, Nakamura, *Unveiling a
crystal's entropy of disorder via electron diffraction. A statistical mechanics
approach* (7 Feb 2024). An **experimental electron-microscopy technique**: the Arrhenius
frequency factor `A` of electron-diffraction signal decay yields the microstate count
via `A = A_INT · W_d`, hence the molar entropy of disorder `dS_d = R ln W_d`, for
femtogram quantities of thermally unstable crystals.

No cyclotomic ideals, no subset-sum or power-sum counting, no coding theory, no
topological phases. The shared token is "crystal", in the literal materials-science
sense. One grain of contact, recorded and *not* pursued: extracting a microstate count
`W` from a **rate prefactor** is the same formal move as reading `Ω` out of our annealed
count `A = Ω p^{−q}` — but that is a shared arithmetic of Boltzmann's formula, available
to anyone, and it produces no number for us. **Blunt verdict: not relevant.**

## E. K₀ of a Dedekind domain — THE ONE THAT LANDS

**Theorem** (*Algebraic K-theory*): "For A a Dedekind domain, K₀(A) = Pic(A) ⊕ ℤ", and
for a Dedekind domain `Pic = Cl`. **`h(ℚ(ζ₃₂)) = 1`** (Wikipedia cyclotomic class-number
table — a PARI/GP-derived compilation, *not* LMFDB-verbatim). Dirichlet unit rank
`φ(32)/2 − 1 = 7`. Unit group `= μ₃₂ × (rank-7 totally real units)` — the
roots-of-unity-times-real-units split is Washington's unit theorem for prime-power
cyclotomic fields and was **not confirmed against a fetched primary source**; carried
flagged.

`h = 1` forces every ideal, so every `Λ₁`, to be principal. That is the mechanism behind
the measured 8/8 template family.

### E1. Class number one OVER-predicts the freedom — and minimality is the pruner

If `Λ₁ = (g)`, the generators are `g · ζ^a · r` with `ζ^a ∈ μ₃₂` (32 choices) and `r`
any totally real unit — a **rank-7 lattice** of extra freedom. We observe only the
`μ₃₂`-orbit. So unit theory alone does not explain the observation; something prunes it.

The pruner is that a *nucleus* is a **minimal-length** vector, not merely a generator.
By Kronecker's theorem an algebraic integer with all conjugates on the unit circle is a
root of unity, so only torsion units have `|σ(ε)| = 1` in every Archimedean embedding
simultaneously; a real unit of infinite order has unequal absolute values across
conjugates and generically breaks minimality.

### E2. COMPUTED CORRECTION — "generically" is right, "always" is wrong

`experiments/is_lambda1_a_generator.py`, exact, all 23 primes:

- **Every `μ₃₂`-orbit of minimal vectors is FREE of size exactly 32, 23/23, no
  exceptions.** That is the torsion unit group `W(ℚ(ζ₃₂)) = μ₃₂` acting, confirmed
  directly. (`μ₃₂` already contains `−1 = ζ^16`, and `ζ₆₄ ∉ ℚ(ζ₃₂)` since
  `[ℚ(ζ₆₄):ℚ] = 32 ≠ 16`, so 32 is the right orbit size, not 64.)
- **But the NUMBER of orbits is 1, 2, 3 or 4 — not always 1.** At `p = 1601` there are
  **four** distinct `μ₃₂`-orbits, all of norm exactly `p`, hence all generators of `Λ₁`,
  hence all **unit-associates of one another by units of infinite order**. So real units
  *can* preserve minimality; it is generic that they do not, not universal.
- Orbits of *equal* norm are unit-associates; orbits of *different* norm are not
  (`p = 1217` carries orbits with `|N|/p = 4` and `8`).

**So the transfer lands but is incomplete.** `K₀ = ℤ ⊕ Cl` plus minimality explains why
the templates are a torsion orbit; it does not predict the *orbit count*, which is a
genuine extra invariant this scan leaves open.

## F. K-theory in condensed matter (tenfold way) — DECORATIVE, ALREADY BANKED

Already recorded as a no-bridge in `notes/periodic_table_information_crystals.md` §6:
"Bott periodicity (homotopy of Lie groups) vs our 2-adic multiplicative order: no
functor, no shared invariant; the common powers-of-two clock is coincidence", and in the
ledger's J-homomorphism entry as **trap #3, "a coincidence of filtration type, not a
bridge"**. Independent re-assessment agrees. To test it honestly one would need (i) a
gapped operator per fold level, (ii) a discrete AZ symmetry acting on it, (iii) a
K-group from clutching data over a parameter sphere, (iv) period-2 or period-8 behaviour
in `v`. We have none of the four — no operator, no clutching function, no sphere. The
only shared token is "gap", in two unrelated technical senses.

## G. Quillen's K-theory of finite fields — PLAIN NEGATIVE

`K₀(F_q) = ℤ`; `K_{2i}(F_q) = 0` for `i ≥ 1`; **`K_{2i−1}(F_q) = ℤ/(q^i − 1)ℤ`**.

No route to our counting problems. Over a field every module is free, so the content of
`K_{2i−1}` comes from the stable homology of `GL_i(F_q)` via the Brauer lift — nothing
resembling subset counting, power-sum syndromes, or lattice minima. Stated plainly
because it is a useful closure: **K-theory sees the principality and class-group
structure of the ambient ring, which is real and which we just used; it does not see
`Λ_max` or which `m`-subsets collide.**

## H. What this changes

1. **One real mechanism gained**: principality explains the template family, and we now
   have it *witnessed by computation* rather than resting on a cited class number —
   which matters, because the single failure (`p = 1889`) is a case where minimality and
   generation come apart, not a failure of `h = 1`.
2. **One new open invariant**: the number of `μ₃₂`-orbits of minimal vectors (1–4 in
   this window). Not predicted by unit theory.
3. **Two closures**: the tenfold way stays dead (third independent verdict), and
   Quillen's `K_*(F_q)` is structurally incapable of seeing subset counts. Neither
   needs revisiting.
4. arXiv 2402.04738 is not a mathematics contact and should not be cited by us.

**BIT-GAIN ON `harith`: ZERO.**
