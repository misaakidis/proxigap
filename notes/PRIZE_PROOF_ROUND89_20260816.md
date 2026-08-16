# THE PRIZE — ROUND 89: P-M1's route (ii) opened — the exact duality identity
**2026-08-16.** R88 closed the moment method in both its weighted and unweighted forms. P-M1
named exactly one surviving route: *"avoid counting over lines altogether and bound the coset
weight distribution directly by MacWilliams/Krawtchouk duality against the exactly known weight
distribution of the MDS dual."* This round derives that identity and verifies it exactly.
Script `experiments/prize_round89_duality_20260816.py`.

> **THEOREM 89.1 (the line duality identity).** For linear `𝒞 ⊆ 𝔽_q^n` of dimension `k`, any
> `f₁,f₂`, and `A_w(x) := #{c ∈ 𝒞 : wt(x−c) = w}`:
>
> > **`Σ_{γ∈𝔽} A_w(f₁+γf₂) = q^{1−(n−k)} · Σ_{u ∈ D} K_w(wt(u))·χ(⟨u,f₁⟩)`,
> > `D := 𝒞^⊥ ∩ f₂^⊥`, `|D| = |𝒞^⊥|/q`.**
>
> Summing `w ≤ t` replaces the Krawtchouk polynomial by the **Fourier transform of the Hamming
> ball**, `B̂(j) := Σ_{w≤t}K_w(j)`, giving
>
> > **`#bad γ ≤ q^{1−(n−k)} · Σ_{u∈D} B̂(wt(u))·χ(⟨u,f₁⟩)`**
>
> whose `u = 0` term is **exactly** the annealed/GV count `Vol(t)·q^{1−(n−k)}`.
>
> **Verified exactly** (integer arithmetic in `ℤ[ζ_p]`, no floats): the per-coset MacWilliams
> identity on **9/9** weights, and the line identity on **6/6** trials, at `p=17, n=8, k=4`.
>
> **And the restatement it gives is sharp:** the safety side is
> **`Σ_{u∈D} B̂(wt(u))χ(⟨u,f₁⟩) ≤ ε*·q^{n−k}`**, and at the certified attack radius the
> **non-principal terms must exceed the principal one by `2^{1040541}`.** The prize's safety half
> is now literally a statement that a character sum does not constructively interfere.

---

## 1. The dual, corrected

> **On a smooth domain the dual of `RS[μ_n,k]` is NOT `RS[μ_n,n−k]`.** The GRS multiplier is
> `v_x = 1/∏_{y≠x}(x−y) = 1/(n x^{n−1}) ∝ x`, so
>
> > **`𝒞^⊥ = {(x·g(x))_{x∈μ_n} : deg g < n−k}` — the polynomials of degrees `1 … n−k`.**
>
> Check: `⟨x^a, x^{b+1}⟩ = Σ_{x∈μ_n} x^{a+b+1} = 0` because `1 ≤ a+b+1 ≤ n−1`. With degree `0`
> included the `a=b=0` term gives `Σ_x 1 = n ≠ 0`, and orthogonality fails.

**I got this wrong first.** My initial run used `RS[μ_n,n−k]` as the dual, and the identity failed
on every weight with `A_w > 0` (4 of 9). Worse, the sanity check I had written — sampling
codewords from each and testing orthogonality — **passed vacuously**: `itertools.product` varies
the last coordinate fastest, so the first 200 codewords all had zero constant term, which is
exactly the term that breaks orthogonality. Replaced by random sampling: **0 violations in 40 000
pairs** with the corrected dual, and the identity then holds 9/9.

Recorded because a green check on a vacuous test is worse than no test.

## 2. Why this is not the LP that already died

`EXPT_the_two_sided_lp_collapses` measured the Delsarte/Krawtchouk **LP** overshooting by
`0.9669·n` bits at the prize (`2^{1013968.7}` against `2^{123.17}`), and R59's R-T proved the
metric SDP returns Johnson. Both relax. Theorem 89.1 does not:

| | uses the exact MDS dual weight distribution | uses the character phases | value |
|---|---|---|---|
| Delsarte LP | no (only `A_j ≥ 0`) | no | overshoots by `0.9669n` bits |
| metric SDP (R-T) | no | no | returns Johnson |
| **Theorem 89.1** | **yes** | **yes** | **exact** |

