# THE PRIZE — ROUND 296 (analytic): the atom becomes an **avoidance lemma**, and the missing bit is one — **`(m{-}1)|R| = \sum_B κ^*(B)` exactly** (`κ^*` counts `y` with both endpoints of the conic-chord in the free slots `μ_n∖B`), so **279-B′ ⟺ `\;\sum_B κ^*(B) ≤ \binom{n}{m-2}\frac{(n-m+2)(n-m+1)}{n}\;`** — *"the involution's image cannot dodge `B` better than uniformly"* — while the trivial bound gives `\binom{n}{m-2}(n-m+2)`: **the entire rung-1 atom is a factor `\frac{n}{n-m+1} ≈ 2`, the same single bit as R274's product-class-is-half-of-Johnson**; the dodging analysis: full dodgers need `κ ≥ 3` hence (292-B) are dihedral-or-accident, a dihedral bijection dodges only by *preserving* `B` — and **at odd `|B|` parity kills the half-turn and the nonsquare inversions, leaving only square-inversion-invariant `B`, which carry their own fixed point: the dodgers pay** (the parity–chirality payment); both extremals re-derived from the avoidance mechanism (the inversion *cannot* dodge — bijections hit `B` at exact rate; the eval's constant image dodges at *exactly* the uniform rate `\frac{n-m+2}{n}`); what remains of S2 is **partial dodging** — image–`B` anti-correlation without invariance — which requires zoo membership (two-condition loading, inductively classified) or a seam accident

