# THE PRIZE — ROUND 76: re-read of LANDING — the MCA half is alphabet-invariant, so no entropy criterion can be its mechanism
**2026-08-15.** Re-read LANDING with R75's discipline (ground everything in its own definitions; run
the Elias test before composing anything). One statement in it turns out to close a whole family of
information-theoretic approaches, and it is Theorem 4.7.

> **THEOREM R-A (the alphabet no-go).** LANDING Thm 4.7 ([Jo26]): for any `𝔽`-additive `𝒞` and every
> `t`, **`ε_mca(𝒞^{≡t}, δ) = ε_mca(𝒞, δ)` — exactly.** And `𝒞^{≡t}` has the **same** length `n`, the
> **same** rate `ρ`, and the **same** `δ_min`; only the alphabet changes, `q → q^t`. But every
> information-theoretic radius is alphabet-sensitive and **rises to capacity**:
>
> | `t` | `log₂\|Σ\|` | Elias at `ρ=1/2` | `ρ=1/4` | `ρ=1/8` | `ρ=1/16` |
> |---|---|---|---|---|---|
> | 1 | 256 | 0.496093922 | 0.746811355 | 0.872853278 | 0.936162129 |
> | 16 | 4096 | 0.499755859 | 0.749801857 | 0.874867203 | 0.937417575 |
> | 4096 | 1 048 576 | 0.499999046 | 0.749999226 | 0.874999482 | 0.937499678 |
> | **∞** | — | **0.500000000** | **0.750000000** | **0.875000000** | **0.937500000** ← capacity |
>
> **The threshold does not move; the entropy does.** Hence **no volume/entropy quantity can be the
> mechanism of an MCA bound**, and any proof of an entropy-form MCA statement must rest on structure
> that *fails* under interleaving.
>
> **And LANDING's own §4 confirms it.** Every radius attached to an MCA theorem there — unique
> decoding `(1−ρ)/2`, Johnson `1−√ρ`, "1.5 Johnson" `1−ρ^{1/3}`, capacity `1−ρ` — is **`q`-free**.
> The one `q`-dependent radius, **Elias**, appears only on the **list** side, which is exactly the
> quantity that *is* alphabet-sensitive (Def 2.9: `|Λ(𝒞,δ)| ≤ |Λ(𝒞^{≡t},δ)| ≤ |Λ(𝒞,δ)|^t`).

---

## 1. R-A, and how it composes with R71

R71 proved: **no Shannon inequality** can bound `max_f |Λ|`, because Shannon functionals are averages
and the target is a min-entropy. R-A proves something different and complementary:

> **Even a perfect entropy bound could not be the answer for the MCA half, because the answer does
> not move when the entropy does.**

Together they say: information theory is not merely *insufficient* here — for the MCA half it is
**structurally the wrong currency.** The two halves of the prize are not symmetric in this respect:

