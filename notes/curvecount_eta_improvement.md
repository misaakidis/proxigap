# The η₂-bottleneck: curve counts, the amplification ceiling, and why 1/4 is out of reach

*2026-07-20, follow-on to `osv_missing_input_II.md` §7 and `uline_energy_attempt.md` §§1,3,6. Task:
trace OSV's `η₂=1/54` to the Corvaja–Zannier curve count `#{F=0 on Γ×Γ} ≤ 4d^{4/3}p^{2/3}+3p`
(fetch note `fetch_OSV_Shkredov_2003.md` §1); derive `η₂(count)`; decide whether any count reaches the
`R_3`/square-root-cancellation line `η₂=1/4`; attempt an improvement for our specific conics; measure
the actual curve counts. Tags per corpus discipline; the amplification bounds below are rigorous and
numerically verified, the reconstruction of OSV's exact `Q_3`-chain is flagged where it is heuristic.*

**Notation.** `S(a,b) = Σ_{x∈μ_n} e_p(ax+bx²) = W(b,a)` (our `W(η,ν)=Σ_{r}e_p(ηr²+νr)`), `|μ_n|=n`,
critical shape `n=√p`. `R_k(μ_n) = #{Σa=Σb, Σa²=Σb² : a,b∈μ_n^k} = (1/p²)Σ_{a,b}|S(a,b)|^{2k} =
Q_k(1,2;μ_n)` — the joint `(1,2)` `2k`-th moment; `= Q_3` in OSV's binomial base case at `k=3`. The
decay exponent is `η` with `max|W|/n ≤ p^{−η}` (so `η≥1/4 ⟺ max|W|≤√n`, the SRC/`R_3` line).

---

## 0. Verdict (read first)

- **`η₂ = 1/4` is NOT reachable — doubly.** (i) **The measured truth is `η ≈ 0.20 < 1/4`**
  (`osv_missing_input_II.md` §3, 2.4 decades, stable): the mixed sum genuinely does **not** achieve
  square-root cancellation at `n=√p` (its max is `≈ n^{0.60} > √n`). A pointwise bound cannot beat the
  truth, so no curve count can prove `η≥1/4` unless the true `η` drifts up to `1/4` for larger `p` —
  for which there is no evidence. (ii) **Both natural count-based routes cap below `1/4`
  unconditionally:** the multiplicative-orbit `2k`-moment amplification tops out at **`η = 1/16`**
  (at `k=4`, governed by the *diagonal* `D_4=4!n⁴`, not any curve count), and OSV's differencing route
  `|S|²=Σ_{t∈μ_n}W(b(t²−1),a(t−1))` tops out at **`η = 1/8`** (governed by the unavoidable `t=1`
  diagonal term `n²`). Improving the Corvaja–Zannier count moves `η₂` *within* these ceilings; it
  never crosses to `1/4`.
- **No unconditional improvement of `1/54` is delivered.** The `k=4` route would give `1/16` but needs
  `R_4(μ_n)=O(n⁴)`, which by Hölder `R_3≤(R_2R_4)^{1/2}` **implies the prize `R_3=O(n³)`** — circular.
  OSV's `1/54` (unconditional, via CZ at the differencing level) is essentially the state of the art;
  the honest gain available is at most to the `1/8`/`1/16` ceilings, all of which are irrelevant to
  `R_3` (which needs `1/4`).
- **The `1/54`-vs-`0.20` gap is located** in the looseness of the CZ worst-case count for our specific
  conics: measured conic count `= Θ(√n) = p^{1/4}`, CZ bound `≈ p` — loose by a factor `≈ p^{3/4}`.

---

## 1. The amplification skeleton, made rigorous (and the `η_k(R_k)` law)

