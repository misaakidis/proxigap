# PRIZE ROUND 592 — THE TWO-VALUATION FRAME: lift the domain to a FREE variable and rigidity is trivial by the STRONG ANTI-CHAIN (all columns positive, the minimal depth uniquely attained); the ENTIRE theorem is one fold relation `(1−Q)^h = −1` — the signs are not data, they are the fold's MONODROMY; pair-freeness IS the rung-1 singleton-column condition; the lift tower is the iteration `Q ↦ 2Q − Q²` (the multiplicative formal group's doubling, whose mod-2 shadow is Frobenius); and the pure depth-arithmetic form of the pair

**2026-08-27. Symbolic round, reframed to the requested toolkit and nothing else: 2-adic
ultrametric, strong anti-chain, digits, the split.** No Newton identities, no norms, no
cyclotomic weights, no counting. The move is a LIFT: replace the domain relation by a free
variable, observe that upstairs the theorem is free — the whole campaign is the study of a
single fold — and check that the lift is exactly compatible with the Merkle tower. Everything
here is an identity or an ultrametric one-liner; the one measured citation (R586's witness) is
used only to kill a naive law honestly.

---

## 1. THE FREE LIFT — rigidity costs nothing upstairs `[P]`

Write every point positionally, `U = \{ζ^{y_i}\}` with distinct lifted addresses
`y_i ∈ [0, n) ⊂ ℤ` (a minus sign is `ζ^{y±h}` — **the signs are absorbed into positions**).
Lift `ζ` to a free variable: `F̃(t, Q) = ∏_i (1 + t(1−Q)^{y_i})`, so
`ẽ_j = Σ_{|A|=j} (1−Q)^{ΣA}` with **all coefficients `+1`** and term-depths (in the
`(1−Q)`-adic valuation) the integer `j`-subset sums. The minimal depth is attained by exactly
one subset — the `j` smallest addresses — so by the strong anti-chain:

> ### `ẽ_j ≠ 0` always, with `v_{1−Q}(ẽ_j) =` (sum of the `j` smallest addresses), the minimum **uniquely** attained. **Upstairs there are no signs, no cancellations, and rigidity is free.**

## 2. THE FOLD IS THE WHOLE PROBLEM `[P]`

The domain imposes exactly one relation: `(1−Q)^h = −1` — the antipode. Specializing `Q ↦ q`
folds the depth lattice `ℤ` onto `ℤ/h` in **columns** `r + hℤ`, stacking floors with
**alternating signs**. Three immediate consequences:

- **Signs are monodromy.** The `±` word of a configuration is not extra data upstairs; it is
  which floor each point's address occupies. (R575's "odd sector = monodromy of the antipodal
  double cover", now literal.)
- **Pair-freeness is the rung-1 anti-chain hypothesis.** At `j = 1` a column holds the two
  addresses `\{r, r+h\}` — an antipodal cell. Pair-free ⟺ **every rung-1 column is a
  singleton** ⟺ no cancellation is possible ⟺ `e₁ ≠ 0`: rung 1 re-proved in one line, and the
  theorem's hypothesis identified as a column condition.
- **The theorem, in frame form:** rigidity ⟺ *for each `j ≤ m`, some column's alternating
  floor-stack survives* — **the strong anti-chain of the subset-sum valuation survives the
  fold.** The unique extreme term of §1 lands in one column; vanishing would require the floors
  above it to cancel an uncancellable `+1` — every digit condition of R588–R590 is a shadow of
  this single fight, and the Boolean family `𝔅` is precisely a support whose columns all admit
  mod-2 balance.

## 3. THE LIFT TOWER — the Merkle tree upstairs `[P]`

Split addresses by parity and set `Q' := 2Q − Q²`, so `1−Q' = (1−Q)²`. Then

> ### `F̃(t, Q) = F̃_A(t, Q') · F̃_B(t(1−Q), Q')` — the merge formula holds **verbatim in the lift**, with child variable `Q'`; the fold relation descends (`(1−Q)^h = −1 ⟺ (1−Q')^{h/2} = −1`); and the level map is the iteration of `[2](Q) = 2Q − Q²`, **the doubling of the multiplicative formal group**, whose mod-2 shadow `Q ↦ Q²` is Frobenius (R589 §2).

So the two-valuation frame is exactly compatible with the Merkle tower: every node carries a
free anti-chain (§1) and a fold (§2); the induction's entire content is **fold-survival at one
merge given fold-survival at the children** — no other structure exists in the problem.

## 4. The pair in pure depth arithmetic `[P for the conditions; the law is the target]`

Ultrametrically, a two-term sum vanishes only at equal depths, so joint vanishing at rung 3
forces the **exact depth coincidences** (all depths `v'` at the child level, `d_i := v'(e_i)`):

> ### `d₃(A) = d₁(A) + d₂(B)` and `d₃(B) = d₂(A) + d₁(B)`, hence `d₃(A) + d₃(B) = (d₁+d₂)(A) + (d₁+d₂)(B)`.

A universal strict inequality `d₃ ≶ d₁ + d₂` would therefore close rung 3 outright — and is
**false in both directions** (R586's witness: child `A` has `3 < 5`, child `B` has `8 > 4`;
recorded honestly). But the depth vectors themselves **recurse along the tree**, exactly:

- `d₁(U) = 2\min(d₁(A), d₁(B)) + [tie]` — and since rung-1 coordinates are `0, ±1`, `d₁` is the
  **TieMin of the occupancy tree alone**: sign-free, support-only. (Corollary: at the horizon
  `d₁ = h−1` exactly, for every word.)
- `d₂(U) = 2\min(v'(X₂),\ d₁(A)+d₁(B)) + [tie]` with `v'(X₂) = \min(d₂(A), d₂(B))` unless tied —
  one uncertainty bit per level.
- `d₃(U)` likewise through the bracket depths, whose generic values are the displayed sums.

> ### **The open target, in the frame's own language — THE DEPTH LAW:** characterize the triples `(d₁, d₂, d₃)` reachable by this recursion from leaf values, and show the reachable set avoids the coincidence pair. Rigidity at rung 3 is a statement about a **three-track TieMin recursion with a finite uncertainty alphabet** — no counting anywhere in its formulation.

## 5. What the frame removes, and where the old routes sit

Newton, norms, orbit walls, families, carries: none appear above. R588's digits are the fold's
cancellation depths read one at a time; R589's window ring is the fold mod 2; R590's family is a
support whose columns balance mod 2; R591's seam equation is the coincidence system of §4 in
coefficient (rather than depth) form. The frame keeps their content and discards their case
structure.

## 6. Fences

§1–§3 are identities and one-line ultrametric arguments, proved as stated (the lift depends on
the choice of representatives `[0, n)`; different choices differ by fold moves and change
nothing). §4's coincidence conditions are proved; the depth law is **open** — it is the theorem,
in its purest form so far. The witness citation is a measurement from R586, used only
negatively. No experiments were run. Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 7. Next

**(a)** The depth law: work out the reachable set of the three-track recursion — the leaf
alphabet is tiny (`d_i ∈ \{0, ∞\}`-type), each level applies TieMin with at most two tie bits,
and the coincidence pair is a linear condition on the tracks; decide whether reachability is a
finite-automaton question (this is R589 §5's automaticity, now about depths rather than
supports — a *much* smaller state space); **(b)** fold-survival at the extreme column: the
column above the unique minimal term is itself a lifted object at scale `h` — iterate §1's lift
on it (the self-similar second scale); **(c)** re-prove B185 (the horizon) inside the frame — the
horizon is the unique support with all rung-1 columns singleton *and* full, and `d₁ = h−1`
suggests the frame sees it sharply.
