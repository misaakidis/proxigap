# Elliptic curves — where they fit: the crystal is the cusp

Orchestrator note (2026-08-03, user: "what about elliptic curves,
where do they fit in the model?" + "what do you want to explore
with fresh eyes?"). Feeds R178 (after R177). Consult-backwards
duties named inline. Not banked.

## 1. The classification frame: the crystal is 𝔾_m, and E is the
##    third group

The one-dimensional connected algebraic groups are exactly three:
the additive group 𝔾_a, the multiplicative group 𝔾_m, and the
elliptic curves E. The crystal lives ENTIRELY on 𝔾_m: the domain
is μ_n ⊂ 𝔽_p*, the characters are 𝔾_m-characters, the Gauss sums
bridge the additive and multiplicative faces (the odd-sector
torsor note). The model already uses two of the three groups —
additive rows, multiplicative columns. **Elliptic curves are the
third and last one-dimensional group: the complete (projective)
one, where the additive and multiplicative faces fuse.** The
question "where do they fit" has a classification-grade answer.

## 2. The Tate curve: an elliptic curve IS the crystal with
##    periodic time

The precise statement (Tate uniformization — flag: this is the
Tate CURVE, not Tate's thesis; R44's banked round is the thesis,
a different object, name-collision fence): over a p-adic field an
elliptic curve with multiplicative (bad) reduction is
E ≅ 𝔾_m / q^ℤ — the multiplicative group quotiented by the powers
of one element. In model coordinates the quotient identifies the
tower periodically along the valuation direction: **an elliptic
curve is the crystal with its time made periodic — one closed
loop.** Three consequences, each with a banked anchor:

- CYCLE RANK: R156 banked that the matching has cycle rank 0 (the
  Ising-not-gauge derivation) and R137 banked the tree (Bruhat–Tits
  at q=2). Genus counts independent loops; the crystal is genus 0.
  Mumford's p-adic uniformization makes this exact: quotients of
  the tree by rank-g Schottky groups give genus-g curves — the
  reduction graph of a Tate curve is a single cycle. **The crystal
  has no elliptic curve inside it because it has no loop; adding
  ONE loop of time is exactly genus 1.**
- FINITE-v VERDICT: the quotient needs the tower unbounded in the
  translation direction; the finite tower TERMINATES (the arrow
  ends at the terminal object — R157's crunch = heat death; R139's
  scope stamps). So in-model elliptic curves are
  **absent-with-reason at finite v: time has an endpoint and
  cannot close.** At v = ∞ the solenoid (R43's banked round is
  exactly the 2-adic solenoid = inverse limit of the doubling
  tower) is where such quotients live — the flexible side opening
  at v = ∞ again, consistent with the stamps.
- THE CUSP: degenerating an elliptic curve maximally (j → ∞, the
  nodal limit) yields 𝔾_m. On the moduli of elliptic curves the
  crystal therefore sits AT THE CUSP — and R46's banked
  theta/modular round already lives on exactly that moduli space,
  with q-expansions = expansions AT the cusp. **Everything the
  corpus has done with theta functions and modular forms was
  boundary-of-moduli mathematics: the crystal is the boundary, and
  elliptic curves are the interior.** (Verdict candidate, to
  adjudicate: "modular forms see the crystal because the crystal
  is the cusp they expand around.")

## 3. The fold's elliptic costume: the 2-isogeny, and Gauss's AGM

On 𝔾_m the fold renders as z ↦ z² (banked, R129/R161). The
elliptic analogue of the squaring map is the 2-ISOGENY
E → E/⟨T⟩ (quotient by a 2-torsion point, degree 2). Chains of
2-isogenies are the elliptic squaring tower, and they are old
friends twice over:
- GAUSS'S AGM: the arithmetic-geometric mean iteration computes
  elliptic periods by a quadratically convergent (digit-DOUBLING)
  iteration that IS a 2-isogeny chain — the same convergence
  signature as the banked squaring tower and the √2 convergents
  (R129/R161/R165; the rate-belongs-to-the-approximant fence from
  R165 applies verbatim).
- DESCENT: Fermat's infinite descent, in its modern form, is
  2-descent on elliptic curves — "descent" as a NAME originates
  in the elliptic house the model's own descent resembles.
- THE VOLCANO: ordinary curves over 𝔽_p organize under ℓ-isogenies
  into ISOGENY VOLCANOES whose levels are indexed by the
  ℓ-valuation of the endomorphism ring's conductor — for ℓ = 2, a
  v₂-valuation ladder. NAME the resemblance to the crystal's shell
  partition (layers = v₂ shells, R155/R156), do not identify it:
  the volcano's depth is conductor-valuation, the crystal's is
  index-valuation — a structural rhyme at exactly the model's
  prime, to be priced, not claimed.

## 4. The critical line one genus up, and the idoneal thread

- The corpus's one PROVABLE critical magnitude is |Gauss sum| = √p
  (R73/R125) — which is the Riemann hypothesis for genus-0 objects
  over 𝔽_p. One genus up the same statement is HASSE'S BOUND
  |a_p| ≤ 2√p — RH for elliptic curves, also a theorem. **The
  provable-critical-line ladder is graded by genus: crystal level
  (genus 0, Gauss sums) proved; elliptic level (genus 1, Hasse)
  proved; the model's own wall sits elsewhere** (mod-p sporadics,
  not archimedean magnitudes — the walls stand; counting law).
- SATO–TATE: the DISTRIBUTION of the Frobenius angle across p is
  the angular statistic of the elliptic level — the radial/angular
  split's vocabulary applies (the magnitude is pinned at √p; the
  content is in the angle). Frontier flag only.
