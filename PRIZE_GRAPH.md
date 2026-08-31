# PRIZE_GRAPH — the authoritative dependency graph of the prize

**2026-08-30, S039 (Wave 0 of the prove-the-prize campaign); last updated 2026-08-31, S108.**
One graph, every edge with a status and an anchor; the three phrasings of the safety gap
reconciled into one canonical open list. **Reading rule inherited from CHAIN.md: a later
statement always wins.** Document dates: CHAIN_PAPER 2026-08-23 · CHAIN rev (s) 2026-08-24 ·
THE_PROOF 2026-08-26 · SAFETY 2026-08-29/30 · THE_PROTOCOL 2026-08-30 · **SAFETY_2ADIC
2026-08-31** (the mechanism capstone of the safety half). This file is the campaign
scoreboard; update it at every wave gate.

## 0. Tag glossary (the vocabularies collide — anchors matter)

| file | tags |
|---|---|
| THE_PROOF.md | `[P]` proved · `[M]` measured exact exhaustive · `[open]` |
| SAFETY.md / THE_PROTOCOL.md | `[T]` proved + machine-asserted · `[D]` derived, assert owed · `[M]` measured only · `[C]` open · `[X]` retracted |
| CHAIN.md / CHAIN_PAPER.md | `[P]` proved · `[P₀]` char-0 only · `[M]` measured · `[O]` open · `[C]` **clerical** · `[D]` definition |

## 1. The statement being proved

Both Grand Challenges of ePrint 2026/680 (LANDING §1), **two-sided**, at `ε* = 2^{−128}`,
`k ≤ 2^40`, `|𝔽| < 2^256`, `ρ ∈ {1/2, 1/4, 1/8, 1/16}`:

- **MCA**: determine the largest `δ*` with `ε_mca(𝒞, δ*) ≤ ε*` — and prove `ε_mca(𝒞,δ) > ε*`
  for all `δ > δ*`.
- **List**: determine the largest `δ*` with `|Λ(𝒞^{≡m}, δ*)| ≤ ε*|𝔽|`, constant `m`.

**The answer point** (THE_PROOF §9): `δ* = 1 − ρ − a*/n`, `a* = 2^{s*−1}+1`,
`s* = ⌈log₂(c·n/A)⌉`, `c = log₂3/2`, `A = log₂(ε*|𝔽|)` — above Johnson at every menu row.
Bracketed, not pinned, until (O5).

## 2. The graph

```
PRIZE  (both challenges, two-sided, ε* = 2^{−128})
│
├─ MCA CHALLENGE at δ* = 1 − ρ − a*/n
│   ├─ ATTACK HALF (δ > δ*) ................ THE_PROOF §11 [P — verified end-to-end]
│   │   = CHAIN_PAPER item 66 Theorem A (unconditional, every rate, every field ⊇ μ_n)
│   │   ├─ two-monomial pair + spread numeral .......... [P] (credit [BCHKS25] Thm 7.1 — B21)
│   │   └─ ★ numeral distinctness mod p ................ OPEN (O4) — prime-special;
│   │        Goldilocks carries r ≥ 5, ord_p(r) = 256 (B131); h⁺(256)=1 (Miller) banked
│   ├─ SAFETY HALF (δ ≤ δ*) ................ NOT PROVED — three components:
│   │   ├─ the machinery [P]: bridge Bad(L) = im(S ↦ γ_S) (§2¾); chart/antichain (§3);
│   │   │    gapped locator (§4); fold transfer (§5); pin-or-pay (§6, derived R533);
│   │   │    slack law/corner/overshoot (§7); gate laws (§8); census base c = log₂3/2 (R532);
│   │   │    list-follows-MCA (R536: "MCA pays a−1, the list pays a"; DEEP free)
│   │   ├─ SAFETY(3) over ℤ: e₃(U) ≠ 0 for pair-free U .......... OPEN (O1) — the exit
│   │   │    ├─ two-digit reduction, elementary form, induction/transport ... [T]
│   │   │    ├─ protocol: completeness/rigidity [T]; binding ⟸ exit
│   │   │    └─ THE EXIT THEOREM [C]: every phase member has fold^j(F) ∉ L_j
│   │   ├─ THE UNIFORM BOUND (per-line → all lines) ............. OPEN (O2)
│   │   │    (THE_PROOF §11.3 target (B), section-free; = CHAIN_PAPER 69's lossy
│   │   │     wide-stratum spread; K6's image data is the evidence base)
│   │   └─ TIV / CLEANNESS at the named prime ................... OPEN (O3)
│   │        (= CHAIN K3 = CHAIN_PAPER "THE CERTIFICATE" = THE_PROOF §11.1 dichotomy;
│   │         finite per instance; no averaging over primes (C5); BKZ-decidability fenced)
│   └─ THE MENU (a*(ρ) per row) ................................. OPEN (O5)
│        ρ=1/16 defect (a* = 2049 — rate-independence fails below ⅛, ASSESSMENT);
│        ρ=½ field-size hypothesis (log₂|𝔽| ≥ 255.893); intermediate-rung attacks below ½
│
└─ LIST CHALLENGE ............................ follows MCA (R536 [P]) except:
    ├─ K4 universal half (every word, not only monomials) ....... verify absorbed by
    │     R536 + the census at the Wave-4 gate; else OPEN inside (O6)
    └─ K5/interleaving C^{≡m} ................................... OPEN (O6)
          ([GGR11] route pays (b+r choose r)|Λ|^r strictly inside the distance only —
           the attack band sits at the boundary; direct interleaved bound may be needed)
```

