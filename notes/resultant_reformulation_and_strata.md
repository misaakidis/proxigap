# Conj:SA as a **resultant-gcd** statement about two consecutive FRI-tower levels — and the measured stratum where the degree-2 condition is a `ℤ`-identity

*2026-07-26. Brainstorm follow-up to `exotic_triple_exhibited_n88.md`. The `ℤ`-relation test used
there (Lam–Leung, antipodal matchings) generalises into a complete reformulation of Conj:SA in terms
of resultants against cyclotomic polynomials — and running it immediately produced a structural
stratification that was not visible in any previous framing. Script:
`experiments/resultant_gcd_probe.py`.*

---

## 1. The reformulation `[DERIV — exact, no approximation]`

A collision pair `(A,B)` of 3-element multisets in `μ_n` **is** a sparse polynomial

```text
     f(T)  =  Σ_{a∈A} T^a  −  Σ_{b∈B} T^b   ∈ ℤ[T] ,      6 terms, coefficients ±1, exponents < n .
```

Let `ζ` be a primitive `n`-th root of unity in `F_p` (`p ≡ 1 mod n`, so all of them are there). Then
`ζ²` is a primitive `(n/2)`-th root, and since `p₂` sums the **squares**:

```text
     e₁(A) = e₁(B)   ⟺   f(ζ)   = 0  in F_p   ⟺   p │ Res(Φ_n,    f)
     p₂(A) = p₂(B)   ⟺   f(ζ²)  = 0  in F_p   ⟺   p │ Res(Φ_{n/2}, f)
```

using `Res(Φ_m, f) = ∏_{η prim m} f(η) = N_{ℚ(ζ_m)/ℚ}(f(η))` (`Φ_m` monic).

> ### Conj:SA, restated
> ```text
>     a collision at p   ⟺   p │ gcd( Res(Φ_n, f) ,  Res(Φ_{n/2}, f) )
> ```
> **The two conditions are the same polynomial tested against two *consecutive levels of the FRI
> tower*.** `Φ_n` and `Φ_{n/2}` are exactly the fold-adjacent cyclotomics; the fold `x ↦ x²` is what
> turns one condition into the other. And:
>
> ```text
>     Exc(p) ≍ #{ f :  p │ gcd(Res(Φ_n,f), Res(Φ_{n/2},f)) ,  f ≢ 0 } ,
>     Σ_{p∈W} Exc(p)  ≤  (1/2log n) · Σ_f  log gcd( Res(Φ_n,f) , Res(Φ_{n/2},f) )
> ```
> since every window prime satisfies `p > n²`. **So Conj:SA follows from a bound on the total
> logarithmic gcd of the two resultants, summed over the `≈ n⁶/36` sparse `±1` polynomials.**

`ℤ`-relations — the `D₃` term — are exactly `Res = 0`, and Lam–Leung classifies them
(`why_powers_of_two.md`). Everything else is the excess.

**Why this is the right *type*.** It is a degree/height computation, not an estimate
(`what_math_must_be_invented.md` §1), it targets the **window sum** — the corpus's only stable
statistic — and `max ≤ Σ` delivers the max for free, dissolving the `ℓ^∞`-vs-`ℓ²` obstruction (G4, G6,
G15, I1) rather than confronting it.

---

## 2. What the measurement immediately showed `[MEASURED — new]`

`n = 32`, `Φ_32 = T^16 + 1`, exact integer resultants via negacyclic Bareiss determinants, **all 320
collision pairs in the whole window**:

| | count | share |
|---|---|---|
| `Res(Φ_16, f) = 0` — the **`p₂` condition is a `ℤ`-identity** | **256** | **80 %** |
| `Res(Φ_16, f) ≠ 0` — both conditions genuinely mod `p` | 64 | 20 % |