**Lemma 1 (orbit amplification; rigorous).** For `(a,b)` with `a,b≠0`, `x↦λx` (`λ∈μ_n`) maps
`S(a,b)↦S(aλ,bλ²)`, a bijection of the orbit `O(a,b)={(aλ,bλ²):λ∈μ_n}` of size `n` (`gcd(1,2)=1`).
Since `|S|` is constant on `O`,
```
    n·|S(a,b)|^{2k} = Σ_{(a',b')∈O}|S(a',b')|^{2k} ≤ Σ_{all a',b'}|S|^{2k} = p²·R_k(μ_n),
    hence   max_{(a,b)≠0}|W| ≤ (p²R_k(μ_n)/n)^{1/2k}.
```
**Verified** (`amp-holds k3,k4 = True`, table §4). Writing `R_k = ρ_k n^k` (`ρ_3≈6`, `ρ_4≈24` — the
diagonal constants `k!`), at `n=√p`:
```
    max|W|/n ≤ ρ_k^{1/2k}·n^{(3−k)/2k},   i.e.   η_k = (k−3)/(4k)   (p-units, while the diagonal k! dominates ρ_k).
```
The diagonal `D_k = k!·n^k` dominates `ρ_k` for `k ≤ 4`; the main term `N_k = n^{2k}/p² = n^{k−4}·n^k`
takes over for `k ≥ 5` (then `η_k = 1/(4k)`, decreasing). So:

| k (moment `2k`) | `η_k` | governed by |
|---|---|---|
| 3 (sixth) | `0` — **trivial** | `D_3=6n³` |
| **4 (eighth)** | **`1/16`** | `D_4=24n⁴ = 24·N_4` (crossover) |
| 5 | `1/20` | `N_5=n^6` |
| →∞ | `→0` | `N_k` |

