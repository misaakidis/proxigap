# THE STORY FOR A NEWCOMER — the digital mechanics of records on smooth domains

**2026-09-10.** An orientation document for someone arriving now. It explains, mechanically and with pictures,
*why the arithmetic of the smooth domain behaves the way the ledgers say it does*: why everything is digits,
parities, folds and carries; where `±i`, `√2`, `ζ_8` and `π` live; which of the familiar framings (2-adic, digital,
Boolean/ANF, Euclidean, trigonometric) are the same thing and which are not. It is written after
`notes/PRIZE_PROOF_NS1003_20260907.md` §§98–110 and uses only what is proved there or measured there, with the
status of every claim marked: **[P]** proved, **[T]** tested (measured at the conductors named), **[D]** discussion.
Part I gives the mechanism; Part II (§§8–11) takes the framings and the words one by one. It does not restate the proof chain; for that read `THE_GENERAL_CHAIN.md`. It ends, as every document of this
campaign ends, with the line that is still true: **the prize is not proved.**

Read it with a pencil. Every picture below is at `h = 16` (roots of unity of order `2h = 32`), small enough to
check by hand and large enough to show the pattern.

---

# Part I — the mechanism

## 0. What the objects are, in one page

**The domain.** The smooth domain is `μ_{2h}`, the `2h`-th roots of unity, `h = 2^k`, sitting inside the prime field
`𝔽_r` of the deployed code. Write `ζ` for a primitive `2h`-th root; a position on the domain is an exponent
`s ∈ ℤ/2h`, the point is `ζ^s`. This is the domain FFTs and FRI use, and *smooth* means exactly *a power of two*.

**The records.** For a set of positions `T ⊆ ℤ/2h`, the `j`-th record is the elementary symmetric function

```
e_j(T) = Σ_{X ⊆ T, |X| = j} ζ^{ΣX}          (an element of ℤ[ζ], the ring of the roots of unity)
```

It is the coefficient of `X^j` in `E_T(X) = ∏_{s∈T}(1 + ζ^s X)`. The campaign's chain (`THE_GENERAL_CHAIN.md`) turns
the safety half of the prize into a question about these numbers: *can a record vanish?* A vanishing sum of
`2`-power roots of unity is always a sum of antipodal pairs `ζ^s + ζ^{s+h} = 0` (Rédei, de Bruijn, Lam–Leung), so the
sets that matter are the **pair-free** ones, with no two positions `h` apart. **Safety(`j`)** is the statement that
no pair-free `T` with `|T| ≥ j` has `e_j(T) = 0`. This document is about *why that statement has the shape it has*,
not about whether it is proved (it is not, in general; see §12).

**The fold.** Squaring, `ζ^s ↦ ζ^{2s}`, maps `μ_{2h}` onto `μ_h`. Its fibres are the antipodal pairs
`{ζ^s, −ζ^s}`. A pair-free set is exactly a **section** of the fold: it picks at most one point over each point of
the smaller circle, and the choice is one bit per point, the sign. The families studied in the ledgers are of this
kind: take the lower half `[0,h)`, remove a few **walls** (the two-wall family removes `0` and `d`), and then
**flip** some of the remaining positions to their antipodes, `s ↦ s + h`. A **section** is one such choice of
flips; there are `2^{h−2}` of them for a wall pair.

**The prime.** `2` matters and no other prime does, for a reason that is the whole of §2: in `ℤ[ζ_{2h}]` the prime
`2` is *totally ramified*. Everything below is the consequence of that one fact.

---

## 1. The circle, folded

Draw `μ_32` as 32 points on a circle. Squaring sends the circle to `μ_16`, then to `μ_8`, `μ_4`, `μ_2 = {±1}`,
`μ_1 = {1}`. Each step halves the number of points and identifies antipodes:

```
   μ_32  (s mod 32)  ──square──▶  μ_16  ──▶  μ_8  ──▶  μ_4  ──▶  μ_2  ──▶  μ_1
    32 points                       16         8        4        2        1

   fibre of the fold over ζ_16^t :  { ζ_32^t ,  ζ_32^{t+16} }  =  { x , −x }
```

This is the tree the whole campaign walks: a *fold tower*. A pair-free set is a section of the top fold. FRI's
folding is this map, applied to the domain. Depth in this tree, counted from the bottom, will turn out to be the
same thing as the `2`-adic weight of §2.

---

## 2. The one number that runs everything: the weight of a root

Take the prime `2` and ask how divisible things are by it inside `ℤ[ζ]`. The answer is unusual: `2` is not a prime
there, it is the `h`-th power of one prime, `𝔭 = (1 − ζ)`:

```
   2 = (unit) · (1 − ζ)^h              one prime above 2, ramification index h, residue field 𝔽_2
```

So there is a valuation `v` with `v(1 − ζ) = 1` and `v(2) = h`, and every nonzero element of the ring is
`(1−ζ)^{v}·(unit)`. Think of `v` as **how many binary digits an element has after the point**: `2` has `h` of them
(one **octave**), `1 − ζ` has one. The `2`-adic size of a root's distance from `1` is then **[P]**

```
   w(s) := v(1 − ζ^s) = 2^{v_2(s)}      (the 2-part of the exponent; w(0) = ∞, w(h) = v(−1 − 1) = v(2) = h)
```

At `h = 16`:

```
   s     : 0   1  2  3  4  5  6  7  8  9 10 11 12 13 14 15   16(= −1)
   w(s)  : ∞   1  2  1  4  1  2  1  8  1  2  1  4  1  2  1   16
```

**The circle unrolled `2`-adically.** Ordinary geometry orders the roots by angle. The prime `2` orders them by
`w(s)`, and the order is upside down from what the eye expects:

```
   weight 16 :  −1                       ← the point CLOSEST to 1 (2-adically −1 ≡ 1, since v(2) = h)
   weight  8 :  ±i          = ζ^{8}, ζ^{24}
   weight  4 :  ζ_8 and its conjugates  = ζ^{4}, ζ^{12}, ζ^{20}, ζ^{28}
   weight  2 :  s ≡ 2 (mod 4)
   weight  1 :  s odd                    ← the primitive roots, the FARTHEST from 1: the horizon
```

This is the fold tower of §1 read from the other end: the weight of a point is the number of folds it survives
before reaching `1`. `−1` is one fold away from `1`, `i` two, `ζ_8` three, an odd root `k+1`. Squaring doubles the
weight (`w(2s) = 2w(s)`), which is why in characteristic `2` squaring is the Frobenius `x ↦ x²`, and why the
"octave" is the right word: one fold is one halving of the domain and one doubling of every weight.

**Why this makes smooth domains special [P].** Three things follow from total ramification, and they are the
mechanism:

1. *One prime, one chain.* The ideals of the local ring are `(1), 𝔭, 𝔭², 𝔭³, …` — a single chain, every two
   elements comparable by divisibility. There is one tree and one notion of depth. (A chain, not an antichain.)
2. *Residue field `𝔽_2`.* Modulo `𝔭` every unit is `1`. So at the leading digit there are no coefficients: when
   several terms of the same minimal weight meet, they either survive (odd count) or cancel (even count).
   **Every cancellation is a parity.**
3. *The Galois group is a `2`-group,* `(ℤ/2h)^× = ⟨−1⟩ × ⟨5⟩`. Modulo `2` its group algebra is a local ring with
   no characters at all: nothing diagonalises, and Fourier analysis is replaced by digit arithmetic (§3).

If the conductor had an odd factor, say `3`, the residue field above `2` would be `𝔽_4`, there would be several
primes, leading digits would carry genuine coefficients, and "thirds" and "cliques" would appear. That is the
world of the sporadic objects (Barker, Turyn). **Thirds and cliques are not part of the smooth mechanism; their
absence is the mechanism.**

---

## 3. Three bases of one ring: positions, digits, carries

Reduce everything modulo `2`. Since `v(2) = h`, that is reduction modulo `𝔭^h`, and the ring becomes

```
   R = 𝔽_2[ζ]/(ζ^h + 1) = 𝔽_2[u]/(u^h),      u := 1 + ζ      (in characteristic 2, ζ^h = −1 = 1)
```

Notice the identification `𝔽_2[ζ]/(ζ^h − 1) = 𝔽_2[ℤ/h]`: modulo `2` the ring *is* the group algebra of the cyclic
group, i.e. the space of `0/1` vectors on `ℤ/h`. So an element of `R` can be written in two bases:

- **Positions** (the `ζ`-basis): `x = Σ_s x_s ζ^s`, a `0/1` vector on `ℤ/h`. This is the *truth table* of a set.
- **Digits** (the `u`-basis): `x = Σ_n x'_n u^n`, its `2`-adic expansion. `v(x)` is the index of the first nonzero digit.

The change of basis is Lucas's theorem **[P]**:

```
   ζ^s = (1 + u)^s = Σ_n C(s,n) u^n = Σ_{n ⊆ s} u^n           (n ⊆ s: the bits of n are among the bits of s)
```

so **digit `n` of a position vector is its sum over all positions `s ⊇ n`** — the superset (Möbius, Reed–Muller)
transform. That transform is exactly the one that takes a Boolean function's truth table to its **algebraic normal
form**. *The `2`-adic digits of a set are the ANF coefficients of its indicator, read as a Boolean function of the
bits of the position.* At `h = 16`:

```
   ζ^5 = (1+u)^5 :  digits  11..11..........      (5 = bits {0,2}; subsets 0,1,4,5)
   ζ^6 = (1+u)^6 :  digits  1.1.1.1.........      (6 = bits {1,2}; subsets 0,2,4,6)
```

One subtlety, and it is where "2-adic" and "Boolean" part company. The Boolean world filters monomials by
*degree*. The ring `R` filters digits by the *integer value* of `n`: `v(x) = min{n : x'_n ≠ 0}` in the ordinary
order of integers. Lower-numbered bits are cheaper than higher-numbered ones, whatever the degree. That is the
**Euclidean** (integer) order, and it is the one that matters because it is the chain of ideals `(u^n)`.

**Carries.** Put `y_b := u^{2^b}`. Then `ζ^s = ∏_b (1 + y_b)^{s_b}` — a position is a product over its bits, which
is the Boolean cube's group algebra — except that in `R` the `y_b` satisfy

```
   y_b² = y_{b+1}        (in the Boolean cube's algebra one would have y_b² = 0)
```

That single relation is the difference between the cyclic group `ℤ/2^k` and the cube `(ℤ/2)^k`: **it is the carry**
(`1 + 1 = 10`). Squaring a digit moves it one place up. So:

> **2-adic = digital = Boolean-with-carries.** The Boolean picture without carries (Reed–Muller) is the
> linearisation; the carries are what the fold adds; and in the ladder of §4 they appear as the elementary symmetric
> functions `e_2, e_3, …` of the flip bits — the second bit of a popcount is a carry.

---

## 4. The mechanism: one rule, applied digit by digit

**The rule [P].** Let `x = Σ_i x_i` be a sum of elements of known weights. Then

> `v(x) ≥ min_i v(x_i)`, with **equality if and only if the number of terms of minimal weight is odd.**

If the count is even the minimal terms cancel and the next digit decides — and "the next digit" is again a count.
This is the ultrametric (strong) triangle inequality plus the residue field `𝔽_2`. Nothing else is ever used.

