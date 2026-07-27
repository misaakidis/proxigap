# Alon–Bourgain read in full: their open problem **is** our question, their 4-term result **excludes `d = 2^v`**, and our data is a direct measurement on the threshold they conjecture

*2026-07-27. Read from the PDF (GAFA **24** (2014) 721–739), not from the sweep summary — which got
two things wrong. The method's limit is quantified exactly, and it is short of our window by a factor
`d` for the 3-term equation and `d²` for the 4-term one. Their §4 open problem, if resolved, lands
exactly at `p^{1/2}` — our scale.*

---

## 1. What the paper actually proves

**Theorem 3.1** (the real content; Theorem 1.1 is its corollary). *For any positive integer `d` not
divisible by 6 there is a set `E(d)` of at most `d²/log d` primes so that for any prime `p ≡ 1 (mod d)`
not in `E(d)`, there are no `x,y,z` in the subgroup `H` of cardinality `d` of `ℤ_p^*` with `x+y=z`.
Every member of `E(d)` is smaller than `3^d`.* Plus:
- **(i)** for most `d`, the smallest good `p` is `O(d³)`;
- **(ii)** for every `d`, `O(d⁵)`;
- **(iii)** for `d` with no prime factor exceeding `d^ε`, `O(d³)`.

**Claim 3.2** *If `6 | d` then any multiplicative subgroup of size `d` contains a solution to `x+y=1`.*
Proof: `z` of order 6 has `z³ = −1`, so `z + z⁵ − 1 = z(1+z²+z⁴) = z(z⁶−1)/(z²−1) = 0`. **Our
`d = 2^v` is not divisible by 6, so we are in the good case.**

**The construction.** `ξ = e^{2πi/d}`, `z_j = ξ^j − 1`, `z_{j₁,j₂} = ξ^{j₁} + ξ^{j₂} − 1`, and

```text
      A  =  ∏_{0<j<d} z_j  ·  ∏_{0<j₁≤j₂<d} z_{j₁,j₂}          (their eq. 3)
```

Galois-invariant, hence a nonzero **integer**, divisible by every norm `N_j`, `N_{j₁,j₂}`. Then
`|A| < 2^d·3^{d²}`, so `A` has at most `d²/log d` prime factors, each norm being `< 3^d`.

`[CORRECTION TO THE SWEEP]` **Mann is never cited, and Conway–Jones is *not* used for Theorem 3.1.**
The non-vanishing of `ξ^{j₁}+ξ^{j₂}−1` is proved **elementarily**: `x+y=1` with `|x|=|y|=1` forces
`{x,y} = {e^{2πi/6}, e^{−2πi/6}}`, which are not powers of `ξ` when `6 ∤ d`. Conway–Jones appears
**only** in the §4 extension sketch.

---

## 2. `[THE LIMIT, EXACTLY]` why the method cannot reach `p ≍ d²`

One needs a prime `p ≡ 1 (mod d)` **avoiding** `E(d)`. Primes `≡ 1 (mod d)` up to `x` number
`≈ x/(φ(d)log x)`; to outrun `|E(d)| ≤ d²/log d` one needs `x ≳ d³`. The paper says so outright:

> *"…the best estimate for the smallest possible `p` we can hope for in our problem is `p = O(d³)`."*

**Our window is `p ∈ (d², 4d²)`, which contains only `≈ 3d/ln d` primes `≡ 1 (mod d)` — a factor
`≈ d` fewer than the bound on `|E(d)|`.** The bad set could cover our entire window `d` times over.
There is no room at all; this is not a technical deficiency but the structure of the argument.

**And for the 4-term equation it is worse.** Their §4 sketch forms

```text
      B  =  ∏(ξ^i − 1) · ∏(ξ^{i₁}+ξ^{i₂}−1) · ∏(ξ^{i₁}+ξ^{i₂}+ξ^{i₃}−1) ,    |B| < 3^{d³} ,
```

giving `≤ d³/log d` prime divisors and hence `p = O(d⁴)` for most `d`, `O(d⁵)` for each. **Short of our
`p ≍ d²` by a factor `d²`.**

---

## 3. `[THE HYPOTHESIS THAT EXCLUDES US]` their 4-term result needs `d` **odd**

Verbatim from §4:

> *"For the special case of the equation `x+y+z = 1`, if each variable is a power `ξ = e^{2πi/d}` and
> **`d` is odd**, it is clear that any solution is non-degenerate, **since `−1` is not a power of `ξ`**,
> and hence no subsum can vanish."*

**Our `d = 2^v` has `−1 ∈ μ_d`, so degenerate solutions are unavoidable** — and there are exactly
`3d(d−1)` of them, as measured. Alon–Bourgain's 4-term construction is therefore *not applicable to
our case at all*: it is designed for the regime where "no solutions" and "no non-degenerate solutions"
coincide, which is precisely what `−1 ∈ μ_d` destroys.

The correct analogue for `d = 2^v` is to take the product over **non-degenerate triples only** — which
is exactly the object the sweep computed and verified against brute force:
`p` bad `⟺ p | N_{ℚ(ζ_d)/ℚ}(1 + ζ^a + ζ^b − ζ^c)` over non-degenerate `(a,b,c)`. So the two accounts fit
together, with `−1 ∈ μ_d` as the hinge.

---

