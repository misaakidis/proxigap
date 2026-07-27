# Why `n = 2^v` is load-bearing: **one closure property**, five instances, and an honest counterweight

*2026-07-27. `(C3)` — "must use `n = 2^v`" — was **downgraded** in
`RECONCILIATION_with_the_validation_audit.md` §C-5 as over-drawn, and rightly: Conj:SA itself holds
at `3 ∣ n`. But five separate results across this corpus do fail without it, and they are not five
facts. **They are one fact, and it is an `iff`.** This note states it, proves it, lists the instances,
and then says plainly where `(C3)` is not needed and where being a power of two actively supplies the
difficulty.*

---

## 1. `[THM — the closure property, and it is exactly `n = 2^v`]`

Let `w ⩾ 2`, let `d₀` be the least power of two exceeding `w` (so blocks are the cosets of `μ_{d₀}`),
and assume `d₀ ∣ n` so that blocks exist.

**Definition.** A set is **core-invisible** if its first `w` power sums all vanish.

**(a) Which subgroup cosets are core-invisible.** For `d ∣ n`, the coset `xμ_d` has
`p_k = x^k Σ_{ζ ∈ μ_d} ζ^k = 0` unless `d ∣ k`. So

```text
      xμ_d  is core-invisible   ⟺   d > w .
```

**(b) `⇐`** If `n = 2^v`, every `d ∣ n` is a power of two, and `d > w` forces `d ⩾ d₀`, hence
`μ_{d₀} ⊆ μ_d` and `xμ_d ⊇ xμ_{d₀}` — **a block**.

**(c) `⇒`** If `q ∣ n` with `q` odd, `q > 1`, put `d = (d₀/2)·q`. Then `d ∣ n`, `d ⩾ 3d₀/2 > d₀ > w`
so `xμ_d` is core-invisible, and the 2-part of `d` is `d₀/2 < d₀`, so `d₀ ∤ d` and `μ_{d₀} ⊄ μ_d`.
Moreover `|xμ_d ∩ yμ_{d₀}| ⩽ |μ_d ∩ μ_{d₀}| = gcd(d, d₀) = d₀/2 < d₀`, so `xμ_d` contains **no**
block. It is core-invisible **and block-free**. `∎`

```text
      ┌────────────────────────────────────────────────────────────────────────────┐
      │   Every core-invisible subgroup coset contains a block   ⟺   n = 2^v .     │
      └────────────────────────────────────────────────────────────────────────────┘
```

`[VERIFIED]` escaping divisors (`d > w`, `d₀ ∤ d`):

| `n` | `w` | `d₀` | divisors `> w` | **escape block-freeness** |
|---|---|---|---|---|
| 32 | 2 | 4 | 4, 8, 16, 32 | **none** |
| 32 | 3 | 4 | 4, 8, 16, 32 | **none** |
| 64 | 4 | 8 | 8, 16, 32, 64 | **none** |
| 24 | 2 | 4 | 3, 4, 6, 8, 12, 24 | **3, 6** |
| 20 | 2 | 4 | 4, 5, 10, 20 | **5, 10** |
| 28 | 2 | 4 | 4, 7, 14, 28 | **7, 14** |
| 44 | 2 | 4 | 4, 11, 22, 44 | **11, 22** |

> ### `n = 2^v` is not a simplification. It is the statement that **the degeneracy set is closed under
> the block decomposition** — that "core-invisible" and "block-containing" coincide on subgroup
> cosets. Everything below is that one fact firing.

---

## 2. The five instances

### `I1` — `h_max = O(1)` is **false** for `3 ∣ n`

`h(0,0) = n/3` if `3 ∣ n`, `0` otherwise: `e₁ = e₂ = 0` forces the cubic `X³ − e₃`, so a multiset over
`(0,0)` is the set of three cube roots of `e₃`, in `μ_n` iff `ω ∈ μ_n`. Then `{x, ωx, ω²x}` for every
`x`, coinciding under `x ↦ ωx`. **Verified 22/22** (`n = 24, 48, 96, 192, 384` give `8, 16, 32, 64,
128`; `n = 16 … 512` give `0`). These are the `μ_3`-cosets — the `q = 3` case of §1(c).

`[AND IT DERIVES A NUMBER THE OTHER LANE COMPUTED INDEPENDENTLY]`
`Exc(0,0) = 72·C(n/3, 2) = 4n(n−3) = 4n² − 12n`, matching `RECONCILIATION` §C-5 exactly at
`n = 12, 24, 48, 96, 192` (`432, 2016, 8640, 35712, 145152`).

