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

---

# Lit review, part 3: packing factor, percolation, random sequential adsorption

Scanned 2026-08-03. Sources: Wikipedia *Atomic packing factor*, *Percolation threshold*,
*Random sequential adsorption*, *Kepler conjecture*.

**Headline: one LIVE (packing factor, as vocabulary for the slack in our own best
theorem — and it produced an exhibited extremal family), one DECORATIVE (percolation),
one CONTRADICTED (RSA).**

## I. Atomic packing factor — LIVE, and it names the right question

`APF = (N·V_particle)/V_cell`. FCC = HCP = `π/(3√2) ≈ 0.74048`, BCC = `π√3/8 ≈ 0.68017`,
simple cubic = `π/6 ≈ 0.5236`, diamond cubic ≈ 0.34.

**Why this one is not an analogy.** Our best proved bound *is* a packing bound —
`|Λ(RS_k,δ,f)|·C(m,k) ≤ C(n,k)`, because distinct codewords agree on ≤ `k−1` points so
their agreement sets carry disjoint families of `k`-subsets. Dividing through,

```
        φ  :=  Λ_max · C(m,k) / C(n,k)          (k = m − w)
```

is literally a packing fraction: occupied sites over available sites. So APF is the
correct vocabulary for **the slack in our own theorem**, not an imported picture.

**What Hales actually proved, and the precise negative.** Kepler: no packing of congruent
spheres — *not* restricted to lattices — beats 0.74048. Method: Fejes Tóth's reduction to
finitely many local cases, then minimisation of a 150-variable function over 5000+ local
configurations via ~100,000 **linear-programming subproblems**, machine-verified by
Flyspeck (2014). **But those LPs are per-cluster feasibility checks inside a branch-and-
bound exhaustion — NOT a Delsarte/Cohn–Elkies LP-duality certificate.** So Hales' method
is *not* the transferable one. The transferable LP method is Cohn–Elkies (later Viazovska
in dims 8 and 24), and the corpus already runs Delsarte LPs. Recorded precisely rather
than blurred.

**The shape we were hunting.** Gauss (1831) proved 0.74048 optimal among *lattices*;
Hales' whole contribution was eliminating non-lattice arrangements. Equality holds for
FCC **and** HCP — "density ≤ X with equality iff ⟨structure⟩, extremal family
non-unique". That is exactly the sup→max-at-a-named-point shape the place-selection law
predicts.

### I.1 MEASURED — the packing fraction of our own bound

Over the 446 exhaustive cells of `experiments/hunt_the_extremal_family.py`, with
`φ = Λ_max / min(direct, complementary)`:

```
        max φ = 1.0000        median 0.187        min 0.0018
        φ = 1 exactly in 76 cells;  φ ≥ 0.5 in 92;  φ ≥ 0.1 in 281
        the complementary (duality) bound is the tighter one in 102/446
```

**No convergence to a `φ*`.** `φ` spans three orders of magnitude and shows no sign of a
universal constant. So the Kepler analogue — *is there a `φ*` strictly between 0 and 1,
achieved and provably optimal?* — is answered **no** at this range, for the whole family.
It is answered **yes** on one slice, below.

### I.2 THE EXTREMAL FAMILY, EXHIBITED AND PROVED

`φ = 1` occurs in 76 cells and **tightness implies `min(k, k′) = 1` or `m = n`, 76/76 with
no exceptions**. On that slice the bound is not merely attained, it is an identity:

> **Theorem.** Let `m | n`, `w = m − 1` (so `k = 1`), `p ≡ 1 mod n`, `p > m`. Then
> `Λ_max(m, m−1) = n/m`, attained exactly by the `n/m` cosets of `μ_m` in `μ_n`.
>
> *Proof.* **Upper:** the packing bound at `k = 1` is `Λ_max · C(m,1) ≤ C(n,1)`, i.e.
> `Λ_max · m ≤ n`. (Already Lean: `WorstCase.lambdaMax_mul_choose_le'`.)
> **Lower:** let `H = μ_m ⊆ μ_n`, which exists since `m | n`. For a coset `aH` and
> `1 ≤ j ≤ m−1`, `p_j(aH) = a^j Σ_{h∈H} h^j = 0`, since a full character sum over `H`
> vanishes unless `m | j`. So all `n/m` cosets are distinct `m`-subsets in the fibre over
> `z = 0`, giving `Λ_max ≥ n/m`. ∎

