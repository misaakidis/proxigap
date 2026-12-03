# Safety at the answer point, conditional on three statements (2026-12-02)

A self-contained statement of what the repository proves about the safety half at `a* = 8193`, written as one theorem
with named hypotheses. Each proved lemma has a short proof or an exact reference. Tags as in `AGENTS.md`.
**The prize is not proved.**

## 0. Setting and notation

`r` is the BLS12-381 scalar prime, `N = 2^{20}`, `k = N/2`, `C = RS[F_r, μ_N, k]`. Syndromes are `s_j = Σ_x w(x) x^j`,
`j = 1, …, W`, `W = N − k`. A **line** is a pencil `s_u + γ s_v`. A support `E`, `|E| = t = W − a`, is **bad at γ**
when `s_u + γ s_v ∈ span\{(x^j)_j : x ∈ E\}` and `s_v` is not. The rung is `a`. The budget is
`B = ε*|F_r| = 2^{126.86}`. By the exact identity of CLOSING_PROOF_ASSEMBLY §2.2, safety at rung `a` is

> `#\{γ : γ is bad at rung a\} ≤ B` for every line.

## 1. The theorem

**Theorem (conditional).** Assume (H1), (H2) and (H3) of §4. Then `ε_mca(C, 1/2 − 8193/N) ≤ 2^{−128}`. Together with
the attack half (§2), `δ*_C = 1/2 − 8193/N`.

Of the three hypotheses, (H2) and (H3) are statements in characteristic `0` or over any field (structure). Only (H1)
involves the prime `r`.

## 2. The attack half `[P]` at BLS12-381

CLOSING_PROOF_ASSEMBLY §2: monotonicity in the rung, the exact certificate identity, the two-term line at rung `8192`
with `3^{82}` ternary certificates, and (★′), their distinctness mod `r`, certified by exact enumeration
(`o026tx`). So `ε_mca(C, δ) > 2^{−128}` for every `δ > δ*_C`.

## 3. Proved lemmas for the safety half

**Lemma 1 (Poisson splitting) `[P]`.** For a comb locator `Λ = R(X)·Q(X^M)` and `t_m = Σ_l R_l s_{m+l}`, the window rows
are `(Λ ∗ s)_m = Σ_k Q_k t_{m+Mk}`. The `a` rows split into residue classes mod `M`, and class `ρ` holds
`n_ρ = #\{m < a : m ≡ ρ\}` rows.

*Proof.* `Q(X^M)` has coefficients only at multiples of `M`. ∎

**Lemma 2 (Nyquist) `[P]`.** A full family of comb patterns at spacing `M`, every pattern bad, exists on some line iff
some `n_ρ = 1`, iff `a ≤ 2M − 1`. At `a = 2M` each pattern pays one determinant condition. At `a ≥ 2M + 1` no family
survives.

*Proof.* If `n_ρ = 1`, choose the line so that `t^{(u)}, t^{(v)}` vanish off that row. Each pattern then meets one
equation `ℓ_u·Q + γ ℓ_v·Q = 0` and is bad at `γ = −ℓ_u·Q/ℓ_v·Q`. Conversely, a rank-one window matrix whose challenge
varies with the pattern forces every row but one to vanish, because `t_{j+Mk}` depends only on `j + Mk` (FOLD_KERNEL_HORIZON
§96(l)). ∎

*Consequence.* The structured census is a staircase in `a`, with steps at `a = 2M + 1`. At `a* = 2^{13} + 1` the spacing
`4096` passes from critical to undersampled, and the binding spacing is `8192` (NYQUIST_LEMMA note).

**Lemma 3 (conservation of the challenge) `[P]`.** If `T = π^{−1}(Ū) ⊔ S` with `π(x) = x^M` and `S` free of full
`μ_M`-cosets, then `T` is bad at `γ` for the line iff `Ū` is bad at the same `γ` for the stacked pencil twisted by `S` at
level `N/M`. The challenges of a line are the union over defects of the challenges one level down.

*Proof.* Round note §215(a): `σ_T(X) = σ_S(X)·σ_Ū(X^M)` and the polyphase decomposition. ∎

**Lemma 4 (doubles are near-CA sets) `[P]`.** In the layer-one setting of framework §§397–398 (functionals on
`F[Y]_{≤m+1}`, pair parts of size `m`), let `Π ∩ span\{ev_P\} = 0`. If a base `P` has two completions `x ≠ x'`, then
`Π ⊂ span\{ev_U\}` with `U = P ∪ \{x, x'\}`. Each double base lies in exactly one such `U`.

*Proof.* Modulo `span\{ev_P\}` the pencil is a line in `F^3` through the two conic points `[1 : x : x²]` and
`[1 : x' : x'²]`, so it equals their span. A base has at most two completions, so it lies in at most one `U`. ∎

**Lemma 5 (positivity) `[P]`.** If no functional of `Π` has support `≤ m − 1`, the sets `U` of Lemma 4 form a code in
the Johnson scheme `J(n', m+1)` with distance `≥ 3`. At the prize (`n' = 128`, `m = 60`) Delsarte's bound, computed
exactly, gives at most `C(128, 59)/3188.8` of them, so the mean number of completions per base is at most `1.574`.

*Proof.* Two such sets sharing `m − 1` points would place a functional of `Π` in the span of `m − 1` evaluations. The
bound is the exact rational optimum of the Delsarte linear program (`o026zzzzzg`). ∎

## 4. The three hypotheses

**(H1) Births at `r` (the only arithmetic input).** For every line over `F_r`, the challenges realised only by spread
supports, meaning supports with no full `μ_M`-coset at any level, number at most `2^{118}`.

