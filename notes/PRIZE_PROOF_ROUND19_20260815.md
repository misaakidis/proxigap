# THE PRIZE, RIGOROUSLY — ROUND 19: the analytic chains, derived end-to-end and executed
**2026-08-15.** Instruction: prove the prize analytically — evaluate directions end-to-end and
execute the ones that prove it.

> **The prize is not proved.** Four analytic chains were derived to completion and executed. Two
> produced new exact identities (S1, S2); one produced a new barrier (S3) that is the sharpest of
> the season; and together with Rounds 15 and 18 they close the ledger on an entire *class* of
> methods:
>
> > **No method that bounds `B` by "main term + error" can prove the safe half**, because the
> > target `2^{127}` lies below the error floor of every natural error term — the moment method's
> > by `2.26×` in the exponent (R18), the Fourier method's by `2^{180681}` (S3 below), the LP's
> > by everything (R15), and the pairwise method's by the Johnson radius (S2).
>
> What survives is exact structural classification, which the structured sector has (Round 18) and
> the generic sector does not.

`HANDOFF.md` untouched per instruction.

---

## 0. The chain, in the group algebra

Work in `A = 𝔽[X]/(X^n−1) ≅ 𝔽^{μ_n}` (semisimple, since `X^n−1` splits with distinct roots). The
code is the degree filtration `𝒞 = 𝔽[X]_{<k} ⊂ A`; a witness is a *support*. Every statement below
is an interaction between the **filtration** and the **support decomposition** — the two structures
the smooth domain carries at once.

> **The factorisation.** `f` agrees with a codeword on `S`, `|S| = k+σ`, **iff**
> > `f = P + π_S·R`,  `deg P < k`, `deg R < t`, `π_S = ∏_{x∈S}(X−x)`,
>
> as polynomials of degree `< n`. So with `u = f₁`, `v = f₂`: for each bad slope `(α_i:β_i)`,
> `α_i u + β_i v = P_i + π_{S_i}R_i`, and **the `B` products `π_{S_i}R_i` lie in a fixed 2-plane of
> `A/𝒞 ≅ 𝔽^L`**, in `B` distinct directions, with the `π_{S_i}` distinct degree-`(k+σ)` divisors
> of `X^n−1`.

## 1. Theorem S1 — the exact triple identity

> **Theorem S1.** Let `(α_i:β_i)`, `i = 1,2,3`, be three bad slopes and let `c ∈ 𝔽³` be the
> (1-dimensional) Lagrange relation `Σ_i c_iα_i = Σ_i c_iβ_i = 0`. Then
>
> > **`Σ_{i=1}^{3} c_i · π_{S_i} · R_i = −Σ_{i=1}^{3} c_i P_i`,  a polynomial of degree `< k`.**
>
> The identity is exact in `𝔽[X]` (both sides have degree `< n`), holds for **every** triple with
> no hypothesis, and its consequences follow by evaluating on `μ_n`:
> 1. `Σc_iP_i` vanishes on `S₁∩S₂∩S₃`; if `|S₁∩S₂∩S₃| ≥ k` the identity is **homogeneous**;
> 2. given homogeneity, `R_i` vanishes on `(S_j∩S_l)∖S_i`, so `|(S_j∩S_l)∖S_i| ≥ t` forces
>    `R_i ≡ 0` — the slope is a codeword, degenerate.

*Proof.* Apply `Σc_i` to `α_iu+β_iv = P_i+π_{S_i}R_i`; the left side is `uΣc_iα_i + vΣc_iβ_i = 0`.
Degrees: `deg(π_{S_i}R_i) ≤ (k+σ)+(t−1) = n−1`. Evaluation at `x ∈ S₁∩S₂∩S₃` kills every `π_{S_i}(x)`. ∎

