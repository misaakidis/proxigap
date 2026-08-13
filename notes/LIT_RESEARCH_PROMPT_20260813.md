# LITERATURE RESEARCH PROMPT — 2026-08-13

**What this file is.** A self-contained brief to hand to a literature-research agent or session.
It carries all the context that agent needs; it does **not** assume it has read this repo. Six
ranked items; items 1 and 2 are worth more than 3–6 combined. Copy from the `---` line down.

**Why now.** Our proof of the open half is blocked by a *computed* two-mechanism no-go
(`notes/TRANSVERSALITY_attack_20260813.md` §2): the only two mechanisms we have — Fourier/BGK and
height/resultant — each provably cannot reach the open region. The AG identification
(`notes/AG_KNOTS_GRIDS_ULTRAMETRIC_20260813.md` §1) says the literature contains a **third**
(Stepanov), with unconditional instances at our smallest case. Item 1 is the fetch that decides
whether that third mechanism is real at the strength we remember it. Item 2 is the novelty check
we owe ourselves before writing anything up.

---

## THE BRIEF

You are doing **literature research only**: find, read, and report exact statements. Do not attempt
to prove anything new, and do not extend or "improve" a source's theorem — we need its hypotheses
and constants as printed. Where the true statement is weaker than what this brief says we remember,
**say so plainly**; a correction is a more valuable result than a confirmation.

### Background you need (and nothing more)

Fix a prime `p`, and let `H = μ_n ⊂ 𝔽_p^×` be the multiplicative subgroup of order `n`, where `n`
is a power of two and `n = p^{ε}` with `ε ≈ 0.078` (concretely: `n = 2^{20}`, `p < 2^{256}`). Write
`ω` for a generator, so `H = {1, ω, …, ω^{n−1}}`.

For a subset `A ⊆ H` of size `j` and an integer `h ≥ 1`, define the **moment map**

> `Φ_h(A) = ( Σ_{a∈A} a , Σ_{a∈A} a² , … , Σ_{a∈A} a^h ) ∈ 𝔽_p^h.`

Equivalently (Newton's identities), `Φ_h(A) = 0` says the polynomial `P_A(x) = ∏_{a∈A}(x − a)` has
its top `h` non-leading coefficients all zero — i.e. `P_A(x) = x^j + (terms of degree ≤ j−h−1)`.
Geometrically: `A` is a set of `n`-torsion points of `𝔾_m` lying on the codimension-`h` subvariety
`V^{gap} ⊂ 𝔾_m^j` cut out by those `h` vanishing coefficients (`Sym^j`-invariantly).

**The question we care about** is a *large-deviation* count: for `h` in the range where the annealed
prediction `C(n,j)/p^h` is far below 1, is the true number of solutions still governed by the
obvious structured families, or can there be an excess? The obvious structured family (call it the
**crystal**) is: `A` a union of cosets of a subgroup `μ_M ≤ μ_n`, which forces `Φ_h(A) = 0` for all
`h < M` identically, over any field. Our Theorem A proves that in characteristic 0 these are the
*only* solutions. In characteristic `p` we cannot rule out extra ("accidental") solutions in the
open range, and that is the whole open problem.

Two mechanisms are known to us and both provably fail in that range:
- **Fourier/BGK**: exact identity `#solutions = C(n,j)/p^h + p^{−h}Σ_{t≠0}S_j(t)`; the error term
  has an *additive floor* of size `exp(n^{1−o(1)})` against a budget of `exp(88)`. Measured to be
  nearly tight, so the floor is real, not an artefact of the triangle inequality.
- **Height/resultant**: `p^h | Res(P_A, x^n − 1)` with `|Res| ≤ s^{n/2}` over ℤ; bites only when
  `h·log₂p > (n/2)log₂ s`, and the inequality is *scale-invariant* under the natural 2-adic folding,
  so descent does not move it.

A third mechanism would need to be: (a) pointwise / unconditional, (b) effective in the
small-subgroup regime `|H| = p^{ε}` with small `ε`, (c) free of an additive error floor, and (d)
free of an archimedean budget. **Stepanov's method** (auxiliary polynomial with prescribed
high-order vanishing, exploiting `x^{|H|} = 1`) has all four properties. That is why items 1 is
first.

