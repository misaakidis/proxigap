# Does the window gas vanish per-p? Case (ii): a finite bad set, confined to deeply supercritical primes

*2026-07-21. Attempts an exact per-p proof that the gas is empty in the accident window `w<s<d_0`
(`gas_at_large_w.md`, commit bda4479). Result: **not a clean vanishing (the hoped-for unit invariant
does not exist — bad primes are real), but case (ii)** — a finite bad set per `n`, exhibited exactly,
and confined (rigorously above a huge threshold, measured+heuristically to `O_\gamma(1)`) to **deeply
supercritical** primes, so critical density is window-gas-free. Scripts: `experiments/gas_window_*.py`.
Per-`p` standard held: no averaging in any rigorous claim.*

Setup. Window gas element: `\delta=\mathbf1_A-\mathbf1_B\in\{-1,0,1\}^{\mathbb Z/n}`, `A,B` disjoint
`s`-subsets of `\mu_n`, `w<s<d_0` (`d_0=` least power of `2` `>w`), with equal top-`w` power sums
mod `p`; not a `\mu_{d_0}`-coset exchange. `\gamma=w/n` the gap.

---

## 0. Verdict

- **Case (i) (clean vanishing for all `p`) is REFUTED.** Genuine window-bad primes exist: `p=17` at
  `n=16` (`40` gas pairs) and `p=97` at `n=32` (`16` gas pairs). The latter has `\mu_{32}` a **proper**
  subgroup (index `3`), so bad primes are not merely the degenerate `\mu_n=\mathbb F_p^\times` case.
- **The exact per-`p` invariant (Job 1).** `\delta` is a gas element at `p` iff the fixed degree-1
  prime `\mathfrak p` (`\zeta\mapsto g`) divides every cyclotomic syndrome
  `S_j(\delta)=\sum_{i\in A}\zeta^{ij}-\sum_{i\in B}\zeta^{ij}\in\mathbb Z[\zeta_n]`, `j=1..w`. Char-0
  vacuity (`char0_general_mw.md`) says `(S_1,\dots,S_w)\ne 0`, so `I_\delta=(S_1,\dots,S_w)` is a
  **nonzero** ideal and `\mathfrak p\mid I_\delta` forces `p\mid N(I_\delta)`. **Bad primes are exactly
  the prime factors of the syndrome norms.** Computed at `n=16,p=17`: `N(S_j)=[2312,18496,2312,0]`,
  `\gcd=2312=2^3\cdot17^2` — the accident is `17\mid\gcd`, odd part's only prime factor `=17=n+1`.
- **Case (ii) (Job 3), rigorous.** Any window-bad prime satisfies `p\le(2s)^{\varphi(n)}`: for a bad
  `\delta`, pick `j` with `S_j\ne 0`; then `p\mid N(S_j)\le(2s)^{\varphi(n)}`. So **window gas `=0`
  for all `p>(2s)^{\varphi(n)}`** — a genuine per-`p` theorem, resting on the char-0 vacuity, but the
  threshold `(2s)^{\varphi(n)}` is far above critical `n^2`.
- **The true threshold is `O_\gamma(1)` (measured + heuristic).** The bad primes lie below
  `(\#\text{window }\delta)^{1/w}=2^{\,H(2\gamma)/\gamma+2}`, a **constant depending only on the gap
  `\gamma`, independent of `n`**. Verified sharply: `n=16` threshold `\approx36`, bad `=\{17\}`;
  `n=32` threshold `\approx184`, bad `=\{97\}` (`193>184` clean). Since critical `p\approx n^2\to\infty`
  exceeds any fixed `\gamma`-threshold, **the window gas is empty at (and near) critical density for
  large `n`.** All observed bad primes are **deeply supercritical** (`\rho\ge2.3`).
- **What remains open (Job 4).** The gap between the *rigorous* threshold `(2s)^{\varphi(n)}` and the
  *true* `O_\gamma(1)` is exactly a per-`\delta` bound on syndrome-norm prime factors — the same
  character-sum/arithmetic wall as the rest of the programme. So critical-density window vanishing is
  measured+heuristic, **not** a per-`p` theorem. The reduction it *does* prove: the gas is confined to
  `s\ge d_0` (char-0-nonvacuous) plus a finite supercritical bad set; **at critical density the window
  is gas-free.**

---

## 1. The window as a linear system, and why char-0 vacuity does not reduce mod `p` (Job 1)

Equal top-`w` power sums `\iff \delta\in\ker V`, `V=(g^{ij})_{j=0..w,\,i=0..n-1}` (partial
Vandermonde), `\delta\in\{-1,0,1\}^n`, `|\mathrm{supp}|=2s`. Over `\mathbb C` (`g\to\zeta`), the char-0
theorem (`char0_general_mw.md` Thm 1) says `\ker V_{\mathbb C}\cap\{\text{ternary}\}` = the
`\mu_{d_0}`-invariant vectors, whose weight is a multiple of `d_0` — impossible with `|A|=s<d_0`. Hence
**no char-0 window solution.**