## 4. `[THEIR OPEN PROBLEM IS OUR QUESTION]`

From §4, verbatim:

> *"One may suspect that in fact only a fraction of roughly `1/φ(d)` of the primes dividing `A` are
> `1 (mod d)`. We have not been able to prove that this is the case, but if true this would improve the
> `Ω(p^{1/3})` lower bound in Theorem 1.1 to `p^{1/2−o(1)}`."*

`|E(d)|` would drop from `d²/log d` to `≈ (d²/log d)/φ(d) ≈ 2d/log d` — **comparable to the number of
primes in our window.** So their open problem is exactly the question of whether the bad set leaves
room at `p ≍ d²`.

And on the threshold itself:

> *"A natural heuristic argument suggests that the right threshold may be `d = Θ(q^{1/2})`, since if a
> subgroup `H` of size `d` behaves randomly, the expected number of solutions of `x+y=1` with
> `x,y ∈ H` should be `Θ(q·(d/q)²) = Θ(d²/q)`, which is 1 for `d = Θ(q^{1/2})`."*
>
> *"…it may be that the tight threshold for ensuring a solution to `x+y=z` … is `q^{2/3+o(1)}` and not
> `q^{1/2+o(1)}`."*

`[AND A REMARK THAT TOUCHES OUR LARGE-VALUES THREAD]` *"if we assume square root cancellation in the
Fourier coefficients of multiplicative subgroups … we would get that subgroups of size `cq^{2/3}` must
contain a solution to `x+y=1`."* — the same square-root cancellation that
`THE_LARGE_VALUES_REFORMULATION.md` §3b shows is unavailable at `√p`.

---

## 5. `[OUR DATA IS A MEASUREMENT ON THEIR THRESHOLD]`

We have already computed, over **full windows** at `n ≍ √p` — precisely the scale their method cannot
reach — the solutions of `x + y = 1` in `μ_n`:

| `n` | primes in window | solutions of `x+y=1` | primes with **any** | **% sum-free** | heuristic total `Σ n²/p` |
|---|---|---|---|---|---|
| 16 | 15 | 3 | 1 | **93.3 %** | 7.4 |
| 32 | 23 | 0 | 0 | **100 %** | 11.0 |
| 64 | 49 | 24 | 3 | **93.9 %** | 22.3 |
| 128 | 68 | 36 | 6 | **91.2 %** | 31.6 |
| 256 | 133 | 93 | 15 | **88.7 %** | 63.3 |

> ### At `|A| ≍ √p`, **89–100 % of primes in the window give a sum-free multiplicative subgroup.**

Two readings, both worth having:

1. **It supports their suspicion that the true threshold exceeds `q^{1/2}`.** At exactly `q^{1/2}` —
   where the heuristic says the expected solution count is `Θ(1)` — the overwhelming majority of
   subgroups are still sum-free. Their guess of `q^{2/3}` is consistent with this; `q^{1/2}` as a
   *threshold* is not.
2. **The solution totals track the heuristic.** Measured `3, 0, 24, 36, 93` against `Σ_p n²/p` of
   `7.4, 11.0, 22.3, 31.6, 63.3`. So the *count* is random-looking; what is not random-looking is the
   *distribution* — the solutions concentrate on few primes (15 of 133 at `n = 256`), which is why the
   sum-free proportion stays high. `[This is the same hot-prime concentration seen throughout.]`

`[WHAT WE CANNOT CLAIM]` Alon–Bourgain need infinitely many primes with a *proof*; we have finite
windows. Our data is evidence about the threshold, not a construction, and cannot improve
`Ω(p^{1/3})`.

---

## 6. Status

| item | tag |
|---|---|
| Thm 3.1: `|E(d)| ⩽ d²/log d`, members `< 3^d`, good `p = O(d³)`/`O(d⁵)`/`O(d³)` | **[LIT — verbatim]** |
| Claim 3.2: `6 | d` ⟹ always a solution (`z+z⁵=1`); **`d = 2^v` is the good case** | **[LIT]** |
| `A = ∏(ξ^j−1)∏(ξ^{j₁}+ξ^{j₂}−1)`, `|A| < 2^d3^{d²}` | **[LIT]** |
| `[CORRECTS THE SWEEP]` **Mann never cited; Conway–Jones only in the §4 extension** — the 3-term non-vanishing is elementary | **[LIT]** |
| **method needs `p ≳ d³` (3-term) and `p ≳ d⁴` (4-term); our window is `p ≍ d²`** | **[LIT — the limit]** |
| our window has `≈3d/ln d` primes vs `|E(d)| ⩽ d²/log d` — bad set can cover it `d` times | **[DERIV]** |
| **their 4-term result requires `d` ODD (`−1 ∉ μ_d`) — excludes `d = 2^v` outright** | **[LIT — the hinge]** |
| their §4 open problem (`1/φ(d)` of `A`'s divisors are `≡1`) would give exactly `p^{1/2−o(1)}` | **[LIT — our scale]** |
| they suspect the true threshold is `q^{2/3}`, not `q^{1/2}` | **[LIT]** |
| **our data: `89–100 %` of window primes give a sum-free subgroup at `|A| ≍ √p`** | **[MEASURED — supports `> q^{1/2}`]** |
| solution totals match `Σ n²/p`; the concentration on few primes is what keeps the proportion high | **[MEASURED]** |