Verified exactly, 18/18, at `n = 8, 16, 32, 64`, two primes each: `Λ_max = N(0) = #cosets
= n/m` in every case, and the argmax is `z = 0` throughout.

**Corollary, and it is the sharp part: at `w = m − 1` there are no sporadics at all.**
Equality forces the `z = 0` fibre to be *exactly* the coset family, so `N_sp = 0`
identically on this slice.

**Honest limit.** `k = 1` means rate `ρ → 0` — the opposite corner of the `(ρ,γ)` plane
from the prize, just as `w = 2` is the other one. This is the *shape* the law predicted,
demonstrated, not progress on `harith`. What it shows is that the shape is realisable
here at all, which had not been exhibited before.

## II. Percolation — DECORATIVE, and the reason is structural

Thresholds obtained, with exactness correctly separated: square bond = **1/2 exact**
(Kesten); triangular site = **1/2 exact**; triangular bond = `2sin(π/18) ≈ 0.3473`
**exact**; honeycomb bond = `1 − 2sin(π/18)` **exact**; square site ≈ 0.5927460508
**numerical, unproven**.

**The transfer dies at the root.** Percolation is defined over Bernoulli (or explicitly
correlated) *random* inclusion at a tunable density `p`. Our fibre over a syndrome is not
a random subgraph — it is arithmetically determined, with **no free parameter analogous
to percolation's `p`**. There is no threshold to cross. What we actually have is a plain
non-probabilistic connectivity question on a syndrome-fixed subgraph of the Johnson graph
`J(n,m)` under block moves — which is rigidity itself, answerable only by combinatorial
argument.

**Two clean absences:** no percolation literature for Johnson or Kneser graphs, and no
percolation results under conserved-exchange (Kawasaki) dynamics. Nothing to import.

## III. Random sequential adsorption — CONTRADICTED

Rényi 1-D car-parking constant `θ₁ = ∫₀^∞ exp(−2∫₀^x (1−e^{−y})/y dy) dx = 0.7475979203…`;
2-D disk jamming ≈ 0.5471.

The tempting map was: block-crystalline = close packing, generic same-syndrome = a jammed
state below it. **It fails on the mechanism.** RSA's jamming gap exists *precisely because*
deposition is irreversible — a kinetically trapped, history-dependent metastable endpoint
that cannot rearrange. Our dynamics are the opposite: **reversible Kawasaki exchange with
a conserved order parameter (Model B)**, full detailed balance over the fibre. A
reversible-exchange system does not get stuck for the reason RSA does. Importing 0.547 or
0.7476 would be numerology.

## IV. What this changes

1. **`φ` is the right name for the slack in our best theorem**, and measuring it was worth
   doing: it is tight on a characterised slice and loose by three orders of magnitude
   elsewhere.
2. **An extremal family now exists in this corpus**, exhibited and proved — the cosets of
   `μ_m` — with the same "equality iff ⟨structure⟩" shape as FCC/HCP. At `k = 1` only.
3. **If any packing method transfers it is Cohn–Elkies LP duality, not Hales' exhaustion.**
   That is a concrete, checkable next step, and the corpus already has Delsarte machinery.
4. Percolation and RSA are closed; neither needs revisiting.

**BIT-GAIN ON `harith`: ZERO.**

---

# Lit review, part 4: the tree is the right geometry — percolation, adsorption, QCM

Scanned 2026-08-03. Sources: Wikipedia *Percolation threshold* (re-fetch), *Bethe
lattice*, *Galton–Watson process*, *Adsorption*, *Temkin isotherm*, *Quartz crystal
microbalance*. (*Fowler–Guggenheim isotherm*: **404, no such page.**)

