# THE PRIZE, RIGOROUSLY — ROUND 11: the overnight adjudicated — a conjecture refuted, a law corrected, and the two-mechanism capacity picture
**2026-08-15.** Round 11: full analysis of the user's overnight run (`overnight_results.jsonl`,
215 min, all parts completed). Outcomes: one of our registered conjectures is **refuted**, its
corrected form is **confirmed up the tower**, three new complete resonance laws are banked, and
the capacity fine structure comes back with a clean answer: **across the entire measured grid,
the adversarial maximum is `max(Poisson floor, coset ceiling)` — no third mechanism appeared
anywhere.** One instrument bug is flagged and its data row discarded.

---

## 1. Three new complete m-term laws (Part D)

| law | ceiling | admissible | sporadics | density | max | α (max = m^α, φ=8) |
|---|---|---|---|---|---|---|
| (7,16) | 7⁸ | 49,641 | **193** | 0.39% | 398,129 | 6.63 |
| (9,16) | 9⁸ | 325,755 | **941** | 0.29% | 5,776,129 | 7.09 |
| (3,32) | 3¹⁶ | 162,808 | **6** | 0.004% | **65,537 = F₄** | — |

Nesting verified exactly: `(3,16) ⊂ (5,16) ⊂ (7,16) ⊂ (9,16)` (antipodal-pair padding), and
`65537 = F₄` sits in every n=16 list. The (3,32) list is tiny and rigid:
`{97, 193, 257, 353, 449, 65537}` — **and 97, our experimental field, is on it**: the season's
small instances live inside a 3-term-resonant field, which is *why* coset fusion was so visible
at q=97. The bulk-death exponents α ≈ 6.6–7.1 stay below the norm ceiling φ(16) = 8.

## 2. Fermat concentration: refuted as registered, confirmed as corrected

**Refuted.** Round 3's conjecture said every sufficiently large sporadic divides a Fermat
number. The overnight's top sporadics say no: all 8 top primes at (7,16) and all 8 at (9,16)
have `ord_p(2)` with a large odd part — **16/16 are non-Fermat-divisors** (e.g. the (7,16)
summit `398129`: `ord = 2³·24883`). For `m ≥ 7` the sporadic bulk is arithmetically generic
(v₂(p−1) elevation ≈ 0 against baseline).

**Corrected and confirmed.** Concentration is an **m = 3 phenomenon, in factor form**: the
(3, 2^k) summit chain climbs the Fermat sequence — `(3,16) → 257 = F₃`; `(3,32) → 65537 = F₄`
(v₂ elevation 7.67 vs 6.0 baseline, driven by the summit); and at the composite levels, tested
directly this round: **both factors of `F₅ = 641 × 6700417` are sporadic at (3,64), and F₆'s
factor 274177 is sporadic at (3,128)**. The tower resonates through its Fermat *factors*, exactly
as `2^{2^k}−1 = F₀F₁⋯F_{k−1}` prescribes — registered as Round 12's proof target (the 3-term
rigid case should be provable; the m ≥ 7 refutation shows why nothing beyond it is).

## 3. The capacity fine structure (Parts A, B, F)

- **Two mechanisms, nothing else.** In every cell of the (n,k,s) grid, the measured adversarial
  max is `max(q(1−e^{−μ}), M(M−1)h)` — the entropy floor above GV, the coset-charge ceiling
  below it. The descended family *saturates* its ceiling at (16,4) (14–16 vs 16 across s=3..5)
  and reaches 66–72% of it at (32,4) (69/63 vs 96, collision losses); and it **dies exactly on
  schedule**: at (16,4,s=6), where `h = 8 < k+s = 10`, descended B collapses from 16 to 7 —
  the all-close condition failing precisely where Round 7's theorem says it must.
- **The B-distribution is the independent-occupancy model, exactly**: measured `Var/mean` at
  the crossing = 0.38–0.43 against the occupancy prediction `e^{−μ} = 0.427`; → 1 in the Poisson
  limit below. P-J1 now holds at the distribution level across the full k-sweep (Part F: mean
  tracks floor at all six k values, symmetric in k as μ demands).
- **The landscape is a golf course.** Hill-climbing matches structure above and at the crossing
  (+25–30%) but **fails completely below threshold** (hc = 0–2 while descended sits at 15–16):
  the structured optima are isolated points local search cannot reach. The structured and
  entropy sectors do not connect smoothly — measured support for the sector dichotomy.
- **No hidden arithmetic (Part B).** Multiplicative and additive character bias of entropy bad
  sets ≈ null everywhere (e.g. 1.43/1.47 vs null 1.41, in √B units). Route II's kill-criterion
  is not triggered; the entropy sector looks genuinely incompressible.

## 4. Syzygy geometry (Parts C, E) and one instrument bug

Rank growth is **two-phase**: full rate `b·s` until rank ≈ L, then a slow crawl toward `2L−1` —
the first-component span saturates first, then only the twist adds rank. Cokernel saturation is
exact where the family is rich ((16,4,h=8): 23 = 2L−1; desc8 at s=5: 23/24 with B = 16 = its
ceiling) and fails for sparse families — the law is the ≤ bound of Round 9, with saturation
generic, not universal. Census rows confirm the length-spectrum split: structured lines carry
hundreds-to-thousands of qualifying triples; entropy lines carry none. **Flag:** the Part-E
`h=4` row (B=82, "rank 60") is INVALID — the crossing calculus was applied outside its validity
domain `M < k+s`, so its "witnesses" are not witnesses; discarded (and its rank-60 non-violation
of the cokernel law is thereby explained: fake pairs owe no orthogonality).

## 5. Where the safe half stands after the overnight

The measured world now says, at every accessible scale: below GV only the charged structured
sector exists (`≤ 2^{25}` at the prize), above GV the entropy floor takes over exactly as
P-A/P-J1 compute, and nothing else appears — not in random ensembles, not in structured
families, not under local search, not in the arithmetic of bad sets. The safe half's remaining
mathematical content is exactly to prove the interpolation: **no adversary beats
`max(floor, ceiling)` by more than the ledger's slack** — with the floor `2^{−30.6…+115.9}` per
rate and the allowance `2^{127}`. The overnight found no mechanism that could; the proof must
now show none exists.

## 6. Round 12 registration

(i) **Prove the (3, 2^k) factor-chain law** (rigid case: resultant `Res(Xⁿ−1,(X+1)ⁿ−1)`
factorization; the measured chain F₃, F₄, {641, 6700417}, 274177 as targets). (ii) **The
finite-moment window** and 4-term syzygy law (carried from Round 10 — still the Route-I
bottleneck). (iii) **Collision-loss law** for the coset ceiling (measured 66–72% attainment at
M=4: predict the distinct-crossing fraction). (iv) Bank the three laws into the corpus when
corpus work resumes.

## 7. Fences

All Part-D laws are exhaustive computations below proved ceilings (P-C1), machine-complete;
their lists are in the JSONL. The Fermat refutation is 16/16 top sporadics at two laws — decisive
for the registered statement; the corrected factor-chain claim rests on four direct membership
computations plus two complete laws, not yet a theorem. The two-mechanism statement is measured
over the accessible grid (n ≤ 32, q = 97) — it is the *hypothesis to prove*, not a proof: prize
scale admits mechanisms invisible at n = 32 (the k=2 rigidity lesson cuts both ways). Part-E
h=4 row discarded as described. **The safe half of the prize remains open — now with its
conjectured exact form: adversarial max = max(entropy floor, coset ceiling).** **The prize is
not proved.** HANDOFF untouched per instruction.
