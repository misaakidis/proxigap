# SCAN: Orbifold / Fibrifold / Geometric Group Theory — five assertions checked against source pages

Scanner run. Sources fetched directly (Wikipedia `action=raw` wikitext, not a summarizing intermediary) on 2026-08-10:
- https://en.wikipedia.org/wiki/Orbifold
- https://en.wikipedia.org/wiki/Fibrifold
- https://en.wikipedia.org/wiki/Geometric_group_theory
- https://en.wikipedia.org/wiki/Infinite_dihedral_group

This is the scanner's work: FETCH and REPORT only. Not vouched, not adjudicated, no connection to the prize argument.

---

## 1. Orbifold basics — https://en.wikipedia.org/wiki/Orbifold

**(a) Locally modelled on a quotient of a manifold by a finite group, with cone/singular points where isotropy is nontrivial**

The page says, verbatim:

> "an orbifold is a topological space that is locally a finite group quotient of a Euclidean space."

and, in "Formal definitions":

> "instead of being locally modelled on open subsets of R^n, an orbifold is locally modelled on quotients of open subsets of R^n by finite group actions. The structure of an orbifold encodes not only that of the underlying quotient space, which need not be a manifold, but also that of the isotropy subgroups."

It also states the historical framing: "orbifolds arose first as surfaces with singular points long before they were formally defined," and later, for the 2-dimensional case specifically, lists three types of singular points: "A boundary point," "An elliptic point or gyration point of order n," and "A corner reflector of order n." It does not use the term "cone point" anywhere on the page (checked — no match for "cone point"/"cone points").

**Verdict: CONFIRMED**, with a correction of emphasis — the page's general definition is stated in terms of "underlying quotient space" and "isotropy subgroups," not "cone points"; "cone point" terminology does not appear at all. The general local model is by finite group quotient (matches "manifold" reading — it says "quotient of open subsets of R^n," i.e., locally Euclidean, which is consistent with your phrasing but the page's own words are "quotients of open subsets of R^n by finite group actions," not "quotient of a manifold").

**(b) The quotient of a circle by a reflection is a 1-orbifold, namely a closed interval with two mirror endpoints**

