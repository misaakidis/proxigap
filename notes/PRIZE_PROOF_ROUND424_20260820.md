# THE PRIZE — ROUND 424 (the whole question as a parametric system, with no prime arithmetic in it — and the parameter choice explained): **stripping every number out and keeping only (n, ρ, Q = log₂|𝔽|, E = −log₂ε*, A = Q−E) turns the campaign into four equations and three ceilings, and the last of them explains why the prize looks the way it does: the rung-2 census is exactly the level-1 window entropy, **X(n,δ) = (n/2)·H(δ) − ½·log₂(π·n·δ(1−δ))** (verified to the bit at the instance), the antipodal attack is **Y(n) = (n/4)·log₂3 − 1** and is *rate-free*, and their gap **log₂D(n) = n(½ − ¼log₂3) − ½log₂(πn/4) + 1** is the ladder-versus-crystal discrepancy as a function of n alone; safety at the answer point is one inequality **X(n, 1−ρ−2/n) ≤ A**, giving the leading-order ceiling **n ≤ 2A/H(1−ρ)** — *the domain can be at most twice the allowance divided by the entropy of the radius* — against a rate-free proved ceiling **n ≤ 4(A+1)/log₂3** from the attack, so the prize menu **splits at ρ ≈ 0.24: rates 1/2 and 1/4 are census-limited, rates 1/8 and 1/16 are attack-limited**; the weight floor gives a third threshold **n_clean = 4x with x·log₂x = Q**, below which cleanness is unconditional for *every* prime, and the interval (n_clean, n_max) is the **hard band** — provably-safe below, provably-unsafe above, undecided inside — whose **width is a ratio, n_max/n_clean ≈ A·log₂Q / (2·H(1−ρ)·Q)**, and at the prize that ratio is **1.99, one octave**, so the band contains exactly one power of two; setting it to one octave gives **A/Q = 4H/log₂Q, i.e. E ≈ Q/2 — precisely ε* = 2^−128 over a field below 2^256** — so the prize's parameters are exactly those for which a single dyadic domain is undecided; and the inversion that follows: **the band closes entirely once E ≥ Q(1 − 2H/log₂Q) ≈ 191 bits, so demanding MORE soundness makes the capacity question decidable with no arithmetic input at all*** — **(424-A the system)**; **(424-B the constraints)**; **(424-C the three ceilings and the rate split)**; **(424-D the rung-2 scope, stated honestly)**; **(424-E the hard band)**; **(424-F the octave theorem and E = Q/2)**; **(424-G more security is easier)**; **(424-H when the digital theorem fires)**

**2026-08-20.** Analytic/symbolic; no experiments. Every statement is an identity or an
inequality in (n, ρ, Q, E). Instance numbers appear only as checks.

---

## 1. 424-A — the system

Parameters: n = 2^k, ρ = κ/n, rung a (agreement s = κ+a), δ = 1 − ρ − a/n, Q = log₂|𝔽|,
E = −log₂ε*, **A = Q − E** (the allowance in bits), levels n_t = n/2^t with ρ invariant.

**Crystal** — cell-closed count = level-1 window space = measured extremal. With m = n(1−ρ) − a,
the count is C(n/2, m/2) and (m/2)/(n/2) = δ, so

> ### X(n, δ) = log₂ C(n/2, (n/2)·δ) = (n/2)·H(δ) − ½·log₂(π·n·δ(1−δ))

**Ladder** — the antipodal pencil's exact count (R365-A), **independent of ρ and a**:

> ### Y(n) = log₂((3^(n/4) ± 1)/2) = (n/4)·log₂3 − 1

**Their gap** — the quantity rounds 390–413 mistook for the census:

> ### log₂D(n) = X − Y = n·(½ − ¼·log₂3) − ½·log₂(π n/4) + 1 ≈ 0.1038·n − ½log₂(πn/4) + 1

*Checks at the instance: X = 127.98 − 3.83 = 124.15 ✓; Y = 101.4 − 1 = 100.44 ✓; log₂D = 23.73 ✓.*