## 3. The reconciliation — one gap, three costumes (the Wave-0 ruling)

| ledger | phrasing of the safety gap | ruling |
|---|---|---|
| CHAIN K1 ("Prouhet rigidity": kernel = symmetries; depth bookkeeping of B38's induction) | ℤ-side rigidity | **superseded as the statement** by SAFETY's exit theorem (later, rebuilt chain); K1's proved sub-items (t = 1 B34; t = 2 B39; B40 symplectic/Arf; B42 skeleton) remain **instruments** |
| CHAIN_PAPER item 68 "forcing" + 68c residue (antipodally-balanced j/(j+1) count differences ⟹ rotation) | ℤ-side rigidity | **superseded** likewise; CHAIN_PAPER itself retires the forcing/binding formulation; 68c's cap `v_𝔮(ε(x)) ≤ h·log₂w(ε)` stays banked `[P]` (it is the S037 ledger's ancestor) |
| SAFETY §7 / THE_PROTOCOL §9.1: **the exit theorem** | ℤ-side rigidity | **OPERATIVE = (O1)** |
| CHAIN K6 (fibre/image law; "budget cannot close on K1 alone") | budget side | evidence base for (O2); measured collapse factors are the answer key |
| CHAIN_PAPER 69 "THE CENSUS — lossy wide-stratum spread ≤ poly(n)·level-down image; ~60 bits headroom" | budget side | **the quantitative target form of (O2)** |
| THE_PROOF §11.3 "(B) section-free uniform bound" (extremality retracted R527) | budget side | **OPERATIVE = (O2)**, attacked in the lossy form |
| K3 / THE CERTIFICATE / §11.1 dichotomy | per-prime | **one object = (O3)** |

Key structural fact ratified by the reconciliation (SAFETY §7's rebuilt chain): **(O1) and
(O2) are independent obligations** — the census *count* is load-bearing only on the budget
side; the exit needs no counting; neither implies the other.

**Stale-headline ruling (Wave-0 audit finding):** THE_PROOF's closing line ("the distance, as
of R538: one arithmetic question about one prime, and writing") is **inconsistent with its own
open item 3** — a retracted extremality claim with two unwritten replacements is mathematics,
not writing — and is superseded by SAFETY §7 / THE_PROTOCOL §9. The graph above is the
operative statement of the distance.

## 3½. The four-line chain (the presentation layer — every referee-facing summary starts here)

1. **The grid** `[P; Lean Chain/PartA]`: `δ` enters only through `s = ⌈(1−δ)n⌉`; the challenge
   asks for one integer; a resolution is two adjacent entries of one monotone vector.
2. **The bridge** `[P; Lean Chain/Bridge]`: `rank M(S) ∈ {0, 1}` ⟹ `Bad(L) = image(S ↦ γ_S)`
   — the MCA error **is** the census of certificate values over `|𝔽|`. Every line; no
   smoothness; no prime.
3. **The attack** `[P mod ★]`: the two monomials `(x^{k+m}, x^k)`, `m = a*−1` — CA fails by
   one degree count; `≥ 2^A` distinct certificates.
4. **The safety** `[C]` — in the elementary form and only there: *for every `T ⊆ ℤ/2h` with
   no two elements `h` apart, the triple-sum count is not `h`-periodic (mod 4).*

Three proved, one open; no ring, valuation, fold, family, or protocol appears in any
statement — those are instruments for proving (4), not part of it. Paper-phase note: lead the
budget derivation with **B141's census-free accounting** (`a*−1 = n/log₂|𝔽|` — horizon-only
freedom vs one field element per gap condition), the corpus's most elegant asset, currently
buried as a confirmation.

## 4. The canonical open list

