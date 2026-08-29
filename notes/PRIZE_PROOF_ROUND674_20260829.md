# THE PRIZE — ROUND 674 (2026-08-29): **THE LIFTING OPERATOR IS THE KILL OPERATOR** — one node, one operator `Ψ`, two towers: the support lift and the sign kill are the same linear problem with different carries

**Symbolic round — no computations run** (per instruction). Everything below is hand-derived;
§6 lists the asserts owed. Continues the one-node/induction line (SYNTHESIS_THE_ONE_MERGE →
R673's verification → the profile-tower reformulation).

---

## 1. THE LIFT AT ONE NODE `[P]`

Build the configuration by revealing address bits from the coarse end. A point is
`a = a' + 2^k·α`; a triple's fine position is `σ + 2^k·[(α+β+γ+κ) mod 2]` where
`σ = (a'+b'+c') mod 2^k` and `κ = ⌊(a'+b'+c')/2^k⌋` is the **coarse overflow**. Requiring the
level-`(k+1)` triple-counts to be even (the level-`k` counts already are, by coherence) gives one
condition per cell:

> ### `Σ_p α_p·y^{p'}·e₂(S'∖p') = C`,  `C(σ) := #{triples with coarse sum in the middle band} mod 2`.

## 2. THE OPERATOR `[P]`

`e₂(S∖p) = e₂ + y^p e₁ + y^{2p}` (combinatorial, valid for multisets). Summing over the selected
positions, with `d = Σ_{selected} y^{p'}`, and using `Σy^{2p} = d²` (Frobenius) and
`Σy^{3p} = σ₃(d)`:

> ### **`L(d) = σ₃(d) + e₁·d² + e₂·d = Ψ(d)`** — the lifting operator **is** the mod-4 kill operator, with `e₁, e₂` those of the coarse (multi)set.

So the two towers of the program — the **support tower** (which supports satisfy the phase) and
the **precision tower** (which sign words survive mod 4) — are governed by **one operator**; only
the target differs (the middle-band carry `C` vs. the sign carry `F`). *One node, one operator.*

## 3. IMMEDIATE CONSEQUENCES `[P]`

- **`Ψ(e₁) = e₃`** (verified symbolically on `{0,1,2}`): at a coarse collision `e₁ ∈ ker Ψ` — the
  global bit-flip, the lift's free direction.
- **Movable points** (`e₂(S∖p) = 0`) are kernel elements; the banked **frozen-tower theorem**
  (≤ `j−1` movable points) therefore **bounds the builder's branching factor at a node**.
- **`ε ∘ Ψ = 0`** (banked: the phase forces `ε(e₁)+ε(e₂) = 1`), hence
  > ### the **middle-band parity is a lifting obstruction**: `ε(C) = 1` ⟹ the coarse collision does not lift.
- `im Ψ ⊆ (w^ν)`, `ν = min_p v(e₂(S∖p))` ⟹ `v(C) < ν` blocks the lift (the depth certificate).
- Every banked `Ψ`-theorem — the `ε`-theorem, the depth certificate, the `(1+i)` descent, the
  Artin–Schreier kernel and its valuation dichotomy, `codim ≥ 2` — **applies verbatim to the
  support tower**. Seven rounds of machinery transfer for free.

## 4. THE INDUCTION, IN FINAL FORM

> ### `menu(2g) = ⋃_{S' ∈ menu(g)} { lifts of S' }`, where the lifts are **∅ if `C ∉ im Ψ`, else a coset of `ker Ψ`** — so `|menu(2g)| = Σ_{solvable} 2^{dim ker Ψ}`.

Both factors are computable: solvability is a membership test with the certificates of §3;
branching is bounded by rigidity. The census growth law (4 → 40 → 656) should factor this way —
the cheapest decisive check.

## 5. WHY THIS IS THE RIGHT SHAPE

The builder pays at every level (a membership test per node); the verifier is owed one node (the
root certificate). Safety = the payment schedule cannot be met. And the two halves of the program
that always looked different — classify supports, then kill signs — are now one statement asked
twice: *is the carry in the image of `Ψ`?*

## 6. FENCES — asserts owed

(i) the lift identity `Ψ(d) = C` against direct level-`(k+1)` counts, `h = 16, 32`;
(ii) the middle-band carry's definition (the overflow convention is exactly where this program's
wrap-sign bugs have lived — check it first);
(iii) `Ψ(e₁) = e₃` in general; (iv) the census growth factorization of §4;
(v) multiset bookkeeping when the coarse projection has multiplicity 2 (the derivation covers it —
verify).

**Safety(3) is not proved; the prize is not proved.** New: the operator is one, the towers are two,
and the remaining question — *when is the carry in the image?* — is now asked once for both.
