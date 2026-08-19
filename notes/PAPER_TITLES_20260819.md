# Paper titles — candidates, rationale, and the generic→instantiate structure
**2026-08-19.** Working note for the write-up. Seed from the user: *"information/coding capacity
of/over smooth domains; generic first, then instantiate for RS and the prize parameters."*
Existing entry point: `cover_note.md` ("Smooth-domain list decoding"). Nothing here is a claim;
titles must not overclaim resolution — the prize is not proved.

---

## 1. The naming decision inside the seed

**"Capacity" is the right noun — with one care.** The Grand Challenges literally ask for a
capacity: *the largest `δ^*` such that the error stays under `ε^*`*. Naming that quantity is a
real definitional contribution — but [ABF26] already uses "capacity" for `δ_min(𝒞)` itself, so
the paper must coin a *distinguished* term and define it against theirs. Candidates for the
quantity: **proximity capacity** (best: names the field's own noun, echoes "up to capacity"),
*agreement capacity* (broader: covers list/CA/MCA in one word), *challenge capacity* (too tied
to the prize).

**Avoid "information capacity."** It collides head-on with Shannon channel capacity and aims the
paper at the wrong audience; nothing in the corpus computes a mutual information.

**"of" vs "over."** *Capacity **of** smooth domains* carries the paper's actual thesis: the
answer is owned by the domain's torsion arithmetic (the tree, the carry, the ternary law), and
the code enters only through its rate. *Agreement/codes **over** smooth domains* is correct for
the objects that live on the domain. Use both, consistently: the capacity is *of* the domain,
the codes are *over* it.

**"Smooth domain" is the right anchor.** It is [ABF26]'s own vocabulary (and the prize regime's),
so it signals lineage and is searchable. "Dyadic"/"two-power"/"FFT-native" are honest
alternatives but weaker search anchors.

## 2. Shortlist

| # | title | rationale / risk |
|---|---|---|
| **1** | **The Proximity Capacity of Smooth Domains** | ⭐ recommended. Short; coins the challenge quantity; "of" carries the thesis; names an *object of study* (no overclaim — cf. "The Complexity of Theorem-Proving Procedures"). |
| 2 | **Proximity over Smooth Domains** | Quietest; direct lineage to "Proximity Gaps for Reed–Solomon Codes" [BCIKS20]. Needs the subtitle to say what is new. |
| 3 | **Agreement over Smooth Domains** | One word covers list/pg/CA/MCA — the paper's actual span. Slightly bland alone. |
| 4 | **Correlated Agreement over Smooth Domains: Exact Counts and Capacity Ladders** | Most literature-conventional; maximally searchable; least memorable. |
| 5 | **The Rung Ladder: Proximity Capacities of Codes over Smooth Domains** | Names the central device (the closed-form ladder). "Rung" is corpus-internal jargon until §2 defines it. |
| 6 | **Proximity is Quantized** (+ subtitle) | Thesis-as-title ([ABF26] Remark 4.2 elevated: capacities are grid integers). Memorable; reads physics-y; use only with a sober subtitle. |
| 7 | **The Dyadic Structure of Proximity** | Tree-forward; honest; weaker anchor than "smooth". |
| 8 | **From Torsion to Thresholds: The Capacity of Agreement over Smooth Domains** | Arc-shaped; a mouthful. |
| 9 | **Information Crystals** (+ subtitle) | Only if the general theory is meant to headline; hides the coding-theory payload from its audience. Better: the *name of Part I*, or a companion paper. |
| 10 | **Counting Bad Challenges over Smooth Domains** | The most concrete-honest; undersells the general layer. |

**Recommended full form.**

> **The Proximity Capacity of Smooth Domains**
> *Capacity ladders and exact challenge counts for correlated agreement and list decoding, with
> the Reed–Solomon instance of the Proximity Prize*

Running title: *Proximity capacity of smooth domains*. Mentioning the Prize in the subtitle
(not the title) is both honest and good for visibility — [ABF26]/[KKH26] both do.

**Titles to avoid.** Anything implying resolution ("The Answer to…", "Determining `δ^*`…",
"Solving…") — the safety side is open; any "information capacity" variant; naked coinages
without a search anchor ("The Carry and the Crystal").

