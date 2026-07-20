# The level-set / tail form of R_3 ≤ Cs³: what closes it, why the Halász tilt stalls, measured tail

*2026-07-20, follow-on to `curvecount_eta_improvement.md` (η-verdict redirected effort here),
`signed_skewness_attack.md` §4a (target), `halasz_w2_proof.md` (the fixed-w tilt), sweep #21 (signed
route [NOT FOUND]). Jobs: (1) the exact tail decay that closes `R_3 ≤ Cs³` via layer-cake +
`R_2`-exact + OSV truncation; (2) whether the Halász tilt extends to the `(t,u)`-aggregate and the
precise missing ingredient; (3) the measured empirical tail. Tags per corpus discipline. Numerics:
`experiments/uline_energy.py --tail` (full-grid, exact moments + level sets).*

**Setup.** `P(t,u)=Σ_{a∈μ_s}e_p(ta+ua²)`, `s≍√p`. Over `(t,u)` uniform in `𝔽_p²`, let
`X = |P(t,u)|²/s` (mean-normalized: `𝔼[X]=1`, since `𝔼|P|²=s`). Moments
`M_k := (1/p²)Σ_{t,u}|P|^{2k} = R_k(μ_s) = s^k·𝔼[X^k]`. Level sets `N(τ):=#{(t,u):|P|≥τ}`,
`N_X(x):=#{(t,u):X≥x}=p²·Pr(X≥x)`. Known exactly: `M_1=s`, **`M_2=R_2=2s²−s`** (`[Lean]`),
`|P|≤s` trivially, `|P|≤s^{26/27}` for `(t,u)≠(0,0)` (OSV, `osv_missing_input_II.md` Thm A).
Target: `R_3 = M_3 = s³𝔼[X³] ≤ Cs³ ⟺ 𝔼[X³]=O(1)`.

---

## 0. Verdict (read first)

- **Exact needed tail (Job 1):** `R_3=(1/p²)∫_0^{|P|_max}6τ^5N(τ)dτ`. The `R_2`-exact 4th-moment
  Markov `N(τ)≤p²R_2/τ⁴` gives `R_3 ≤ 6s²·(max|P|)²` — so **pointwise max control alone yields
  `R_3 ≤ 6s²·τ_max²`**: OSV `τ_max=s^{26/27}` ⟹ `R_3≤6s^{3.93}`; measured `τ_max≈s^{0.60}` ⟹
  `s^{3.20}`; SRC `τ_max=√s` ⟹ `s³`. To reach `s³` **without SRC**, one needs a genuinely
  **super-fourth-moment tail in the bulk**: `Pr(X≥x) ≤ φ(x)` with `∫_1^∞ 3x²φ(x)dx = O(1)`, i.e.
  **polynomial `φ=x^{−β}` with `β>3`, or sub-exponential `e^{−cx^α}` for ANY `α>0`, or exponential
  (the Gaussian truth).** The weakest clean sufficient input is **`R_4=O(s⁴)`** (8th-moment,
  `β=4`); the 4th moment we own (`β=2`) is not enough.
- **Halász tilt does NOT extend (Job 2).** The fixed-`w` proof closes at the **diagonal-exact top
  moment** (`R_2`: two power sums determine two points), controlling the flat-weighted `L¹` aggregate
  `S=Σ∏|cos|=O(p²/s²)`. `R_3` is the **first moment above that ceiling** and the tilt needs `R_4`
  (not diagonal-exact) — a recursion `R_k⟸R_{k+1}`, not a closure. **Missing ingredient:**
  sub-exponential moment growth `M_k≤k!C^ks^k` for `k≥3`, i.e. the summands `{e_p(ta+ua²)}` being
  Gaussian at 6th+ order — which is the open arithmetic itself. **Exchangeability/orbits do not
  supply it:** `|P|` is constant on the size-`s` dilation orbits, reducing the sample space to
  `|Ω|≈p^{3/2}`, but `𝔼_Ω[X^k]=M_k/s^k` is **unchanged** — orbits shrink the count, not the moments,
  and give no independence.
- **Measured tail (Job 3): Gaussian.** `Pr(X≥x)≈e^{−x}` cleanly to `x≈10–15`, extending as `p`
  grows; `M_k/(k!s^k)→1` for `k≤4` (`R_3/s³→6`, `R_4/s⁴→24`). **The needed `β>3` tail is
  empirically true with huge room** — the distributional statement is measured-true; only its proof
  is missing (as everywhere in this corpus).

---

## 1. Job 1 — the exact interpolation

