# PRIZE ROUND 597 — THE RANK-ONE MASTER IDENTITY: the four cross-products of the children's half-vectors form a 2×2 series matrix `R(u)` that is an OUTER PRODUCT (rank one, `det R ≡ 0`), and its entries are the FOUR BRACKET STREAMS OF ALL RUNGS AT ONCE — one determinant is the complete AIR system of the merge; seam death then pins an infinite ladder (`s₁ = −X₂·Y₂`, …) with a new computable depth condition; the 1-jet shadow: seam ⟺ anti-alignment of the WEIGHT-2 jet points `(λ, μ)`, forcing `e₁ | e₃` at BOTH children

**2026-08-27. Symbolic round, on "matrices, vertices, determinants, generating functions — use
the node merge machinery."** The determinant exists and it is bigger than R595's transfer
determinant: it binds every rung simultaneously. All stream identifications below were checked
coefficient-by-coefficient against the bracket forms (exact agreement at rungs 1–5).

---

## 1. THE MASTER IDENTITY `[P]`

Form the outer product of the two children's FRI half-vectors (odd child twisted):

> ### `R(u) := (A_A, B_A)ᵀ · (A_B(ζ'u), B_B(ζ'u)) = [[r, q], [p, s]]` — **rank one, `det R = rs − pq ≡ 0`** — and the four entries are the four bracket streams of **all** rungs:
> ### `r = (X₀, X₂, X₄, …)`, `p = (X₁, X₃, X₅, …)`, `q = (Y₁, Y₃, Y₅, …)`, `s = (Y₂, Y₄, …)` (coefficients in `u`; e.g. `[u]p = e₃(A) + ζ'e₁(A)e₂(B) = X₃`, `[u]q = e₂(A)e₁(B) + ζ'e₃(B) = Y₃`).

The parent's half-vector is `A_U = r + ζu·s`, `B_U = p + ζq` (R595 §1's transfer action), so
**every record of the parent, at every rung, is a coordinate of `R`** — and the single relation
`det R ≡ 0` is the complete quadratic constraint system tying all rungs together: the merge's
entire AIR, in one determinant.

## 2. What seam death forces through the determinant `[P]`

`[u^N](rs) = [u^N](pq)` for every `N`. At `N = 1`, with seam death (`p₁ = X₃ = 0`,
`q₁ = Y₃ = 0`) and `r₀ = 1`, `s₀ = Y₂`:

> ### `s₁ = −X₂·Y₂` — death of the rung-3 pair **pins the rung-4 cross** `s₁ = e₁(A)ζ'e₃(B) + e₃(A)e₁(B)` to minus the product of the two rung-2 brackets. In particular the **depth condition** `v(s₁) = v(X₂) + v(Y₂)` — and rung-2 depths are solved objects.

Iterating (`N = 2, 3, …`) pins the whole ladder: each higher cross-quantity is forced equal to
an explicit polynomial in lower brackets. R591 §4's "children are pinned" is the `N = 1` shadow;
the master identity mechanizes all of it. Every pinned equation is a new necessary condition
with computable 2-adic depth on one side.

## 3. The 1-jet shadow: weight-2 anti-alignment and forced divisibility `[P]`

At `u = 0` the rank-one structure reduces the seam to jet points. With
`λ(V) := e₂ + e₃/e₁` and `μ(V) := e₂ − e₃/e₁`:

> ### seam death ⟺ `λ(A) = −ζ'λ(B)` **and** `μ(A) = −ζ'μ(B)` — the children's jet points anti-align under the twist-swap. Both `λ` and `μ` are **weight-2 equivariants** (`λ(ζ'V) = ζ'²λ(V)`), so the condition is rotation-covariant, matching the pair's rotation involution exactly.

**Corollary (forced divisibility).** Anti-alignment makes both ratios integral: death requires
`e₁(A) | e₃(A)` **and** `e₁(B) | e₃(B)` in the ring — each child's binding readout must divide
its third record, with the quotients then forced to be `(−ζ'^{±1})·(the sibling's second
record)`. The measured deaths are exactly the cases where a quotient is a unit (monomial
partner, R595 §2); the monomial-shadow lemma covers part of the rest.

## 4. Assessment `[honest]`

The master identity does three things: it exhibits **the** determinant of the merge (all rungs,
one relation), it converts seam death into an infinite pinned ladder with computable depths, and
it compresses the seam to a two-scalar coincidence of weight-2 jet points. What it does not do:
exclude the coincidence. The open kernel, now in its most compressed form yet:

> ### the jet-point maps `V ↦ (λ(V), μ(V))` on pair-free configurations of masses `α, β ≥ 3` never satisfy `(λ, μ)(A) = −ζ'·(λ, μ)(B)` — an avoidance statement about two 2-adic images and the twist. Everything else about the merge is identities.

## 5. Fences

§1–§3 are proved as stated; stream identifications verified symbolically at rungs 1–5 against
R581/R586's bracket forms. §2's ladder is necessary-only. §3's divisibility corollary is exact;
its converse direction is not claimed. §4's avoidance statement is the seam lemma — open. No
experiments were run. Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** The depth side of §2: compute `v(X₂) + v(Y₂)` in closed form from the children's TieMin
data (both are solved rungs) and confront the two-term `s₁` — if the forced depth is unreachable
for `s₁` on a stratum, that stratum of the seam dies; **(b)** the jet-point images: constrain
`v(λ), v(μ)` for pair-free masses `≥ 3` via the convex bottoms (R593 §4) — the anti-alignment
forces four exact depth equalities, and the reachable-set question is R592 §4's depth law, now
for just two scalars; **(c)** the `N = 2` ladder rung as a second independent pinned condition
against the same jet points.