**Correction carried from part 3.** In part 3 I filed percolation DECORATIVE on the
grounds that our object was a syndrome-fixed subgraph of the Johnson graph with no
tunable Bernoulli density. **That was the wrong object.** The corpus's geometry is
ultrametric, and *an ultrametric space is a rooted binary tree*: `μ_n ▷ μ_{n/2} ▷ … ▷ 1`,
level `j` being the `2^j` cosets of `μ_{n/2^j}`, leaves the `n` points, and the distance
between two points set by the level at which they separate. That tree **is** the
FRI/STARK folding tower. Percolation on a tree is the one geometry where the theory is
exact, so the question deserved a second pass.

## J. Percolation on the tree — the geometry is right, the threshold is a reference only

**Negative on sourcing, stated first.** None of the three fetched pages contains
`p_c = 1/(z−1)` or `p_c = 1/b` anywhere. *Percolation threshold* has **zero** Bethe /
Cayley-tree content — only 2-D/3-D lattices and random-graph degree formulas.

What *is* verbatim: *Bethe lattice* — "an infinite symmetric regular tree where all
vertices have the same number of neighbors", layer sizes `z(z−1)^{d−1}`, so the article
names `z−1` as the **branching ratio**, distinct from the coordination number `z`.
*Galton–Watson* — "the probability of final extinction is equal to 1 if `E[ξ₁] ≤ 1` and
strictly less than 1 if `E[ξ₁] > 1`".

Combining the two (a derivation, not a citation): keeping each non-root edge at rate `p`
gives every node `Binomial(z−1, p)` surviving children, critical at `(z−1)p = 1`, hence
`p_c = 1/(z−1)`; for a rooted tree with `b` children per node, `p_c = 1/b`, so **for our
rooted binary tree `p_c = 1/2`**. Exactness on a tree is definitional — no cycles, so the
Bethe approximation is not an approximation there. **Two absences:** no finite-depth
survival asymptotic in any source, and nothing at all on quenched/deterministic
occupation of a tree, which is our actual situation.

### J.1 MEASURED — the conflicts are tree-GENERIC

`experiments/tree_percolation_of_conflicts.py`. For each minimal vector of `Λ₁` take the
occupation profile `o_j = #{level-j nodes met}` (two exponents share a level-`j` node iff
they agree mod `2^j`), and compare level by level against a same-size random baseline.

**`o_j` is a `μ_n`-orbit invariant** — translating exponents permutes the level-`j` nodes
and preserves the count — so this is a legitimate observable on the orbit, which G3 says
is the correct statistical unit.

```
        shape excess (mean of o_j / random, over 1 ≤ j ≤ v−1)
        n = 16   15 primes   mean 1.0095   sd 0.071
        n = 32   23 primes   mean 0.9947   sd 0.067
        n = 64   49 primes   mean 1.0121   sd 0.076
        ALL      87 primes   mean 1.0070   sd 0.073
```

**Within 1% of chance at every `n`.** Per-prime scatter is real (0.72 to 1.17) and larger
than the mean deviation, and the sign is balanced — at `n = 64`, 16 confined / 14 chance
/ 19 spread. So what is established is **no systematic bias**, not the absence of
structure.

**This answers the corpus's standing ultrametric question — "does the ultrametric space
point to where the conflicts end up?" — with NO.** The support of a nucleus sits in the
tree the way a random support of the same size would. And it gives a better reason than
part 3's for percolation not biting: not "there is no tunable `p`", but **the conflict
support is tree-generic, so the tree carries no information about it.**

**A methodological trap, recorded because I fell into it.** My first statistic was the
geometric mean of the branching ratios `o_{j+1}/o_j`. That **telescopes** to
`(o_v/o_0)^{1/v} = |S|^{1/v}` — it depends only on the support *size* and carries no shape
information whatever. Measured against a same-size baseline it returns exactly `1.0000`
at 87/87 primes *by construction*. The suspicious exactness is what caught it. A
statistic that cannot fail is not a measurement.

**Verdict: the tree geometry is LIVE and exact and was worth correcting; `p_c = 1/2` is a
reference constant, not a transferred theorem; and the conflicts turn out generic in it.**

