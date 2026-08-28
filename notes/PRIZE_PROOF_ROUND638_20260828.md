# THE PRIZE — ROUND 638 (2026-08-28): THE CROSS-CARRY SYSTEM — the Merkle-node form of the Boolean phase; the COMPLETE census at conductor 32; THE PARITY DICHOTOMY IS FALSE (owned); safety exhaustively verified at h = 32; the fundamental safety chain in ultrametric coordinates

**Scripts:** `experiments/r638_census32.rs` (the 2^32 exhaustive census, Gray-code walk, ~5 s),
`experiments/r638_crosscarry.py` (theorem check, post-processing, all laws asserted).

---

## 1. THE CROSS-CARRY THEOREM [P]

Split the support by parity — the two children of the ball tree's root — and divide out
the parity: `A := S_e/2`, `B := (S_o−1)/2 ⊆ ℤ/m`, `m = h/2`. Work in the fold ring
`Ā = 𝔽₂[x̄]/(x̄^m+1) = 𝔽₂[w̄]/w̄^m`. Then, EXACTLY:

> **`e₃(S) ≡ 0 (mod 2)`  ⟺  `e₃(A) = x̄·f_A·e₂(B)` (E)  and  `x̄·e₃(B) = f_B·e₂(A)` (O).**

*Each child's triple-digest equals its own indicator times the SIBLING's pair-digest.*
No masses, no Newton, no carries: the Boolean phase is a pair of sibling equations at the
root, and the same split applies to each equation again — the condition is **tree-local**.

**Proof.** `A = sq(Ā) ⊕ x·sq(Ā)` as an `Ā`-module (`sq: x̄ ↦ x²`, injective ring hom;
even monomials are the squares). With `α = f_A`, `β = f_B`: `f = sq α + x·sq β`,
`e₂(S) = sq(E₂) + x·sq(αβ)` where `E₂ := e₂(A) + x̄e₂(B)`, and Girard mod 2
(`e₃ = σ₃f + f³ + fe₂`) splits into even part `σ̄₃α + α³ + αE₂` (the `x̄αβ²` cross terms
cancel) and odd part `x̄σ̄₃β + x̄β³ + βE₂` (the `α²β` terms cancel). Substituting Girard at
conductor `m` for `e₃(A)`, `e₃(B)` gives (E), (O). Verified against ALL supports at
h = 8, 16 and the full h = 32 census. ∎

