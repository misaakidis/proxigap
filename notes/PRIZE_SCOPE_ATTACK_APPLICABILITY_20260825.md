# SCOPE — what the R524 experiments were headed for, and what the attack does *not* threaten

**2026-08-25.** Two questions answered on the record, because both will recur: (1) what the two
code experiments in `R524_base-1-rung-incidence.py` were building toward, and (2) whether the
resulting construction opens an attack on deployed FRI/AIR. Short answers: they were the two
halves of the **constructive** attack (witnesses + distinctness), and **no** — the construction
lives in a band of relative width `4·10^{−3}` immediately below capacity, far above where any
deployed system is configured.

---

## 1. Where the two experiments were headed

**Experiment 1 (`base-1-rung incidence`)** — the **hinge**. At the base of the telescope it forms
the affine functional `φ(γ) = c_0 + γc_1` and checks that distinct certificate values give
distinct challenges, one apiece. Read forward (value → challenge) it is the attack's last step:
a census of certificate values *becomes* a set of bad challenges without loss. Read backward
(challenge → value) it is the safety step: `\#\mathrm{bad} ≤ \#\mathrm{values}`. It generalized
into the **bridge theorem** (R525/B128): the 2×`a` incidence matrix, `\mathrm{rank}\,0` =
correlated agreement, `\mathrm{rank}\,1` = exactly one bad challenge, hence
`\mathrm{Bad}(L) = \mathrm{image}(S ↦ γ_S)` — *the census is the error*.

**Experiment 2 (`full attack loop`)** — the **construction**. For the pair `(x^{k+m}, x^k)` it
verifies, exactly and end-to-end: the witness `u = g_γ − V_S` is a codeword (`\deg u < k`), the
agreement is exactly `k+m` on the spread set `S`, the disagreement is exactly `T`, and the bad
challenges are the base certificates verbatim. It became **B127**: the attack is two monomials,
the challenges are the numerals, and correlated-agreement failure is one degree count.

Together they were headed at making the *upper* side of the two-sided answer **constructive**
rather than census-existential — which is what the prize's "prove the attack above `δ^*`" half
requires. R527's scan then went further and found the family is *richer* than the monomials
(some structured pairs beat the deep holes at some parameters) — which strengthens the attack
side and is exactly what broke the safety-side extremality claim.

## 2. Does it open an attack on FRI/AIR? **No — and here is the arithmetic.**

The construction operates at proximity `δ` just **above** `δ^* = 1−ρ−a^*/n`. Compare the regimes
(`n = 2^{20}`, `a^* = 4097`):

| `ρ` | unique decoding `(1−ρ)/2` | Johnson `1−\sqrt ρ` | **`δ^*`** | capacity `1−ρ` |
|---|---|---|---|---|
| ½ | 0.2500 | 0.2929 | **0.496093** | 0.5000 |
| ¼ | 0.3750 | 0.5000 | **0.746093** | 0.7500 |
| ⅛ | 0.4375 | 0.6464 | **0.871093** | 0.8750 |

> ### The attack band is `(δ^*,\ 1−ρ)` — relative width `a^*/n ≈ 3.9·10^{−3}`, a sliver immediately below capacity.

**Deployed STARK/FRI systems are configured far below this** — inside or near the Johnson bound
(`1−\sqrt ρ`), typically well below it with generous blow-up. For `ρ = ½` the attack needs
`δ > 0.496` where deployment lives at `≤ 0.293`; the gap is not marginal, it is the entire
distance from Johnson to capacity. **Nothing here is exploitable against systems at deployed
parameters**, and no deployment action follows from it.

**What it *is*.** A tightness statement: at radii above `δ^*` the number of bad challenges
reaches `ε^*|F|`, so *no* soundness analysis can claim MCA with error `< ε^*` there. Its target
is the class of proposals that push proximity **to capacity** (`δ → 1−ρ`) and assume correlated
agreement holds there; for those parameter choices the construction is a counterexample. That is
precisely the prize's question, and the safety half is *stronger* than the classical guarantee —
it certifies MCA up to `δ^*`, which lies **above** Johnson in every menu row.

**AIR.** Batching many constraint columns with random coefficients is the `ℓ`-function analogue
of the two-function line; the construction extends by adding monomials (the list/interleaved
side, still unwritten). The conclusion is unchanged: a statement about the achievable radius, not
about deployed radii.

## 3. Framing

This is analysis of a public academic challenge (ePrint 2026/680, an Ethereum Foundation prize)
on the tightness of soundness bounds. The construction is a mathematical counterexample family,
not a practical exploit, and it does not degrade any parameter set in use. Should a future
protocol propose operating inside `(δ^*, 1−ρ)`, this is the object that says why it cannot claim
`ε^* = 2^{−128}`.
