# The road to a prize publication: the winning theorem is a FORMULA, the prize's last bits are
# (heuristically) PRIME-DEPENDENT, the exceptions are protected by lattice hardness, and the
# publication ladder has three rungs of which the first is writable now

*My own reasoning round, requested as such. Script: `experiments/orch_publication_arithmetic.py` —
every number below is computed there. Grades are marked inline; the Poisson analysis of §3 is
HEURISTIC and its assumptions are listed where they are used, because this note exists to plan a
publication and a publication cannot contain an unflagged model.*

---

## 1. What theorem actually wins: a formula, not a number

The box asks: *determine* the largest `δ*_C` with `|Λ(C^{≡m}, δ*_C)| ≤ ε*|F|`, per code, for
`|F|` sufficiently large. The realignment showed `δ*_C` cannot be one number — the budget `ε*|F|`
moves with the field while the class family's size does not. So the only possible complete answer
is a **formula**, and the class family already dictates its shape:

> **Candidate answer (the staircase formula).**
> `δ*_C = 1 − ρ − 1/u*`, where `u* = u*(|F|, ε*, ρ)` is the largest dyadic `u` with
> `C(u/2 − 1, ρu/2) ≤ ε*|F|`.

Inside the prize card (`ρ = 1/2`, `ε* = 2^{−128}`, `|F| < 2^{256}`) this is a step function of
`log₂|F|` (computed, part 1 of the script):

| `u*` | for `log₂|F| ∈` | `δ*_class` |
|---|---|---|
| 64 | [156.16, 187.67) | 0.484375 |
| 128 | [187.67, 251.17) | 0.4921875 |
| **256** | **[251.17, 256)** | **0.49609375 ← the prize's headline number** |

Two consequences for the publication:

- **The headline number `1/2 − 1/256` is the value of the formula on the top step only.** A field
  of 250 bits — still inside the card — has candidate answer `1/2 − 1/128`. Any submitted
  resolution that states a single number without the step structure is incomplete, and stating the
  step structure IS new (nothing in [ABF26] §3 states the list-size-`2^{128}` radius as a function
  of `|F|`).
- **"Assuming `|F|` sufficiently large" does not converge**: as `|F| → ∞` at fixed `ε*`, `u* → ∞`
  and `δ*_C → 1 − ρ` (capacity). The challenge is well-posed per code and per card, not in the
  limit. The winning paper must say this once, plainly, and then work at the card.

## 2. The proof obligations: three lemmas, two of them ours already

To prove the formula on the top step, exactly three things are needed:

**L1 (class exactness).** Within coset-derived families, `C(127,64)` is the exact maximum at
`j = 520192`. **Status: DONE** — the comb reduction (char-0 exact), defect rigidity, and
`ClassCeiling`/`GDCeiling` in Lean. This is the corpus's proved asset, and §1's realignment shows
it is the paper's own Theorem 3.15 technology pushed one step further (they exhibit; we
*classify within the class*).

**L2 (upper half / attainment).** The ceiling `C(255,128)` at `j = 520193` is attained — or is not.
If attained, `δ* ≤ 520192/2^{20}` on the top step. **Status: OPEN, construction-shaped.** The broken
block (`A = 4096·129 − 1`) is the whole content. This is decidable at small `n` by exhaustive
search, which makes it the cheapest open obligation in the entire program.

**L3 (lower half / non-class exclusion).** No family at `j = 520192` beats `2^{128}`, i.e. no
received word beats the class family by `28.4×`. **Status: OPEN, and it is the hard core.**
Equivalent (banked, R12) to mod-`p` PTE rigidity with `4.83` bits of slack; reduced this session to
non-antipodal mod-`p` zero-sums among 256th roots of unity.

`Formula = L1 + L2 + L3`. The corpus has been living inside L1 and calling L3 "the prize"; L2 was
identified as its own obligation only in the realignment.

## 3. THE FINDING OF THIS ROUND: the last bits are prime-dependent, with a conservation law

