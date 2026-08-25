# THE DIGITAL PROOF — the prize argument told forward, intuition first

**2026-08-25.** The proof of the Proximity Prize as the program now understands it: ten short
statements, each told first as intuition about building and verifying a Merkle tree, then anchored
to the digital mathematics (chain items, with status). Successor to `THE_BEAUTIFUL_CHAIN.md`
(rev 3) as the narrative capstone; `CHAIN.md` remains the ledger of record. Statuses are honest:
`[P]` proved, `[M]` measured exactly, `[O]` open. **The prize is not proved**; §9 says what is
missing, in the same plain language.

---

## 0. What must be proved

For Reed–Solomon codes on a smooth domain (the `2^ν`-th roots of unity), find the largest radius
`δ*` at which batching is sound with error `2^{−128}` — **and prove both sides**: safety at `δ*`,
an attack above it. In coordinates: with agreement `s = k + a`, the challenge `γ` is *forced* by
the cheating plan, `a − 1` linear conditions select the feasible plans, and

> `δ* = 1 − ρ − a*/n` — the answer is a **rung** `a*`: the least gap-to-capacity, in units of one
> evaluation point, at which the set of forceable challenges fits under `2^{−128}·|𝔽|`.

So the whole prize is one census: **how many distinct challenges can the set of feasible plans
force?** Read at rung `a*` (few — safety) and at rung `a*−1` (many — attack). `[P: the reduction]`

## 1. A lie is a tree

The domain is the leaf set of a binary tree: the FRI fold `x ↦ x²` merges each sibling pair
`{x, −x}`. A cheating plan — an error support `T` — is *exactly* its carry tree: in each sibling
pair it uses both leaves (a **carry**: the fold cannot see inside it, it climbs to the parent), one
leaf (a **sum bit**: it stays at this level), or none. Nothing else about the plan exists:

> `V_T(X) = ∏_b D_{U_b}(X^{2^b})`, and the plan's mass is the numeral `m = Σ_b 2^b|U_b|`.

*The configuration and its carry tree determine each other.* `[P — B45, B71]`

## 2. The referee reads one number, and the number is a numeral

The forced challenge is one field element. 2-adically it is a **positional numeral of the tree**:
level `b` of the tree can only write at digit positions of grain `2^b` (the value group of the
level-`b` subfield is `2^bℤ`). The verifier reads digits coarse-to-fine — root first, Hensel-style;
the builder writes them leaf-to-root. Digit capacity ≈ one bit per error position ≈ the tree's own
entropy: **the certificate map is a code operating at its own capacity.** FRI at capacity is
that code at *its* capacity — which is why every coarse bound (counting, moments, norms, volumes,
expanders) came back empty, and only exact identities ever moved the census. `[P value groups;
calibration — B87, R473]`

## 3. The first digit is free for everyone

At the door, every root of unity is `1`: mod `𝔮` the entire domain collapses, the group acts
trivially, and the whole tower reads `(1+X)^m` — Pascal mod 2, the Sierpiński gasket. So the first
digit cannot distinguish any two plans; it only enforces parities (Lucas): it kills the even
pencils, forces `τ(j)` descents before an index turns readable, and sets which readouts are alive.
**All discrimination between plans begins at the second digit.** `[P — B10, B71, B73]`

## 4. Carry spent is rung gained

Fold once. A plan at rung `a` whose top level holds `u` sum bits becomes a plan at rung

> `a′ = (a + u)/2` at half the length — mass, condition count, and certificate all exact.

Read it as bookkeeping of the tree: **the carry you generate at this level is the rung you occupy
below.** Three consequences, all proved:

- descent never lowers the rung — deep-carry strata land at higher rungs, where the census is
  exponentially smaller: the recursion contracts toward safety; only shallow strata are marginal;
- the shallow strata are **verbatim copies**: `Bad(a, n) ⊇ Bad(⌈a/2⌉, n/2) ⊇ ⋯ ⊇` the **free
  image** at length `n/2^{⌈log₂a⌉}` — the attack half is *copy your lie up from half length*;
- the census squares at each dyadic bracket edge, so at a bracket-edge answer rung the attack
  margin is the square of the safe census — parametrically the two sides separate with room.
`[P — B85; alive-pencil bookkeeping checked at the relevant cases]`

## 5. The last freedom is deep — and deep freedom is linear

Fix the coarse tree (which cells are carries, which are sum bits). The remaining freedom is the
**sign** in each sum-bit cell: which of the two siblings. A sign flip perturbs the plan by `2x` —
2-adically it lives at depth `h = n/2`. Below precision `2h`, all interactions vanish, and:

> conditioned on the coarse tree, the certificate is **affine-linear in the sign bits**:
> `F(δ) ≡ C_0 + 2·Σ_i δ_i·R(x_i)` — coefficients: the locator's tail, evaluated at the lone points.

This is the Merkle sentence made exact: *at each level, the freedom the fold has not yet absorbed
writes linearly into fresh digits.* A linear map's collisions are its kernel — high-degree
anticoncentration becomes rank of one matrix. `[P + M, all sign vectors — B88]`

## 6. Collisions are symmetries — or coincidences

