> **UNGATED DRAFT — DO NOT CITE.** Preserved 2026-09-20 from the session scratchpad because the committed note cites a "§230" that was never inserted (orthocentre note §252 item 8, §253). Status per `LANE_R_REVIEW.md` R16: §228/§229 are the PRE-FIX drafts the reviewer blocked (R6, R7); §230 and §232 were never gated. Several statements here are refuted (anything resting on (Inv), the sheet-parity descent, "165 cases"). Nothing in this file is banked.

## 230. The last residue of layer two in closed form: three incidences are a twelve-term vanishing sum, so O026 §170(C) is a finite matching problem with no conductor — and the whole characteristic-zero safety half now rests on one lemma `[P]` / `[X]` / `[C]` / `[D]`

*From the geometry lane (`notes/lanes/LANE_G_GEOMETRY.md` G17–G18), integrated, with two self-corrections recorded. Parametric; no prize constant appears. `M_{S''}` is the record-ratio Möbius map of O026 §170, `n₂ = 2n'`, `s` the pair-part size.*

**1. `e^* ≥ 4` closes, and two roads are `[X]` closed with it.** With the direction lemma (§229.2), `𝔉_j(L) ≤ K_{\mathrm{dir}}\binom{n₂−1}{2j−1}` for every line with `e₂ ≥ 4`. Two corrections the lane made to its own programme:
 (a) `[X]` **Gluing is dead.** Distinct pair-free twist flats meet **only in `0`** (pair-freeness forces the common part empty), so no two forced twists share a certificate and G5 has nothing to glue — retracting the lane's own G12.2(b), G14.3(2), G15.7(ii).
 (b) `[X]` **The direction count could never have done the `e^* = 2` half.** At `e₂ = 2` there is exactly **one** direction, and it exists only if the line is globally rank one: *"one direction" and "carrier × envelope" are the same statement.* What lifted that half was §229.1's re-derivation of the hubs, not any direction count.
 One gain that needs no hubs: a **coarse comb line has `e₂ ≤ 4`**, with `e₂ = 2` exactly when the carrier sits in one half-window — so wrapping carriers already lose `2j/n₂` per direction, and the irreducible case is the half-window carrier, **where the window condition bites hardest**. That convergence is where the `e^* = 2` mechanism should be looked for.

**2. `[P]` `⟨any⟩` O026 §170(C) in closed form — a geometric saving of `Θ(n'^2)`.** Three structural facts:
 (a) **`M_{S''}` is always a Möbius *involution*** (trace zero). So two incidences *determine* it and a third is **one condition**, not a determination.
 (b) Each incidence `M(x) = y` is the **line** `xy\,a_0 − (x+y)a_1 + a_2 = 0` of the record plane. Hence §170(C)'s loci are the `≥3`-fold points of an arrangement of at most `2n'^2` lines: **`O(n'^4)`, not `n'^3n₂^3`** — *the saving is purely that a point of `ℙ^2` is cut by two lines.*
 (c) Dually those lines are the **secants of the Veronese conic** through the marked points, so **§170(C) *is* the secant-hyperplane census of §211.3/§215.1 at `m = 2`** — equivalently NS1001 §15(b)'s `(SPLIT)`, or `R^{rel}` (§222.1), at degree two. *The same object has now been met from four directions.*

**3. `[P]` `⟨0⟩` The decisive reduction.** Concurrency of three incidences is `\det[x_iy_i,\ x_i+y_i,\ 1] = 0` — a **twelve-term vanishing sum of `2`-power roots of unity**. Over `ℚ`, by Lam–Leung at `2`, such a sum must cancel in **six antipodal pairs**. Therefore
> **§170(C) is a finite matching problem on twelve monomials — no `n'`, no conductor.**
The dihedral solutions are exactly the degenerate matchings (three checked). This yields the statement the layer-2 census needs:
> **(Inv) `[C]`** — *the only triples in involution are dihedral, up to a bounded `n'`-free list.* Then term (C) `≤ K_{\mathrm{inv}}\binom{n'−2}{s−2}` by the flat census G2.2, since a record point is two linear conditions.

**4. `[D]` The honest limit, and what it hands to whom.** A union bound over all `O(n'^4)` loci never beats `\binom{n'}{s}`: **the geometry is necessary but not sufficient — (Inv) is what closes it, and (Inv) is arithmetic.** And over `𝔽_r` the antipodal theorem fails outright, so **term (C) is genuinely (K) at layer 2**: the arithmetic lane's problem, not the geometry lane's. That is consistent from the other side — §227.4 prices (Step B-2)'s incidence reading as out of reach by a large factor in the exponent, while its layer-1 reading is free.

`[D]` **One lemma, four problems.** With §229's tool and this reduction, the open characteristic-zero statements of the safety half are now *the same finite question*: **(Rank₂-flat) at the first period, the two-hub question, hub multiplicity, and (Inv)** are all matching problems on bounded-length vanishing sums of `2`-power roots of unity in `ℤ/n` — **bounded length, no conductor, no polygon size**. If one lemma about such matchings settles them, the characteristic-zero safety half closes and what remains is (K) — of which term (C) is now an explicit instance. **(Inv), (Rank₂-flat), the two-hub question, (K), (★′) are open; the prize is not proved.**

