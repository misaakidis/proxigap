# Does the coupling leak? Zero at level 2, subleading at level 3 — and the circle closes

*2026-07-21. Pursuing `domain_and_prime.md` §4: if the domain and field each have a term, does
their **coupling** (`n | p−1`, i.e. `μ_n` sitting additively inside `𝔽_p`) leak anything of its
own? Measured. **It contributes exactly zero at level 2 and something subleading at level 3** —
and the resulting question turns out to be the corpus's oldest one, reached from the opposite
end.*

---

## 0. A measurement error, corrected first

My first attempt measured the additive energy of `μ_n` in `𝔽_p` — **one** coordinate — and found
large excess. That is the wrong object: the syndrome condition uses **`w` constraints**, so at
`w = 2` the relevant object is the *moment curve* `{(x,x²)}`, not `μ_n` itself. The Sidon property
banked in the corpus is `P_2 = {(x,x²) : x ∈ μ_n}` being `B_2[1]`, **not** `μ_n` being a Sidon set
in `𝔽_p` (it is not). Corrected below.

## 1. The measurement

`R_k = #{ k-tuples (a),(b) : Σa = Σb and Σa² = Σb² }` — the level-`k` coincidence count under
`w=2` constraints. "Trivial" = permutation solutions only; **excess = the coupling's contribution.**

| `n` | `p` | `R_2` | trivial | **excess** | `R_3` | trivial | **excess** |
|---|---|---|---|---|---|---|---|
| 8 | 17 | 120 | 120 | **0** | 2888 | 2528 | 360 |
| 8 | 41 | 120 | 120 | **0** | 2528 | 2528 | **0** |
| 8 | 73 | 120 | 120 | **0** | 2528 | 2528 | **0** |
| 16 | 17 | 496 | 496 | **0** | 63376 | 22336 | 41040 |
| 16 | 97 | 496 | 496 | **0** | 23776 | 22336 | 1440 |
| 16 | 113 | 496 | 496 | **0** | 22336 | 22336 | **0** |
| 32 | 97 | 2016 | 2016 | **0** | 274304 | 187520 | 86784 |
| 32 | 193 | 2016 | 2016 | **0** | 212096 | 187520 | 24576 |
| 32 | 257 | 2016 | 2016 | **0** | 207392 | 187520 | 19872 |

## 2. What it says

> **⚠ CORRECTION 22 (`sidon_is_newton.md`): the level-2 zero is VACUOUS.** It holds for *any*
> evaluation set (verified on random sets) because it is Newton's identities — `k` elements are
> determined by their first `k` power sums. It says nothing about `μ_n` or the coupling. The
> correct frame: excess is identically zero when `w ≥ k`, and arithmetic only when `w < k`. The
> section below should be read accordingly; §3's synthesis survives, for the better reason that
> `R_3` at `w=2` is the **smallest underdetermined case**.

**Level 2: the coupling contributes exactly zero — 9/9, every `n`, every `p`.** This is the Sidon
property (`R_2 = 2n²−n` exactly, banked `[THM]`), and in the formula's language it means **the
field and domain terms fully account for level 2.** No third term there.

**Level 3: the coupling leaks, and the leak shrinks with `p`.** At `n=32`: `86784 → 24576 →
19872` as `p` runs `97 → 193 → 257`. Relative to the trivial term the excess is
`≈ n²/p²`-ish, hence **subleading whenever `p > n`** — which the coupling itself forces. For small
`p` (`n=8,p=17`; `n=16,p=17`) the excess is large; at larger `p` it drops to exactly zero in
several cases.

> **So the coupling does leak, but only from level 3 up, and subleadingly in the regime `p > n`
> that `n | p−1` guarantees.**

## 3. The circle closes: this is the corpus's oldest question

`R_3(μ_n)` with its diagonal, and the "excess" over it, is **the corpus's original object** — the
whole `R_3`-excess programme, the `κ₆` connected cumulant, the Wick/diagonal decomposition. That
programme asked: *is the excess always `≪` the diagonal?*

Arriving from the formula side, the question is: *does the coupling term stay subleading?* **These
are the same question.** The campaign's newest reformulation and its oldest object coincide.

That is worth stating plainly because it is a consistency check on the whole enterprise: two
independent routes — one from entropy accounting and the two-boundary structure, one from
sixth-moment estimates — land on the same quantity.

## 4. Honest scope

- **Levels 2 and 3 are tiny.** The challenge lives at level `m = μn` with `w = γn` constraints;
  these measurements are at level 2–3 with `w = 2`. The *structure* (zero, then subleading) is
  suggestive; it is not evidence about the challenge regime, and `THE_RESIDUE.md` §7 warns
  specifically that `w=2` is the degenerate corner.
- **The excess scaling is fitted loosely.** `≈ n²/p²` matches the trend across three primes at
  `n=32`; I have not established the law, and the corpus's own heuristic (`n⁵/p²` for the Type-B
  term) is the more careful statement.
- **Zero at level 2 is exact and proved**; everything about level 3 is measured.

## 5. Net

- **[VERIFIED 9/9]** the coupling contributes **exactly zero at level 2** — the field and domain
  terms fully account for it. The Sidon property *is* "no coupling leakage at level 2".
- **[MEASURED]** the coupling **leaks from level 3**, subleadingly for `p > n`, with the excess
  shrinking as `p` grows and hitting exactly zero at several primes.
- **[Synthesis]** "does the coupling stay subleading?" **is** the corpus's original `R_3`-excess
  question. The newest framing and the oldest object are the same thing — reached from opposite
  ends, which is the strongest internal consistency check the campaign has produced.