> ### `[CORRECTION — the 80 % is an `n = 32` artifact]`
> Extended to full windows at `n = 64` and `n = 128` (a cheap test: `Φ_{n/2} = T^{n/4}+1`, so
> divisibility is a linear reduction, no determinant needed):
>
> | `n` | primes | collision pairs | **`p₂` integral** | share |
> |---|---|---|---|---|
> | 32 | 23 | 320 | 256 | **80.0 %** |
> | 64 | 49 | 2 496 | 512 | **20.5 %** |
> | 128 | 68 | 8 320 | 2 048 | **24.6 %** |
>
> **"Four in five" does not survive.** The stable statement is that the stratum is a substantial but
> minority share — **about a quarter** — and its absolute size is a power of two (`2⁸, 2⁹, 2¹¹`) while
> the total grows like the window sum. `[CONSISTENCY ✓]` total pairs × 72 / n³ = `0.703, 0.685, 0.285`
> reproduces the corpus's window-sum sequence `0.668, 0.659, 0.281` at `n = 32, 64, 128`.
>
> `[ALSO MEASURED]` **No collision pair is fully integral** (`0` of 11 136, all three scales) — as
> Lam–Leung requires, since a fully-`ℤ` pair would be a `D₃` torsion coset, not an excess.

> ### `[NEW STRUCTURE — corrected]` **About a quarter of collisions are only half-exotic.**
> In about a quarter of colliding pairs the degree-2 equation `p₂(A) = p₂(B)` holds **identically in
> `ℤ[ζ_{n/2}]`** — it is not a `p`-coincidence at all. Only `e₁(A) = e₁(B)` is genuinely mod `p`.
> **The collision set stratifies by *how much of the relation is characteristic zero*, and the
> dominant stratum has exactly one mod-`p` condition instead of two.**

Worked example (`p = 3457`, `A = {ζ⁰,ζ⁸,ζ¹²}`, `B = {ζ²³,ζ²⁸,ζ³¹}`): squaring sends
`A ↦ {1, −1, η⁶}` and `B ↦ {η⁷, −η⁷, η⁶}` with `η = ζ²` of order 16. **Both squared multisets contain
an antipodal pair**, which cancels, leaving `p₂(A) = p₂(B) = η⁶` — a `ℤ`-identity. The `μ₂` relation
`1 + (−1) = 0` is doing the work, **one level down the tower**.

That is the same Lam–Leung length-2 relation as `why_powers_of_two.md`, but *after* the fold — which
is exactly why the fold is where the arithmetic lives.

**And the gcds are tiny.** A priori `|Res(Φ_32,f)| ≤ 6^16 ≈ 3×10^12`. Measured, for every sampled
pair, `gcd = 2^a · p` with the odd cofactor `1` in 32 of 36 samples (`2^9·p` recurring). **The two
resultants are coprime away from `2` and the single window prime.**

---

## 3. Why this is the `gcd(aⁿ−1, bⁿ−1)` problem in disguise `[LEAD]`

Bugeaud–Corvaja–Zannier (2003) prove `gcd(aⁿ−1, bⁿ−1) ≤ exp(εn)` for multiplicatively independent
`a,b`, via the subspace theorem; Ailon–Rudnick prove the **polynomial** analogue
`gcd(aⁿ−1, bⁿ−1) │ h` for a fixed `h`, and that one is **effective**. Our statement is of the same
shape — *two cyclotomic-type quantities built from the same data have a small gcd* — with `Φ_n, Φ_{n/2}`
in place of `aⁿ−1, bⁿ−1`.

`[CAUTION]` The BCZ side is **ineffective** and gives `exp(εn)`, which is far too weak and of the
wrong type (no constants). The Ailon–Rudnick side is effective but is about polynomial rings. **The
lead is the *shape*, not a citable bound.** Corvaja–Zannier is already in the corpus via `G15` — but
via their *subgroup-equation* work, not their *gcd* work. Those are different papers and the gcd line
has not been swept. `[ACTION — new sweep target]`

---

## 4. Two readings from the two links `[FRAMING]`

### 4a. List decoding: we need the **average** list size, and coding theory says that is the easy one

`h(z)` **is** a list size: the number of messages consistent with the received syndrome `z`. The two
classical regimes map exactly:

| coding theory | here |
|---|---|
| **Johnson bound** — unconditional, combinatorial, `L ≤ O(1/ε)` inside the Johnson radius, via a positivity/second-moment argument on the sphere | `h_max = O(1)` (`hmax_matching_reformulation.md`) — the pointwise route |
| **Elias average-list-size** — pure double counting of balls, gives the *expected* list size for free at any radius | the annealed bound the corpus already owns (`B8`, "dead in expectation") |
| list-decoding **capacity** | refuted here; the endpoint is `δ_LDC = H_q^{-1}(1−ρ)` |