## K. Adsorption — LIVE for the coverage curve, and Poisson wins

Langmuir `θ = KP/(1+KP)`, whose stated assumptions include **"adsorbed molecules do not
interact"**. BET (multilayer) and Freundlich `x/m = kP^{1/n}` (empirical). The
interacting family is **Temkin**: `ln(K⁰p) = −ΔH⁰α_Tθ/(RT) + ln[θ/(1−θ)]`, from a heat of
adsorption falling linearly with coverage.

The reason to send adsorption after RSA died is sound: RSA died on *irreversibility*, and
adsorption is the reversible equilibrium theory, so that objection does not apply.

**The test.** Load `ρ = C(n,m)/p^w` is a pressure and coverage `θ` = fraction of syndrome
classes occupied. Ideal hashing gives `θ = 1 − e^{−ρ}` exactly; Langmuir gives
`Kρ/(1+Kρ)`. Different functional forms, and `θ` is directly measurable. Over 48 exact
cells (`n = 16, 32`; `m = 4,6,8`; `w = 1,2`; four primes each):

```
        RMS relative error   Poisson  0.0345        Langmuir  0.0923
        θ / Poisson   mean 0.9868, range [0.877, 1.034]
        θ / Langmuir  mean 1.0547, range [0.978, 1.253]
```

**Poisson wins by 2.7×.** Langmuir is the wrong shape. And the residual is informative:
the largest deviations from Poisson are systematically **negative** (0.877, 0.904, 0.914
in the unsaturated regime) — coverage *below* ideal, i.e. fewer classes occupied than
chance, which is exactly what clustering does. **That is the Fano finding seen in a
second observable:** super-Poissonian load and sub-Poissonian coverage are one fact.

**Verdict: LIVE for the shape question and it settles it (Poisson, not Langmuir);
DECORATIVE for clustering** — Langmuir, BET, Freundlich and Temkin are all first-moment
theories and none of them predicts a variance.

## L. Quartz crystal microbalance — a pun on the word "crystal"

Sauerbrey `Δf*/f_f ≈ −2f·m_F/Z_q` with `Z_q = 8.8×10⁶ kg m⁻² s⁻¹`, valid only when "the
deposited mass has the same acoustic properties as the crystal" and `Δf/f < 0.05` — i.e.
**rigidly coupled and thin relative to the acoustic wavelength**. Kanazawa extends it
viscoelastically.

We have no acoustic wave, no elastic modulus, and no physical thickness for a sporadic
defect — there is no candidate quantity playing "thin relative to a wavelength". The
linearity Sauerbrey provides is a consequence of exactly the condition we cannot state.
**Killed at that step, not softened.** (For completeness the QCM-D dissipation
discriminator has no exportable numeric threshold either — `Δ(ω/2) ≪ Δf` is qualitative.)

## M. What this changes

1. **The ultrametric tree is the right geometry and I had the wrong object in part 3.**
   Correcting it was worth doing even though the answer came back generic.
2. **The conflicts do not live anywhere special in the tree** — 87 primes, within 1% of
   chance. A standing question closes negatively.
3. **Coverage follows Poisson, not Langmuir**, to 3.5%, with the residual carrying the
   same clustering the Fano factor reports. One fact, two observables.
4. QCM is closed. Percolation is closed for a better reason than before.
5. Trap worth keeping: *a statistic that cannot fail is not a measurement.*

**BIT-GAIN ON `harith`: ZERO.**

---

# Lit review, part 5: structure factor, Sayre, homometry — THE FAMILY IS CLOSED

Scanned 2026-08-03. Sources: xtal.iqf.csic.es *Cristalografía* parte_05; Wikipedia
*Structure factor*, *Sayre equation*, *Patterson function*, *Direct methods
(crystallography)*. (*Homometric structure*: **404, no such page.**
bohrium.com *atomic scattering factor*: **fetch failed twice, WAF-protected, returns only
security tokens — record so nobody retries it.**)

**Headline: every item is a renaming of banked material, vacuous, unsourceable, or
pre-contradicted. The decisive finding is a NEGATIVE that closes the whole family:
crystallography has never produced the counting theorem we need.**

