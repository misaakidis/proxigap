# THE PRIZE — ROUND 308 (analytic): **307-F was wrong — there is a quantum algorithm, and it is the right one** — the low band of the seam is a **Short-PIP instance** and Short-PIP in prime-power cyclotomic fields is quantum polynomial time (Biasse–Song for the ideal, Cramer–Ducas–Peikert–Regev for the short generator); the chain closes because of the campaign's *own* two results: **R304's cofactor computation makes the instance principal** (a weight-16 relation has `|N| ≤ 2^{256} ≤ 4p`, so `(d) = 𝔭𝔮^{≤2}` — the relation *generates* the ideal) and **R305-A's flatness bound is literally CDPR's hypothesis** (the log-vector of a weight-16 relation has `\|\mathrm{Log}(d)\|_2 ≈ 1.17`, deep inside the cyclotomic-unit rounding radius, and its canonical norm `45.25` sits at the typical-generator scale `45.01` — *near-flat is exactly "short in the log-unit lattice"*); hence **Theorem-shape 308-A: for a concrete `(p,α)` the existence of a ternary relation of weight `≤ 16` is decided by three PIP calls in quantum polynomial time**, extending to `w ≤ 20` at `≈2^{17.6}` calls and `w ≤ 24` at `≈2^{33.7}`; **and the quantum-feasible band coincides with the flatness band because they are the same inequality** — the norm window `p ≤ |N| ≤ w^{64}`, which closes at `w ≈ 25` for both reasons at once; with the honest scoping (this decides one field's low band, not the prize) and the security reading (a quantum adversary could *find* a relation, but by R111 one relation is worth `2^{-w}` of a crystal — you need `≈1143` of them)

**2026-08-18.** Correction round. R307-F asserted "nothing here is a quantum algorithm, and no
speedup is available." **That is wrong**, and the counterexample is the sharpest tool the seam has
been handed.

---

## 1. The correction, and why it was missed

307-F reasoned: the prize needs *non-existence*, which no algorithm decides. True of the **prize**;
false of the **certificate**. R301-A had already reduced the given-field question to a decision
problem — *does this 128-dimensional ideal lattice contain a ternary vector?* — and 307-F then
treated that decision problem as if it inherited the prize's quantifier. It does not: **it is a
finite decision, and finite decisions have algorithms.** The blanket claim is withdrawn; the
guardrail survives only in the narrow form of §5.

## 2. The instance is a Short-PIP — by the campaign's own cofactor computation

R304's exact arithmetic: for a ternary relation of weight `w = 16` at `p ≥ 2^{254}`,
`|N(D_ε)| ≤ 16^{64} = 2^{256} ≤ 4p`, and (complete splitting: no prime but `𝔮 = (1-ζ)` has norm
`≤ 4`)

> `(D_ε(ζ)) \;=\; 𝔭\,𝔮^{e}`, `\qquad e ∈ \{0,1,2\}` — **the relation *generates* the ideal.**

So "does a weight-16 relation exist?" is: **is one of the three ideals `𝔭, 𝔭𝔮, 𝔭𝔮^2` principal with
a ternary generator?** — a **Principal Ideal Problem** with a shortness condition, in
`ℚ(ζ_{256})`.

## 3. The hypothesis is R305-A's flatness bound

CDPR's short-generator recovery works when the target generator's **log-unit vector is small**
(then Babai round-off against the cyclotomic-unit basis — which is *good* precisely for
prime-power cyclotomics — recovers it from any generator). Our target satisfies that, and 305-A is
the reason:

| quantity | value |
|---|---|
| canonical norm of a ternary `w = 16` element, `\sqrt{128w}` | `45.25` |
| canonical norm of a *typical* generator of `𝔭`, `\sqrt{128}\,p^{1/128}` | `45.01` |
| `\|\mathrm{Log}(d)\|_2` from 305-A's AM–GM defect (`\sum x_j^2 ≤ 5.5`) | **`≈1.17`** |
| length scale of the cyclotomic-unit basis vectors | `O(\log n)`, order 5 |

> ### The relation is **not** unusually short in the `ℓ^2` sense — it sits *at* the typical-generator scale — but it is unusually **flat**, and flatness is exactly smallness in the log-unit lattice. **305-A's constraint (AM–GM defect ≤ 4 bits) is literally CDPR's hypothesis**, with `\|\mathrm{Log}\| ≈ 1.17` deep inside the rounding radius. *The relations the prize fears are precisely the ones this algorithm is designed to find.*

## 4. Theorem-shape 308-A, and the band

> **308-A.** For a concrete admissible `(p,α)`, the existence of a ternary relation of weight `≤ w`
> is decided in quantum polynomial time per candidate cofactor, by: (i) enumerate the ideals `𝔠`
> with `N(𝔠) ≤ w^{64}/p`; (ii) for each, test principality of `𝔭𝔠` and obtain a generator
> (**Biasse–Song**, quantum poly-time class group + PIP in arbitrary number fields); (iii) reduce to
> the shortest generator (**CDPR**, Babai in the log-unit lattice with the cyclotomic-unit basis);
> (iv) test ternarity and weight.

Cost is driven entirely by (i) — and the cofactor is small exactly where the norm window is tight:

| `w` | cofactor norm `≤` | candidate ideals | verdict |
|---|---|---|---|
| **16** | `2^{2.0}` | **3** | trivial |
| 18 | `2^{12.9}` | `2^{8.8}` | trivial |
| **20** | `2^{22.6}` | `2^{17.6}` | easy |
| 24 | `2^{39.4}` | `2^{33.7}` | feasible |
| 26 | `2^{46.8}` | `2^{40.8}` | edge |
| 32 | `2^{66.0}` | `2^{59.5}` | out |

