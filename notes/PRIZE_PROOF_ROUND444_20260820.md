# PRIZE ROUND 444 — building the Merkle tree from the horizon: the second tree is the real subfield, the census is a zipper, and attack/safety are one expansion

**2026-08-20. Brainstorm round** (analytical; one conjecture queued for machine test). Companion
to R443 (root-first = Hensel). "From the horizon" is not a variant of the root build — it is a
**second tree**, and its identification names the reflection strata and reorganizes the census.

---

## 1. The two trees are the CM pair `[identification P; reframe]`

The root build folds by squaring (`x ↦ x²`, Frobenius — the 𝔮-adic tree; antipodes nearest).
From the horizon the same circle-doubling reads as cos-doubling: the fold is
**Joukowski/Chebyshev** (`x ↦ x + c/x`), cells = reflection pairs `{x, c/x}`, closed
configurations = **B44's reflection strata**. Classically:

> reflection-symmetric `T` ⟺ self-reciprocal locator ⟺ coefficients in `ℚ(ζ_n)⁺` (up to a
> monomial twist; part2's middle-vanishing computation is this statement `[P]`). **Root tree =
> the cyclotomic tower; horizon tree = the real-subfield tower — the CM structure of the
> domain.**

Consequences: stratum 0 = root-tree closed cells; reflection families = horizon-tree closed
cells; the dihedral group = both trees jointly, with B43's class equation over it as the master
census. The "third species" (R436's 88%) is the generic stratum of the *joint* tree — big as a
family, image-collapsed by the root tree's Hensel reconstruction. **Division of labour: the root
tree counts images (fibres, B55); the horizon tree generates the families that evade it
(B44).** A complete census runs both folds — the two-horn budget's final form.

## 2. The zipper `[route]` — census as a meet-in-the-middle splice count

Origin build reads `e₁, e₂, …` up (anchored; shells classify its ties, B27/28); horizon build
reads `e_m, e_{m−1}, …` down (anchored via reciprocity — the horizon build of `T` is the origin
build of `T^{−1}`, B8/B48). The certificate window `(e_j, e_{j+1})` is the **equator — the
meeting front**:

> `#Bad = #{pairs of anchored half-expansions splicing consistently at the window}` — a
> **transfer-matrix count** over a finite splice window: identity-grade, vacuity-safe.

Anchor transport = "the zipper closes deterministically"; O1 becomes the splice combinatorics of
a finite window attacked from two rigid sides instead of one.

## 3. The horizon expansion `[organizing]` — attack and safety are one series

Census built horizon-first: zeroth term = the leading coefficient's census = the product word's
equidistributed count = **the attack theorem C6**; first correction inward (one coefficient
condition) = **the safety theorem at rung 2**. The prize's two-sidedness is the first two terms
of one expansion from infinity. And the horizon supplies the root build's **termination**: the
numeral is finite because the archimedean size caps the digits (SCO.NORTH; the product formula)
— the horizon is why the root build halts.

## 4. Conjecture (fenced): dual numerals are horizon degeneracies

The root reading's ambiguities (O1b′) should be configurations **individually near the horizon
tree's closed cells** (near-self-reciprocal locators) — *not* reflections of each other, which
R438 excluded (0/400 dihedral pairs; the fence). Machine test queued: classify the `n = 32`
collision list by distance-to-self-reciprocity. If confirmed, O1b′'s list acquires a name
(real-subfield degeneracy), and the two trees close M4 between them: root tree = uniqueness,
horizon tree = the exception list.

## 5. Owed

(i) The zipper's transfer matrix written explicitly at the window (finite, elementary);
(ii) the §4 machine test; (iii) fold §1 into the paper's architecture (the "two grand
mechanisms" = the CM pair — replaces ad-hoc two-horn language, including C7's amendment
wording); (iv) check whether the horizon tree's Hensel (Chebyshev-side reconstruction) gives an
independent readout of the reflection strata's images (expected: the Joukowski quotient collapse
of B44, now as an algorithm).

## Fences

§1's identification (reflection-symmetric ⟺ real-subfield locator) is a one-line proved
statement; the CM framing is organization. §2–§3 are routes/organization — no counts change.
§4 is a conjecture with a named fence. **The prize is not proved.**