## N. The dictionary is an identity, and three entries were already banked

Our syndrome *is* the first `w` structure factors: `p_j(M) = Σ_r ζ^{jr} = F(j)` for a 1-D
crystal of unit point scatterers with occupancy `1_S`. Not an analogy — the same formula.
But the corpus already owns the consequences:

- `DIFFRACTION.BRAGG.AND.POWDER.THM` (THM, Lean, `Proxigap/Domain/Diffraction.lean`) —
  Bragg factorization `ĉ(χ) = (Σ_{h∈H} χ(h))·Ŝ(χ)`, peaks on the annihilator, plus the
  dark-band corollary.
- Systematic absences. Verbatim: BCC `F = 2f if h+k+ℓ even, 0 if odd`; FCC `F = 4f if
  h,k,ℓ all even or all odd, 0 if mixed`. **This is a confirmed RENAMING** of the banked
  "a full `μ_d`-coset has `p_j = 0` unless `d | j`" — parity vocabulary for divisibility
  vocabulary, no new content.
- Patterson `P(u) = ρ(r) * ρ(−r)`, maximised at `u = 0` "because every atom correlates
  perfectly with itself" — our Cauchy–Schwarz, no new content.

## O. Sayre — confirmed vacuous, now by a second and independent route

My reconstruction was right in form: `1_S² = 1_S` transforms to
`Σ_k F(k)F(j−k) = n·F(j)`, cyclically over all `n` frequencies. **Confirmed correct.**

But the literature side supplies the sharper reason it is useless, and it is *not* the one
I had. In real crystallography `ρ² = ρ` is a genuine restriction, because real electron
density is continuous and smeared — assuming equal resolved point atoms prunes a large
continuous space down to the point-atom subspace, and *that pruning is Sayre's power*. **In
our world `M` is always exactly a 0/1 subset. There is no larger continuous relaxation to
prune, so the identity holds for every candidate `M` unconditionally** — every
non-crystalline, arbitrary `M` included. It cannot separate high-multiplicity from
low-multiplicity configurations because all of them satisfy it identically.

That converges with the banked `SAYRE.IS.FINITENESS.IN.DISGUISE` (THM), which reached
"Sayre removes no 0/1 point" from the algebraic-geometry side and priced the equivariant
certificate space at `2^1048537` — **larger than the brute-force search it was meant to
replace, by `2^17.5`**. Two independent derivations, one conclusion. Worth recording that
the convergence happened, since it makes the kill robust rather than a one-route artifact.

## P. THE DECISIVE NEGATIVE — direct methods have no counting theorem

This was the one question that could have evaded the corpus's pre-registered kill: does
direct methods ever prove *"N reflections determine the structure"*, i.e. a bound on the
NUMBER of solutions rather than a phase-retrieval heuristic? Such a theorem would have a
hypothesis checkable on a **syndrome** (few frequencies, phase kept) rather than on an
**autocorrelation** (all frequencies, phase destroyed), and would therefore escape the
incomparability argument.

**Answer: no. Confirmed absent from every source checked.** The *Direct methods* page
describes practice, not theorems — the methods exploit that "the scattering density must
be a positive real number", work "for small molecules with up to 1000 atoms", and are
"generally not feasible... for larger molecules". That is a search heuristic that verifies
structures *post hoc*; it never bounds the solution set combinatorially.

And homometry is a cleaner double-negative than expected: **no Wikipedia page at all
(404)**, and *Patterson function* does not define homometric structures, does not mention
the Patterson-1944 / Buerger / Rosenblatt / Grünbaum–Moore constructions, and **states no
counting bound**.

**The structural reason, and it is the useful sentence:** classical homometry fixes *all
`n`* frequencies with phase destroyed; our syndrome fixes only the *first `w`* with phase
kept. Ours is the strictly weaker equivalence, so **`Λ_max` upper-bounds the classical
homometric multiplicity — our question is strictly more general than anything homometric
theory addresses.** Crystallography never needed our bound, so it never proved it.

## Q. Two items killed before they cost anything