**[HEURISTIC — assumptions: sporadic zero-sum subsets Poissonian with mean `λ(p) = 2^{256}/p`
(the corpus's banked annealed model); each independent sporadic composes with the family and
roughly doubles the fibre; `t` sporadics break the budget iff `t > m(p)`, the margin in bits.
None of the three is proved; the second is the softest.]**

On the top step there is an exact identity (part 2 of the script):

> **`λ(p) · 2^{m(p)} = 2^{256} · ε* / C(127,64) = 2^{4.83} = 28.4`, independent of `p`.**
> **Abundance × margin = the Stirling defect**, everywhere on the step. Where the field is large the
> margin is wide but sporadics are rare; where the field is small sporadics are plentiful but the
> margin is gone. The product is the same `28.4` that has appeared all session as the break factor.

Feeding that into the Poisson model (part 3):

| `log₂ p` | margin | `λ` | P(enough sporadics) | expected # exceptional primes |
|---|---|---|---|---|
| 256.0 | 4.83 | 1.0 | `3.7 × 10^{−3}` | `2^{221}` of `2^{229}` |
| 255.0 | 3.83 | 2.0 | `0.14` | `2^{226}` |
| 254.0 | 2.83 | 4.0 | `0.76` | most |
| 252.0 | 0.83 | 16.0 | `≈ 1` | essentially all |

> **Consequence, stated carefully.** Under the model, `δ*_C = 1/2 − 1/256` holds for **most** primes
> only in roughly the top **1.5 bits** of the card (`log₂ p ≳ 254.5`). Below that, most admissible
> primes carry enough sporadics that the true `δ*_C` is one grid step lower. And even at the very
> top, an expected `2^{221}` primes are exceptional — negligible in density (`2^{−8}`), enormous in
> number.

**What this does to the program's registered prediction:** it acquires a quantifier.
The honest form is now *"`δ*_C = 520192/2^{20}` for all but a vanishing fraction of admissible
fields near the top of the card — and NOT for every field."* A for-all-`F` claim at the top step is,
under the model, **false**. This is not a retreat; it is what the theorem being aimed at should
have said all along, and it matches how the analogous literature results are stated (Theorem 3.6 is
a with-high-probability statement over domains; ours would be over fields).

**What this does to the challenge itself:** the boxed "determine `δ*_C`" then has, as its exact
resolution, a **dichotomy** — the formula of §1 for typical fields, and a characterisation of the
exceptional set (fields admitting `> m(p)` compatible sporadics). That is a publishable shape, and
arguably the only true one.

## 4. The exceptions are protected by lattice hardness — a barrier that cuts both ways

Could someone *refute* the top-step prediction by finding an exceptional prime and exhibiting its
family? Finding a sporadic at `n′ = 256` means finding a short non-antipodal vector in
`L_p = {v ∈ Z^{256} : Σ v_i ζ^i ≡ 0 mod p}`, `det = p`, dimension 256. Computed (part 4): the
Gaussian-heuristic radius is `7.74`; the expected shortest non-antipodal vector has weight `≈ 60`,
norm `≈ 7.7` — **at 1.0× the Gaussian heuristic in dimension 255, with a rank-128 dense sublattice
(the antipodal one, minima `√2`) to avoid.**

> **Exhibiting the refuting family at an exceptional prime is an SVP-variant instance at the
> cryptographic hardness frontier.** Nobody will falsify the top-step statement by search; and
> equally, we cannot *confirm* an exceptional prime by search. The exceptional set is real (under
> the model) but computationally invisible. A publication must therefore treat the dichotomy as the
> theorem and not promise witnesses.

There is a pleasing closed loop here worth one sentence in any paper: **the soundness of
lattice-adjacent proof systems rests on a threshold whose own exceptional set is guarded by lattice
hardness.**

## 5. The proof engine for L3, and its named missing lemma

An almost-all-fields version of L3 has exactly one visible engine, and it is machinery this session
already built at small scale: **globalize the ideal-norm ledger.** A sporadic mod `p` is a subset
whose sum `σ ∈ Z[ζ_{256}]` has `p | N(σ)`. Averaging over the prime family:

  `Σ_{p admissible} #sporadics(p) = Σ_{subsets} #{admissible p > 2^{251} dividing N(σ)}`.

Each `|N(σ)| ≤ 2^{1024}`, so each subset contributes **at most 4** primes above `2^{251}` — giving
`Σ ≤ 2^{258}`, hence an average of `2^{29}` per prime. **That is the gap**: the heuristic average is
`2^{−2}`, and the worst-case-per-subset bound loses `2^{31}` because it cannot see that most norms
have *no* admissible large prime factor. So the missing lemma has a name and a precise shape:

> **NORM ANTI-CONCENTRATION (open, the true L3 core).** For all but a `2^{−c}` fraction of size-129
> non-antipodal subsets of `μ_{256}`, `N(Σ_{α∈S} α)` has **no** prime factor `p > 2^{251}` with
> `p ≡ 1 (mod 2^{20})`, with `c` large enough to beat the `2^{31}` slack.

This is a statement about the multiplicative structure of cyclotomic subset-sum norms — heights,
P1's door, exactly where `THE_RESIDUE` said the last arithmetic invariant lives. It is hard, but it
is **one lemma**, it is *average-case over primes* (not the for-all-`p` statement, which §3 says is
false anyway), and the ideal-norm ledger is its verified small-scale instance. That is the L3 attack
with the best ratio of definedness to hopelessness that this program has produced.

## 6. The publication ladder

**P0 — writable NOW (the conditional paper).** Contents, all existing:
the staircase formula and its derivation from smoothness (`1 − ρ − δ* = 1/log₂|F|` on the top
step, with the step table); L1 with its Lean artifacts; the equivalence *formula ⟺ norm
anti-concentration + attainment*, making the prize a statement in analytic number theory; the
conservation law and the prime-dependence dichotomy as the corrected form of the conjecture; the
`n`-independence theorem-within-the-class (forced by the paper's own Thm 3.15 construction); the
`ρ = 1/16` and `ρ = 1/8` predictions; and the repaired `max`-form conjecture from the
Eisenstein/cusp round. Venue: ePrint first (the field's own norm — [ABF26] is ePrint), then
IEEE-IT / RANDOM / ISIT track. **The Lean formalization is the differentiator**: this field's
recent history is refuted conjectures that deployed systems cited (the README says so), and a
machine-checked statement of exactly what is and is not proved is the credibility instrument no
competing note will have.

**P1 — the attainment paper (L2).** Settle the broken-block question, first exhaustively at small
`n` (decidable, cheap, and *decisive in either direction*: if the ceiling is NOT attained in small
cases, the registered prediction's radius may move UP, which would be the largest correction of the
program), then at scale via defect rigidity. Merges into P0 if it lands fast.

**P2 — the prize paper (L3 almost-all + L2).** The formula proved for a density-1 set of fields on
the top step, exceptions characterised, lattice-hardness barrier stated. This requires norm
anti-concentration and is honestly a research-mathematics milestone with no schedule. If it lands,
it *is* the resolution of the grand list challenge in the only form the challenge can be resolved.

**What P0 must NOT do**: claim the dichotomy as proved (it is a model), claim L2, or state the
old two-grid-point bracket. Today's corrections are the referee report already absorbed.

## 7. Standing

**BIT-GAIN 0.0000.** Nothing here bounds `Λ_max`; §3 is a flagged heuristic; §5 names a lemma
rather than proving it.

Owned: the answer-shape argument (**a formula on steps, not a number**, with the step table
computed and the observation that the boxed limit does not converge); the **conservation law**
`λ · 2^m = 2^{4.83}` — abundance × margin = the Stirling defect, exactly, across the top step; the
**prime-dependence dichotomy** with its quantified consequence for the registered prediction (a
for-all-`F` reading is heuristically false; the honest claim is almost-all near the card top); the
**lattice-hardness protection** of the exceptional set (sporadic-finding ≈ dim-256 SVP with a dense
sublattice to avoid, at 1.0× Gaussian heuristic); the naming of **norm anti-concentration** as the
single missing lemma of the almost-all lower half, with the current `2^{31}` gap between worst-case
and heuristic stated; and a three-rung publication ladder of which the first rung requires no new
mathematics.

**Not claimed:** that the Poisson model is right (three assumptions, listed); that the dichotomy is
a theorem; that P2 has a schedule. The open questions are unchanged — L2 and norm
anti-concentration — but they are now *both named*, and they are the entire distance between the
corpus and a prize claim.