- *Heuristic size.* The expected number per line is `2^{log₂ C(N,t) − (a−1)·log₂ r} = 2^{−1 039 408}` at `a = 8193`.
- *Form.* By Theorem A (FOLD_KERNEL_HORIZON §96(mm)), a challenge beyond the free count requires a transversal resultant
  `𝓡 ≠ 0` in `ℤ[ζ_N]` with `𝔭 | 𝓡`. (H1) says the prime `r` divides few of them. It is the safety-side mirror of (★′):
  in both, the prime must behave like characteristic `0` (no extra coincidences here, no lost ones there).
- *Evidence.* At `μ_{16}`, accidental births on law lines vanish for `p ≥ 193` (round note §313(e)). On random forced
  lines the field part decays like `p^{−2}` with coefficient `0.47`. The remaining floor, `6.4·10^{−4}` per line,
  does not depend on `p` and is characteristic-`0` structure.

**(H2) Chord closure (structure).** On the census-bearing layer the mean number of completions per base is at most
`1.56`. Lemma 5 gives `1.574`, so (H2) asks for about `0.9 %`. Either a three-point (triangle) positivity bound or the measured
`m + O(1)` near-CA sets per non-degenerate pencil (at most `m + 2` for `m ≤ 8` at `n' = 16`) would prove it.
(H2) is meant for the whole non-clique inherited census. The layer-one twisted census of §§397–398 is its dominant part,
and the higher layers (the `λ_2, …` terms of the π-pencil census) must fit in the same allowance. Lemmas 4–5 treat
layer one only.

**(H3) Average twisted weight (structure).** The pierced pair parts of a pencil carry, on average, the twisted weight of a
product coset (framework §397: `3.871·C_1` per product coset, uniform). A Hölder or Young argument would bound the
twisted count by its value on cosets, the equality case of Young's inequality on `ℤ/128`.

## 5. Proof of the theorem from the hypotheses

For a line `ℓ`, split its challenges by Lemma 3 into those inherited from comb structure and those born in spread
supports.

1. *Inherited.* By Lemmas 1–2 these are comb families at sub-Nyquist spacings. At `a* = 8193` only spacing `8192` and
   coarser contribute. The clique layer gives at most `C(128, 63) = 2^{124.15}` (CLOSING_PROOF_ASSEMBLY §3.2). The
   twisted layer, by Lemmas 4–5 with (H2) and (H3), gives at most `11.2·C_1`. Together these are within `B` minus the
   allowance for births.
2. *Born.* By (H1), at most `2^{118} = 0.028·C_1`.

*Arithmetic.* `C_1 = C(127, 62) = 2^{123.126}` and `B = 13.275·C_1`. The clique layer is `2.032·C_1`. Under (H2) the
twisted layer is at most `1.56 · 7.18·C_1 = 11.20·C_1`. The total is `2.032 + 11.20 + 0.028 = 13.26 ≤ 13.275`
(in units of `C_1`), which is safety at `a*`. The slack is `0.015·C_1`. Births may grow to `2^{118.8}` at the
stated mean, or the mean to `1.562` with births at `2^{118}`. ∎ (conditional)

## 6. Status of the pieces

| piece | status | where |
|---|---|---|
| attack half | `[P]` at BLS12-381 | CLOSING_PROOF_ASSEMBLY §2 |
| Lemmas 1–5 | `[P]` | this note; round note §§215, 312, 313; §96(l) |
| (H2) | layer one `[P]`+`[T]` (§8, round note §347); higher layers open | round note §§313(b), 347 |
| (H3) | open; Young/Hölder suggested | framework §397 |
| (H1) | open; needs `≤ 2^{118}`, heuristically `2^{−10^6}` | Theorem A; round note §313(e) |

The prize is not proved.

## 7. Correction to the population average `[X]`

Round note §314 disproves a universal (H3) formulated as a population-mean bound for the pierced parts
of each pencil. At the prize a pencil can select only maximum-weight parts even with the record fixed
and the rank-two restriction. The weighted sum in §164(b) is the appropriate replacement. It is still
open in the generality required for safety. The attack half at rung `8192` stands.

## 8. (H2) on layer one is proved at the prize `[P]`+`[T]` (2026-12-03)

Round note §347. Contract the pencil's two blossom tensors with an `(m−2)`-core. The near-CA sets through the core
become disjoint 3-sets whose cubic locators lie on one line. With `K` such sets per core, the mean number of
completions per base is at most `1 + 3K/(n' − m + 2)`. At level 128, `108^{32} < r` (trace energy) and
`54^{32} < r` (real subfield on product planes) show that `F_r` adds no collinearity, and the census gives `K = 3`.
So Lemma 5 improves from `1.574` to **`1.129`**, inside the `1.560` of §5. The arithmetic of §5 then has slack
`(1.560 − 1.129) · 7.18 = 3.1·C_1` on the layer-one doubles.

What remains of (H2) is the higher layers of the inherited census. (H3) stays in the weighted form of §7, and (H1)
is unchanged. Schrijver's three-point bound gives no usable gain (`0.005 %` at `J(32,15)`), so the improvement comes
from the tensor algebra and the size of the prime. The prize is not proved.

## 9. The conclusion is false: retraction `[X]` (2026-12-03)

Round note §349 attacks rung 12287 at BLS12-381 (the orbit pencil, from the better.codes record). By rung
monotonicity rung 8193 is unsafe, so the theorem's conclusion `ε_mca(C, 1/2 − 8193/N) ≤ 2^{−128}` is false, and at
least one hypothesis fails. The attacking family is inherited comb structure at spacing 4096, with a product
condition and a free record point `α ∈ F_r` outside the 2-power tower. It is not covered by the budget arithmetic
of §5, which counts the clique layer and twisted records in `μ_{2L}` only. Lemmas 1–5 and the §8 bound on the
layer-one doubles remain true as stated. The prize is not proved.