The rank of that linear map, by the Hasse/Frobenius engine: substitute `Y = 1+s`; the 2-power
terms are additive and dominated by the linear one; **if one explicit Lucas bit
`β = Σ_{j odd}\binom{r}{d+j}` is on, the rank is full minus exactly one** — and the lost dimension
is the global sign flip, i.e. the antipodal symmetry, i.e. grain. Measured: deficit exactly 1, in
every case.

> **At the linearized level, "fibres = symmetries" holds on the nose.** Any further collision
> requires a *deep coincidence* — a subset of lone points whose sum cancels two levels below its
> own scale: ties are tree coincidences, and they carry a computable 2-adic price (`Res(A,B) =
> ∏(u+u′)`, `v = Σ2^{v₂(Δ)}`). `[P engine + M; B81, B88]`

## 7. One number decides both directions

Let `Q(N) = max_c P[\,\text{coefficient} = c\,]` over random plans. Then:

- **safety** is `Q` at `c = 0`: the excess conditions are *rare*, so the family — and a fortiori
  the image — fits. The union bound over carry words is exact on families, and at the answer rung
  there are ~50 bits of slack to absorb it. `[route + feasibility — B86]`
- **the attack** is `Q` at level sets: no challenge value is *popular*, so the image is large:
  `J ≥ 1/Q`. Telescoped by §4's copies, this is needed only for the **free** problem — no
  conditions at all. `[P from the engine, on the β = 1 readouts — B88]`

Building and verifying are the same inequality read at two places: the builder needs no value to
be popular; the verifier needs zero to be unpopular. **All rungs equally rigid** = the same `Q`
serves every rung through the telescope.

## 8. The answer

> `δ* = 1 − ρ − a*/n`, with `a*` read off the dyadic bracket ladder: the census halves its
> exponent at each bracket edge, and `a*` is the first rung whose census fits `2^{−128}|𝔽|`.
> The deficit `a*/n` is a constant of the rate — the deployed-length table (≈ `0.494, 0.744,
> 0.871, 0.935` at the four rates, strictly between Johnson and Elias).
> The field enters once, as hypothesis (★): the forced coefficient does not vanish in the residue
> field — automatic above the weight floor, decidable below it.

## 9. What is still owed — in the same plain words

1. **The even door (`β = 0`).** Half the readouts have their first honest digit one step deeper
   than where the engine currently reads. Intuition: the door's parity light is off, so the
   verifier must read one more digit before the plans separate. The move is the same cascade used
   everywhere (take the next Hasse coefficient); it is not yet done. `[O]`
2. **Counting the coincidences.** A few plans can share digits by being 2-adically too close —
   sums that cancel deeper than their scale. We observe none beyond the symmetry (`D = 0`), and
   each costs a computable price, but the first-moment count ("deep near-vanishing sums are rare")
   is not yet written. Home turf — the pairing lemma's machinery. `[O]`
3. **Inside a bracket.** If the menu's exact parameters put the answer rung strictly inside a
   dyadic bracket rather than at its edge, the attack needs the within-bracket census factor,
   which the copies do not see. At edges it is free (squared margin). `[O — needed only for
   non-edge parameters]`
4. **Bookkeeping with content.** The general-word/banded quantifier at the operative rung; the
   base-`2^τ` version of the alive-pencil maps for the lower rates; the list/interleaved challenge
   (same category, more windows); scale-up of the exact checks; Lean; the paper. `[write-outs]`
5. **Small instances.** At tiny lengths the margins are thin (the old "7 bits"): there sharp
   constants matter and the parametric theorem does not decide by itself. The prize's deployed
   regime (`k ≤ 2^{40}`) is the parametric one. `[caveat]`

## 10. Why it had to look like this

The medium is lossless: every marginal mode is neutrally stable (`|A|² − |B|² = 1` on the circle),
so no estimate that measures growth or decay can return information — the five (now six) vacuity
theorems. The residue action is trivial and the group order is even, so there is no averaging
operator and the first digit is blind — modular invariant theory says only exact 2-adic identities
can decide. And the certificate map runs at its own capacity, so the census is a *residual
entropy*, invisible to any bound that is loose by a constant per digit. The proof that works is
the only kind that could: **exact identities for the tree (§§1–4), one linearization where the
freedom is deep (§5), one rank computation whose kernel is the symmetry (§6), one concentration
number read twice (§7).**

---

### Status map

| § | intuition | digital anchor | status |
|---|---|---|---|
| 0 | the prize is a census of forceable challenges | items 1–15, 26; A9/B6 | `[P]` |
| 1 | a lie is a tree | B45, B71 | `[P]` |
| 2 | the challenge is a numeral; capacity meets capacity | B87; R473 | `[P/calibration]` |
| 3 | the first digit is free | B10, B71, B73 | `[P]` |
| 4 | carry spent = rung gained; copies; brackets | B85 | `[P]` |
| 5 | deep freedom is linear | B88 §1 | `[P + M]` |
| 6 | collisions are symmetries or coincidences | B88 §3, B81 | `[P + M; D-count O]` |
| 7 | one `Q`, both directions | B86, B88 | `[P on β = 1; β = 0 O]` |
| 8 | the answer formula | B85–B88, (★) | `[P modulo §9]` |
| 9 | the owed list | — | `[O]` |
| 10 | why nothing cruder could work | 15′, B77, B80 | `[P]` |
