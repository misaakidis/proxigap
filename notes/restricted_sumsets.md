# Restricted sumsets / Erdős–Heilbronn: the direction is wrong, and the data refutes the proof shape

*2026-07-21. Testing the restricted-sumset reformulation `G(z) = #{m-subsets S ⊆ P : Σ S = z}`,
`P = {(x,x²) : x ∈ μ_n} ⊂ F_p²`, against the Erdős–Heilbronn toolkit (Dias da Silva–Hamidoune,
Combinatorial Nullstellensatz, inverse theorems). Reporting Job 4 first: it is decisive, though for a
different reason than the one anticipated.*

---

## 0. Verdict

- **JOB 4 — the proof shape is INVALID, and not for the reason suspected.** The concern was that
  inverse theorems in `F_p²` might have a conclusion too weak to contradict (a "coset of a subgroup"
  escape). That is *not* the problem — our `P` genuinely avoids that escape (§3.2). The problem is a
  **direction mismatch**:

  > "`Σ_z G(z) = C(n,m)` is fixed, so if some fibre is large the support must be correspondingly
  > small" — **this inference is false.**

  A large max is entirely compatible with a maximal support (take one fibre of size `Λ` and all
  others of size 1). **Measured: in 8 of 10 parameter sets the support is 100 % of all `p²` cells
  while the max is large** — e.g. `n=32, p=97, m=10`: every one of 9409 cells occupied, max 7344.
  There is no tension to exploit.

- **The whole toolkit bounds the SUPPORT from BELOW; we need the MAX from ABOVE.** These are not
  dual. The only valid inequality is `|supp| · max ≥ Σ_z G = C(n,m)`, i.e. `max ≥ C(n,m)/|supp|` —
  a *lower* bound on the max, obtainable only from an *upper* bound on the support. Dias da
  Silva–Hamidoune supplies a *lower* bound on the support, which yields **nothing** about the max.

- **JOB 2 (the inverse route) is moot, and cheaply so.** Every inverse theorem is *triggered* by the
  restricted sumset being **small** (near the DdSH lower bound). Our support is **maximal**
  (§1.2). The hypothesis never fires, so the fact that `P` is multiplicatively rather than
  AP-structured is never invoked. **There is no threshold at which the contradiction bites, because
  there is no contradiction to reach.**

- **JOB 1 — the classical bounds are also quantitatively vacuous here.** In `F_p^w` the
  Erdős–Heilbronn analogues saturate at `p` (the exponent of the group), not `p^w`. Measured:
  bound `65` vs true support `6225` (96× weak); bound `193` vs `201 601` (1045× weak).

- **JOB 3 — the Nullstellensatz objection is confirmed as *different* from the earlier Bézout
  failure, but it fails independently.** Combinatorial Nullstellensatz is a **non-vanishing /
  existence** tool: its output is a *lower* bound on how many sums are attained. No form of it
  upper-bounds a representation function. So the coordinator is right that `notes/large_w_methods.md`'s
  degree-counting failure does not transfer — but CN is the wrong tool for an independent reason.

- **The one genuinely new fact this reformulation supplies:** `P` is a **perfect Sidon set** in
  `F_p²` (verified exactly). That settles `m = 2` — `G(z) ≤ 1` always — and nothing beyond it.

---

## 1. Setup, and the measurement that closes it

### 1.1 The reformulation is correct

In power-sum coordinates the DP transition is `(p_1,p_2) ↦ (p_1+x, p_2+x²)`: pure addition of
`(x,x²)`. So with `P = {(x,x²) : x ∈ μ_n} ⊂ F_p²`,
```
        G(z) = #{ m-element subsets S ⊆ P  :  Σ S = z },      Σ_z G(z) = C(n,m).
```
This is the restricted-sumset (distinct-summands) representation function, and
`supp(G) = P^{∧m}`, the `m`-fold restricted sumset. The reformulation itself is exact and I have no
objection to it.

### 1.2 The measurement: support is maximal while the max is large