**The smallest example.** `e_1(T) = Σ_{s∈T} ζ^s = Σ_{s∈T} (1 + w_s)`, with `w_s := ζ^s − 1` of weight `w(s)`.
The terms `1` have weight `0`, and there are `|T|` of them: so `e_1(T)` is a unit iff `|T|` is odd. If `|T|` is even
the `1`s cancel and the odd elements of `T` decide (they are the weight-`1` terms): `v(e_1(T)) = 1` iff `T` has an
odd number of odd elements; otherwise the weight-`2` elements decide; and so on. Try `T = {1,3}`: `v = 2`.
`T = {1,3,5}`: a unit.

**The ladder [P].** Now flip a point: `1 − ζ^sX = (1 + ζ^sX) − 2ζ^sX`. So the record of a section with flip set `F`
is

```
   e_j(T) = Σ_{G ⊆ F} (−2)^{|G|} · ζ^{ΣG} · e_{j−|G|}(V ∖ G)         (V the unflipped set)
```

a polynomial in the flip bits whose coefficient of the monomial `G` carries the weight `2^{|G|}`, i.e. `|G|`
octaves. Reading the record modulo `2, 4, 8, …` therefore reads it *rung by rung*: modulo `2` only the ground term
(no flips) is visible; modulo `4` the single flips enter, linearly; modulo `8` the pairs, quadratically; and the
binary carries of the counts appear as the elementary symmetric functions `e_2(ε), e_3(ε), …` of the flip bits.
Picture it as an **odometer**: each rung is one digit, the flip bits are the wheels, and the carries are the
carries. The **rank law** (§107, `[T]`) says how many independent wheels each rung has: the single records mod `2`
span `h/8 + 2` dimensions, the pairs `3h/8 + 3` — fixed fractions of `h`, so the rungs exhaust the `h − 2` bits of a
section in a bounded number of octaves.

---

## 5. Where the record actually lives: the complement, and Taylor expansion at `ζ = 1`

**The complement identity [P] (§109).** Since `∏_{s ∈ ℤ/2h}(1 + ζ^s X) = 1 − X^{2h}`,

```
   e_j(T) = (−1)^j · h_j(ζ^s : s ∈ T^c),        T^c = ℤ/2h ∖ T,   h_j = complete homogeneous symmetric function
```

The record of a set is the *complete* symmetric function of its *complement* — a reflection (in the language of
symmetric functions, the involution `ω`). For a section the complement is small and structured: the walls, the
flipped points, and the antipodal half with the flips' antipodes removed. The first two are the **defect**; the
last is the **crystal**.

**Displacements [P] (§110).** Write every root as `ζ^s = 1 + w_s`. Then, exactly,

```
   h_m(ζ^S) = Σ_{l ≤ m} C(m+n−1, l+n−1) · h_l(w_S),        n = |S|
```

This is nothing but **Taylor expansion at the point `ζ = 1`** with `u = ζ − 1` as the local coordinate — which is
the reason the whole story is "2-adic": the prime `𝔭 = (1−ζ)` *is* the point `ζ = 1`, and the weight `w(s)` is the
order of contact of `ζ^s` with `1`. The flip is a substitution in these variables: moving `v` to its antipode
replaces `w_{h+v} = −2 − w_v` by `w_v`, i.e. `w_v ↦ w_v − 2ζ^v`. The ladder of §4 is the Taylor expansion of `h_j`
in the `−2ζ^v`.

**The fold grading of the digits [P].** For a wall pair at the middle layer `j = h/2 − 1` the weight of the layer
`j − b` in the displacement formula is `C(3h/2, b)`, and by Kummer's theorem

```
   v_2 C(3h/2, b) = log_2(h/2) − v_2(b)              (h = 16:  b = 4 → 1;  b = 2, 6 → 2;  b odd → 3)
```

So modulo `2` the record sees only the layer `j`; modulo `4` also `j − h/4`; modulo `8` also `j − h/8` and
`j − 3h/8`; modulo `2^{t+1}` exactly the layers at the mesh `h/2^{t+1}`. **The `t`-th digit hears the `t`-th
harmonic subdivision of the half-octave.** That is the fold `x ↦ x²` acting on the layer index, one digit at a time.

---

## 6. Crystal and defect: the half-circle is made of subgroups

**The half-circle mod `2` [P] (§110).** Let `N_r = e_r(ζ^{[0,h)})` be the records of the lower half-circle. Then

```
   N_r ≡ 1_{⟨r⟩}   (mod 2):   the indicator of the subgroup of ℤ/h generated by r,   0 < r < h
```

At `h = 16`, in the position basis:

```
   e_1 : 1111111111111111      = ⟨1⟩,   weight 15 = h − 1
   e_2 : 1.1.1.1.1.1.1.1.      = ⟨2⟩,   weight 14
   e_3 : 1111111111111111      = ⟨3⟩ = ⟨1⟩
   e_4 : 1...1...1...1...      = ⟨4⟩,   weight 12
   e_8 : 1.......1.......      = ⟨8⟩,   weight  8
```

