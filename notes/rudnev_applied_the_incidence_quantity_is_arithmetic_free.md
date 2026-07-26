# Rudnev applied to the sumset-difference form: the reduction works, and the answer is that **the incidence quantity is arithmetic-free**

*2026-07-26. Carries out the `[ACTION]` from `incidence_sweep_and_the_vinogradov_identification.md` §4.
The reduction to point–line incidences is exact and rather pretty — the parabola family straightens
into lines and the Eisenstein form appears a fourth time. But the verdict is sharper than "Rudnev is
too weak": **the quantity any incidence theorem bounds is fixed by a double count, independent of all
arithmetic.** Script: `experiments/rudnev_incidence_setup.py`.*

---

## 1. The reduction `[DERIV — exact, verified]`

A multiset `{a,b,c} ⊂ μ_n` with `(e₁,e₂) = (s,e)`. Drop one element; the remaining pair gives

```text
     P{a,b}  =  ( σ , π̃ )  =  ( a+b ,  ab − (a+b)² )  =  ( a+b , −(a² + ab + b²) )
```

— **the Eisenstein form for the fourth time** (Theorem R, the conic `P_{s,q}`, the `ω`-construction,
now this). The map is injective (`σ` and `π̃` recover `ab`), so

```text
     Q̃  =  { P{a,b} : a,b ∈ μ_n }  ⊂  F_p² ,     |Q̃| = n(n+1)/2      [MEASURED ✓ at n = 8,16,32]
```

**The key straightening.** In `(σ,π)` coordinates the syndrome fibres are the parabolas
`π = σ² − sσ + e`; the substitution `π̃ = π − σ²` turns the whole 2-parameter family into **lines**:

```text
     L(s,e) :   π̃  =  −s·σ + e            (slope −s, intercept e)
```

and `P{a,b} ∈ L(s,e) ⟺ ab + (s−a−b)(a+b) = e ⟺` the triple `{a, b, s−a−b}` has `e₁ = s, e₂ = e`.

> **So each multiset of `μ_n` contributes three collinear points of `Q̃`** — drop each element in turn
> — and the syndrome fibre count `h(s,e)` is a point-line incidence count. Verified exactly:
> ```text
>      structured incidences  =  3·#{all distinct} + 2·#{one repeat} + 1·#{all equal}
>      n = 32 :   3·C(32,3) + 2·32·31 + 32  =  14 880 + 1 984 + 32  =  16 896   ✓ measured 16 896
> ```

`[Rudnev's hypothesis is satisfied]` The parabola `Γ = {(t,t²)}` has **`k = 2`**: a line meets a
conic in at most two points. Measured `k = 2` at `n = 16, 32`. So the collinearity term in
`I ≪ |Π||P|^{1/2} + k|Π|` is as small as it can be.

---

## 2. The loss, measured exactly `[MEASURED]`

A line `L(s,e)` also contains **spurious** points: pairs `{a,b} ⊂ μ_n` whose complement `s−a−b`
does **not** lie in `μ_n`. An incidence theorem cannot see the difference.

```text
     |Q̃ ∩ L(s,e)|  =  3·h(s,e)  +  spurious
```

| `n` | `p` | structured | spurious | ratio | predicted `p/n − 1` |
|---|---|---|---|---|---|
| 8 | 73 | 288 | 2 340 | **8.1** | 8.1 |
| 16 | 257 | 2 176 | 32 776 | **15.1** | 15.1 |
| 32 | 1153 | 16 896 | 591 888 | **35.0** | 35.0 |

**Exact agreement**: a random pair's complement lies in `μ_n` with probability `n/p`, so
`spurious/structured = p/n − 1 ≈ n`. And on the squared quantity:

```text
     Σ_L |Q̃ ∩ L|²  /  (structured quantity)   =   3.6 ,  7.1 ,  16.5     at n = 8, 16, 32
```

— growing like `n/2`. **Dropping the `μ_n`-membership of the third element costs exactly the factor
`n` that separates `O(n⁴)` from `O(n³)`.**

---

## 3. The decisive point: the incidence quantity carries **no arithmetic at all** `[DERIV + MEASURED]`

It is not that Rudnev's bound is too weak. The quantity it would bound is **already determined by a
double count**:

```text
     Σ_L |Q̃ ∩ L|²  =  Σ_L |Q̃ ∩ L|  +  Σ_L |Q̃ ∩ L|(|Q̃ ∩ L| − 1)
                    =  N·p  +  #{ ordered pairs of distinct points of Q̃ with distinct σ }
```
because **any two points with distinct `σ` lie on exactly one non-vertical line.** With `N = |Q̃| ≈ n²/2`
and `p ≈ n²`:

```text
     Σ_L |Q̃ ∩ L|²  ≈  N·p + N²  ≈  n⁴/2 + n⁴/4  =  0.75 n⁴          [MEASURED 0.95, 0.81, 0.85 × n⁴]
```

> ### `[DERIV — the verdict]`
> **`Σ_L |Q̃ ∩ L|²` is a combinatorial identity in `N` and `p`. It does not depend on `μ_n`, on `p ≡ 1
> mod n`, or on any arithmetic whatsoever** — the same value comes out for *any* set of `N` points in
> general position. So an incidence theorem, however sharp, bounds a quantity that is `≈ 0.75n⁴` for
> structural reasons and contains none of the information Conj:SA is about.
>
> **Even a perfect incidence bound gives `O(n⁴)` — the same wall as the other eight routes** — and it
> gives it for a reason that no improvement can touch: all the arithmetic lives in the `μ_n`-membership
> of the dropped third element, which is invisible to incidence geometry.

`[This is the ninth route to stop at `O(n⁴)`, and the first for which the stopping is provably not a
weakness of the tool.]`

---

## 4. What survives

1. **The straightening is genuinely useful bookkeeping.** `π ↦ π − σ²` turns the syndrome parabolas
   into lines; the syndrome `(s,e)` becomes (slope, intercept). Any future argument in the
   `(σ,π)`-plane should use these coordinates.
2. **The Eisenstein form, a fourth independent appearance.** `π̃ = −(a²+ab+b²)`. Every reformulation
   of this problem produces `Q(a,b) = a²+ab+b²`, disc `−3`. That is now four for four
   (`PENDING_INSIGHTS` P1's framing survives even though its dichotomy was refuted).
3. **`k = 2` on `Γ`** — the parabola has no three collinear points, verified. A free hypothesis for
   any future incidence attempt.
4. **The restricted-slope formulation, which is a well-posed non-standard problem.** The structured
   incidences are exactly those where the point `P` and the line `L` satisfy `−slope(L) − σ(P) ∈ μ_n`:
   > **point–line incidences in which each point only "sees" lines whose slope lies in its own
   > translate of a multiplicative subgroup.**
   No such theorem exists. It is the honest statement of what would be needed, and it is not an
   incidence theorem in the usual sense — the subgroup condition is arithmetic, not geometric.
   `[CLEAN UNKNOWN]`

---

## 5. Status

| item | tag |
|---|---|
| `π ↦ π − σ²` straightens the syndrome parabolas into lines `π̃ = −sσ + e` | **[DERIV]** |
| `Q̃ = {(a+b, −(a²+ab+b²))}`, `\|Q̃\| = n(n+1)/2`, injective | **[DERIV + MEASURED ✓]** |
| each `μ_n`-multiset gives 3 collinear points of `Q̃`; structured count verified exactly | **[MEASURED ✓]** |
| `Γ` has `k = 2` (no three collinear) — Rudnev's hypothesis is optimal here | **[MEASURED ✓]** |
| **`spurious/structured = p/n − 1` exactly** (8.1 / 15.1 / 35.0, predicted to the digit) | **[MEASURED]** |
| squared loss grows like `n/2` (3.6, 7.1, 16.5) | **[MEASURED]** |
| **`Σ_L\|Q̃∩L\|² = Np + #{pairs with distinct σ} ≈ 0.75n⁴` — a double count, arithmetic-free** | **[DERIV + MEASURED]** |
| ⟹ **even a perfect incidence bound gives `O(n⁴)`; the tool is not the problem** | **[DERIV — decisive]** |
| the Eisenstein form appears for the **fourth** independent time | **[DERIV]** |
| what would be needed: point–line incidences with slopes restricted to a subgroup translate | **[CLEAN UNKNOWN]** |