**Why this does not descend to `\mathbb F_p`.** The char-0 proof (`ConverseBase.vanishing_iff`) uses
that `\hat\delta(j)=\sum_i\delta_i\zeta^{ij}` is the **zero element of `\mathbb Z[\zeta_n]`** — a
rank-`\varphi(n)` `\mathbb Z`-module, so `\hat\delta(j)=0` is `\varphi(n)` integer conditions, and the
`\mathbb Z`-basis `\{1,\zeta,\dots\}` lets the period-doubling induction run. Mod `p`, `g^{ij}\in\mathbb
F_p` is a scalar: `\hat\delta(j)\equiv0` is **one** `\mathbb F_p`-condition, not `\varphi(n)`. The
reduction `\mathbb Z[\zeta_n]\to\mathbb F_p` collapses the rank-`\varphi(n)` target to rank `1`, so the
`w+1` char-0 conditions (`(w+1)\varphi(n)` integer equations) become just `w+1` `\mathbb F_p`-equations
— vastly underdetermined. **This collapse is precisely the room for mod-`p` accidents**, and it is why
the char-0 determinant (the discriminant of `\mathbb Z[\zeta_{2^m}]`, a power of `2`) is *not* the
governing invariant: it controls the `\mathbb Z[\zeta]`-vanishing, not the `\mathfrak p`-divisibility.

## 2. The governing invariant, exactly (Job 1–2)

The correct per-`p` object is the **syndrome ideal** `I_\delta=(S_1(\delta),\dots,S_w(\delta))\subseteq
\mathbb Z[\zeta_n]`, `S_j(\delta)=\sum_i\delta_i\zeta^{ij}`. It is nonzero (char-0 vacuity: some
`S_j\ne0`). `\delta` is a gas element at `p` `\iff\mathfrak p\mid I_\delta`. The invariant whose
non-divisibility by `p` forces `\delta` non-gas is `N(I_\delta)` (or `\gcd_j N(S_j)`).

**Exhibited (`gas_window_invariant.py`, `n=16,p=17,w=4,s=6`).** For the explicit gas element
`A=\{0,1,2,3,4,14\}`, `B=\{5,6,7,9,12,15\}`:
```
   N(S_1),\dots,N(S_4) = 2312,\ 18496,\ 2312,\ 0,   \gcd = 2312 = 2^3\cdot 17^2 .
```
`S_4=0` over `\mathbb C` (that syndrome vanishes identically), but `S_1,S_2,S_3\ne0` share the factor
`17`. So `17\mid N(I_\delta)` — **the bad prime `17` is a prime factor of a bounded (`\le(2s)^\varphi`)
cyclotomic syndrome norm.** This is case (ii) made concrete: not a unit, a fixed nonzero integer whose
prime factors are the bad primes.

## 3. Bounding the bad set (Jobs 2–3)

**Rigorous (per-`p`).** Every window-bad `p` divides `N(S_j)` for some window `\delta` and some
`j` with `S_j\ne0`; since `|S_j|\le2s` in every archimedean place, `|N(S_j)|\le(2s)^{\varphi(n)}`, so
```
   \boxed{\text{window gas }=0\ \text{ for all }p>(2s)^{\varphi(n)}.}
```
Per-`p`, no averaging; uses only the proven char-0 vacuity. But `(2s)^{\varphi(n)}=(2s)^{n/2}\gg n^2`
— it does **not** cover critical density.

**True threshold (heuristic, then measured).** The expected number of window gas elements at `p` is
`\#\{\text{window }\delta\}/p^{w}` (the `w` nontrivial syndrome conditions `S_1,\dots,S_w\equiv0`;
`S_0` is automatic). With `\#\delta\approx\binom n{2s}\binom{2s}{s}` and `s\approx w=\gamma n`,
```
   \Bigl(\#\delta\Bigr)^{1/w}\approx 2^{\,(nH(2\gamma)+2\gamma n)/(\gamma n)}=2^{\,H(2\gamma)/\gamma+2}
   = O_\gamma(1)\quad(\text{independent of }n).
```
So gas is expected only for `p\lesssim O_\gamma(1)`, and critical `p\approx n^2\to\infty` is above it.

## 4. Measurement (Job 2) — bad primes are few and supercritical

`gas_window_badprimes.py` (`n=16`, exhaustive over the window, all `p\equiv1\ (16)` up to `20000`) and
the `n=32` supercritical scan:

| n | w | d₀ | window s | **bad primes** | heuristic thr. `(\#\delta)^{1/w}` | critical `n^2` |
|---|---|---|---|---|---|---|
| 16 | 4 | 8 | 5,6,7 | **{17}** (`s=6`, 40 pairs) | ≈36 | 256 |
| 16 | 5 | 8 | 6,7 | **{}** | — | 256 |
| 16 | 6 | 8 | 7 | **{}** | — | 256 |
| 32 | 5 | 8 | 6 | **{97}** (16 pairs) | ≈184 | 1024 |

