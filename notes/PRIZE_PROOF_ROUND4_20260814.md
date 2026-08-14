# THE PRIZE, RIGOROUSLY — ROUND 4: four chains reasoned end-to-end; the canonical denominator; GV = the second-generator activation
**2026-08-14.** Instruction: deep-reason end-to-end proof chains, then try the most promising,
elegant, elementary ones; circles/affine/residues welcome. Four chains were derived to completion
or to their exact point of death; the survivor produced a theorem, a unification, and the sharpest
structural identification of the threshold the program has:

> **Theorem P-D (low-complexity sector).** Every line whose windows have generic linear complexity
> `r* ≤ s` satisfies `B ≤ (n+1)s`; on the constant branch `B ≤ s`, **attained, and the bad slopes
> are exactly the core's coordinate ratios** — Theorems I/II reappearing as the jump locus of the
> canonical Padé denominator.
>
> **Identification.** The GV threshold **is** the activation of the second generator of the Hankel
> kernel: `r ≤ s` ⟺ single-generator (Padé-unique) regime ⟺ the season's entire rigid sector.
> **The surplus is a complexity budget.**

Two of my registered predictions failed and are corrected below (§4) — both failures taught more
than the successes. `experiments/prize_round4_20260814.py` → `data_prize_round4.txt`. **The prize
is not proved.** HANDOFF untouched per instruction.

---

## 1. The four chains, end-to-end

**Chain 1 — key equation (Berlekamp–Welch).** For bad `γ`: `E·(f̂₁+γf̂₂) ≡ Q (mod Π(X−x))`,
`deg E ≤ t`. Linear in `(E,Q)`, affine in `γ` — but beyond half distance solvability no longer
characterizes closeness; the missing condition is the divisibility `E | Q`, nonlinear. **Dies where
list decoding always dies.** (Verdict: closed.)

**Chain 2 — Prony on the circle.** `g_γ` is `t`-close ⟺ its high band `W_γ = A+γB` (length
`L = n−k`) is annihilated by a `Λ`, `deg ≤ t`, **dividing `X^n−1`** — the locator's roots must be
beads of the circle. Exact criterion, verified against the codeword engine (D1: agreement on every
line and slope tested). The `s×(t+1)` Hankel system is the syndrome picture in recurrence form.
(Verdict: the right coordinates; feeds Chain 4.)

**Chain 3 — the pencil as a curve.** `F(X,Y) = f̂₁+Yf̂₂` as a plane curve; closeness is not
algebraic in its coefficients. (Verdict: closed immediately.)

**Chain 4 — the canonical denominator.** On the stratum where the annihilator is unique up to
multiples, `Λ_min(γ)` is a Cramer-minor vector — **polynomial in `γ`, degree ≤ r*** — and bad
slopes lie where `Λ_min(γ) | X^n−1`. Pseudo-division of `X^n−1` by `Λ_min(γ)` gives remainder
coefficients that are polynomials in `γ` of degree `≲ ns`: **either `B ≤ ns+s`, or they vanish
identically — and then `γ ↦ Λ_min(γ)` is a morphism from a connected curve (`𝔸¹` minus finitely
many stratum points) to the finite discrete set of divisors of `X^n−1`, hence constant** — the
constant branch, handled by the ideal structure (§2). (Verdict: **the survivor.**)

## 2. Theorem P-D and its proof

**Kernel structure lemma** (classical, re-proved for self-containment): for a window of length `L`
and complexity `r`, the annihilators of degree `≤ D` form `Λ_min·𝔽[X]_{≤D−r}` — a *single*
generator — **iff `D ≤ L−r`**. Here `D = t`, `L = s+t`: the condition is **`r ≤ s`**. (Generating
functions: two coprime realizations `P₁/Λ₁ ≡ P₂/Λ₂ mod Z^L` with degree-sum `< L` are equal;
verified D2: kernel dimension `= t+1−r` on every planted window.)

> **Theorem P-D.** Let `r*` be the generic complexity of `W_γ` over `γ` (complexity only drops on
> the ≤ `r*` special slopes, by determinantal semicontinuity). If `r* ≤ s`:
>
> - **non-constant branch:** the map `γ ↦ Λ_min(γ)` is non-constant, and bad slopes satisfy
>   `prem(X^n−1, Λ_min(γ)) = 0`, a nonzero polynomial system of `γ`-degree `≤ s + (n−r*)s ≤ ns`;
>   adding the `≤ s` stratum-jump slopes: **`B ≤ (n+1)s`**.
> - **constant branch:** `Λ_min ≡ Λ_{T_c}` fixed. Then *every* witness `T` of every slope contains
>   the core `T_c` (kernel = multiples), the pair is jointly explained on every such `T` away from
>   jumps, and **the only bad slopes are the ≤ `s` jump slopes `γ = −e₁(x)/e₂(x)`, `x ∈ T_c`** —
>   the coordinate-ratio mechanism of Theorems I/II, now derived as the jump locus of `Λ_min`.
>   **`B ≤ s`, attained.**
>
> At the prize: `(n+1)s ≈ 2^{32.0}` against the allowance `2^{127}` — **95 bits of margin** for
> the entire class. ∎ (modulo the fences of §5)