| id | statement | owner wave | shape |
|---|---|---|---|
| **O1** | the exit theorem — safety(3) over ℤ | Waves 1–3 | **state after S044–S071**: `E ⟺` γ-lemma + folded carry law (S044); three bands (S045); engine lemma, base `[T-enum]` two conductors (S047–48); **level 0 + gap-level theorem close 76% `[T]`** (S052–53); certificate theory complete (twist `−2/3`, dichotomy, source lattice, S061–64); transport = visibility filtration (S069–70); **S071 wave equation** (verified `[T]` S075): absorption = two-component block system (digit 0 `Ψ`, digit 1 `Θ`/Kummer), `R = 𝒞(k)` closed form, certificate recursion; **S075 stratification**: containment/disjointness laws hold on `e₁ ≠ 0`, fail on doubled (`Ψ = Θ`) — favorably (exceptions shadow-detected); **S076–78**: containment/bound-state derived-then-demoted; THE ONE RULER `[T]` (gap sequence hereditary; scaffolding = depth filtration of one gap vector); **S083–S088 the analytic re-foundation**: Lucas basis (three bands = three coordinate blocks), master equation (winding = quadratic form in up-set counts), descent lemma `[P]` (kill-failure ⟹ shadow phase, multiset-general — doubled scoping DISSOLVED), spin cube + ANF ladder (degree 3, mod 16 sees all; exit theorem in 3 lines), collision locus classified (carry state ↔ ANF degree); **S095–S103 the collapse and the assembly**: safety ⟺ ONE operator congruence (`Ψ(E₁) ≢ 2Ψ(G)` mod 4, the no-self-halving law) ⟺ the elementary form (circle closed); rotation rigidity + symmetry ban (full cosets totally dark, exactly pair-forbidden — the hypothesis's raison d'être); spin-coset q-binomial calculus (single cosets bright; only equal-size packets survive); twisted family + weight flow + cone + degree collapse (j=3 → twisted j=1); ramification ladder (the shells = the breaks; the deepest break = the half-turn ∈ ⟨3⟩; TIV = the antipode's class — the comma); **THE ASSEMBLY (S103): safety(3) holds modulo (G) THE TIV-FREENESS GATE (the norm gate — next arc) + (V) the verification pass** — every route funnels to one door; base `[T-enum]` |
| **O2** | section-free uniform bound, lossy wide-stratum form | Wave 4 | counting with ~60 bits headroom; pushdown/stratum machinery |
| **O3** | cleanness/TIV at the named prime | Wave 5 | finite per prime; dichotomy + computation; structured-instance fence |
| **O4** | ★ distinctness at the named prime | Wave 5 | instant per menu prime (Goldilocks: `r = 8`-family); else N₂-certificate |
| **O5** | the menu (a*(ρ) rows; ρ=1/16 fix; ρ=½ hypothesis; intermediate rungs) | Wave 5 | bookkeeping + attack instantiations |
| **O6** | list side: interleaving (K5) [+ K4 absorption check] | Wave 5 | write-out + one verification gate |

## 5. Non-blocking verification backlog ([D] → [T] chores)

SAFETY §8 remaining after the S035 sweep: items 2–4 (**discharged S039** — `Ψ_j` canonical =
leave-one-out for `j = 3,5,7,9`; splitting form; contraction + gain, see
`experiments/s039_psi_asserts.py`), 5 (middle-band convention), 6 (`λ_O` identity), 8
(multiset carry-tree bookkeeping), 9 (L3 folded values), 14's derivation half (Lucas `L_j`,
Kummer `fold^j(Q)` — owned by Wave 1). THE_PROTOCOL §9.2's stack: discharged by S035/S039
except as mirrored above. Pre-submission chores (paper phase, out of campaign scope):
ACTION_ITEMS A13, B21, B41, B99, C4.

## 5½. The compass, and the named joint

The corpus's own `[T]`-marked structural facts (SAFETY §2½.5/6/8) fix what any (O1) proof must
look like: zero entropy ⟹ **the proof must be an enumeration**; identities pin but never
refute; the digit ladder is exact but circular — **one inequality must be injected from
outside** the identity calculus. The campaign's instruments are graded by that compass: the
ledger/shallow-point/clustering results (S037–S038) *are* outside inequalities (they consume
the support's ruler profile); so is any counting statement.

~~**The named unexploited joint**~~ **KILLED (S041 audit, findings A–C)**: "kernel window"
names two objects (R625's address-class window vs S035's `dim ker A`); R625's theorem is
proved only on the classified menu — using it for completeness is circular; and
`Ψ(V_S) = im(A)` identically (verified, all 700), so the Ψ frame was renamed, not removed.
**Replaced by the one-fold target (S041)**: every member measured exits at the FIRST fold —
the central statement is now `fold(F) ∉ im A_{h/2}(πS)` on phase members, with the image in
closed form (S040's profile table) and the 16/64/576 spectrum reinterpreted as persistence
depth. Survivors of the audit's redirect route: the shallow-point confinement (a)–(b) and
GAP 1's row-realization repair; its (c)–(f) tail was refuted by membership checks (S041 —
four size-coincidences killed in one round). New named target: prove `|ker ψ| = 2^{3κ−4}`
(the spine-count mechanism; graded ruler cascade = S040's Lucas machinery).

## 6. Fences (campaign-wide)

No identity-rearrangement-only argument can close (O1) (S036 degeneration + the consistency
theorem). No averaging over primes for (O3) (C5). The [LO85]/BKZ decidability claim is
average-case — structured instances fenced (THE_PROOF §11.1). Poisson/volume heuristics are
locally meaningless at toy scale (B137 calibration fence). Never cite rs-mca or the
circulant-Hadamard genre as support. The SPHINCS⁺ miscounted-quantifier precedent guards
every "done". LANDING's fates table: the conjectures this prize lives under were refuted in
their strong forms — the two-sided answer is the only citable form.

**Safety(3) is not proved; the prize is not proved.** This graph says exactly what remains:
O1–O6, with O1 the mathematics, O2 the counting, O3–O6 finite or bookkeeping.
