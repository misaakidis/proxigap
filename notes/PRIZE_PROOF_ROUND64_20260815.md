# THE PRIZE, RIGOROUSLY — ROUND 64: not Rule 30 — and the gap to it, measured, is the prize
**2026-08-15.** Follow-up to R63. The answer is no, for a reason that is provable in one line, and
the *distance* to Rule 30 turns out to be the sharpest available statement of the difficulty.

> **Rule 30 cannot be our automaton.** The `𝔽_2`-linear elementary CAs are exactly
> **{0, 60, 90, 102, 150, 170, 204, 240}** (brute-forced over all 256). Our indicator functions live
> in the ring `𝔽_2[ℤ/n]` and the fold is a **ring map** (Frobenius), so the automaton describing them
> **must** be additive. **Rule 30 is not.** Rule 60 stands.
>
> **But Rule 30 is exactly what the proof needs and does not have.** Linear complexity of the centre
> column (64 bits, Berlekamp–Massey):
>
> | rule | additive | centre-column linear complexity |
> |---|---|---|
> | **60, 90, 102, 150, 170, 204** (ours and its relatives) | yes | **1** |
> | 110 | no | 1 |
> | 45 | no | 32 |
> | **30** | **no** | **33** — i.e. `≈ n/2`, the signature of a random sequence |
>
> **Every additive rule — including ours — has centre-column linear complexity 1.** A length-one
> LFSR reproduces it. That is R62 §1's zero entropy, measured on the one statistic that matters.
>
> **And the same two prizes are the same shape.** Wolfram's Rule 30 Prize asks to prove that a
> deterministic system's output is aperiodic and equidistributed. The Proximity Prize's safety half
> asks to prove that a deterministic code's list matches its annealed value. **Both are "prove
> pseudorandomness of a deterministic object", and both are open.**

---

## 1. Why not Rule 30 — the one-line reason

Indicator functions of agreement sets are elements of `A = 𝔽_2[ℤ/n]`; the fold is `f(x) ↦ f(x²)`,
the Frobenius, which is a **ring homomorphism** and in particular `𝔽_2`-linear. So whatever CA
describes the dynamics must satisfy `F(a ⊕ b) = F(a) ⊕ F(b)`.

Brute force over all 256 elementary rules (`F(0) = 0` and additivity on 64 random pairs at `n = 8`)
gives exactly eight: **0, 60, 90, 102, 150, 170, 204, 240** — the multiplications by
`0, 1+x, x+x^{−1}, 1+x^{−1}, x^{−1}+1+x, x^{−1}, 1, x`. **Rule 30, Rule 110 and Rule 45 are all
excluded.** Rule 60 is the one that generates the ideal chain (R63 §1), so it is the one.

*(A second test — "which rules map coset indicators to coset indicators" — was run and is reported in
the script, but it is ill-posed as written: it admits 80 rules including the constant ones, and it
marks Rules 60 and 90 as failing, which is correct but uninformative, since Rule 60 deliberately
walks **down** the ideal chain and Rule 90 **doubles**. Nothing in §1 or §3 depends on it.)*

## 2. The gap to Rule 30, measured

Rule 30's whole reputation is that a deterministic, local, three-cell rule produces output no linear
recurrence can compress — it was Mathematica's random number generator for years. Berlekamp–Massey
on the centre column, 64 bits, cyclic lattice of 129 cells from a single seed:

- **Rule 30: 33.** Near the maximum `⌈64/2⌉ = 32`, which is what an i.i.d. sequence gives.
- **Rule 45: 32.** The other well-known chaotic rule.
- **Rule 60, 90, 150, 102, 170, 204: 1.** Every additive rule.

> **Our automaton's output has linear complexity 1. Rule 30's has 33.** The prize's safety half needs
> the domain to scramble; the domain is provably the kind of object that cannot.

This is R62 §1's "nilpotent, zero entropy, 2-adic contraction" restated as a single measured number,
and it is the reason every *"the instance behaves like the ensemble"* step in this programme has
failed.

## 3. And the randomness cannot be imported either — the corpus's 108-bit gate

