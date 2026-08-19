# THE PRIZE — ROUND 392 (analytic; the CA technique lifted one level, in the ultrametric): **yes — the one-witness-one-challenge lemma lifts from challenges to challenge–codeword pairs: on a dust line whose direction has a trivial dust-list, every witness set determines at most ONE stray pair `(γ, c)` — proved by the same subtraction that proved 331-A1 — and the failure case is itself a single-word dust stray of the direction, so the pencil problem collapses one more level: `\;T4\text{-dust} \Longleftarrow T3\text{-dust for directions} + \text{one solvable-set family}\;` — and the solvable-set family is a ONE-equation locus on windows, exactly the object the established ultrametric machine (boundary tower, surgery, scheduled ladder, dirt scalar, per-size Markov) was built to process** — **(392-A, the lifted lemma, proved)** let `(u,v)` be a dust line whose direction is dust-list-trivial (`Λ(𝒞, 126/256, v) = \{0\}`); then every `130`-set `S` carries at most one stray pair: two solutions `(γ,c) ≠ (γ',c')` on the same `S` give, by subtraction, the codeword `d = (c-c')/(γ-γ')` agreeing with `v` on **all** of `S` (`d = v` on `S∩T_0`, `d = 0 = v` off `T_0`), so `d ∈ Λ(v)∖\{0\}` — empty by hypothesis; the degenerate case `v|_{S∩T_0} = 0` makes the pair agree on `S` (the mutual clause deletes it: `S` was never a witness) — **331-A1's proof, verbatim, one level up**; **(392-B, the collapse of levels)** the hypothesis' failure is a *single-word* dust stray of the direction `v`: pencil strays reduce to word strays — the MCA-over-CA increment, already reduced from all lines to dust pencils (390), now reduces from dust pencils to **dust words**: `T3`-dust for the (one-per-line) directions is the entire remaining combinatorial base; **(392-C, the ultrametric count)** under 392-A each stray injects (lex-first witness) into the **solvable-set family**: the `130`-windows where the `130 × 129` dust interpolation system degenerates — one polynomial condition on `S` — a family of exactly the shape the campaign's machine processes: boundary-tower grading, surgery compression, scheduled stratum `≈` crystal `= 2^{124.15} < 2^{127}`, dirt isolated in the same per-prime scalar, per-size Markov over primes; **(392-D)** the assembled architecture: `\;ε_{\rm mca} = ε_{\rm ca}` (collapse, proved) `+` strays; strays `≤` solvable sets (392-A/C, per direction-trivial line) `+` direction-stray lines (routed to T3-dust); **the whole universal half now rests on two instances of one playbook** — the dyadic family's ledger (done, a.a. primes) rerun on the solvable-set family, and T3-dust for single words

**2026-08-19.** Analytic; no computation. Answers "can we solve in the ultrametric, CA
techniques one direction above" — the lemma lifts, the level collapses, and the residue lands
on the machine already built. Sources: 331-A1, 390, the paper's dichotomy, 386's playbook.

---

## 1. 392-A — one witness, one stray pair [proved]

> **Lemma.** Let `(u, v)` be a translated correlated line (both supported on `T_0`,
> `|T_0| ≤ 126`) with `Λ(𝒞, 126/256, v) = \{0\}`. Then every set `S`, `|S| ≥ 130`, admits at
> most one pair `(γ, c)`, `c ∈ 𝒞`, with `u + γv = c` on `S` and the pair `(u,v)` not agreeing
> on `S`.
>
> *Proof.* Two solutions with `γ = γ'` give `c - c'` vanishing on `S` (`≥ 130 > 127` zeros):
> `c = c'`. With `γ ≠ γ'`: on `S ∩ T_0`, `c - c' = (γ-γ')v`; off `T_0` both vanish; so
> `d := (c-c')/(γ-γ') ∈ 𝒞` agrees with `v` on all of `S`, i.e. `d ∈ Λ(𝒞, 126/256, v)`. If
> `d ≠ 0` — contradiction with the hypothesis. If `d = 0` then `v` vanishes on `S ∩ T_0`, so
> `v` agrees with `0` on `S` and `u` agrees with `c` on `S` (`u = c` on `S∩T_0` since the
> member equals `u` there; both vanish off `T_0`): the **pair agrees on `S`**, and the mutual
> clause deletes `S` — it was never a witness. ∎

