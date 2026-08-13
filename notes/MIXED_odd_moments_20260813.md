# MIXED — the leftover cannot be small, and is not a convolution fog
**2026-08-13.** One reasoning round on the mixed cell of Proposition G. Analytic
identity plus the geometry of a quarter-turn. Experiment:
`experiments/mixed_odd_moments_20260813.py` (`n=16`: Fourier 320/320; at `h=1`
every mixed leftover has `p₁(G_U)≠0`, and `|C|∈{1,2,3}` with 112 singletons).

---

## 1. Polynomial form of mixed  **[ELEM]**

`P | x^n−1`, `gcd(P(x),P(−x))=1` (no antipodes). Let `i` be a primitive 4th root
(`ω^{n/4}`). Then

```text
    gcd(P(x), P(ix))     locates   D  =  { a ∈ A : ia ∈ A },
    gcd(P(x), P(−ix))    locates   iD,
    P_B  :=  that product          locates   B  =  D ⊔ iD.
```

(The two gcds are distinct because `−a ∉ A`: `ia` rotates forward to `−a`, which
is absent, so `ia` is not a root of the first gcd.) Mixed is

```text
    gcd(P(x), P(−x))  =  1,
    0  <  deg gcd(P(x), P(ix))  <  deg P.
```

Unpaired-G is deg gcd `= 0`; even-G is the two gcds covering all of `A`. Write
`A = B ⊔ C`, `C` with no order-4 partner in `A`. `G_U` locates `{c^2 : c∈C}`.

---

## 2. The Fourier identity, and automatic vanishing  **[ELEM]**

In the group ring, `1_A = (1+i)·1_D + 1_C`. Characters:

```text
    p_k(A)  =  (1 + i^k) p_k(D)  +  p_k(C).
```

Verified 320/320 mixed at `(p,h)=(17,1)` and 64/64 at `(97,1)`. On the cell
`p_k(A)=0` for `k=1,…,h`, so `C` solves the *inhomogeneous* moment problem

```text
    p_k(C)  =  −(1 + i^k) p_k(D),     k = 1, …, h.
```

Now `1+i^k = 0` iff `k ≡ 2 (mod 4)`. Those frequencies are killed by every
quarter-turn chord, independently of `D`:

```text
    k ≡ 2 (mod 4),  k ≤ h   ⟹   p_k(C)  =  0.
```

The leftover inherits a **lacunary gap on the arithmetic progression `2,6,10,…`**,
not a consecutive gap. That is the whole of the “convolution”: even-not-multiple-
of-4 moments of `C` vanish for free; the other moments of `C` cancel an explicit
twist of `D`.

Push to `G_U`: `p_k(G_U)=p_{2k}(C)`, so

```text
    p_{2j+1}(G_U)  =  p_{4j+2}(C)  =  0     whenever  4j+2 ≤ h.
```

Odd moments of the unpaired leftover vanish, as far as `h` reaches. At `h=1` this
list is empty: measured `p₁(G_U)=0` on **0/320** mixed. The mechanism starts at
`h≥2` (`p₁(G_U)=p₂(C)=0`).

---

## 3. Lemma O — unpaired locators cannot be odd-moment-flat  **[ELEM]**

Newton–Girard, `k e_k = ∑_{i=1}^k (−1)^{i−1} e_{k−i} p_i`, `char > s`.

> **Lemma O.** Let `Q` be squarefree, `Q | y^N−1`, `gcd(Q(y),Q(−y))=1`, `deg Q=s`,
> `char > s`. If `p_1=p_3=⋯=p_{2m−1}=0` and `2m−1 ≥ s` (all odd power sums up to
> degree), then all odd `e_k` vanish. An even-degree `Q` is then an even
> polynomial, contradicting `gcd=1`. An odd-degree `Q` is an odd polynomial, so
> `Q(0)=0`, contradicting roots on `μ_N`. **No such `Q` exists.**

