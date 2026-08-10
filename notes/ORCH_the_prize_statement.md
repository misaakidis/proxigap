# THE PRIZE, STATED FROM SOURCE: both challenges verbatim, the **two-sided** obligation that
# "resolving" means, and the exact proof list. Key consequence, stated plainly: **our `δ* = 520192/2^20`
# is NOT yet a resolvable claim** — its lower half needs a construction at `j = 520193` and the coset
# staircase's next step is at `522240`. What is honestly proved is a **bracket**, and pinning `δ*`
# means deciding `2048` grid points. Plus: the paper wants **four rates**, and we can bracket all four.

*Read from `2026-680.pdf` pp. 3–6 directly (Introduction, both boxes, Table 1). Everything in §1–§2
is quoted or immediately derived from the source; §3–§5 are our position against it. Flags marked
**[unread]** are places I have not opened the relevant definition and am not guessing.*

---

## 1. The definitions, verbatim

> *"For a word `f ∈ 𝔽ⁿ` and `δ ∈ [0,1]` we write `Λ(𝒞, δ, f)` for the set of codewords in `𝒞` whose
> Hamming distance from `f` is at most `δn`. The list decoding bound of `𝒞` is defined as*
> `Λ(𝒞, δ) := max_{f ∈ 𝔽ⁿ} |Λ(𝒞, δ, f)|`."

**`Λ` is a max over ALL received words** — not over a structured family. Also from source:
`δ_min(𝒞)` is the relative minimum distance, called **the capacity**; `J(δ_min) := 1 − √(1 − δ_min)`
is the **Johnson radius**; and `J(δ_min) ≤ δ_min` always. At `ρ = 1/2`: `δ_min = 1 − ρ + 1/n`,
`J = 1 − √(1/2) = 0.2928932` — the corpus's Johnson number, confirmed.

## 2. The two challenges, verbatim — and they are separate

> **The grand MCA challenge.** *"We are given a Reed–Solomon code `𝒞 := RS[𝔽, ℒ, k]` defined over
> some smooth evaluation domain `ℒ ⊆ 𝔽`. The code has constant rate, and in particular the rate
> `ρ(𝒞) := k/|ℒ|` is one of `{1/2, 1/4, 1/8, 1/16}`. For a given `ε*`, say `ε* = 2^{−128}`,
> determine the largest `δ*_𝒞 ∈ [0,1]` such that `ε_mca(𝒞, δ*_𝒞) ≤ ε*`, assuming `|𝔽|` is
> sufficiently large so that such a `δ*_𝒞` exists."*

> **The grand list decoding challenge.** *"We are given a Reed–Solomon code `𝒞` as in the grand MCA
> challenge. For a given `ε*`, say `ε* = 2^{−128}`, and a constant `m`, determine the largest
> `δ*_𝒞 ∈ [0,1]` such that `|Λ(𝒞^{≡m}, δ*_𝒞)| ≤ ε* · |𝔽|`, assuming `|𝔽|` is sufficiently large so
> that such a `δ*_𝒞` exists."*

Four things the source settles:

- **They are two challenges, and their equivalence is open**: *"One might hope that … a good list
  decoding bound implies a good MCA bound, so that both our grand challenges collapse to one. **While
  this is currently an open problem**…"* The corpus works the **list-decoding** one.
- **Combinatorial, not algorithmic**: *"We stress that we do not need an efficient list decoding
  algorithm; we are only interested in the value of `δ*_𝒞`."* — the Cheng–Wan caution banked earlier
  was correct, and is now sourced.
- **Four rates**, `{1/2, 1/4, 1/8, 1/16}`, not one. The corpus's `ρ = 1/16` item is on-target.
- **The regime**: `ℒ` smooth (multiplicative subgroup, 2-power size), `k ≤ 2^{40}`, `|𝔽| < 2^{256}`.

**RESOLVING IS TWO-SIDED**, stated in the paper for each box:

