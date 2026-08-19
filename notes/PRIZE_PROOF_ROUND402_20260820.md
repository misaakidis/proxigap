# THE PRIZE — ROUND 402 (analytic; the Keystone attacked — and half of it falls to one line): **the elegant solution exists and it is the norm identity `\;e(x)\,e(-x) = P(x^2)\;` — the fold norm form is literally the product of the word with its antipodal twist, so its vanishing AS A FUNCTION is a structural dichotomy: `\;P\big|_{μ_{128}} ≡ 0 \iff` **the support of `e` is pair-free** — the scheduled shape, characterized, not classified — and every pair-free dust word automatically has `128 + f^\ast ≥ 130` zeros (the adjacency is free), is DETERMINED in its coset by its support, and is over-determined `f^\ast`-fold (not `2`-fold: the rung grows with the grade); so **Case A of the Keystone reduces to a SUPPORT census — a set-family count in the machine's native currency, values eliminated** — with the ternary stratum already exact (R365's ladder); while Case B (`P ≢ 0`) is boxed into a corner: the nonzero norm form has reduced degree `≤ 127`, so `f^\ast + g^\ast ≤ 127`, forcing `f^\ast ≥ 3`, the honest polynomial factorizes `P = A^2·C·H` (joint cells are double roots, singles simple, `\deg H ≤ 125`), and every single sits on the zero locus of one nonzero function of degree `≤ 127`; the level-1 reformulation is equally clean — **a de-cohering word is a level-1 line whose certificate map meets the square-root parabola `γ^2 = y` in `≥ 130 - 2f^\ast` points beyond its `f^\ast` base points** — and the window-determined/de-cohering dichotomy is exactly the rank-0/rank-1 dichotomy of the symmetrized pencil `⟨w, \tilde w⟩`; the Keystone is now two sharper statements: (A) consistent pair-free supports number at most the ladder [reduced, set-currency, existence proved]; (B) case-B words are sporadic [open, constrained to a `≤127`-point locus]** — **(402-A, the dichotomy, proved)** `e(x)e(-x) = (e_e + xe_o)(e_e - xe_o)(x^2\text{-form}) = P(x^2)`: the function `P` on `μ_{128}` vanishes identically iff no cell carries two support points; **(402-B, Case A, proved)** pair-free support of weight `w`: every cell is untouched (`f^\ast = 128 - w` full zero cells) or hit once (`g^\ast = w` singles), zeros `= 128 + f^\ast ≥ 130 \iff w ≤ 126`: **dust ⟺ adjacent, automatically**; `e` is the unique coset element vanishing on the complement-structure, so the census is a census of SUPPORTS, over-determined `f^\ast`-fold; **(402-C, the reformulation, proved)** singles are the points where the folded line's certificate `γ(y) = -e_e(y)/e_o(y)` satisfies `γ(y)^2 = y` (K1), so the Keystone counts level-1 lines whose certificate curve meets the square-root parabola in `g^\ast ≥ 130 - 2f^\ast` points — and `2f^\ast ≥ 130` (window-determined) is precisely correlated agreement of the symmetrized pencil `⟨w, \tilde w⟩` on the full cells; **(402-D, Case B, proved constraints)** `P̄ ≢ 0` has reduced degree `≤ 127`: `f^\ast + g^\ast ≤ 127`, hence `f^\ast ≥ 3`; joint cells are double roots of the honest `P` and singles are its simple roots: `P = A^2CH` with `\deg A = f^\ast, \deg C = g^\ast, \deg H ≤ 125`; all singles lie on one nonzero `≤127`-degree locus

**2026-08-20.** Analytic; arithmetic checked. Attacks the Keystone per instruction; the
simpler/more elegant mechanism the user predicted is 402-A. Sources: K1 (R401), R363-A, R365,
R369, R398-A/C frame, the write-up §8.

---

## 1. 402-A — the norm dichotomy [proved]

For any word `e` on `μ_{256}` with even/odd parts `e(x) = e_e(x^2) + x\,e_o(x^2)`:

> ### `\;e(x)\,e(-x) \;=\; e_e(x^2)^2 - x^2\,e_o(x^2)^2 \;=\; P(x^2),\qquad P(y) = e_e(y)^2 - y\,e_o(y)^2.`

The fold norm form is the product of the word with its antipodal twist. Hence, **as a function
on `μ_{128}`**:

> ### `\;P ≡ 0 \iff e(x)e(-x) = 0 \text{ for all } x \iff` no cell `\{x, -x\}` carries two support points `\iff` **the support of `e` is pair-free.**

One line, characteristic-free, domain-free. The scheduled shape is *characterized*, not
enumerated: **Case A** (`P ≡ 0`) is the pair-free stratum; **Case B** (`P ≢ 0`) is everything
else.

## 2. 402-B — Case A: the values disappear [proved]