The obvious repair is: if `ℒ` will not supply pseudorandomness, take it from `𝔽_p` — the interaction
of addition and multiplication, where Weil and Deligne give unconditional square-root cancellation.
**The corpus has already gated that**, and the gate is decisive
(`R11.OPINIONS.EV.REVIVAL`, `[REFUTED]`):

> *"THE GATE: `|μ_n| = 2^20` vs `√|𝔽| = 2^128` — every character-sum technology (Weil, Deligne,
> Kloosterman, Gauss/Jacobi, vertical Sato–Tate) is calibrated at `√p`, and the **TRIVIAL bound beats
> Weil by 108 bits** on our object."*

and, one line further, the cleanest statement of the hardness anywhere in the programme:

> *"THE DOUBLE-VACUITY WINDOW: character sums need `|μ_n| ≳ √p` (short **108 bits**); height /
> char-0 transfer needs `log p ≳ 21·φ(n) ≈ 1.1×10⁷` (we have 256; short by a factor **43 000** in the
> exponent) — **the instance sits exactly between, too big for ℂ-combinatorics to descend, too small
> for algebraic geometry to ascend.**"*

**So there is no Rule 30 anywhere in reach.** Three independent sources of pseudorandomness, three
closures:

| source | what it would give | why it fails |
|---|---|---|
| the **domain** `μ_{2^m}` | mixing under the fold | additive, nilpotent, linear complexity **1** (§2, R62 §1) |
| the **field** `𝔽_p`, via character sums | square-root cancellation | calibrated at `√p = 2^128`; our object is `2^20` — **108 bits short** |
| **characteristic zero** / heights | archimedean rigidity | needs `log p ≳ 21φ(n)`; we have 256 — **43 000× short** |

## 4. What that leaves

The corpus's own conclusion from the same claim is the one direction that does **not** need
pseudorandomness, and it has room:

> *"THE REVIVAL — **STOP BEING SHARP**: compare max to **ANNEALED-MAX**, not to the mean; the
> `k`-tuple union bound zeroes at `k* ≈ 15 210`, so annealed `Λ_max ≈ 2^{13.9}` against a budget of
> `2^{128}` — **114 bits of slack**."*

That reframes the target: not *"prove the instance is pseudorandom"* (blocked three ways above) but
*"prove `Σ_z C(N(z), k) = 0` at `k = 2^{128}` by any argument allowed to lose `2^{114}`."* A proof
with 114 bits of slack does not need the domain to scramble at all — which is precisely why it
survives §2 and §3.

Set beside R61 §7's other live route — *the fold-invariant agreement sets are exactly the coset
unions*, char 0 proved (R-C), mod `p` open on `w+3 ≤ s ≤ d₀−1` — the board is:

1. **The slack route.** Annealed-max versus budget: 114 bits of headroom, no pseudorandomness
   required.
2. **The arithmetic route.** Close R-C mod `p` on its residue; finite, and R48 reduced `s = w+2` to
   trinomials.
3. **Do not attempt** to source randomness from `ℒ` (§2), from character sums (§3, 108 bits), or
   from heights (§3, 43 000×).

## 5. Fences

§1's additivity classification is brute-forced over all 256 rules with 64 random pairs at `n = 8`;
the eight survivors are the classical additive ECAs and the list matches general knowledge. The
"must be additive" argument is sound but scoped: it says no *nonlinear* CA describes the **ring**
dynamics — it does not exclude a nonlinear CA describing some other, coarser, statistic of the
problem. §1's parenthetical records an ill-posed test rather than deleting it. §2's linear
complexities are exact Berlekamp–Massey over `𝔽_2` on 64 bits from one seed at `n = 129`; they are a
single statistic on a single orbit, not a proof of anything about Rule 30, whose properties remain
**open** — that is the point of Wolfram's prize. §3 quotes `R11.OPINIONS.EV.REVIVAL`, which the
corpus itself carries as `[REFUTED]` (the claim's *seeds* were refuted; the **gate** is the durable
part), and I have not re-derived the 108-bit or 43 000× figures. §4's 114-bit slack is quoted from
the same claim and inherits its status. **The prize is not proved.**