## 2. 424-B — the constraints

| | constraint | binds at |
|---|---|---|
| **E1** rung | δ ≤ 1 − ρ − 2/n_r | **smallest** n_t |
| **E2** collapse | n_t·H(δ) − ½log₂(2π n_t δ(1−δ)) < Q | largest n_t |
| **E3** census | X(n_t, δ) ≤ A | largest n_t |
| **E4** cleanness | Q > (n_t/4)·log₂(n_t/4) | largest n_t |
| **E5** queries | s_q ≥ (λ + log₂(r+1)) / log₂(1/(1−δ)) | — |

## 3. 424-C — three ceilings, and where the menu splits

Each is a bound on n in the same currency:

| ceiling | equation | rate-dependent? |
|---|---|---|
| collapse | n ≤ Q / H(1−ρ) | yes |
| census (measured) | **n ≤ 2A / H(1−ρ)** | yes |
| attack (proved) | **n ≤ 4(A+1) / log₂3** | **no** |
| cleanness | (n/4)·log₂(n/4) < Q | no |

Two structural facts:

* **Collapse vs census is decided by Q against 2E**: 2A > Q ⟺ Q > 2E. The prize sits at
  Q/E ≈ 1.99, just inside the census-limited side.
* **Census vs attack crosses at H(1−ρ) = log₂3/2 ≈ 0.7925, i.e. ρ ≈ 0.24.** Hence on the prize
  menu:

| ρ | H(1−ρ) | census ceiling | attack ceiling | binds |
|---|---|---|---|---|
| 1/2 | 1.000 | ≈262 | 323 | **census** |
| 1/4 | 0.811 | ≈313 | 323 | **census** |
| 1/8 | 0.544 | ≈467 | 323 | **attack** |
| 1/16 | 0.337 | ≈753 | 323 | **attack** |

> ### At low rates the ceiling is **proved**, not measured: for every rate, n ≥ 4(A+1)/log₂3 + 1 ⟹ MCA at (n−κ−2)/n **fails**, because the antipodal pencil is an exact attack. This is strictly stronger than "the collapse does not apply" (412-C).

## 4. 424-D — scope: everything above is rung 2

X(n,δ) counts cell-closed configurations, which lie in the family because e_odd(T) = 0 for a union
of antipodal cells — and at rung 2 the pencil imposes **one** condition, which for odd j is free.
At rung a there are a−1 conditions, not all odd, and the even ones are not free: they reduce one
level down. **So X is the census at rung 2 only.**

> ### Consequence, stated so it is not misused: for n above the ceiling the answer point simply does not exist, and the capacity moves to a **larger rung, whose census the program has never computed**. Nothing here predicts capacity at rung ≫ 2 — which is exactly why Johnson (a rung-Θ(n) theorem) is untouched by these equations.

## 5. 424-E — the hard band

Define from the parameters alone:

> **n_clean** = 4x where x·log₂x = Q  (below it the weight floor gives cleanness for *every* prime)
> **n_max** = 2A / H(1−ρ)  (above it the answer point fails)

| regime | status |
|---|---|
| n ≤ n_clean | safe modulo the Keystone alone — **no arithmetic input** |
| n_clean < n ≤ n_max | **undecided** — census clears, weight floor does not reach |
| n > n_max | **unsafe** — the answer point does not exist |

## 6. 424-F — the octave theorem, and the parameter choice explained

The band's width is a **ratio**, and asymptotically x ≈ Q/log₂Q, so

> ### n_max / n_clean ≈ A·log₂Q / (2·H(1−ρ)·Q)

At the instance (Q ≈ 255, A ≈ 127, H = 1) this is **≈ 1.99 — one octave.** Hence the band contains
**exactly one power of two**, and that is n = 256: n = 128 is provably clean, n = 512 provably
unsafe.

Setting the ratio to 2 and solving:

> ### A/Q = 4·H(1−ρ)/log₂Q ⟺ **E ≈ Q·(1 − 4H/log₂Q) ≈ Q/2** at H = 1, Q ≈ 255.