That is precisely the gap P-M1 pointed at, and it is why the LP's death does not carry over.

## 3. What the identity says, quantitatively

At the prize (`ρ=1/2`, `n=2^20`, `|𝔽|≈2^255`) and the certified attack radius `δ = 0.4921875`:

- principal term (`u=0`): `Vol(δn)·q^{1−(n−k)} = |𝔽|·2^{−1040561}`;
- truth: `#bad γ ≥ 2^{−20}|𝔽|` (KKH).

> **So the `u ≠ 0` terms must supply a factor `2^{1040541}` over the principal term.** The attack
> is, in the dual, an enormous *constructive interference* of Krawtchouk-weighted characters, and
> a safety proof is exactly a no-conspiracy bound on that interference.

## 4. Where the mass sits — measured

At `p=17, n=8, k=4`, `t=2`, the dual is MDS with minimum distance `k+1 = 5`, so only
`j ∈ {0,5,6,7,8}` occur. Writing `S_j := Σ_{u∈D, wt(u)=j} χ(⟨u,f₁⟩)`:

| `f₂` | `j` | `A_j(D)` | `B̂(j)` | `\|S_j\|` | `\|B̂·S_j\|` |
|---|---|---|---|---|---|
| random | 0 | 1 | 7,297 | 1.00 | 7,297 |
| random | 5 | 16 | 582 | 1.00 | 582 |
| random | 6 | 400 | 106 | 8.00 | 848 |
| random | 7 | 1,456 | **−81** | 11.00 | 891 |
| random | 8 | 3,040 | 21 | 3.00 | 63 |
| **crystal** | 0 | 1 | 7,297 | 1.00 | 7,297 |
| **crystal** | 5 | **0** | 582 | — | **0** |
| **crystal** | 7 | 1,408 | −81 | **20.00** | **1,620** |

Two things worth having:

1. **`B̂` changes sign** (`−81` at `j=7`). That oscillation is exactly what a union bound over `u`
   discards, and it is the only source of cancellation available.
2. **A crystal `f₂` reshapes `D`**: it annihilates the minimum-weight stratum (`A_5(D) = 0`
   against 16) and roughly doubles the top-weight phase coherence (`|S_7| = 20` against 11). That
   is the attack's fingerprint in the dual — **the structured `f₂` is choosing which dual weights
   are allowed to appear.**

At these parameters the principal term still dominates (`7,297` against `≈2,400`), as it must:
`t = 2` is the unique-decoding radius, deep inside the safe region.

## 5. The named sub-problem

> **Open (89-A).** For `𝒞 = RS[μ_n,ρn]` and any `f₁,f₂`, bound
> `|Σ_{u∈D} B̂(wt(u))·χ(⟨u,f₁⟩)|` by `ε*·q^{n−k}` for `δ` up to `1−ρ−2/256`, where
> `D = 𝒞^⊥ ∩ f₂^⊥` is a subcode of the MDS code `{x·g(x) : deg g < n−k}` of codimension `≤ 1`.

The inputs available and not yet used: the **exact** weight distribution `A_j(D)` (MDS, known in
closed form), the **sign pattern** of `B̂`, and the fact that `D` is itself an evaluation code on
`μ_n`, so `χ(⟨u,f₁⟩)` is a character sum over a multiplicative subgroup — the setting where
Weil-type bounds live.

## 6. Fences

Theorem 89.1 is MacWilliams for cosets plus one orthogonality sum; it is elementary and
unconditional, and the verification is exact integer arithmetic, but only at **one** parameter set
(`p=17, n=8, k=4`) — the `k=2` and `k=6` cases were dropped because `|𝒞^⊥| = 17^6` is out of
reach. §3's `2^{1040541}` combines a computed principal term with the corpus's KKH instantiation
and inherits that note's fences. §4's mass table is **four strata at `n=8` with one `f₁` per row** —
it is a fingerprint, not a measurement of anything asymptotic, and the crystal comparison is a
single instance. §5 is a restatement, not progress: **no bound on the character sum is proved
here.** A `pkill` in this round also aborted its own compound command (exit 144), repeating an
earlier session error; the edit was re-applied and re-checked. **The prize is not proved.**