| | alphabet-sensitive? | information theory's role |
|---|---|---|
| **the list half** `\|Λ(𝒞,δ)\|` | **yes** — `≤ \|Λ(𝒞,δ)\|^t` under interleaving | **delivers the attack side exactly** (R71 §b: the first moment's zero-crossing *is* the Elias radius) |
| **the MCA half** `ε_mca(𝒞,δ)` | **no** — invariant by Thm 4.7 | **cannot be the mechanism** (R-A) |

That asymmetry, stated in LANDING's own Def 2.9 and Thm 4.7, is also the precise reason the two
grand challenges do not collapse under interleaving.

## 2. The elementary lemma the definition gives for free

Straight from LANDING's Def 4.3. Fix `S` with `|S| > k` and write `ā, b̄` for the images of `f₁|_S`,
`f₂|_S` in `W_S := 𝔽^S / 𝒞|_S`. Then `γ` is `S`-bad iff `ā + γ b̄ = 0` **and** `(ā,b̄) ≠ (0,0)`.

> **Lemma.** For each fixed `S` with `|S| > k`: either `S` is a **joint** agreement set (`ā = b̄ = 0`),
> in which case **no** `γ` is `S`-bad; or **at most one** `γ` is `S`-bad.

Verified: over 15 cells at `(p,n,k)` with `|S| = k+1, k+2, k+3`, the maximum number of *bad* `γ` per
`S` is **1** everywhere. (Before excluding joint sets the count is `p`, which is exactly the
`ā = b̄ = 0` case — the good one.)

**So the bad set `B` injects into "witnessing sets `S`", one `γ` each.** That is a genuine constraint,
and it is elementary; what it does not do is bound `|B|`, since a single `γ` may be witnessed by many
`S`.

## 3. Where the factor of two lives: a de Bruijn–Erdős dichotomy

For `γ ≠ γ'` in `B` with decoded codewords `u_γ, u_{γ'}`, on `S_γ ∩ S_{γ'}` (size `≥ (1−2δ)n`):

> `v(γ,γ') := (u_γ − u_{γ'})/(γ−γ') ∈ Λ(𝒞, 2δ, f₂)`.

"Same `v`" is an equivalence on pairs whose classes are cliques meeting pairwise in `≤ 1` point — a
**linear space** on `B`. By de Bruijn–Erdős, either all of `B` is one class, or the number of classes
is `≥ |B|`. Hence:

> **Either `γ ↦ u_γ` is affine on all of `B`** — and then `f₁, f₂` have a common agreement set, i.e.
> correlated agreement holds, at proximity `2δ` — **or `|B| ≤ |Λ(𝒞, 2δ, f₂)|`.**

Exact and elementary. **And vacuous in the interesting range**, because `2δ` exceeds capacity as soon
as `δ > (1−ρ)/2`. So the dichotomy *is* the factor-two loss, identified as a de Bruijn–Erdős
alternative — the same factor R59 §6 found in [GCXK25]'s `δ ↦ 1−√(1−δ)`, which maps capacity exactly
onto Johnson.

## 4. Directions, rethought

**Closed by this round.**
- **Any MCA argument whose mechanism is entropy, volume, or alphabet size.** R-A. This retires the
  hope that [CS25]'s entropy-form Conjecture 3 could be proved *by* an entropy argument — its content
  must come from RS-specific structure that interleaving destroys.

**Confirmed as correctly placed.**
- **Information theory on the list half.** It already delivers the attack side exactly, and LANDING's
  own table shows Elias is the only `q`-dependent radius and sits on that side.

**Still live, and now with a filter.**
- Any candidate MCA argument must be **`q`-free in its mechanism** — a cheap test, and one that every
  published MCA radius passes (`(1−ρ)/2`, `1−√ρ`, `1−ρ^{1/3}`, `1−ρ`).
- **Line decoding** (LANDING Thm 4.22, named by [ABF26] as a concrete route) is `q`-free in exactly
  this sense: it asks whether `γ ↦ U(γ)` is affine, which is §3's dichotomy. It survives R-A.
- **Removing the factor two** in §3 is the same problem as removing [GCXK25]'s square-root loss.

**Procedure, from R75.** Before composing any ledger: compute its radius and compare with the Elias
radius. Above Elias ⟹ attack side ⟹ its numbers are not safety bounds.

## 5. Fences

R-A rests on LANDING's statement of Thm 4.7 ([Jo26], ePrint 2026/891), **quoted, not read at
source**; if the theorem carries hypotheses LANDING omits, R-A weakens accordingly. The Elias values
use `H_q(δ) = δ + H₂(δ)/log₂q`, exact up to `δ·log_q(1−1/q) ~ −δ/(q ln q)`, which is below `2^{−250}`
here. **R-A is a statement about the *mechanism* of a bound, not about the value of `δ*`**: it does
not say `δ* ≠` Elias, only that an argument whose only input is entropy cannot establish it. §2's
lemma is elementary and verified at 15 cells, all `n = 8`. §3's dichotomy is elementary; de
Bruijn–Erdős is quoted from general knowledge; the conclusion is **vacuous** at every `δ` of interest
and is offered as an identification of the factor two, not as a bound. §4's claim that every
published MCA radius is `q`-free is read off LANDING §4's table and §6.1's theorem statements.
**The prize is not proved.**