> **The point:** coding theory routinely bounds the *average* list size at radii where the *max* is
> unbounded, and `Σ_z \binom{h(z)}{2} = O(n³)` is an average-type statement. The measured slack is
> large — with `h_max = 2` and `Exc ⩽ 0.28n³`, `Σ_z \binom{h}{2} ≈ 0.004 n³`, a factor `≈ 250` of
> room. **We have been aiming at the Johnson-type statement when the Elias-type statement suffices.**
> What is missing is that Elias's double count needs a *linear* structure over the reals; ours is
> mod `p`. **The resultant framing supplies the missing linearity — `log|Res|` is additive.**

### 4b. Universal codes: Conj:SA has the universal-coding *contract*

A universal code guarantees `E[ℓ] ≤ c₁H + c₂` **for every source**, with no distributional
assumption. Conj:SA says `Exc ≤ C·n³` **for every window prime**, with no averaging over `p`. Same
contract: a constant factor, uniform over the "source", worst case. And the corpus's Rényi-2 reading
(`entropy_clt_reading.md`: `H₂^max − H₂ = log₂(1 + Exc/D₃)`, measured worst deficit `0.068` bits)
already puts it in redundancy units — **Conj:SA is exactly "the redundancy of `Σ` is `O(1)` bits,
uniformly in `p`".**

The transferable technique is **Kraft/McMillan**: universal codes are proved by *counting
descriptions*, `Σ_f 2^{−ℓ(f)} ≤ 1`. In §1's language the description length of a collision is
`log|Res(Φ_n,f)|`, and by Boyd–Lawton `log|Res(Φ_n,f)| ∼ φ(n)·m(f)` with `m` the **Mahler measure**.
So a Kraft-type inequality over the sparse `±1` polynomials, weighted by Mahler measure, is a
concrete route to the `Σ_f log gcd` bound of §1. Lehmer's problem lurks here (a lower bound on `m(f)`
for non-cyclotomic `f`) — **and Lehmer-type lower bounds are exactly what would make the gcd sum
converge.** `[SPECULATIVE — but it is the first route in this corpus that would produce a constant
from a known open problem rather than from a new one.]`

---

## 5. Status

| item | tag |
|---|---|
| `collision at p ⟺ p │ gcd(Res(Φ_n,f), Res(Φ_{n/2},f))` | **[DERIV — exact]** |
| the two conditions are consecutive **FRI-tower levels** of the same `f` | **[DERIV]** |
| `Σ_{p∈W} Exc(p) ≤ (1/2log n)·Σ_f log gcd(...)` | **[DERIV]** — targets the window sum, gets the max free |
| **`≈25 %` of collision pairs have `Res(Φ_{n/2}, f) = 0` — `p₂` is a `ℤ`-identity** | **[MEASURED, 11 136 pairs, n = 32/64/128]** — the `n=32` figure of 80 % was an artifact |
| no collision pair is **fully** integral (0 / 11 136) | **[MEASURED — as Lam–Leung requires]** |
| total pairs × 72 / n³ = 0.703, 0.685, 0.285 reproduces the corpus window sum | **[CONSISTENCY ✓]** |
| mechanism of that stratum: an antipodal pair **after** the fold | **[DERIV + worked example]** |
| `gcd = 2^a·p` with odd cofactor 1 in 32/36 samples, vs a priori `6^16` | **[MEASURED]** |
| BCZ / Ailon–Rudnick `gcd(aⁿ−1,bⁿ−1)` is the same shape | **[LEAD — shape only; BCZ ineffective, AR is polynomial]** |
| the CZ **gcd** papers have not been swept (only the subgroup-equation ones) | **[ACTION]** |
| we need Elias-type *average* list size, not Johnson-type *max*; slack ≈ 250× | **[DERIV]** |
| Conj:SA = "`Σ` has `O(1)` bits of redundancy uniformly in `p`" = the universal-coding contract | **[FRAMING]** |
| ~~Kraft + Boyd–Lawton + Lehmer as a route to `Σ_f log gcd`~~ | **[DEAD — tested same day]** see `depletion_refuted_mahler_is_the_wrong_invariant.md`: collisions have ordinary Mahler measure, the size route is off by `n⁴/log n`, and Lehmer pushes the wrong way |