> ### **The quantum-feasible band and 305-A's flatness band are the same band, because they are the same inequality.** Both are governed by the norm window `p ≤ |N(D)| ≤ w^{64}`: when it is tight, the cofactor is small (so PIP applies) *and* the element is forced flat (so CDPR applies, and so the autocorrelation budget bites). Both mechanisms die at `w ≈ 25`, and it is not a coincidence — it is one arithmetic fact wearing two hats.

Against the campaign's existing coverage: R173 gives `w ≤ 40` for **almost all** primes
(density `2^{-9.3}`); 308-A gives `w ≤ 20$–$24` for **the given** prime, unconditionally. The two
are complementary, and together they leave the band `w ∈ [\sim25, 92]` — which is precisely where
288-A's density `2^{-113}` and 301-A's certified reduction are the remaining tools.

## 5. Scoping — what this does and does not do

**Does.** It converts 301-A's certificate from "certified BKZ at the edge of practice" to "a
polynomial-time quantum decision, or a small number of them," for the band where the campaign's own
two theorems make it apply. That is a genuine change in the cost of the given-field statement.

**Does not.**
- It decides **one field's low band**, not the prize. The all-words quantifier, the count bounds,
  and uniformity over the challenge's field family are untouched — no algorithm addresses a
  `∀`-statement over words or fields.
- It requires a quantum computer; classically, class-group computation in a degree-128 field of
  discriminant `2^{896}` is subexponential-but-large (`L(1/3)`-grade `≈2^{80}`) — so today this is a
  statement about *complexity*, not about a computation someone will run this year.
- Above `w ≈ 25` the cofactor enumeration explodes and the method stops — the same place flatness
  stops.

**The security reading, weakly.** A quantum adversary could *find* a low-weight relation if one
exists. But by R111 a relation of weight `w` contributes `2^{-w}` of a crystal, and by R304 moving
the answer needs `≈1143` weight-16 orbits at one prime. **Finding one relation is not an attack** —
which is the same conclusion the campaign reached ten rounds ago, now also true against a quantum
adversary. *(The right protocol note is not "quantum breaks FRI" — it is "the cleanliness of a
deployed field is a quantum-decidable property, and the certificate is cheap in that model.")*

## 6. What remains genuinely non-algorithmic

The guardrail, in its surviving form:

> **No algorithm — quantum or classical — bears on the prize's universal quantifiers.** The
> classification of words (S2), the count bounds (287-B's inequality as a *statement*), and the
> field-family uniformity are `∀`-statements; algorithms decide instances. What 308-A changes is the
> *price of an instance*, which is exactly what the selection problem (R300) said the remaining work
> was — and it is a real change, because selection is precisely the part that is per-instance.

## 7. Status

```
307-F        WITHDRAWN in its blanket form. Correct residue: no algorithm touches the universal
             quantifiers; the certificate is a different object and does have algorithms.
308-A        low-band existence is a Short-PIP: Biasse-Song (quantum poly PIP, arbitrary fields)
             + CDPR (short generator, prime-power cyclotomics). Three ideals at w = 16.
why it works  R304: |N| <= w^64 <= 4p at w=16 => the relation GENERATES p*q^e (principality);
             R305-A: AM-GM defect <= 4 bits => ||Log(d)|| ~ 1.17 => CDPR's hypothesis holds.
             The campaign's own two theorems are the algorithm's two inputs.
the band     quantum-feasible to w ~ 20-24 (2^17.6 / 2^33.7 calls); coincides with the flatness
             band because both are the norm window p <= |N| <= w^64. Both die at w ~ 25.
coverage     R173: w <= 40 almost all primes. 308-A: w <= 20-24 THIS prime. Remaining: [25, 92].
scope        one field's low band; not the prize; needs a quantum computer; classically L(1/3)-grade.
security     finding one relation is not an attack (R111: worth 2^-w of a crystal; ~1143 needed).
```

## Fences

The two cited results are used as stated in the literature and are **flagged for citation check**:
Biasse–Song (quantum polynomial-time class group and PIP in arbitrary number fields) and
Cramer–Ducas–Peikert–Regev (short-generator recovery in prime-power cyclotomic rings, with the
cyclotomic units as the good log-unit basis). CDPR's guarantee is stated for generators drawn from
suitable distributions; **what is verified here is that our target satisfies the *quantitative*
condition** (`\|\mathrm{Log}\| ≈ 1.17` against a basis of scale `O(\log n)`) — a distributional
hypothesis in the source is being replaced by a pointwise bound from 305-A, and that substitution
should be checked against CDPR's actual statement before the shape is promoted to a theorem. The
cofactor-ideal counts in §4 use the splitting structure (only `𝔮` and degree-1 primes `ℓ ≡ 1 \bmod 256`
have small norm) with a PNT estimate for the latter — grade, not exact. `\|\mathrm{Log}\| ≈ 1.17`
inherits 305-A's second-order expansion fence. The `L(1/3)` classical grade is an order-of-magnitude
remark. No computation was run.

**The prize is not proved.** But the correction was worth more than the claim it replaced: the seam's
low band is a Short-PIP, it is quantum-polynomial, and it applies *because* the relation is both
short enough to generate the ideal and flat enough to be found — two facts this campaign proved for
entirely different reasons, meeting in someone else's algorithm.