- **Superstructure / Bragg–Williams `I_super ∝ S²`.** Unsourceable from the assigned pages,
  and independently **pre-contradicted**: the long-range order parameter `S(T)` is a
  mean-field *thermal-equilibrium* quantity, the same class of object as the
  `exp(−ΔH/kT)` defect activation already foreclosed by our p-flatness measurement. It
  would die on contact even if sourced. Not pursued.
- **Atomic scattering factor.** Gutted structurally, independent of the fetch failure: all
  our scatterers are identical unit points, so `f ≡ 1` and form factors, Debye–Waller
  smearing and dispersion corrections have nothing to act on. And there is **no
  valuation-graded multipole formalism** — channels are graded by angular momentum `l`, a
  representation label of `SO(3)`, never by a subgroup-chain depth. Our `v_2(r)` grading
  is our own theorem; "multipole" would be borrowed words for it.

## R. Verdict: close the family, not the pages

Five scans over three days have taken crystallography, defect chemistry, third-law
thermodynamics, packing, percolation, adsorption and diffraction. The pattern is now
consistent enough to act on:

1. **Every structural correspondence is exact and already banked** — structure factor,
   systematic absences, Patterson, Bragg, the fold as Fourier decimation. The corpus got
   there first, and in Lean.
2. **Every *technique* either is vacuous on our objects** (Sayre, because we have no
   continuous relaxation to prune) **or is a heuristic without a counting theorem**
   (direct methods).
3. **Every *rate* or *thermal* law is foreclosed by p-flatness** — defect activation,
   defect association, Bragg–Williams order.

The one method that has not been tried and is not foreclosed remains **Cohn–Elkies LP
duality** (part 3), which is a genuine duality certificate rather than an exhaustion, and
for which the corpus already has Delsarte machinery. That is where any further packing- or
diffraction-adjacent effort should go. **The crystallography seam is otherwise mined out
and should be closed as a family rather than one page at a time.**

**BIT-GAIN ON `harith`: ZERO.**

## S. Addendum — Pontryagin duality: the two banked laws are one theorem, and it is not
about powers of two

*Sources: Wikipedia* Pontryagin duality*,* Reciprocal lattice*.*

Verbatim: `Z/nZ^ ≅ Z/nZ`, with the page explicit that the isomorphism is **not
canonical**; and, for lattices, "the dual group `V^` to `V` is again a real vector space,
and its closed subgroup `L^` dual to `L` turns out to be a lattice in `V^`" — so
reciprocal space *is* the Pontryagin dual of direct space, not an analogy for it. (Both
pages lack the annihilator theorem, character orthogonality and index arithmetic; those
had to be derived.)

**No new number, so DECORATIVE by our standard. But one structural sentence is worth
keeping**, because it is a generality certificate for two facts we use constantly:

- For `H ≤ Z/n` of order `d`, the annihilator `H^⊥ = {r : χ_r|_H = 1}` has order `n/d`.
  Our coset law — a full `μ_d`-coset has `p_j = 0` unless `d | j` — is exactly the
  statement that `χ_j` lies in `μ_d`'s annihilator.
- Dually, the fold tower `μ_n ▷ μ_{n/2} ▷ … ▷ 1` transforms to the **reversed chain of
  annihilators in frequency space**, and the level at which a character first enters that
  chain is `v_2(r)`.

So **the coset-vanishing law and the `v_2` grading are the two halves of one
subgroup ↔ annihilator duality statement** — and that statement holds for *any* finite
abelian group and *any* subgroup chain. Neither is an accident of `n = 2^v`; the `v_2`
grading is the annihilator filtration dual to the fold tower rather than an ad hoc choice.

**Where this could matter:** `PROPOSED.STABILIZER.LADDER...COMPOSITE.N.EXPERIMENT.
UNADJUDICATED` is OPEN. This says the coset law and the grading would transfer to
composite `n` with no new proof — only the *2-adic* specifics (antipodal pairs, the
binary tree, `d₀ = 2w`) are power-of-two facts. That narrows what a composite-`n`
experiment would actually be testing.

