# THE_BOOLEAN_CHART
### The safety record in ANF: no QFT in characteristic two, the Möbius transform *is* the depth chart, the ultrametric energy, the fold identity in three lines — and one measured law that empties half of the pincer's induction

**2026-09-01, O lane, round O001.** `SAFETY.md` is the normative statement,
`SAFETY_CHAIN.md` the operative chain, `SAFETY_2ADIC.md` the mechanism ledger,
`THE_FOLD.md` the fold's own laws. **This document opens the O lane: the same
objects read as Boolean functions** — sets, indicator vectors, ANF, the up-set
transform — with no ring theory, no Galois theory, no valuations named as such.
It exists because S155 closed the archimedean chart (*"darkness is a congruence
and a congruence has no archimedean size"*) and the question *"then which chart
does the residual live in, and what is the transform there?"* had no owning
document.

Statuses: `[T]` derived **and** machine-verified here · `[M]` measured only ·
`[X]` refuted · `[open]`. Harness: `experiments/o001_boolean_chart.py` — every
numbered claim below is one assertion in it. Reading rule: a later statement
wins. **The footer rule stands.**

**Depends-on:** `SAFETY.md` §1½ (the elementary form, R694); `SAFETY_CHAIN.md`
§0 (the statement) and §4 (the mass theorem); `SAFETY_2ADIC.md` §2½ (the address
ultrametric, S111) and S113 (the rung equations = up-set parities);
`notes/PRIZE_PROOF_S152` (the parity pincer); `THE_PROOF.md` §3 (the chart, the
strong antichain).

---

## 1. Two group structures on the same points, and where they agree `[T]`

The domain is `2^{κ+1}` points carrying **two** group laws: cyclic `ℤ/2^{κ+1}`
(addition with carries — the one the triple-sum uses) and Boolean `𝔽₂^{κ+1}`
(XOR — the one ANF uses). The whole two-digit theory is the gap between them.

> ### `\{a : x{+}a = x ⊕ a \text{ for all } x\} = \{0, h\}`, `h = 2^κ`.
> **The half-turn is the unique nontrivial element on which the two structures
> agree** — adding `h` flips the top bit and the carry falls off the end.
> *(Verified `κ = 1…6`.)*

Everything sign-shaped is therefore Boolean and everything sum-shaped is cyclic:
a pair-free `T ⊆ ℤ/2h` is exactly a **partial function**

> `T ⟷ (S, σ)`, `S ⊆ 𝔽₂^κ` the **shadow**, `σ : S → 𝔽₂` the **sign word**,
> `a = s + h·σ(s)` — and pair-freeness is `σ` being single-valued.

Equivalently, in one Boolean line: **`T` is pair-free ⟺ its top-bit derivative
`D_h 1_T = 1_T + 1_{T+h}` is the cylinder `1_{π^{-1}(S)}`.** The corpus's
"shadow + sign word" and "the sign is the top address bit" (`SAFETY.md` §1½) are
this, and the reason `SAFETY.md` §1's split into *phase* (support only) and
*kill* (signs) is forced: **phase is Boolean-invariant, the kill is not.**

## 2. There is no QFT here — the Möbius transform is the chart `[T]`

The archimedean move of S155 wanted a Fourier transform. In characteristic two
there is none: the Hadamard/QFT butterfly

> `H = \begin{pmatrix}1&1\\1&−1\end{pmatrix} \equiv \begin{pmatrix}1&1\\1&1\end{pmatrix} \pmod 2` — **rank 1, singular.**

Maschke fails at `p = 2` and the character basis collapses. Exactly one
butterfly survives the reduction, the unitriangular one:

> `M = \begin{pmatrix}1&0\\1&1\end{pmatrix}`, `M^{⊗κ}` = the **Möbius / ANF
> transform**. *`ANF is the QFT of characteristic two.`*

And it is not an analogy — it is the campaign's own filtration, exactly:

> ### **THE DEPTH THEOREM `[T]`.** In `R = 𝔽₂[Y]/(Y^N−1) = 𝔽₂[Z]/(Z^N)` (`Z = 1+Y`, `N = 2^v`), for any `f`,
> ### `[Z^j]\,f = Σ_i f_i\binom{i}{j} = \bigoplus_{i ⊇ j} f_i` (Lucas), so **`v(f) = \min\{j : \text{the up-set parity of } j \text{ is odd}\}`.**
> **Depth is the index of the lowest surviving Möbius coefficient.** *(Verified
> against the binomial expansion, `N = 8,16,32`.)*

So the corpus's ruler, its Pascal/Lucas machinery, S113's "rung equations = up-set
parities", and `THE_PROOF.md` §3's "every readout is the unitriangular binomial
transform" are **one transform**, and it is the Boolean one. Two immediate
readings:

- **The address ultrametric `[T]`** (S111, re-derived here in one line):
  `1 + y^d = (1+y^{odd})^{2^{v_2(d)}}` with the odd factor a unit, so
  **`v(1+y^d) = 2^{v₂(d)}`** — the depth of a pair *is* the 2-adic proximity of
  its addresses. *(Verified `κ = 2…6`, every `d`.)*
- **Phase, transformed.** `phase ⟺ v(ē₃(T)) ≥ h ⟺` **for every `j < h`, the
  number of triples of `T` whose sum (mod `2h`) contains `j` bitwise is even.**
  No ring, no valuation — a statement about `2^κ` parities of triple counts.

## 3. The ultrametric energy — the correct analogue of S155's `‖D‖²` `[T]`

S155's archimedean invariant was `Σ_σ|σ(e₃)|² = h‖D‖²`, a sum over *pairs of
positions*, and it was blind. Its 2-adic counterpart is a sum over *pairs of
points*, and it is the depth of the strong antichain's own determinant:

> ### `Δ(S) := Σ_{i<j} 2^{v₂(a_i−a_j)} = v\big(∏_{i<j}(y^{a_i}+y^{a_j})\big)` — the **ultrametric energy**, with the closed form
> ### `Δ(S) = \binom{m}{2} + Σ_{t≥1} 2^{t−1}\!\!\sum_{c ∈ ℤ/2^t}\!\binom{n_c^{(t)}}{2}`, `n_c^{(t)} = \#\{a ∈ S : a ≡ c\ (2^t)\}`.
> *(Both equalities verified, 900 sets, `κ = 3,4,5`; the determinant reading
> holds until `Δ` reaches the wall.)*

This is `THE_PROOF.md` §3's `\mathrm{Res} = ±∏(u_i+u_j)` read in the shadow ring:
**the strong antichain is the statement that this energy is finite, and `Δ` is
how much of the digit budget the configuration's own clustering has already
spent.** It is the exact object S097's pincer calls "2-adic CLUSTERING", now
with a closed form. *(Measured spectrum on the phase census: §5.)*

## 4. The fold, in three Boolean lines `[T]`

Write each point as `X_a = (1+z)^a = ∏_{b : a_b = 1}(1 + z^{2^b})` — **a point is
the product of its set bits** (Lucas/Frobenius). The bottom bit factors out:
`X_a` is a function of `w = z²` alone when `a` is even, and `(1+z)` times such a
function when `a` is odd. Split `T` by its bottom bit, halve the addresses
(`P`: evens `a ↦ a/2`; `Q`: odds `a ↦ (a−1)/2`), sort the triples by how many
odd points they use, and use `(1+z)² = 1+w`:

> ### **THE BOOLEAN FOLD IDENTITY.** `e₃(X) = A(z²) + (1+z)·B(z²)` with
> ### `A = e₃(P) + (1+w)\,e₂(Q)\,e₁(P)`, `B = e₁(Q)\,e₂(P) + (1+w)\,e₃(Q)`.
> *(Verified exactly, `κ = 2,3,4`, 1200 configurations, zero failures.)*

and therefore, reading even and odd parts of `z` separately,

> ### **THE LEVEL-BELOW CRITERION.** `phase` at conductor `2h` ⟺ `A ≡ B ≡ 0 \bmod w^{h/2}` — **two record conditions one octave down.**
> *(Verified, 6000 configurations at `κ = 3,4`, zero failures.)*

`P` and `Q` are themselves pair-free in `ℤ/h` (two points of `T` differing by `h`
have the same parity and halve to points differing by `h/2`), so the criterion is
literally *the same problem, one level below* — and it is `S152`'s parity pincer
`(D-even)/(D-odd)` with the mod-4 layer stripped: **the pincer's phase level,
derived from ANF alone, with no ring decomposition and no lift bits.**

## 5. The census in ANF coordinates `[T]`

Exhaustive over every `S ⊆ ℤ/h` (phase is sign-blind — verified, 600 shadows
unanimous across 12 sign words each):

| `h` | phase shadows | masses | `\deg\mathrm{ANF}(1_S)` | `Δ(S)` spectrum |
|---|---|---|---|---|
| 8 | **4** | 6 | **2** `= κ−1` | `28`×4 |
| 16 | **40** | 6, 10, 14 | **3** `= κ−1` | `56`×8, `116`×16, `120`×8, `200`×8 |

The `h = 16` count reproduces the corpus's own exhaustive census (*"40 members,
four families"*, S120) from a completely independent computation, and the masses
are the mass theorem verbatim (`≡ 2 \bmod 4`, minimum 6).

**The ANF degree is pinned at `κ−1`, at both conductors.** Its two halves are
readable directly off the top ANF layer:

- `a_{(1…1)} = |S| \bmod 2` — so `\deg ≤ κ−1` **is** the mass theorem's parity half;
- `a_{\hat b} = |S ∩ \{x_b = 0\}| \bmod 2 =: p_b` for the weight-`(κ−1)` monomial
  omitting variable `b` — so `\deg = κ−1` ⟺ **some bit-slice of `S` is odd.**

## 6. THE TOP-LAYER LAW `[M]` — and the even split

The slice-parity vectors `(p_0,…,p_{κ−1})` are not arbitrary. Measured:

| `h` | scope | parity vectors observed |
|---|---|---|
| 8 | exhaustive | `(0,0,1)` ×4 |
| 16 | exhaustive | `(0,0,0,1)` ×24, `(0,0,1,0)` ×8, `(0,0,1,1)` ×8 |
| 32 | 400 sampled | `(0,0,0,0,1)` ×399, `(0,0,0,1,0)` ×1 |

> ### **THE TOP-LAYER LAW `[M]`.** Every phase member has `p_b = 0` for all `b ≤ κ−3`: the top ANF layer is supported on the two monomials omitting the **top two** variables, and `\deg\mathrm{ANF}(1_S) = κ−1` exactly.

Its bottom-bit instance is the one with a consequence:

> ### **THE EVEN-SPLIT LAW `[M]`.** `p_0 = 0` on every phase member — `n₀ = |S ∩ \text{evens}|` is **even**, hence (mass even) `n₁` is **even too**: *both parity halves of a phase member have even size.*

**Falsifier run, not deferred** *(the promote-without-probe pattern has cost this
campaign three retractions; this is the probe)*. Targeted search over exactly
what the law forbids — shadows with `n₀` **odd**, `m ≥ 6`, `m ≡ 2 \bmod 4` — with
the unrestricted control rate priced beside it:

| conductor | targeted shadows | phase found | expected if the law were false |
|---|---|---|---|
| 8, 16 | **exhaustive** (8,128 at `h=16`) | **0** | — *(coverage, not evidence)* |
| 32 | 1,428,051 | **0** | `≈ 6{,}219` (control `871/200{,}000 = 0.436\%`) |
| 64 | 880,235 | **0** | `≈ 977` (control `222/200{,}000 = 0.111\%`) |

**Calibration against our own track record.** The mirror law died at `h = 32`
(S120) and the half-turn law at `h = 16` (S150) — each at the first conductor
past its evidence base. This law is exhaustive through `h = 16` and has a clean
`h = 64` run behind it: a materially better position than either had when it was
promoted, and **still `[M]`**. §6's last paragraph says exactly where the proof
is missing.

**What it would buy, and what it costs.** `S152` runs (MK) as an induction on the
minority count `n₁` and banks `n₁ = 1` as dead. If the even-split law holds then
**`n₁` is never odd**: the entire odd half of that induction is empty, the
`n₁ = 1` kill is *true but vacuous*, and the first live stratum is `n₁ = 2` —
which is already `SYNTHESIS_THE_TWO_CHARTS` §5's open item 1. So the law does not
move the frontier; it **halves the quantifier and re-prices one banked kill.**
Stated plainly because a vacuous kill in a ledger is worse than no kill.

**Where the proof is not.** The level-below criterion's depth-0 conditions are,
with `n₀, n₁` the half-sizes,

> `A(0) = \binom{n₀}{3} + n₀\binom{n₁}{2} ≡ 0` and `B(0) = \binom{n₁}{3} + n₁\binom{n₀}{2} ≡ 0 \pmod 2`,

and by Lucas (`\binom{x}{3}` odd ⟺ `x ≡ 3`, `\binom{x}{2}` odd ⟺ `x ≡ 2,3` mod 4)
**all four residue classes `(n₀,n₁) ≡ (0,2),(2,0),(1,1),(3,3) \bmod 4` pass** —
so rung 0 does not force the law, and any proof must come from deeper `w`-digits
of `A` and `B`. That is the named next target of this lane.

## 7. Fences

- §§1–5 are `[T]`: derived here and asserted in `experiments/o001_boolean_chart.py`;
  the census rows are exhaustive at `h = 8, 16` and the fold identity is exact,
  not sampled. None is in Lean.
- §6 is `[M]` and **nothing downstream may assume it.** It is a law about the
  *phase* level only; it says nothing about the kill digit, and the even-split
  law's consequence for `S152` is conditional on it.
- The `h = 32` census row is **sampled, not exhaustive** (`\binom{32}{10}` is
  64.5M); its parity histogram is evidence, not coverage.
- `Δ(S)` is a phase-level invariant. It has **no** proved relation to darkness,
  and the S155 lesson applies verbatim: an energy resolves a weight, not a digit.
  Do not build a kill on it without a falsifier first.
- Nothing here moves `δ^*`, and nothing here is a safety theorem.

**Safety(3) is not proved; the prize is not proved.** What this lane adds is a
chart: the transform is Möbius, the ruler is the up-set parity, the energy is
`Δ`, the descent is one identity, and the phase census is small, exhaustive, and
now readable as Boolean functions of degree exactly `κ−1`.
