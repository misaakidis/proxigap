# NOTE — the rung: what it is, where it came from, what else to call it

**2026-08-18.** A vocabulary note, written because the term now appears in **628** files of this
corpus and in **zero** lines of `LANDING.md` or the prize-paper digest. If it is going to carry
that much weight it needs a definition, a provenance, and a defence.

---

## 1. What it is — four equivalent definitions, one of which is the literature's

For `𝒞 = RS[𝔽,ℒ,k]`, `n = |ℒ|`, `ρ = k/n`, tested at relative distance `δ`:

> ### `a := (n − δn) − k = (1−ρ)n − δn`

| reading | statement |
|---|---|
| **agreement** | a list element agrees with the word on `k + a` positions — `a` more than the `k` that determine a polynomial |
| **conditions** | the interpolation system is **overdetermined by `a`** linear conditions |
| **codimension** | by R172's criterion, membership is `a` linear conditions on the coefficient vector of `P_T` — `a` is the codimension of the slice through the divisor cloud |
| **packing** | the list is a constant-weight code of minimum distance `2(a+1)`: `a = d_{CW}/2 − 1` |

And the one that matters most, because it is **not ours**:

> ### `a = η·n`, where `η := 1 − ρ − δ` is the literature's standard gap-to-capacity.

[BCIKS20], [CS25], [KKH26], [ABF26] all parametrise by `η` (*"`δ ≤ 1−ρ−η`"*, *"`η = Θ(1/log n)`"*).
Those are asymptotic statements in which `η → 0` continuously. The prize is at **fixed `n = 256`**,
where [ABF26] Remark 4.2 already observes that distances are multiples of `1/n` — so `η` is
**quantised**, and the natural coordinate is the integer `ηn`.

> **We introduced the name, not the object. The rung is `η` in integer units — and its integrality
> is exactly why the prize's answer is an integer over 256 rather than a real number.**

*Convention hazard, in LANDING §12's spirit:* some papers measure `η` down from **capacity**
(`1−ρ`) and some down from **Johnson** (`1−√ρ`). `a = ηn` holds for the capacity-referenced one
only. State which every time.

## 2. Why the coordinate is worth having

Convert the whole problem into rungs and it collapses onto a short interval:

| landmark | errors `δn` | agreement | **rung** |
|---|---|---|---|
| capacity `1−ρ` | 128 | 128 | **0** — every `k`-set interpolates; `2^{251.7}` of them |
| Elias radius | 126.996 | 129.004 | **1** — the packing-to-covering transition, and the known attack |
| `δ*_list` (this program) | 126 | 130 | **2** |
| `δ*_mca` (this program) | 125 | 131 | **3** |
| Johnson `1−√ρ` | 74.98 | 181.02 | **53** |

> ### The open window `[75, 127]` in error coordinates is the window **`[1, 53]`** in rungs — and everything the community has proved sits at rung `≥ 53`, while the prize's answers sit at **2 and 3**. In this coordinate the entire Proximity Prize is four integers wide.

That is the coordinate's whole justification: `δ` hides the structure in the fourth decimal place
(`0.48828125` vs `0.4921875`), and the rung shows it as `3` vs `2`.

## 3. Provenance

- **"Ladder" is the community's**: `LANDING.md` §4 is *"The radii ladder"*, and [ABF26] §3 is the
  same list of named radii. Our "rung" is the natural step of their ladder.
- **"Rung" is ours**: 0 occurrences in `LANDING.md` and in `notes/DIGEST_the_prize_paper.md`;
  earliest use in `notes/PRIZE_PROOF_ROUND2*`; now in 628 files. First defined in
  `GEOMETRIC_PRIZE.md`'s conventions line: *"agreement written `128 + a` (the rung `a`)"*.

## 3½. What [ABF26] actually does — the paper, read

*(Added after reading `2026-680.pdf` in full text. Verbatim evidence, so the naming question is
settled against the source rather than against memory.)*

**(a) They have no name for it.** `rung`: **0** occurrences. `ladder`: **0**. `tier`: 0. There is no
integer index for the gap anywhere in the paper.

**(b) They use `η`, and they use it in *both* conventions, in the same paper.** Capacity-referenced
in §3 — Corollary 3.3: *"`|Λ(C, 1−ρ−η)| ≤ 1/(2ηρ)`"*, Theorem 3.6, and throughout the list-decoding
section. Johnson-referenced in §6.4 — *"Let `η > 0` and set `δ := 1 − √ρ − η`"*. **The convention
hazard flagged in §1 is not a hazard we invented; it is in the source, ten pages apart.**

