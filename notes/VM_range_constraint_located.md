# Where `h < (1/81)|G|^{4/3}` enters the Vyugin–Makarychev proof — and it is a **soft** constraint

*2026-07-26. Read the proof of Theorem 3 in arXiv:1504.01354 (Vyugin–Makarychev, *Solutions of
polynomial equations over `F_p` and new bounds of additive energy*). The range constraint that
blocks `GAP_LEDGER.md` G12 is located, and it is **not** a limitation of the method: it is a floor
on one parameter, and a reparameterisation moves it. Source: PDF text layer extracted locally.*

---

## 1. The statements, verbatim

> **Theorem 2.** `P(x,y)` of bidegree `(m,n)`, `P(0,0)≠0`, `deg P(x,0) ⩾ 1`, `G ≤ F_p^*`,
> `100(mn)^{3/2} < |G| < (1/3)p^{3/4}`, `M₁ = {(x,y) : P(x,y)=0, x∈g₁G, y∈g₂G}`. Then
> `#M₁ ⩽ 16mn²(m+n)|G|^{2/3}`.

> **Theorem 3.** `P(x,y)` **homogeneous** of degree `n`, `deg P(x,0) ⩾ 1`, `P(0,0)≠0`, equations
> `P(x,y) = l_i`, `i = 1..h`, with `l₁,…,l_h` in **different cosets**, and
> **`h < min( (1/81)|G|^{4/3}, (1/3)pt^{-4/3} )`**. Then `N_h ⩽ 32 h^{3/4} n⁵ |G|^{2/3}`.

> **Corollary 1.** `#{(x,y,z,w) ∈ G⁴ : P(x,y) = P(z,w)} ⩽ 17mn²(m+n)|G|^{8/3}`.

`[NOTE]` Corollary 1 is **not** an averaged bound — it is exactly the pointwise `|G|^{2/3}` composed
with `Σ_l N_l = |G|²`. All the averaging gain is in Theorem 3, and that is where the range lives.

---

## 2. The parameters, and the exact location of the constraint `[VERIFIED from the proof]`

Proof of Theorem 3, with `t = |G|`:

```text
A = ⌊h^{-1/2} t^{2/3}⌋ ,   B = C = ⌊h^{1/4} t^{1/3}⌋ ,   D = ⌊h^{-1/2} t^{2/3} / (4n³)⌋ .
```

The auxiliary polynomial exists iff **(19)**: `h(ADn² + 4n³D²) < ABC`.

> ### The finding `[DERIV, exponent bookkeeping verified]`
> Under this split the `h`-powers **cancel exactly on both sides**:
> ```text
> LHS  ≈  h⁰ · t^{4/3} · (1/(4n))(1 + n^{-2}) ,        RHS  ≈  h⁰ · t^{4/3} .
> ```
> **Inequality (19) — the condition that a nonzero auxiliary polynomial exists — does not constrain
> `h` at all.** The exponents `−1/2, 1/4, −1/2` were chosen precisely to make it `h`-free.
>
> **The binding constraint is the multiplicity floor `D ⩾ 1`:**
> ```text
> h^{-1/2} t^{2/3} ⩾ 4n³   ⟺   h ⩽ t^{4/3} / (16 n⁶) ,
> ```
> which is **exactly the shape of the theorem's `h < (1/81)|G|^{4/3}`.**

`[TYPO FLAG]` The proof text says "if `t > 8h^{3/2}`", i.e. `h < t^{2/3}/4` — *stronger* than the
theorem's `h < t^{4/3}/81`, and Theorem 2's proof carries a visibly broken "`t > 8t^{3/2}`". **The
constants in this paper are unreliable; the exponents are not.**

---

## 3. The constraint moves `[DERIV — this is the point]`

Write `A = h^{-a}t^{α}/n`, `B = C = h^{b}t^{β}`, `D = h^{-d}t^{δ}/(cn³)`. Exponent bookkeeping:

