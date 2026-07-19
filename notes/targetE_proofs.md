# Target E: the proved statements, with proofs — and where the ladder re-hits the wall

*2026-07-20. "Write down the proofs, and continue." Collects the rigorous results
of the direct-`J_3` line at `w=2, k=3`, with full proofs, and pushes the moment
ladder one step further to locate the wall precisely. Verified:
`experiments/targetE_cubic_pencil.py`. Notation: `μ_s ⊂ 𝔽_p^×`, `s|p−1`,
`R_k = #{(a,b)∈μ_s^{2k} : Σa_i=Σb_i,\ Σa_i²=Σb_i²}`, `S = {(r,r²):r∈μ_s}⊂𝔽_p²`,
so `R_k = ` the `2k`-th additive-energy count `M_k(S) = p^{-2}Σ_ξ|P(ξ)|^{2k}`,
`P(ξ)=Σ_{r∈μ_s}e_p(ξ_1r+ξ_2r²)`.*

## Theorem 1 (Sidon). `R_2 = E_2(S) = 2s²−s`, and `S` is a perfect Sidon set.

*Proof.* A solution of `a_1+a_2=b_1+b_2`, `a_1²+a_2²=b_1²+b_2²` fixes both
elementary symmetric functions `e_1=a_1+a_2`, `e_2=a_1a_2=(e_1²−p_2)/2` of the
pair, hence the unordered pair `{a_1,a_2}={b_1,b_2}`. The ordered solutions are the
`2·s²` with `(b_1,b_2)∈\{(a_1,a_2),(a_2,a_1)\}`, minus the `s` diagonal ones
double-counted, `= 2s²−s`. Equivalently every pairwise sum on the parabola is
unique: `S` is Sidon. ∎ (Machine-checked; the corpus's Lean `R_2=2s²−s`.)

## Theorem 2 (cubic-pencil reduction). Exact form of the excess.

For `3∤s` (all FFT domains `s=2^v`), `R_3(ℂ)=D_3` (route1a), so
`excess := R_3−R_3(ℂ) = R_3 − D_3`. A size-3 multiset `M⊂μ_s` with `(e_1,e_2)=(u,v)`
is exactly a fully-split fiber of `g_{u,v}(r)=r³−ur²+vr`. With
`N(u,v)=Σ_{M:(e_1,e_2)=(u,v)}\mathrm{ord}(M)`,

  `excess = Σ_{u,v}N(u,v)² − Σ_M \mathrm{ord}(M)² − [3\mid s](4s²−12s).`

*Proof.* Grouping ordered triple-pairs by their common `(e_1,e_2)` gives
`R_3=Σ_{u,v}N(u,v)²`; the diagonal (same multiset) is `Σ_M\mathrm{ord}(M)²=D_3`;
route1a's cube-triples give the `[3|s]` term as `R_3(ℂ)−D_3`. Vieta identifies
multisets with `(e_1,e_2)=(u,v)` and fully-split fibers of `g_{u,v}`. ∎ (Verified
exact, 7/7.)

## Theorem 3 (unconditional bound at the prize point). `R_3 ≤ 2s⁴`.

*Proof (elementary — fix 4, determine 2).* In `(a_1,a_2,a_3,b_1,b_2,b_3)∈μ_s^6`
subject to `Σa=Σb`, `Σa²=Σb²`, fix `(a_3,b_1,b_2,b_3)∈μ_s^4` (`s^4` choices).
Then `σ:=a_1+a_2=Σb−a_3` and `p_2:=a_1²+a_2²=Σb²−a_3²` are determined, hence
`a_1a_2=(σ²−p_2)/2`, so `a_1,a_2` are the two roots of `x²−σx+(σ²−p_2)/2` — **at
most 2** ordered completions. Thus `R_3≤2s^4`. ∎

**Remark (why this is the sharp elementary output).** `R_3≤2s^4` is the best
unconditional bound available *at the prize scale* `s≈\sqrt p`, where
Mansfield–Mudgal (`R_3≪s^{4−1/9}`, valid only for `s≪\sqrt p`) and B2_weak (valid
only for `s≫p^{3/4}`) both fail (`live_routes_B2.md` regime map). It is **one
factor of `s=d` above** the truth `R_3≈D_3=6s³`.

**Remark (Young = Weil, one inequality not two).** In Fourier form
`R_3=p^{-2}Σ_ξ|P|^6 ≤ p^{-2}\,\max_ξ|P|²·Σ_ξ|P|^4 = \max|P|²·R_2 ≤ 4p·(2s²−s)`,
i.e. `≈8s^4` at `p≈s²`. This is the **same** bound as Theorem 3 up to a constant,
and the additive "Young" form `R_3=‖1_S^{*3}‖_2²≤|S|²‖1_S^{*2}‖_2²=s²·E_2(S)` is
its additive dual. **Correction to `targetE_reformulation_insights.md`:** these are
**one** inequality (`M_3≤\max\!·M_2`) in two guises, not three independent routes.
The genuinely *distinct* methods that reach the same `d`-boundary are exactly two:
this elementary energy bound, and the monodromy per-class+coherence
(`d^5→d^4`, `KEY=O(1)`). Two ≠ three, but the conclusion stands: **no method beats
one factor of `d` at `s≈\sqrt p`.**

## Theorem 4 (the ladder, and the conditional). `R_3 ≤ \sqrt{R_2\,R_4}`; and `R_4≪s^4 ⟹` Target E.

*Proof.* Cauchy–Schwarz in `ξ`:
`R_3=p^{-2}Σ_ξ|P|^4·|P|^2 ≤ p^{-2}(Σ_ξ|P|^4)^{1/2}(Σ_ξ|P|^8)^{1/2}
= (R_2 R_4)^{1/2}` (using `Σ_ξ|P|^{2k}=p²R_k`). With `R_2=2s²−s` (Thm 1), if
`R_4 ≤ C s^4` then `R_3 ≤ (2C)^{1/2}s^3 ≍ D_3`, i.e. **Target E holds**. ∎

**Where the ladder re-hits the wall.** Theorem 4 reduces `k=3` to a *diagonal*
bound at `k=4`. But the only unconditional `R_4` bound is Young again,
`R_4=‖1_S^{*4}‖_2²≤‖1_S^{*2}‖_2²·‖1_S^{*2}‖_1²=R_2·s^4≈2s^6` — which is `s²=d²`
above the diagonal `D_4≈24s^4`, *worse* than at `k=3`. Feeding `R_4≤2s^6` back
gives `R_3≤(2s²·2s^6)^{1/2}=2s^4` — Theorem 3 again, **no gain**. So the ladder is
consistent but closed: `k=3` needs `k=4` diagonal, `k=4` needs `k=5`, … — the full
tower is `(V)`, exactly the Halász-assembler input of `higher_energy.md`. **The
moment ladder does not break the `d`-wall; it re-expresses it as the whole tower.**

## The obstruction lemmas (why elementary methods cannot close it)

- **(Weil is `(V)`.)** The only pointwise input `\max_ξ|P|≤2\sqrt p` gives, via
  Thm 3's remark, exactly `R_3≤8s^4`; any improvement needs cross-`ξ` cancellation
  `=(V)`. **[THM]**
- **(No subgroup descent.)** The excess sits `≥98%` in the full stratum `e=s`
  (`targetE_subgroup_strata.py`): collisions generate all of `μ_s`, no reduction to
  a proper `μ_e`. **[THM/MEASURED]**
- **(No height gap.)** A collision gives `(x,y)=(Σa−Σb,Σa²−Σb²)∈ℤ[ζ_s]²`,
  `𝔭\mid(x,y)`, with `|σ(x)|,|σ(y)|≤6`, so `N(x)≤6^{φ(s)}=6^{s/2}≫s²`: the prime
  `p≈s²` divides such norms freely — no size obstruction. **[THM]**

## Honest continuation and status

The provable content is now written down: Thms 1–4 and the three obstruction
lemmas. The continuation confirms — from the additive/ladder side — the
conclusion the monodromy side reached: **Target E is `(V)`-hard, and the missing
factor is exactly `d=\sqrt s`-worth of cross-term cancellation that no
single-inequality method supplies.** The Layer-2 audit
(`layer2_premise_audit.md`) shows this cancellation *provably exists* in the
coherent sum; extracting it is the open problem, and Thm 4 says extracting it at
`k=3` is equivalent to a diagonal `R_4` bound — i.e. one genuine new estimate at
the *next* order would cascade down.

| result | status |
|---|---|
| Thm 1 `R_2=2s²−s`, `S` Sidon | **[THEOREM]** (Lean'd) |
| Thm 2 cubic-pencil reduction | **[THEOREM]**, verified 7/7 |
| Thm 3 `R_3≤2s^4` unconditional (sharp elementary, prize scale) | **[THEOREM]** |
| Thm 4 `R_3≤\sqrt{R_2R_4}`; `R_4≪s^4⟹`Target E | **[THEOREM]** (conditional) |
| Young=Weil are one inequality (correction) | **[THEOREM]** |
| obstruction lemmas (Weil/descent/height) | **[THEOREM]** |
| **Target E `R_3≪s^{3+ε}` at `s≈\sqrt p`** | **[OPEN]** — `(V)`; needs a diagonal `R_4` (or the coherent-sum cancellation) |
