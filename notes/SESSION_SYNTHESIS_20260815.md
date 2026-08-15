# SESSION SYNTHESIS — Rounds 15–29, 2026-08-15
**What was found, what was tried, and what it costs.** Written to hand this session to the next
one. Read this, then `HANDOFF_PRIZE_PROOF_20260815.md` (state), then the round notes (derivations).

> **The prize is not proved.** The session's net effect: the *answer* moved (the threshold table
> was wrong at three of four rates and is now corrected), the *difficulty* was localised to a
> single named statement, **twelve** technique classes were taken to their end and closed, and the
> belief that the mechanism list is complete moved from "unproved" to **"doubted on measured
> evidence"**.

---

## 1. The headline: the threshold table was wrong

The season had `t* = 520175 / 783074 / 915243 / 981631` at rates `1/2, 1/4, 1/8, 1/16`, set by the
entropy floor. **Round 16** instantiated the Krachun–Kazanin–Haböck construction (in `refs/` all
season, never evaluated at the prize's own parameters) and found it beats that floor:

| rate | old `t*` | attack radius | `ε_mca` there | **corrected `t*`** | binding mechanism |
|---|---|---|---|---|---|
| 1/2 | 520175 | 516096 | `2^{−131.9}` | **520175** (survives by 3.9 bits) | entropy |
| 1/4 | 783074 | **782336** | **`2^{−50.9}`** | **782335** | **quotient/tower** |
| 1/8 | 915243 | **913408** | **`2^{−117.8}`** | **913407** | **quotient/tower** |
| 1/16 | 981631 | **980992** | **`2^{−83.2}`** | **980991** | **quotient/tower** |

The construction is elementary — `u₀ = x^{rm}/(x^m−ζ)`, `u₁ = 1/(x^m−ζ)` — and was verified exactly
at four small cells (`B = C(s,r)` on the nose) before being trusted at scale.

**Consequences.** `(★)` as the season stated it is **false** (Round 15): the coset-weight form drops
the mutual-agreement exclusion, and `(e₁,e₂)` realises `q+1` low-weight classes with `B = 2`. At the
corrected radii the entropy floor is `2^{−187371}…2^{−160619}`, so **outside rate 1/2 the open
problem stopped being a concentration statement and became a completeness statement.**

## 2. What was proved

| id | statement |
|---|---|
| **P-N1–N4** (R15) | `(★)` false as written; the shortening identity `a₁(q−1)+a₂(q²−1) = Σ_w A_w C(n−w,t−w)`; the Delsarte-LP no-go (optimum = the trivial `q+1`, attained); weight rigidity under no-joint-explanation |
| **P-O1** (R16) | the KKH family at fixed parameters: `≥ ½min(C(n/m,k/m+1), q/k)` MCA-bad slopes at surplus exactly `m` |
| **P-P1–P4** (R17) | **the two functors** — quotient (`π^*`, rate- and distance-preserving) and fibre (restriction to a coset); the fibre count `M(M−1)m` (= the season's `P-G2`, **vindicated**); partial pullback `σ = mσ_s − (m−1)e`; the threshold as a **recursion over the tower** |
| **R1–R4** (R18) | descent is exact and hypothesis-free (Vandermonde on one coset); surplus is conserved across isotypic components; **the structured sector is closed at the corrected thresholds**; the moment method's exact criterion |
| **S1–S3** (R19) | the exact triple identity `Σc_iπ_{S_i}R_i = −Σc_iP_i`; the gcd law (overlap `>k` gives exactly `overlap−k` conditions); **the discrepancy barrier** |
| **T1–T3** (R20) | the `σ=2` rank-4 quadric; the **Padé form**; the **locator fold** `S(Λ) = Λ_e²−XΛ_o²` and `Div_t = S^{−ν}(pt)`; aligned ⟺ `Λ_o = 0` |
| **U1–U3** (R21) | the fold descent is a **norm** and is vacuous off the aligned sector; Kronecker minimal indices ⟹ **4098 dimensions and one rational curve**; the Vandermonde chain |
| **W1–W3, Y1** (R23–24) | the prize **is** the `√q` line; the barrier **is** the ratio of two square roots; the conditional incidence bound `B ≤ nσ/t = 2190`; the **residue form** |
| **Z1–Z2** (R28) | the **automaton form**: the sparse cone is the union of *all* `t`-dimensional cyclic codes; no sub-exponential recogniser exists unless P = NP |

## 3. What was tried — and closed

Twelve technique classes, each taken end-to-end with an exact reason for death:

| technique | why it fails | miss |
|---|---|---|
| Delsarte LP / MacWilliams | `B` is not a function of `A_w(W)`; LP optimum is trivial | total |
| moments / union bound over lines | needs `b + log₂C(n,t) ≤ 0` | `2.26×` in the exponent, **at every radius** |
| pairwise / Johnson / gcd | needs `m ≥ √(kn)` | `15.3×` |
| Fourier / equidistribution over `Div_t` | discrepancy `≥ C(n/2,t/2) = √C(n,t)` | `2^{180683}` |
| tower / `Λ_o` induction | the norm descent is vacuous off the aligned sector | descended surplus `< 0` |
| unit equations / subspace theorem (ESS) | `10^6` terms in the equation | worse than trivial |
| Manin–Mumford / BMZ (torsion in tori) | false over `𝔽̄_p` — everything is torsion | total |
| heights / Northcott / char-0 lifting | the **syndrome** has no small-height lift | structural |
| `p`-adic / Teichmüller / Newton polygons | same asymmetry; Frobenius acts trivially on `μ_n` | structural |
| selection (canonical witness, `W3`) | witnesses measured to be **unstructured** | unsupported |
| degree / Bezout (`T5`) | same | unsupported |
| automata (Christol, Cobham) | both **vacuous**: every sequence here is eventually periodic | + `Z2` state barrier |

**The unifying reason** (R23 W2): the prize needs square-root cancellation with respect to the
**field** (`√q = 2^{127.5}`); every method's error term is square-root with respect to the **divisor
set** (`√C(n,t) = 2^{180810}`). The ratio is `2^{180683}` and is scale-invariant — a ratio of two
entropies, not a constant.

## 4. Where the difficulty now sits

- **Complexity** (R27): computing `B` *is* bounded-distance decoding of RS beyond Johnson. NP-hard
  for `σ ≲ log n/log log n`; **open** between Johnson and `σ = 1` — and
  `σ_hard ≈ 5 ≪ σ_prize ≈ 2049–4113 ≪ σ_Johnson ≈ 2·10^5`. The prize sits inside the open window,
  so **completeness cannot be settled by measurement at scale**.
- **The shared barrier** (R27, R29): the hardness reduction runs through Moments Subset Sum and
  names **PTE** as the obstruction — which is the corpus's central object. The corpus's
  `MILE.NO.COUNTING` is this thread's Rounds 19/24 derived from the other side: **independent
  replication of the negative half**.
- **Evidence against completeness** (R29): the corpus's own `MILE.PTE.CENSUS` exhibits **32
  non-block PTE pairs at `n=32`, `a = d₀+2`**, after finding only block pairs at every smaller
  size. On the list side the tower is *not* the complete structured family, and the first
  counterexample appears one step past where `n=16` could see it.

## 5. Instruments built

- **fast exact engine** — vectorised over all agreement sets; cross-checks the Round-15 lattice
  engine exactly (`57/57, 51, 52`) at ~600× the speed;
- **parallel structure instrument** (`prize_overnight_structure_20260815.py`) — 6 processes,
  checkpointed JSONL, resumable, budget-limited, self-test green; **401/424 rows, 0 errors** at
  writing; its `profile` probe produced §6's alignment null;
- **sporadic census** — subset and signed `±1` relations by meet-in-the-middle at `n' = 8,16,32`;
- **general-tower probe** — the two functors at arbitrary level `m | n`, including odd `m`;
- **ideal/invariant hunt** — minimal vanishing degree of the divisor image vs a random baseline
  (the `image` rows, still outstanding).

## 6. The measurements that mattered

- **Bad locators are not tower-aligned** (R25): over 30 cells with ≥500 bad locators, the fold
  profile differs from random `t`-subsets by `+0.077` cosets out of `7–13` — *anti*-aligned by
  `≤1.3%`. This killed the structural hope behind both live routes.
- **The five-term model** — entropy, quotient, fibre, partial pullback, `t+1` — tracks the measured
  maximum to `0.8–1.7×` at every reachable cell, rate and prime.
- **Sporadics are a defence, not an attack** (corpus synthesis): the structured count can only
  *drop* at sporadic primes (`70→16` at `p=17`, `70→62` at `p=97`), and the corrected criticality
  parameter is `3^{n'/2}/p`, not the corpus's `2^{n'}/p` — at the prize `2^{−52}`, not `Θ(1)`.
- **The corpus's `δ*` is a list threshold, not an MCA one**; the `17` coordinates separating it from
  the MCA threshold at rate 1/2 are exactly the gap between the two grand challenges.

## 7. Corrections and retractions made this session

1. `(★)` as written is false (R15) — and the restatements built on it were void.
2. A registered prediction of mine (`B = 0` for `(e₁,e₂)`) was **refuted**: `B = 2`.
3. Round 16's charge that `P-G2` was contradicted was **withdrawn** in R17 — `P-G2` bounds the
   *fibre* side correctly; the KKH family is on the *quotient* side, which it never covered.
4. Round 26's novelty framing was **withdrawn**: the corpus's `NEG.N20.TYPEI` had already settled
   the non-2-power case; seven of its eight cells are also not prize domains, and one is degenerate.
5. Two instrument bugs, both flagged: a wrong direction normalisation in the fibre probe
   (`0–3` verified against `12–48` predicted), and a model function missing the `t+1` term (which
   produced ratios of `4.7×10³`, `2×10⁹` that were artifacts, not findings).
6. One background job was killed by my own `pkill`; it produced only a header, and its measurement
   is subsumed by the instrument's `image` probe.

## 8. What the next session should do

1. **Round 30 as registered**: at `n = 32`, measure the partial-pullback stratum with `e = 2` — the
   MCA analogue of the corpus's non-block family. *Kill criterion:* if it matches P-P3's
   `q`-suppressed prediction, completeness survives at `n=32`.
2. **Read the `image` rows** (prediction on record: *no invariant*).
3. **Do not re-attempt** the twelve closed classes, a poly-in-`n` witness engine (blocked by
   hardness), or further generality probes (settled).
4. **The one live theoretical thread** is a rigidity theorem for band-vanishing PTE pairs — which
   would simultaneously be a structural statement about the prize's witnesses and a contribution to
   a named open problem in coding complexity.

**The prize is not proved.** `HANDOFF.md` untouched all session per instruction.
