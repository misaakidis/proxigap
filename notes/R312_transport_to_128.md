# R312 — THE MECHANISM TRANSPORTS TO n = 128, AND IT IS MORE GENERAL THAN WEIGHT-3

Brief: `notes/BRIEF_R312_transport_to_128.md`, committed **before** the round at ef62f8e.
Scan under test: `notes/SCAN_per_prime_multiplier.md` (277757d).
Verification: `experiments/r312_transport_to_128.py`, transcript `..._out.txt`
(exit 0, **17 checks, zero inconsistent**). Pure stdlib, exact integer arithmetic.
**Wolfram MCP is UNAUTHORIZED in this session** — it needs authorizing via claude.ai
connector settings; nothing here needed it.

**Framing held**: the char-0 object is a *nonvanishing* algebraic integer, so what happens
mod p is its **divisibility** — a finite norm ledger, not a Chebotarev set.

---

## THE VERDICT — the pre-registered null is REFUTED

> **PART ONE: the mechanism TRANSPORTS.** At n = 128 the weight-3 family has **no zero
> norms** (Lam–Leung confirmed at the new cell), and the norm ledger and the direct mod-p
> search agree exactly on **{26113, 29569, 31873, 33409, 46337, 63361}**.
>
> **The exceptional set DENSIFIES**: 3 of 49 band primes (6.1%) at n = 64 → 6 of 68 (8.8%)
> at n = 128, consistent with `THE.EXCEPTIONAL.SET.DENSIFIES`.
>
> **PART TWO, and this is the round's real finding: the affordable stratum does NOT test
> part one — and its OWN ledger predicts it 11 of 11 exactly.** The mechanism is not
> "weight-3". It is **the norm ledger of whichever relation family governs the object**.

---

## 1. The n = 64 ledger re-derived (R289 — the scan's numbers were carried)