## T. Addendum 2 — the round-5 sourcing gap is closed, and `IL(H)` is our own Dirichlet kernel

**Record correction.** Part 5 recorded the atomic-scattering-factor verdict as reached
*structurally, independent of a fetch failure*. The formulas have since been obtained from
the CSIC course pages (the bohrium page remains WAF-blocked and unfetchable — that part
of the note stands). So the verdict is now **sourced rather than inferred**, and it is
unchanged:

- `f(H) = 4π ∫₀^∞ r²ρ(r) (sin Hr / Hr) dr`, with `H = 2sinθ/λ` and `f(0) = Z` stated
  explicitly.
- Debye–Waller: `f(H)·exp[−B_iso sin²θ/λ²]` with `B = 8π²⟨u²⟩`.
- Anomalous dispersion: `f(H) = f₀ + f′ + i f″`.

**And the sourcing makes the kill mechanical rather than merely structural.** Both
Debye–Waller and anomalous dispersion are corrections *to a nontrivial `f(H)`* — one an
exponential envelope from thermal smearing of a real electron cloud, the other a phase
shift of a base profile. Our scatterers are identical unit points on the circle, so
`f ≡ 1` for every `H`: **there is no cloud to vibrate and no base profile to correct.**
Every one of these corrections modifies a spatial profile we do not have. That is *why*
the apparatus is gutted, not just *that* it is.

The anisotropy remark is also now sourced — "the hypothesis of isotropy… appears to be
unsuitable for transition momentum in which d or f orbitals are involved" — confirming
that the angular apparatus exists precisely to handle `l > 0` clouds, and **still with no
valuation-graded analogue anywhere**. Grading is by orbital angular momentum, full stop.
Our `v_2(r)` grading remains our own.

**One new object, and it is ours already.** The lattice-interference function `IL(H)` is a
product of terms `sin²(πCx)/sin²(πx)`, "almost zero for all `x` except where `x` is an
integer multiple of `π`, where it takes its maximum value `C²`", with maxima going as
`M₁²` and narrowing as the cell count grows. That is exactly the **squared Dirichlet
kernel** `|Σ_{m<M} e^{iθm}|² = sin²(Mθ/2)/sin²(θ/2)` — the same finite-geometric-sum
identity behind every power-sum computation here, and specifically the **Dirichlet-kernel
packet already measured** in `experiments/angular_waves_comb_and_packet.py`. Peak height
`M²` ↔ the block-crystalline degeneracy scaling; narrowing width ↔ how sharply a coset
localises in frequency. **RENAMING**, correctly classified, no new quantity.

**Net effect: one verdict moves from inferred to sourced, one object is identified and
classified as ours. No prior verdict changes and no new number becomes measurable.** The
family stays closed.

---

# Part 6: the audit reorganised BY TECHNIQUE CATEGORY, not by page

Prompted by a fair objection: parts 1–5 closed the family on "no counting theorem", and
counting is only one *kind* of technique. `p = ℏk` makes reciprocal space **momentum
space**, which opens a different toolbox. Auditing that toolbox by category, so the
closure is a statement about techniques rather than about pages.

## A. Counting / enumeration — CLOSED (part 5)
No counting or uniqueness theorem in direct methods or homometry. `Λ_max` upper-bounds
classical homometric multiplicity, so the literature was never asking our question.

## B. Uncertainty inequalities — BANKED IN LEAN, and my instinct was wrong
`UNCERTAINTY.EQUALITY.THM` (THM, `Proxigap/Domain/Uncertainty.lean`): Donoho–Stark /
Matolcsi–Szűcs `|supp f|·|supp f̂| ≥ N`, machine-checked over `ZMod N`, with equality iff
`f = c·χ·1_{a+H}` (Smith 1990).

**The correction I needed:** I was about to observe that our block-crystalline states are
the uncertainty extremisers. **The corpus already proved that FALSE** — it "falsifies
R48's anchor: the crystal is NOT the set of minimum-uncertainty states — the SINGLE BLOCKS
are, and the crystal is the set of their UNIONS." A union of two or more cosets is not a
coset, so it is not an equality case.

