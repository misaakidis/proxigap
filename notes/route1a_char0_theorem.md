# Route 1(a): `R_3(ℂ)` in exact closed form — **[THM]**

*2026-07-19. Closes half (a) of the split in `route1_character_attack.md` §2.
The target there was `R_3(ℂ)(s) = (1+o(1))D_3(s)`. **The exact value is
available**, so the asymptotic is a corollary rather than the result.*

---

## Statement

Let `μ_s ⊂ ℂ` be the `s`-th roots of unity and

    R_3(ℂ)(s) := #{(a,b) ∈ μ_s³ × μ_s³ : Σaᵢ = Σbᵢ, Σaᵢ² = Σbᵢ²}.

Let `D_3(s) := 6s(s−1)(s−2) + 9s(s−1) + s` be the diagonal count (`b` a
permutation of `a`).

> ### **Theorem.** `R_3(ℂ)(s) = D_3(s) + [3 | s]·(4s² − 12s)`.
>
> In particular:
> - **`R_3(ℂ)(s) = D_3(s)` exactly whenever `3 ∤ s`** — there are *no* non-diagonal
>   solutions at all;
> - `R_3(ℂ)(s) = (1 + O(1/s))·D_3(s)` for every `s`.

**This proves Route 1(a)**, and in a stronger form than was asked: the error is
not merely `o(1)` but an explicit `O(1/s)`, with an exact closed form and an
exact arithmetic criterion for when it is nonzero.

## Proof

By Newton's identities, matching `p_1, p_2` is equivalent to matching `e_1, e_2`.
A **non-diagonal** solution is therefore a pair of *distinct* multisets `A ≠ B` of
size 3 in `μ_s` with

    e_1(A) = e_1(B) =: u,   e_2(A) = e_2(B) =: v,   and necessarily e_3(A) ≠ e_3(B)

(the last because a multiset of size 3 is determined by `e_1,e_2,e_3`).

**The unit-circle constraint.** Every `aᵢ` satisfies `|aᵢ| = 1`, so `āᵢ = 1/aᵢ`, and

    conj(e_1) = Σ 1/aᵢ      = e_2/e_3,
    conj(e_2) = Σ 1/(aᵢa_j) = e_1/e_3.

These are the *self-inversive* relations for a polynomial with all roots on the
unit circle. **This is the only place the roots-of-unity hypothesis is used, and
it is used only through `|aᵢ| = 1`.**

**The collapse.** Apply each relation to `A` and to `B` and subtract. Since `u`
and `v` are common to both while `e_3(A) ≠ e_3(B)`:

    conj(u) = v/e_3(A) = v/e_3(B)  ⟹  v·(1/e_3(A) − 1/e_3(B)) = 0  ⟹  v = 0,
    conj(v) = u/e_3(A) = u/e_3(B)  ⟹  u = 0.

So **every non-diagonal solution has `e_1 = e_2 = 0`**, hence `p_1 = p_2 = 0`.

**Classification.** With `e_1 = e_2 = 0`, `A` is the root set of `x³ − e_3(A)`, i.e.

    A = {c, cω, cω²},   ω a primitive cube root of unity,   c³ = e_3(A),

and these three roots are distinct (char 0). Such an `A` lies in `μ_s` iff
`ω ∈ μ_s`, i.e. **iff `3 | s`**. Therefore:

- **`3 ∤ s`**: no such `A` exists, so there are no non-diagonal solutions and
  `R_3(ℂ) = D_3`.
- **`3 | s`**: the sets with `e_1 = e_2 = 0` are exactly the cube-root triples.
  `e_3(A)` ranges over the cubes in `μ_s` — a subgroup of index 3, so `s/3`
  values — with exactly one set `A` each. Each set has 3 distinct elements, hence
  6 orderings: **`2s` ordered triples in total, all sharing `(e_1,e_2) = (0,0)`**.
  They contribute `(2s)²` ordered pairs `(a,b)`, of which `2s·6 = 12s` are
  diagonal. Excess `= 4s² − 12s`. ∎

## Verification

`experiments/route1_char0_theorem.py`, computing over `𝔽_p` at generic
`p ≈ 40s²` (where `R_3(𝔽_p) = R_3(ℂ)` by `route1_character_attack.md` §2):

| check | what | result |
|---|---|---|
| **1** | closed form vs. computed `R_3(ℂ)` | **17/17 exact**, `s = 6…36` |
| **2** | *classification*: every non-diagonal solution has `e_1=e_2=0` **and** both `A,B` are cube-root triples | **0 violations**, 17/17 |

Check 2 tests the proof's mechanism directly rather than its numerical
consequence — the two could agree by luck; a classification violation could not.
A separate run of the closed form alone extends check 1 to `s = 6…72`
(**27/27 exact**, `experiments/route1_char0_excess.py` lineage).

## Consequences for B2_assemble

`route1_character_attack.md` §2 split B2_assemble into (a) and (b). With (a) now
`[THM]`:

    R_3(𝔽_p) = D_3(s) + [3|s]·(4s² − 12s) + excess(p,s)

**exactly**, for every `p ≡ 1 (mod s)`. The first two terms are now known in
closed form, so:

> **The entirety of B2_assemble at the prize point is now the single statement**
>
> ### Target E. For `p ≈ s²`, `s | p−1`:  `excess(p,s) = o(s³)`.
>
> where `excess(p,s) := R_3(𝔽_p) − R_3(ℂ)(s) ≥ 0` counts solutions mod `p` that
> are **not** reductions of characteristic-zero solutions.

Recall from `route1_character_attack.md` §4 that the measurements are
**unfavourable** to Target E in the accessible range: `excess = Θ(s³)` when
nonzero, and it is nonzero for a rising fraction (`→ ~0.44`) of primes near
`s²`. **Closing (a) does not make (b) more likely to be true — it isolates it.**
That is the honest value of this theorem: it removes one term from the
uncertainty budget entirely, so that any future numerical or theoretical work on
`R_3` is unambiguously work on `excess`.

## Scope and remarks

- **The proof does not generalise for free to `R_k`.** It uses that matching
  `p_1,…,p_{k−1}` for `k`-element tuples determines `e_1,…,e_{k−1}` and leaves
  exactly *one* free elementary symmetric function. Our `R_3` has `k = 3`
  elements and `w = 2` conditions, and `w = k−1` — which is what makes the
  argument work. The corpus's `R_k` for `k ≥ 4` has `w = 2 < k−1`, a genuinely
  different (and much less rigid) situation. **No claim is made there.**
- The argument uses `|aᵢ| = 1` only, so it holds verbatim for any three points on
  the unit circle; the roots-of-unity structure enters solely in the final
  counting step (`ω ∈ μ_s ⟺ 3 | s`).
- The `3 | s` dichotomy explains an observation recorded without explanation in
  `route1_character_attack.md` §2 (`R_3(ℂ)/D_3 ∈ [1.000, 1.047]`, equal to
  `1.0000` at `s = 8,16,20,28,32,40,56` and `> 1` at `s = 12,24,36,48`): those are
  exactly the `3 ∤ s` and `3 | s` cases.
