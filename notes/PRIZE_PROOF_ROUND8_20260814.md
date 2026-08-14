# THE PRIZE, RIGOROUSLY — ROUND 8: the pencil form, the master charge, and the entropy adversary sighted
**2026-08-14.** Round 8, same discipline, now with license to synthesize across Rounds 1–7. The
synthesis produced the season's final coordinates and its clearest sector physics — and the
experiments caught the **entropy adversary in the wild** for the first time:

> **Theorem P-H1 (the pencil form).** In `C^⊥ ≅ 𝔽[X]_{<n−k}` (pairing = coefficient dot with the
> window; verified `⟨Λ_T X^i, W⟩ = (H_W Λ_T)_i`), the fixed arrangement is the divisor modules
> `M_T = Λ_T·𝔽[X]_{<s}` and the adversary is a **pencil of hyperplanes** `K_γ = ker(Φ+γΨ)`
> through the codim-2 **center** `Z = ker Φ ∩ ker Ψ` (`Φ,Ψ` = the two windows). `γ` is bad ⟺
> `K_γ` fully contains some `M_T ⊄ Z`. **Trace law:** every caught module meets `Z` in dimension
> exactly `s−1`. **Pairwise law:** `dim(M_T ∩ M_{T'}) = max(0, n−k−|T∪T'|)`.
> **Theorem P-H2 (the master charge).** Every sector theorem of the season is one principle:
> *a bad slope is finitely charged whenever its witness pins the moving datum at poly cost.*
> Localized → coordinate `x` (N=n); P-D → stratum/prem roots (N≤ns); coset → `(C,y)` (N≤Mn);
> fusion → coset pairs (N≤M²); k=2 → triples (N=n³). The open sector is exactly the witnesses
> that pin nothing cheaply — **incompressible witnesses**.

All verified (`experiments/prize_round8_20260814.py` → `data_prize_round8.txt`). **The prize is
not proved.** HANDOFF untouched.

---

## 1. P-H1: the pencil, and what it unifies

The dual of the whole season in four lines: `f₁, f₂` enter only through the functionals
`Φ = ⟨·, A⟩, Ψ = ⟨·, B⟩` on `C^⊥`; closeness of `γ` via `T` is `M_T ⊆ K_γ`; mutuality is
`M_T ⊆ Z`; the two-point principle is pencil-uniqueness (a module off the center lies in one
pencil member). Verified on a descended line with `B = 66`: catch ⟺ containment 66/66; trace
dimension `= s−1 = 5` 66/66; pairwise law 60/60 samples; the pairing identity 50/50. The
screen/book (Rounds 5–6) is the shadow of this picture on a complement of the core; Theorem X is
its overlapping-modules regime (`|T∪T'| ≤ n−k` ⟺ modules intersect); P-G2 is the structured-center
regime. One geometry, four previous costumes.

## 2. The packing profile — the three-lines obstruction, measured

Why can't dimension counting finish? Because subspaces pack: three distinct lines through 0 fit
in a plane with pairwise-trivial intersections. The caught traces `U_T = M_T ∩ Z` (dim 5) of the
descended adversary, measured: **66 traces, total dimension mass 330, spanning only 20 of Z's 28
dimensions — overfill ×16.5** — with pairwise intersections bimodal (63 samples trivial, 17 full
dim-5 coincidences). The structured adversary is *maximally clustered*: its traces collapse into
few classes (the coset factorization of its witnesses — exactly what P-G2 charges). The open
question is now a statement about the **position of the divisor arrangement**: whether an
UNclustered family of `2^{127}` traces (pairwise-small intersections, no coset factor) can sit
inside a single codim-2 center. Dimension counting permits it; the divisor structure must forbid
it — that is the remaining mathematics.

## 3. The entropy adversary, sighted (and it matches the ledger)

At `n=16, k=8, t=6, s=2`: `μ = C(n,t)q^{−s} = 0.85` — this instance sits **above** its GV radius.
Measured: **random lines have `B = 55`** (families: 50–59), against the Poisson prediction
`q(1−e^{−μ}) = 55.6` — dead on, with spine 0. Two lessons, both synthesizing earlier rounds:
(i) this is **Part A's mechanism at tabletop scale** — above threshold, no structure is needed;
randomness alone floods the pages, and structure adds nothing above the entropy floor; (ii) it
is visible only because `k = 8` escapes the k=2 rigidity (`B ≤ n³`) of Round 7's false door —
confirming that analysis in the wild. Below threshold (`s = 4`, `μ ≈ 10^{−4}`), random lines
return `B = 0` and only structure speaks. **The GV radius is the visible boundary between the
two regimes, at q=97 and n=16, in one afternoon's table.**

## 4. The rate-1/2 exclusion, quantified (registered target)

Below threshold at matched `n=16, s=4`:

| | rate-1/4 analog (k=4, t=8) | rate-1/2 analog (k=8, t=4) |
|---|---|---|
| random | 0 | 0 |
| planted | `t+1 = 9` | `t+1 = 5` |
| best structured | **descended `B = 16 > t+1`** (all-close, spine 2) | **half-circle `B = 0`**; best = planted |

At rate 1/4 the tower gives a real mechanism (descent at `h = k+s` beats planting by 78%; the
crossing count `M(M−1)h = 16` is attained exactly, all three trials). At rate 1/2 the largest
coset agreement is `k` — short of a witness by exactly `s` — and the structured attempts collapse
to zero: **the tower is silent at rate 1/2; its best known adversary is the planted `t+1`.** The
prize-scale statement of Round 7 (no all-close level at rate 1/2, shortfall `s*`) now has a
measured counterpart.

## 5. The season's sector physics, in one paragraph

Below GV: every known adversary is a charged structure (`≤ 2^{25}` at the prize) and random lines
are silent (`E[B] = qμ ≪ 1`). Above GV: random lines already exceed the allowance (Part A). The
prize threshold is where the entropy floor `qμ` crosses the allowance; the safe half is the
statement that no adversary beats the entropy floor by more than its measured slack (11.1 bits at
the tightest rate). Between the charged sectors and the entropy floor sits one object: an
incompressible family of `2^{127}` divisor modules caught by one pencil — clustered enough to be
simultaneous, unclustered enough to evade every charge. Round 9's question is whether the divisor
arrangement's position makes that object impossible.

## 6. Round 9 registration

(i) **Arrangement position**: for trace families with pairwise intersections `≤ d₀` and no
common coset factor, prove span lower bounds — the divisor structure vs the three-lines
configuration; the packing profile (span/mass ratio) is now the measurable. (ii) **The boundary
level** `h = k+s` (instance A′: spine exactly `M`, `B = M(M−1)h` exactly, three trials) — prove
the boundary count. (iii) **The conditional close**: formalize "incompressible ⟹ obeys the
entropy floor" as a second-moment statement over the pencil's center, aiming at a proof of the
safe half conditional on a packing hypothesis for the divisor arrangement.

## 7. Fences

P-H1's laws are proved (short linear algebra on top of season identities) and verified at one
instance; P-H2 is a synthesis statement whose content is the explicit list of charges (each
individually proved in Rounds 1–7). The packing profile is one line's measurement, not a theorem.
The entropy-floor match (55 vs 55.6) is one instance of a first-moment Poisson heuristic — the
ledger identity behind it (qμ = E[B⁺]) is Round 2's, adversarial upper bounds do NOT follow. The
rate-exclusion table is at analog instances (n=16), not prize parameters; its prize-scale
counterpart is Round 7's ladder arithmetic. **The safe half of the prize remains open in the
incompressible sector.** **The prize is not proved.** HANDOFF untouched per instruction.