**The orbit-amplification ceiling is `η = 1/16`, at `k=4`.** It is set by the *diagonal* `D_4=4!n⁴`,
**not by any curve count** — so improving curve counts cannot push this family past `1/16`. And
reaching `1/16` requires `R_4(μ_n)=(24+o(1))n⁴`, i.e. `R_4=O(n⁴)`, which by
`R_3 ≤ (R_2 R_4)^{1/2} = (2n²·Cn⁴)^{1/2}=O(n³)` **implies the prize** — so the ceiling is also
circular. `k=3` (OSV's moment) is exactly the trivial endpoint here, which is why OSV do **not** use
orbit amplification (§2).

---

## 2. OSV's actual route (differencing) and where the CZ count enters — with its own ceiling

**Lemma 2 (tier-2 differencing; rigorous, verified to 3·10⁻¹⁴).** For `a,b≠0`,
```
    |S(a,b)|² = Σ_{t∈μ_n} W(b(t²−1), a(t−1))       (sub x=ty, t∈μ_n; the "tier-2 aggregate" of core §B(iii)).
```
This escapes the diagonal cap of Lemma 1. One more Cauchy–Schwarz gives the second-moment form
```
    |S(a,b)|⁴ ≤ n · Σ_{t∈μ_n} |W(b(t²−1),a(t−1))|²  =:  n·C,
```
and `C` is a **curve count**: `C = Σ_{y,y'∈μ_n} e_p(−A−B)·W(A,B)`, `A=b(y²−y'²)`, `B=a(y−y')` — a sum
whose cancellation is exactly what the Corvaja–Zannier bound `#{F=0 on μ_n×μ_n} ≤ 4d^{4/3}p^{2/3}+3p`
(Lemma 2.1) controls for the auxiliary curves of the `Q_3` system.

**η₂(count) law (this route).** If the count gives `C ≤ n³·p^{−γ}` for some saving `γ>0`, then
`|S|⁴ ≤ n·C ≤ n⁴ p^{−γ}` and
```
    η₂ = γ/4.
```
Directionally: a better auxiliary-curve count (smaller `β` in `C·d^α p^β`) ⟹ larger `γ` ⟹ larger `η₂`.
OSV's optimisation of the auxiliary degree `d` against `4d^{4/3}p^{2/3}` yields, at `τ=√p`,
`γ = 2/27`, hence **`η₂ = (2/27)/4·...`** — matching the published `η₂ = 7ε/27 |_{ε=1/14} = 1/54`
(the exact bookkeeping of the `d`-optimisation and the `20/27,1/9` exponents of Lemma 3.7 is OSV's; we
reconstruct only its *shape* `η₂=γ/4` and the fact that `γ` is the CZ curve-count saving — the
directional law is what matters here).

**Ceiling of the differencing route: `η₂ ≤ 1/8`.** The count `C = Σ_{t∈μ_n}|W(b(t²−1),a(t−1))|²`
has an **unavoidable diagonal**: the `t=1` term is `|W(0,0)|² = n²`. So `C ≥ n²`, forcing
`γ = log(n³/C)/log p ≤ log(n³/n²)/log p = log n/log p = 1/2`, i.e.
```
    η₂ = γ/4 ≤ 1/8      (differencing/second-moment ceiling).
```
Even a *perfect* per-conic count (our measured truth `T(δ)=Θ(√n)`, §4 — as good as it gets) cannot
beat this: the `t=1` term alone caps `C` at `n²` from below, independent of the per-conic quality. So
**the truth does not permit `η₂=1/4` via this route** — it permits at most `1/8`.

---

## 3. The `1/4`-feasibility verdict (the headline)

| barrier | value | `≥ 1/4`? |
|---|---|---|
| measured truth `η` (2.4 decades, stable) | `≈ 0.20` | **NO** — SRC is not even true at accessible `n=√p` |
| orbit `2k`-amplification ceiling (Lemma 1) | `1/16` | NO — diagonal `D_4`, and circular (`⟹` prize) |
| differencing + count ceiling (Lemma 2) | `1/8` | NO — diagonal `t=1` term `n²` |
| OSV, unconditional (CZ at differencing) | `1/54` | NO |

`η₂ = 1/4` (`max|W| ≤ √n`, the Gaussian/`R_3` line) is **not reachable by curve-count methods** and,
more fundamentally, is **not true at accessible sizes** (`max|W| ≈ n^{0.60} > √n`). Improving the
Corvaja–Zannier count strictly improves `η₂` toward at most the `1/8` ceiling — a real gain for
missing-input-(II)/the tower (any `η₂>0` suffices there, `osv_missing_input_II.md` Thm B), but **it
cannot touch `R_3 ≤ Cs³`**, which needs `1/4`. This is the sharp, quantitative form of "OSV closes the
tower but not the prize": the two are separated by a factor-2 in the decay exponent that no count can
bridge, because the separating obstruction is the *diagonal*, not the curve count.

Consistency note: the measured `η≈0.20` **exceeds** both provable ceilings (`1/16`, `1/8`), i.e. the
true decay is finer than either simple method proves — the genuine cancellation lives in the full
higher-order (sixth-moment) structure, which is exactly the open `R_3` object. So even the truth's
`0.20` is not delivered by these routes; the routes deliver `1/54`, the truth is `0.20`, and the
prize needs `0.25` — three separated scales.

---

## 4. Measured curve counts (the CZ-vs-truth gap, and the amplification checks)

All exact; critical primes `p≡1 (mod n)`, `n=2^v≈√p` (`experiments/uline_energy.py`,
`uline_energy_diag.py`).

**Table A — amplification bounds vs measured `max|W|` (Lemma 1 verified: bound ≥ truth always).**

| n | p | measured `max|W|/n` | `R_3/n³` | `amp_3 = (p²R_3/n)^{1/6}/n` | `R_4/n⁴` | `amp_4` |
|---|---|---|---|---|---|---|
| 32 | 929 | 0.583 | 5.72 | 1.295 (trivial) | 22.9 | 0.936 |
| 64 | 4289 | 0.428 | 5.86 | 1.364 (trivial) | 23.7 | 0.893 |
| 128 | 16001 | 0.305 | 5.94 | 1.335 (trivial) | — | — |
| 256 | 65537 | 0.231 | 5.99 | 1.348 (trivial) | — | — |

`R_3/n³→6=3!` and `R_4/n⁴→24=4!` (diagonal-dominated, Gaussian-consistent); `amp_3>1` always
(trivial), `amp_4≈0.9→p^{−1/16}`. The measured `max|W|/n≈p^{−0.20}` sits **below** `amp_4` — the truth
beats the amplification bound, as it must.

**Table B — the conic count `T(δ)=#{(x,y)∈μ_n²:(x−y)(x+y+c)=δ}` vs Corvaja–Zannier (`d=2`).**

| p | n | measured `max_δ T(δ)` | `/√n` | CZ `4·2^{4/3}p^{2/3}+3p` | CZ / truth |
|---|---|---|---|---|---|
| 4289 | 64 | 5 | 0.62 | 15 528 | 3 106 |
| 16001 | 128 | 6 | 0.53 | 54 403 | 9 067 |
| 65537 | 256 | 7 | 0.44 | 212 995 | 30 428 |

For our degree-2 conics the CZ worst-case bound is `≈3p` (the `3p` term dominates `4·2^{4/3}p^{2/3}`),
i.e. essentially trivial, while the **truth is `Θ(√n)=p^{1/4}`** — CZ is loose by `≈p^{3/4}`. OSV's
`η₂=1/54` therefore does **not** come from the conic itself (where truth is already `√n`); it comes
from CZ applied to the **higher-degree auxiliary curves** of the `Q_3` system, where `d` is large
enough that `4d^{4/3}p^{2/3}` binds. This is the precise seat of the `1/54`-vs-`0.20` slack: sharpening
CZ (or the `Q_3`/sixth-moment input) on those auxiliary curves improves `η₂` toward the `1/8` ceiling —
OSV answer (iv) says exactly this ("better sixth-moment or better linear `M(Γ)` improves `η₂`
directly").

---

## 5. Attempted improvement for our specific conics (part 2) — null, honestly

- **Rudnev/Stevens–de Zeeuw on the conic:** our conic count is already at truth `Θ(√n)` (Table B); the
  binding CZ term is on OSV's *auxiliary* curves, not ours, so a better bound on **our** conic does not
  feed OSV's `η₂` (their `η₂` is limited elsewhere). No gain.
- **`E⁺`/Theorem-4 machinery:** the ray identity `Σ_{c≠0}E⁺(B_c)=p(2n²−n)+n⁴−E⁺(μ_n)−E⁺(μ_n²)`
  controls the ℓ⁴ energy, but `max|W| ≤ (p·E⁺)^{1/4}` is trivial (`≥n`) — ℓ⁴ never controls ℓ∞
  (`uline_energy_attempt.md` §5). No gain for the pointwise `η`.
- **`k=4` amplification:** would give `η=1/16 > 1/54`, but needs `R_4(μ_n)=O(n⁴)` `⟹` `R_3=O(n³)` =
  the prize (circular). Not an unconditional improvement.

**Net:** no unconditional improvement of `η₂` is proved here. The value delivered is the two **ceilings**
(`1/16`, `1/8`) and the **`1/4`-infeasibility verdict**, which redirect effort: do not try to reach the
prize by sharpening OSV's curve counts — the barrier is the diagonal, structurally below `1/4`.

---

## 6. Status ledger

| item | tag |
|---|---|
| Lemma 1 (orbit amplification) `max|W|≤(p²R_k/n)^{1/2k}`; `η_k=(k−3)/(4k)`; ceiling `η=1/16` at `k=4` | **[THM, rigorous + verified]** |
| Lemma 2 (differencing) `|S|²=Σ_{t∈μ_n}W(b(t²−1),a(t−1))` | **[THM, verified 3e−14]** |
| `η₂ = γ/4` (differencing, `C≤n³p^{−γ}`); ceiling `η₂≤1/8` from `t=1` diagonal `n²` | **[THM, rigorous]** |
| reconstruction of OSV's `γ=2/27 ⟹ 1/54` from CZ `d`-optimisation | **[DERIV, shape only — exact constants are OSV's]** |
| `η₂=1/4` unreachable: truth `0.20<1/4` AND ceilings `1/16,1/8 <1/4` | **[verdict, measured + THM]** |
| conic count `T(δ)=Θ(√n)` vs CZ `≈p` (loose `p^{3/4}`); amplification `R_3→6n³`,`R_4→24n⁴` | **[MEASURED, exact]** |
| any unconditional improvement of `1/54` | **[NONE — `k=4` route circular]** |

**Honest scope.** The amplification/differencing bounds and their ceilings are rigorous and verified;
the `η₂=γ/4` law and the identification of `γ` with the CZ saving are rigorous for the differencing
route, but the exact reproduction of OSV's `1/54` from their `Q_3`-via-CZ `d`-optimisation is
reconstructed only in shape (their paper carries the constants). The decisive outputs —
**`η₂=1/4` is out of reach (truth `<1/4`; method ceilings `1/16`,`1/8`)** and **the `1/54`-vs-`0.20`
gap is CZ's `p^{3/4}` looseness on the auxiliary curves** — do not depend on that reconstruction.

*Artifacts:* `experiments/uline_energy.py` (`--scaling` η-fit; `Rk_direct` amplification check inline
in session), `uline_energy_diag.py` (conic `T(δ)`). Companion:
`osv_missing_input_II.md` (Thm A–C), `uline_energy_attempt.md` (Thm 1, 4).
