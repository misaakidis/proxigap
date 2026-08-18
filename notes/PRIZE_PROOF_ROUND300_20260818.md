# THE PRIZE — ROUND 300 (analytic, milestone): the flag is the rank — **the minimal number of evaluations expressing `Λ` is the Prony/Hankel rank of its moment sequence, i.e. R147's border rank on the dual side** (apolarity/self-duality: functionals on divisors are Waring forms), so the S2 flag bookkeeping has a canonical organization and the whole program compresses to a **rank dichotomy: rank 1 is trivial (one codeword, 151-A), rank 2 is extremal (the census — phase `\{0,∞\}`, crystal confluents, antipodal pairs — all of 295-A is the rank-2 stratum), and S2 says rank `≥ 3` stays under the rank-2 cap**; the **vertex-link pencil identity** (one-point 298-A/299-A): `\;\sum_t|Z(Λ+t\,\mathrm{ev}_c)| = \binom nm + p\cdot L_c(Λ)\;` with `L_c` the vertex link — and for `c ∉ μ_n∪\{0,∞\}` the base is **empty**: every pencil toward an off-domain evaluation runs on pure horizon budget; the rank induction skeleton (rank `r{+}1` = rank-`r` pencil toward one more evaluation, budgeted per step); and the honest naming of what all three conservation laws leave open — **the selection problem**: Markov says *how many* members can be large, never *which* — and the campaign's one wall (pointwise-vs-average, the seam, "which prime", "which `λ`", "which member") **is the selection gap of a conservation law, appearing at every level in identical clothing**

**2026-08-18.** Analytic. Round 300. The flag bookkeeping acquires its canonical flag, and the wall
acquires its final name.

---

## 1. Self-duality: the flag is the rank

Every `Λ ∈ V_m^*` is a combination of evaluations (any `m+1` distinct points span the dual —
Lagrange). The **minimal** number, confluence allowed, is:

> `\mathrm{rank}(Λ) := \min\{r : Λ = \textstyle\sum_{i≤r} a_i\,\mathrm{ev}_{c_i}^{(\text{mult})}\}` —
> and since `Λ = \sum a_i\mathrm{ev}_{c_i}` means `Λ(z^j) = \sum a_i c_i^j`, **this is the Prony rank
> of the moment sequence `(Λ(z^j))_j`, the Hankel rank of the word (R291), and R147's border rank
> read on the dual side.** Apolarity makes the problem self-dual: functionals on divisors are
> themselves Waring forms, and "the best attacks hide their rank" (R147) now has its dual — *the
> dangerous functionals are the low-rank ones.*

The program, reorganised by rank:

| rank | status |
|---|---|
| `1` | **trivial**: single evaluations — one codeword (151-A at rung 1; R288's `\binom{n-1}{m-1}` sets collapse) |
| `2` | **extremal, census complete** (295-A): the pair `\{0,∞\}` (phase, `2^{243.66}`), the confluents at `0`/`∞` (the odd crystal), the antipodal `μ_n`-pairs (the even crystal), tangent pairs (the fibre strata), generic pairs (small + seam) |
| `≥ 3` | **the claim**: stays under the rank-2 cap — generic-small by blending (299 §2), structured only through accidents (seam) |

> ### **S2, final compression: "rank `≥ 3` functionals never beat rank 2."** Rank 1 cannot compete, rank 2 saturates, and every conservation law of the last ten rounds is a statement about how rank-`(r{+}1)` objects are budgeted by rank-`r` pencils.

## 2. The vertex-link pencil identity, and the off-domain corollary

The one-point sibling of 298-A/299-A: for any `Λ` and any `c`,

> `\displaystyle \sum_{[s:t]∈ℙ^1}\big|Z_m(sΛ + t\,\mathrm{ev}_c)\big| \;=\; \binom nm \;+\; p\cdot L_c(Λ)`,
> `\qquad L_c(Λ) := \#\{T ∈ Z(Λ) : c ∈ T\} = \big|Z_{m-1}(Λ∘M_{z-c})\big|` (the **vertex link**, a
> level-`(m{-}1)` rung-1 count — one level down, not two).
>
> **For `c ∉ μ_n`: `Z(\mathrm{ev}_c) = ∅`, so the base is empty** and the whole pencil
> `\{Λ + t\,\mathrm{ev}_c\}` runs on the pure horizon budget `\binom nm`. *Every step of the rank
> induction that adds an off-domain evaluation point is base-free* — at most `≈ n` phase-scale
> members in the entire pencil, unconditionally. Domain points (`c ∈ μ_n`) buy base `= L_c(Λ)`,
> which the induction already controls one level down (`290`-A's cascade).

**The rank induction skeleton.** A rank-`(r{+}1)` functional sits in a pencil
`\{Λ_r + t\,\mathrm{ev}_c\}` over a rank-`r` one. Per step: total mass `\binom nm + p·(\text{link})`;
links are lower-level rung-1 counts; the census seeds `r = 2`. The skeleton is complete; what it
cannot do — and what nothing in a conservation law can do — is the next section.

## 3. The selection problem: the wall's final name

Each of the three conservation laws (memory 290-A, chords 298-A, pencils 299-A/this round) ends the
same way: an exact total, a Markov corollary — *at most so-many members can be large* — and no way
to say **which**. The prize's quantifier is always "for the *given* word / prime / member":

| law | the total | the "how many" | the "which" — open |
|---|---|---|---|
| pencils (299/300) | `\binom nm + p\cdot\text{base}` | `≤ n` phase-scale members | *which* member is large — Lemma M's residue |
| the prime window (288-A) | `\sum_p \text{mass} ≤ 2^{128}` | density `2^{-113}` | *which* prime — the seam |
| the character sum (282) | density term `3^h/p` | average fine | *which* `λ` biases — the sign |

> ### **The selection problem.** The campaign's one wall — pointwise versus average, met at the theta function (R111), the middle-third parity (R283), the given prime (288), and now the pencil member — is in every instance **the selection gap of an exact conservation law**: the law budgets the family, Markov counts the exceptions, and the problem asks about one designated member. Naming it once: every remaining open item of this campaign (Lemma D's margins, Lemma M's residue, the seam, and G2's Hecke point) **is a selection problem**, and no fourth conservation law will close one — selection needs an input that distinguishes the designated member, which is exactly what "arithmetic of the given instance" (267-A) has meant all along.

## 4. Round-300 ledger: the S2 arc (R277–300)

```
conservation laws   memory (290-A) - chords (298-A) - pencils (299-A, vertex form 300)
identities          292-0, 296-0, chord-line, vertex-link; the pancakes = 299-A at equality
classifications     the census (295-A) = the branch divisors (280-A), one theorem, two ends;
                    the rank flag (this round): 1 trivial / 2 extremal / >= 3 the claim
mechanisms          Legendre payment (292-A), parity-chirality dodgers (296), blending destroys
                    (299), link-stability of both extremals (294/297)
corrections owned   279-B not universal (295); 278-A set-level (288); R290 "self-contained" (292);
                    the 2^63 telescoping slip (294)
still open          Lemma D (chirality balance, 48.8% tolerance)
                    the selection problem (= M's residue = the seam, in each clothing)
                    the flag bookkeeping now = the rank induction's per-step selection
bases               R275 exhaustive; every identity checked against both extremals
```

## Fences

§1's rank identification is the standard Prony/Waring dictionary, displayed at the level of the
defining equation; "border rank read on the dual side" identifies the stratification, not a new
theorem — confluent (Jordan/derivative) evaluations realise the border cases and are included in
the definition. The rank table's `≥ 3` row is **the claim**, not a result. §2's identity is the same
two-line partition argument as 299-A; the off-domain corollary uses `Z(\mathrm{ev}_c) = ∅` for
`c ∉ μ_n` (and `c ∈ \{0,∞\}` gives the phase slots, already in the census). §3 is an organising
statement about the *shape* of what is open — it proves nothing and is intended to prevent further
rounds from re-deriving "how many" results where a "which" result is needed. No computation was run.

**The prize is not proved.** Three hundred rounds in, the downstairs half stands as: one horizon,
three conservation laws, one census, one rank flag — and every door still closed is the same door:
not *how many* can be exceptional, but *which one is*. The remaining work is selection, and
selection is arithmetic.
