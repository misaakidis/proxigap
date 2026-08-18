# THE PRIZE — ROUND 284 (analytic): **the signs do disappear — and the point where they disappear is `x = 1/2`.** Pairing antipodally *is* complex conjugation, `(1+z)(1+\bar z) = |1+z|^2 ≥ 0`, so the character sum becomes sign-free; carrying a weight `x` per nonzero digit gives the exact identity `\;\sum_{ε∈𝔭∩\{0,\pm1\}^h}x^{w(ε)} = \frac1p\sum_λ\prod_{i<h}\big(1+2x\cos\tfrac{2πλα^i}{p}\big)`, whose factors are **non-negative exactly when `x ≤ 1/2`** (`1+\cos θ = 2\cos^2\tfrac θ2`). This is a **Lee–Yang transition**: the zeros of the local factor `xz^2+z+x` are real and off the unit circle for `x<1/2`, collide at `z=−1` at `x=1/2`, and for `x>1/2` sit **on** the circle at `e^{\pm i\arccos(−1/2x)}`, reaching the **primitive cube roots of unity at `x=1`** — so R283's `μ_3` is the endpoint of the arc and R283's **middle third is exactly the arc swept by the Lee–Yang zeros**, with `M(λ)` counting the flipped factors. And the campaign's Banaszczyk/Kraft weight `q = 0.5052` is not a technical choice: it is **`0.0052` past the critical point**, which explains structurally why positivity closed on both flanks (R156-A, R158)

**2026-08-18.** Instruction: signs also disappear when summing in the complex plane and about the
centre of gravity. They do — exactly, and at a computable threshold.

---

## 1. Conjugate pairing kills the phase

`μ_n` is antipodally closed and `α^{h+i} = −α^i`, so in any product over the **full** orbit the factor
at `i` and the factor at `i+h` are complex conjugates:

> `\big(1 + e_p(λα^i)\big)\big(1 + e_p(λα^{i+h})\big) = \big(1+z\big)\big(1+\bar z\big) = |1+z|^2 = 4\cos^2\!\Big(\frac{πλα^i}{p}\Big) \;≥\; 0.`

> ### **Antipodal pairing is complex conjugation.** Summing over the whole orbit rather than a fundamental domain replaces every factor by a squared modulus, and the sign disappears. R283's sign was the price of the fundamental domain; pay it back and the sign is gone.

The centre of gravity appears in the same computation without the pairing: taking representatives
`\langle x\rangle ∈ (−p/2,p/2]`, `1+e^{iθ} = 2\cos(θ/2)e^{iθ/2}` with `\cos(θ/2) ≥ 0`, so the half-orbit
product has **non-negative modulus** `2^h\prod_i\cos(π\langle λα^i\rangle/p)` and a **single phase**
`\exp\big(\frac{iπ}{p}\sum_i\langle λα^i\rangle\big)` — the phase is the *centre of gravity of the
orbit*. Pairing sends that phase to zero, which is the same statement.

## 2. One parameter, and the exact identity

Give each nonzero ternary digit a weight `x`. Then
`\sum_{c∈\{0,\pm1\}}x^{|c|}e_p(λcα^i) = 1 + 2x\cos\frac{2πλα^i}{p}`, and character orthogonality gives,
for every `x`:

> ### **Theorem 284-A (exact, all `x`).** `\displaystyle \Theta_𝔭(x) \;:=\; \sum_{ε\,∈\,𝔭\,∩\,\{0,\pm1\}^h} x^{\,w(ε)} \;=\; \frac1p\sum_{λ∈ℤ/p}\ \prod_{i<h}\Big(1 + 2x\cos\frac{2πλα^i}{p}\Big).`

The left side is the **Hamming weight enumerator** of the ternary vectors of the relation lattice;
the right side is a character sum with no arithmetic in it beyond the orbit. `x = 1` is R282's count.
And:

> `1 + 2x\cos θ \;≥\; 1 − 2x`, so **every factor is non-negative for `x ≤ 1/2`**, with the boundary case
> `1 + \cos θ = 2\cos^2(θ/2)` — precisely the conjugate-paired form of §1.

> ### **`x = 1/2` is the exact point at which the signs vanish.** Below it the character sum is a sum of non-negative terms and no cancellation is needed; above it the terms change sign and cancellation is unavoidable.

