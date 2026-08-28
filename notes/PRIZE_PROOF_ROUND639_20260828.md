# THE PRIZE — ROUND 639 (2026-08-28, symbolic): THE ONE SIBLING SYSTEM — the node-injective ladder identifies R638's cross-carry census, the kill, and B172's mod-3 law as the FOUR FACES of the banked terminal system; balance laws; the cube stratum worked in closed form

**Script:** `experiments/r639_sibling.py` (all identities exact; 200/200 signed configs; 64/64
stratum-I pins). Symbolic round per instruction; every hand identity machine-checked.

---

## 1. The third derivation, and the ladder

B183(i)'s commitment split `T(U) = T(A) + ζ·T(B)` (`ζ² = ζ'` the half-conductor root; the
node-injective approach: rung 1 injective in two lines, rung 2 = a product in a domain) extends
to rung 3 verbatim — over the basis `{1, ζ}` of `ℤ[ζ_n]` on `ℤ[ζ']`:

> ### `e₃(U) = [e₃(A) + ζ'e₁(A)e₂(B)] + ζ·[e₂(A)e₁(B) + ζ'e₃(B)]`

so `e₃(U) = 0` ⟺ **(E₀)** `e₃(A) = −ζ'e₁(A)e₂(B)` ∧ **(O₀)** `ζ'e₃(B) = −e₂(A)e₁(B)` —
**exactly B170/B172's terminal system** (third derivation, after the sheet split ⟨R567⟩ and the
horizon fold B183(iii)/B180(ii); this one is three lines and manifestly tree-local and
`j`-uniform: for `j = 5, 7` the components are `Σ_{i even/odd} e_{j−i}(A)e_i(B)ζ'^{⌊i/2⌋}`,
same shape).

**The ladder** [assembly of banked pieces, stated once]: `Rigidity₃(n) ⟺ Rigidity₃(n/2) ∧
RES₃(n/2)`, where `RES₃` = insolubility of (E₀),(O₀) over pairs of nonempty pair-free
configurations. (One child empty ⟹ the recursion; edge masses die on rung 2 = B152/B183(iii);
this is the cascade B166/B167 executed at conductors 32, 64.)

## 2. THE FOUR FACES — one system, three campaigns

| face | object | status |
|---|---|---|
| mod 2 | **R638's cross-carry system** — the Boolean phase | census COMPLETE at `m ≤ 16`: combs + **five affine orbits** |
| mod 4, 2nd digit | the kill `E/2 ∉ im Φ` | exhaustively dead at `h ≤ 32` (R638) |
| mod 3 | **B172's incompatibility law** | measured jointly-empty, two scales; proof in progress (B173–174) |
| char 0 | safety itself (`RES₃`) | closed at conductors ≤ 64 (B166/167); open above |

The odd tower and the merge machine were the same attack at different primes; R638's census is
the same system's third prime-face. **New corollary (the pincer):** a char-0 solution of the
terminal system at any conductor must SIMULTANEOUSLY (i) reduce mod 2 into the both-proper
stratification — at `m = 16`, one of five affine orbits — and (ii) realize a joint mod-3 match,
measured empty (B172). The mod-3 law therefore acquires a **finite per-stratum attack surface**:
prove joint incompatibility on the signed lifts of the mod-2 orbits only, stratum by stratum,
instead of over all circular sheets at once.

## 3. Balance laws [P]

Multiplying (E₀)·(O₀): **`e₃(A)e₃(B) = e₁(A)e₂(A)·e₁(B)e₂(B)`** — the product of the
children's triple-digests equals the product of all four lower digests. Equivalently the node
ratios `ρ(X) := e₃(X)/(e₁(X)e₂(X))` satisfy **`ρ(A)·ρ(B) = 1`**, with
`ρ(A) = −ζ'·e₂(B)/e₂(A)`. Ultrametrically, the excesses `χ(X) := v(e₃(X)) − v(e₁(X))` cross:

> ### `χ(A) = v(e₂(B))` and `χ(B) = v(e₂(A))`

— each child's triple-excess equals the SIBLING's pair-depth, exactly, at `𝔮`. (The shared
carry's char-0 lift is B171's `R = e₂(A) + ζe₂(B)`; its `𝔮`-unit pin (B171.iii) has R638 §5's
`ε(E₂) = 1` as mod-2 shadow — consistent across both worlds.)

## 4. Two one-line theorems on the mod-2 face [P]

Both-proper, in the fold ring `𝔽₂[w̄]/w̄^m` (children `α = f_A`, `β = f_B`, `E₂ = e₂(A)+x̄e₂(B)`):

1. **Mixed parity is impossible.** If `|A|` odd (`α` a unit) and `|B|` even (`v(β) ≥ 1`):
   digit 0 of (E) gives `ε(E₂) = 0`, but (O) forces `v(σ̄₃β+β³) = v(β) = v(β)+v(E₂)`, i.e.
   `v(E₂) = 0`. Contradiction. ∎
2. **Both even ⟹ `|S| ≡ 2 (mod 4)`.** `ε(E₂) = 1` (depth-parity lemma, R638 §5) reads
   `C(|A|,2)+C(|B|,2) ≡ 1`; with `|A| = 2α'`, `|B| = 2β'` this is `α'+β' ≡ 1`, i.e.
   `|S| = 2(α'+β') ≡ 2 (mod 4)`. ∎ — the MASS SIEVE (B153/154) re-proved in one line on this
   face, and R638 §4's `|S| ≡ 2 (4)` debt discharged for every observed stratum. Open remainder:
   both-children-odd (empty in the census at `m ≤ 16`; no symbolic exclusion yet).

## 5. The cube stratum in closed form [P + verified 64/64]

The monomial-indicator sets (`f_A = x̄^ρw̄^k`) are the **translated subcubes** of the bit-lattice
— the strong-antichain objects. Their pair-digest is closed-form:

> ### `e₂(x̄^ρw̄^k) = Σ_{e ∈ bits(k)} x̄^{2^e+2ρ}·w̄^{2(k−2^e)}`

(only singleton symmetric differences survive mod 2; at `m = 16`, `k = 13`:
`e₂ = x̄^{8+2ρ}w̄^{10}` on the nose). Substituting into (E): the cube's own digest drops out to
depth 10 and the equation **pins the sibling's pair-digest to a unit**:

> ### `e₂(B) ≡ x̄^{2ρ−1}·τ̄^k (mod w̄^{m−k})`, `τ̄ = 1+x̄+x̄²`

forcing `ε(e₂(B)) = 1`, i.e. `|B| ≡ 2 (mod 4)`. Verified on all 64 stratum-I census members.
**The matching-precision stratification** now reads off R638's table: the constraint depth is
`2·min(v(α),v(β))` — the 256-orbit (`min = 1`) is pinned only to "`v(α)+v(β)` odd" (shallowest,
hence largest), the cube strata (`min = 8`) are pinned to full precision (deepest, hence
monomial-rigid, 32 each). The size gradient of the orbits IS the precision gradient.

## 6. What moved, honestly

New: the identification of the three campaigns' objects as faces of one system (§2, the pincer);
the balance/cross-valuation laws (§3); the two one-liners (§4); the subcube digest and sibling
pin (§5). Cross-validation, not new: the system itself (B170; B183(iii)); the mass sieve
(B153/154); the R-unit pin (B171.iii). The terminal statement is unchanged — **B172's mod-3 law**
— but its attack surface is now finite per conductor if the mod-2 classification (R638 §7's
corrected target) is proven conductor-uniform; and every symbolic tool of this round (pins,
balance, precision stratification) constrains both faces at once. No corrections this round;
sign conventions of (E₀),(O₀) machine-verified before use.