### `I2` — the `m = 3` ratio cap

For a fixed ratio `r`, at most **2** multisets over a syndrome contain a pair of ratio `r` — from
`x²(1+r+r²) − e₁x(1+r) + e₂ = 0` — **provided `1 + r + r² ≠ 0`**, i.e. `r` not of order 3, i.e.
needing `3 ∤ n`. Measured over every syndrome at 18 `(n,p)` pairs: max per ratio `= 2` for `3 ∤ n`,
and `= n/3` (`8, 16, 32` at `n = 24, 48, 96`) for `3 ∣ n`.

`[THE CONTRAST THAT PROVES THE MECHANISM]` the **product** cap `σ_P² − e₁σ_P + (e₂ − c) = 0` is
**monic**, has no degenerate case, and measures `2` everywhere — **including at `3 ∣ n`**. Only the
ratio cap sees the subgroup.

### `I3` — the shape cap at growing `w`

`deg C_w = w` independent of `m`, degenerating exactly when `D_w(R) = 0` ⟺ the shape extends to a
**core-invisible** set. Block-freeness removes those degeneracies **iff §1 holds**. Witness at
`n = 20`, `w = 2`: the four `μ₅`-cosets at `z = (0,0)` are core-invisible, **block-free**, satisfy
`D₂ = 0`, and four of them share one shape against a cap of 2.

### `I4` — the generator list is short

The order-6 mechanism (`z + z⁵ = 1`, Alon–Bourgain Claim 3.2) needs `6 ∣ n`, hence `3 ∣ n`:
**unavailable**. The order-4 mechanism (quadrature, `x² + y² = 0`) needs `4 ∣ n`: **always
available**. Two independent papers reach for exactly these — Alon–Bourgain's Claim 3.2 is the
order-6 one, and KSV §6's `A ⩾ 9` construction is built from `ζ₄` and `ζ₆`.

### `I5` — the literature's own hypotheses split on it

Alon–Bourgain's 3-term theorem requires `6 ∤ d`, so `2^v` is their **good** case. Their 4-term
construction requires `d` **odd** (`−1 ∉ μ_d`), which excludes `2^v` **outright**. Lam–Leung: every
vanishing sum of `2^v`-th roots of unity is a disjoint union of pairs `{ζ, −ζ}`, the only minimal sum
being `1 + (−1) = 0`.

---

## 3. `[THE COUNTERWEIGHT]` where `(C3)` is over-drawn, and where it hurts

**(a) Conj:SA itself does not need it.** `RECONCILIATION` §C-5 settles this: at `3 ∣ n`,
`h_max = n/3` and yet Conj:SA **holds** — window sums `4.000, 3.938, 4.287, 4.087, 3.587` across five
scales — because `Exc(0,0) = 4n² − 12n = O(n²)` is absorbed with room. **`h_max` and `Exc` come
apart.** Every instance in §2 is a *pointwise* (`ℓ^∞`) statement, and that is exactly where `(C3)`
bites — and nowhere else. **`(C4)`, the interval, remains the real constraint.**

**(b) Much of the corpus does not need it.** `THRESH.STRATIFIED.TIGHT` "was stated for `n = 2^v`; the
2-adic level structure was a convenience, not a hypothesis" — it generalises verbatim, with
`c_d = #{r ⩽ w : gcd(r,n) = n/d} ≈ wφ(d)/n` at every `n`. Lemma 6 (rotation normalisation), the exact
`R`-moments `Σ_z R = n²p` and `Σ_z R² = n²p + n³(n−1)`, the shape-cap algebra `deg C_w = w`, and the
product cap are all valid at every `n`.

**(c) It supplies the difficulty as well as removing it.** `4 ∣ 2^v` hands us the **quadrature**
family — the dominant collision generator, capped at 2 per syndrome, and the driver of **every**
observed `h ⩾ 3` event (5/5, each one a quadrature pair plus one residue arrival). And `−1 ∈ μ_n`
makes degenerate solutions unavoidable, which is precisely what excludes us from Alon–Bourgain's
4-term construction.

> ### Being a power of two removes the order-3 degeneracies and **supplies** the order-4 ones. It is
> not a simplification — it is a *change of degeneracy set*, chosen so that the set left behind is
> exactly the one the block decomposition already handles.

**(d) `[SCOPE LIMIT — the natural sixth instance was tested and came back NEGATIVE]`** The obvious
extension of §1 is to the monodromy side: the `k = 3` twist spectrum of `(V)` was reported with a
sharp dichotomy on `3 ∣ s` (`p²` when `3 ∤ s`, `Θ(p³)` when `3 ∣ s`), which would have been the
`q = 3` case of §1(c) appearing a sixth time — and it was explicitly offered as "your Eisenstein
locus again … two independent threads, same exceptional locus, worth a shared name."