**Layer-cake.** Since `|P|∈[0,s]`,
```
    R_3 = (1/p²) Σ_{t,u}|P|^6 = (1/p²) ∫_0^{|P|_max} 6τ^5 N(τ) dτ.
```
**The one moment we own.** `Σ_{t,u}|P|⁴=p²R_2` (`halasz_w2_proof.md` Step 3), so by Markov
```
    N(τ) ≤ p²·R_2/τ⁴ = p²(2s²−s)/τ⁴,   uniformly.                 (4th-moment / R_2-exact tail)
```
**The interpolation with a truncation `|P|_max=τ_max`.** Using `N(τ)≤min(p², p²R_2/τ⁴)` (crossover at
`τ_0=R_2^{1/4}=2^{1/4}√s`):
```
    R_3 ≤ ∫_0^{τ_0}6τ^5 dτ + ∫_{τ_0}^{τ_max} 6τ^5·R_2/τ⁴ dτ
        = τ_0^6 + 3R_2(τ_max²−τ_0²)  ≤  3R_2·τ_max²  =  6s²·τ_max²   (leading).
```
So **`R_3 ≤ 6s²·(max_{(t,u)≠0}|P|)²`** — the whole content is `τ_max²`:

| pointwise input `τ_max` | `R_3 ≤` | note |
|---|---|---|
| trivial `s` | `6s⁴` | `R_2` + Cauchy–Schwarz |
| **OSV `s^{26/27}=s^{0.963}`** | `6s^{3.93}` | matches `signed_skewness §4a` "pointwise gives s^{3.93}" |
| measured `≈s^{0.60}` (η≈0.20) | `6s^{3.20}` | still not `s³` |
| SRC `√s` | `6s³` | ✓ — but SRC is false (η<1/4) |

**The gap is exactly `s²τ_max²` vs `s³`.** Pointwise max control (even OSV, even the measured truth)
cannot close it — because the 4th-moment Markov `1/τ⁴` is too weak in the **bulk** `τ∈(√s, τ_max)`.

**The exact needed tail.** In mean-normalized `X=|P|²/s`, the 4th moment gives `Pr(X≥x)≤R_2/(s²x²)≈
2/x²` (a `β=2` tail). `𝔼[X³]=∫_0^∞3x²Pr(X≥x)dx` is `O(1)` iff `Pr(X≥x)` decays faster than `x^{−3}`:
```
    NEEDED:  N(λs) = #{(t,u): |P|² ≥ λs}  ≤  C·p²·φ(λ)   with   ∫_1^∞ 3λ²φ(λ)dλ = O(1),
```
- **polynomial `φ(λ)=λ^{−β}`, `β>3`** (`β=3` borderline log-divergent; `β≤3` fails);
- **sub-exponential `φ(λ)=e^{−cλ^α}`, ANY `α∈(0,1]`** (sufficient; `α=1` is the Gaussian truth);
- weakest clean input: **`R_4=O(s⁴)`** (`β=4`): then `N(τ)≤p²R_4/τ^8`, and the same layer-cake gives
  `R_3 ≤ s³ + 3R_4/s = O(s³)`. (Equivalently `R_3≤(R_2R_4)^{1/2}=O(s³)` by Cauchy–Schwarz.)

So: **subexponential `e^{−cλ^α}` (any `α`) is more than enough; the minimal is a `β>3` polynomial tail;
the 4th moment (`β=2`) is not.** The target as stated (`e^{−cλ}` up to `λ≈log p`) is the Gaussian form
and is comfortably sufficient.

---

## 2. Job 2 — the Halász tilt does not extend; the precise missing ingredient

**What the fixed-`w` tilt actually does.** `halasz_w2_proof.md` bounds the **signed** aggregate
`S=Σ_ξ∏_a|cos(2πξ·v_a/p)|` (`v_a=(a,a²)`) by: (Step 2) `∏|cos|≥e^{−λ} ⟹ |P(2ξ)|≥s−4λ` — a level set
at the **top** of the `|P|`-distribution (`τ≈s`); (Steps 3–4) 4th-moment Markov with `R_2`-exact +
layer-cake `S=∫#{g≥e^{−λ}}e^{−λ}dλ`. The layer-cake weight is **flat** (`e^{−λ}dλ`, `O(1)` mass), so
controlling the top via `R_2/τ⁴` at `τ≈s` suffices, giving `S=O(p²/s²)`. The load-bearing fact is
`R_2=2s²−s` being **diagonal-exact** (two power sums determine two points, Newton/Vieta,
`PowerSumRigidity.lean`).