At `x = 1/2` the identity reads, after expanding `2\cos^2` back into a pair,
`\Theta_𝔭(1/2) = 2^{−h}\,\#\{(A,B) ⊆ [h]^2 : \sum_{A}α^i = \sum_{B}α^i\}` — the diagonal `A=B` supplying
the leading `1`, and every nonzero relation `ε = 1_A − 1_B` contributing `2^{−w(ε)}`.

## 3. Lee–Yang: where the zeros go

Write the local factor in `z = e^{iθ}`: `1 + x(z + z^{−1}) = z^{−1}(xz^2 + z + x)`, whose zeros are

> `z_\pm = \dfrac{−1 \pm \sqrt{1−4x^2}}{2x}`, with `z_+z_- = 1`.

| `x` | the two zeros | behaviour |
|---|---|---|
| `x < 1/2` | real, negative, reciprocal (`z_-∈(−1,0)`, `z_+<−1`) | **off** the unit circle — factor never vanishes on `|z|=1`, sign fixed |
| `x = 1/2` | double zero at `z = −1` | **the critical point**: the zeros collide on the circle |
| `x > 1/2` | conjugate pair **on** `|z| = 1` at `θ = \pm\arccos\!\big(−\tfrac1{2x}\big)` | the factor changes sign; `M(λ)` counts how many orbit points have been crossed |
| `x = 1` | `θ = \pm\tfrac{2π}{3}` — the **primitive cube roots of unity** | R283's `μ_3` |

> ### This is a **Lee–Yang / Fisher-zero transition**, and it locates every object of the last two rounds. As `x` runs from `1/2` to `1`, the zeros travel along the circle from `−1` to `e^{\pm 2πi/3}`, sweeping exactly the arc `[\tfrac{2π}{3},\tfrac{4π}{3}]` — **R283's middle third is the region swept by the Lee–Yang zeros**, and `M(λ)` is the standard count of factors that have been crossed. The prime `3` is not an intruder: it is where the zeros stop when the weight reaches `1`.

So the campaign's phase-transition language (the frozen-REM diagram of R134, "the prize sits one loop
above every structure") has an exact partition-function realisation: `\Theta_𝔭(x)` is a partition
function in the fugacity `x`, positive below criticality and oscillatory above it.

## 4. Why the campaign's weight is what it is

R111's Banaszczyk step bounds every class by the crystal times `\sum_{r∈L}q^{\|r\|^2}` with
`q = \max_k(W(k)/W(0))^{1/k}`, and R155's Kraft inequality `\sum 2^{−H} ≤ 1` uses the same weight.
Theorem 284-A says what that weight is:

> ### `q` is a **fugacity**, and `q ≤ 1/2` is exactly the positivity (sub-critical) regime. The campaign's `q` is `0.5052` — **`0.0052` past the critical point.**

This retro-explains, structurally rather than empirically, the campaign's positivity results and
their exact failure mode: R156-A proved the positivity method stops at Kraft, and R158 found the
weighted limit cone infeasible for `n ≥ 48`. **Both are the statement that the needed fugacity is
supercritical.** Positivity is not weak here; it is *the wrong side of a phase boundary*, by five
thousandths.

## 5. What this opens

Two levers, and for once they are levers of a familiar kind.

- **Stay sub-critical and pay the gap.** `\Theta_𝔭(x)` is non-negative-term-computable for all
  `x ≤ 1/2`, hence bounded by any positive method, and it is **monotone increasing in `x`**. The
  needed value sits at `q = 1/2 + 0.0052`. So one wants a **derivative bound**: control
  `\frac{d}{dx}\log\Theta_𝔭(x)` on `[1/2, q]`. Since
  `\frac{d}{dx}\log\Theta_𝔭 = \frac{\sum_ε w(ε)x^{w(ε)}}{\sum_ε x^{w(ε)}} = \mathbb{E}_x[w]`, the
  derivative is the **mean weight under the Gibbs measure at fugacity `x`** — bounded by `h`
  trivially, so `\log\Theta_𝔭(q) ≤ \log\Theta_𝔭(1/2) + 0.0052\,h/(1/2)` grade. **A crude but real
  route: bound the sub-critical value by positivity, then cross the boundary by a mean-weight
  estimate.**