Let `e` have pair-free support `S`, `|S| = w`. Then every cell is untouched (a **full zero
cell**; `f^\ast = 128 - w` of them) or hit exactly once (a **single**, whose partner is a
zero; `g^\ast = w`). Consequences:

* **adjacency is automatic**: `\#Z(e) = 2f^\ast + g^\ast = 128 + f^\ast ≥ 130 \iff w ≤ 126`
  — every pair-free dust word already has the witness count; the answer radius `126 = n/2 - 2`
  is the statement `f^\ast ≥ 2`, the `+2` rung in cell currency;
* **the values are determined**: `e` is the unique element of its coset vanishing on the
  `128 + f^\ast` known zeros (any `128` determine it) — so Case-A words are in bijection with
  their **supports**, subject to `f^\ast` consistency conditions (the remaining zeros):
  over-determination grows with the grade, `p^{-f^\ast}` per support heuristically;
* **the census changes currency**: Case A of the Keystone is now a *set-family count* —
  consistent pair-free supports in one coset — the machine's native currency (boundary tower,
  antichain), with no field values left in the statement. For the ternary/symmetric strata
  the count is exactly the ladder (R365: `(3^{64}±1)/2`); the general-coset support census is
  the surviving half of Case A.

## 3. 402-C — the level-1 reformulation and the symmetrized pencil [proved]

By K1 each single satisfies `γ(y)^2 = y` for the folded line's certificate
`γ(y) = -e_e(y)/e_o(y)`:

> ### a de-cohering word is a level-1 line whose certificate curve meets the **square-root parabola** `γ^2 = y` in `g^\ast ≥ 130 - 2f^\ast` points beyond its `f^\ast` rank-`0` base points.

And the window-determined/de-cohering dichotomy is a rank dichotomy one level up: for every
challenge `t`, the pencil member `e + t\tilde e` vanishes on all `2f^\ast` full-cell points, so
`2f^\ast ≥ 130` makes the **symmetrized pencil `⟨w, \tilde w⟩` correlated** (rank-`0`, every
challenge close), while `f^\ast ≤ 63` is its rank-`1` regime. The Keystone is an MCA statement
about `σ`-symmetric pencils — the antipodal pencil, whose exact law the corpus proved (R365),
is the equality case.

## 4. 402-D — Case B: boxed into a corner [proved constraints]

If `P ≢ 0` as a function, its reduced representative has degree `≤ 127`, so it vanishes on at
most `127` cells: `\;f^\ast + g^\ast ≤ 127`, and with `2f^\ast + g^\ast ≥ 130`, `\;f^\ast ≥ 3`.
As an honest polynomial (degree `≤ 255`), joint cells are **double** roots
(`e_e(y_0) = e_o(y_0) = 0` kills `P` and `P'`) and singles are roots, so

> `\;P = A^2\,C\,H,\qquad \deg A = f^\ast,\ \deg C = g^\ast,\ \deg H ≤ 255 - (2f^\ast + g^\ast) ≤ 125,`

with `A` = the joint-cell polynomial, `C` = the singles polynomial. Every single of a case-B
word lies on the zero locus of one nonzero function of degree `≤ 127` determined by the word.
The de-cohering case-B band is `f^\ast ∈ [3, 63]`.

## 5. What the Keystone is now

```
KEYSTONE = (A) + (B):
(A)  consistent pair-free SUPPORTS in a coset number <= the ladder.
     [402-B: values eliminated; set currency; over-determination f*-fold; existence
      direction and ternary strata exact (R363-A/365/369); completeness = OPEN]
(B)  case-B de-cohering words (f* in [3,63], f*+g* <= 127, singles on one <=127-locus,
     P = A^2 C H) are sporadic.
     [OPEN; K3 (no cylinders) applies; the raw ceiling is cut by the locus constraint
      only self-referentially -- the honest residue]
```

Both halves are strictly sharper than the write-up's §8: (A) has lost its field values, (B)
has gained three proved constraints and a factorization.

## Fences

402-A/B/C/D are proved as stated (402-B's bijection needs the coset element to exist for a
given support — the `f^\ast` consistency conditions are exactly that; nonexistence only
shrinks the census). The Keystone itself is **not proved**: (A)'s completeness (supports
beyond the classified symmetric families) and (B)'s sporadicity remain open; both are now
statements with no field values in (A) and hard degree constraints in (B). The `σ`-pencil
frame (402-C) shows the equality case is the proved antipodal law, but the inequality for
general cosets is not established here. No experiments run.

**The prize is not proved.** But the user's instinct was right: the elegant mechanism exists
— one line, `e(x)e(-x) = P(x^2)` — and it splits the Keystone cleanly: the scheduled shape is
*characterized* by norm-vanishing and its census loses all field values, while everything
else is pinned to the zero locus of a single nonzero polynomial. The 186-bit theorem is now a
set-family count and a sporadic residue.
