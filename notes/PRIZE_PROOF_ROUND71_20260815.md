# THE PRIZE — ROUND 71: THEOREM R-I — what happens at the intersection, in information theory
**2026-08-15.** The question: *what is happening at the intersection of the three hypotheses — prove
it in information theory.* The answer is a separation theorem, and it is provable.

> **THEOREM R-I.** At the intersection, **the quantity you can compute and the quantity you need are
> provably unrelated.**
>
> **(a) The cliff, exactly.** For `C` the RS encoding of a uniform message and any `T ⊆ ℒ`, the
> information about a single message symbol is a **step function**:
> `I(m_0 ; C|_T) = 0` for every `|T| ≤ k−1`, and `= log q` at `|T| = k`. *Verified exactly, to machine
> precision, at three cells.* **Nothing accumulates.**
>
> **(b) Information theory settles the attack half, exactly.** `E_f|Λ(δ,f)| = q^{n(ρ−1+H_q(δ))}` is a
> relative-entropy identity whose zero-crossing **is** the Elias radius — and R59 showed that is
> Maxwell's counting rule priced in field units. The **upper** bound on `δ*` is an entropy
> computation, and it is tight: `0.496079 / 0.746799 / 0.872845 / 0.936157`.
>
> **(c) And it provably cannot settle the safety half.** `max_f |Λ|` is an `L^∞` / **min-entropy**
> quantity; every Shannon functional is an average. **LEMMA: knowing `H` says nothing about `H_∞`.**
> One atom of mass `1/2` plus `2^M` uniform atoms gives `H = M/2 + 1` and `H_∞ = 1` — the gap grows
> without bound at fixed `H_∞`. **So no inequality among Shannon entropies can bound the prize's
> quantity.**
>
> **(d) The residue, priced.** Safety `⟺ H_∞ ≥ log₂(total) − 127`. The corpus's annealed-max already
> gives `2^{13.9}` against a budget of `2^{128}` — **114 bits of slack**. The entropy gap need not be
> closed exactly, only to within `2^{114}`.

---

## 1. What is happening at the intersection

Each of R70's three hypotheses removes one of the three ways a distribution's average can control its
maximum. That is the whole content, and it is why they had to be combined.

| hypothesis | what it removes | the information-theoretic form |
|---|---|---|
| **RS / MDS** | **incremental accumulation** | §a: information about a secret is a step function — no partial observation carries anything, so no method that builds up from sub-`k` statistics can converge |
| **smooth domain** | **exchangeability** | there is no randomness in `ℒ` to average over (R62: nilpotent fold, zero entropy; R64: linear complexity 1), so no concentration inequality applies to the instance |
| **budget `= √\|𝔽\|`** | **exponent-level visibility** | the target sits at the birthday scale, where every leading-order (i.e. exponent-level) estimate is exactly saturated (R69 §3) |

**With all three, the only surviving handle on `max_f |Λ|` is its mean — and §c proves the mean
carries no information about the max.** That is the intersection, stated exactly.

## 2. §a — the cliff, verified

For `C` the encoding of a uniform `m ∈ 𝔽^k` and `T ⊆ ℒ` with `|T| = t`, the conditional law of `m`
given `C|_T` is uniform on an affine subspace of dimension `k−t`. Hence any single message symbol is
uniform for `t < k` and determined at `t = k`:

| `(p,n,k)` | `\|T\|` | `H(m_0 \| C\|_T)/log q` | `I(m_0 ; C\|_T)/log q` |
|---|---|---|---|
| (7,6,3) | 0, 1, 2 | `1.000000000000` | **`0`** |
| (7,6,3) | 3 | `0.000000000000` | **`1`** |
| (5,4,3) | 0, 1, 2 | `1.000000000000` | **`0`** |
| (5,4,3) | 3 | `0.000000000000` | **`1`** |

Exact at every cell. **This is Shamir, and it is the information-theoretic form of MDS.**

## 3. §c — the separation lemma, proved

> **Lemma.** For every `M` there is a distribution with Shannon entropy `H ≥ M/2` and min-entropy
> `H_∞ = 1` bit.
>
> *Proof.* One atom of mass `1/2`; the remaining mass `1/2` uniform on `2^M` atoms. Then
> `H = ½·1 + ½·(M+1) = M/2 + 1` and `H_∞ = −log₂(1/2) = 1`. ∎

| `M` | `H` (bits) | `H_∞` | gap |
|---|---|---|---|
| 64 | 33 | 1 | 32 |
| 256 | 129 | 1 | 128 |
| 1024 | 513 | 1 | 512 |

**Consequence.** Every Shannon-type inequality — chain rules, subadditivity, data processing,
Han's inequality, entropy power — is a relation among *averages* of `−log p`. The prize's quantity,
`max_f |Λ(δ,f)|`, is `total · 2^{−H_∞}`. The lemma says `H` does not constrain `H_∞` beyond
`H_∞ ≤ H`. **Hence no Shannon-inequality argument can prove the safety half.**

This is the precise form of the corpus's `GAP.SA.TO.C1` — *"`Exc` is an `ℓ²` functional and
`Λ_max` is `ℓ^∞`"* — and of `MILE.NO.COUNTING`. Three statements, one theorem.

## 4. What this leaves open, and it is not nothing

The lemma forbids bounding `H_∞` **from `H` alone**. It does not forbid bounding `H_∞` from a
*structural* fact about this particular distribution — and §d says how much structure is needed:

> **`H_∞ ≥ log₂(total) − 127`, against an annealed-max that already delivers `2^{13.9}`: a `114`-bit
> allowance.**

So the surviving target is not "prove concentration" (forbidden) but **"exhibit any structural
feature of the syndrome distribution that rules out an atom of relative mass `2^{−(log₂total−127)}`,
with `2^{114}` to spare."** That is a much weaker demand than concentration, it does not need the
domain to be pseudorandom, and it is why R67 §4 ranked it first.

The other surviving route is orthogonal to all of this: **the arithmetic route through the rounding
gap** (R66), which does not ask about a distribution at all — it asks which equal-weight quadrature
rules exist at `w+2 ≤ s ≤ d₀−1`. Information theory is silent there, which is exactly why it is not
blocked by §c.

## 5. Fences

§a is exact and verified by full enumeration at `(p,n,k) = (5,4,2), (7,6,3), (5,4,3)`; the general
statement is the standard MDS/Shamir fact and is proved in one line above. §b's identity is the first
moment (LANDING Cor 3.8) and its identification with the Elias radius is R59's, re-verified; it is an
**upper** bound on `δ*` and says nothing about the safety half. **§c's lemma is proved and tight**,
but its consequence is scoped: it forbids arguments that use *only* Shannon functionals of the
distribution: it does **not** forbid arguments that use the algebraic structure of the code, of the
domain, or of `𝔽` — and it must not be quoted as "information theory cannot prove the prize", only as
"no Shannon inequality can". §1's table assigns one removal to each hypothesis; that assignment is a
reading of results proved elsewhere in this programme, not itself a theorem. §4's `13.9` and `114`
are quoted from `R11.OPINIONS.EV.REVIVAL` (carried `[REFUTED]`; its seeds were refuted, the arithmetic
is the durable part) and were not re-derived here. **The prize is not proved.**