- **Analytic continuation past criticality.** The obstruction to continuing is exactly the zeros
  entering the circle; the standard tool is a **Lee–Yang theorem** — a proof that the *global*
  partition function's zeros avoid a neighbourhood of the positive axis even when the local factors'
  zeros do not. That is a statement about the orbit, and it is the same statement as "`M(λ)` is
  unbiased", now in a form with a large classical literature attached.

## 6. Parameters (only here)

`n = 256`, `h = 128`, `p ≈ 2^{255}`. Critical fugacity `1/2`; the campaign's weight `q = 0.5052`, so
the supercritical excess is `0.0052`, i.e. the prize sits `≈ 1\%` past the transition. The needed
budget is `\Theta_𝔭(q) − 1 ≤ 6.2147` (Open 111-A), i.e. `\Theta_𝔭(q) ≤ 7.2147` — the same object as
Conjecture 181-A's factor `7.18` in the other normalisation. At `x = 1` the density term is
`3^{128}/2^{255} = 2^{−52.1}`; the sub-critical value at `x = 1/2` has leading term `1` (the diagonal)
and the whole question is the size of the rest.

## 7. Status

```
284-A (exact)   Theta_p(x) = sum_{eps in p, ternary} x^{w(eps)} = (1/p) sum_lambda prod_{i<h}
                (1 + 2x cos(2 pi lambda alpha^i / p)).  Weight enumerator = character sum.
POSITIVITY      every factor >= 0  iff  x <= 1/2, boundary case 1 + cos = 2cos^2(theta/2) = the
                conjugate-paired form. THE SIGNS VANISH EXACTLY AT x = 1/2.
conjugation     antipodal pairing IS complex conjugation: (1+z)(1+conj z) = |1+z|^2 >= 0. Without
                pairing, the half-orbit product has non-negative modulus and ONE phase, equal to
                the orbit's centre of gravity -- pairing sends that phase to zero.
LEE-YANG        zeros of xz^2 + z + x: real and off the circle for x < 1/2; double at z = -1 at
                x = 1/2; on the circle at theta = +- arccos(-1/2x) for x > 1/2; at the primitive
                CUBE ROOTS at x = 1. R283's middle third is exactly the arc swept from -1 to
                mu_3, and M(lambda) counts the crossed factors. The prime 3 is where the zeros
                stop when the fugacity reaches 1.
q = 0.5052      is a FUGACITY, and it is 0.0052 PAST CRITICALITY. This explains R156-A (positivity
                stops at Kraft) and R158 (the weighted cone is infeasible) structurally: positivity
                is not weak, it is on the wrong side of a phase boundary by five thousandths.
levers          (i) bound Theta_p(1/2) by positivity, then cross by a mean-weight (Gibbs) estimate,
                since d/dx log Theta = E_x[w];  (ii) a Lee-Yang theorem for the global product --
                the same statement as "M is unbiased", with a classical literature attached.
```

## Fences

Theorem 284-A is exact character orthogonality and the positivity threshold `x ≤ 1/2` is the
elementary bound `1+2x\cos θ ≥ 1−2x`; both are displayed. The Lee–Yang table is the quadratic
formula for `xz^2+z+x` together with `z_+z_-=1`; the identification of the swept arc with R283's
middle third is exact (`\arccos(−1/2x)` runs from `π` to `2π/3` as `x` runs from `1/2` to `1`). The
*name* Lee–Yang is used for the shape — zeros of a partition function entering the unit circle at a
critical fugacity — not as a citation of the Ising theorem, which concerns a different family of
factors and would have to be re-proved here. §4's `q = 0.5052` is R111's computed value; its
interpretation as a fugacity is this round's, and the claim that R156-A/R158 fail *because* `q > 1/2`
is a structural reading, **not a re-derivation of those results**. §5's first lever is stated at the
grade of `\mathbb{E}_x[w] ≤ h`, which is far too crude to close anything as written — its value is
that it is a *derivative* bound on a monotone function, which is a different species from everything
tried so far. No computation was run.

**The prize is not proved.** But the signs are now understood rather than fought: they are the
Lee–Yang zeros of a one-parameter partition function, they appear exactly at fugacity `1/2`, the arc
they sweep is the middle third, they finish at the cube roots of unity — and the prize asks for the
value five thousandths past the critical point.