---

## ITEM 1 (highest value) — the Stepanov / small-subgroup / unlikely-intersections family

**Goal.** Exact statements, with hypotheses and explicit ranges of validity, for what is provable
*pointwise and unconditionally* about a small multiplicative subgroup `H ≤ 𝔽_p^×` meeting additive
or polynomial structure. We need to know precisely how far the method reaches today, and in which
parameters it degrades.

Specific targets (names from memory — **verify or correct each**):

1. **Vyugin–Shkredov**, on the number of solutions of *linear equations with variables in a
   multiplicative subgroup*, e.g. `x + y = 1` or `ax + by = c` with `x, y ∈ H`. Get: the exact
   theorem, the range of `|H|` versus `p` for which it is nontrivial, and the savings exponent.
   *This is literally our `h = 1` case*, so its exact form is the single most useful item in this
   brief.
2. **Shkredov (and the Shkredov school) on the additive energy of multiplicative subgroups**:
   `E_+(H) = #{(a,b,c,d) ∈ H⁴ : a + b = c + d}`. We remember a small-subgroup bound of shape
   `E_+(H) ≲ |H|^{5/2}` (versus the trivial `|H|³` and the annealed `≈ 2|H|² + |H|⁴/p`). Confirm
   the exponent, the precise regime (`|H| ≤ p^{θ}` for which `θ`?), and whether the proof is
   Stepanov, incidence-geometric (Rudnev-type), or something else.
3. **Corvaja–Zannier** and **Mei-Chu Chang**: bounds on the number of points of `H × H` (or of a
   subgroup coset) **on a curve** over `𝔽_p` or over a number field. We want both the finite-field
   statements and their hypotheses (irreducibility, non-torsion-coset conditions).
4. **Heath-Brown–Konyagin**, **Bourgain–Glibichuk–Konyagin (BGK)**, **Bourgain–Mordell**: the
   canonical small-subgroup sum/energy estimates. We need them for calibration — what is
   *Fourier-flavoured* (so subject to our floor) versus what is *Stepanov-flavoured* (so not).
   Please tag each result with which mechanism proves it. **This tagging is a deliverable in its
   own right.**