**And the strengthening I wanted does not exist.** I hoped a sharper uncertainty principle
for non-coset supports would lower-bound the weight of a collision difference `c` and
thereby feed the packing bound. It cannot: for `ĉ` vanishing on `w` consecutive
frequencies the sharp statement is the **BCH bound `|supp c| ≥ w+1`**, already banked
(`MILE.PTE.FOURIER`) — and it is **tight**, because Reed–Solomon codes are MDS and meet
Singleton with equality. There is no slack to recover. (Tao's sharper `|supp f| + |supp f̂|
≥ p+1` is prime-order only and fails on `ℤ/2^v`, where subgroups saturate the bound
exactly.)

## C. Symmetry / selection rules — RENAMINGS (parts 4–5)
Systematic absences = the coset-vanishing law; Pontryagin duality shows that law and the
`v_2` grading are two halves of one annihilator statement (addendum S).

## D. Momentum conservation under folding — BANKED IN LEAN
`ANGULAR.MOMENTUM.THM` (THM, `Proxigap/Domain/AngularMomentum.lean`): `T χ_r = 2χ_{r/2}`
for `r` even, `T χ_r = 0` for `r` odd — the fold is the **binary-digit shift on the mode
label**, and the rotation number `r/n` is conserved. That is exactly the momentum-space
content of "the fold is Fourier decimation", already machine-checked.

## E. Dispersion, band structure, zone edge — EXAMINED AND KILLED
`NO.DOUBLER.THE.ZONE.EDGE.IS.SIGMA.EVEN.AND.A.PROJECTION.IS.NOT.A.DISPERSION.RELATION`
(THM). The Brillouin zone edge is `m = n/2`, which is **σ-even** for every `v ≥ 2`, and
lands in the sector proved to contain no sporadic pair. Nielsen–Ninomiya doubling killed
twice independently. Downstream of "a projection is not a dispersion relation":
**effective mass** `m* = ℏ²/(d²E/dk²)` has nothing to differentiate, and **van Hove
singularities** need a continuum DOS — ours is a finite combinatorial spectrum (the `Q₄`
density of states is 11 integer strata), so no divergence can form.

## F. Variational / period selection (Peierls) — CHEAP INFORMATIVE MISMATCH
Peierls: a 1-D chain dimerises, doubling the period and opening a gap at the zone
boundary. The mechanism *selects a period*, which is exactly the question "why `d₀`?".
But Peierls ties the period to the **filling** (`2k_F`, i.e. to `m/n = 1−δ`), whereas our
`d₀ = 2w` is set by the **number of constraints** and is independent of the filling.
Different selectors, so the mechanism does not transfer — recorded rather than tested,
since the mismatch is visible without computation.

## G. Transport / Umklapp — FORECLOSED
Normal-vs-Umklapp classification is about **rates**, and rates need a time axis.
`PHASE.DIAGRAM.IS.ONE.BOUNDARY` already kills that: "a rate needs a time axis — there is
none, since the fold tower is 21 points with no continuum limit."

## H. Convex duality — THE ONE LIVE ITEM, and it is itself a momentum-space method
Cohn–Elkies. And the objection that prompted this audit actually **strengthens** the
recommendation rather than opening a rival: Cohn–Elkies works entirely in reciprocal
space — choose a test function with `f̂ ≥ 0` and `f ≤ 0` outside a ball, and the linear
programming bound follows from Poisson summation. **It is a momentum-space positivity
method**, which is the same positivity the Weil precedent pointed at and the only one not
yet foreclosed. Delsarte machinery already exists in the corpus.

## Verdict
Eight technique categories. Six closed (counting, symmetry, dispersion, variational,
transport, and the uncertainty inequalities — the last banked rather than dead). One is
banked in Lean (momentum conservation under the fold). **One is live: Cohn–Elkies LP
duality**, and the momentum-space framing is the reason to take it seriously rather than
a reason to reopen anything else. The closure survives the objection, but it should now be
read as a statement about *techniques*, which is a stronger and more useful claim than the
page-by-page version.

**BIT-GAIN ON `harith`: ZERO.**