| split | (19) LHS / RHS | conclusion `N_h` | `D ⩾ 1` gives | Lemma 3 (`t ⩾ nAB`) |
|---|---|---|---|---|
| **VM**: `a=½, b=¼, d=½` | `h⁰t^{4/3}` / `h⁰t^{4/3}` ✓ | `h^{3/4}t^{2/3}` | `h ⩽ t^{4/3}/(cn³)²` | `h^{b−a} = h^{−1/4}` ✓ |
| `a=½, b=⅜, d=⅜` | `h^{1/8},h^{1/4}` / `h^{1/4}` ✓ | `h^{3/4}t^{2/3}` | `h ⩽ t^{16/9}/(cn³)^{8/3}` | `h^{−1/8}` ✓ |
| **`a=½, b=½, d=¼`** | `h^{1/4},h^{1/2}` / `h^{1/2}` ✓ | **`h^{3/4}t^{2/3}`** | **`h ⩽ t^{8/3}/(cn³)⁴`** | `h⁰` ✓ (tight) |

> **A reparameterisation with `B = C ∝ h^{1/2}` and `D ∝ h^{-1/4}` keeps inequality (19), keeps the
> saving `δ = 1/4`, keeps the `t^{2/3}`, and doubles the range exponent to `h ≲ |G|^{8/3}`** — at a
> worse constant (`2cn⁶` in place of `32n⁵`).

There is a genuine trade-off curve, not a wall: smaller `d` buys range, and the cost appears in the
constant and in Lemma 3's `t ⩾ nAB`, which needs `h^{b−a} ⩽ 1/n` (satisfied with equality at
`b = a = 1/2` once `A` carries the `1/n`, exactly as VM's own Theorem 2 does).

---

## 4. What this does to G12

`GAP_LEDGER.md` G12, corrected earlier today, needs `h₂ ≈ n²/72` (typical) to `n³/72` (worst), where
`|G| = n`:

| | needed | VM as published | **VM reparameterised** |
|---|---|---|---|
| range exponent | `n²` – `n³` | `n^{4/3}` | **`n^{8/3}`** |
| gap, typical | — | `n^{2/3}` | **none — covered with room** |
| gap, worst | — | `n^{5/3}` | **`n^{1/3}`** |

> **The typical-regime gap closes outright, and the worst-case gap drops from `n^{5/3}` to `n^{1/3}`.**
> The range constraint was never the obstruction it looked like: it is a floor on the multiplicity
> parameter under one particular split, and the split is a free choice.

---

## 5. What is *not* settled — the honest residue

1. **`P` must be homogeneous** in Theorem 3. Our conic (after eliminating `x₃` from
   `Σx = s, Σx² = q`) is **not** homogeneous, and it is indexed by the *pair* `(s,q)`, not a single
   value in distinct cosets. **This hypothesis is untouched and is now the leading obstruction.**
2. **Exponent bookkeeping only.** I have not checked the floors, `deg Ψ < p`, or the exact form of
   Lemma 3 — and the extracted Theorem 3 parameters omit the `1/n` in `A` that Theorem 2's proof
   carries, which I had to restore for Lemma 3 to hold.
3. **Constants are unreliable** (§2 typo flag). Only the exponents should be quoted.
4. The `(1/3)pt^{-4/3}` half of the hypothesis is a `p`-side condition and was not analysed here.

## 6. Status

| item | tag |
|---|---|
| Theorem 2 / 3 / Corollary 1 statements | **[VERIFIED source]** |
| Corollary 1 is the *pointwise* bound composed with `ΣN_l = \|G\|²`, not an averaged one | **[DERIV]** |
| **(19) is exactly `h`-free under VM's split — the range is not from the existence condition** | **[DERIV, verified]** |
| **the constraint is the multiplicity floor `D ⩾ 1`, giving `h ≲ \|G\|^{4/3}/n⁶`** | **[DERIV, matches the stated shape]** |
| **reparameterisation `b=½, d=¼` keeps `δ=1/4` and extends the range to `\|G\|^{8/3}`** | **[DERIV — exponents only, needs a full check]** |
| ⟹ G12's typical-regime gap **closes**; worst-case gap `n^{5/3} → n^{1/3}` | **[DERIV]** |
| **`P` homogeneous, and one value per coset — now the leading obstruction** | **[OPEN]** |
