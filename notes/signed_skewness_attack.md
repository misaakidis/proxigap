# The signed structure of the κ=3 face (2026-07-20)

*Follow-on to `anchored_ladder_field_design.md`, `annulus_R3_extension.md`,
`osv_missing_input_II.md` (§6: OSV closes the max-premise `M₂ ≪ s·p^{−1/54}` down to
`s ≥ p^{3/7}`, including the critical range `(√p,p^{2/3})`), and
`targetE_central_moment_reduction.md` (the identity `R_3 = 4s³−3s²+E[Δ³]`). Task: with the
pointwise max now a theorem, which part of the δ_N rung is genuinely open, and is the odd
moment `E[Δ³]` protected by any sign symmetry? Numerics: `experiments/skewness_sign_census.py`
(exact FFT over the full `(t,u)` plane). Tags per discipline.*

Setup: `X = |P(t,u)|²`, `P(t,u)=Σ_{a∈μ_s}e_p(ta+ua²)`, `Δ=X−s`, averages over `(t,u)∈𝔽_p²`.
`E[X]=s`, `E[X²]=R_2=2s²−s` (Lean), `E[X³]=R_3`, and **`R_3 = 4s³−3s²+E[Δ³]`**, so the prize
`R_3 ≤ Cs³ ⟺ E[Δ³] ≤ Cs³` (Gaussian value `2s³`).

---

## 1. Which part of the δ_N ⅛-rung does OSV close?

OSV (`osv_missing_input_II.md §6`) gives `M₂ := max_{(t,u)≠0}|P(t,u)| ≪ s·p^{−1/54}`
**unconditionally**, for every `s ≥ p^{3/7}` — so across the *whole* critical range
`(√p, p^{2/3})`. What this closes, and what it does not:

**CLOSED by OSV:**
- **The anchor extension** `R_3=(1+o(1))N_3` on `(p^{2/3+ε},p^{3/4})` becomes unconditional
  (`annulus_R3_extension.md` — OSV supplies the mixed-quadratic max the Shkredov operator
  bootstrap needed). The Rung-dense family is now a THEOREM.
- **The large-κ tower / fold-descent δ_N rungs** (`conditioned_Rk_route.md §3`): the
  off-diagonal is `≤ p²·(θ)^{2κ}·(…)` with `θ=p^{−1/54}`, negligible once `2κ/54 · log p > 3
  log p`, i.e. `κ > 81`. Every fold-tower rung has `κ=Θ(√p) ≫ 81`. **CLOSED.**

**NOT closed by OSV — and the reason is structural, not quantitative:**
- **The κ=3 `R_3`-ladder ⅛-rung.** At *fixed* `κ=3` the only thing a pointwise max buys is the
  crude interpolation
  ```
  R_3 = (1/p²)Σ|P|^6 ≤ s² + M₂²·R_2 = s² + (s·p^{−1/54})²·2s² ≈ 2s^{4−2/27} = 2s^{3.93}.
  ```
  So OSV → `R_3 ≤ Cs^{3.93}` at `s=√p` — worse than the Corvaja–Zannier record `s^{3.6}`, and
  a full exponent away from `s³`. Reaching `s³` this way needs `M₂ ≲ √(s log p)` (square-root
  cancellation, `η=1/4`), which OSV (`η=1/54`) provably cannot give.

> **Verdict 1.** OSV removes the pointwise-max question entirely — and thereby reveals it was a
> **red herring for the κ=3 face**: even the *true* max (`M₂≈0.25s`, measured) fed through the
> `max²·ℓ⁴` interpolation yields only `s^{3.93}`, never `s³`. The residual at the κ=3 rung is
> exactly what the interpolation **throws away**: the second-order structure of how the 6th-moment
> mass distributes — equivalently the **signed/skewness content of `E[Δ³]`**, and the **twist-class
> sign cancellation** of the rung (`anchored_ladder_field_design.md §Job 2`: individual twists are
> `Θ(excess)`, they cancel). OSV closes the annealed and large-κ faces; the κ=3 face is now
> purely a sign/distribution problem, with the pointwise wall retired.

---

## 2. Involution analysis: does any symmetry flip the sign of Δ?

`E[Δ³]` is an odd moment. If some involution `ι` on the `(t,u)`-plane sent `Δ ↦ −Δ`, then
`Σ Δ³` would vanish by pairing. Checked all natural symmetries — **exact identities, verified
to `~10^{−15}` (`skewness_sign_census.py`):**