> *"Resolving the challenge for a code `𝒞`, an `m`, and an `ε*`, requires specifying a `δ*_𝒞 ∈ [0,1]`
> along with a proof that for all `δ > δ*_𝒞` we have `|Λ(𝒞^{≡m}, δ*_𝒞)| > ε* · |𝔽|`."*

*(The subscript in the displayed inequality reads `δ*_𝒞` where the quantified `δ` is plainly meant —
an apparent typo; the sensible reading, and the one used below, is `|Λ(𝒞^{≡m}, δ)| > ε*·|𝔽|` for all
`δ > δ*_𝒞`.)*

> **So a resolution is a NUMBER plus TWO PROOFS: an upper bound at `δ*_𝒞`, and a lower bound
> (a construction) at every `δ` above it.** Since `Λ` depends on `δ` only through `⌊δn⌋` and is
> monotone, the second reduces to a single grid point: **`Λ` must exceed budget at `j* + 1` where
> `j* = δ*_𝒞·n`.**

## 3. The instance, and exactly what we hold

At `n = 2^{20}`, `ρ = 1/2`, `k = 2^{19}`, `|𝔽| < 2^{256}`, `ε* = 2^{−128}`, budget `ε*|𝔽| = 2^{128}`:

| statement | status |
|---|---|
| `δ*_𝒞 ≥ J(δ_min) = 0.2928932` | **proved** (classical Johnson; lists are `poly(n) ≪ 2^{128}` below it) |
| `δ*_𝒞 < δ_{512} = 522240/2^{20} = 0.498046875` | **proved** by the coset construction: `C(255,128) = 2^{250.68} > 2^{128}` |
| `Λ ≤ 2^{128}` at `δ_{256} = 520192/2^{20}` | **open** — the program's upper-bound half |
| `Λ > 2^{128}` at `j = 520193` | **open, and we have no construction** |

> **SUPERSEDED (same day) by `ORCH_the_construction_half.md`: obligation (B) needs no construction.**
> `Λ ≥ E_f[·] = C(n,j)/|𝔽|^q` gives `Λ(520193/2^{20}) ≥ 2^{199.5} > 2^{128}` outright, so the window
> below collapses from `2048` grid points to ONE: **`δ*_𝒞 = 520192/2^{20}` iff `Λ(520192) ≤ 2^{128}`**
> (and only for `|𝔽| > 2^{255.9647}`; below that the claim is refuted by the same count). The
> paragraph below records the position before that argument was found.

> **THE POSITION AS OF THE SOURCE READ: `δ*_𝒞 ∈ [0.2928932, 0.498046875)`, and the corpus's `δ* = 520192/2^{20}` is
> a conjecture that is NOT currently resolvable — because resolving it needs a construction one grid
> point above, at `j = 520193`, and the coset staircase's next step is `2048` grid points further
> on, at `522240`.**

This is the sharpest correction the source read produces, and it is against our own headline number.
The coset family only produces steps at `δ_u = 1 − ρ − 1/u` for **dyadic** `u` (forced: `ℒ`'s
subgroups are 2-power), so it is silent on the `2047` radii strictly between `520192` and `522240`.
Consequently:

> **`δ*_𝒞` is pinned to the window `[δ_{256}, δ_{512})`, and determining it exactly means deciding
> `Λ ≷ 2^{128}` at `2048` consecutive grid points.** `δ* = δ_{256}` iff *something* beats budget at
> `520193`; otherwise `δ*` sits higher in the window. **We do not currently know which.**

## 4. The proof list — what would close each half

**(A) The upper bound at the eventual `j*`.** `Λ(𝒞, j*/n) ≤ 2^{128}`, a max over *all* `f ∈ 𝔽ⁿ`.
Our route decomposes it:

- **(A1) Extremality** — that the max over `f` is attained on the coset/class family. Partially
  addressed: the condition-spectrum round showed the one competing mechanism (multiplicative words)
  **dies at `q = 2`**, measured char-free at `n = 8`; the general statement ("one flat direction per
  word") is unproved.
- **(A2) The count, given (A1)** — base `C(127,64) = 2^{123.18}` against budget `2^{128}`, slack
  `4.82` bits, so the whole obligation is **sporadic inflation**: `X_p < ≈ 2^{18.7}` for **every**
  admissible prime. This is the quantifier barrier — the mean disposes of all but `2^{184}` primes
  and cannot cross `∀`; the residue is per-prime. Current best per-prime handle: `X_p ≤ √Q_p`, whose
  method floors at `3^m/√p = 2^{75.12}`, **56.4 bits short**.

**(B) The lower bound at `j* + 1`.** A single word with more than `2^{128}` codewords in its ball.
**This is a construction problem, and it is the half we have been neglecting.** Two shapes:
either a finer-than-dyadic family (nothing known — smoothness forces dyadic), or a proof that no
construction exists at `520193`, which would *raise* `δ*` and move the target.

**(C) Scope beyond our instance.** Two gaps we do not currently address at all:
- **Interleaving `m ≥ 2`.** The challenge is stated for `𝒞^{≡m}` with `m` a constant; everything we
  compute is `m = 1`. Definition 2.9 is **[unread]** — I do not know how `Λ(𝒞^{≡m}, δ)` relates to
  `Λ(𝒞, δ)`, and will not guess.
- **The other three rates.** See §5.

## 5. A concrete deliverable: brackets for all four rates

The coset family gives `Λ_u ≈ 2^{(u/2)H(ρ)}`, so the budget crossing is at `u_c ≈ 256/H(ρ)`, and the
binding dyadic step is `u* = 2^{⌊log₂ u_c⌋}`:

| `ρ` | `H(ρ)` | `u_c` | `u*` | predicted bracket for `δ*_𝒞` |
|---|---|---|---|---|
| `1/2` | `1.0000` | `256` | `256` | `[0.49609375, 0.498046875)` |
| `1/4` | `0.8113` | `315.6` | `256` | `[0.74609375, 0.748046875)` |
| `1/8` | `0.5436` | `470.9` | `256` | `[0.87109375, 0.873046875)` |
| `1/16` | `0.3373` | `759.1` | `512` | `[0.935546875, 0.9365234375)` |

**[verify]** — and flagged as *prediction*, with the same two-sided caveat as §3: each bracket's
lower endpoint is a conjecture whose resolution needs a construction one grid point above it. *(The
entropy estimate is coarse; at `ρ = 1/2` the exact binomial put the continuum crossing at `u_c = 268`
against the entropy estimate's `256` — same dyadic floor, but the margin is thin at `ρ = 1/4` and
`1/8`, where `u_c` sits close to `256` and the exact binomial should be computed before these are
used.)*

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. The problem is restated from source and one of our own headline
claims is downgraded.

Owned this round: the **verbatim statement of both challenges** with `Λ` as a max over all words,
the separateness of MCA and list-decoding (their collapse **open, per the source**), the
combinatorial-not-algorithmic stipulation, and the four-rate scope; the **two-sided reading of
"resolving"** and its reduction to a single grid point above `δ*`; the **downgrade of
`δ* = 520192/2^{20}` from claim to conjecture-in-a-window**, because no construction exists at
`j = 520193` and the staircase's next step is `2048` points away — so what is proved is the bracket
`[0.29289, 0.498047)`; the **decomposition of the upper half** into extremality (A1) and sporadic
inflation (A2) with the current `56.4`-bit shortfall named; the identification of **(B), the
construction half, as the neglected one**; and the **four-rate bracket table**.

**Not claimed:** anything about `𝒞^{≡m}` for `m ≥ 2` (Definition 2.9 **[unread]**); the `ρ ≠ 1/2`
brackets beyond a coarse entropy estimate; and the `[verify]` arithmetic.

**Next, and it changes the program's balance:** the construction half (B) has had almost none of our
effort, and it is exactly half of what "resolving" means. A single word beating `2^{128}` at
`520193` would resolve the instance outright given (A); a proof that none exists moves `δ*` up and
re-aims everything. **That question is finite, structural, and currently unexamined.**