**Verified exactly** (`q=97, n=16, k=4, σ=3, t=9`): a pair with `B = 4` was reduced to its four
factorisations `e = π_S·R` (each with `deg R = 8 = t−1` exactly); for the triple
`{(63:1),(20:1),(2:1)}` the relation is `c = (32,64,1)` and
`deg(Σ c_iπ_{S_i}R_i) = **3 < k = 4**`, with the remainder equal to `−Σc_iP_i` — **identity holds**.

**Why it does not close the prize.** Consequence (1) needs `|S₁∩S₂∩S₃| ≥ k`. At the prize the
convexity-forced triple intersection is `m³/n² = 67585³/2^40 = 281`, against `k = 65536`: short by
`233×`. **S1 is the Johnson barrier in triple form** — the identity is never homogeneous at this
radius.

## 2. Theorem S2 — the gcd law, and the exact shape of saturation

> **Theorem S2.** `deg gcd(π_{S_i}, π_{S_j}) = |S_i ∩ S_j|` (as `X^n−1` is squarefree), and the
> pair `(i,j)` imposes on the syndrome of `f₂` **exactly `max(0, |S_i∩S_j| − k)` linear
> conditions** — no more, and none at all when the overlap is `≤ k`.

*Proof.* Eliminating `u` between the two factorisations gives
`(β_iα_j−β_jα_i)·v = α_j π_{S_i}R_i − α_i π_{S_j}R_j` modulo `𝒞`, and the right side is divisible
by `G = gcd(π_{S_i},π_{S_j})`. Since `G | X^n−1`, `G` is invertible in `A`, so the content is a
degree condition: `v ≡ G·H` with `deg H ≤ n−1−deg G`, which is a genuine constraint on the top
`deg G − k` syndrome coordinates and vacuous for `deg G ≤ k`. ∎

Combined with convexity (`Σ_{i<j}|S_i∩S_j| ≥ nC(Bm/n,2)`, so the average overlap is `≥ m²/n`):
pairwise information exists iff `m²/n ≥ k ⟺ m ≥ √(kn) ⟺ δ ≤ 1−√ρ`. **The Johnson radius is
exactly the threshold at which the gcd law becomes non-vacuous**, and at the prize it misses by
`kn/m² = 15.3` (rate 1/16).

## 3. The character-sum chain, and Theorem S3 — the discrepancy barrier

The count reduces to an equidistribution question. With `Λ` the locator and
`Ψ(Λ) = (Φ(Λ,u), Φ(Λ,v)) ∈ 𝔽^σ ⊕ 𝔽^σ` the (linear, Hankel-structured) key-equation map,

> `B ≤ #{Λ ∈ Div_t(X^n−1) : rank Ψ(Λ) ≤ 1, Ψ(Λ) ≠ 0}
>    = q^{−2σ} Σ_z \hat{1}_R(z)·S(Ψ^*z)`,  `S(y) := Σ_{|U|=t} χ(Σ_r y_r e_r(U))`,

so the whole analytic content is the **character sums of the elementary symmetric functions of
`t`-subsets of `μ_n`**. The main term `S(0) = C(n,t)` reproduces the entropy floor `qμ` exactly.
The method therefore lives or dies on the discrepancy `max_{y≠0}|S(y)|`. It dies:

> **Theorem S3 (the discrepancy barrier).** At the single explicit frequency `y = e_1`,
> every `U` that is a **union of antipodal pairs** `{x,−x}` has `e_1(U) = 0` and so contributes
> `χ(0) = 1` with no cancellation. Hence
>
> > **`|S(e_1)| ≥ C(n/2, t/2) = √{C(n,t)}·2^{O(1)}`.**
>
> Measured (`lgamma`-exact) at the corrected thresholds: `log₂C(n/2,t/2)` equals `½log₂C(n,t)` to
> within **4 bits** at all four rates. Consequently every equidistribution argument over `Div_t`
> carries an error term of at least
>
> | rate | `log₂C(n,t)` | `log₂C(n/2,t/2)` | target | **excess over target** |
> |---|---|---|---|---|
> | 1/2 | 1048519 | 524255 | 127 | **`2^{524128}`** |
> | 1/4 | 857109 | 428551 | 127 | **`2^{428424}`** |
> | 1/8 | 581356 | 290675 | 127 | **`2^{290548}`** |
> | 1/16 | 361621 | 180809 | 127 | **`2^{180682}`** |

