# Route 2 splits: the classification half is a theorem, the subset-sum half is the keystone

*2026-09-17. Harness `experiments/ns1003fk_route2.py` (`PASS R1 … R5`, 15 s, stdlib).
`ns1003fj` closed route 1; **route 2 splits cleanly, and only one half was ever open.** The half
that is closed hands over one genuinely unifying object — the **subfield ladder** — which carries no
new information. **`(K1)` and the prize are not proved.**

Route 2 as posed in `ns1003fi`: *classify the zero-mean cosine products with phases in `\tfrac πH ℤ`.*

---

## R1 — the equivalence chain `[P]`

Write `A_J^T(y) = \sum_{|S|=J} y^{σ(S)} \in ℕ[y]` with **integer** exponents, and
`N_c = \#\{S : σ(S) ≡ c \bmod H\}`. Then

$$M(T)=0 \iff e_J(T)=0 \iff (y^h+1)\mid A_J^T(y)\ \text{in } ℤ[y] \iff N_c = N_{c+h}\ \forall c$$

$$\iff \text{the } J\text{-subsets admit a \textbf{perfect matching} } S\leftrightarrow S' \text{ with } σ(S')=σ(S)+h.$$

Verified: exact division on 25 witnesses, the periodicity on all of them, and agreement of both
sides on 200 pair-free sets (where both always fail).

## R2 — route 2a is Lam–Leung's theorem, and its positivity carries nothing `[P]`

**Lam–Leung at `p = 2`**: for `H = 2^k`, every vanishing `ℕ`-sum of `H`-th roots of unity is an
`ℕ`-combination of **antipodal pairs**. In the **group ring** that reads `N = (1+x^h)G` with
`G ∈ ℕ[ℤ/h]` — and `G_c = N_c`, so the non-negativity of the quotient is **automatic**: it restates
periodicity and adds nothing.

In the **polynomial ring** the same statement is **false**:

$$y^6+1 \;=\; (y^2+1)\,(y^4-y^2+1),$$

a quotient with a negative coefficient. (Note what that witness is: the `μ_3` mechanism — the
odd-prime route, which a two-power conductor does not have.)

> So there is **no positivity certificate to classify by**: the group-ring version is trivially true,
> the polynomial-ring version is false. Route 2a gives the theorem and nothing more.

## R3 — what it does give: the subfield ladder `[P]`

If `e_J(T) = 0` then `A_J^T = (y^h+1)g` with `g ∈ ℤ[y]`, and `ζ_{2^s}^{\,h} = 1` for every `s ≤ k`,
hence

$$\boxed{\;e_J(T)=0 \;\Longrightarrow\; 2 \;\big|\; A_J^T\!\left(ζ_{2^s}\right)\ \text{ in }\ ℤ[ζ_{2^s}],\qquad 0\le s\le k.\;}$$

| level | the value | the gate, as the campaign derived it |
|---|---|---|
| `s = 0` | `A_J^T(1) = \binom nJ` | **Lucas / Kummer** |
| `s = 1` | `A_J^T(-1)` | the **Krawtchouk parity** |
| `s = k` | `A_J^T(ζ_h) = e_J(V)` | the **corner lemma** `2 \mid e_J(V)` |

Verified even at every level `s = 0…k` on every witness. **Three gates the campaign derived
separately are one factorisation seen at `k+1` levels of the tower
`ℚ ⊂ ℚ(i) ⊂ ⋯ ⊂ ℚ(ζ_h)`.** (The name *gate ladder* is already taken by `S148`'s half-turn sequence;
this one is the **subfield** ladder.)

## R4 — strictly graded, and level 0 is vacuous at the middle layer `[P]`+`[T]`

Firing patterns over `s = 0…k` on pair-free sets (`True` = that level proves `e_J ≠ 0`):

| pattern | sets | example |
|---|---|---|
| `(F,F,T,T)` | 177 | `h=8, T=[0,1,2,4], J=2` |
| `(F,F,F,T)` | 109 | `h=8, T=[0,1,2,3], J=2` |
| `(F,F,F,F)` | 98 | `h=8, T=[0,1,2,5], J=2` |
| `(F,F,F)` | 16 | `h=4, T=[0,1,2,3], J=2` |

So the top level is **strictly stronger** than the bottom. And the bottom is worse than weak:

> **Level `s = 0` never fires at the middle layer.** `v_2\binom{2J}{J} = s_2(J) \ge 1` for every
> `J \ge 1` (Kummer), so Lucas is *identically* inconclusive there. The ladder effectively starts at
> `s = 1`.

But every level is `A_J^T` evaluated at a root of the **same** factorisation, so climbing the ladder
adds no information the factorisation did not already carry. It is a unification, not a new
instrument.

## R5 — two candidate matching invariants are vacuous `[P]`

An obstruction to route 2b would be an invariant of `J`-subsets that any antipodal matching must
preserve but cannot balance. Two natural candidates both fail:

- **`σ(S) \bmod h`** is preserved by construction (`σ(S') = σ(S) + h`), so the matching simply
  decomposes over the `h` fibres — no obstruction, just a refinement.
- **`|S \cap \mathrm{Odd}| \bmod 2`** is preserved because `h` is even. And the resulting refinement
  is exactly the Galois involution `τ : ζ \mapsto ζ^{h+1}` applied to `e_J(T)` — and conjugates of
  `0` are `0`, so it is **automatic**.

Any such invariant must be Galois-stable, because the statement `N_c = N_{c+h}` is.

---

## Where this leaves route 2

**2a — classify the vanishing `ℕ`-sums: closed.** It is Lam–Leung's theorem; the positivity that
powers it is trivial on one side and false on the other; the one thing it hands over is the subfield
ladder, which unifies three banked gates without strengthening any of them.

**2b — show the `J`-subset-sum multiset of a pair-free `T` is never `h`-periodic: untouched. It is
`(K1)`.** Nothing in this round moves it.

With route 1 closed (`ns1003fj`) and 2a closed here, the honest position is that **both openings
named at the end of `ns1003fi` are now accounted for**, and neither was a way in: one was vacuous,
the other was the problem restated. What the two rounds leave behind is a sharper statement of the
target:

> `(K1)` at the middle layer: for pair-free `T ⊂ ℤ/2^{k+1}`, the polynomial
> `A_J^T(y) = \sum_{|S|=J}y^{σ(S)} \in ℕ[y]` is **not divisible by `y^h+1`** —
> equivalently its `J`-subsets admit no perfect matching into antipodal sums.

**Fence.** R1–R3, R5 exact; R4's table is 400 pair-free sets, used only to exhibit that the levels
are not equivalent, and its Kummer half is proved. **`(K1)`, `(KS)` and the prize are not proved.**
