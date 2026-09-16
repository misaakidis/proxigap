# The exterior-algebra chain, and the rate-1/2 census in closed form

*Harness: `experiments/ns1003er_exterior.py` — `PASS E1 E2 E3 E4 E4b E5 E6 E7 E8 E8b E9 E10`, 4 s, stdlib
only, characteristic zero throughout. Companion to `notes/THE_OCTAVE_MAP_20260916.md` (§35), several of
whose measured facts become theorems here.*

## 0. The object

The locator's coefficients **are** the exterior algebra. For `T ⊂ μ_n`,

```
    P_T(y) = prod_{tau in T} (1 + y·zeta^tau) = sum_j e_j(T)·y^j
```

is the total exterior power of the span of `{zeta^tau}`, and `Λ(U ⊕ V) = ΛU ⊗ ΛV` says exactly that `P` is
multiplicative on disjoint unions. That one sentence is the whole chain's engine, because on
`1 + y^a·K[[y]]` the functional `[y^a]` is **additive** — the cross terms only start at `y^{2a}` — so the
certificate is a homomorphism, not a combinatorial count.

## 1. The chain

**(E1) Multiplicativity.** `P_{A ⊔ B} = P_A · P_B`. `[P]`

**(E2) Vanishing = antipodal balance.** For `n = 2^k`, `ker(ℤ[ℤ/n] ↠ ℤ[ζ_n]) = (1 + x^{n/2})`, whose
elements are exactly the antipodally balanced vectors. Hence

```
    e_j(T) = 0   <=>   #{S ∈ C(T,j) : sum S ≡ x}  =  #{S : sum S ≡ x + n/2}   for every x ∈ Z/n.
```

No positivity and no Lam–Leung citation is needed at a 2-power conductor — this *is* Lam–Leung's relation
module, and at `n = 2^k` it is the elementary cyclotomic factorisation `x^n − 1 = (x^{n/2}−1)(x^{n/2}+1)`.
`[P] [T]` — 32 072 `(T,j)` pairs in the harness, 80 064 in the scratch run, zero disagreements.

**(E3) The descent step.** `e_1(T) = 0` iff `T = σT'` for a unique `T' ⊂ ℤ/(n/2)`, where
`σT' = {τ, τ + n/2}`. Then `P_T(y) = P_{T'}(y²)` with signs: `e_{2i}(T) = (−1)^i e_i(T')` and
`e_{2i+1}(T) = 0`. `[P]`

**(E4) THE DESCENT THEOREM.** Let `L = ⌈log₂ a⌉`. Then

> `e_1(T) = ⋯ = e_{a−1}(T) = 0`  **iff**  `T` is a disjoint union of `μ_{2^L}`-cosets.

so `2^L | t`, and `e_a(T) = 0` unless `2^L | a`. `[P] [T]` — exhaustive over **all** `(t,a)` at `n = 8, 16`
in the harness and `n = 32` in the scratch run, zero mismatches.

This is §65's shell closure **made sharp**: §65 gives period `n/2^{⌊log₂(a−1)⌋}`, exactly one octave
weaker. At `n = 16, a = 4` §65 gives "union of `μ_2`-cosets"; the truth is the four `μ_4`-cosets.

**(E4b) The reciprocal symmetry.** On `μ_n`, conjugation is inversion, so
`e_{t−j}(T) = e_t(T)·conj(e_j(T))` with `e_t(T)` a root of unity, never zero. Hence
`e_{t−j}(T) = 0 ⟺ e_j(T) = 0`: the **suffix** window is the prefix window in disguise and E4 covers it too.
`[P] [T]`

**(E5) The subset-sum count.** A full antipodal pair contributes `ζ^c + ζ^{c+n/2} = 0` to `e_1`, so
`e_1(T_0)` depends only on the **pair-free part** of `T_0`, and distinct pair-free parts give distinct
values (their difference would have to be balanced, and a pair-free set has no balanced part). So

```
    #{ e_1(T_0) : T_0 ⊂ mu_N, |T_0| = k }  =  sum_{f ≡ k (2), f ≤ k, (k−f)/2 ≤ N/2 − f}  C(N/2, f)·2^f.
```

`[P] [T]` — exact at all 27 tested `(N,k)`, `N` up to 32.

**(E6) THE RATE-1/2 CENSUS THEOREM.** At `n = 2^k`, rate 1/2, coordinate line `X^a`, `t = n/2 − a`:

