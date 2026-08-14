# FUNDAMENTALS: what closes the proofs — with the first all-fields closure of a cell, run today
**2026-08-14.** Requested: the fundamentals that would close the prize proofs, the deep elementary
structures, physical inspiration, new decisive experiments (run), and a literature-review prompt.
Three experiments ran here today (E1, E3, E4) and one of them **closed a cell for every field**:
the complete accident spectrum of `(M=16, D=1)` is **eleven primes with `P_max = 881`** — for
every prime `p > 881`, `W(16,1,p) = 256` exactly, two-sidedly, unconditionally. "Almost all
fields" became "all fields" by a finite audit. The other two experiments killed one candidate
fundamental (rank/matroid accounting — vacuous) and refined the surviving one (incidence data =
bounded-height cyclotomic expressions). Lit prompt: `notes/LITREVIEW_PROMPT_20260814.md`.
HANDOFF untouched.

---

## 1. What "closing" means — the five components

| # | component | what closes it | status after today |
|---|---|---|---|
| C1 | almost-all-fields model theorem | parity + norm-mass + Markov, written referee-ready | assembled; writing task |
| C2 | accidents ("almost all" → "all") | **finite audit per support size** — the norm catalogue is finite and height-bounded, so the exceptional-field set is listable | **closed at `M=16` today (E1)**; `M=32` registered for laptop; general `M` = effective primitive-divisor bounds |
| C3 | the transfer (model → `(j,h,level)`) | Theorem-H-style bookkeeping completion | combinatorial, unstarted as a single writeup |
| C4 | basin (generic lines beyond Johnson) | prove rich lines' incidence data lives in a **field-independent catalogue** of bounded-height cyclotomic expressions — then C1's averaging crosses the field-averaging boundary | E3+E4 today: rank route dead, catalogue route strengthened; cross-field fingerprint test registered |
| C5 | harvest `O(1)` | likely a corollary of C4's catalogue being finite per seed | measured only |

## 2. Residue 1 closed at a cell: the accident spectrum is finite and tiny (E1)

`experiments/accident_spectrum_20260814.py`, data `notes/data_accident_spectrum.txt`. The `±1`
patterns at `M=16` reduce to the ternary catalogue (6,560 nonzero values, `|Norm| ≤ 8⁸`), so the
exceptional set is a **terminating computation**:

> **The complete accident spectrum of `(16,1)` is `{17, 97, 113, 193, 241, 337, 353, 401, 433,
> 577, 881}` — eleven primes. For every `p > 881`, `W(16,1,p) = 256` exactly.**

Every check landed: the six laptop-measured accidents are exactly the spectrum's members in the
measured window (nothing missed, nothing extra); the **orbit quantization** `A(p) = 32·k`
(rotation × global flip) predicted `A` from the catalogue **exactly 8/8** (32, 96, 128, 128, 64,
32 at the six, plus both largest members); the control prime 1009 has `A = 0`; and the octave
density table shows the accidents *end* — zero in every octave above `2^10`.

**The fundamental this reveals:** the accident set at fixed support `M` is the set of prime
divisors of a *finite, height-bounded* norm catalogue — so it is finite with an explicit
terminus, and the general-`M` question is **effective primitive-divisor theory** (Zsygmondy /
Bilu–Hanson–Voutier / Stewart territory): bound the largest prime factor of
`Norm(Σ ε_c ζ_M^c)` over ternary `ε`. The prize's top levels (small `M_ℓ`) are finitely
auditable in exactly this way; the mid-levels need the effective bounds. **Registered laptop
item:** the `M=32` audit — `3^16 ≈ 43M` norms `≤ 16^16`, factorable overnight — would close a
second cell for all fields and give the first data point on how `P_max(M)` grows.

## 3. Residue 2: the rank route dies, the catalogue route sharpens (E3, E4)

