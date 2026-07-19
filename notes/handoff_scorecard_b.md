# Scorecard: the 2026-07-19 handoff's direction (b), after 16 rounds

*2026-07-20. Assessment of `HANDOFF_2026-07-19.md` §10(b) against what
execution actually found (`fold_moment_recursion.md`). Written in 680
vocabulary per `../map_680.md`.*

## 1. What the handoff got right

| Claim (§10(b)) | Verdict |
|---|---|
| Power sums of `M ⊆ μ_n` split along the fold into even/odd parts on `μ_{n/2}` | **Right**, and sharper than stated: the split is by **parity of exponent**, exact, and the even layer is *literally the seed* at `w/2`. Verified 48/48. |
| `log n` rungs reduce `w = Θ(n)` to `w = O(1)`, which is closed | **Right**, and better than they knew: the `2^κ` per rung is **pure diagonal bookkeeping, loss-free** — the tower reproduces `n^κ` exactly. |
| "`w` must halve; `4 → 2` is the native test, **not** `3`" | **Right, and load-bearing.** This is the single most valuable line in §10. It pre-empted a wasted M4 `w=3` detour. |
| Rank (b) first | **Defensible.** It produced more structure than any other direction would have — five new results plus three retractions. |
| The fold is "the protocol's own structure becoming the proof" | **Right in form**: the fold *is* 680's interleaving (Def. 2.13) run in reverse — the parity split is the `s=2` interleaving identity at the moment level. |

## 2. Where we diverge

### 2.1 The central error: "it says nothing about moments" — **wrong**

§10(b) rests on: *"The fold-blindness no-go was proved for the Stepanov/curve
degree-reduction route; it says nothing about moments … the old `fold_descent`
failure was the ℓ∞ product bound, **a different object**."*

Round 14 refutes the analytic half. Writing `a = εr` and resumming,

    h_{u,t} = P(t)   exactly (verified to 8·10⁻¹⁵),

i.e. **the fold split, on the character side, is nothing but the
re-coordinatisation of the frequency vector `t` by parity of exponent.**
`Σ_{u,t}|h|^{2κ} = Σ_t|P(t)|^{2κ} = p^w R_κ`. So `fold_descent.md`'s conclusion —
*"at the character level the fold is not new … any gain must be combinatorial /
inductive"* — **transfers verbatim to the moment object.**

> The moment object is **not** analytically different from `Λ_max`. It is only
> **combinatorially** different. §10(b)'s framing of (b) as a fresh analytic
> route is wrong; its combinatorial content survives intact.

### 2.2 "Cheap to falsify" — wrong, and this one cost real time

The ranking justified (b) as *"untested, cheap to falsify."* Cheap to **run**,
yes. Cheap to **falsify**, no:

- `slack = 1` is a **tautology in both extreme regimes** — deep-diagonal
  (`R=D` both sides) and deep-gas (`R=N` both sides). Every corner value is
  vacuous.
- The informative band is the **crossover**, which requires `w = Θ(n)`, where
  tabulation costs `p^{Θ(n)}` and enumeration `n^{Θ(n)}`. **Not reachable.**
- Consequence: **2 of 13 measurement rounds were tautologies I nearly reported
  as results** (round 1 diagonal-side, round 8 gas-side).

### 2.3 The specified first experiment is degenerate as written

§10(b): *"measure whether `R_κ(w=4, μ_n)` is controlled by products of
`R_κ(w=2, μ_{n/2})` at boundary shape."* Run verbatim (round 1) this returns
`ρ ∈ [1.016, 1.234] → 1` — beautiful and **meaningless**: at `κ=3, w=4` the
system is over-determined, `R = D` exactly, independent of `p`. Boundary+gas at
`w=4` needs `κ ≈ n ≈ √p`, which is unreachable.

### 2.4 Two structural facts §10(b) missed

- **Shape is not preserved.** The rung sends `(w,n) → (w/2, n/2)` but leaves `κ`
  alone, so `κ/n` **doubles every rung**. This determines where the tower lives
  and was invisible in the handoff's formulation.
- **The recursion's form is simpler than stated.** Not
  `C^κ·(combinations of R_{κ'})` — a *single* rung, factor `2^κ`, and that
  factor is bookkeeping, not loss. The entire content is one constant.

### 2.5 Credit correction — one of "my" theorems was already in the repo

I reported "Newton triviality" (`w ≥ κ ⟹ R_κ = D` exactly) as a new theorem. The
underlying fact — `E_w` injective on `m`-subsets for `m ≤ w` — is **already
machine-checked**: `Proxigap/FiberInjective.lean:41`, `card_fiber_le_one
(hmw : m ≤ w)`. What is new is only its *moment-object form* and its use as the
diagnostic that explains round 1. **I should have grepped before claiming it.**