| n | p | m | `C(n,m)` | cells `p²` | **`|support|`** | `supp/cells` | **max `G`** | `A` |
|---|---|---|---|---|---|---|---|---|
| 16 | 17 | 8 | 12 870 | 289 | 289 | **1.0000** | 54 | 44.5 |
| 32 | 97 | 10 | 64 512 240 | 9 409 | 9 409 | **1.0000** | **7 344** | 6 856 |
| 32 | 97 | 12 | 225 792 840 | 9 409 | 9 409 | **1.0000** | **24 808** | 23 998 |
| 32 | 97 | 16 | 601 080 390 | 9 409 | 9 409 | **1.0000** | **65 089** | 63 884 |
| 32 | 193 | 12 | 225 792 840 | 37 249 | 37 249 | **1.0000** | 6 536 | 6 062 |
| 64 | 193 | 8 | 4 426 165 368 | 37 249 | 37 249 | **1.0000** | 119 800 | 118 826 |
| 32 | 449 | 8 | 10 518 300 | 201 601 | 201 601 | **1.0000** | 156 | 52.2 |
| 32 | 577 | 8 | 10 518 300 | 332 929 | 332 929 | **1.0000** | 188 | 31.6 |
| 16 | 97 | 8 | 12 870 | 9 409 | 6 225 | 0.662 | 8 | 1.37 |
| 16 | 257 | 8 | 12 870 | 66 049 | 11 241 | 0.170 | 6 | 0.19 |

**Every case with a large max has a full support.** The two cases with genuinely partial support
(`16/97/8`, `16/257/8`) are exactly the ones with `A ≪ 1`, where the max is `6`–`8` — small. The
correlation runs *opposite* to the one the proof shape needs.

This is not a subtlety about constants: it is a refutation of the implication. A large fibre does not
compress the support, because the remaining `C(n,m) − Λ` mass is free to spread over every cell.

---

## 2. JOB 1 — what the classical results actually give

**Dias da Silva–Hamidoune (1994; the Erdős–Heilbronn conjecture).** For `A ⊆ Z/p`,
`|A^{∧k}| ≥ min(p, k(|A|−k)+1)`.

**Higher-dimensional analogues.** For a general abelian group `G`, the available statements (Károlyi;
Hamidoune) replace `p` by **`q` = the smallest prime divisor of `|G|`** — for us `G = F_p^w` has
`q = p`. So the bound saturates at `p`, **not `p^w`**: no result of this family can ever certify a
support larger than `p`, while our ambient has `p^w` cells and our supports routinely exceed `p`.

Measured gap:

| n | p | m | `min(p, m(n−m)+1)` | **true `|support|`** | ratio | cells `p²` |
|---|---|---|---|---|---|---|
| 16 | 97 | 8 | 65 | 6 225 | **96×** | 9 409 |
| 16 | 257 | 8 | 65 | 11 241 | **173×** | 66 049 |
| 32 | 449 | 8 | 193 | 201 601 | **1045×** | 201 601 |

**On the average.** `Σ_z G(z) = C(n,m)` gives average `= C(n,m)/p^w = A` exactly — already known, and
no machinery is needed for it. As anticipated, the real question is the max, and **on the max this
family of results is silent**: they lower-bound `|supp|`, and `|supp| · max ≥ C(n,m)` only converts an
*upper* bound on `|supp|` into a *lower* bound on `max`. Nothing in either direction constrains the
max from above.

---

## 3. JOB 4 in full, and JOB 2's collapse

### 3.1 Why the inverse route never starts

Every inverse theorem in this area (Vosper, Freiman, Hamidoune–Rødseth, and their restricted-sumset
analogues) has the logical form
```
        IF the (restricted) sumset is SMALL  —  near the DdSH lower bound  —
        THEN A is structured (AP-like, or contained in a coset).
```
Our support is **maximal** (§1.2: `supp/cells = 1.0000` in 8 of 10 cases). The antecedent is as far
from satisfied as it can be. **So `P`'s multiplicative structure is never tested against anything.**
There is no "threshold at which the contradiction bites"; the machinery is never invoked.

### 3.2 Being adversarial as asked: the coset escape is *not* the issue

For completeness I checked the specific worry — that in `F_p²` the conclusion might be only
"`A` lies in a coset of a subgroup", which `P` might satisfy trivially. It does not:

- Proper subgroups of `F_p²` are the `p+1` lines through the origin; their cosets are the affine
  lines. A line meets the parabola in at most 2 points.
- **Verified:** the maximum number of points of `P` on any single affine line is **2** (at
  `n=16, p=97` and `n=32, p=193`), versus `|P| = n`. So `P` is not contained in any coset of a proper
  subgroup, and spans `F_p²`.

