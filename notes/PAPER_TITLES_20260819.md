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