## 3. The generic→instantiate structure (matches the seed)

```
Part I    THE CAPACITY (any linear code; no domain structure)
  §1  proximity capacity δ*_x(C, ε*) for x ∈ {pg, ca, mca, list}: definitions vs
      [ABF26] §1/§4; grid semantics (Remark 4.2) — capacities are integers.
  §2  the window matrix and its rank filtration; strata born by rung;
      pg/ca/mca as three questions about two strata; THE PIGEONHOLE COLLAPSE
      eps_pg = eps_ca when C(n,s) < |F|   [machine-checked: terminal-lean/Filtration]

Part II   SMOOTH DOMAINS (the generic theory the title names)
  §3  the tree; cell-closure = rung; availability (v2(s0) = v2(a) at rate 1/2):
      the tree supports MCA at 2-power rungs only, the list at none
  §4  the address map: one map, three functionals (list = max fibre, MCA = image,
      family = total); equivariance quantization (grain n/gcd(j+1, n))
  §5  two-power closed forms: vanishing-sum classification; the ternary law
      #bad gamma = (3^{n/2^{h+1}} +- 1)/2; the kissing collapse D = (4/3)^{n/4};
      the peeling recursion (sporadics = the rung below, core-modified words)
  §6  the crystal layer (char 0): radical law, enumerators, exotic dichotomy
      -- or defer to a companion "Information Crystals" paper if Part II is long

Part III  INSTANTIATION (RS, the prize parameters)
  §7  RS[F_p, mu_256, 128], eps* = 2^{-128}: the ladder crosses between rungs 1
      and 2 => candidate delta*_mca = 126/256; margins (antipodal 26.6 bits exact;
      max monomial pencil 2.2-2.85 measured); the p-window 2^252.2 < p < 2^329.9
  §8  what is proved vs open, stated as the T1-T5 ledger; the Lean artifact
  §9  attack side (O1/O2), FRI/STARK consequences (t = 131 vs 308: 2.35x proofs)
```

The instantiation must keep the corpus discipline: prize parameters plugged in **at the end**
(INSIGHT 23), fences per section, and the closing sentence.

## Fences

This is a planning note: no result is claimed, and any title carrying "capacity" obliges the
paper to *define* the quantity and to state explicitly that the safety side (hence the capacity's
exact value at the prize) is open — the paper determines the capacity **of the tree/monomial
stratum** in closed form and bounds the rest empirically. Title #1 names an object, not a
theorem. **The prize is not proved.**

---

## 4. Revision (same day, after discussion): the head noun

**Decision inherited**: *"capacity of smooth domains" stays.* Question: is "proximity" generally
understood? **No — it is SNARK-era coinage** (proximity testing [RVW13; BBHR18], proximity gaps
[BCIKS20], IOPP), standard only inside that literature since ~2017. Classical information and
coding theory say *distance to the code*, *decoding radius*, *agreement*. And "information
proximity" / "code proximity" are not terms of art — the first is unattested, the second an
awkward compound. So the head noun should come from the conventional stack, in the agreed
precedence (IT > coding > mathematics > physics > CS):

| # | title | register |
|---|---|---|
| **1** | **The Capacity of Smooth Domains** | ⭐ the user's fixed phrase, unmodified — boldest and cleanest. Justified by the thesis (one ladder, several readings: list/pg/ca/mca are functionals of one object), disambiguated by the subtitle. |
| 2 | **The Decoding Capacity of Smooth Domains** | one conservative word more; "combinatorial list decoding" makes *decoding* correct without algorithms. |
| 3 | **The Agreement Capacity of Smooth Domains** | most accurate-general: both challenges are agreement censuses (the filtration theorem); plain English in every field; slight novelty cost. |
| 4 | **The List-Decoding Capacity of Smooth Domains** | maximally conventional (Elias–Wozencraft lineage), but hides the MCA half. |

> **Recommended full form (revised).**
> **The Capacity of Smooth Domains**
> *List decoding and correlated agreement at fixed reliability, with the Reed–Solomon instance
> of the Proximity Prize*
>
> "Proximity" survives only inside the Prize's proper name, where it belongs.