**Why it stalls for `R_3`.** `R_3=(1/p²)∫6τ^5 N(τ)dτ` weights by `τ^5` — it emphasizes the **whole
bulk/tail**, not the top. The MGF/tilt formulation is transparent: `R_3=s³𝔼[X³]`, and exponential
tilting would bound `𝔼[e^{θX}]≤(1−θ)^{−1}` (the exponential-law MGF) `⟹ 𝔼[X^k]≤k!`. But
`𝔼[e^{θX}]=Σ_k θ^k M_k/(k!s^k)`, and while `M_1/s=1`, `M_2/(2s²)≈1` are known, the `k=3` term is
`M_3/(6s³)=R_3/(6s³)` — **the target itself**. So the tilt is **circular at `M_3`**: it requires the
moment it is trying to bound (or `R_4`, one higher and also not diagonal-exact).

> **Structural statement.** The Halász/layer-cake tilt closes exactly at the **diagonal-exact top
> moment** of the moment curve (`R_w` for the degree-`w` curve `v_a=(a,…,a^w)`; here `w=2`, top
> `=R_2`), yielding the flat-weighted `L¹` aggregate `S=O(p^w/s^w)`. `R_3` is the **first moment above
> the diagonal-exact ceiling** (three points, two power sums — under-determined, the surplus freedom is
> the arithmetic excess `E_arith`), and the route needs the next, non-diagonal-exact moment `R_4` —
> hence recursion `R_k⟸R_{k+1}`, never closure. This is the moment-side twin of `signed_skewness §4a`
> ("operator method vacuous at `√p`; `N_3≪D_3`").

**The exchangeability/orbit reformulation — and why it does not replace independence.** `|P|` is
constant on the twisted-dilation orbits `(t,u)↦(tγ,uγ²)`, `γ∈μ_s`, of size `s`; so
`N(τ)=s·N_Ω(τ)` on the orbit space `Ω`, `|Ω|≈p²/s=p^{3/2}`. But an exact computation gives
`𝔼_Ω[(|P|²/s)^k] = (1/|Ω|)Σ_ω(|P|²/s)^k = M_k/s^k` — **identical moments.** The orbit symmetry is a
*repetition* of values (each value `s` times), i.e. a reduction of the effective sample size from
`p²` to `p^{3/2}`, **not** a decomposition into independent coordinates. A tilt/Chernoff bound needs a
**product** MGF (`𝔼[e^{θΣξ_i}]=∏𝔼[e^{θξ_i}]`); exchangeability is strictly weaker than independence
and does not factorize the MGF (de Finetti gives a *mixture* of iid, not concentration, and only for
infinite sequences). The summands `e_p(ta+ua²)`, `a∈μ_s`, are **orthonormal** over uniform `(t,u)`
(`𝔼[e_p(t(a−b)+u(a²−b²))]=1_{a=b}`) — which forces `M_1,M_2` Gaussian (`R_2` exact) — but their
**6th-order joint moments (`R_3`) are exactly the open arithmetic** and are not implied by
orthonormality.

> **Precise missing ingredient.** The tilt/MGF requires sub-exponential moment growth
> `M_k ≤ k!·C^k s^k` for `k≥3` — equivalently the orthonormal summand system `{e_p(ta+ua²)}_{a∈μ_s}`
> being **Gaussian (diagonal-dominated) at 6th and higher order**. The orbit/exchangeability structure
> supplies orthonormality (2nd/4th order, already in hand) but **nothing at 6th order** — it changes
> `|Ω|`, not the `M_k`. So the tilt cannot be bootstrapped from what we own; it is circular at `R_3`.

---

## 3. Job 3 — the measured tail is Gaussian (exponential), with room

Full-grid, exact (`--tail`; moments and level sets over all `p²` points; complex-Gaussian model =
`|P|²∼Exp(mean s)` predicts `M_k=k!s^k` and `Pr(X≥x)=e^{−x}`).

**Moments `M_k/(k!s^k)` (→1 iff Gaussian):**

| p | s | k=1 | 2 | 3 | 4 | 5 | 6 | R_3/s³ | R_4/s⁴ |
|---|---|---|---|---|---|---|---|---|---|
| 929 | 32 | 1.000 | 0.984 | 0.954 | 0.953 | 1.197 | 2.61 | 5.72 | 22.9 |
| 4289 | 64 | 1.000 | 0.992 | 0.977 | 0.985 | 1.400 | 6.07 | 5.86 | 23.7 |
| 16001 | 128 | 1.000 | 0.996 | 0.990 | 1.022 | 2.085 | 24.8 | 5.94 | 24.5 |

`k≤4` converge to Gaussian (`R_3/s³→6`, `R_4/s⁴→24=4!`) as `p` grows; `k≥5` inflate from the single
extreme point `(t,u)=(0,0)` where `X=s` (measure `1/p²`, negligible for `R_3`).

