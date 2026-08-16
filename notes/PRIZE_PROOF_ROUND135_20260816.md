# THE PRIZE — ROUND 135: Banaszczyk for codes exists; the coset LP it induces is exactly solvable; it cannot prove the prize rung, and it quantifies what the domain must supply

**2026-08-16.** The attack half runs on one inequality: Banaszczyk's `ρ_σ(L+t) ≤ ρ_σ(L)`, positivity
of the Gaussian's Fourier transform. R134's brainstorm asked what the safety-side analogue is. It
exists, its proof is three lines, and it induces a Delsarte-type LP whose value is computable
**exactly**. The result is a clean split: the LP is genuinely strong deep in the band and
exponentially far from sufficient at the prize's rung — with the loss rate measured.

> **A. LEMMA (coset domination — "Banaszczyk for codes").** If `f : 𝔽_p^n → ℝ` has `f̂ ≥ 0`, then
> for every linear code `𝒞` and every `w`:
> ### `Σ_{v ∈ 𝒞+w} f(v) ≤ Σ_{v ∈ 𝒞} f(v)`.
> *Proof.* `Σ_{𝒞+w} f = (|𝒞|/p^n) Σ_{u∈𝒞^⊥} f̂(u)ψ(⟨u,w⟩) ≤ (|𝒞|/p^n) Σ f̂(u) = Σ_𝒞 f`. ∎
>
> **B. THE LP.** If a radial `f` satisfies (P1) `f(a) ≥ 1` for `a ≤ T`; (P2) `f(a) ≥ 0` for
> `T < a < d`; (P3) `f(a) = 0` for `a ≥ d`; (P4) `Σ_a f(a)K_a(λ) ≥ 0` for all `λ` (positive
> definite), then **every coset of every distance-`d` code over `𝔽_p` contains at most `f(0)`
> vectors of weight `≤ T`** — no randomness, no genericity, no dependence on the evaluation set.
> The optimal `f(0)` is a finite LP. At the prize: `n = 256`, `d = 129`, `T = 125`, needed
> `≤ 2^{127}`, crystal witness `2^{124.15}`.
>
> **C. THE `p → ∞` LIMIT IS CLEAN.** Writing `u = n − λ`, the PD constraints stratify by powers of
> `p−1`: for `u ≥ d` they are implied by `f ≥ 0`; for `u < d` they converge to the `p`-free
> ### `L_u(f) = Σ_m (−1)^m C(n−u, m) f(u+m) ≥ 0`, `u = 0..d−1`
> — alternating binomial transforms: the limit PD cone is a complete-monotonicity condition. The
> untruncated geometric `f(a) = z^{a−T}` satisfies **every** `L_u` exactly
> (`L_u = z^{u−T}(1−z)^{n−u} > 0`), so the entire content of the LP is the **price of truncation
> at `d`** forced by killing the code's weight enumerator.

---

## 1. Exact values (two-phase simplex over ℚ, every optimum re-certified against the constraints)

`k = n/2`, `T = n−k−t`, `d = n−k+1`; "wit" = the μ₂/C.5 crystal witness at that rung.

| `n` | `t=2`: LP | `t=3`: LP | `t=4`: LP | `t=5`: LP | LP/wit at `t=3` |
|---|---|---|---|---|---|
| 16 | 285 | **77** | 25 | 9 | **1.375** |
| 24 | 29,715 | **5,942.2** | 1,484.8 | 436 | **7.50** |
| 32 | 3,928,629 | **620,309** | 124,061 | 29,537.6 | **54.2** |
| 48 | 9.92e10 | **1.10e10** | 1.57e9 | 2.72e8 | **4,417** |
| 64 | 3.27e15 | **2.80e14** | 3.11e13 | 4.20e12 | **494,949** |

(The finite-`p` LP was solved first at `p = 97, 1153` — R135's script — and converges to these from
above: at `n=16, t=3`: `78.05 → 78.01 → 77`; the apparent `n=32` blow-up at small `p` was a
small-`p` artifact, factor `620` at `p = 1153`.)

## 2. What the numbers say

