# THE PRIZE — ROUND 327 (audit): **what the qubit-factorisation divergence actually returned to the prize** — scored round by round against the state at R303–305 (`INSIGHTS.md`'s 27 and the terminal chain ending at Open 287-B), the answer is **one channel and one framing**: `307-A`'s *bond dimension = Prony rank*, which came back eleven rounds later as the **degeneracy classifier** for the all-words problem (322-B/323-A), and `316-A`'s `\ell_2`-versus-Hamming reading; **everything else quantum, factoring and challenge-facing returned nothing to the prize** — while the period's three real prize gains (**318-B/C** the rung-2 ceiling *is* the allowance, **321-A** the exact list condition, **326** the terminal statement relocated) all came from **returning to the combinatorics**; and the divergence's flagship, `317-B`'s `2^{28.63}` certificate, was **mis-aimed for three rounds** — it proves the zero-relation form, which the AM–GM floor already gives, and not 287-B

**2026-08-18.** Instruction: see what `INSIGHTS.md` and the terminal proof chain were, and what the
rounds since have contributed to the prize.

---

## 1. The state we diverged from (R303–305)

**The terminal chain**, everything above the last line proved or verified:

```
281-B/C  ->  287-A (verified R303)  ->  303-A (parity: the sum runs over q*p)
302-A (ladder collapse)  ->  304-A (generator lemma)  ->  305-A (flatness forced)
--------------------------------------------------------------------------------
OPEN 287-B:   sum_{eps in q*p \ 0, ternary, even w}  2^{-w(eps)}  <=  0.918
```

**`INSIGHTS.md`** (27 insights, five groups, written at R303) closed with:

> *the prize is a one-bit question about whether one named prime is transparent to a structure that
> every other prime can see is empty — and everything else is now bookkeeping around that sentence.*

That is the benchmark. Twenty-one rounds later, is it still the sentence?

## 2. The scorecard

| round | what it was | **for the prize** |
|---|---|---|
| 306 | the qubit factorisation explored | **framing only** — sharpened Insight 6 (*free = Clifford = enumerable*); the one-loop margin as a symmetry-sector density of states is a restatement of a known constant |
| **307** | what it is *for* | **YES, and it is the one channel.** `307-A`: bond dimension `=` **Prony rank**. Returned at 322-B/323-A as the degeneracy classifier |
| 308 | Short-PIP, quantum poly time | **no** — decides the *zero-relation* form for a given field, i.e. 301-A's statement, which R326 shows is not 287-B |
| 309 | LO, Pascal, flatness are one object | **framing** — correct and useful vocabulary; no bound moved |
| **310** | Algorithm F, run | **YES.** `w = 16` short by `7.8` bits, **and the band is `w = 16` alone** — corrected `THE_ALGORITHM`'s "`w ≤ 25`". R326 then used it |
| **311** | Algorithm E, run | **YES, modestly.** Zero relations at model scale; the design scaling `\log_2p = 2h` makes the floor level-independent |
| **312** | the fold runs; the cost table corrected | **YES** for `(3/4)^h` and the `2^{21}` correction; **312-E** (the challenge identity) is outward |
| 313 | RSA / Shor positioning | **no** — outward, and correctly so |
| 314 | the Fiber Lemma applied to Shor | **no** for the prize; it *confirmed* 307-A's invariant, which is why 307 counts and 314 does not |
| 315 | adjusted for factoring, NFS | **no** — outward |
| 316 | `QUANTUM_DIRECTIONS` | **`316-A` only** — `\ell_2` proximity is one stabilizer measurement, so the proximity gap is the price of Hamming. The Grover/claw/Q3–Q6 material is outward |
| **317** | `λ_1^2` exact; the node count | **half.** `317-A` (`λ_1^2 ≈ 126`, `7.9×` headroom, R170 corrected) is real. **`317-B` was mis-aimed** — see §4 |
| **318** | **correction** | **YES, the largest of the period.** Attack sides already PROVED; and `318-B/C`: `ε^*|𝔽| = 2^{127} = 2^{\#\text{pairs}}` — the design sits **exactly on the ceiling** of the rung-2 construction |
| 319 | all-words as a max-fibre problem | **YES**, after retraction: `319-C/320-D`'s char-0/char-`p` split is visible directly in fibre data |
| **320** | R125 derived | **YES.** `h_m(S) = (-1)^me_m(S^c)`; the free condition is the `μ_n`-valued **complement product**, a `ℤ/n` condition worth `8` bits against `255`; one-shot-ness derived |
| **321** | the residual condition | **YES.** `|Λ(w)|` counts complements whose symmetric-function vector is orthogonal to `s-k` cyclic windows — the word reduced from `n` field elements to `s-k` linear forms |
| **322** | the section/codeword split | **YES.** `\#\text{sets} = \sum_c\binom{|A_c|}{s}` vs `|Λ| = \#\{c:|A_c|≥s\}` — R136's excess profile, and the trap we fell into and climbed out of |
| **323** | the Prony law | **YES.** Exact at seven ranks: rank-`r` Prony window ⟹ `C(n-r,|T|-r)` sets and **one** codeword. *This is 307-A cashing in* |
| 324–325 | PR review; the two identifications | **bookkeeping and positioning** |
| **326** | the recalibration | **YES.** 287-B is a **theta bound at `q = 1/2`**, mass at `w ≈ 64`, `48` above the floor |

