# THE ELEMENTARY CHAIN — lacunary cyclotomic divisors
**2026-08-13.** Review of `PROOFCHAIN_ag` plus the continuation: the same implication, in
polynomials, with the difficulty in the right place. No schemes, no entropy, no pigeonhole.
S-B″ is the last line, not a restatement.

---

## Review

`PROOFCHAIN_ag` had one real lemma (Proposition U: unpaired size is not 1 or 2) and one
false target (Lemma K: residual unpaired size drops to 3 under the fold).

Lemma K cannot be the missing step. A configuration that is not a union of pairs has
unpaired size a positive fraction of `n` after a typical fold, not size 3. Size 3 is the
*easy* residual (the curve `u+v+w=0`, Garcia–Voloch). Summing the slice bound
`n^{s−4/3}` over `s` is larger than trivial. The strip is the large-`s` residual, which
that chain never bounded.

What survives: T1; Vieta (`N = #(L_h ∩ Z_n)`); Theorem A; Proposition U; the factorisation
through pairs. What follows is those facts written as polynomial arithmetic, then the
correct last line.

---

## The object

A solution is a monic squarefree `P ∈ 𝔽_p[x]` with

```text
    P  |  x^n − 1,     n = 2^b,
    P(x)  =  x^j + a_{j-h-1} x^{j-h-1} + ⋯ + a_0
```

— a **gap of length `h`** under the leading term (`e_1 = ⋯ = e_h = 0`). Let `N` be the
number of such `P` of degree `j`. By T1, `ε_mca` is `N` up to `poly(n)/p`. Crystal:
`P(x) = Q(x^M)`, `M = 2^{⌈log₂(h+1)⌉}`, count `C(n/M, j/M)`, already a theorem
(Theorem A over `ℚ`; D1–D2 over any field for the algebraic identities). Residual: the
rest. The prize is a bound on the rest.

---

## 1. Factor off pairs  **[ELEM]**

Assume `char ≠ 2` and `P(0) ≠ 0` (automatic: roots in `μ_n`). Set

```text
    G  :=  gcd( P(x), P(−x) ),
```

monic. The roots of `G` are exactly the antipodal pairs among the roots of `P`. They
come in distinct `±` pairs, so `deg G` is even. Then `G(−x) = G(x)`, hence `G` is even:

```text
    G(x)  =  H(x^2)
```

for a unique monic `H`, and `H | y^{n/2} − 1`. Write `P = G · P_U = H(x^2) P_U`. Then

```text
    gcd( P_U(x), P_U(−x) )  =  1.
```

`P_U` is monic, squarefree, divides `x^n − 1`, and has no antipodal pair of roots.

*Coefficient of `x^{j−1}`.* `H(x^2)` has only even steps down from degree `2 deg H`, so
it contributes nothing to `x^{j−1}`. Therefore

```text
    e_1(P)  =  e_1(P_U).
```

The first gap equation is an equation on `P_U` alone.

---

## 2. Unpaired degree is 0 or at least 3  **[ELEM]**

`h ≥ 1` ⇒ `e_1(P) = 0` ⇒ `e_1(P_U) = 0`. Let `s = deg P_U`.

- `s = 0`: `P_U = 1`, `P(x) = H(x^2)`. Recurse: `H` is a gap problem on `x^{n/2} − 1`.
- `s = 1`: `P_U = x − u`, `e_1 = u ≠ 0`. Impossible.
- `s = 2`: `P_U = (x−u)(x−v) = x^2 − (u+v)x + uv`, `e_1 = u+v = 0` ⇒ `v = −u`, so
  `gcd(P_U(x), P_U(−x)) ≠ 1`. Impossible.

> **Proposition U′.**  Either `P(x) = H(x^2)` with `H | y^{n/2}−1`, or
> `P = H(x^2) P_U` with `deg P_U ≥ 3`, `e_1(P_U) = 0`, and `gcd(P_U(x), P_U(−x)) = 1`.

This is Proposition U in the language of one polynomial. The recursive case is the
crystal step at `M = 2`. Iterating until `P_U ≠ 1` or the gap is consumed is Theorem A.

---

## 3. Degree 3 is a curve  **[literature]**