(Weights `h − 2^{v_2 r}`: §98's law, now with its digits.) So the whole half-circle contributes only *subgroup
indicators*, all of weight `≥ h/2`, all squaring to zero: a nilpotent. Consequently every `k`-flip record mod `2` is

```
   c_G ≡ ζ^{ΣG} · [ h_{j−k}(w_d, w_G)  +  (nilpotent defect, weight ≥ 3h/4) ]
```

**the complete homogeneous polynomial of degree `j−k` in the `k+1` displacements of the wall and the flips**, plus
a correction that lives only in the top quarter of the digits. This is what the ledgers call *the crystal is
invisible to `3h/4`* (§108) and what one may fairly call holographic: **the low digits of a record are determined by
the defect alone; the bulk of the circle enters only as a nilpotent at the top.** And the rank law lives entirely in
the crystal (`[T]`, `h = 32, 64, 128`).

---

## 7. A worked example: the singles at the antipodal wall, `h = 16`

Take the wall pair `{0, 8}` (`d = h/2`, the antipode of `0`) and the single-flip records `c_s = ζ^s e_{j−1}(V∖{s})`,
`j = 7`, reduced mod `2`. Positions on the left, digits on the right:

```
   s = 1 :  .11..11...11..11     ......11.....1.1
   s = 3 :  .111..1...1..111     ......11..111..1
   s = 5 :  ..1..111.111..1.     ......11..111.1.
   s = 7 :  ..11..11.11..11.     ......11.....11.
   s = 2 :  ..1...1...1...1.     ............1.1.       (s ≡ 2 mod 4: the same vector for all such s)
   s = 4 :  ................     ................       (4 | s: zero)
```

Everything here is explained by §§5–6 **[P]** (§110(f),(g)):

- For `s` odd, `c_s = 1_{sH} + 1_{x ≡ s (4)} + 1_{x ≡ 2 (4)} + 1_{odd}`, where `H = {1,3,5,7}` is the set of odd
  positions in `(0, h/2)` and `sH` its image under multiplication by `s`. Check `s = 1`:
  `{1,3,5,7} ⊕ {1,5,9,13} ⊕ {2,6,10,14} ⊕ odd = {1,2,5,6,10,11,14,15}`, which is the first row.
- The first three terms are the crystal, `ζ^s(w_s^{h/2−2} + w_s^{h−3})`; the last is the defect, and it comes from
  exactly one subgroup indicator, `e_{h/4}` of the half-circle, weight `3h/4`.
- All odd rows are one **Galois orbit**: `c_s = σ_s(c_1)` with `σ_s : ζ ↦ ζ^s`. The wall `h/2` is fixed by the Galois
  group, which is why this wall is the clean case.
- The first digit is `h/2 − 2 = 6` for odd `s` (weight `1` per root, `j − 1` roots) and `h − 4 = 12` for `s ≡ 2 (4)`.

**The rank, and the odometer.** The six vectors span `4 = h/8 + 2` dimensions. Why `h/8`? The odd rows are the orbit of
one element `θ` of the group algebra `𝔽_2[G]`, `G = (ℤ/h)^× = ⟨−1⟩ × ⟨5⟩`, and the dimension of an orbit is
`|G|` minus the dimension of the annihilator of `θ`. Writing `a = 1 + [−1]`, `b = 1 + [5]` (so `𝔽_2[G] = 𝔽_2[a,b]/(a², b^{h/4})`),
one finds `θ = a·(ψ(b) + b^{h/4−1})` with `ψ = Σ_{t : 5^t mod h > h/2} (1+b)^t`, and everything reduces to the
`b`-adic valuation of `ψ`, which is `h/8 − 1` because

```
   5^{h/8} ≡ 1 + h/2  (mod h)          (h = 16:  5² = 25 ≡ 9 = 1 + 8)
```

the element of order `2` in `⟨5⟩` flips the top bit of a position. In digital terms: *the top bit of `5^t` is the
top bit of `t` plus a function of the lower bits*, an odometer's top wheel. That one fact gives the singles' rank
`h/8 + 2` for every `h` **[P]**. (At other walls the rank is `h/8 + 2` when `4 | d` and `h/8 + 3` otherwise, `[T]`.)

---

# Part II — the framings and the words, one by one

The author of the campaign put the question this way: *do you understand why it works this way on smooth domains?
how can I think about it in a 2-adic or digital/Boolean/ANF/(Euclidean) framing, and are they all the same? is the
ultrametric a "strong anti-chain"? are the fold, the (anti)symmetries, the cycle/ring, mod 2, the odds,
induction/recursion, harmonics/octaves, ±i, √2, π, halves/quarters/thirds/cliques, reflections, images, holography,
syzygies, trigonometry what makes the digits behave this way?* Part I gave the mechanism. This part takes the
question literally: first the causal chain, then each framing, then each word, then a verdict. Status tags as in
Part I; the pictures are again at `h = 16`.

---

## 8. Why it works this way on smooth domains: the causal chain

Everything descends from one line of algebra. The minimal polynomial of `ζ` (order `2h = 2^{k+1}`) is
`Φ_{2h}(X) = X^h + 1`, and `Φ_{2h}(1) = 2`. So `1 − ζ` has norm `2`, the ideal `(1 − ζ)` is a prime of norm `2`, and
because the degree is `h`, the whole of `2` is its `h`-th power. Then, in order **[P]**:

```
smooth:  2h = 2^{k+1}
  │
  ├─ X^h + 1 is the minimal polynomial
  │      ⟹ Σ_s a_s ζ^s = 0  iff  the coefficient vector is h-periodic (a_s = a_{s+h})
  │      ⟹ the only vanishing sums are sums of antipodal pairs: no other regular polygon exists
  │      ⟹ the sets that matter are pair-free, i.e. sections of the fold                          (§0, §1)
  │
  └─ Φ_{2h}(1) = 2   ⟹   2 = (unit)·(1−ζ)^h : total ramification
         │
         ├─ one prime above 2   ⟹  one chain of ideals (u^n)  ⟹  one tree, one notion of depth        (§2)
         ├─ residue field 𝔽_2   ⟹  leading digits carry no coefficients  ⟹  every cancellation is a parity  (§4)
         ├─ v(1 − ζ^s) = 2^{v_2 s}  ⟹  the weight of a root is the 2-part of its exponent
         │                          ⟹  the fold tower of §1 and the weight tree of §2 are the same tree
         └─ (ℤ/2h)^× = ⟨−1⟩×⟨5⟩ is a 2-group  ⟹  mod 2 its group algebra is local, it has no characters
                                             ⟹  digits replace frequencies                              (§3, §9)
```

Now put an odd prime `p` into the conductor. `Φ_n(1) = 1` when `n` is not a prime power, so `1 − ζ_n` is a unit
and nothing above 2 is forced to ramify totally: there are `φ(m)/f` primes above `2` (`m` the odd part, `f` the
order of `2` modulo `m`), each with residue field `𝔽_{2^f}`; regular `p`-gons `1 + ω + ⋯ + ω^{p−1} = 0` are new
vanishing sums; and the Galois group acquires characters of odd order that survive reduction mod `2`. Every arrow
above breaks at once. So "smooth" is not a convenience for FFTs that happens to be available: it is precisely the
hypothesis under which the arithmetic of records is a *digital* arithmetic.

---

## 9. The framings: which are the same, which are dual

### 9.1 The 2-adic framing

The natural home of the valuation is the completion `ℚ_2(ζ)`, with `|x| = 2^{−v(x)/h}`. Two ultrametrics appear,
one on the ring and one on the positions, and they are the same tree seen from its two ends:

- on **positions** `s ∈ ℤ/2h`: `d(s,s') = 2^{−v_2(s−s')}`. Its balls are the cosets of the subgroups
  `2^a ℤ/2h`; the smallest balls (radius `2^{−k}`) are the pairs `{s, s+h}` — **the fibres of the fold**. The tree of
  balls is the fold tower of §1, read from the leaves.
- on **roots**: `v(1 − ζ^s) = 2^{v_2(s)} = 1/d(s,0)` in the exponent — *the closer an exponent is to `0`
  `2`-adically, the closer the root is to `1` in the ring.* This is the weight of §2.

So a statement "`v(x) ≥ n`" about a record is a statement about which bits of which exponents are set. Kummer's
theorem (carries when adding binary numbers) and Lucas's theorem (binomials mod `2` are bit inclusions) are the
two tools, and they are the whole of the `2`-adic framing. Example, at `h = 16`: `v_2 C(24, b) = 3 − v_2(b)` for
`0 < b < 8` (§5), i.e. the layer `j − b` enters the record at the digit `3 − v_2(b)` octaves down.

### 9.2 The digital framing

Reduce mod `2`. The ring is `𝔽_2[u]/(u^h)`: `h` digits, one octave, and *one octave is not one bit*. Three levels of
"mod 2" must be kept apart:

```
   mod 𝔭        one digit      the leading parity            (§4's rule at the first order)
   mod 2 = 𝔭^h  h digits       one octave: the whole position structure of a set   (§3, §6, §7)
   mod 2^t       t octaves      t rungs of the ladder: the flip bits enter t at a time (§4)
```

In this framing the roots are cellular automata. Multiplication by `ζ = 1 + u` sends the digit vector `x` to
`x_n + x_{n−1}` at every `n` — Pascal's rule mod `2` — so the digits of `ζ^s` are **row `s` of Pascal's triangle
mod `2`, the Sierpiński triangle**:

```
   ζ^0 : 1
   ζ^1 : 11
   ζ^2 : 1.1
   ζ^3 : 1111
   ζ^4 : 1...1
   ζ^5 : 11..11
   ζ^6 : 1.1.1.1
   ζ^7 : 11111111
```

Addition is digitwise XOR; squaring sends digit `n` to digit `2n` (Frobenius). A record mod `2` is a finite XOR of
Sierpiński rows, and its valuation is the first column where the XOR is `1`. That is the entire digital calculus.

### 9.3 The Boolean / ANF framing

Positions `x ∈ ℤ/h` are `k`-bit strings, the vertices of a hypercube; a `0/1` vector on positions is the truth
table of a Boolean function `f` of the `k` bits; and by Lucas (§3) digit `n` of that vector is `Σ_{x ⊇ n} f(x)`,
the sum over the subcube on which the bits of `n` are forced to `1` — the Möbius (Reed–Muller) transform, i.e. the
**algebraic normal form** in the complemented variables. Two differences from the textbook Boolean world:

1. **Order.** Reed–Muller filters monomials by degree. The ring filters digits by the *integer value* of the mask
   `n`. The two orders agree on which digit is first only when the lowest mask is also lowest in degree, which it
   need not be; the ring's order is the one with a meaning (it is the chain of ideals).
2. **Carries.** With `y_b = u^{2^b}` the cyclic algebra has `y_b² = y_{b+1}` where the Boolean cube's algebra has
   `y_b² = 0`. This is the arithmetic of `ℤ/2^k` against `(ℤ/2)^k`: `1 + 1 = 10`. In the ladder the carries are the
   elementary symmetric functions of the flip bits.

**A more intuitive framing, in this language (the author's preferred picture).** A record is
`e_j(T) = Σ_x c(x) ζ^x` with `c(x)` the number of `j`-subsets of `T` summing to `x`. Since `ζ^{x+h} = −ζ^x`, only the
**antipodal imbalance** `δ(x) = c(x) − c(x+h)`, `x ∈ ℤ/h`, matters, and `e_j(T) = 0` iff `δ ≡ 0`. Draw `δ` on the
hypercube of positions. Then **[P]**:

```
   digit n of e_j(T)  (n < h)  =  parity of  Σ_{x ⊇ n} δ(x)        — the imbalance summed over a subcube
   the record vanishes mod 2   ⟺  the imbalance is balanced (even) on every subcube {x ⊇ n}
   the fold                    =   forget the top bit of the position (x and x+h have the same lower bits)
   the Galois group            =   multiplication of positions by odd numbers: an affine odometer on the bits
                                  (5 acts on the top bit as a flip after h/8 steps, §7)
   the deeper rungs (mod 4, 8) =   the second, third binary digits of the counts c(x): the carries
```

Read this way, a record is a *balance sheet on a hypercube* and the ladder audits it one subcube-order at a time.
Transversality (§12) becomes: *for a pair-free `T` the sheet cannot balance on every subcube at every order at
once.* The picture makes the statement visible; it does not prove it.

### 9.4 The Euclidean framing, in both senses

**Euclid's algorithm.** The local ring is a discrete valuation ring: every element is `u^v·(unit)`, and repeated
division with remainder by `u` produces the digits. The `2`-adic expansion *is* the Euclidean algorithm run in the
ring, and the "Euclidean size" that decides which remainder is smaller is the integer order of the digit index.
In this sense "Euclidean" is the same framing as "digital".

**Euclidean geometry.** The chord `|1 − ζ^s| = 2 sin(πs/2h)` is a real length, and it is *not* the weight: the
weight orders the odd roots as the farthest from `1`, the chord orders `ζ^1` as the nearest. The two orders are
different faces of one number field, the non-archimedean and the archimedean, and they are tied by the **product
formula**: for a unit or `S`-unit `x`, the sum of `log_2` of the chord lengths of all its Galois images equals its
`2`-adic weight, up to the odd part of its norm (§99 **[P]**). Example: the `h/2` odd positions in `[0,h)` have weight
`1` each, total `h/2 = v(√2)`; and indeed `∏_{s odd < h}(1 − ζ^s) = ±ζ^c·√2` (§99), so the product of those
`h/2` chord lengths is `√2`. A `2`-adic count of odd positions and a trigonometric product of sines are the same
sentence read at two places.

### 9.5 The trigonometric framing, and π

Everything archimedean is trigonometry: chords are sines, the half-system indicator `Σ_{m odd < h/2} ζ^{sm}` is a
Dirichlet-type kernel, and the singles of §7 are, in this face, cosecants `1/(ζ^{s−d} − ζ^{d−s})` (§110(h)). `π`
lives here and only here: it is the length of the unit circle, it enters through `sin(πs/2h)`, and it never appears
in a digit. The deployed prime `r` enters the story through this face too (the odd part of a norm, §99, §103):
the digits give certificates, the sizes give the norms.

### 9.6 Verdict

```
       positions (truth table on ℤ/h)  ──── Lucas / Möbius ────▶  digits (ANF, integer order)
              │                                                          │
        Frobenius = fold                                           n ↦ 2n = carry
              │                                                          │
       positions at level h/2        ─────────────────────────▶  digits at level h/2

   2-adic  =  digital  =  Euclid's algorithm  =  Boolean-with-carries        one ring, three bases   [P]
   Euclidean geometry  =  trigonometry  =  the Fourier-dual face (sizes, characters), tied by the product formula
```

Over `ℂ` the characters `x ↦ ζ^{sx}` diagonalise the cyclic group algebra and one thinks in frequencies. Modulo
`2` on a `2`-group nothing diagonalises, the algebra is local, and one thinks in digits. Neither face contains the
other. Both are needed, and the campaign's ledgers use both: the digits for certificates and parities, the sizes
for the unit products and the prime.

---

## 10. The words, one by one

**10.1 Ultrametric — and is it a "strong anti-chain"?** No, and the confusion is worth clearing. *Ultrametric* means
the **strong triangle inequality** `|x + y| ≤ max(|x|, |y|)`, equivalently `v(x + y) ≥ min(v(x), v(y))`; "strong"
belongs to the inequality, not to a chain. Its geometric content is that every triangle is isosceles with the two
longer sides equal: two elements of *different* weights add to the smaller weight exactly (`v(w_1 + w_2) = 1`),
two of the *same* weight may cancel to something deeper (`v(w_1 + w_3) ≥ 2`). Add the residue field `𝔽_2` and "may
cancel" becomes "cancel iff the count is even": that is §4's rule. Its combinatorial content is a **tree**, not an
antichain: balls are nested or disjoint, never overlapping. Across one level the balls do form an antichain (the
cosets of `2^a ℤ/2h` partition the positions); along a branch they form a chain; and in the ring itself the ideals
form a *single* chain, the strongest form of all. Nothing here is an antichain in the load-bearing sense. **[P]**

**10.2 The fold.** Squaring, `ζ^s ↦ ζ^{2s}`. Four faces of one map: on the circle it identifies antipodes (§1); on
the ring mod `2` it is the Frobenius `x ↦ x²`, which doubles every digit index (§9.2); on the weight tree it merges
the leaves and doubles every weight (§2); on the ladder it halves the mesh at which the layers are sampled
(§5). FRI's fold is this map applied to the domain. In characteristic `0` the fold is not a homomorphism, and the
tower lemma of §101 (`[2h;2t]_q` against `[h;t]_{q²}`) is the price of lifting it. **[P]**

**10.3 The (anti)symmetries.** Three, and they are different. The **antipode** `s ↦ s + h` is the sign
`ζ^h = −1`; it is invisible mod `2`, which is exactly why a flip costs one octave of weight and why pair-free is the
right hypothesis. The **reflection** `s ↦ −s` is complex conjugation; it makes `E_T` palindromic up to a root of
unity and gives §98's `c_n = iR_n + (−1)^nF_n`. The **Galois group** `s ↦ as`, `a` odd, permutes the roots without
respecting the circular order; mod `2` it acts unipotently (it is a `2`-group), and at the antipodal wall the
single records are one of its orbits (§7). The *antisymmetric* objects are the functions with `f(x+h) = −f(x)`;
the characters among them are `x ↦ ζ^{cx}` with `c` odd, i.e. the Galois images of `ζ`, and the square wave `±1` on
the two half-arcs is the half-plane functional that appears in §7 as the sign of `5^t`. **[P]**

**10.4 The cycle and the ring.** Both senses at once. The domain is the cyclic group `ℤ/2h` and the algebra is its
group ring; over `ℂ` that ring is a product of `2h` copies of `ℂ` (the discrete Fourier transform), mod `2` it is
the local ring `𝔽_2[u]/(u^h)` with no idempotents at all. The subgroup lattice of a cyclic `2`-group is a chain,
`ℤ/h ⊃ 2ℤ/h ⊃ 4ℤ/h ⊃ ⋯`, and it is the *same* chain as the ideals `(u^n)` at the powers of two (`1_{2^aℤ/h} =
u^{h−2^a}`, §6). The half-system `H` (odd residues in `(0,h/2)`) is a set of representatives of the cycle modulo the
antipode, and its translates `sH` are the singles' crystals. **[P]**

**10.5 Mod 2.** See the three levels in §9.2. The one to remember: reduction mod `2` loses nothing about *which
positions* a set occupies (the position vector survives intact in `𝔽_2[ℤ/h]`); it loses only the *multiplicities*
beyond parity. That is why so much of the structure is visible mod `2`, and why the census results of §106 needed
mod `8`: the multiplicities are the flip bits' carries. **[P]**

**10.6 The odds.** Five appearances, all the same odd. Odd *positions* are the units of `ℤ/2h`, the primitive
roots, the weight-`1` layer, the horizon at the bottom of the tree. Odd *counts* survive (§4). Odd *multipliers* are
the Galois group. Odd *layers* `j = h/2 − 1` and odd `j+1`-structure enter through Kummer carries. And the odd
*part* of a norm is where the deployed prime hides (§9.5). **[P]**

**10.7 Induction and recursion.** Mod `2` the recursion is Frobenius descent: square an identity at level `h` and it
becomes the same identity at level `h/2` with doubled positions. That is the "horizon" method of §102 — descend to
the odd horizon where `h_j` is a single `q`-binomial, then climb. In characteristic `0` the descent is the tower
lemma (§101). The same shape recurs in the closed forms: `H_m(x,y) = (x+y)^{2^m−2} + xy·H_{m−1}(x², y²)` (§110(h)),
"level `m` is the Frobenius of level `m−1` twisted by a low-weight factor". **[P]**

**10.8 Harmonics and octaves.** One octave is `v(2) = h` digits, one fold. Within the half-octave of layers
`(0, h/2)` below the middle, the `t`-th digit of the ladder samples at mesh `h/2^{t+1}`: half, quarter, eighth —
the dyadic harmonics of the half-octave (§5). The word is exact for powers of two and for nothing else: there is
no third harmonic on a smooth domain (10.11). **[P]**

**10.9 ±i, √2, ζ_8, and 8.** They are the names of the top of the weight tree. `i = ζ^{h/2}` and `v(1 − i) = h/2`:
half an octave from `1`. `√2 = ζ_8 + ζ_8^{−1}` and `v(√2) = h/2` because `(√2)² = 2`. These are not two facts but
one: `1 − i = √2·ζ_8^{−1}` exactly (`|1 − i| = √2` at the archimedean place, the same associate seen there), so
`1 − i` and `√2` differ by an eighth root of unity and have the same size at every place. `ζ_8 = ζ^{h/4}` and
`v(1 − ζ_8) = h/4`, a quarter-octave; `8 = (√2)^6` is three octaves; and the field `ℚ(ζ_8)` is where the campaign's
certificate digit lives (the band, §85, §98). Mod `2`: `i ≡ 1 + u^{h/2}`, `√2 ≡ u^{h/2}·(unit)`, `1 − ζ_8 ≡ u^{h/4}·(unit)`.
**[P]**

**10.10 π and trigonometry.** §9.5. One sentence: `π` measures the circle in the archimedean face, the weights
measure it in the `2`-adic face, and the product formula is the dictionary between them; no digit ever contains
`π`. **[P]**

**10.11 Halves, quarters, thirds, cliques.** Halves and quarters are the subgroup chain and its first two steps:
the fold (halves), and `ℚ(ζ_8) ⊂ ℚ(ζ_{2h})` (the quarter-octave field of the certificate). *Thirds* would need
`3 | 2h`; there is no third of a smooth circle, no cube root of unity in the field, and no element of weight `h/3`.
*Cliques*, in the sense of the theory of vanishing sums of roots of unity, are the regular `p`-gons
`1 + ω + ⋯ + ω^{p−1} = 0`, the minimal vanishing sums (Lam–Leung); on a smooth domain the only one is the `2`-gon,
the antipodal pair. Their absence is what makes "pair-free" the complete hypothesis. **[P]** for the facts; the
naming is **[D]**.

**10.12 Reflections and images.** The complement identity `e_j(T) = ±h_j(T^c)` (§5) is the reflection `e ↔ h`,
the involution `ω` of symmetric functions, and its exact form is the syzygy `E_T(X)·E_{T^c}(X) = 1 − X^{2h}`. The
Galois *images* `σ_a(x)` of an element are its conjugates; the product formula sums over them; §99's unit products
are products over images. The reflection `s ↦ −s` is 10.3. **[P]**

**10.13 Holography.** Two precise facts wear this name. (i) A set and its complement determine each other's
records exactly (the syzygy above: the bulk is the boundary's inverse). (ii) The crystal — the antipodal half of
the complement — is invisible to `3h/4` (§108, §110(e)): the first three quarters of the digits of a record depend
only on the defect, the walls and the flipped points, and the bulk of the circle contributes a nilpotent at the
top. The information is on the boundary. **[P]** for both facts; the word is **[D]**.

**10.14 Syzygies.** Three kinds. The symmetric-function syzygies `Σ_i (−1)^i e_i h_{m−i} = 0` behind the complement
identity; the syzygy `E_T E_{T^c} = 1 − X^{2h}` between a set and its complement; and the linear relations among
the records of a family, which are the annihilator `Ann(θ)` in the group algebra `𝔽_2[G]` (§7). The rank law counts
the last kind: at the antipodal wall the singles have `3h/8 − 1` independent syzygies and `h/8 + 1` independent
records, and the count is the valuation of one polynomial, forced by `5^{h/8} ≡ 1 + h/2`. **[P]** at `d = h/2`,
`k = 1`; **[T]** beyond.

---

## 11. The verdict: what makes the bits behave this way

Three causes, all consequences of `X^h + 1` and `Φ_{2h}(1) = 2`:

1. **Total ramification** — one prime, one chain, one tree: everything has a depth, and it is the `2`-part of an
   exponent.
2. **Residue field `𝔽_2`** — no coefficients at the leading digit: every cancellation is a parity, every valuation a
   count.
3. **A `2`-group Galois group** — no characters mod `2`: digits and carries replace frequencies, and symmetry acts
   as an odometer.

Everything else in the list is either a *name* for a level of the tree (`±i`, `√2`, `ζ_8`, halves, quarters,
octaves), a *consequence* of the three causes (the fold as Frobenius, the parity rule, the ladder, the crystal's
invisibility, the syzygy count), the *dual face* of the same numbers (trigonometry, `π`, the product formula), or an
*absence* that is itself part of the mechanism (thirds, cliques). The ultrametric is the inequality that makes 1
and 2 usable; it is a tree, not an antichain.

The dictionary of Part I, for reference:

| the word | what it is in this story | status |
|---|---|---|
| ultrametric / strong triangle inequality | the valuation rule of §4: min weight unless the count is even | [P] |
| chain (not antichain) | the ideals `(u^n)` of the local ring form one chain; one tree, one depth | [P] |
| fold, octave, harmonics | squaring; one fold halves the domain and doubles every weight; digit `t` reads mesh `h/2^{t+1}` | [P] |
| carries | `y_b² = y_{b+1}`; the difference between `ℤ/2^k` and `(ℤ/2)^k`; `e_2, e_3, …` of the flip bits | [P] |
| mod 2, odds, the horizon | the residue field; the units; the weight-`1` layer where `h_j` is a single `q`-binomial | [P] |
| ±i, √2, ζ_8 | the numbers that name the weights `h/2` (`i − 1`), `h/2` (`√2`, half an octave since `v(√2) = v(2)/2`), `h/4` (`1 − ζ_8`) | [P] |
| halves, quarters | the subgroup chain `ℤ/h ⊃ 2ℤ/h ⊃ 4ℤ/h ⊃ …`; the half-circle's records are their indicators | [P] |
| thirds, cliques | absent; they need an odd factor in the conductor and a residue field larger than `𝔽_2` | [D] |
| antipode, sign | `s ↦ s + h`; invisible mod `2` (`−1 ≡ 1`), which is why a flip costs one octave of weight | [P] |
| reflection, image | `s ↦ −s` (§98's `c_n = iR_n + (−1)^nF_n`); the complement (`e ↔ h`, the involution `ω`) | [P] |
| Galois, (anti)symmetries | multiplication by odd numbers on positions; the singles at the antipodal wall are one orbit | [P] |
| syzygies | the linear relations among records = the annihilator in the group algebra; the rank law counts them | [P] at `d = h/2`, `k = 1` |
| holography | the crystal is invisible to `3h/4`: the low digits are determined by the defect (the boundary) alone | [P] |
| induction, recursion | Frobenius descent: squaring a mod-`2` identity at level `h` gives level `h/2`; lifted to characteristic `0` by the tower lemma (§101) | [P] |
| Euclidean (algorithm) | division by `u` extracts digits; the ring is a discrete valuation ring | [P] |
| Euclidean (geometry), trigonometry, π | the archimedean face: chords `2 sin(πs/2h)`, cosecants, Dirichlet kernels; tied to the weights by the product formula (§99); the only place the prime `r` enters | [P] |
| ANF, Boolean, digital | the `u`-basis; Lucas = Möbius = Reed–Muller; ordered by integer value, not degree | [P] |

---

# Part III — status and pointers

## 12. What is proved, what is measured, what is open

**Proved [P]** (all machine-checked, `experiments/ns1003bw_complement.py`, `experiments/ns1003bx_displacement.py`):
the complement identity; the displacement identity; the fold grading of the digits (Kummer); the half-circle's
records as subgroup indicators; every `k`-flip record as a crystal in `k+1` displacements plus a nilpotent defect;
at the antipodal wall the exact form of the singles, their Galois-orbit structure, and the singles' rank law
`h/8 + 2` for all `h` (the odometer fact `5^{h/8} ≡ 1 + h/2`).

**Measured [T]:** the rank law for pairs (`3h/8 + 3`) and for other walls; that the rank law is a crystal property;
the depth rule and the safe-tree design of §104; the censuses of §§105–106 (no vanishing record found on any section
of any wall pair or wall triple at conductors `64`, `128`, and at `256` all but two pairs; the antipodal pair at `256`
has depth-`3` sections, none vanishing).

**Open [C]:** the rank law for `k ≥ 2` and for other walls as a theorem (the same annihilator computation on unions
of orbits); and, above all, **transversality**: that the digits of `h_j(ζ^{T^c})` never *all* vanish for a pair-free
`T`. In the language of this document: *the odometer cannot be balanced at every digit at once.* The framing turns
that into a statement about Boolean functions with carries. It does not prove it. That statement is `(K1)`, and it
is the link the chain still lacks. Beyond it lie the two arithmetic obstructions the chain has always had, the
ineffective constant `(E2)` and the naming of the prize's `256`-bit prime `(E4)`.

**The prize is not proved.**

---

## 13. Where to read next

- `LANDING.md` — the problem statement and the published landscape, nothing of ours.
- `LANDING_DIGITAL.md` — the program in the metric it lives in; the answer point `δ*`.
- `THE_GENERAL_CHAIN.md` — the chain of links, with statuses, read by the prize, by Crystalline, and by FRI.
- `THE_BOOLEAN_CHART.md`, `STATE.md` — the running ledgers.
- `notes/PRIZE_PROOF_NS1003_20260907.md` §§98–110 — the sections this document draws on: the `q`-series (§98),
  the three numbers `√2, i, π` (§99), the master equation (§100), the tower (§101), the horizon (§102), landing
  (§103), depth (§104), uncertified sections (§105), the ladder census (§106), the rank law (§107), crystal and
  defect (§108), the whole story in one identity (§109), the displacement calculus (§110).
- `AGENTS.md` — how results are banked, and the status vocabulary.