> ```
>     census(n, a)  =  (3^{n/(2a)} − 1)/2     if a is a power of two,
>                   =  0                       otherwise.
> ```

`[P] [T]` — reproduces the exhaustive characteristic-zero census at **every** rung of `n = 4, 8, 16`.

*Why the 3.* After the descent a certificate is exactly a pair-free subset of `μ_{n/a}`, i.e. a choice for
each of the `n/2a` antipodal pairs among three states — absent, this representative, the other one — and
the census is the number of such choices of the right parity. `3^{n/2a}` is three states per pair; the
`(· − 1)/2` is the parity split.

*Why the zero.* At rate 1/2, `a` odd forces `t = n/2 − a` odd, and `e_1(T) = 0` forces `|T|` even. More
generally `2^L | t ⟺ 2^L | a ⟺ a = 2^L`. One line, and it accounts for every empty rung.

## 2. What was measured yesterday and is proved today

| §35 said | status there | now |
|---|---|---|
| the octave map preserves the census | `[T]`, measured at `n = 4 … 256` | **`[P]`** — `n/(2a)` is invariant under `(n,a) → (2n,2a)`, so E6 gives it for every `n` at once |
| census 4 ⟺ `w^4 = −1` (antiperiodic) | `[T]`, measured | **`[P]`** — `w = ω^{r₁+r₂}`, `ω` of order 8, so `w^4 = (−1)^{r₁+r₂}`; the census is the orbit count of `r ↦ (r₁+r₂) − r` on `ℤ/8`: **4** when the sum is odd (no fixed point), **3** when even (two). The "4" is a fixed-point count. (E8b) |
| rungs 5, 6, 7 at `n = 16` are empty | `[T]`, observed | **`[P]`** — `a` odd ⟹ `t` odd ⟹ `e_1 = 0` impossible; `a = 6` ⟹ `2^3 ∤ t = 2` |
| the octave has exactly one defect, at `(8,1,2) → (16,2,4)` | `[T]` | **explained** — E4 covers prefix windows and E4b covers suffix ones; at `n = 16, t = 6` the prefix `e_1 = 0` and the suffix `e_5 = 0` are the *same* 56 sets, while `e_3 = 0` is the self-reciprocal **middle**, 392 sets. §35's single defect is the single middle window of that table. |

The census sequence along a ray is now explicit: `n/2a = 2` gives 4, `= 4` gives 40, `= 8` gives 3280,
`= 16` gives 21 523 360 — i.e. `(3^{n/2a} − 1)/2`, invariant along each octave ray and exploding across
rays.

## 3. The prize

`n = 2^20`, `k = n/2`, `a* = 8193 = 2^13 + 1`, `t* = 516095`.

> **`a*` is not a power of two, so `census(2^20, 8193) = 0`: at the prize's parameters nothing at all
> pierces the coordinate line.** `[P]`

Simpler still: `a*` is odd, so `t*` is odd, so `e_1(T) = 0` is impossible. For scale, the neighbouring
powers of two are enormous — `census(2^20, 2^13) = (3^64 − 1)/2` has 31 digits and
`census(2^20, 2^14) = (3^32 − 1)/2 = 926 510 094 425 920` — so the vanishing at `a*` is a parity accident
of the prize's rung, not smallness.

This is a real but narrow piece of O2: it closes the **coordinate-line stratum** at the prize's
parameters, completely and in closed form.

## 4. The residue — what the chain does not cover

Everything above is the **prefix window** (equivalently, by E4b, the suffix window): lines whose support
sits in a single residue class modulo a power of two, which is exactly the coordinate family `X^a` and the
two-term family `X^{t+s} − w X^{t−s}`. In the line-side dictionary,

```
    piercing:  [y^i]( C^(y)·P_T(1/y) ) = 0  for i = 1..a−1,        C^(y) = sum_l (−1)^l C_l y^l,
    certificate:  −[y^0] of the same product,
```

and a general line gives a **middle** window, where `[y^i]` is not a homomorphism on the relevant group and
the descent does not start. That is S2, and **S2 is unowned.**

`o026cz_ground_truth16.py` shows that at `(16,8,4)` the maximum over *all* `17^7` lines is attained exactly
on the two single-class lines `{4}` and `{2,6}` — one conductor of evidence that the prefix case is
extremal. That is evidence, not a proof, and the honest status of "the maximum is attained on a
single-class line" is `[C]`.