If `deg P_U = 3` and `e_1(P_U) = 0`, the roots `u,v,w ∈ μ_n` satisfy `u+v+w = 0` and
no two antipodal. Scaling, `1 + a + b = 0` with `a, b ∈ μ_n`, `b = −1−a`,
`(−1−a)^n = 1`. Garcia–Voloch / Heath-Brown–Konyagin: `≪ n^{2/3}` solutions in
`μ_n × μ_n` for each nonzero translate, here the translate is `−1` after scaling, and
the `μ_n`-orbit is size `n`, so

```text
    #{ P_U : deg = 3, e_1 = 0, gcd(P_U(x), P_U(−x)) = 1 }  ≪  n · n^{2/3} / 3  =  O(n^{5/3}).
```

(The `/3` is order; the `n` is scaling. Sharper counting is `O(n^{2/3})` orbits.) This
is inside the budget at every prize rate. **Degree 3 is closed.**

D1 already classifies degree `h+1`: those `P_U` are `x^{h+1} − c`, and exist iff
`(h+1) | n`. For `h ≥ 1` this is a crystal fibre, excluded by `gcd(P_U(x), P_U(−x)) = 1`
unless `h+1` is odd (no `−1` in the fibre). A finite check; not the strip.

---

## 4. Minimals, then excess  **[PROVEN, D2 and D3]**

D2: every solution is a disjoint union of minimal solutions. So it is enough to bound
*minimal* residual `P`, or equivalently minimal residual `P_U`.

D3: a solution of degree `s` with gap `h` is determined by any `s−h` of its roots, hence

```text
    N_s  ≤  C(n, s−h) / C(s, s−h)  ≤  (n/s)^{s−h}.
```

If the excess `e := s − h` is `O(1)`, this is `poly(n)`, inside the budget. **Bounded
excess is closed.**

The strip is therefore exactly the remaining cell after D3, now refined by
Proposition G (`notes/PROP_G_gap_halve_20260813.md`):

> **mixed at the first 2-collision:** `G = H(y^2) G_U` with `deg G_U ≥ 3`,
> `e_1(G_U)=0`, higher gap mixed through the paired part.

Unpaired-all-the-way is empty on the strip. Even-all-the-way is Theorem A.
That is S-B″ after every legal involution has been used.

---

## 5. Why the remaining cell is one polynomial identity

On this cell `P = P_U` (or `H` has been peeled and the residual is `P_U`). So `P` itself
satisfies

```text
    P | x^n − 1,     gcd(P(x), P(−x)) = 1,     e_1(P) = ⋯ = e_h(P) = 0,     deg P ≥ 4.
```

Over `ℚ` there are no such `P`: Theorem A would force `P(x) = Q(x^M)` with `M ≥ 2`, hence
`gcd(P(x), P(−x)) ≠ 1`. The cell is empty in characteristic 0. Over `𝔽_p` it is the set
of lacunary cyclotomic divisors that refuse to be even.

The convolution that blocked “`P_U` inherits the full gap” is gone: there is no `H`.
The gap sits entirely on `P`. The companion matrix of `P` has `h` consecutive zeros on
the last row, and `C^n = I`. That is the equation.

Equivalently, the power-sum recurrence of order `s = deg P` has period `n` and the first
`h` Newton identities collapse because `e_1 = ⋯ = e_h = 0`:

```text
    p_k  =  0     for k = 1, …, h,
    p_{k}  =  − e_{h+1} p_{k-h-1} − ⋯ − e_s p_{k-s}     for k > s,
    p_{k+n}  =  p_k.
```

A linear recurrence of order `s`, lacunary in its first `h` coefficients, of period `n`.
That is the whole remaining mathematics, as an identity.

---

## 6. The chain, in one block

```text
ε_mca
  ──T1──►   #{ P | x^n−1, gap h }                         [PROVEN]
  ──gcd──►  P = H(x^2) P_U,  gcd(P_U(x), P_U(−x)) = 1     [ELEM]
  ──e₁──►   e_1(P_U) = 0                                   [ELEM]
  ──U′──►   deg P_U = 0  or  ≥ 3                           [ELEM]
  ──deg 0──►  recurse on H | y^{n/2}−1   →  crystal / Thm A [PROVEN]
  ──deg 3──►  u+v+w = 0 in μ_n³            →  O(n^{5/3})    [GV/HBK]
  ──D2──►   reduce to minimals                              [PROVEN]
  ──D3──►   excess O(1)                    →  poly(n)       [PROVEN]
  ──G──►    P(x)P(−x)=G(x²), gap ⌊h/2⌋, deg G = deg P      [ELEM]
  ──U′(G)──► (U) recurse log₂ h steps      →  empty on strip
             (E) G(y)=K(y²)                →  Theorem A
             (M) mixed at first 2-collision
                 few chords |D| bounded: Padé, LC(p_k(C))≤2|D|
                   |D|=1 strip: p_k(C)=−(1+i^k)d^k, |C|≥h+1     [OPEN]
                 many chords: two large fragments                [OPEN]
```