**That dichotomy has since been withdrawn by the lane that produced it.** The corrected result is
that non-paired twist components sit at `p^{k−1+1/2}` — `p^{5/2}` at `k=3`, `p^{7/2}` at `k=4` —
**for both `3 ∣ s` and `3 ∤ s`**, with `3 ∣ s` enhanced by only `+0.6` against `+0.5`; the apparent
`p²` came from `d = 2`, a degenerate outlier with four multisets (`NEG.D2.DEGENERATE`). Pushing `d`
to 70 at fixed `p` shows the law flat-to-decaying with no `d`-dependence.

> **So the closure property does *not* explain the twist spectrum.** §1 is a statement about
> subgroup-coset degeneracies of the **syndrome/fibre** picture, and it does not transport to the
> `ℓ`-adic side. Recorded because it is a genuine failed prediction of the thesis, not an untested
> extension — and because `(V)`'s `k=3` checkpoint **passes on our parameters for a different reason
> than `3 ∤ s`.**

---

## 4. `[THE CORRECT STATEMENT OF (C3)]`

Not *"we must use `n = 2^v`"*, but:

> **(C3′)** `n = 2^v` **is** the closure property of §1: core-invisible subgroup cosets and
> block-containing sets coincide. It is load-bearing for every **pointwise / `ℓ^∞`** statement —
> `h_max`, the ratio cap, the removal of the shape cap's degeneracies, the shortness of the generator
> list — and it is **not** required for Conj:SA, for the stratified threshold, or for the algebra of
> any of the cap theorems. It cannot be weakened: §1(c) shows **any** odd divisor `> 1` produces a
> core-invisible block-free coset.

Two consequences worth carrying:

1. **A proof of any pointwise statement must use `(C3)`, and now we know the shape of the use**: it
   must rule out core-invisible block-free cosets, and at `n = 2^v` that is automatic rather than an
   extra argument.
2. **Conversely, a pointwise result proved *without* invoking §1 is suspect** — it would have to hold
   at `3 ∣ n`, where `h_max = n/3` refutes the strongest such statements outright.

---

## 5. Status

| item | tag |
|---|---|
| **`n = 2^v` ⟺ every core-invisible subgroup coset contains a block** (with `d₀ ∣ n`) | **[THM — the unifying fact]** |
| escaping divisors: none at `n = 32, 64`; `{3,6}` at 24, `{5,10}` at 20, `{7,14}` at 28, `{11,22}` at 44 | **[VERIFIED]** |
| `I1` `h(0,0) = n/3` for `3 ∣ n` — the `μ₃` case | **[THM + VERIFIED 22/22]** |
| ⟹ `Exc(0,0) = 72·C(n/3,2) = 4n² − 12n`, matching the other lane's independent figure exactly | **[DERIV — cross-lane confirmation, 5/5]** |
| `I2` ratio cap needs `1+r+r² ≠ 0`; product cap is monic and survives `3 ∣ n` | **[THM + VERIFIED, 18 (n,p)]** |
| `I3` shape-cap degeneracy = core-invisibility; `μ₅`-cosets at `n = 20` are the counterexample | **[THM + VERIFIED]** |
| `I4` order-6 needs `3 ∣ n` (unavailable); order-4 needs `4 ∣ n` (always) | **[DERIV + LIT]** |
| `I5` Alon–Bourgain need `6 ∤ d` (good) and `d` odd (excludes us); Lam–Leung `{ζ,−ζ}` pairs | **[LIT]** |
| **`[COUNTERWEIGHT]` Conj:SA holds at `3 ∣ n`; `(C3)` constrains the pointwise route only** | **[LIT — corpus, stands]** |
| `THRESH.STRATIFIED.TIGHT`, Lemma 6, the `R`-moments, the cap algebra: all valid at every `n` | **[LIT + DERIV]** |
| **`(C3)` supplies the quadrature family — the driver of every observed `h ⩾ 3` event** | **[MEASURED — it cuts both ways]** |
| **`(C3′)`: it is the closure property, load-bearing exactly for pointwise statements, and cannot be weakened** | **[DERIV — the correct statement]** |
| **`[SCOPE LIMIT]` the thesis does NOT extend to the `(V)` twist spectrum — the `3∣s` dichotomy was withdrawn** | **[NEGATIVE — a failed prediction, recorded]** |
