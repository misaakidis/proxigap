# PRIZE ROUND 582 — INDEX 3 CLOSED AT THE HORIZON, every conductor: the constant coefficient of `e_3` is a sum of `(h−1)(h−2)/6` signs, so its PARITY is word-independent, and that count is ODD. Plus the structural correction that runs through this whole arc: **the FOLD destroys, the SPLIT preserves** — every fold-based attempt had to fail — and the terminology fix (level / rung / index)

**2026-08-27. Horizon route, R573–R581 continued.** Two things here. First a closure: at the
horizon, `e_3(U) ≠ 0` at every conductor, proved. Second — and more useful for everything that
follows — the reason the arc's earlier attempts kept failing, which is structural and was
measurable all along: the fold and the split are *different recursions on the same tree*, and only
one of them keeps the information the proof needs. Verification:
`experiments/r582_{coordinates,parity,proof,leaf_structure,brackets}.py`.

---

## 1. Terminology, fixed `[bookkeeping]`

Three distinct things had been sharing one word. Fixed here and used consistently from now on:

| term | meaning |
|---|---|
| **level** | fold depth in the tower `μ_n → μ_{n/2} → …`; changes every step |
| **rung `a`** | the ledger's `a` (CHAIN §0.3, `s = κ + a`): the **gap**, `a−1` vanishing readouts then a nonzero one. **Invariant under the fold** |
| **index `j`** | which coefficient of the locator; where a gap may start |

Earlier rounds in this arc said "rung `j`" for **index** `j`. That was wrong and is corrected here.
The rung is the excess agreement `s − κ` — how much coincidence a witness claims — and it appears
as a gap because each excess coincidence is one algebraic condition on the error support.

## 2. THE STRUCTURAL POINT: the SQUARING MAP destroys, the EVEN/ODD SPLITS preserve `[P; and it explains the whole arc]`

**Correction, owned:** an earlier draft of this section said "the fold destroys". The word *fold*
carries two meanings in this program and the draft conflated them. Three maps, kept apart:

- **The squaring map** `z ↦ z²` — the antipodal quotient, L2's fold (B163), the map whose fibre is
  a `μ_2`-torsor (B149(iii)). Siblings merge and **one bit dies**. At the horizon this is total:
  R579 measured that all `2^h` sign words square to the **same** object, `1 − t^{2h}`.
- **The FRI fold** — the even/odd split of the locator, `V(x) = A_e(x²) + x·A_o(x²)`, which
  **halves the degree**. This is the fold of the ledger's gap telescoping (CHAIN §1964:
  *"transfers the whole gap onto the shared half-length locator"*). It is
  **information-preserving**: `V` reconstructs from `A_e, A_o`.
- **The word split** — even/odd index parity of the sign word, `T(W) = T(W_even) + ζ·T(W_odd)`.
  Also **information-preserving**; an FFT butterfly, not a hash.

> ### Every attempt in this arc that reasoned through the **squaring map** failed, and had to: at the horizon it erases precisely the object being decoded. The proofs went through the moment an **even/odd split** was used instead. The squaring map is what makes rigidity *necessary* — it is the quotient a verifier's fold takes — while the splits are what can *prove* it.

Note which side the telescope is on: the ledger's telescoping fold **halves the mass**, so it is
the degree-halving even/odd split, not the squaring map. That is the information-preserving one —
which is what the gap telescoping needs in order to bind, and is worth re-auditing now that the two
maps are known to have shared a name.

## 3. THE THEOREM `[P; verified]`

> ### At the horizon (`m = n/2`, one point per antipodal pair), **`e_3(U) ≠ 0` for every conductor `n = 2^k`, `k ≥ 3`.**

**Proof.** Write `e_3(U) = Σ_{a<b<c<h} ε_aε_bε_c·ζ^{a+b+c}` and reduce with `ζ^{s+h} = −ζ^s`.

1. Since `3 ≤ a+b+c ≤ 3h−6`, the only sums reaching the **constant coefficient** are `a+b+c = 2h`
   (sign `+`) and `a+b+c = h` (sign `−`).
2. So `δ_0` is a sum of `N_h + N_{2h}` terms, each `±1`, whence
   > ### `δ_0 ≡ N_h + N_{2h} (mod 2)` — **independent of the word.** The signs, which defeated depths, defects, matchings and B172, cannot change a parity.
3. The reflection `a ↦ h−1−a` gives `N_{2h} = N_{h−3}`, and counting 3-subsets by sum,
   > ### `N_h + N_{2h} = (h−1)(h−2)/6 = C(h,3)/h`.
4. For `h = 2^k` this is `(2^k−1)(2^{k−1}−1)/3` — a product of two **odd** numbers divided by the
   odd number 3, hence **odd**.
5. So `δ_0` is odd, hence nonzero, hence `e_3(U) ≠ 0`. ∎

**Verified**: `δ_0` odd for all 16 / 256 / 65,536 words at `h = 4, 8, 16`; every coordinate of
`e_3` (not merely the constant one) nonzero at those scales; the closed form matches the direct
counts and stays odd through `k = 19`.

*Index 1 and index 2 were already closed at the horizon by the split alone (R581): index 1 because
the halves are independent, index 2 because one bracket is a bare product.*

## 4. Why the recursion cannot finish index 3 alone `[M]`

The triples distribute **perfectly uniformly** across coordinates — `C(h,3)/h` each:

| `h` | contributions per coordinate |
|---|---|
| 4 | **1** (a bare product) |
| 8 | 7 |
| 16 | 35 |
| 32 | 155 |

At `h = 4` every leaf is a single `±1`, so the split alone certifies it — that is the base case, and
it is genuinely counting-free. From `h = 8` up, **no** coordinate is a bare product.

> ### Recursion **reduces**; it does not **decide**. It carries the question down to one integer and then has nothing further to split. "Is this integer nonzero" is not a recursive question.

Which is the honest accounting: the split turns a statement about `2^h` words into a statement about
one word-independent integer — that is the recursion doing all the work — and one line of parity
finishes it.

## 5. Fences

§1 is bookkeeping. §2's squaring-map measurement is R579's, exact; the claim that squaring-map
arguments *must* fail is proved only at the horizon (where that map is constant), not in general.
§2's identification of the ledger's telescoping fold with the degree-halving split is read off
CHAIN §1964's "half-length locator" and has **not** been re-derived here — it is the first thing
to audit (§6(d)). §3 is a
complete proof; steps 1–2 are exact, step 3's count is verified against direct enumeration at
`h ≤ 32` and follows from the standard 3-distinct-parts count, step 4 is arithmetic. **Scope: the
horizon only, index 3 only.** Interior masses have ternary rather than `±1` coefficients and both
triple-counts change; nothing here touches them. Indices `j ≥ 4` are not examined.

**The prize is not proved.**

## 6. Next

**(a)** the same constant-coefficient parity at interior mass — the method transfers verbatim, only
the two counts change; **(b)** indices `j ≥ 4` at the horizon by the same route; **(c)** whether
`C(h,j)/h` being odd is the general criterion, which would make the whole horizon fall to one
binomial parity; **(d)** audit the gap telescoping now that two maps are known to have shared the
name *fold* — does the gap transfer under the degree-halving split, and does each level bind?