Everything above the last line is elementary or fetched. The last line is the prize’s
bound side. Garcia–Voloch is used once, at degree 3, where it applies. Height (Theorem B)
is the same last line at small support, already closed. The strip is this last line at
large degree.

**Coprime split** (`notes/COPRIME_for_the_prize_20260813.md`). An unpaired gap is a pair
`(T,ε)`: `T ⊂ μ_{n/2}` carries the even half (Proposition G), `ε ∈ {±1}^T` is a height-1
element of `ℤ[x]/(x^{n/2}+1)` vanishing on the odd window (the `Φ_n` / coprime orbit).
If `T` is a single folded crystal coset then `|T|=M≤h < h+1`, empty by D1. Mixed is a
signing of a mixed even-gap support on that orbit; Theorem B does not move.

---

## 7. What not to do next

- Do not fold `P_U` against `P_U(−x)` a second time: that involution is spent (`gcd=1`).
  The next involution is on the square (Proposition G).
- Do not slice a large-degree `P_U` down to `u+v=c`. The number of slices is the problem.
- Do not reintroduce `Ξ`, occupancy entropy, or pigeonhole. They are logarithms of this
  polynomial count. The count is `#{P}`.
- Do not claim mixed is empty for large `h` from the `n=16, h=2` zero. That cell is small.

Proposition G is the next identity: `P(x)P(−x)=G(x^2)` inherits gap `⌊h/2⌋` at the same
degree. U′ on `G` splits unpaired / even / mixed. Unpaired iterated `log₂ h` times is
empty on the strip (`s ≤ n/h < h+1` at `r_E`: `n/h < 256`, `h+1 ≈ 4113`). Even iterated is
Theorem A. Mixed at the first 2-collision is the last line.

---

## 8. Five-field names for the last line

`notes/INSPIRE_five_fields_20260813.md`. The cell is a 0-1 sequence of period `2^b` with
`LC_2 ≥ n/2` (Games-Chan / unpaired) and `LC_p ≤ n−h` (Blahut / gap).

**Census** (`notes/CENSUS_lc_residual_20260813.md`, `n=16`): Games-Chan holds on every
residual. Polarisation-as-`o(n)`-support does not. Stickelberger leftover-2-smooth does
not. **Proposition G** (`notes/PROP_G_gap_halve_20260813.md`): squaring halves the gap;
U′ on `G` leaves mixed-at-first-2-collision as the open cell. Coppersmith does not
apply (smallness is x-adic, not p-adic).

## 9. Shapes and the kiss

`notes/SHAPES_kiss_20260813.md`. The domain owns `0` (n-torsion, fat point at `2`); the
code owns `∞` (jets, osculation of order `h`). One Vandermonde, two truncations. The
symmetry group is dihedral plus Kummer: half-turn iterates, mirror does not (Chebyshev,
image not a group). Mixed is a kiss that splits at the first deeper half-turn — crystal
fragment plus unpaired fragment — which is why higher `e_k` do not pass to `G_U`.
The mixing is an identity (`notes/MIXED_odd_moments_20260813.md`): `p_k(C)=−(1+i^k)p_k(D)`,
odd moments of `G_U` vanish, Lemma O forbids small leftovers. One-chord is D1-tight
(`notes/MIXED_one_chord_20260813.md`): `|C|≥h−1`; excess `O(1)` is D1/D3; the strip is
`|C|≥h+1` with `p_k(C)` a 2-term exponential (Padé of a quadratic). As `p` grows, `|D|=1`
dies first.

Polynomials / generators / tensors / vertices (`notes/BRAIN_poly_tensor_platonic_20260813.md`):
the top `h` coefficients of `P_C` are the chord’s recurrence (`P_C=Q_d+f`); the equation
*is* rank `≤2` of the moment Hankel, i.e. the catalecticant generators of the rational
normal curve; `C` is the odd-moment twin of the opposite edge of the square. 3D platonic
solids do not live on `μ_n`. Stickelberger / NTRU lattices stay dead.