Two further limits, unchanged: the chain is characteristic-zero and says nothing about the 2-adic
valuation questions ((K1)'s upper bound, (DEPTH2)); and the prize's own δ* also needs S1e, S3 (`≈2^84`
nodes) and S4, none of which is touched here.

## 4b. The middle window, classified — and it is (RSC)

The residue of §4 is not formless. Take the one window the descent cannot reach: the **self-reciprocal
middle** `j = t/2`. Every solution of `e_{t/2}(T) = 0` that I can find falls into one of three families,
and each is *proved* sufficient:

- **(a) `T` is a union of antipodal pairs.** Then `e_1(T) = 0` and E4 already covers it.
- **(b) `T` contains a `μ_d`-coset `C`, `d ≥ 4`.** Then `P_T = P_C·P_D` with `P_C = 1 − y^d ζ^{dr}`, so
  `e_j(T) = e_j(D)` with `|D| = t − d < j`, which vanishes for free. Pure (E1).
- **(c) `T = {r, r + n/2} ⊔ B` with `B` REFLECTIVE about `r`** (`B = 2r − B`).

**Proof of (c), for every `n` and every even `t`.** `P_A = 1 − y²ζ^{2r}`, so
`e_j(T) = e_j(B) − ζ^{2r}e_{j−2}(B)` with `j = t/2`, `|B| = t−2`. Reflectivity gives
`conj(e_i(B)) = ζ^{−2ri}e_i(B)` and `e_{t−2}(B) = ζ^{r(t−2)}`. E4b applied to `B` turns `e_j(B)` into
`e_{t−2}(B)·conj(e_{t/2−2}(B)) = ζ^{r(t−2)}·ζ^{−2r(t/2−2)}·e_{t/2−2}(B) = ζ^{2r}e_{t/2−2}(B)`. Hence
`e_j(T) = 0` identically. `[P]`

Equivalently, the condition on `B` is

```
    conj(e_1(B)) = zeta^{-2r} · e_1(B),
```

i.e. **the ideal `(e_1(B))` is stable under complex conjugation** — which is exactly the self-conjugacy
hypothesis of **(RSC)**, an open item of this campaign (ledger task #35: *"self-conjugacy of the central
record forces reflectivity of `T'`"*). Here self-conjugacy and reflectivity appear as two readings of the
same equation, on the one window the descent misses.

| `(n, t)` | `e_{t/2}(T) = 0` | (a) antipodal | (b) has a coset | (c) reflective | unexplained |
|---|---|---|---|---|---|
| (16, 4) | 52 | 4 | 0 | 48 | **0** |
| (16, 6) | 392 | 56 | 240 | 96 | **0** |
| (32, 4) | 232 | 8 | 0 | 224 | **0** |
| (32, 6) | 4 816 | 560 | 2 912 | 1 344 | **0** |

The three families are each `[P]`. Their **exhaustiveness** is `[T]` — four instances, not a proof — and
that is the honest status: I have not shown there is no fifth family at a larger conductor.

So the chain's state is: prefix and suffix windows closed in closed form; the middle window reduced to a
trichotomy whose only non-trivial member is reflectivity. **Closing the exterior chain means closing
(RSC).** That is a much smaller target than "general lines", but it is not closed here.

## 5. Corrections

- `[X]` In §35 I wrote that the census invariance under the octave map was *measured, not derived*, and
  explicitly withdrew a derivation from §31's closed form. E6 now derives it — from a different closed
  form, the one proved here. The §35 withdrawal stands (that derivation was wrong); the conclusion is now
  `[P]` for a different reason.
- `[X]` §35's framing "boundedness is a filling-time condition, and `a = t = n/4` is the unique rung where
  the window is exactly long enough" is too vague to be right. E6 gives the exact statement: the census is
  nonzero exactly at rungs that are powers of two, and on those it is `(3^{n/2a} − 1)/2` — which *grows*
  as `a` shrinks, without a threshold. There is no filling time; there is a divisibility condition and a
  closed form.

**Fence.** Characteristic zero throughout. Every `e_j` is computed exactly in `ℤ[ζ_n]` on the basis
`1, z, …, z^{n/2−1}` with `z^{n/2} = −1`, so no finite field and no 2-adic place enters; a failure points
at the counting, never at the arithmetic. The single arithmetic input is
`ker(ℤ[ℤ/n] ↠ ℤ[ζ_n]) = (1 + x^{n/2})` for `n` a power of two.

**The prize is not proved.**