5. **Extensions past curves.** The decisive question for us: does *anything* in this literature
   handle a **higher-codimension** condition — points of `H^j` (or `Sym^j H`) on a subvariety of
   `𝔾_m^j` of codimension `h > 1` — with a pointwise, unconditional bound? Or does every known
   Stepanov-type argument stop at curves / single equations? A clean negative answer ("nobody has
   gone past codimension 1 unconditionally in the small-subgroup regime") is a **fully acceptable
   and valuable** outcome; report it as such, with the evidence you looked at.
6. **Unlikely intersections over finite fields.** Search for finite-field or
   positive-characteristic analogues of **Zilber–Pink** / **Manin–Mumford** for `𝔾_m^j` — i.e.
   statements of the form "the only excess intersections of a subvariety with a subgroup are those
   explained by subtori contained in it." Note that in char 0 our Theorem A *is* Laurent's theorem
   for our variety, computed exactly; we want to know what the char-`p`, small-subgroup analogue
   looks like in the literature, including whether it is only conjectural there.
7. **Davenport constant / zero-sum literature** (Olson; Savchev–Chen; Geroldinger–Halter-Koch):
   our solutions are **minimal zero-sum sequences over a cyclic group** in disguise. We want the
   known structure theorems for long minimal zero-sum sequences and, if it exists, anything
   bounding the *number* of minimal zero-sum subsets through a fixed element.

**Deliverable for item 1.** For each result you locate: full citation; the statement transcribed
with its hypotheses; the mechanism that proves it (Stepanov / Fourier / incidence / other); the
parameter regime where it is nontrivial; and one sentence on whether it survives being pushed to
`|H| = p^{0.078}` and to codimension `h > 1`. Flag anything you could not confirm rather than
paraphrasing from memory.

---

## ITEM 2 (second highest) — the novelty check

We hold two results we believe are new, and we must not publish a rediscovery. Both concern
Reed–Solomon **proximity gaps** / mutual correlated agreement over a *smooth* evaluation domain
(the domain is a multiplicative subgroup of 2-power order), and both are **unconditional** and sit
**below** the list-decoding-capacity radius:

- **(a) A ceiling result.** An explicit family of received words giving a mutual-correlated-
  agreement failure probability *above* the target `2^{−128}` at radii strictly below the capacity
  radius `r_E = H_q^{−1}(1−ρ)` — hence refuting, for smooth domains, the folklore expectation that
  the answer is `r_E − Θ̃(1/n)` at rates `1/4, 1/8, 1/16`.
- **(b) Unconditional sub-capacity attacks** with concrete numbers: a construction at every
  admissible field, with relative shortfall `η ≈ 1.2–1.4%` below capacity and list sizes
  `2^{23}–2^{61}`.

**What to check, in order:**
1. **Crites–Stewart, ePrint 2025/2046** (`refs/cs25_eprint_2025-2046.pdf` if you have the repo).
   Read the **quantifiers of its conjectures** carefully — for which domains, which rates, which
   radii are they stated, and are they stated as conjectures for *all* RS codes or only generic /
   random / large-field ones? Is any statement of the form of (a) present, even as a remark?
2. **KKH, ePrint 2026/782** (`refs/kkh_eprint_2026-782.pdf`): read its **stated corollaries** and
   check whether anything of the form of (a) or (b) is claimed or implied.
3. **Ben-Sasson–Carmon–Haböck–Kopparty–Saraf, ePrint 2025/2055** (BCH⁺25), especially **§6** —
   KKH attributes a "Lemma 3" to BCI⁺20 but we verified that no statement of that shape exists in
   BCI⁺20 ePrint 2020/654 (all 61 pages read); KKH's own proof pointer is BCH⁺25 §6. **Confirm
   what is actually in BCH⁺25 §6** and whether it supports the attributed statement.
4. **BCI⁺20 in its J. ACM 70(5) 2023 form** (the ePrint is 2020/654): does the *journal* version
   contain a "Lemma 3" of the attributed shape that the ePrint lacks? This is a long-standing open
   item for us — a definitive yes/no closes it.
5. Broader sweep: any paper 2020–2026 exhibiting **explicit counterexamples or lower bounds** for
   proximity gaps / correlated agreement of RS codes below capacity, particularly over smooth or
   multiplicative-subgroup domains. Search terms to try: "proximity gap", "correlated agreement",
   "mutual correlated agreement", "list decoding capacity Reed-Solomon lower bound", "FRI soundness
   counterexample", "smooth domain Reed-Solomon".

**Deliverable for item 2.** A verdict per sub-item: *stated / implied / absent*, with page and
statement number where present, and a short quotation. If (a) or (b) turns out to be known, say so
immediately and prominently — that outcome changes what we do next far more than a confirmation of
novelty does.

---

## ITEM 3 — integer circulant determinants and small Mahler measure

We need the arithmetic of `Res(P, x^n − 1) = ∏_{ζ^n = 1} P(ζ)` for `P` with small integer
coefficients — specifically, its **factorization statistics**: how often, and with what
multiplicity, does a large prime divide it?

- **Dedekind's group determinant** and the classical circulant-determinant identity.
- **Morris Newman, "On a problem suggested by Olga Taussky-Todd"** and his papers **"On
  circulants"** / on the possible values of integer circulant determinants.
- **Norbert Kaiblinger**, on which integers occur as circulant determinants of given order.
- **Lehmer's problem / small Mahler measure**: we need the *lower tail* — how small can
  `∏|P(ζ)|` be for `P ∈ ℤ[x]` of bounded height and degree, and what is known unconditionally
  (Dobrowolski's bound, Smyth's non-reciprocal theorem, and any results specific to `x^n − 1`).

**What we want to extract:** any statement bounding the number of `n` (or of coefficient vectors)
for which a fixed large prime `p` divides the circulant determinant to high multiplicity `h`. That
is exactly our "bad field" count, in a different vocabulary.

---

## ITEM 4 — the equidistribution / point-counting side

Calibration for the flank where the count is large. Lower priority but cheap:

- **Li–Wan's distinct-coordinate sieve** (and Zhu–Wan applications): exact tools for counting
  solutions with distinct coordinates in a subgroup — our sets are subsets, so distinctness is
  built in.
- **Finite-field analogues of the Vinogradov mean value theorem**; **Bourgain–Demeter decoupling**
  and **Wooley's efficient congruencing** — we want to know whether any of these have been
  transported to a *small multiplicative subgroup* of `𝔽_p` (as opposed to intervals or the whole
  field), and with what loss.
- **Deep holes and weight distributions of Reed–Solomon codes** over subgroup domains.

---

## ITEM 5 — the pattern-theorem import

We want to know whether a Kesten-style argument is importable. Our solution set is a **monoid under
disjoint union** (the union of two disjoint solutions is a solution), and there is an
always-insertable local pattern (antipodal pairs `{a, −a}`). The target statement is: *solutions
containing no proper sub-solution ("minimal" solutions) have a strictly smaller exponential growth
rate than all solutions.*

- **Kesten's pattern theorem** for self-avoiding walks: the exact statement and its hypotheses.
- **Sumners–Whittington** (and Pippenger) on the Frisch–Wasserman–Delbrück conjecture: knotting
  probability `→ 1` exponentially; "knot entropy" as a growth-rate deficit.
- Are there **abstract / axiomatized** versions of the pattern theorem — stated for a general
  supermultiplicative combinatorial monoid with an insertable pattern, rather than for SAWs
  specifically? That is what we would need to apply it without redoing the geometry.

---

## ITEM 6 — completeness / lowest priority

- **Reed–Muller minimum distance** and the structure of low-weight codewords; more specifically,
  what is known about **binary vectors lying in a Reed–Solomon (or dual-RS/BCH-like) code** over
  `𝔽_p` — we have a measured conjecture that the minimum weight of a binary codeword in our gap
  code `𝒟_h` is `M` (the crystal parameter) rather than the trivial `h + 1`.
- **Croot–Lev–Pach / slice rank**: we have priced this out for our parameters, but if there is a
  version over ℤ or with a multiplicative-subgroup ground set, we want the reference.

---

## Rules of engagement

1. **Exact statements or nothing.** Transcribe hypotheses. If you cannot access a paper, say which
   one and what you tried; do not reconstruct its theorem from a citation elsewhere without
   labelling it as second-hand.
2. **Correct us.** Every name and exponent in item 1 is from memory. If Vyugin–Shkredov is not the
   right attribution, or the energy exponent is not `5/2`, or the regime is narrower than we think,
   that is the finding. Report it first, not in a footnote.
3. **Tag the mechanism.** For every quantitative result, say whether its proof is Stepanov-type,
   Fourier/character-sum-type, incidence-geometric, or algebraic-geometric. This is the axis we are
   actually shopping along.
4. **Negative results count.** "No unconditional small-subgroup result exists past codimension 1"
   is a deliverable, not a failure — provided you say what you searched.
5. **Format.** One markdown file, one section per item, each result as: citation → statement →
   hypotheses → mechanism → regime → relevance-to-us in one sentence. End with a
   **five-line executive summary**: what changes for us, ranked.
