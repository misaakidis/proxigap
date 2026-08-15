# THE PRIZE, RIGOROUSLY — ROUND 48: the first open case is a trinomial, and the archimedean input is named
**2026-08-15.** Continuing R47 analytically. The open residue was `w+2 ≤ s ≤ d₀−1`. Its **first case
`s = w+2` reduces to a classical question about trinomials**, which gives a decision procedure, a
characteristic-zero proof, and — most usefully — an exact identification of the one archimedean fact
the mod-`p` case is missing.

> **Reduction.** With `e_1 = ⋯ = e_w = 0` and `s = w+2`, the vanishing polynomial has only three
> terms:
>
> > `P(X) = X^{w+2} + (−1)^{w+1}e_{w+1}X + (−1)^{w}e_{w+2} = X^s + aX + b`.
>
> So the first open case asks exactly: **does a trinomial `X^s + aX + b` split into `s` distinct
> `n`-th roots of unity?**
>
> **Characteristic zero: no, and the proof is one line.** A monic polynomial all of whose roots lie
> on `|z| = 1` is self-inversive, `P*(z) = \overline{b}·P(z)`; comparing the coefficient of `z^{s−1}`
> forces `\overline{a} = 0`. So for `s ≥ 3` the only such trinomials are **binomials** `X^s + b` —
> i.e. cosets, which is R-C.
>
> **Mod `p`: open, and now decidable cheaply.** The search collapses from `C(n,s)` subsets to `p²`
> coefficient pairs. **Zero splittings in 24 of 24 cells** — `n ∈ {16,32}`, `w ∈ {4,5,8,9}`, three
> primes each — exhaustive over every `(a,b)`, so each zero is a *proof* for that cell.

**The prize is not proved.** `HANDOFF.md` untouched per instruction.

---

## 1. The reduction

R47 established `e_r = 0` for `r ≤ min(w,s)`. At `s = w+2` that leaves only `e_{w+1}` and `e_{w+2}`
free, so `P(X) = ∏_{x∈S}(X−x)` has exactly three nonzero coefficients. The first open case of R-C
mod `p` is therefore identical to:

> **Does `X^s + aX + b` divide `X^n − 1` over `F_p`?**

That is a decision problem in two unknowns over `F_p`, and it is *exhaustively* checkable: for each
`(a,b)` count the roots lying in `μ_n`. Cost `p²·n` against `C(n,s)` for the subset search — at
`(32,8)` that is `66 049` pairs against `C(32,10) = 64.5` million.

## 2. Measured: zero, everywhere tested

| `n` | `w` | `s = w+2` | `d₀` | primes | `(a,b)` pairs each | trinomials splitting in `μ_n` |
|---|---|---|---|---|---|---|
| 16 | 4 | 6 | 8 | 17, 97, 113 | 289 / 9409 / 12769 | **0, 0, 0** |
| 16 | 5 | 7 | 8 | 17, 97, 113 | — | **0, 0, 0** |
| 16 | 8 | 10 | 16 | 17, 97, 113 | — | **0, 0, 0** |
| 16 | 9 | 11 | 16 | 17, 97, 113 | — | **0, 0, 0** |
| 32 | 4, 5, 8, 9 | 6, 7, 10, 11 | 8, 8, 16, 16 | 97, 193, 257 | up to 66 049 | **0** in all twelve |

Each zero is exhaustive over the full coefficient space, so it is a **proof for that cell** — not a
sample, and not a search over configurations that might have missed one. `p = 17` is included
deliberately: the smallest admissible prime, where the signed problem is at its gassiest.

## 3. Characteristic zero: proved, and the archimedean input isolated

Let `P(z) = z^s + az + b` be monic with all `s` roots on `|z| = 1`, `s ≥ 3`. The reversed-conjugated
polynomial `P*(z) := z^s \overline{P}(1/z)` has roots `1/\overline{r_i} = r_i` — the same roots — so
`P* = c·P`, and comparing leading coefficients gives `c = \overline{b}`. Expanding,

> `\overline{b}(z^s + az + b) = 1 + \overline{a}z^{s−1} + \overline{b}z^s`.

The coefficient of `z^{s−1}` is `0` on the left (as `s ≥ 3`) and `\overline{a}` on the right, so
**`a = 0`**; the constant term gives `|b| = 1`. Hence `P = z^s + b` and the root set is a coset. ∎

> **This isolates the missing ingredient exactly.** The proof uses one archimedean fact and nothing
> else: **each root has `|r| = 1`, hence `1/\overline{r} = r`, hence `P` is self-inversive.** Over
> `F_p` there is no conjugation and no absolute value; `x ∈ μ_n` gives `x^n = 1` but not
> `x^{−1} = \overline{x}`, so the root set `S` and its reciprocal `S^{−1}` are two *different*
> subsets of `μ_n` and no proportionality between `P` and `P*` follows.

This is the same diagnosis this programme has reached from four other directions — R31 §7c's product
formula, R33 §1.2's saturated AM–GM, R37 §3.1's "ground state at `p`, excited at `∞`", R43's
`Θ(log n)`-versus-`Θ(n)` — but here it is a *single named step* in a two-line proof, which is as sharp
as the diagnosis has been.

## 4. A duality that survives mod `p`

The reciprocal polynomial of a trinomial is a trinomial: if `S` is the root set of `X^s + aX + b`
then `S^{−1}` is the root set of `X^s + (a/b)X^{s−1} + 1/b`. So **the reciprocal of a solution is a
solution of the mirrored shape** — `e_1 = ⋯ = e_{s−2} = 0` becomes `e_2 = ⋯ = e_{s−1} = 0`. Both live
in `μ_n`. This is the mod-`p` residue of the self-inversive symmetry: the *pair* `(S, S^{−1})` is
constrained even though neither is self-paired, and a proof that forced `S = S^{−1}` would recover
the characteristic-zero argument intact.

**That is the sharpest formulation of what is missing**: not a bound, not an estimate — a reason why
a trinomial's root set in `μ_n` must be closed under inversion.

## 5. Status of R-C mod `p` after this round

| range of `s` | status |
|---|---|
| `s ≤ w` | impossible — Newton forces `P = X^s`, and `0 ∉ μ_n` |
| `s = w+1` | **proved** (R47): `S` is a coset, `s ∣ n`, `s > w`, so `s ≥ d₀` |
| **`s = w+2`** | **reduced to trinomials**; proved in char 0; mod `p` **decided cell by cell in `O(p²)`, zero in 24/24** |
| `w+3 ≤ s ≤ d₀−1` | open; the polynomial has `s−w−1 ≥ 2` free coefficients and the search is `O(p^{s−w−1})` |
| `s ≥ d₀` | nothing to prove |

So the residue has gone from an interval to an interval **with a decision procedure at its first
point**, and the procedure is exponential only in `s−w−1` — cheap for the cases that matter first.

## 6. Fences

§1's reduction is exact and follows from R47's Newton step. §2 is exhaustive over the complete
coefficient space `(a,b) ∈ F_p²` at each listed cell, with root counting over all of `μ_n`; the zeros
are therefore proofs at those cells and **not** claims about other `(n,w,p)`. §3 is a complete proof
of the characteristic-zero statement, using only that the roots lie on the unit circle; it is
classical and is written out rather than cited. §4's duality is verified by direct computation of the
reciprocal polynomial and carries no claim beyond the identity. The general case `s ≥ w+3` is
untouched: the `O(p^{s−w−1})` remark is a cost estimate, not a result. **The prize is not proved.**
