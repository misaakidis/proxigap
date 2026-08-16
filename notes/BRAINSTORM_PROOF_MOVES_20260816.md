# BRAINSTORM — the *moves*, not the objects
**2026-08-16.** Asked to look at how mathematicians prove things rather than at what they compute —
olympiad-style. So: a taxonomy of proof moves, each assessed against this problem, with one new
measurement that decides which move is even available.

> **THE MEASUREMENT THAT DECIDES IT.** Is the crystal *isolated*?
>
> | `(n,p,s)` | `N(0)` | 2nd | **gap** | mean `A` in top class | mean `A` in 2nd |
> |---|---|---|---|---|---|
> | (8,41,4) | 6 | 2 | 3.00 | **2.000 = s/2** | 1.000 |
> | (16,257,8) | 70 | 59 | **1.19** | **4.000 = s/2** | 1.593 |
> | (16,401,8) | 70 | 44 | 1.59 | **4.000 = s/2** | 1.682 |
> | (16,433,8) | 70 | 43 | 1.63 | **4.000 = s/2** | 1.674 |
> | (16,97,8) *(exceptional)* | 198 | 146 | 1.36 | **2.545** ✗ | 1.973 |
>
> **The numerical gap is tiny (1.19–3.0). The structural gap is total.** At every good prime, every
> single set in the `λ=0` class has `A = s/2` — **fully antipodal** — while the runner-up class
> averages `A ≈ 1.6`. At the exceptional prime the purity breaks (`2.545 < 4`), exactly as it must.
>
> > **So the crystal is not extremal by *size*; it is extremal by *purity*. The theorem to aim at is
> > structural, not numerical** — and that changes which moves apply.

---

## 1. Moves already spent

| move | where | outcome |
|---|---|---|
| double counting + convexity (Jensen) | R86 §2 | gives **Johnson**, and `1−ρ^{1/K}` decreasing kills all `K` |
| duality (MacWilliams) | R89, R91 | exact, but evaluates back to the ternary count |
| first/second moments | P-M1, R88 | closed in both weighted and unweighted forms |
| descent on a tower | R83, R87 | the fold recursion; exact, lossless, and *radial only* (R97) |
| normalisation / WLOG | R107 | configurations reduce to lines in syndrome space |
| exact-fibre monotonicity | R85 Thm 85.1 | a symmetrisation in disguise — the fibre `C(h−z,(s−z)/2)` decreases in `z` |
| archimedean norm + AM–GM | R98, R105 | the only unconditional theorems the programme has |

## 2. Moves checked and dead — with the reason

**The tensor-power trick.** Prove a bound with a bad constant, apply it to a product, take roots.
**Dead, and sharply**: amplification needs the quantity to *multiply* under products, but
[Jo26] Thm 4.7 says `ε_mca(𝒞^{≡t},δ) = ε_mca(𝒞,δ)` — **interleaving is exactly free.**

> **The very theorem that makes the fold lossless is what makes it non-amplifying.** Losslessness
> and un-amplifiability are one fact — the same shape as R104's FPUT reading, where non-mixing
> explained both.

**Combinatorial Nullstellensatz.** **Wrong direction and vacuous.** CN certifies *non*-vanishing on
a grid; we need vanishing to be impossible. And `f(d) = Σd_iα^i` has degree 1 against a grid of size
3 per coordinate, so the hypothesis is met trivially and the conclusion says nothing.

**Single-swap compression.** Suggested by the measurement, and it fails immediately: replacing `j`
by `i+n/2` changes `p_1` by `−α^i − α^j`, so preserving `p_1 = 0` forces `α^i + α^j = 0`, i.e.
`j = i+n/2` — the swap is trivial. **No one-element compression exists.**

## 3. Moves open, ranked by what the measurement says

**1. Aim at purity, not size.** The measurement says the extremal class is characterised by
`A = s/2` *exactly*, with a numerical gap of only 1.19. So:

> **Theorem to aim at: every `S` with `p_1(S) = 0` is antipodal** — not "the `λ=0` class is largest".

Formally these are the same statement (it *is* the ternary criterion), but the purity form is what
symmetrisation and stability arguments prove, and the counting form is what all the failed moment
arguments attacked. **That is a genuine change of target, chosen by measurement.**

**2. Multi-element compression.** One-element swaps are dead (§2). The general question — is there a
finite local move on `S` preserving `p_1 = 0` and strictly increasing `A`? — is **unexplored**, and
it is a finite question at small `n` that can be searched exhaustively. If such a move exists and
terminates, purity follows and the criterion is proved.

**3. Strengthen the induction hypothesis.** The classic olympiad move, and unused here. R87's
recursion carries "the max class is the crystal" down the tower. **A stronger hypothesis may induct
more easily** — e.g. carry the *whole class-size distribution*, or carry "purity plus a gap", rather
than the max alone. Inductions that fail on the max often go through on the distribution.

**4. Interpolation (Guerra).** Still the only route with a **solved endpoint** ([GG25]: random
domains reach capacity). Named in R100, never attempted. Needs a monotone parameter, not a fast one
— R94's "half the domain must be de-symmetrised" is not an obstruction to monotonicity.

**5. Bootstrapping the self-consistency relations.** R109 §C gives
`N(0) = C(n,s)/p + ((p−1)/p)·mean_w e_s(z(w))`, and Parseval ties `Σ_λ N(λ)²` to `Σ_w|e_s|²`. These
are *exact* constraints linking the object to its spectrum; iterating them (weak bound → feed back →
stronger bound) is unexplored.

**6. Probabilistic method with deletion.** Unused, and it serves the **attack** side — it could
produce configurations rather than exclude them, which is the half already nearly settled.

## 4. The move this problem seems to want

Reading the seven closures together (R86 §§1–2, R88, R89, R91, R98, R101, R108), every failure has
the same shape: **a bound that discards signs or structure and keeps only sizes.** Jensen keeps
cardinalities; moments keep absolute values; domination keeps `|K|`; LP keeps `A_j ≥ 0`.

> **The one move that has produced unconditional theorems here — R98, R105 — is the *archimedean*
> one: embed into `ℂ`, use an inequality between actual complex numbers, and let AM–GM do the work.**
> That is also the move that R99's proof-complexity reading predicts must be the productive one,
> since algebraic systems provably cannot do the divisibility arguments this problem is made of.

So the ranking above is really one recommendation: **keep leaving the finite field.** Every result
in this session that survived scrutiny was proved in `ℂ` or in `ℤ[ζ_n]`, and every result that
failed was proved by counting in `𝔽_p`.

## 5. Fences

The measurement is exhaustive at the cells shown but `n ≤ 16`, `s ≤ 8`, seven cells; "purity" is
observed, not proved, and at the exceptional prime it demonstrably fails. §2's three closures are
each a one-line argument and I have stated the reason in each case rather than asserting failure.
§3's rankings are judgements; items 2, 3 and 5 have had **no** computation behind them. §4's reading
("keep leaving the finite field") is a pattern across this session's results, not a theorem about
what can work. **No new bound is proved here. The prize is not proved.**
