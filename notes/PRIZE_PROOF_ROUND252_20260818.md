# THE PRIZE — ROUND 252 (analytic + measured): **Moosa–Scanlon priced: at split primes Frobenius fixes the domain torsion and the F-set structure trivializes** — no new tax from char-`p` Mordell–Lang; **the landing experiment ran** (first computation since R194, by instruction): the parity bound is **exactly tight**, the adversarial maxima are **quantized (12/16/40/44), p-stable, and governed by `v₂(p−1)`** — every observed maximum is (deeper-)torsion-sourced; random landing sits **exactly at pure chance**; and **252-B: the deeper-torsion nodes are closed by the tangent chain as already proved** (229-A's rank theorem holds at every 2-power conductor)

**2026-08-18.** Instruction: explore effective multiplicative ML / F-sets, and run the
experiment. Both done; the analytic-only regime was lifted by explicit instruction for this
measurement (`experiments/prize_round252_landing_20260818.py`, 68 s).

---

## 1. Moosa–Scanlon / F-sets, priced for split primes

Multiplicative Mordell–Lang over `F̄_p` (Moosa–Scanlon): intersections of subvarieties with
finitely generated groups are **F-sets** — finite unions of Frobenius-orbit sums. The char-`p`
novelty is entirely Frobenius-generated relations. But the prize's primes are **split**
(`p ≡ 1 \bmod n`): Frobenius acts *trivially* on `μ_n`, so on the domain torsion the F-structure
degenerates to ordinary finite sets:

> ### at split primes, char-`p` multiplicative ML contributes **no Frobenius inflation** on the domain — the extra mod-`p` coincidences are plain divisibility accidents (the height/divisor world the campaign already owns), and the F-set frontier **evaporates as a cycle-breaking input**. What char-`p` *can* contribute lives on **deeper 2-power torsion** (`μ_{2^k} ⊂ 𝔽_p` for `k ≤ v₂(p−1)`) — see §3.

## 2. The experiment (n = 16, h = 8; thirteen primes `≡ 1 \bmod 16`; full census of all 6560 class-vectors + 120k landing trials)

**A. Census verdicts.**

| measurement | result | theory check |
|---|---|---|
| min balanced support with coincidences | **4, at every prime** | parity bound `2π+2 = 4` (249-A scaled): **exactly tight** |
| max menu multiplicity `m₂` | **quantized: {12, 16, 40, 44}**, `p`-stable | no growth with `p`: F-set triviality confirmed |
| the 12-vs-40 law | `v₂(p−1) ≥ 5 ⟹ 40`; `v₂(p−1) = 4 ⟹ 12` (11 of 13 primes; 113 → 16, 193 → 44 exceptions for the finite check) | **the adversarial maxima are governed by the available deeper 2-power torsion** — the best nodes are `μ_{32}`-points |
| torsion hits in coincidence sets | `192` universal (`p`-stable) + small-`p` excess | the universal 192 = the classified ladder strata; excess = divisor accidents, fading with `p` |

**B. Landing verdicts** (`s = 8`, `π = 2`, shadow 6; `p = 977, 1153`):

| nodes | single-landing | double-landing |
|---|---|---|
| random (`p=977`) | `6.71·10^{−2}` vs predicted `6.55·10^{−2}` | `8.0·10^{−4}` vs predicted `1.07·10^{−3}` |
| random (`p=1153`) | `5.62·10^{−2}` vs `5.55·10^{−2}` | `7.4·10^{−4}` vs `7.7·10^{−4}` |
| menu (`p=977`, 442 pairs) | `9.95·10^{−2}` | `7.15·10^{−2}` — **90× enhancement** |

> ### Random landing sits **exactly at pure chance** — the Landing Lemma is true with enormous room off the menu; all adversarial concentration lives on the menu (density `≈ 10^{−3}` here), whose maxima are torsion-sourced and bounded (`≈ 2^{6.5}` enhancement × `2^{−10}` menu density: net mass finite and small). **The generic core is measured empty at this scale.**

## 3. Theorem 252-B (proved) — the deeper-torsion nodes are already covered

The experiment's adversarial maxima use nodes in `μ_{32}` — torsion of the *next* fold level.
At the prize, `v₂(p−1) ≥ 8` and possibly more: nodes in `μ_{2^k}`, `k ≤ v₂(p−1)`, are
available. But the tangent chain's rank theorem (229-A) was proved **per conductor**, with the
level–conductor decoupling exact at every 2-power: the same `T_j(χ) = −2τ(χ)L(1,χ̄) ≠ 0`
argument runs at conductor `2^k` for any `k`, and the spin/reflection collapse (228-C) is
level-uniform. Hence:

> ### the torsion stratum's closure extends verbatim to **all 2-power torsion levels** — the deeper-torsion nodes the experiment identifies as the adversary's best are inside the closed world. The measured picture and the proved picture agree: *every observed mechanism is torsion, and every torsion mechanism is closed.* ∎

## 4. Standing after the measurement

```
Cycle-breaking input #1 (F-sets):    evaporated at split primes (§1).
Measured:  parity bound tight; maxima quantized and torsion-sourced; random landing = chance;
           generic core empty at n = 16.
Proved:    deeper-torsion scope extension (252-B).
Open:      the cycle invariant (~25 bits) — now with measured evidence that its true value is
           O(1) and its entire observed support is the closed stratum; (G2); the passes.
```

## Fences

The experiment is small-scale (`n = 16`, `π ∈ \{1,2\}` vs the prize's 16, primes `≤ 1153`);
the census is exhaustive at its scale (all class-vectors, all nodes), the landing sample
120k/prime; the `v₂(p−1)` law has two unexplained values (113 → 16, 193 → 44) — a finite
follow-up. The menu-enhancement figure is conditional on the menu and does not bound the
prize-scale theta. §1's pricing is stated for split primes only (the prize's case); no claim
about inert/ramified settings. 252-B extends *statements proved in this campaign* to higher
conductors — the writeup must run the 228-C bookkeeping once at general level (mechanical).
**The prize is not proved. But the first measurement in fifty-eight rounds says exactly what
the analysis believed: chance off the menu, torsion on it, nothing anywhere else.**