30 Galois/S₃ orbit representatives, **24 distinct |Norm| values** (the scan's figure), **no
zero norm** — a computational confirmation of Lam–Leung on this family. Norm ledger and
direct search both give **{193, 257, 449, 641, 7937, 14657, 15809}**, and inside the banked
window exactly the three anomalous primes. **The scan reproduces.**

## 2. n = 128 — the transport test

λ² = 1 and 2 remain impossible by the same argument (weight 2 needs a−b ≡ 64 mod 128,
unreachable for a,b ∈ [0,63]), so λ² = 3 is again the weight-3 relation.

| | n = 64 | n = 128 |
|---|---|---|
| orbit representatives | 30 | **62** |
| distinct \|Norm\| values | 24 | **54** |
| zero norms | **0** | **0** |
| predicted = direct, in band | {7937, 14657, 15809} | **{26113, 29569, 31873, 33409, 46337, 63361}** |

**Note what the agreement test is.** Agreement is a *theorem*, not a coincidence: p splits
completely, α ≠ 0, so a relation exists mod p iff p | N(α). What the check tests is the
**implementation** — two independent code paths, one exact-integer Bareiss, one modular.
The *transport* question is whether the structure has the same shape at the new n, and it
does: nonzero norms, a finite ledger, a non-empty in-band list.

## 3. Density — it densifies

    n =  64 : 3 of 49 band primes exceptional (6.1%)
    n = 128 : 6 of 68 band primes exceptional (8.8%)

## 4. Defect one — the selector, RESTATED not settled

At n = 64 both halves of the scan's admission **reproduce exactly**:

- **The inversion is real**: 15809 has **224** relations against 14657's **160**, while the
  measured multipliers run the other way (4.79 vs 5.41).
- **The threshold gap is real**: 5441 and 5953 sit at **128** relations and are *not*
  anomalous, while 160 is.

**NOT SETTLED, and I say so rather than inventing a threshold.** The support-6 count at
n = 128 was **not run** — it costs C(128,3) = 341,376 dictionary entries plus as many
lookups per prime across 68 primes, and I judged it out of budget against the rest of the
round. **That is a stated omission, not a silent cap.** So the brief's question "does
n = 128 give a threshold, or reproduce the inversion?" is **unanswered**.

**But §5b makes real progress on it by another route** — see below.

## 5. Part two — the affordable confirmation, and what it actually measured

**Method, stated, and what is dropped.** A full (128,8) census is out of reach:
C(128,8) = 1.4×10¹², and meet-in-the-middle still needs Σ_{k≤8} C(64,k) = 6.5×10⁸ states
per prime. What *is* exhaustive and cheap is the **c = 0 sector**: a c = 0 configuration is
a union of m/2 antipodal pairs, fixed by its representative multiset R ⊂ Z/64, so the sector
is C(64,4) = 635,376 subsets per prime and is enumerated **completely**.
**DROPPED EXPLICITLY**: the (≠0,=0) and (≠0,≠0) strata at n = 128 are not measured.

The char-0 part is **496 = C(32,2) at every band prime** — the k = 0 prediction again,
holding at the new n. Eleven primes carry a nonzero c = 0 sporadic sector.

**And only 2 of the 6 predicted primes are among them.** Read naively that refutes the
mechanism. It does not.

### 5b. The c = 0 sector does not test the weight-3 ledger — it has its own

**The two objects live at different orders.** The weight-3 ledger is about λ² = 3 in
Λ₁ = {c ∈ Z⁶⁴ : Σ c_r ζ₁₂₈^r ≡ 0}, i.e. **128th** roots of unity. The c = 0 sector is about
R ⊂ Z/64 with Σ_{r∈R} η^r ≡ 0 where η = ζ₁₂₈² has order **64** — an **unsigned weight-4**
vanishing sum of 64th roots. A weight-3 relation among 128th roots does not produce one.
**So part two as run does not test part one.**

The right test is whether the *same norm-ledger mechanism* governs the stratum with the
family that actually applies to it. Computed: weight-4, order 64, unsigned, **399 orbit
representatives, 5 with zero norm (the char-0 members, detected automatically — Lam–Leung
the other way round, since even weight *can* vanish), 288 distinct nonzero norms**.

    PREDICTED  [17921, 18433, 19841, 21377, 23041, 23297, 30593, 33409, 40961, 63361, 63617]
    OBSERVED   [17921, 18433, 19841, 21377, 23041, 23297, 30593, 33409, 40961, 63361, 63617]

**Eleven of eleven, exactly.** The mechanism governs this stratum too.

### And the two ledgers are largely independent — with a confirmed prediction

Weight-3-at-128 predicts 6 primes; weight-4-at-64 predicts 11; **they share exactly two —
33409 and 63361 — and those are precisely the two carrying the largest ratios in the
stratum (10.10× and 19.15×, against 1.81–6.41 for the other nine).**

**A prime hit by both ledgers is hit twice.** That is a genuine structural prediction,
confirmed, and it is the first quantitative handle on defect one: the reason the relation
*count* is only a selector is that a single count mixes contributions from different
families, whereas **ledger multiplicity is a cleaner predictor**. It does not resolve the
n = 64 inversion — that would need the same two-ledger decomposition there — but it points
at why a single count could not have worked.

---

## CITATION AUDIT OF THE BRIEF AND THE SCAN — **I LOOKED** (R298)

Nine checkable citations. **Zero load-bearing errors.**

The scan's n = 64 list, its 24 distinct norms, the no-zero-norm claim, the λ²=3 ⟺ weight-3
unpacking, the inversion, the 128-relation threshold gap, the support-4-is-always-char-0
observation, Lam–Leung's role and the arXiv identifier as quoted, and the brief's cost
figures for C(128,8) — all check out. The scan's own three admissions in its §2.5 are
honest and all three reproduce.

**One correction, to the brief's framing rather than to a citation.** The brief calls the
mechanism "the weight-3 criterion". §5b shows that is too narrow: weight-3 is the family
for *one* lattice at *one* order, and the stratum measured here is governed by a different
family under the same mechanism. **The mechanism is the norm ledger; weight-3 is one
instance of it.**

## SPAN (R294) — two cells, and say so

**Two n. That is a span of two.** The weight-3 ledger is now verified at n = 64 and n = 128;
the unsigned weight-4 ledger at order 64 is verified at one cell only. Nothing here reaches
w > 2, and nothing here touches the prize's q.

## THE STANDING PRICE — unchanged

The mechanism is the **norm-ledger/cutoff shape**: **q = 1 only**, vacuous at the prize by
~10.5M bits, and pointing the **wrong way** for harith — it locates where Λ_max is *large*,
not where it is zero. This round tests transport. It does not attack the prize.
**BIT-GAIN 0.0000. NO ROUTE MINTED.**

**Rendering-map law**: no rendering map invoked — every object is an integer, a subset of
Z/n, or an element of Z[ζ_n].

**Gate counts derived fresh** from `corpus/ledger.json`: counting law **409** applications /
**0** passes; rendering map **50** invocations / **0** maps. Ledger **810 → 812**
(+2 claims, 3 typed edges), lint **0 problem(s) / 812 claims**.

**Views**: `git diff --stat corpus/views/` checked against HEAD before commit; typed-link
counts rise, not fall. Regenerations left out of the commit as in R303/R306–R311.