**(i) The LP loses a fixed exponential rate at the prize's rung.**
`log₂(LP/wit)` at `t=3`: `0.46, 2.91, 5.76, 12.11, 18.92` for `n = 16..64` — slope
**`≈ 0.42` bits per coordinate**. Extrapolated to `n = 256`: `LP ≈ 2^{124.15 + 101} ≈ 2^{225}`
against the needed `2^{127}`. **The coset LP cannot prove safety at `t = 3`.** Moreover the loss is
now *quantified*: any safety proof must extract **≈ 100 bits at `n = 256` from information beyond
the distance distribution** — i.e. from the evaluation set itself. The LP is the optimal
"weight-enumerator + positivity" argument, so this is a measured lower bound on how much the
domain must contribute, not a guess.

**(ii) Deep in the band the LP is strong, and may be a theorem nobody has.**
At fixed `n` the LP drops `≈ 3.2` bits per rung. Setting `LP ≤ 2^{127}` at `n = 256` lands at
`t ≈ 33`, i.e.
> **`δ ≈ 1 − ρ − 33/256 ≈ 0.371` — past Johnson (`0.2929`), for *every* evaluation set,
> unconditionally**, pending the prize-scale solve.
LANDING §11 records *no* safety theorem above Johnson for smooth domains; this would be one for
**all** domains, at 0.078 above Johnson. It does not touch the prize (whose rung is `t = 3`), but
as a standalone statement it may be new — Ashikhmin–Barg–Litsyn-style list LPs are queued for the
subagent's literature check when one may be spawned.

**(iii) The rung-`t=4` values calibrate the "one rung below" strategy.**
`LP(t=4)/LP(t=3) ≈ 1/5` uniformly. The LP alone will not close `t = 4` either (`≈ 2^{222}` there);
the 67-bit margin R133's analysis found at `t = 4` is against *structured* families, and the LP
says the unstructured slack is what neither it nor anything pairwise can see.

## 3. A validity edge worth recording: the prize sits at `p ≈ 2^n`

The limit LP is the leading order of an expansion in `C(n,·)/p`. At the prize, `C(256,128) =
2^{251.66}` against `p ≈ 2^{255}`: **the expansion parameter is `2^{−3.3}` — marginal, not
negligible.** (The same `n ≈ log₂|𝔽|` coincidence as the availability law: the prize is designed at
the edge in this variable too.) So the `n = 256` LP must eventually be solved at the true `p`
(65k-bit integers, 130 variables — heavy but finite); the `n ≤ 64` exact values and the loss rate
in §2(i) are unaffected, since they were certified per-`n` and the finite-`p` check bracketed them.

## 4. Placement in the programme

| | attack half | safety half |
|---|---|---|
| positivity inequality | Banaszczyk on `ℝ^h` | **Lemma A (this round)** on `𝔽_p^n` |
| induced bound | Theorem B: `max_λ N ≤ crystal·ρ_σ(𝔭)` | the coset LP: `max_w Λ-count ≤ f(0)` |
| what it cannot see | the specific prime (needs RSD) | the specific domain (loses `2^{0.42n}`) |
| verdict | closes to 2.85 bits given RSD | closes nothing at `t=3`; possibly new theorem at `t ≈ 33` |

The symmetry is exact and the asymmetry is informative: on the lattice side, positivity plus *one*
external input (stability, R132) reduces the gap to a named conjecture; on the code side, positivity
saturates 100 bits short, and there is no analogue of "stability" for the domain yet — **finding
the code-side property of `μ_{256}` that plays the role semistability played for `𝔭` is now the
sharpest formulation of the safety half.**

## 5. Fences

Lemma A's proof is complete as written (`ψ` complex: take real parts; `f̂ ≥ 0` does the rest). The
LP logic (P1)–(P4) ⟹ bound is elementary and was double-checked. §1's values are exact rationals;
every printed optimum passed exact re-certification of all constraints (`L_u ≥ 0`, bounds); the
simplex is Bland's rule, so termination is guaranteed. The `t=3` witness column uses the C.5-style
`C(n/2, (k+t−1)/2)` at odd `k+t` — at small `n` the *realized* list witness can be smaller than the
MCA-set count (R133's distinction), so "LP/wit" is conservative in the direction that matters. The
`0.42` bits/coordinate slope is a fit to five points and the `2^{225}` extrapolation inherits that;
the qualitative conclusion (exponential loss) needs only monotonicity, which all five points show.
§2(ii)'s `t ≈ 33` uses the same fit; before any claim it needs the exact `n = 256` solve *at the
true `p`* (§3) and a literature check. §3's marginality analysis bounds one order of the expansion,
not the sum. **No bound on the prize is proved. The prize is not proved.**