**(c) They see the lattice and use it only defensively.** Remark 4.2 (verbatim):

> *"For every `f, g ∈ (F^s)^n` it holds that `Δ(f,g) ∈ {0, 1/n, …, (n−1)/n, 1}`. As a result, for any
> `β, β′ ∈ [0,1/n)` we have `ε_ca(C, δ, δ+β) = ε_ca(C, δ, δ+β′) = ε_ca(C, δ)`."*

That is exactly the quantisation the rung coordinate is built on — and it is used for one purpose
only: to say that a proximity loss smaller than one unit is free. **It is never turned into a
coordinate.**

**(d) They land on rung 1 and walk past it.** Table 2's caption:

> *"`η` refers to the value of `η` which minimises the soundness error, **which in this case is
> `η = 1/n`**. The horizontal line marks the point after which the argument size monotonically
> increases."*

and in the text, *"the value of `η` which minimizes the above is `η = 1/n`, as the second term
dominates the soundness error."* At their instance (`k = 2^{20}`, `ρ = 1/2`, so `n = 2^{21}`) the
table indeed reports `η = 2^{−21} = 1/n`. **The paper's own optimisation lands on one unit of the
lattice — one rung — states it numerically, and gives it no name.**

**(e) The `t` collision is theirs too.** Theorem 3.16 ([CW07]) reads *"let `t` be the smallest
integer such that `C(n,t)/q^{t−k} ≤ 1` and let `δ := 1 − t/n`"* — there `t` is the **agreement
count**. In §6 (Lemma 6.6, Construction 6.2, Table 3) `t` is the **number of verifier queries**,
`(1−δ)^t`. Both appear in the same document. §5's fix is not pedantry.

**(f) Appendix C is integer-indexed, but by a different integer.** The explicit constructions are
parametrised by `(r, s, q)` on the projected subgroup — windows `(r−q−1)m < k ≤ rm`, radius
`1 − r/s`. That integer counts elements of `G = μ_s` in the pulled-back subset; it is not the
agreement-minus-dimension offset, and the two coincide only after the substitutions of §5.3 of
`LANDING.md`.

**(g) A genuine wrinkle the coordinate removes.** Both Grand Challenges read *"determine the largest
`δ*_C ∈ [0,1]`"*. But `ε_mca(C,δ)` is defined through `|S| ≥ (1−δ)n` with `|S|` an integer, so it
depends only on `⌊δn⌋` — a step function. The feasible set is therefore a **half-open** interval
`[0, (j+1)/n)`, whose supremum is not attained, and "the largest `δ*`" is literally ill-posed at the
boundary. Naming the answer as an integer (`the answer is rung 3`) removes the wrinkle; writing it
as a real (`δ* = 0.48828125`) preserves it.

> ### Verdict from the source: **the object is theirs (`η`), the integer index is nobody's.** The paper observes the quantisation, optimises straight onto it, uses `η` in two incompatible conventions, and re-uses `t` for two different things — which is a fairly strong argument that an unambiguous name for the integer is worth having, and that ours does not collide with anything they use.

## 4. Alternative names, with their collisions

| candidate | case for | case against |
|---|---|---|
| **`ηn` / "gap index"** | it *is* the literature's parameter; zero new vocabulary; travels | clunky in prose ("at gap index 2") |
| **"pin number" / "pins"** | the program's own mechanism reads perfectly: rung `a` = **`a` pinned symmetric functions**, and R142's whole argument becomes *"one free condition = one pin"* | internal to this program; means nothing to a reader of [ABF26] |
| **"excess"** | matches the interpolation picture (agreement in excess of `k`) | "excess" is taken in design theory |
| **"overdetermination"** | most precise | unusable in prose |
| **"tooth"** | matches `SHAPES`'s ruler; the teeth are `255` bits tall | too cute for a paper |
| **"depth"** | *"four rungs deep"* already reads well | collides with the fold tower's depth |
| **"defect"** | natural English | **collides hard**: the *Singleton defect* `n−k+1−d` is standard and is `0` for our code |
| **"level"** | natural English | **collides hard**: the fold's levels (256 → 128 → 64 …) are everywhere in this corpus |
| **"order"** | R171's "the classical arguments are indexed by order" | collides with that very sentence |
| **"margin"** | — | collides with the campaign's margin (2.85 bits) |