**Tally: eleven rounds moved the prize, six were outward, four were framing or bookkeeping.**

## 3. What the divergence actually returned — one channel and one framing

> ### **327-A.** The qubit-factorisation branch paid the prize back through **exactly one channel**: `307-A`'s *bond dimension = Prony rank*, which reappeared eleven rounds later as the **degeneracy classifier** for Reed–Solomon words (322-B), then as an exact law (323-A). Plus one framing, `316-A`. Everything else — 308, 313, 314, 315, most of 316, 312-E and the whole challenge/factoring arc — returned **nothing to the prize**, and belongs where it now sits, in `SESSION_303_325_CONTRIBUTIONS_ELSEWHERE.md`.

> ### **327-B.** The period's three largest prize gains — `318-B/C`, `321-A`, `326` — all came from **returning to the combinatorics**. None used a quantum idea. The divergence's value was real but it was *outward*, and the prize was moved by going back.

## 4. What it cost — the flagship was mis-aimed

`317-B`'s `2^{28.63}`-node certificate was the divergence's headline: the given-field question made
routine. It stood for three rounds before R326 priced it against the terminal statement:

- it certifies **no ternary vector with `\|v\|^2 ≤ 16`** — which the AM–GM floor `w ≥ p^{1/64} = 15.83`
  already proves;
- Open 287-B's **theta mass sits at `w ≈ 64`**, and certifying to there costs `2^{64.70}`.

> ### **327-C.** The certificate is a real proof of the **zero-relation** form (301-A / 288-A / 143-A's chain) and it is worth having. It is **not** a step toward 287-B, and for three rounds it was reported as though the given-field question were the terminal one. **Insight 14 — "the wall is the selection problem" — needs its own correction: the wall is a *counting bound at weight 64*, and selection is how it was described when only the low band was visible.**

## 5. `INSIGHTS.md`, updated

| insight | status after 306–326 |
|---|---|
| **6** *free = Clifford = enumerable* | **sharpened** — 307-A gives the measure: bond dimension = Prony rank, and 323-A makes it an exact law for RS words |
| **14** *the wall is the selection problem* | **CORRECTED** — the wall is a theta bound at `q=1/2` whose mass is at `w ≈ 64` (326). Selection was the low-band description of it |
| **20** *one vector, one prime* | **quantified** — `(3/4)^{128} = 2^{-53.12}` counts them; the budget weights them and gives `2^{128}/p = 2^{-127}` |
| **21** *the vacuum was the toll of a road no longer taken* | **stands, and is now doubled** — 318-C shows the rung-2 residual is not a toll at all but a **design identity**: `ε^*|𝔽| = 2^{\#\text{pairs}}` |
| **22** *the prize and PQC share one lattice, in opposite directions* | **strengthened to three problems and given a sign** — prize / Ideal Lattice Challenge / NFS polyselect are one matrix (312-E, 315-A), and 315-B names the direction: we minimise `Δ`, factoring maximises it |
| **26** *corrections are fuel* | **nine more**, four of them mine |

**Three insights to add:**

> **28. The floor is not the mass.** Every instrument the campaign built acts at the weight floor;
> the terminal statement's mass is `48` units above it. A tool's *reach* must be checked against the
> quantity it is meant to bound, not against the quantity it is easiest to bound.
>
> **29. An emptiness certificate and a mass bound are different objects.** They need different
> instruments — enumeration for the first, a theta/smoothing argument for the second — and a cheap
> certificate for the wrong one reads exactly like progress.
>
> **30. Outward work is real work, and it is not this work.** Six rounds of genuine results
> (the Fiber Lemma, the NFS identity, the challenge verification) moved the prize by zero. Keeping
> them in a separate file is not modesty; it is the only way the prize ledger stays honest.

## 6. Where the prize stands, and what is next

Unchanged from R326, now with the audit behind it:

1. **287-B needs a theta-series upper bound at `q = 1/2`**, not an emptiness certificate.
2. Three assets are **unused in every bound the campaign has**: the **ternary restriction**
   (`11.5` bits), the **`𝔮` factor** and **even parity** (both 303-A).
3. The all-words half has a new exact condition (321-A) and one open stratum (`r > s-k`, 323-D).

**The next round should be at weight 64, on ternary vectors in `𝔮𝔭`, and it should be a bound.**

---

## Fences

- The scorecard is a judgement call per round; the *criterion* is fixed and stated — did it move a
  bound, a proof, or the terminal statement's shape — and applying it is where anyone could disagree.
- `327-A`'s "exactly one channel" excludes framing gains, which are real but unmeasurable; `316-A`
  is listed separately for that reason.
- `327-C`'s correction of Insight 14 does not retract the selection problem — it says selection was
  the low-band face of a counting bound, and the counting bound is the general statement.
- R326's theta estimates remain **heuristics**; nothing in this audit is a new bound.
- No subagents, no workflows, no ledger claims.

**The prize is not proved.** And the honest answer to "what did the divergence buy the prize?" is:
**one invariant, one framing, and a clear view of which of our instruments point at the wrong
quantity.**