*Induction.* `k=1`: `p_1+e_1=0` ⇒ `e_1=0`. At odd `k`, every cross term is
(odd `e` already zero)×(even `p`) or (even `e`)×(odd `p` already zero), leaving
`k e_k = p_k`. Thus `p_k=0 ⇒ e_k=0`. (`p ∤ k` because `k ≤ s < p` at prize
scale; at `n=16` the same.) □

Special cases worth naming:

- deg 3, `p_1=p_3=0`: `p_3=3e_3` ⇒ `e_3=0` ⇒ a root is `0`. Empty. Needs
  `h≥6` so that `p_3(G_U)=p_6(C)` is inherited.
- deg 4, `p_1=p_3=0`: `e_1=e_3=0` ⇒ `Q(y)=y^4+e_2 y^2+e_4`, even. Empty at
  `h≥6`.

---

## 4. The leftover is large  **[ELEM, for `h` large]**

`G_U` is unpaired of degree `|C|`, and inherits the first `m = 1+⌊(h−2)/4⌋`
odd moments (`h≥2`). Lemma O forbids `|C| ≤ 2m−1 ≈ h/2`. Hence

```text
    mixed, h ≥ 2:     |C| ≥ 3          (U′ on G_U, p₁(G_U)=0),
    mixed, h ≥ 6:     |C| ≥ 5          (deg 3 and 4 die),
    mixed, h large:   |C|  >  h/2      (Lemma O).
```

At `h=1` none of this fires: measured `|C|` histogram `1:112, 2:144, 3:64`. Mixed
at the first gap is **almost-even plus one or two points** — a dressing, not a
fog. Those dressings are exactly what Lemma O kills as soon as odd moments exist.

Geometrically: a quarter-turn chord `{γ(a),γ(ia)}` on the rational normal curve
has vector sum supported off the coordinates `k≡2 (mod 4)` (`1+i^k=0` there).
A singleton `{c}` can cancel `p_1` of a pile of chords; it cannot cancel `h`
moments, nor can a GV triangle once `p_3(G_U)` is inherited. The leftover that
cancels a half-Kummer fragment must itself be larger than the gap.

D2 consequence: `B` and `C` are **not** solutions. Mixed minimals are irreducible
as kernel elements but reducible as sets. There is no “crystal plus a triangle”
decomposition of a mixed solution when `h≥6`. The triangle cannot pay the chord
sum.

---

## 5. Geometry of the quarter-turn

Multiplication by `i` is the deck transformation of Kummer `x ↦ x^4` that rotates
the fibre over `0,∞` — the two points of the kiss (`SHAPES_kiss`). Full invariance
`A=iA` would require `−a∈A` as well (`i^2=−1`), forbidden by `gcd(P,P(−x))=1`.
So a mixed locator is **partially** invariant under a deck transformation that
cannot be completed to a Kummer pullback. That is why it is not crystal (E) and
not freely unpaired (U): it is stuck halfway around the fibre.

The inhomogeneous target `v_k=−(1+i^k)p_k(D)` lies in the **crystal Fourier
directions** of `BRAINSTORM` §6 (the modes that do not cancel). Mixed is the
fibre of `Φ_h` over a crystal-shaped vector, cut to `{0,1}` with support
constraints. Bounding that fibre is not the same as bounding `ker Φ_h`, but the
target is the worst one — the directions where `G(t)` is large.

---

## 6. What this does to the last line

The mixed cell is now an identity, not a name:

```text
    P = P_B P_C,   P_B = gcd(P, P(ix)) · gcd(P, P(−ix)),
    p_k(C) = −(1+i^k) p_k(D),
    p_{4j+2}(C) = 0  (automatic),
    G_U unpaired, odd-moment-flat as far as h, hence |C| > h/2.
```

It does **not** close S-B″: `|C|>h/2` is a lower bound. D3 wants small excess.
The content is the other direction from “convolution might hide a small
accidental next to pairs.” It cannot. Small leftovers are a `h=1` phenomenon
(112 singletons at `n=16`), and they die when the odd jet of `G_U` appears.

The remaining problem is a *large* unpaired `C` cancelling a quarter-turn
fragment `D` on the complementary frequencies (`k ≢ 2 mod 4`). That is still
S-B″, with the mixing explicit.