**Recommendation: keep "rung", and gloss it as `a = ηn` on first use in anything external.** The
term is good, it is load-bearing across 628 files, every more "official-sounding" alternative
collides with something already in use, and glossing it against `η` makes it a *derived* name
rather than a competing one. If a single formal synonym is ever needed in a paper, use
**"gap index"**; if a single explanatory synonym is ever needed inside the program, use
**"pins"**.

## 5. The naming hazard that should be fixed

`THE_ANSWERS.md` uses **`t`** for the same quantity in several places (*"the C.5/C.7 ladder family
at `t = 2`"*, *"the `t = 2` crystal"*, *"RSD margins 2.85 / 65.3 / ~66 at `t = 3/4/5`"*) while
[ABF26] Lemma 6.6 uses **`t` for the number of verifier queries** — the `(1−δ)^t` term of the
soundness formula, which appears in the same discussions. The two `t`s have already had to be
disambiguated by hand in R273–R274.

> **Fix**: `a` (or "rung") for the gap index, `t` reserved for query count, `m` for interleaving
> ([ABF26] Def 2.9), `s`/`ς` for skeleton size as the campaign already uses them. Worth one pass
> over `THE_ANSWERS.md` when the deferred writing passes are taken up.

## 6. What the rung does for the program

It is the unit in which every structural statement of this campaign is denominated:

- **The two challenges differ by exactly one rung** (`δ*_mca = 125/256` = rung 3,
  `δ*_list = 126/256` = rung 2). R142's reason: a list element must pin one more symmetric
  function than an MCA class must, and `μ_n`'s free condition is **one-shot**. *One free condition
  = one rung* is the campaign's most quoted sentence and it is a sentence about this coordinate.
- **The availability law** (R117): the attack ladder is `t = d+1` for `d | n`, available iff
  `d ≤ n/log₂(ε*|𝔽|) = 2.016` — a rung-indexed statement.
- **The border-rank ladder** (R147): an attack at rung `a` needs border rank `s ≥ a+1`, extremal
  words achieving `s = a+1`. *"Each unit of hidden rank buys one rung."*
- **Theorem 151-A**: genuine Prony rank `≤ a` ⟹ list `≤ 1` **at rung `a`** — the first all-words
  theorem above Johnson, and it is stated per rung.
- **The fold is rung-preserving** (192-A, type-preserving transfer): the tower moves between
  *levels* while fixing the *rung*. This is precisely why "level" would have been a disastrous
  synonym.
- **The cliff** (R274): between rung 1 and rung 2 the truth must fall `116.66` bits while every
  combinatorial bound falls `6`. The cliff is a statement about one step of this coordinate.
- **The combinatorial floor** (R274): `A(256, 2a+2, 128+a) ≥ C(256,128+a)/257^a` — the whole
  no-go is a function of the rung.

## 7. What it does for the prize

`ε* = 2^{−128}` was chosen so that the answer is rung 3 rather than rung 2: the crystal at the
critical rung misses `2^{127}` by exactly `√(πn/4) = 2^{3.83}`, and `n = 256` is the last power of
two for which that is true (THE_ANSWERS §1). **The prize's own design parameter is calibrated in
rungs**, whether or not its authors used the word — which is the strongest argument that the
coordinate is the right one.

---

## Fences

The identity `a = ηn` is exact for the capacity-referenced `η = 1−ρ−δ` and false for the
Johnson-referenced one; §1 says so, and §3½(b) shows [ABF26] uses both. §3½ is from the full text of
`2026-680.pdf` (extracted with `pdftotext -layout`); the quotations are verbatim from that
extraction, and the zero-counts for "rung"/"ladder"/"tier" are over it. Provenance counts are `grep`
results over this repository at the date of writing (628 files containing "rung"; 0 in `LANDING.md`
and the prize-paper digest).
The landmark table's rung values are exact arithmetic (`Johnson: 1−√(1/2) → 74.98` errors →
rung `53.02`; `Elias: 126.996` → rung `1.004`). `δ*_mca` and `δ*_list` are **this program's
conjectural answers**, not established results, and the rung coordinate is a naming convenience,
not a result of any kind.