Immediate consequences:
- **Rotation duality**: `S ↦ S+1` swaps (E) ↔ (O) (with `A' = B+1`, `B' = A`).
- **Elimination**: multiplying and adding kills `E₂`: `β·σ̄₃α·? — in set form:
  `f_B·e₃(A)·x̄^{-1}` and `f_A·e₃(B)`-cross identity; the coupling between the siblings
  is ONLY through `E₂`.
- **One-sided reductions** (= R637's descent, now with no mystery object):
  `B = ∅` ⟹ (E) is `e₃(A) = 0` — plain recursion to half conductor.
  `B = full` ⟹ (O) forces `C(|A|,2)` odd and digit-0 of (E) forces `C(|A|,3)` even, so
  **`|A| ≡ 2 (mod 4)`** [P, one line each]; (E) becomes `e₃(A) = x̄f_A w̄^{m−2}` — the
  "shifted target" of R637 is just (E) with a complete sibling, PLUS the inherited
  cardinality law. Testing shifted targets without the cardinality law is why R637 found
  they "don't inherit the dichotomy."

## 2. THE COMPLETE CENSUS AT CONDUCTOR 32 [MEASURED, exhaustive]

Gray-code walk over all `2^32` supports with incremental updates
(toggling `u`: `e₃ ^= x^u e₂`, `e₂ ^= x^u f`), 8 threads, ~5 s. Collected: every `S`
with `v(e₃(S)) ≥ h−2` (the four socle-2 targets at once — `e₃ = 0` plus the three
decorated targets a complete sibling induces one level down).

| h  | collisions (|S| ≥ 3) | one-sided (dichotomy-shaped) | both-proper |
|----|----------------------|------------------------------|-------------|
| 8  | 4                    | 4                            | 0           |
| 16 | 40                   | 40                           | 0           |
| 32 | **656**              | 272                          | **384**     |

The previously verified "habitat" (192 members) was less than a third of the truth.

## 3. THE PARITY DICHOTOMY IS FALSE — OWNED

R637's measured dichotomy and the operative handoff's THE TARGET
("every collision has a parity class empty or complete") are **refuted at h = 32**:
384 of 656 collisions have both parity classes proper. It held at `h ≤ 16` — and on the
old habitat — only for lack of room. Smallest counterexample:

> `S = {0,2,3,8,10,16,18,19,24,26}` = ball(0 mod 8) ∪ ball(2 mod 8) ∪ cherry{3,19}:
> `A = {0,1}+4ℤ` (`f_A = w̄^{13}`, a **monomial** = translated subcube of the bit-lattice),
> `B = {1,9}` (`f_B = x̄w̄^8`, a monomial).

The method-note warning ("beware small conductors") applied one level higher than we
believed. The census that settles it cost 5 seconds once the framing made it affordable.

**The 384 fall into FIVE affine orbits** under `s ↦ us+c` (u odd), with valuation pairs
`(v(f_A), v(f_B))` drawn from `{(1,4),(4,1),(8,13),(13,8)}`:

| orbit size | (v(f_A), v(f_B)) | shape (representative) |
|-----------|------------------|------------------------|
| 256 | (4,1)/(1,4) | 12-element child × adjacent pair `{σ,σ+1}` (`β = x̄^σw̄`); NOT affine ⟨3⟩-invariant |
| 32  | (13,8) | cube `w̄^{13}` × cherry `{σ,σ+8}`; `3S = S+d` |
| 32  | (8,13) | `2·(h=8 collision)` × cube `w̄^{13}`; `3S = S+d` |
| 32  | (13,8) | cube `w̄^{13}` × union of 5 cherries; `3S = S+d` |
| 32  | (13,8) | cube `w̄^{13}` × union of 7 cherries; `3S = S+d` |

`f_e·f_o = 0` holds on exactly one-sided ∪ cube×cherry strata (272+128 = 400) and fails
on the 256-orbit — resolving the measured 400/656.

## 4. SAFETY EXHAUSTIVELY VERIFIED AT h = 32; THE UNIFORM KILL ON BOTH-PROPER STRATA

**Every one of the 656 collisions is killed mod 4** (`E/2 ∉ im Φ|V_S`,
`Φ(P) = σ₃P + e₂P + fP²`): safety `e₃(U) ≢ 0 (mod 4)` holds for EVERY pair-free `U`
with `|S| ≥ 3` at conductor 32 — upgraded from habitat-verified to **exhaustive**.
(Correction en route: `E` must be computed in `ℤ[x]/(x^h+1)` — the wrap sign is
invisible mod 2 but flips digits mod 4; the first run of the kill test with `x^h = 1`
declared all of h = 16 unkilled and was wrong.)

**Uniform kill mechanism on the both-proper strata [P + measured]:** digit laws
`digit₀(Φ(P)) = ε(P)·(C(n,2)+n+1)` and, for `n ≡ 2 (4)`,
`digit₁(Φ(P)) = P₀·|S_o|(|S_e|+1)`, with `n = |S|`. Every both-proper member has
`|S| ≡ 2 (mod 4)` [measured, all 384] and both classes even-sized, hence
**`im Φ ⊆ (w²)` identically**; and `v(E/2) ≤ 1` on all 384 [measured]. Dead at the unit
or first digit — the same mechanism as R627's invariant-stratum kill. (The residual debt:
a digit formula proving `v(E/2) ≤ 1` and `|S| ≡ 2 (4)` on these strata.)

## 5. THE DEPTH-PARITY MATCHING LEMMA [P]

On any collision with both children nonempty of even size (`a := v(f_A) ≥ 1`,
`b := v(f_B) ≥ 1`): (E) forces `v(σ̄₃α + α³) = a`, hence **`E₂` is a unit**; writing
`α = w̄^a u`, `β = w̄^b v` and dividing, both equations compute `E₂`:
`τ̄^a·σ̄₃(u)/u ≡ E₂ (mod w̄^{2a})`, `x̄·τ̄^b·σ̄₃(v)/v ≡ E₂ (mod w̄^{2b})` (`τ̄ = σ̄₃(w̄)/w̄`).
Matching mod `w̄²` (cocycles `σ̄₃(u)/u ≡ 1 mod w̄²`; `τ̄^a ≡ 1+aw̄`; `x̄τ̄^b ≡ 1+(1+b)w̄`):

> **`v(f_A) + v(f_B)` is odd.**

Census: pairs (1,4),(4,1),(8,13),(13,8) — all odd sums. The matching continues to depth
`2·min(a,b)`: `x̄^{-1}τ̄^{a−b}` must be a coboundary `σ̄₃(g)/g` mod `w̄^{2min(a,b)}` — the
R627 unit-equation machinery now applied to the SIBLING PAIR; its graded fibers are the
sharpest tool pointed at the corrected target.

## 6. THE FUNDAMENTAL SAFETY CHAIN (ultrametric framing)

`R_𝔮` is a DVR: `v(w) = 1`, `v(2) = h`. Safety = `e₃(U) ≠ 0` ⟸ a certified nonzero
digit at bounded depth. The chain, with nothing else in it:

- **R1 (Boolean phase is tree-local).** Digits `[0,h)` of `e₃(U)` are word-free =
  `e₃(S)` mod 2. Its zero set — the collision variety — is cut out by the cross-carry
  sibling system, recursively down the ball tree (§1). The tree is the nested family of
  strong antichains (R335-B): each level's balls are pairwise disjoint, so the
  conditions at a level never interfere; all coupling is vertical, through `E₂`.
- **R2 (transversality of the half-target).** On the collision variety, digits `[h,2h)`
  are `E/2 + Φ(P)` with `P` the word vector. Requirement: `E/2 ∉ im Φ|V_S` — the fold
  differential's image (dim ≤ 8 effective mod `w^6`, R633) misses the target. Verified
  exhaustively at h ≤ 32; on both-proper strata it is the two-digit law of §4.
- **R3 (the strata stay classifiable).** R1's variety must remain a bounded list of
  affine strata per conductor (h ≤ 32: 0, 0, 5 both-proper orbits + the one-sided
  recursion), each handed to R2. This is the open half.

No archimedean input anywhere: two digit blocks and a tree recursion.

## 7. THE CORRECTED TARGET

> **THE CROSS-CARRY CLASSIFICATION.** Classify the both-proper solutions of
> `e₃(A) = x̄f_A e₂(B)`, `x̄e₃(B) = f_B e₂(A)` at every conductor — census: none at
> m ≤ 8, five affine orbits at m = 16 — and prove the two-digit kill law
> (`|S| ≡ 2 (4)`, `v(E/2) ≤ 1`) on them.

Attack: the depth-parity matching (§5) plus R627's coboundary fibers for which
`x̄^{-1}τ̄^{a−b}` classes are realizable, plus the correlation form of the carry
`e₂(X) = Σ_d x̄^d·sq(ρ(f_{X∩(X−d)}))` tying `E₂` to ball-tree autocorrelations.
h = 64 is out of exhaustive reach (2^64): the classification must become a theorem;
structured search (both children from the census-shaped families) is the probe.

## 8. CORRECTIONS LEDGER

1. **The parity dichotomy (R637 §3, HANDOFF §II) is FALSE** — refuted by the complete
   h = 32 census. Owned here; handoff amended in place.
2. **Kill-test sign bug** (this round, caught in-session): `E` mod 4 requires
   `x^h = −1`; the mod-2 layer masked it. Both this and (1) were caught by measurement,
   extending the arc's score: six of seven corrections caught by measurement.

## 9. OUTLOOK — the same fold on the per-prime side

The TIV constraint folds identically: a ternary `c` with `Σc_i g^i ≡ 0` splits as
`u(g²) + g·v(g²) = 0` with ternary halves — so admissibility recurses down the same
tower: `p` admissible at `(g, L)` ⟸ admissible at `(g², L/2)` and `g` avoids the finite
ratio locus `{−u/v}` of half-scale ternary pairs. No counting compression over CJLOSS is
claimed (the top-level ratio locus is `3^L`-sized); the gain is structural: a
deployed-prime verifier can walk the tower and LOCALIZE the level at which a TIV enters,
and the three exhibited witnesses (R632) should each have a well-defined entry level.
Unexplored.