**NOT ADDRESSED on the Orbifold page.** There is no discussion anywhere on this page of a circle quotiented by a reflection, no phrase "closed interval," and no worked 1-dimensional example of this kind. (Full-page grep for "1-dimensional," "one-dimensional," "closed interval," "mirror" turns up nothing relevant to this claim; the one hit for "mirror" is an unrelated example about a manifold-with-boundary's "double... formed by gluing together a copy of N and its mirror image.")

Flag for you: I did find this exact picture — "the quotient under aliasing is the orbifold [0, 0.5 fs], with a Z/2 action at the endpoints (the orbifold points), corresponding to reflection" — but it is on the **Infinite dihedral group** page, not the Orbifold page (see Item 5 below / that page's "Aliasing" section). If you're citing this claim, cite that page, not Orbifold.

**Verdict: NOT ADDRESSED** on the named source (Orbifold page). A closely related statement exists on a different page (Infinite dihedral group), noted above.

**(c) 1-dimensional orbifolds are classified and the list is short**

**NOT ADDRESSED.** The Orbifold page has no section on 1-dimensional orbifolds and gives no classification or list for dimension 1. It jumps from general/formal definitions straight to "Two-dimensional orbifolds" (with a full classification table of the non-hyperbolic 2-orbifolds) and then "3-dimensional orbifolds." No 1-dimensional classification appears anywhere in the article.

**Verdict: NOT ADDRESSED.**

---

## 2. Orbifold Euler characteristic and multiplicativity — https://en.wikipedia.org/wiki/Orbifold

The page gives **only the 2-dimensional formula**, in the "Two-dimensional orbifolds" section, verbatim:

> "A compact 2-dimensional orbifold has an Euler characteristic χ given by
> χ = χ(X₀) − Σᵢ(1−1/nᵢ)/2 − Σᵢ(1−1/mᵢ),
> where χ(X₀) is the Euler characteristic of the underlying topological manifold X₀, and nᵢ are the orders of the corner reflectors, and mᵢ are the orders of the elliptic points."

This is a weighting-type formula involving 1/n and 1/m terms (orders of corner reflectors / elliptic points), but it is **not** phrased as a general "weight each point/cell by 1/|isotropy group|" statement, and it is specific to compact 2-orbifolds.

Earlier in the article, in the introductory example (2-sphere quotiented by a π-rotation), the page states: "the orbifold fundamental group of O is Z₂ and its orbifold Euler characteristic is 1" — an example value, not a general definition.

**Multiplicativity in coverings (χ_orb(cover) = degree × χ_orb(base)): NOT ADDRESSED anywhere on the page.** No sentence states or implies this multiplicative relationship; the word "degree" does not occur in that sense on the page, and there is no discussion of Euler characteristic under covering maps.

**Verdict:**
- General 1/|isotropy group| weighting definition: **NOT ADDRESSED** (only the 2D corner-reflector/elliptic-point formula is given, as you anticipated might be the case).
- Multiplicativity in coverings: **NOT ADDRESSED** — no such statement appears on the page at all, confirmed or otherwise.

---

## 3. Orbifold fundamental group and covering theory — https://en.wikipedia.org/wiki/Orbifold

**(a) Orbifolds have a fundamental group and a covering theory, with coverings corresponding to subgroups of the orbifold fundamental group**

The page does have a full "Orbifold fundamental group" section. Verbatim:

> "There are several ways to define the orbifold fundamental group. More sophisticated approaches use orbifold covering spaces or classifying spaces of groupoids. The simplest approach (adopted by Haefliger and known also to Thurston) extends the usual notion of loop used in the standard definition of the fundamental group."

> "An orbifold path is a path in the underlying space provided with an explicit piecewise lift of path segments to orbifold charts and explicit group elements identifying paths in overlapping charts; if the underlying path is a loop, it is called an orbifold loop. ... The orbifold fundamental group is the group formed by homotopy classes of orbifold loops."

> "A universal covering orbifold can be constructed for an orbifold by direct analogy with the construction of the universal covering space of a topological space..."

So: fundamental group — yes, defined and discussed at length. Covering spaces ("orbifold covering spaces," "universal covering orbifold") — yes, mentioned and constructed. **However**, the specific claim that coverings correspond to subgroups of the orbifold fundamental group is **not stated anywhere on the page** — I searched the full text for "subgroup" and found no sentence asserting a Galois-type correspondence between orbifold coverings and subgroups of π₁^orb. The page's covering-theory content is limited to: developability/goodness criteria, the universal covering orbifold's construction, and the "local homomorphism" of Γ into the orbifold fundamental group being injective iff developable. No general classification-of-coverings-by-subgroups statement.

**Verdict: PARTIALLY CONFIRMED / PARTIALLY NOT ADDRESSED.** Fundamental group and covering-space machinery for orbifolds: confirmed present. The specific "coverings correspond to subgroups" statement: not addressed (absent from the page).

**(b) The orbifold fundamental group of the closed interval with two mirror endpoints is the infinite dihedral group**

**NOT ADDRESSED.** As noted in Item 1(b), the Orbifold page never discusses this example (circle-by-reflection / closed interval with two mirror points) at all, so it does not state what its orbifold fundamental group is. The phrase "infinite dihedral" does not appear anywhere on the Orbifold page (checked by full-text search).

**Verdict: NOT ADDRESSED** on the Orbifold page.

---

## 4. Fibrifolds — https://en.wikipedia.org/wiki/Fibrifold

The entire substantive prose of the article is one sentence plus caption material. Verbatim, in full:

> "In mathematics, a fibrifold is (roughly) a fiber space whose fibers and base spaces are orbifolds. They were introduced by [Conway, Delgado Friedrichs, Huson, Thurston], 'On three-dimensional space groups,' Beiträge zur Algebra und Geometrie, 2001, who introduced a system of notation for 3-dimensional fibrifolds and used this to assign names to the 219 affine space group types. 184 of these are considered reducible, and 35 irreducible."

**What a fibrifold is:** "(roughly) a fiber space whose fibers and base spaces are orbifolds."

**Who introduced it:** The citation authors are **John Horton Conway, Olaf Delgado Friedrichs, Daniel H. Huson, and William P. Thurston** (2001) — i.e., four authors, not three; your recollection named Conway, Delgado Friedrichs, Huson but omitted **Thurston**, who is the fourth co-author per the page's own citation (and is wikilinked as William Thurston in the article).

**What they classify:** "used this to assign names to the **219 affine space group types**." This matches your assertion of three-dimensional space groups (219 is the standard count of 3D crystallographic/affine space groups).

**Fibered/irreducible split:** "184 of these are considered reducible, and 35 irreducible." (184 + 35 = 219, consistent.) The image caption in the "Irreducible cubic space groups" section additionally notes: "The 35/36 irreducible cubic space groups... 212 and 213 are enantiomorphous pairs giving the same fibrifold notation" — i.e., among the 35 irreducible groups, two (space groups 212 and 213) are an enantiomorphous pair sharing one fibrifold symbol, which is why some tables show "36" cubic groups mapping to "35" fibrifold labels.

The word "reducible" is used by the page itself (not "fibered" vs. "irreducible" — the page's own dichotomy is **reducible vs. irreducible**, not "fibered vs. irreducible" as you phrased it). No further explanation of what "reducible" technically means is given in the prose — the page does not elaborate on the mechanism of the reducible/irreducible split beyond stating the counts.

**Verdict: CONFIRMED** on: fibrifold definition, use to classify 219 space groups via reducible (184) vs. irreducible (35) split. **CORRECTED**: the introducing-authors list should include William P. Thurston as a fourth co-author, not just the three you named. Also note the page's terminology is "reducible/irreducible," not "fibered/irreducible" — it never uses the word "fibered" to name this dichotomy in the prose (only "fiber space" in the opening definition).

---

## 5. Geometric group theory — https://en.wikipedia.org/wiki/Geometric_group_theory and https://en.wikipedia.org/wiki/Infinite_dihedral_group

**(a) Quasi-isometry as the basic equivalence**

Confirmed, verbatim from GGT page:

> "A particularly influential broad theme in the area is Gromov's program of classifying finitely generated groups according to their large scale geometry. Formally, this means classifying finitely generated groups with their word metric up to quasi-isometry."

**Verdict: CONFIRMED.**

**(b) Growth of groups**

Confirmed, verbatim (same paragraph, listing quasi-isometry invariants):

> "The study of properties that are invariant under quasi-isometry. Examples of such properties of finitely generated groups include: the growth rate of a finitely generated group; the isoperimetric function or Dehn function of a finitely presented group; the number of ends of a group; hyperbolicity of a group; ... amenability of a finitely generated group; being virtually abelian ...; being virtually nilpotent; being virtually free; ..."

**Verdict: CONFIRMED** — growth rate is explicitly listed as a quasi-isometry invariant studied in the field.

**(c) Whether virtually cyclic groups are regarded as trivial/degenerate cases**

**NOT ADDRESSED on either page.** Full-text search of the GGT page for "virtually cyclic" finds no match at all (the page mentions "virtually abelian," "virtually nilpotent," "virtually free" in its list of quasi-isometry-invariant properties, but never "virtually cyclic," and never characterizes any of these as "trivial" or "degenerate"). The Infinite dihedral group page likewise never uses the phrase "virtually cyclic."

**Verdict: NOT ADDRESSED** on either named page.

---

### Checking your four specific claims about the infinite dihedral group (virtually cyclic / linear growth / amenable / quasi-isometric to Z) against GGT and Infinite dihedral group pages

Full-text search of https://en.wikipedia.org/wiki/Infinite_dihedral_group for "virtually cyclic," "amenable," "growth," "quasi-isometric," "quasi-isometry" — **zero matches for all four terms.** None of the four properties you list (virtually cyclic, linear growth, amenable, quasi-isometric to Z) is stated anywhere on the Infinite dihedral group page. That page instead covers: definition/presentations (⟨r,s | s²=1, srs=r⁻¹⟩ and ⟨x,y | x²=y²=1⟩), its isomorphism to a semidirect product of Z and Z/2 and to the free product Z/2 * Z/2, its role as automorphism/isometry group of Z, its appearance as three 2D frieze groups (p1m1, p2, p2mg), and an extended "Aliasing" section (signal processing) where it notes the aliasing quotient is "the orbifold [0, 0.5 fs], with a Z/2 action at the endpoints... corresponding to reflection."

The GGT page does not mention the infinite dihedral group by name at all (checked: no occurrence of "dihedral" anywhere in that article).

**Verdict for all four (virtually cyclic, linear growth, amenable, quasi-isometric to Z): NOT ADDRESSED** by either named source. Both pages are silent on these specific properties of Dih∞; neither confirms nor contradicts them — they simply are not discussed there.

---

## Summary table

| # | Assertion | Verdict |
|---|---|---|
| 1a | Orbifold = local finite-group quotient, cone points where isotropy nontrivial | CONFIRMED (quotient/isotropy language), but page never uses the term "cone point" |
| 1b | Circle/reflection quotient = closed interval, two mirror endpoints, as 1-orbifold example on Orbifold page | NOT ADDRESSED on Orbifold page (this picture appears instead on the Infinite dihedral group page, re: aliasing) |
| 1c | 1-dim orbifolds classified, short list | NOT ADDRESSED — no 1-dimensional classification on the page at all |
| 2 | χ_orb defined via 1/\|isotropy\| weighting; multiplicative under coverings | Only 2D corner-reflector/elliptic-point formula given; general weighting definition NOT ADDRESSED; multiplicativity claim NOT ADDRESSED (absent) |
| 3a | Orbifold π₁ and covering theory exist; coverings ↔ subgroups of π₁^orb | π₁^orb and covering-space machinery: CONFIRMED present. "Coverings correspond to subgroups": NOT ADDRESSED (absent) |
| 3b | π₁^orb of closed interval w/ 2 mirror endpoints = infinite dihedral group | NOT ADDRESSED — example not on the page at all |
| 4 | Fibrifold: fiber space of orbifolds; introduced by Conway, Delgado Friedrichs, Huson (+Thurston, per page); classifies 219 space groups, 184 reducible / 35 irreducible | CONFIRMED, with CORRECTION: page's author list has four names (includes Thurston); page's own dichotomy language is "reducible/irreducible," not "fibered/irreducible" |
| 5a | Quasi-isometry = basic equivalence (GGT) | CONFIRMED |
| 5b | Growth of groups discussed (GGT) | CONFIRMED |
| 5c | Virtually cyclic groups called trivial/degenerate (GGT) | NOT ADDRESSED |
| 5d | Dih∞ is virtually cyclic / linear growth / amenable / quasi-isometric to Z (GGT or Infinite dihedral group page) | NOT ADDRESSED — none of the four properties appears on either page |

---

*Scanner's work. Not vouched. Discrepancies flagged above, not smoothed over.*