**Verified** (D3–D5): the in-class monomial pencil obeys the bound with all bad-slope divisors
checking out; the constant-branch construction (`f₁, f₂` both corrupted on one core `T₀`, `|T₀|=6`)
gives `B = 6 = s` **exactly**, and the bad set *equals* the ratio set
`{22, 32, 49, 60, 84, 96}` — the theorem's tight case, measured to the element.

## 3. The identification: what the threshold *is*

The kernel's second generator (degree `L−r+1`) fits under the degree budget `t` exactly when
`r > s`. So:

> **`r ≤ s`: Padé-unique regime.** One canonical denominator, polynomial in `γ`; rigidity;
> `𝔸¹`-connectedness forbids wandering through the finite torsion set; `B ≤ (n+1)s`.
> **`r > s`: two-generator regime.** The kernel is a moving `(t+1−s)`-dimensional space; "bad"
> becomes "the moving space catches a torsion divisor"; each divisor gives ≤ 1 slope (two-point
> principle) and *counting the catches is the open problem*.

The consistency audit that killed the naive miracle is itself the finding: a generic window of
length `s+t` has complexity `≈ (s+t)/2 ≫ s`, so generic lines live in the two-generator regime —
as Part A demands (some line above threshold must have `B > 2^{127}`; a universal `ns` bound is
impossible). The chain proves the **rigid sector** and identifies the boundary: **the prize's
threshold is the Berlekamp–Massey/Padé second-generator activation, `r = s`.** Entropy counting
(Part A) and rigidity (P-D) are the two phases of one table, meeting at the surplus.

## 4. Corrections (two registered predictions failed)

- **Monomials are not low-complexity.** I predicted `r* ≤ 2` for monomial pencils; measured
  `r* = e−k+1` (16 and 8). A monomial is a *spike in the coefficient window*, not a geometric
  mixture; sparse-**support** words are the geometric mixtures. The class `L_s` is the
  low-complexity-*tail* sector (both words codeword-plus-`≤s`-structured-tail), not the torsion
  sector. The torsion/monomial pencils remain in the open two-generator regime.
- **The constant branch is not `B = 0`.** I predicted full innocence; measured `B = 6 = s`. The
  diagnosis became the theorem's sharpest line: when the combined error `e₁+γe₂` *drops a point*
  of the core, the witness needn't cover it, `f₁` alone still needs it — not mutual, bad. Exactly
  the `≤ s` ratio slopes; `B ≤ s` tight.

## 5. Sector map after Round 4, and Round 5

| sector | bound | status |
|---|---|---|
| witness-union `≤ n−k` | `B ≤ t+1` | Theorem X |
| generic complexity `r* ≤ s` | `B ≤ (n+1)s`; constant branch `B ≤ s` tight | **Theorem P-D (new)** |
| all but measure `2^{−138}` | `B ≤ 2^{127}` | Theorem P-B2 |
| unsafe side, every `δ > δ*` | `ε > 2^{−128}` | Theorem P-A |
| **two-generator, high-union, exceptional** | — | **open** |

**Round 5 target, set by the chain that survived:** the two-generator regime is the Euclidean
algorithm's middle — the kernel is spanned by two consecutive convergents of the continued
fraction of the window's generating function against `Z^L`. Bad slopes = `γ` where some
`𝔽`-combination `aΛ₁(γ)+bΛ₂(γ)` splits over `μ_n`. The object to study is the **continued-fraction
dynamics of the pencil**: how the convergent pair `(Λ₁,Λ₂)` moves with `γ`, and how often a moving
2-plane of polynomials can meet the torsion-divisor set — with the season's orbit/Mann machinery
now aimed at a 2-plane instead of a point. Also register: extend P-D's Cramer argument to the
2-generator stratum via the *resultant of the pair*, `Res(aΛ₁+bΛ₂, X^n−1)` as a form in `(a,b,γ)`
— degree bookkeeping may again trade `q^{2n}` for `poly(n)` on sub-strata.

## 6. Fences

Chain verdicts 1 and 3 are method observations. The kernel structure lemma is classical (partial
realization / Berlekamp–Massey); it is used with `D = t ≤ L−r ⟺ r ≤ s`, exactly at the boundary
when `r = s` (equality is included and was exercised by D5's `r ∈ {5,6}`). P-D's Cramer
polynomiality holds on the open generic-rank stratum; stratum jumps are counted, not ignored. The
`prem` degree bound is crude (`≤ ns`) and could be tightened. The class `L_s` is measured to
exclude monomial pencils and extremizers at this instance — P-D covers the *tail* sector, and the
open sector explicitly retains the torsion pencils. Verification is at one small instance
(`q=97, n=32, k=2, t=24, s=6`), testing identities and tightness, not asymptotics. **The safe half
of the prize remains open in the two-generator sector.** HANDOFF untouched per instruction.