| involution | effect on `P` | effect on `Δ` |
|---|---|---|
| `t ↦ −t` (from `a↦−a`, since `−1∈μ_s`, `s` even) | `P(−t,u)=P(t,u)` (P **even in t**) | `Δ(−t,u)=Δ(t,u)` — preserves |
| `u ↦ −u` | `P(t,−u)=\overline{P(t,u)}` | `Δ(t,−u)=Δ(t,u)` — preserves |
| `(t,u)↦(−t,−u)` | `P=\overline{P}` | preserves |
| twisted dilation `(t,u)↦(tγ,uγ²)`, `γ∈μ_s` | `P` invariant | orbit-invariant |

**Twist/monodromy side** (Layer 2): the banked reflection `(J,J')↦(−J,−J')` gives
`F(−J;−J')=\overline{F(J;J')}`, so `F(J;J')+F(−J;−J')=2\,\mathrm{Re}` — it **forces the excess
to be real** (imaginary parts cancel), not sign-flipped. The `[−1]^*` mirror
(`𝓕_j` vs `𝓕_j^{[−1]}`) is the diagonal `[2]`-descent — a decomposition, not a `Δ`-antisymmetry.

> **Verdict 2.** **No natural involution antisymmetrizes `Δ` (or the excess).** Every symmetry
> either *preserves* `|P|` (hence `Δ`) or *forces reality*. So the near-Gaussian skewness
> `E[Δ³]≈2s³` is **NOT symmetry-protected**, and the target `E[Δ³]≤Cs³` **cannot be closed by
> exhibiting a cancelling involution** — a definitive negative that explains why the corpus's
> symmetry routes ((J,J')-reflection, `[−1]`-distinctness, self-duality) all stop at "structure,
> not size": they antisymmetrize nothing.

---

## 3. Measured sign structure of `Σ Δ³`

`experiments/skewness_sign_census.py`, full `(t,u)`-plane, critical band:

| `s` | `p` | `ρ` | `R_3/s³` | `exc/s³` | `E[Δ³]/s³` | `S₃/A₃` | `pos/|neg|` |
|---|---|---|---|---|---|---|---|
| 64 | 4289 | 0.98 | 5.86 | 0.00 | 1.91 | **0.822** | 10.2 |
| 64 | 6529 | 0.79 | 5.86 | 0.00 | 1.91 | 0.822 | 10.2 |
| 64 | 7937 | 0.72 | 6.14 | 0.28 | 2.19 | 0.843 | 11.7 |
| 32 | 1153 | 0.94 | 5.72 | 0.00 | 1.82 | 0.815 | 9.7 |

`S₃=Σ_{t,u}Δ³`, `A₃=Σ|Δ|³`, `pos/|neg|` = (positive-Δ mass)/(negative-Δ mass) in `Σ Δ³`
(excluding the `(0,0)` spike; including it changes nothing — `S₃/A₃` identical to 3 digits).

**Reading.**
- **Cancellation is mild, not delicate:** `S₃/A₃ ≈ 0.82` — 82% of the `|Δ|³` mass survives the
  signed sum. The skewness is a **robust distributional** quantity, not a near-cancellation
  balanced on a knife-edge. (`pos/|neg|≈10`: the positive tail — the few frequencies with
  `|P|²≫s` — outweighs the negative bulk `10:1`; net skew `= (10−1)/(10+1)=0.82` ✓.)
- **`E[Δ³]/s³ → 2`** (Gaussian), `+excess`: the bad prime `7937` shows `2.19 = 2 + 0.28·(exc/s³)`
  — the *entire* deviation from the Gaussian `2` is the arithmetic excess, exactly as
  `R_3=4s³−3s²+E[Δ³]` predicts.
- **Dipole form confirms no cancellation to find:** `E[Δ³] = #{(a_i,b_i)∈μ_s², a_i≠b_i, i=1,2,3 :
  Σ(a_i−b_i)=0, Σ(a_i²−b_i²)=0}` is a **nonnegative count** (three zero-sum displacement dipoles).
  In this representation there are no signs at all — the `Σ Δ³` "cancellation" is an artifact of
  the `(t,u)`-basis, and the object is a clean Vinogradov-type count with a `a_i≠b_i` restriction.

> **Verdict 3.** The κ=3 face is a **positive counting bound in disguise** (the 3-dipole count),
> with only mild, distributional sign cancellation in the frequency basis and **no exploitable
> antisymmetry**. There is no "hidden skewness cancellation" to discover; `E[Δ³]≈2s³` is what a
> near-Gaussian `|P|` gives, and the open content is the *excess* over Gaussian, `= R_3 − D_3`.

---

## 4. The sharpest signed lemma, and the Shkredov check

Two distinct sign objects; only one is genuinely signed-and-open.

### 4a. κ=3 face — NOT a signed lemma (the hope fails)
By §§2–3, no involution/skewness route exists. The sharpest sufficient statement is
**distributional**, not signed: a conditioned **level-set / large-deviation** bound
```
#{(t,u) : |P(t,u)|² ≥ λs} ≤ C p² · e^{−cλ}   up to λ ≈ log p    ⟹    E[Δ³] ≤ C s³,
```
(equivalently the dipole count `≤ Cs³`; equivalently `R_3 ≤ Cs³`). This is the FJLS "aggregate"
form — beats the pointwise max (which alone gives `s^{3.93}`) by controlling the *whole tail*,
not its endpoint. **Shkredov operator check:** the operator/`R_2`-bootstrap of
`annulus_R3_extension.md` proves `R_3=(1+o(1))N_3` only where `N_3` dominates (`s>p^{2/3}`); at
`s=√p`, `N_3=s²≪s³=D_3`, so the operator method is **vacuous** — it controls the annealed term,
while the κ=3 prize is the diagonal+excess it cannot see. **No operator shortcut to the face.**

### 4b. Ladder rung — the genuinely signed, genuinely open lemma
The twist expansion `R_3(μ_{s/2}) = 2^{−6}Σ_{S⊆[6]} R_3^{λ_S}(μ_s)` has individual twists
`R_3^{λ_S}=Θ(excess)` (measured, `§Job 2`) that **cancel**. The sharpest signed lemma:
> **Signed Rung Lemma [OPEN].** For `s∈(√p, p^{2/3})`,
> `Σ_{∅≠S⊆[6]} R_3^{λ_S}(μ_s) = O(excess(μ_s)/log p)`
> — equivalently `excess(μ_{s/2}) = (1/8)·excess(μ_s)·(1+O(1/log p))` (the δ_N ⅛-rung).

This IS a signed cancellation (the `≥` alternation over sign-classes), and it is exactly the
part OSV/max-bounds and the Shkredov operator method both miss: OSV bounds each `|P|`, the
operator method descends the `N_3` fluid (`×1/64`), but neither controls the `E_arith` fluid's
signed `×1/8` descent. **Shkredov check:** a *signed* analogue of the operator bootstrap would
need the convolution operator's eigenvalues `P(t,u)` restricted to the `μ_{s/2}`-coset structure
to interfere with the right sign — but the operator method is `ℓ²`/positive (Schatten norms), so
it is **structurally sign-blind**; it cannot deliver a `(1±1/log p)` signed ratio. This is why
the rung is the residual after OSV: it is the one place a *signed* input is required and no
positive-operator or pointwise method reaches it.

---

## 5. Net

- **OSV retires the pointwise wall** for the whole program, and in doing so shows the κ=3 face was
  never a max problem (max → `s^{3.93}`, not `s³`). It closes the annulus anchor and the large-κ
  tower rungs.
- **The κ=3 face has no signed/symmetry structure to exploit** — no `Δ`-antisymmetrizing
  involution (verified `10^{−15}`), mild `S₃/A₃≈0.82` cancellation, and a nonnegative dipole-count
  form. It is a pure large-deviation/counting bound (`E[Δ³]≤Cs³`), and Shkredov's operator method
  is vacuous at `√p`.
- **The one genuinely-signed open lemma is the ladder rung** `excess(μ_{s/2})=(1/8)excess(μ_s)
  (1+O(1/log p))` — sign-blind to every positive/pointwise tool (OSV, Schatten operators), which
  is precisely why it survives as the frontier. Closing it (with the OSV-unconditional anchor now
  at `p^{2/3+ε}`) gives `R_3(√p) ≤ C_ε s^{3+6ε}` via the single ⅛-rung family
  (`annulus_R3_extension.md §3`).

### External statement worth a targeted check
A **signed / non-positive large-sieve or operator inequality** that survives the Schatten-norm
sign-blindness — i.e. an almost-orthogonality bound for the `μ_{s/2}`-twisted convolutions that
tracks the sign of the cross terms. This is the corpus's standing `[NOT FOUND]` (conductor-scaling
signed large sieve); the new precision is that it is needed *only* for the ⅛-rung's `E_arith`
fluid, the anchor and the `N_3` fluid now being unconditional via OSV.
**Lit confirmation:** [lit_sweep21_signed_largesieve.md](lit_sweep21_signed_largesieve.md) —
all exact asks **[NOT FOUND]** (incl. \(E(\Gamma)-8E(\Gamma^2)\)).