Two readings, and both matter.

- **The square root is the antipodal involution.** `√C(n,t)` is not a heuristic square-root
  cancellation — it is `C(n/2,t/2)`, the count of antipodal-union subsets, i.e. exactly the
  characteristic-zero relation module of the corpus's comb reduction
  (`CORPUS_SYNTHESIS_TOWER_GEOMETRY_20260815.md` §1). **The domain's own symmetry is what destroys
  the equidistribution of its divisor set.**
- **The target is below the noise floor by five orders of magnitude in the exponent.** No sharpening
  of a character-sum estimate can help: the obstruction is a *lower* bound on the discrepancy, not
  a weakness of the estimate.

## 4. The method-class ledger, now closed

| method | bounds `B` by | why it fails | miss |
|---|---|---|---|
| Delsarte LP / MacWilliams (R15) | weight enumerator of `W` | `B` is not a function of `A_w(W)`; the LP optimum is the trivial `q+1` | total |
| moments / union bound over lines (R18) | `(qμ)^β`, `β ≤ 2L/σ` | needs `σb ≤ (σ−1)b − log₂C(n,t)`, i.e. `b + log₂C(n,t) ≤ 0` | `2.26×` in the exponent, at every radius |
| pairwise / Johnson / gcd (S2) | overlap structure | needs `m ≥ √(kn)` | `kn/m² = 15.3` |
| Fourier / equidistribution over `Div_t` (S3) | `C(n,t)·density + discrepancy` | discrepancy `≥ C(n/2,t/2)` | `2^{180682}` |

> **Corollary (the shape of any proof).** Every method above bounds `B` by a *main term plus an
> error*, and at the prize the target sits below every available error floor. **A proof of the safe
> half must therefore be an exact classification — it must produce the bad slopes, not estimate
> them.** The structured sector has exactly such a classification (Round 18: R1 descent, P-P2
> fibre, P-P3 partial); the generic sector has none, and that is now the whole of what is missing.

## 5. Round 20 registration

1. **Classify, do not estimate.** For the generic sector the target is a structure theorem of the
   form: *if `Λ₁,…,Λ_B ∈ Div_t` have `Ψ(Λ_i)` of rank 1 with distinct kernels, then `B ≤ …`* — with
   `Ψ` a Hankel pencil. Every estimate-based route is now excluded, so this is the only shape left.
2. **The `σ = 1` universality is the base case and it is exact** (Round 18 R1′): at surplus 1 every
   agreement set witnesses a direction and `B = #distinct ratios ≤ min(q+1, C(n,k+1))`. A
   classification at `σ = 2` would be the first genuinely new step.
3. **Do not re-attempt**: LP/weight enumerators, moments/union bounds over lines, pairwise or
   Johnson-type counting, and Fourier/equidistribution over the divisor set. Each is closed above
   with its exact miss.

## 6. Fences

S1 and S2 are complete proofs; S1 is verified exactly at one cell (`deg = 3 < k = 4`, remainder
matched) and its degree bookkeeping `deg R = t−1` was checked on all four recovered slopes. S3's
inequality `|S(e_1)| ≥ C(n/2,t/2)` is proved (the antipodal-union subsets contribute `+1` each with
no cancellation); the identification `C(n/2,t/2) ≈ √C(n,t)` is `lgamma`-exact to 4 bits at the four
rates; the *conclusion* that no equidistribution argument can work is a statement about a method
class, given that its error term is at least the discrepancy. The convexity estimates in §1–§2 are
lower bounds on averages, not on individual triples. **The prize is not proved.** `HANDOFF.md`
untouched per instruction.