## 3. Net verdict on the handoff agent

**Directionally excellent, analytically over-optimistic.** It picked the right
target, gave the one tactical instruction that mattered (`4→2`, not `3`), and
its tower arithmetic was correct. It was wrong about *why* (b) was promising —
it believed the moment object escaped the fold's analytic triviality, and it
does not — and wrong about falsifiability, which is a planning error, not a
mathematical one.

Amend §5 (dead routes) rather than contradict it: *Stepanov-on-the-fold* stays
dead; the **moment**-level fold is alive but **only combinatorially**.

## 4. What this means for the 680 challenges

*Vocabulary per `map_680.md`.*

### 4.1 Grand list decoding challenge (680 p. 5)

`|Λ(𝒞^{≡m},δ)| ≤ ε*·|𝔽|`. Status is **unchanged**: [proved] for all `δ < J`
and every `m` (`listChallenge_holds_interleaved`); **open above Johnson**.
Direction (b) is the `w`-growth layer of the route to the above-Johnson case on
smooth domains. **No challenge moved.**

What *did* move is the **shape of the remaining obstruction**:

| before | after |
|---|---|
| "does a per-rung moment recursion exist?" | it exists, is exact, and is loss-free at the diagonal |
| "is the per-rung constant bounded?" | `ρ = θ(1+δ_D) + (1−θ)(2^κ/p^ω)(1+δ_N)`, a convex combination of the two envelope branches; `δ_D` **is** the diagonal ratio |
| — | reduces to **one one-sided bound**: `E[S | non-diagonal] ≤ (1+o(1))4^κ/p^ω` |
| — | that bound is a **Littlewood–Offord** concentration statement, measured `≤ 0` at 10/10 points |

### 4.2 ε_mca and line-decodable (Def. 4.21 / Thm. 4.22)

**Untouched.** (b) sits strictly upstream: a list bound above Johnson feeds `α`
in line-decodable `(δ,α,β)`, which gives `ε_mca ≤ α/|𝔽|` via the existing Lean
bridge (`LineDecoding.lean`). Nothing in 16 rounds changes that seam.

### 4.3 The fold in 680 terms

`map_680.md` §B already records the fold as **IRS / interleaving (Def. 2.13) run
in reverse**. The parity split is exactly that identity at the moment level, so
the result belongs in the interleaving column, not as a new object. **Use 680's
"interleaving/fold" vocabulary for it, not "rung".**

### 4.4 Holes untouched

Nothing here touches §C: subspace designs (Thms 2.18, 3.4, 4.13–4.15), random
evaluation domains (Thm 3.6, 4.15), Thm 5.1 [GCXK25] list→MCA, Thm 4.18 [CS25],
or Def. 2.14 admissibility.

### 4.5 Downstream confirmation

ePrint 2026/391 (`scan_2026_391.md`) independently confirms the direction of
travel: protocol papers consume `|Λ(C,δ)|` and `ε_mca` as **black-box inputs**.
Any above-Johnson list bound we prove **feeds their parameter slots**; we are
upstream, and there is no conflict.

## 5. [SETTLED — see `dictionary_m_w_delta_rho.md`] The dictionary question

**Resolved, and my guess was wrong.** `core_object.md` gives `w = m − k`, not
`w = n − k`. Hence `κ ≤ w ⟺ k ≤ 0`: **Newton triviality never bites**, and the
"high rate `δ < ρ`" speculation below is **WITHDRAWN**. The correct dictionary is
`m = κ = (1−δ)n` and `w/n = capacity − δ` (the gap to capacity). Bonus: the
diagonal/gas crossover sits at `capacity − δ_× = ρ(1−ln ρ)/ln q`, which
reproduces the conjectured reserve `H₂(ρ)/log₂ q` to within 2% at ρ = 1/8.

*Original (wrong) text retained below for the record:*

## 5-bis. One dictionary question the next session should settle

Newton triviality bites at `κ ≤ w`. If `κ = m` (agreement size) and `w = n−k`,
then `κ ≤ w ⟺ δ ≥ ρ` — which would place all of (V)'s content at **`δ < ρ`,
i.e. high rate**. That is a strong claim about which rates matter, and **I have
not verified the `m ↔ δ`, `w ↔ ρ` dictionary against the repo's actual
reduction.** Worth settling before any outreach draft quotes a rate range: check
`boneh_to_gram.md` B0–B6 and `lines_above_johnson.md`.
