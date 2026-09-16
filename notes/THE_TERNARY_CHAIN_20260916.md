# The chain in one object: a ternary vector with a spectral hole

> ## `[X]` Same-day correction: wrong citations, and an overstated novelty claim
>
> **1. The citations were wrong.** This note cited "NS1003 §163(b),(c)" and "NS1003 §183(d)".
> **Those sections do not exist.** The content is **§31** of
> `notes/PRIZE_PROOF_NS1003_20260907.md` (header `:131`, census `:153`), titled
> ***"BOTH HALVES OF THE PRIZE ARE ONE COUNT"***, `[P]`+`[T]`. The prize parameters I attributed to
> "§163(e)" are **§34** (`:310`). Every reference below is corrected in place.
>
> **2. The novelty claim was overstated, and the overstatement is the substantive error.** §31 is
> not a source I composed *from* — it already **is** this frame:
> - §31(a) `[P]`: the certificate of the two-term line **is a subset sum of roots of unity**;
> - §31(b) `[P]`+`[T]`: *"Two subsets of `μ_N` have the same sum **iff** their signed difference is
>   a vanishing `\{0,±1\}`-sum of 2-power roots of unity, i.e. antipodally balanced"* — **that is
>   links 3, 7 and 8 below, as an iff, already proved, via Lam–Leung directly**;
> - §31(c): the answer point in closed form; §31(d) `[D]`: the `(S)`/`(C)` split.
>
> So "a ternary vector with a spectral hole" is **§31's frame, not mine**, and §31 gets there by a
> *shorter* route: for the two-term line, Lam–Leung gives antipodal balance outright — no shell
> closure, no §133, no free points.
>
> **What is actually mine is links 4–6 only** — the §133 + §65 composition, as a *candidate* for
> extending §31's count from the **two-term line** (`c_1 = x^{k+M} + εx^{n−(a−M)}`, `c_2 = x^k`) to
> other lines. That restriction is exactly why §31 closes the attack and not safety.
>
> **3. Two scope defects in the table below**, corrected in place: link 2 is **`[D]`** (§31(d)), not
> `[P]`; and link 4 is scoped to **the star of lines through `x^k`** (O026 §131 "THE FIBRE THEOREM —
> on every line through `x^k`", §133 "the open content of O2 for the star"), **not to all lines**.
>
> The body is kept unaltered below as the record of what was claimed.

---


*2026-09-16. Harness `experiments/ns1003eo_chain.py` (`PASS C1 C2 C3 C4`).*
*A **reconstruction**, audited link by link — not a new theorem. Every link is cited at source with
its own status, and the two places it does not close are named.*

---

## The object

One thing: a **ternary vector** `g ∈ \{−1,0,1\}^n`, `n = 2^m`.

## The one sentence

> **A ternary vector whose spectrum has a hole of length `L` must be periodic with period
> `n/2^{⌊\log_2 L⌋}`; periodic ternary vectors form a tiny, explicitly countable family; so the
> certificate count is that family's census — and `δ^*` is exactly where the census crosses the
> field budget.**

## The chain

Direction is marked, because that is what makes it necessary-and-sufficient: **safety needs `⟹` at
links 5–7** (and has it), **the attack needs the converse**, which link 9 supplies by construction.
Both halves are *the same count*.

| # | link | dir | status |
|---|---|---|---|
| 1 | safety at rung `a` ⟺ `\max_ℓ \|Cert_a(ℓ)\| ≤ ε^*\|𝔽\|` | ⟺ | `[P]` (E0) — an **identity** |
| 2 | `Cert_a(ℓ)` = image of **one** `𝔽`-linear form on the pierced family | ⟺ | `[D]` NS1003 §31(d) — **not `[P]`** |
| 3 | two pierced sets collide ⟺ their difference `g = 1_T − 1_{T'}` is **ternary** and the form kills it | ⟺ | definitional |
| 4 | `T` pierced ⟺ `\hat{1_T}` matches a prescribed function on a window of `L = d−1` consecutive frequencies, **modulo `r ≤ d−a` free points** | ⟺ | `[P]` O026 §133(a) — **star through `x^k` only** |
| 5 | hence `\hat g ≡ 0` on the window | ⟹ | needs the free parts to cancel — **residue 1** |
| 6 | spectral hole of length `L` ⟹ `g` has period `n/2^{⌊\log_2L⌋}` | ⟹ | `[P]` NS1003 §65, five-line Galois |
| 7 | period `P<n` ⟹ `⟨P⟩` has order `≥2` ⟹ contains `h=n/2` ⟹ `g(c)=g(c+h)`: an **antipodal pair** | ⟺ | elementary (`ns1003ef` U3) |
| 8 | `\#\{`distinct values`\} = \mathrm{cen}(h,s) = Σ_{u≥d,\ u≡d(2)}\binom hu 2^{h−u}`, `d=\|h−s\|` | ⟺ | `[P]` NS1003 §31(b) |
| 9 | attacked ⟺ `\mathrm{cen}(n/a,\,2(n−k−a)/a)/(2n/a) > ε^*\|𝔽\|`; `δ^* = 1−ρ−a^*/n` | ⟺ | `[P mod (C𝔭)]` §31(c) |

## It closes its own arithmetic `[T]`

From `\mathrm{cen}(h,s)` and the budget alone — no other input — the harness reproduces §31(c)'s
published table and the answer point:

| rate | `log₂` census at `a=8192` | `a^*` | `δ^*` |
|---|---|---|---|
| 1/2 | **193.88** | 8193 | **0.4921865** |
| 1/4 | **182.51** | 8193 | **0.7421865** |
| 1/8 | **129.29** | 8193 | **0.8671865** |
| 1/16 | 81.69 (safe; 165.90 at 4096) | 4097 | **0.9335928** |

**The answer point is an output of this chain, not an input to it.**

## Link 7 has no margin to lose `[P]`

Every subgroup of `ℤ/2^m` of order `≥ 2` contains `2^{m−1} = h`. Checked for **every** hole length
`2 ≤ L < 2^{14}` at `n = 2^4, 2^8, 2^{12}, 2^{16}, 2^{20}`: the forced period always divides `h`.
There is no conductor and no rung where link 7 is delicate.

## The headline: the 2-adic programme is an artefact of the coordinates `[D]`

**`(K1)`, `(TOE)` and the entire 2-adic depth programme do not appear in this chain.**

§133 converts the *middle* (`e_j`) gap into a *bottom* (`p_m`) gap, and power sums **are** Fourier
coefficients — `p_m(T) = Σ_{c∈T}ζ^{mc} = \hat{1_T}(m)`. In `p` coordinates §65 supplies the base
case outright. Elementary symmetric functions are **nonlinear** and carry the `𝔽_2` degeneracy that
has consumed this entire week — residue field `𝔽_2`, tied leading digits always cancelling,
`(RSTAR)`, `(DEPTH2)`, the `v(e_r(g))` sub-problem. **Power sums are linear and do not.**

### Where `(K1)` actually lives, and why it may not matter

At `L = 1`, `⌊\log_21⌋ = 0`, so §65 forces period `n` — **vacuous**. A *single* vanishing
coefficient is invisible to shell closure, and that is precisely `(K1)`. But the prize has
`L = a−1 = 8192 = 2^{13}` — **thirteen doublings of margin**. So the 2-adic programme is confined
to rungs where the hole is too short for §65 to bite, and the prize is nowhere near them.

## The two residues, named

> **R1 — the free points** (link 5). §133(a) matches the window only modulo `r ≤ d−a` **arbitrary
> complex** points `Y`, so `\hat g ≡ 0` on the window needs the two free parts to cancel. **At
> `r = 0` (i.e. `d = a`) the chain closes outright.** This is what **S2 — general lines** really is,
> and it is a **rank/dimension** question, not a valuation one.
>
> **R2 — the named prime** (link 9). The census counts over `\overline{ℚ}`; modulo `p` two values can
> merge. That is `(C𝔭)`, the 128-dimensional lattice count, landed on the attack side
> (`λ_1(L_{[0,83)}) > 14`, `≥ 2^{126.967} > 2^{126.857}`).

## What this is, and what it is not

It **is**: one object, one condition, one count; parametric in `(n, ρ, a, ε^*\|𝔽\|)`; every link
directed and sourced; the answer point falling out of the closed form; and the two gaps isolated to
statements of a different kind from the ones the campaign has been attacking.

It is **not** a proof. R1 and R2 are open, and R1 in particular has never been tested — I have not
checked how a rank-`r` perturbation interacts with §65's hole, nor whether `d = a` is forced or
special. **Nothing here is a new theorem; the novelty is the composition and the audit.** The
correct next step is to test R1 at `r = 0, 1, 2` on small conductors.

Also unchanged: S1e, S3 (`≈2^{84}` nodes, "finite and decided, out of reach"), S4, and the protocol
assert crystalline owes (`notes/PRIZE_PROOF_O026_20260902.md:3796-3799`).

## Fence

Links 1, 2, 4, 6, 8, 9 are quoted from banked sections with their tags; link 7 is elementary and
verified here; link 3 is definitional. The census arithmetic and link 7's uniformity are `[T]`,
computed in the harness. Link 5's directionality and the free-point residue are `[D]` and untested.

**The prize is not proved.**