## 5. The conventional-terminology dictionary (IT > coding > math > physics > CS)

The paper adopts one register per layer; corpus-internal coinages are translated at first use.

| corpus / niche term | conventional term (register) |
|---|---|
| `ε^*`, the allowance `ε^*\|F\|` | **reliability target**; reliability budget (IT) |
| margins "in bits" | **error exponents** (IT) |
| the two-sidedness attack/safety | the **existential and universal halves** of a coding theorem — an achievability–converse pair, whose labels swap with the point of view (adversary's vs code's) (IT) |
| `δ`-close, `(S,δ)`-close | distance to the code `≤ δ`; **agreement `≥ (1-δ)n`** (coding) |
| rung `a = s_0 - k` | **syndrome length** of the agreement window (coding; the window matrix's rows *are* syndromes) |
| crystal count / enumerator | **weight enumerator** of the antipodal (self-inverse) family over the quotient domain (coding) |
| proximity gap | **distance preservation under random linear combinations** ([BCIKS20]'s own abstract phrasing) (coding) |
| horizon (rung 0) | the **interpolation radius** (`s_0 = k`: every window is syndrome-free, MDS) (coding) |
| the tree, cells | the **2-adic filtration** of `μ_{2^k}`; the subgroup/FFT tower (math; CS in Part III) |
| gauge (ternary coordinates) | **choice of section** / coset representatives; the obstruction cocycle is the **carry** (math) |
| torsion, kissing number, lattice `𝔭` | already conventional (math — number theory / sphere packing) |
| crystal, defect (physics register) | kept as *defined analogies*, flagged at first use; "defect" = nonzero syndrome coordinate (physics → coding) |
| FRI round/fold, Merkle, batching | only in Part III (CS), each mapped to its Part I/II object (round = line; fold = quotient by the bottom cell; batching = the line family) |

Rule of thumb: **quantities get IT names, objects get coding names, structures get math names,
analogies get physics names and a definition, protocols get CS names and stay in Part III.**
"Correlated agreement" itself is kept: it is the literature's term for the object, and the paper
must be findable by it.

## 6. What "the full safety side" is, precisely

Each grand challenge is **two-sided** ([ABF26]; `LANDING.md` §1.1). At the prize instance:

* **Existential half (attack)** — at `δ = 127/256` the error *exceeds* `ε^*`: T1 proved
  (machine-checked via O1); T2 paper-grade (needs O2's averaging).
* **Universal half (safety)** — at `δ = 126/256` the error is `≤ ε^*` **for every instance**:
  * **T3**: every word `f ∈ F^n` — not only monomials — has list size `≤ ε^*|F|`;
  * **T4**: every line `(f_1, f_2)` — not only monomial pencils; general lines reduce at rung 2
    to the Wronskian locus (R361-D) but with arbitrary words behind them;
  * **T5**: every constant interleaving `m`.

"**Full**" = those universal quantifiers. What the corpus has: the **tree/monomial stratum in
closed form** (the ladder; antipodal margin `26.6` bits exact conditional on O1-at-`p`) and the
max over monomial pencils `≈` the crystal (measured at six orders, `2.2`–`2.85` bits — **not a
bound**). What the full half still needs, named exactly:

1. **all-words** (T3's quantifier): the fold recursion + Lemma M / (H)=287-B route — the
   campaign's oldest open kernel;
2. **all-lines** (T4's quantifier): the sporadic species — non-cell-closed sets; by the peeling
   recursion these are the same problem one rung below under core-modified words (T4-b: the
   middle-family count at `n = 256`), *named but unbounded*;
3. **char-`p` cleanliness**: every closed form is char-`0`; a dirty prime could enlarge the
   counts (O1 at char `p`; the certified-computation gate 301-A);
4. **T5** for every constant `m` (GGR11 provably insufficient).

In one sentence: *the full safety side is the universal half of both coding theorems at
`126/256`, and its open kernel is three quantifiers (words, lines, `m`) plus one prime.*

## Fences (revision)

§4's recommendation upgrades boldness at the cost of breadth ("The Capacity of Smooth Domains"
claims the definite article; the one-ladder thesis licenses it, the subtitle must earn it). §5's
dictionary is a writing convention, not a claim that the translated statements are known under
those names. §6 restates the ledger; nothing moved. **The prize is not proved.**

---

## 7. Decisions locked (same day, later) + two renamings + the T1/T2 question

**Locked**: title = **"Decoding Capacity of Smooth Domains"**. **"Proximity gap" is kept** as-is
(the searchable term of art; strike its row from §5's dictionary — the paper uses the
literature's term and defines it).

### "Crystal" → split by register (and the coinage saved for the follow-up)

The corpus uses one word for three objects. In the main paper each gets its conventional name;
the coinage is reserved for the follow-up paper, where it *is* the contribution:

| corpus "crystal" | main-paper term | register |
|---|---|---|
| the family `\{T : T = -T\}` | **antipodal family** (antipodally symmetric sets) | coding/combinatorics |
| its count/generating function `\binom{n/2}{m/2}`, `𝒦_n(x)` | **antipodal (weight) enumerator** | coding |
| the lattice `ι(𝔭) ⊂ ℝ^{128}`, theta, kissing | **ideal lattice** (cyclotomic ideal lattice — fully standard) | math |
| the general package `𝒳 = (G, Φ, ι, 𝔭, B)` | follow-up paper only: **Information Crystals** | its own coinage |

**Warning that decides it**: bare "crystal" collides in mathematics with **Kashiwara crystal
bases** and **crystalline cohomology** — a large established field. The compound "information
crystal" disambiguates and the physics analogy (diffraction = theta, defects, bands,
criticality) is the follow-up's actual content, so the compound survives *there*, with a
first-page disambiguation note; bare "crystal" appears in neither paper.

### "Pencil" → "line" (the literature's own word), three-way

| corpus term | paper term | note |
|---|---|---|
| pencil `\{f_1 + γf_2\}` (parametrized) | **line** | [ABF26]'s own `ℱ_{\rm lines}` — no coinage needed |
| monomial pencil `(x^{d_1}, x^{d_2})` | **binomial line** | the words on it are binomials `x^{d_1} + γx^{d_2}` — precise and conventional morphemes |
| the projective object (charts, `γ = ∞`) | **pencil** | *kept only here*, where it is the standard mathematical term for the projectivization |

### "If we close T1, T2 — are we all good?"

**No — and precisely this much yes.** Both challenges are two-sided (`LANDING.md` §1.1). T1 and
T2 are the **existential half** only:

* **What closing them buys, unconditionally**: attacks at `127/256`, which by grid antitonicity
  (`exceeds_listSizeAt_of_le`, `exceeds_mcaBadCount_of_le` — proved) cover every larger radius:
  > `\;δ^*_{\rm list} ≤ 126/256\;` and `\;δ^*_{\rm mca} ≤ 126/256\;` — **the capacity pinned from
  > above, both readings, unconditionally.**
  With the tree-stratum closed forms below, that is a complete, honest, publishable paper: the
  decoding capacity determined from above, and from below exactly on the structured stratum.
* **Status**: T1 is already **proved and machine-checked** (`t1`, via O1). "Closing T2" = one
  remaining leaf, **O2** (the Claim B.1 averaging over the off-domain point, `≈ 116` bits of
  room — paper-grade argument, formalization pending). So the existential half is one averaging
  argument from done.
* **What it does not buy**: the prize. Resolution requires the **universal half** at `126/256` —
  T3 (every word), T4 (every line), T5 (every constant `m`) — whose open kernel is §6's three
  quantifiers plus one prime; and the absolute (non-per-instance) statement additionally needs
  `PrizeFieldInhabited` (exhibit one admissible 255-bit prime with a kernel-checkable primality
  certificate — engineering, not mathematics).

One sentence: **T1 + T2 finish the "at most" theorem; the prize is the "exactly" theorem, and
its missing half is entirely the universal one.**

## Fences (§7)

The renamings are writing conventions; no statement changes. The "capacity pinned from above"
claim is conditional on O2 exactly as stated (T1's half is unconditional and machine-checked).
**The prize is not proved.**
