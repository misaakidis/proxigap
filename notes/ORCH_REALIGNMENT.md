# REALIGNMENT with [ABF26]: the paper's Theorem 3.15 IS our coset family, the `Θ(1/log n)` and
# `1/log₂|F|` tension DISSOLVES, and the prize is TWO open statements, not one

*My own work, from `2026-680.pdf` read in full where it matters (§2.4, §3, §4.4, §5, §6.3.1, §7).
Script: `experiments/orch_realign_class_curve.py`. This note supersedes the framing of
`ORCH_the_coset_staircase.md` and `ORCH_reading_the_source_box.md` where they differ; both are
cited, neither is deleted.*

---

## 1. The single most important realignment: their Theorem 3.15 is our family

[ABF26] Theorem 3.15, deriving from [KKH26], is stated as the state of the art on the list-decoding
**limitations** side:

> There exists `C = RS[F,L,k]` of rate `ρ` and a word `w` with
> `|Λ(C, δ_min(C) − O_{ρ,c}(1/log n), w)| ≥ n^c`.

Its proof, verbatim in structure: *"set `m := 2^{⌊s/C−log₂ s⌋}`, `n := ms`, choose `F` with
`n | |F|−1` and `L ⊆ F*` the subgroup of size `n`… `r := ⌈k/m⌉` … gives a word whose list has size at
least `C(s,r)` … the radius loss is `(rm − k + 1)/n ≤ 1/s + 1/n`."*

**That is our coset family, in our own domain, with our own arithmetic.** `L = μ_n`, `m` = subgroup
order, `s = n/m` = number of cosets, `r` = how many cosets the word agrees on, `C(s,r)` = the count.

> **The corpus and the paper have been describing the same construction in two vocabularies for the
> whole program.** Ours: `ClassCeiling.card_le_choose_d0`, `Λ = C(B−1, ⌊A/D⌋)` with `D = d₀(q)`,
> `B = n/D`. Theirs: `C(s,r)` with `r = ⌈k/m⌉`. Same family, and the corpus's `j = 520192`,
> `j = 520193` and `j = 522240` are three points of **one curve**.

Verified: the three constructions the corpus records as independent — the index-256 one-condition
family, the `q = 4096` class ceiling, and the Theorem 3.15 shape — are computed here and
**(a) and (b) land on the identical `(j, Λ) = (520192, 2^123.17)`**; (c) is the same family with the
condition dropped, hence one grid-block higher.

## 2. THE TENSION FROM LAST ROUND DISSOLVES — and my prediction is *forced*, not merely consistent

Last round I registered: *the staircase law is `n`-independent, gap `= 1/log₂|F|`*, against Table 1's
`Θ(1/log n)`, and flagged as the honest weak point that I could not say where the two laws cross.

**They never cross. They are the same formula evaluated at two different targets.**

The family's radius loss below capacity is `≈ c/s` (`c` conditions, `s` cosets), and its size is
`≈ 2^{H₂(ρ)·s/d₀(c)}`. So the gap is set entirely by **how big a list you are asking for**:

| target list size | forces | resulting gap below capacity |
|---|---|---|
| **`n^c` (poly in `n`)** — KKH26's target | `s ≳ c·log₂n / H₂(ρ)` | `≈ 1/s = Θ(1/log n)` ✔ Table 1 |
| **`ε*|F| = 2^{128}` (constant in `n`)** — the prize's target | `s ≳ 128/H₂(ρ) = 256` | `≈ 1/256`, **independent of `n`** |

> **`Θ(1/log n)` appears in the literature because KKH ask for a list polynomial in `n`. The prize
> asks for a list of absolute size `2^{128}`, and then the same formula gives a constant gap.** The
> `1/log₂|F| = 1/256` is `H₂(ρ)^{-1}·log₂(ε*|F|)^{-1}` — a field-and-budget quantity that the block
> length never enters.

My registered `n`-independence prediction stands, upgraded: it is not a rival to the paper's shape,
it is the paper's own construction evaluated at the prize's budget. **The weak point I flagged is
closed, and it closed in the prediction's favour.**

## 3. THE CURVE, computed — and the prize is TWO open statements