**E3 (dependency spectrum)** — a clean decisive *negative*. Every rich line — skeleton and
25-incidence hybrid alike — has constraint-system rank **exactly 27**, which is the existence
bound (ambient `(𝒞^⊥)²` = 28, minus 1 for the line's own solution); EXCESS = 1 uniformly, gas
lines at full rank. Dependency accounting is **tautologically saturated by existence** and
carries no signal that separates crystal from gas: the matroid/rigidity fundamental is vacuous
as posed. Realizability of incidence data — which data admits a common solution — is the whole
question, and realizability is arithmetic.

**E4 (γ-torsion probe)** — the surviving fundamental, refined. Registered "bad γ's concentrate
on 2-power orders": half right. `(13,4)`: **16/16 bad γ's have 2-power order** (vs uniform
baseline 1/3). `(9,4)` and `(8,5)`: **every bad γ has the same order, 96** — not torsion, but
the constant-order signature of a **torsion coset**, i.e. values `c·w^j` of fixed cyclotomic
expressions. (The hybrid row of E4 is invalid — that greedy lacked the pair-far filter and
drifted to a pair-close line; the skeleton rows are the finding.) Both patterns support the same
refined statement:

> **C4 (the catalogue conjecture, sharpened).** For rich lines, the incidence data — supports
> *and* bad γ's — consists of values at `w` of finitely many bounded-height elements of
> `ℤ[ζ_M]`. Then the data is field-independent, the parity+norms+Markov averaging applies to
> *lines*, and the field-averaging boundary is crossed.

**The decisive next test (registered, laptop-cheap): cross-field γ-matching.** Run the same
pencil `(a,b)` at two primes `p ≠ p′` and check that the bad-γ sets are images of the *same*
cyclotomic expressions (match `γ` at `p` to `γ′` at `p′` through the two embeddings of `ζ_M`).
A positive match is direct evidence that skeleton incidence data is catalogue-valued; extending
the match to *harvest* champions tests whether the halo is catalogue-valued too — which is
exactly C5.

## 4. Physics: the mapping that paid, updated by today's data

The accident density table corrects the physics: the tail is **empty** above `2^10` — this is
not Anderson localization or a Lifshitz tail (no disorder, no exponential tail). The right
picture is a **crystalline insulator with a hard gap and finitely many mid-gap impurity
levels**: band = comb, gap = the accident-free region, impurities = the eleven listed primes,
each with a quantized occupation (`A/32 ∈ {1,…,4}` = unit-cell count — nucleation in whole unit
cells). The physical intuition made a prediction — "impurity states have bounded energy" — and
E1 proved its avatar: `P_max` finite. The other mappings that continue to earn: **Umklapp** =
the moment refinement (moments sharing a factor with `M` scatter the extras out of the gap);
**doping** = the `T(p)` floor price for non-2-power domains; **heterogeneous nucleation** = the
impurity primes seeding finite crystallites where homogeneous nucleation (bulk accidents) is
forbidden. The one physics question the data now poses back: is there a **gap law** — does
`P_max(M)` grow like the catalogue height (`~M^{φ(M)/2}`-ish, "deep gap") or much slower
("shallow gap")? The `M=32` audit measures it.

## 5. The geometry, one sentence deeper

Everything measured this week says the object is *simpler* than the program feared: a flat
incidence problem with exactly two populations, whose structured population is generated by the
domain's quotient tower (the floor is the fold), whose exceptional arithmetic is finite per
scale (E1), and whose remaining open face — generic lines — shows every sign of being
catalogue-valued (E4) with existence-saturated linear algebra (E3). The deep elementary
structure candidate, in one line: **everything rich is the value at `w` of a bounded-height
cyclotomic object, and everything else is annealed.** That single sentence, proved, is the
prize's safety half on smooth domains.

**Fences.** E1's closure is complete and unconditional at `(16,1)` — but it is one cell of the
model, not the code; the `A(p)` identification is exact at all 8 checked primes and the spectrum
membership argument (Galois-stability of the catalogue) covers the rest. E3's negative is at one
cell; its "rank ≤ existence bound" observation is a proof, the vacuity conclusion an inference.
E4's registered prediction was half-refuted; the coset reading of constant order 96 is an
interpretation pending the cross-field test; the hybrid row is discarded for the stated script
inconsistency. §4 is naming, §5 is a conjecture. Nothing here closes the strip; C2 closed one
cell of it for all fields, which is the first closure of that kind in the program. HANDOFF
untouched per instruction.