- IDONEAL: R134 banked 408's idoneal membership with a null model.
  Idoneal numbers are exactly the discriminants whose class group
  is ELEMENTARY 2-TORSION (one class per genus) — the
  everything-is-2-elementary property again, and CM elliptic
  curves by those orders are the classical carriers. Register the
  stitch (idoneal ↔ 2-elementary class group ↔ CM), price before
  reading anything into it.

## 5. The crypto routing (the parts-map placement)

Route to the NP/succinct-proofs part (the routing law, R167):
- A PRIME-ORDER elliptic-curve group — the discrete-log workhorse —
  is, in model terms, **a crystal with no layers: a single shell,
  no 2-power ladder, no fold, no internal time.** Crypto chooses
  prime order deliberately (kill every subgroup); the security
  asset is exactly the ABSENCE of the crystal's structure.
- The two succinct-proof families split on this: FRI/STARKs live
  ON the crystal (the tower is the protocol); pairing/KZG SNARKs
  live on fold-less curve groups. And deployed practice already
  couples them: SNARK curves (e.g. BLS-family) are selected so the
  SCALAR field has high 2-adicity — 2^32 | p−1 — precisely to run
  radix-2 FFTs inside. **Deployed elliptic curves carry a crystal
  embedded in their scalar field; the two families are one
  system's two parts, not rivals.** (Ties to the NP/succinct-
  proofs note's commitments thread.)

## 6. Fresh-eyes list (orchestrator's own wants, ranked)

1. THE THRESHOLD CURVE (#139) — still the frontier measurable:
   count/E[count] as p → threshold at larger n. Everything
   interpretive would be re-priced by its shape. (Standing.)
2. THE WINDOW-CUT + MULTIPLICATIVE TOMOGRAPHY — already running
   (tomographer; R177). The first genuinely new prize-side basis
   change in many rounds.
3. THE PERIODIZATION QUESTION (new, from §2): is there ANY natural
   period in the model — anything that identifies layer k with
   layer k+c? Expected answer NO at finite v (the arrow
   terminates), and the no is itself the verdict "genus-1
   absent-with-reason." A cheap adjudication with a clean
   falsifiable edge (if some banked structure secretly periodizes,
   that would be big news).
4. THE VOLCANO RHYME (§3): one focused scan round on 2-isogeny
   volcanoes (Kohel's thesis vocabulary) to price the
   shell-ladder resemblance properly — rhyme or theorem-grade
   pullback under Tate degeneration?
5. SPORADICS AS POINT COUNTS (frontier, register only): Jacobi
   sums are point counts of diagonal curves and products of Gauss
   sums; sporadic vanishing sums are multiplicative coincidences.
   Is there a variety whose 𝔽_p point count detects a sporadic?
   Register the question; do not run (route-shaped; counting law).

## For R178 (after R177)

(a) BANK the placement frame (§1–§2): the three-groups
classification; Tate curve = 𝔾_m/q^ℤ (name-collision fence vs
R44's Tate's thesis); elliptic curve = the crystal with periodic
time; genus = loop count with R156's cycle-rank-0 + R137's tree as
the anchors; absent-with-reason at finite v (terminating arrow),
solenoid home at v = ∞ (R43 cite; scope stamps); the crystal = the
cusp of the elliptic moduli, with R46's theta/modular round
re-read as boundary-expansion mathematics (adjudicate the
"modular forms see the crystal because it is the cusp" line).
(b) BANK the fold's elliptic costume (§3): 2-isogeny as the
squaring map's genus-1 sibling; AGM digit-doubling stitched to
R129/R161/R165 with the rate fence; descent's elliptic pedigree as
naming only; the VOLCANO resemblance named-not-identified with an
explicit price. (c) ADJUDICATE the critical-line grading (§4):
Gauss = genus-0 RH, Hasse = genus-1 RH, both proved, the wall
elsewhere — counting law explicit; Sato–Tate frontier-flagged;
the idoneal↔2-elementary-class-group↔CM stitch registered and
priced against R134's null model. (d) BANK the crypto routing
(§5) onto the NP/succinct-proofs part: prime-order groups =
layerless crystals; the two proof families; the
high-2-adicity-scalar-field embedding as the coupling fact.
(e) RUN the periodization check (§6.3): search the banked
structure for any layer-periodic identification; expected NO at
finite v; either answer banks. (f) Fences: verdict lines
(crystal-native / absent-with-reason / frontier) on every item;
no route claims; nothing feeds BIT-GAIN; the walls cited; scan
round for volcano vocabulary may be requested but Kohel-level
names stay own-knowledge-fenced until scanned.