**2026-08-18.** Analytic. Continuing: the dichotomy threshold (R295's open (a)) approached by
reformulating the atom itself.

---

## 1. The exact identity, and the avoidance form of the atom

For `(m{-}2)`-sets `B` define

> `κ^*(B) := \#\{\,y ∈ μ_n∖B:\; αy-β ≠ 0,\ \ σ_B(y) ∈ μ_n∖(B∪\{y\})\,\}` —
> the chords of `B`'s conic with **both endpoints in the free slots**, the added point non-amnesiac.

**Lemma 296-0.** `(m-1)\,|R| = \sum_B κ^*(B)` — each `A ∈ R` contributes its `m-1` presentations,
and conversely (checked both ways; the pole cases are exactly the amnesia cases and are excluded on
both sides; consistency with `|R| = \sum_T(m-d_T)` verified via
`\sum κ^* = \sum_T (m-d_T)(m-1)`). Hence, constants matching exactly
(`\binom{n}{m-2}\frac{(n-m+2)(n-m+1)}{n} = \frac{m(m-1)}{n}\binom nm`):

> ### **279-B′ ⟺ the Avoidance Lemma:** `\displaystyle \sum_B κ^*(B) \;≤\; \binom{n}{m-2}\,\frac{(n-m+2)(n-m+1)}{n}.`
>
> In words: `y` has `n-m+2` free slots; its partner `σ_B(y)`, *conditioned on lying in `μ_n`*, must
> also land in a free slot — and the lemma says it does so **at most at the uniform rate**
> `\frac{n-m+1}{n}`. **The adversary's entire remaining freedom at rung 1 is to make the
> involution's image dodge `B`; the atom says images cannot dodge.**

**The bit.** The trivial bound is `κ^* ≤ n-m+2` pointwise, giving `\binom{n}{m-2}(n-m+2)` — off by
the factor `\frac{n}{n-m+1} ≈ 2` **exactly**. The whole rung-1 classification is one bit above
trivial — *the same one bit* as R274's "the product class is exactly half the packing bound," now
visible as the same statement: the packing bound is the no-avoidance count, the truth is the
uniform-avoidance count.

## 2. Full dodgers are classified and, at odd `|B|`, they pay

Call `B` a **full dodger** if `σ_B` maps *every* free `y` into a free slot (`κ^* = n-m+2`-grade).

- A non-degenerate full dodger has `κ ≥ n-m+2 ≥ 3`, so by 292-B it is **dihedral or an accident**.
- A dihedral `σ` is a **bijection of `μ_n`**; its image of `μ_n∖B` is `μ_n∖σ(B)`, which avoids `B`
  **iff `σ(B) = B`** — full dodging requires the involution to *preserve* `B`.
- **Parity (`|B| = m-2` odd at the prize):** an involution preserving an odd set fixes a point of
  it. The half-turn fixes `\{0,∞\} ⊄ μ_n` — **excluded**. A nonsquare inversion has no fixed point
  in `μ_n` — **excluded**. What survives:

> ### **The parity–chirality payment.** At odd `|B|`, the only dihedral full dodgers are **square inversions `y \mapsto c/y` with `\sqrt c ∈ B`** — and their *other* fixed point `-\sqrt c` lies in `μ_n` and (generically) outside `B`: **every full dodger carries a fixed point into the `Q`-count.** Payment demanded per dodger: `≈ \frac{n-m+2}{n} ≈ 0.51` fix-units; payment carried: `1`. **The dodgers pay, with change** — except the sub-family with *both* roots in `B` (one extra membership condition, hence thinner by a factor `≈\frac{m}{n}`), which is the residual bookkeeping.

- Degenerate `σ_B` (rank-1, the Veronese locus): the image is a **single point** `ζ`; it dodges `B`
  iff `ζ ∉ B`, which — over the eval family's `B`-fibres — happens at *exactly* the uniform rate
  `\frac{n-m+2}{n}`. **The eval extremal saturates the Avoidance Lemma by dodging at precisely the
  allowed rate**, and the phase extremal saturates it from the other side — the inversion is a
  bijection and *cannot* dodge at all (`\text{image}∩B` has exact size `|B∖σ(B)|`). Both equality
  cases of 279-B′ are re-derived from the avoidance mechanism, one at each end (cannot-dodge /
  dodge-at-uniform-rate).

## 3. What remains: partial dodging

Between "cannot dodge" (bijections) and "full dodge requires invariance" (classified, paying) lies
**partial dodging**: `σ_B`'s image statistically anti-correlated with `B` without preserving it.
The mechanism audit:

- the image points of `σ_B` are algebraic in `B` (three functionals of `P_B`); anti-correlation
  with `B` beyond the uniform rate is a *joint* condition on `(Λ, B)` — for the classified families
  it evaluates to exactly-uniform (§2); for a general `Λ`, sustained anti-correlation over many `B`
  forces the loading of explicit loci (the zoo lines — R294's dichotomy, inductively classified);
- the un-classified residue is, once again, **mod-`p` accidents of two-point-evaluation
  structures**: the seam, in the same degree-2 clothing as R292-B.

So the S2 endgame is unchanged in substance but is now stated as a single sentence with a single
missing estimate:

> ### **S2 = the Avoidance Lemma**, whose trivial defect is one bit, whose full dodgers are classified and self-paying by parity–chirality, whose partial dodgers recurse into the zoo — and whose sporadic escapes are the seam.

## 4. Status

```
296-0    (m-1)|R| = sum_B kappa*(B)                                 IDENTITY (proved, both directions,
                                                                    poles = amnesia checked)
ATOM     279-B' <=> Avoidance Lemma: sum kappa* <= C(n,m-2)(n-m+2)(n-m+1)/n
                                                                    (constants match exactly)
THE BIT  trivial bound off by n/(n-m+1) ~ 2: the rung-1 atom is ONE BIT above trivial --
         the same bit as R274's product-class = half-of-Johnson
DODGERS  full dodge => kappa >= 3 => dihedral-or-accident (292-B); dihedral dodge => sigma(B) = B;
         odd |B| kills half-turn and nonsquare inversions (PARITY); square-inversion dodgers carry
         a fixed point (CHIRALITY): the dodgers pay, with change            [PROVED, mechanism]
EXTREMALS both re-derived from avoidance: phase = cannot-dodge (bijection), eval = dodges at
         exactly the uniform rate (constant image)                          [verified]
OPEN     partial dodging (image-B anti-correlation without invariance): recurses into the zoo
         (R294 dichotomy) + seam accidents; the both-roots-in-B thin sub-family bookkeeping
```

## Fences

296-0 is displayed with the pole/amnesia correspondence checked in both directions and reconciled
with `|R| = \sum(m-d_T)`; the constant identity
`\binom{n}{m-2}(n-m+2)(n-m+1) = m(m-1)\binom nm` is elementary. §2's parity argument needs `|B|`
odd — true at the prize (`m-2 = 125`) and at every instance with `n-k` even; at even-`|B|`
instances the half-turn dodgers revive and the analysis must add them (they are the even-crystal
sector — flagged, not done). "Generically outside `B`" for the second root carries the
`\frac mn`-thin residual sub-family, stated but not bounded. §2's eval computation uses the
`B`-fibre structure of the eval family (R288/R295) and is exact at the displayed level. §3 is an
audit, not a proof: "sustained anti-correlation forces loading" is R294's dichotomy *cited*, whose
threshold constant is still the open item (a). No computation was run.

**The prize is not proved.** But the rung-1 atom now reads like something from the first week of a
combinatorics course: *a set cannot be systematically avoided by the images of an involution that
its own values define* — the trivial count is off by exactly one bit, the things that dodge fully
are forced by parity to carry their own payment, and everything still unknown is either the zoo one
level down or one prime's accidents.