So `P` would have been a legitimate target for an inverse theorem. **The direction mismatch, not the
coset escape, is what kills this route** — which means the answer to Job 4 is "decisive, but the
anticipated failure mode was the wrong one".

### 3.3 The one real gain: `P` is a perfect Sidon set

`P` is Sidon (`B_2`) in `F_p²`: `x+y = u+v` and `x²+y² = u²+v²` force `{x,y} = {u,v}`. **Verified
exactly** — zero collisions among all `C(n,2)` pair-sums at `(n,p) = (16,97), (32,193), (64,257)`, and
correspondingly `max G = 1` at `m = 2`.

This is genuine, and it is the only thing the reformulation buys. It settles `m = 2` and does not
propagate: `P` is emphatically not `B_h` for larger `h` — the fibre counts at `m ≥ 3` are exactly the
failure of the `B_m` property, and bounding them is the original problem.

---

## 4. JOB 3 — Combinatorial Nullstellensatz

**The coordinator's methodological point is correct and I confirm it:** CN is coefficient extraction,
not degree counting, so the failure of `notes/large_w_methods.md` (Bézout on the divisor variety,
stuck at `(δn)^{ρn}`) does **not** transfer. That objection is properly disposed of.

**But CN fails here independently, on output type.** CN states: if `deg f = Σ t_i` and the coefficient
of `∏ x_i^{t_i}` is nonzero, then `f` does not vanish on every grid `S_1 × … × S_k` with
`|S_i| > t_i`. The conclusion is **non-vanishing at some point** — an existence statement. Alon's
proof of Erdős–Heilbronn uses it to show *many distinct sums are attained*, i.e. a **lower bound on
`|supp|`**.

There is no known variant that upper-bounds a **representation function**. To count solutions with
multiplicity one needs a zero-counting theorem (Bézout, Schwartz–Zippel, Chevalley–Warning), which is
the degree-counting family that already failed. The punctured Nullstellensatz and Ball–Serra give
quantitative refinements, but they still lower-bound the number of non-vanishing points.

So: **CN is the wrong tool for a reason independent of the earlier failure, and the two failures
should not be conflated in either direction.**

---

## 5. Verdict and what (if anything) survives

```
   reformulation G(z) = restricted-sumset representation function : CORRECT and exact.
   DdSH / Karolyi support bounds  : wrong direction (lower-bound support), and 96-1045x weak.
   inverse theorems               : antecedent never satisfied -- our support is MAXIMAL.
   Combinatorial Nullstellensatz  : existence tool; no form bounds a representation function.
   coset-escape worry             : not the issue; P is genuinely non-degenerate (<=2 collinear).
   NEW: P is a perfect Sidon set  : settles m=2 (G <= 1); does not propagate.
```

**This direction closes.** It is not blocked by any of our existing barrier results — the coordinator
is right that it is formally untouched by the moment, character-sum, lattice and code barriers — but
it fails at the first step, because the classical restricted-sumset toolkit constrains *which sums
occur* and our problem is about *how often each occurs*. Those are different functionals, and the
identity `Σ_z G(z) = C(n,m)` does not link them in the needed direction.

**I recommend not pursuing it further**, and specifically recommend against the inverse-theorem
variant, which cannot start.

---

## 6. Coverage and caveats

- The support/max table is **exact** (validated DP of `rem_extreme_value.md` §1), 10 parameter sets,
  `n ∈ {16,32,64}`, `p ∈ {17,97,193,257,449,577}`.
- The Sidon verification is exhaustive over all `C(n,2)` pairs at three `(n,p)`; the collinearity
  check is exhaustive over all `C(n,2)` lines at two `(n,p)`.
- **I did not survey the restricted-sumset literature this session.** DdSH and the Károlyi-style
  `q = smallest prime divisor` generalisation are stated from knowledge; the *quantitative* claim
  (bounds saturate at `p`, not `p^w`) should be checked against sources before being relied on in
  writing. **The refutation in §1.2 and §3.1 does not depend on it** — it is a direction argument
  plus exact data, and stands regardless of which support bound one plugs in.
- I have not proved that *no* inverse-type theorem could ever apply; I have shown that the ones of
  the standard form cannot, because their hypothesis (small sumset) is violated by measurement.
- The `m = 2` Sidon result is the only positive content and is not new to the corpus in substance
  (it is the `w = 2`, `m = 2` case of the separation lemma).