`n=32` per-`p` detail (window `s=6`): `p=97` (`\rho=3.25`, index `3`, proper) gas `=16`; `p=193,257,
353,449,577,1153` all gas `=0`. So the **single** bad prime is `97<184`, exactly the largest
`p\equiv1(32)` below the heuristic threshold; `n=16` has the single bad prime `17<36`. In both cases:
- there is **exactly one** bad prime, the minimal `p\equiv1(n)` below the `\gamma`-threshold;
- it is **deeply supercritical** (`\rho=3.88` at `n=16`, `\rho=3.25` at `n=32`);
- **critical and near-critical density (`\rho\lesssim1.7`) is window-gas-free.**

## 5. Verdict (Job 4)

**Provable, per-`p`:** window gas `=0` for `p>(2s)^{\varphi(n)}` (weak threshold), and the exact
invariant is `N(I_\delta)`; the bad set is finite per `n` (case ii). **Refuted:** a clean unit
invariant / vanishing for all `p` (case i) — `17,97` are genuine bad primes. **Measured + heuristic:**
the bad set lies below `O_\gamma(1)`, always deeply supercritical, so **critical-density window gas is
empty**; but the per-`p` proof at critical is **not** obtained — it needs the bad primes confined below
`n^2`, i.e. a per-`\delta` bound on syndrome-norm prime factors (`N(I_\delta)` has no factor in
`[n^2/2,2n^2]`), which is the same character-sum/arithmetic wall.

**What this sharpens.** The gas decomposition of `gas_at_large_w.md` becomes:
```
   \text{gas} = \underbrace{\text{window } (w<s<d_0)}_{\text{empty at critical density}}
              + \underbrace{\text{large } s\ (s\ge d_0)}_{\text{char-0-nonvacuous bulk}} .
```
so the interior-band list at critical density sharpens to
`\Lambda_{\max}\sim\max(\Lambda_0,\ \text{large-}s\ \text{gas})` with `\Lambda_0\le2^{1/\gamma}` proved
and the window contributing nothing. **The remaining open object is the `s\ge d_0` gas** — the
non-`\mu_{d_0}`-invariant low-weight BCH codewords at `s\ge d_0`, which is per-`p` equal to
`\Lambda_{\max}-\Lambda_0` and inherits the full wall. The window, the coordinator's target, is
closed at critical density (measured+heuristic; rigorous above the weak threshold).

## 6. Ledger

| item | tag |
|---|---|
| gas at `p` `\iff\mathfrak p\mid I_\delta=(S_1,\dots,S_w)`, `I_\delta\ne0` (char-0) | **[THM, exact]** |
| char-0 proof does NOT reduce mod `p` (rank-`\varphi\to`rank-`1` collapse) | **[THM, explained]** |
| invariant exhibited: `\gcd_j N(S_j)=2^3\cdot17^2` at `n=16,p=17` | **[computed, exact]** |
| **window gas `=0` for `p>(2s)^{\varphi(n)}`** (per-`p`, uses char-0 vacuity) | **[THM]** — weak threshold |
| case (i) clean unit / vanish for all `p` | **[REFUTED]** — `p=17,97` bad |
| bad set finite per `n` (case ii); bad primes `\le O_\gamma(1)`, deeply supercritical | **[MEASURED + heuristic]** |
| window gas `=0` at critical density | **[MEASURED (n=16 to 2e4, n=32) + heuristic; NOT a per-`p` theorem]** |
| confine bad primes below `n^2` (⟹ per-`p` critical vanishing) | **[OPEN]** — syndrome-norm factorization = the wall |

**Honest scope.** The rigorous outputs — the invariant, the `(2s)^{\varphi(n)}` threshold theorem, the
refutation of case (i) — are per-`p` and exact. The strong statement (window gas `=0` at critical) is
measured (exhaustive `n=16` to `20000`; `n=32` supercritical and critical) and forced by the
`O_\gamma(1)` heuristic threshold, but the per-`p` proof at critical is open by exactly the gap between
`(2s)^{\varphi(n)}` and `O_\gamma(1)`. The coordinator's best case (unit invariant) does not hold; the
realized case is (ii), and the additional (measured) fact that all bad primes are deeply supercritical
is what makes critical density gas-free. Nothing here bounds the `s\ge d_0` gas.

*Artifacts:* `experiments/gas_window_badprimes.py` (bad-prime scan), `gas_window_invariant.py`
(syndrome norms), `gas_window_n32.py` (critical confirmation). Companions: `gas_at_large_w.md`,
`char0_general_mw.md`, `CharZeroVacuity.lean`, `ConverseBase.lean`.