The class family as one curve in the paper's variables (`q := n−k−j`, `D := d₀(q)`, `B := n/D`,
`A := n−j`):

| `j` | `q` | `D` | `B` | `A/D` | `log₂ Λ_class` | |
|---|---|---|---|---|---|---|
| 520190 | 4098 | 8192 | 128 | 64.500 | 123.17 | under budget |
| **520192** | **4096** | **8192** | **128** | **64.500** | **123.17** | **under budget by 4.83** |
| **520193** | **4095** | **4096** | **256** | **129.000** | **250.67** | **over budget by 122.67** |
| 520199 | 4089 | 4096 | 256 | 129.000 | 250.67 | over budget |

**The smallest radius at which the class family exceeds budget is `j = 520193` — one grid point
above the conjecture, not 2048.** The curve is a step function whose only jump in the whole window
is the 2-adic doubling of `D` at `q = 4096`.

**So I must refine my own correction from earlier today, in both directions.** What I wrote this
morning (*"the window is 2048 grid points"*) and what the note originally said (*"the upper side is
settled at the adjacent grid point"*) are answers to **two different questions**, and the honest
statement separates them:

> - **`Λ_class(520193) = 2^{250.67}` is a CEILING** — an upper bound on the fibre within the class.
>   `ROUTES.md` says so explicitly and I was right to correct the note.
> - **The largest radius with an ATTAINING witness is `j = 522240`** (`GDCeiling.lean`). That is
>   where the 2048 comes from, and it is the right number for *what is proved*.
> - **Therefore the prize is TWO statements, not one:**
>   **(i) UPPER** — is the class ceiling **attained** at `j = 520193`? If yes, `δ* ≤ 520192/2^20`.
>   **(ii) LOWER** — is `Λ_max(520192) ≤ 2^{128}`? If yes, `δ* ≥ 520192/2^20`.
>
> The corpus has been treating (ii) as *"the entire remaining prize."* **It is half of it.** (i) is
> equally open and, at the level of what would have to be constructed rather than excluded, it is
> the more tractable half.

**Why (i) is delicate, precisely.** At `j = 520193` the agreement is `A = 528383 = 4096·129 − 1`,
which is **not** a multiple of `D = 4096`. So the family cannot be whole blocks: it needs 128 whole
`μ_{4096}`-blocks plus **one broken block of 4095 points**. Banked defect rigidity (char `F > q` ⟹
two fibre members differing in `≤ q` points are equal) pins the broken part, so the ceiling
`C(255,128)` counts the whole-block freedom with the defect fixed. **Whether one received word can
carry that freedom with a broken block is exactly the unresolved half.** In one line:

> **The prize is the gap between "realizable with whole blocks" (`j = 522240`, proved) and
> "realizable with one broken block" (`j = 520193`, open).**

That is a sharper statement of the open question than "≈5 independent non-antipodal mod-`p`
zero-sums among 256th roots" — and the two are related, since the broken block is where a
non-crystalline relation would have to live.

## 4. Corrections to our vocabulary, forced by the source

| ours | paper's | status |
|---|---|---|
| `m` = 4096 (subgroup index in the coset family) | `s` in `C^{≡s}` / `IRS[F,L,k,s]` is the **interleaving** parameter | **collision** — third of the session |
| `q` = number of syndrome conditions | no name; appears as `rm − k` | ours is finer, keep it, but define it when exporting |
| "sporadic" | not a paper term | ours; already fenced as a collision |
| "crystal" / block family | Theorem 3.15's `C(s,r)` construction | **same object** — cite Thm 3.15 when exporting |
| ρ ∈ {1/2,1/4,1/8,1/16}, `ε* = 2^{−128}`, `k ≤ 2^{40}`, `|F| < 2^{256}` | paper's own regime, §1 | ours matches |

And one thing the paper settles that we had inferred: **`δ*_C` is per-code** (subscripted by `C`,
"for every choice of `F`, `L`, and `k`"), so `Challenges.lean`'s `∃Q₀ ∀F` prefix — advertised in
`map_680.md` as "the challenge predicate verbatim" — states a strictly stronger problem. Detail and
consequence in `ORCH_reading_the_source_box.md` §2; unchanged by this note.

## 5. Where the program is aligned, and where it has drifted

**Aligned, and better than I thought.** The corpus's central objects are the paper's central
objects: the class/coset family **is** Theorem 3.15; `Λ_max` at `j = 520192` **is** the grand list
challenge at the paper's own stated parameters; the annealed/quenched split **is** the
max-versus-average difficulty the challenge's `max_z` quantifier creates; and `ε_mca ≤ max_line
|Λ_line|/|F|` **is** the line-decoding route the paper names in §4.4 as *"a useful notion for further
understanding of MCA."* The program is working on the paper's problem with the paper's technology.

**Drifted, and worth saying.**

1. **We re-derived Theorem 3.15 three times under three names and never recognised it as published.**
   The `Θ(1/log n)` row of Table 1 has been in the repo since the start; the construction behind it
   is ours. That is a *scan* failure, not a math failure, and it is the same failure mode as this
   session's two homonym traps: the corpus checks vocabulary, not objects.
2. **The lower half was treated as the whole prize.** §3 corrects that.
3. **The §7 "promising directions" list has almost no overlap with what we work on.** The paper's
   five named directions are: MCA for non-polynomial codes; characterising degenerate codes; the
   effect of interleaving; improved subspace-design parameters; and derandomising the random-domain
   results. **We work on none of them.** We work on the boxed challenge directly. That is a
   defensible choice — the boxed challenge is the prize — but it should be a *choice*, and it has
   not been one. Of the five, **derandomisation** is the one adjacent to us: it asks precisely
   whether a *structured* domain inherits the random domain's capacity behaviour, and `μ_n` is the
   structured domain. Our whole corpus is evidence about that question, phrased in another language.
4. **Line-decoding (§4.4, Thm 4.22) is banked but its keystone is unverified against the source.**
   The `ε_mca` row that revises `δ*` to `520191/2^20` carries its own instruction to check ABF's
   exact MCA definition before propagating. Still not done; now it has a definition to check
   against — Definition 4.21 and Theorem 4.22, both quoted in the source text.

## 6. The realigned priority list

1. **(i), the upper half: is the class ceiling attained at `j = 520193`?** Newly identified as open
   and equal in weight to the lower half. Concretely: exhibit or exclude a received word carrying
   `> 2^{128}` codewords agreeing on 128 whole `μ_{4096}`-blocks plus a 4095-point broken block.
   This is a **construction** question, which is the kind we have historically been able to settle.
2. **Verify the line-decoding row against Definition 4.21 / Theorem 4.22.** It revises a headline
   number and is self-flagged as unverified. Cheap.
3. **Re-express the corpus's results in the paper's variables and cite Theorem 3.15** wherever the
   class family appears. Prevents the §5.1 failure from recurring and makes anything we export
   legible.
4. **The `n`-independence prediction (§2) is now cheap to test** on the class curve at other `n`,
   and is the discriminating check on the whole framing.
5. **Decide, explicitly, whether to engage §7's derandomisation direction.** It is the one place
   where the corpus's accumulated evidence about `μ_n` would be answering a question the field has
   asked out loud.

## 7. Standing

**BIT-GAIN 0.0000.** No bound moves; §3's curve is a lower-bound construction re-derived, not an
upper bound.

Owned: the identification of [ABF26] **Theorem 3.15 with the corpus's class family** — the same
object, published, and unrecognised here for the whole program; the **dissolution** of last round's
`Θ(1/log n)` vs `1/log₂|F|` tension, with the `n`-independence prediction upgraded from *consistent*
to *forced by the paper's own construction*; the **full class curve computed**, showing the only
jump in the window is the 2-adic doubling at `q = 4096` and that the smallest refuting radius is
`j = 520193`; the **split of the prize into two open statements**, with the upper half newly
identified and stated as a construction question about a broken block; a vocabulary reconciliation
table; and an honest drift audit, including that we work on none of the paper's five named
directions.

**Not claimed.** I have not settled attainment at `j = 520193` — §3 states it as the open half and
gives the reason it is delicate, nothing more. Nothing here changes `δ*`.