The proof is 331-A1's subtraction, applied one level up: there, two members sharing a set
forced pair agreement; here, two *stray pairs* sharing a set force a nonzero codeword into the
direction's own dust-list. The CA technique, one direction above, exactly as asked.

## 2. 392-B — the level collapse

The lemma's only hypothesis is about a **single word** — the direction `v`. So the reduction
chain now reads:

```
all lines  --(collapse, proved)-->  correlated lines' strays
           --(390, translation)-->  dust pencils
           --(392-A)------------->  dust WORDS (the directions' lists) + set counting
```

Each arrow is proved; the base of the chain is `T3`-dust for single words — one word per line,
the smallest quantifier the universal half has ever stood on. (Lines whose direction *does*
have a nonzero close codeword are routed to that same base: their directions are themselves
the `T3`-dust objects.)

## 3. 392-C — the solvable-set family: one equation, the old machine

Under 392-A, map each stray to the lexicographically first `130`-subset of its agreement set:
injective into

> `\;𝒮(u,v) = \{S : |S| = 130,\ \text{the } 130 \times 129 \text{ system } (c, γ) \text{ on } S \text{ is solvable}\}\;` — **one polynomial condition on the window** (a determinant of the dust interpolation system).

This is precisely the shape the campaign's ultrametric machine was built for: a one-condition
window family, to be processed by the boundary tower (exact grading), surgery compression
(stratum-blind), the scheduled ladder (its cell-closed stratum is crystal-sized,
`2^{124.15} < 2^{127}`), the dirt scalar (all prime dependence in one integer), and per-size
Markov over primes (the 386 playbook, verbatim). The heuristic density of `𝒮` is
`\binom{256}{130}/p = 2^{-3.4}` — generically empty; its content is the structured stratum,
as always, but now for *one* family instead of a taxonomy of pencils.

## 4. 392-D — the assembled architecture

```
eps_pg = eps_ca                     proved (pigeonhole collapse, machine-checked)
eps_mca - eps_ca  <=  per line:
   direction dust-list-trivial:     #strays <= |S(u,v)|      (392-A injection)
   direction has a close codeword:  routed to T3-dust        (392-B)
S(u,v):                             one-equation family -> the dyadic playbook
                                    (ladder + dirt scalar + a.a.-primes Markov)
T3-dust (single words, weight <= 126): THE remaining combinatorial base
```

Two instances of one proved playbook, plus one word-level list statement. The ultrametric
answer to the user's question is *yes, structurally*: the CA lemma lifts, the count moves to
sets (where the antichain machinery is native), and nothing new has to be invented — only the
existing machine re-run on one more family, with the base quantifier shrunk from all lines to
single dust words.

## Fences

392-A is proved as stated; its hypothesis partitions the lines, and the routed case (direction
with a nonzero close codeword) must be *counted*, not just named — the count is over
directions, i.e. `T3`-dust, and double-counting between the two branches should be handled once
in the write-up. 392-C's "the playbook applies" is an architecture claim: the solvable-set
family's determinant must be computed and its scheduled stratum identified before the ladder
and Markov steps are literal — that is the designated next work, not a proved theorem. The
heuristic density is labelled as such. Nothing here bounds `T3`-dust. No experiments run.

**The prize is not proved.** But the universal half now stands on the smallest base yet: one
list statement about single low-weight words, plus one one-equation window family fed to a
machine that has already eaten one of those — and every reduction above the base is a two-line
subtraction of the kind that has never yet failed this campaign.