**Tail `Pr(X≥x)` vs `e^{−x}` (ratio), p=16001:**

| x | 0.5 | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|
| Pr/e^{−x} | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | 0.96 | 0.98 | 0.89 | 0.90 | 0.83 |

**The tail is exponential `Pr(X≥x)≈e^{−x}` (the complex-Gaussian law), holding to `x≈10–15` and
extending as `p` grows** (at `p=929` it broke by `x≈8`; at `p=16001` clean to `x≈15`). The
`Pr(X≥x)·x³` integrand (`∝` contribution to `𝔼[X³]`) peaks at `x≈3` (`≈1.34`) and decays — `𝔼[X³]`
converges to `≈6`, driven by the bulk, not the tail. **The needed `β>3` tail (Job 1) holds
empirically with room to spare** (exponential is `β=∞`); the finite-size "break" is only the single
`(0,0)` point at `X=s`, which contributes `s^6/p²·1/p²·... = O(s²)` to `R_3` — the negligible `N_3`
annealed term.

---

## 4. Verdict & ledger

**Exact needed statement.** `#{(t,u):|P(t,u)|²≥λs} ≤ C·p²·φ(λ)` with `∫_1^∞3λ²φ(λ)dλ=O(1)` — i.e.
polynomial `λ^{−β}` (`β>3`), sub-exponential `e^{−cλ^α}` (any `α>0`), or exponential `e^{−cλ}` — for
`1≤λ≤s^{26/27}` (OSV cutoff). Weakest clean sufficient: `R_4=O(s⁴)`. The `R_2`-exact 4th moment alone
(`β=2`) only gives `R_3≤6s²τ_max²` = `s^{3.93}` with OSV.

**Tilt-extension verdict: NO.** The Halász/MGF tilt closes at the diagonal-exact top moment `R_2`
(giving the `L¹` aggregate `S=O(p²/s²)`); `R_3` is the first moment above it and needs `R_4`
(non-diagonal-exact) — circular. **Missing ingredient:** sub-exponential moment growth `M_k≤k!C^ks^k`
(`k≥3`) = 6th-order Gaussianity of the orthonormal summand system. **Exchangeability/orbits reduce the
sample space `p²→p^{3/2}` but leave `M_k` unchanged**, giving no independence and no tilt.

**Measured tail: Gaussian** (`Pr(X≥x)≈e^{−x}`, `R_3/s³→6`, `R_4/s⁴→24`) — the needed statement is
true with room; only the proof is missing.

| item | tag |
|---|---|
| `R_3 = (1/p²)∫6τ^5N(τ)dτ`; `R_2`-Markov `N(τ)≤p²R_2/τ⁴` ⟹ `R_3≤6s²τ_max²` | **[THM, rigorous]** |
| needed tail: `β>3` / subexp any `α` / `R_4=O(s⁴)`; `β=2` insufficient (→s^{3.93}) | **[THM, interpolation]** |
| Halász tilt closes at diagonal-exact `R_2`; `R_3` one above ⟹ circular (`⟸R_4`) | **[THM/structural]** |
| exchangeability/orbits: `𝔼_Ω[X^k]=M_k/s^k` unchanged ⟹ no independence, no tilt | **[THM, rigorous]** |
| missing ingredient = 6th-order Gaussianity `M_k≤k!C^ks^k` of `{e_p(ta+ua²)}` | **[identified]** |
| tail measured Gaussian `Pr(X≥x)≈e^{−x}`, extends with `p`; `R_3/s³→6`, `R_4/s⁴→24` | **[MEASURED, full grid]** |
| a proof of any `β>3` tail / `R_4=O(s⁴)` | **[OPEN / NOT FOUND]** |

**Honest scope.** Everything here is rigorous (interpolation, tilt-circularity, orbit-moment identity)
or exactly measured (tail). No new bound on `R_3` is proved: the tail is measured-Gaussian but its
proof needs a super-4th-moment input (`R_4=O(s⁴)`, itself `⟹` the prize), which no tilt/exchangeability
argument supplies — the obstruction is 6th-order Gaussianity, the same arithmetic excess that is open
throughout. The value delivered: the **exact** sufficient-tail family (`β>3`), the **precise**
tilt-failure diagnosis (first moment above the diagonal-exact ceiling; orbits ≠ independence), and the
**measured** confirmation that the needed tail holds with room.

*Artifacts:* `experiments/uline_energy.py --tail` (full-grid moments + level sets). Companions:
`halasz_w2_proof.md` (fixed-`w` tilt), `osv_missing_input_II.md` (OSV truncation),
`uline_energy_attempt.md` / `curvecount_eta_improvement.md` (energy, `η`-ceilings).