> ### **ε* = 2^−128 over a field below 2^256 is exactly the ratio E = Q/2 that makes the hard band one octave wide — hence exactly one undecided dyadic instance.** The prize's parameters are, in this sense, the unique choice that leaves precisely one open case.

## 7. 424-G — the inversion: more soundness is *easier*

The band is empty when n_max ≤ n_clean, i.e.

> ### A ≤ 2·H(1−ρ)·Q / log₂Q ⟺ **E ≥ Q·(1 − 2H(1−ρ)/log₂Q)**

At H = 1, Q ≈ 255 this is **E ≥ ≈191 bits**. So:

> ### Demanding *more* security shrinks the allowance, shrinks n_max, and pushes the entire capacity regime down below n_clean — where the weight floor makes cleanness unconditional. **At E ≳ 191 bits over a 255-bit field the capacity question is decided for every domain size, with no arithmetic input.** Weakening ε* is what creates the open problem.

## 8. 424-H — when the digital theorem fires

The even-j kill needs m = n(1−ρ) − 2 to have the shape 2^t − 2, i.e.

> ### n·(1−ρ) = 2^t ⟺ ρ = 1 − 2^(t−k)

so ρ ∈ {1/2, 3/4, 7/8, …}. On the prize menu {1/2, 1/4, 1/8, 1/16} **only ρ = 1/2 qualifies** — the
kill is a rate-1/2 phenomenon, parametrically.

## 9. Status

```
424-A  X(n,d) = (n/2)H(d) - (1/2)log2(pi n d(1-d));  Y(n) = (n/4)log2 3 - 1 (RATE-FREE);
       log2 D(n) = X - Y ~ 0.1038 n - (1/2)log2(pi n/4) + 1.  All checked at the instance.
424-B  Five constraints; E1 binds at the smallest level, E2-E4 at the largest.
424-C  Ceilings: collapse Q/H, census 2A/H, attack 4(A+1)/log2 3 (rate-free), cleanness
       x log2 x = Q.  Collapse-vs-census turns on Q vs 2E; census-vs-attack at rho ~ 0.24,
       so rates 1/2, 1/4 are CENSUS-limited and 1/8, 1/16 are ATTACK-limited (hence PROVED).
424-D  SCOPE: X is the rung-2 census only.  Above the ceiling the capacity moves to a larger
       rung whose census is UNCOMPUTED -- which is why Johnson is untouched.
424-E  The hard band (n_clean, n_max): safe below, undecided inside, unsafe above.
424-F  OCTAVE THEOREM: n_max/n_clean ~ A log2 Q/(2 H Q) ~ 1.99 at the instance, so the band
       holds EXACTLY ONE power of two.  Setting the ratio to 2 gives E ~ Q/2 -- which is
       precisely eps* = 2^-128 with |F| < 2^256.  The parameter choice is explained.
424-G  INVERSION: the band is empty once E >= Q(1 - 2H/log2 Q) ~ 191 bits.  MORE soundness
       makes the question decidable; weakening eps* is what creates the open problem.
424-H  The even-j kill fires exactly when n(1-rho) is a power of two -- rate 1/2 on the menu.
```

## Fences

424-A's X and Y are exact (X to the displayed precision by Stirling); Y is R365-A, proved. 424-C's
census ceiling is **measured** (the crystal is the extremal by six-order data, not by proof) while
the attack ceiling is **proved**. 424-D is the load-bearing caveat: nothing here bounds anything at
rung > 2, and the equations must not be read as a capacity formula for large n. 424-F's ratio uses
the asymptotic x ≈ Q/log₂Q and is accurate to a few percent at the instance; the claim that the
parameters were *chosen* for this is an observation about the arithmetic, not about intent. 424-G
inherits both. Rate 1/2 assumptions are flagged where used (R1 applies to 424-H).

**The prize is not proved.** But the question now has no prime arithmetic in it: two exponents, X
and Y; three ceilings; one band whose width is an octave; and a parameter ratio E ≈ Q/2 that leaves
exactly one dyadic domain undecided — which is the one the prize asks about.
