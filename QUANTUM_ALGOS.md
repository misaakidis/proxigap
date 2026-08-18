# QUANTUM_ALGOS
### What the campaign's findings do for quantum algorithms — the law, its proof, and its limits

**2026-08-18, QUANTUM_ALGOS round 1.** Instruction: *explore how our findings can be used for new
and for improving quantum algorithms — cryptography, lattice problems, or more broadly; attempt
public challenges.*

> ### The previous round left one measured law and no proof. This round proves it, generalises it off radix 2, and finds where it bites: **the entanglement in quantum period finding is exactly the part of the period that the transform's place values cannot divide.** In radix 2 that is the odd part — the earlier result — but the general statement is arithmetic, not binary, and it is the quantum-resource twin of Pohlig–Hellman. The same lemma prices Reed–Solomon states at bond dimension `deg+1`, which says the prize's own regime is classically simulable and closed to quantum advantage.

Companion documents: [`CRYPTANALYTIC_REACH.md`](CRYPTANALYTIC_REACH.md) (why RSA is untouched),
[`QFT_AND_FACTORING.md`](QFT_AND_FACTORING.md) (the qubit factorisation),
[`IDEAL_LATTICE_CHALLENGE.md`](IDEAL_LATTICE_CHALLENGE.md) (the public-challenge run).
Experiment: [`experiments/quantum_algos_place_value_rank_20260818.py`](experiments/quantum_algos_place_value_rank_20260818.py).

---

## 1. The place-value rank law

### 1.1 Setup

Period finding leaves the register in

```
|psi>  ~  sum_{ j < N ,  j = j0  (mod r) }  |j>
```

`N` is the transform size, carrying a **place-value (mixed-radix) digit structure**
`N = b_1 b_2 ... b_v`. Cut the register at place value `L` (the product of the trailing digits), so
`j = a·L + b` with `b < L` and `a < H = N/L`. The Schmidt rank across that cut is the bond
dimension an MPS needs there, and the entanglement any implementation must actually create.

### 1.2 QA-1, the Fiber Lemma — **proved**

> **Lemma.** The Schmidt rank across the cut equals the number of **distinct nonempty fibers**
> `F_b = { a < H : a·L + b ≡ j0 (mod r) }`, `b < L`.

*Proof.* The coefficient matrix is `M[a][b] = [a·L + b ≡ j0 mod r]`, so column `b` is the indicator
vector of `F_b`. Put `g = gcd(L, r)`. The congruence `a·L ≡ j0 − b (mod r)` is solvable iff
`g | (j0 − b)`, and its solution set is then a **single residue class** `a ≡ a_b (mod r/g)`. So every
nonempty `F_b` is an arithmetic progression of common difference `r/g`, and two of them are either
identical or **disjoint**. Disjoint 0/1 vectors are orthogonal, hence linearly independent; the rank
is the number of distinct ones. ∎

> **Closed form.** With `g = gcd(L, r)`, `s = r/g`, `h = gcd(L/g, s)`, and `S` the support size,
> `rank = min( H, L/(g·h), s/h, S )`.

`h = 1` whenever `L` is a prime power — which is why radix 2, the standard QFT, never sees it.

**Verified: 12036 / 12036 cuts**, exact SVD against both the Fiber Lemma and the closed form, over
radix 2 (`N` to `2^14`), radix 3, radix 5, radix 6, and the mixed radices `2·3·4·5·7`, `4·9·25`,
`8·27·5`. Zero mismatches. This subsumes the previous round's measured law (`v ≤ 12`, `r ≤ 39`,
radix 2 only) and replaces its numerics with a proof.

### 1.3 QA-2, what the maximum over cuts is — **and the correction**

Per cut the free part is exactly `gcd(r, L)`: `rank ≤ r / gcd(r, L)`. **Verified with zero
violations** over 295 instances across five radix structures.

The tempting global statement — *"max bond dimension = `r` divided by its part supported on the
radix primes"* — is **false off radix 2**, and this round found the counterexamples. It failed 53
times in 295, e.g. mixed radix `8·27·5·7` with `r = 56 = 8·7`: every prime of `r` divides the radix,
so the naive rule predicts 1, but the place values are `7, 35, 945` and none is divisible by 8, so
the 2-part is never freed and the true maximum is 8.

> **Corrected statement.** A prime power of `r` is free only when it divides an actual **place
> value**, not merely when it divides a radix digit. And the maximum over cuts is a **max of mins**:
> a cut that frees more of `r` also shrinks one of its two blocks. The exact answer is
> `max over cuts of min(H, L/(g·h), s/h, S)` — **verified 295/295**.

Radix 2 is the special case where the two coincide: place values are `2^k` for every `k`, so the
whole 2-part is always available, and once `v ≥ e + 2·log2(m)` some cut straddles the odd part `m`.
That is why the earlier round saw clean equality, and why it could not have seen the failure.

### 1.4 QA-3, Pohlig–Hellman as a statement about entanglement

If `r | L` then `g = r`, `s = 1`, and the rank is 1: **a period that divides a place value is a
product state across that cut and carries no entanglement at all.**

Place values for `N = 8·27·5 = 1080` are `L = 5` and `L = 135`, and the free part at a cut is
`gcd(r, L)`:

| period `r` | `gcd(r, 5)` | `gcd(r, 135)` | rank at `L=5`, `L=135` |
|---|---|---|---|
| 5 | 5 = r | 5 | **1**, **1** |
| 135 | 5 | 135 = r | **1**, **1** |
| 27 | 1 | 27 = r | 5, **1** |
| 7 | 1 | 1 | 5, 7 |
| 21 = 3·7 | 1 | 3 | 5, 7 |

Classically, Pohlig–Hellman strips exactly the part of a group order that factors into places you
can already index. The lemma says the quantum register does the same thing for free, in the same
place: **the quantum resource of period finding is the Pohlig–Hellman residue.** Where the classical
reduction works, there is nothing to entangle; where it fails, the entanglement is the failure,
measured exactly.

---

## 2. What this is good for, and what it is not

### 2.1 It is an exact resource account, not an algorithm

The law prices period finding: any implementation must generate Schmidt rank `max_cut(...)` across
some cut, and an MPS simulation costs `O(v · χ²)` with `χ` that number. Three usable consequences:

- **Benchmarking is settled arithmetic.** A small-`N` factoring demonstration is nontrivial exactly
  when the part of its order that no place value divides exceeds 1 — in radix 2, the odd part.
  Scoring the published demonstrations (previous round):
  `N = 15 → 1` (a literal product state), `21, 35 → 3`, `143 → 5`. The number to quote for a
  demonstration is its required bond dimension, and it is computable before any hardware runs.
- **Where to spend coherence.** The freed digits are the ones that need no coherence; in the
  semiclassical (Griffiths–Niu) QFT the corresponding emitted bits are deterministic, so
  fluctuation there is noise, not signal. This is a free hardware consistency check.
- **Transform-size choice is a resource decision.** Choosing `N` sharing factors with `r` moves work
  from the quantum side to the classical side. This is a design knob with an exact price — and it is
  a knob that only helps when you already know something about `r`.

### 2.2 It cannot become a factoring algorithm — the reason is now sharper

The resource is the part of `r` that no place value divides — in radix 2, its odd part `m`. For RSA
that part is essentially `r` itself, and `r` is the secret. Simulating costs `O(m²)` where `m` is what
you are trying to learn: **self-defeating by exactly the amount that makes the problem hard.** Our own
object (`n = 256`, order a power of two) sits at `m = 1` — the corner where the resource vanishes. That is why FRI is a classical
protocol, and it is a theorem about our construction rather than a limitation of our effort.

### 2.3 QA-4, low-degree states: the prize's regime is closed to quantum advantage

A Reed–Solomon codeword state `|f> ~ sum_j f(ω^j)|j>` has `f(ω^j) = sum_{i≤deg} f_i (ω^i)^j` — an
exponential sum of `deg+1` frequencies. The same argument gives, at **every** place-value cut,

> `Schmidt rank ≤ deg + 1`,   independent of the block length `N`.

**Verified: 216/216 cuts respect the bound**; and with frequency support spread at random over `Z_N`
(the general Prony form) the rank is **exactly** `min(2^k, 2^{v−k}, #distinct frequencies mod 2^k)`
in 64/64 cuts.

An honest wrinkle worth recording: for a *consecutive* low-degree support the measured ε-rank at
`1e-9` falls **below** the algebraic bound at 47/216 cuts. That is not a degeneracy — the
frequencies `ω^0 … ω^deg` are clustered on the unit circle, so the Vandermonde factor is ill
conditioned and the spectrum's tail sinks below tolerance. Low-degree states are therefore *even
more* compressible than the exact bound says.

> **Consequence.** An FRI/STARK codeword state is a matrix product state of bond dimension `≤ deg+1`
> and simulates exactly in `O(v·deg²)`. The proximity prize lives entirely inside the low-degree
> regime, so **no quantum advantage is available there** — the objects a quantum computer would
> manipulate are the ones a classical MPS represents exactly and cheaply. This is a no-go, and it is
> the correct direction for a soundness result: the protocol is classical because its states are.

---

## 3. Lattices and quantum: the honest ledger

### 3.1 We remain a consumer of the Shor family

Unchanged from `CRYPTANALYTIC_REACH.md` §2: the campaign's Algorithm P *uses*
Shor → EHKS → Biasse–Song → CDPR, on Short-PIP in a degree-128 cyclotomic. Nothing here competes
with Shor and nothing here weakens RSA or ECC.

### 3.2 T4 — the one offensive idea — is **refuted**, on external data

`LATTICE_TRANSFER.md` §5 and `CRYPTANALYTIC_REACH.md` §4.3 proposed scoring lattice candidates by
the AM–GM defect `Δ(v) = (d/2)log2‖v‖² − log2|N(v)|` instead of by length, and called it the only
untested lever. Round 312 designated the Ideal Lattice Challenge as the bench that would settle it.
It has now been run on real challenge instances (`d = 52, 58, 70`, ~4000 candidates each):

| measurement | result |
|---|---|
| where the variation in shortness lives | norm index `ι = log2(\|N(v)\|/det)`: **sd 30.4 bits** vs `Δ`: **sd 6.2 bits** |
| `corr(Δ, log‖v‖)` | **+0.011** — no information |
| `corr(ι, log‖v‖)` | **+0.979** |
| (F) search scored by `Δ` vs (L) scored by `‖v‖` | **F loses 6/6**, by factors 2.8× – 6.1× |
| (H) shortest among the flattest decile | loses 5/6 |

The mechanism is now obvious and should have been predicted: **`Δ` is scale-invariant** — `Δ(cv) =
Δ(v)` — so it cannot order candidates by length, and the identity `(d/2)log2‖v‖² = Δ(v) + log2 det +
ι(v)` puts essentially all the variance in `ι`. But `ι` is itself 0.979-correlated with length, so
the FFT buys nothing the norm did not already say.

> **Retracted:** T4 as a search objective or pruning score for ideal-SVP — `LATTICE_TRANSFER.md` §5's
> second bullet, and Algorithm S's fourth lever ("hill-climb on **flatness**, not length", R311).
> **Not** retracted: (i) T4 as a *distinguisher* for BDD/LWE residuals — a different claim, about
> telling a true Gaussian error from an artefact, untested either way and untouched by this
> experiment; (ii) **Algorithm F** (`THE_ALGORITHM.md` §2), which *maximises* `log|N|` to certify a
> weight band empty. That is a filter on the norm, not a length score, and nothing here bears on it.
>
> Bookkeeping note: round 312 cited the retraction target as "`THE_ALGORITHM.md` §S-4". That section
> does not exist — `THE_ALGORITHM.md` runs §0–§6 with no `S-4`, and the flatness *lever* lives in
> R311's Algorithm S. The dangling reference is fixed here rather than followed.

Recorded as the campaign asked for it to be recorded: *"we would rather retract them ourselves."*

### 3.3 The I1 floor, checked on public data

`‖v‖² ≥ |N(v)|^{2/d} ≥ det^{2/d}` for every nonzero `v` in an ideal lattice. Across the ~24000
candidate vectors of the experiment above, `ι ≥ 0` held **without a single violation**. The
campaign's unconditional norm-window lemma now has an external, independently generated check.

### 3.4 Quantum + lattices, where the reach actually stops

The place-value law is about cyclic-group states; ideal lattices are not that. There is no transfer
in either direction that this round could find, and the two halves of this document are two
results, not one. Stated plainly so nobody looks for a bridge that is not here.

---

## 4. What we did not find

- **No new quantum algorithm.** The law is a resource account and a no-go; nothing here computes
  something a classical machine could not.
- **No quantum speedup for the prize.** §2.3 argues the opposite, and that is the finding.
- **No improvement to Biasse–Song / CDPR.** T4 was the candidate and it is retracted (§3.2).
- **No hardware claim.** §2.1's consistency check has not been run on a device.

---

## Fences

- **QA-1 is proved** (§1.2) and verified 12036/12036. The proof is elementary and written out above;
  it is not formalised in Lean.
- **QA-2's correction is verified, 295/295**, but the "attained iff a cut straddles" reading is a
  description of the closed form, not a separate theorem.
- **QA-4's bound is proved** by the same Prony argument; the ε-rank observation is numerical (float
  SVD at tolerance `1e-9`) and is explicitly *not* a claim about the algebraic rank.
- **§3.2's refutation is an experiment**, on 6 instances at `d = 52, 58, 70` with ~4000 candidates
  each, generated by a random-combination sampler over a BKZ-20 basis. A cleverer flatness-guided
  search is not excluded; what is excluded is the score as proposed. The candidate pool is not a
  production sieve.
- Pohlig–Hellman, Griffiths–Niu, Shor, Biasse–Song, CDPR and the MPS-simulation literature are named
  from memory; **no citation was checked this round**, and the Pohlig–Hellman *framing* in §1.4 is
  our reading, not a quotation. Prior art for the Fiber Lemma has not been searched — it is
  elementary enough that it may well be known.
- The small-`N` demonstration scores in §2.1 are carried over from the previous round, not recomputed.

**The prize is not proved.** What this round adds is a proof where there was a measurement, a
correction where the measurement generalised wrongly, a no-go that points the right way for
soundness, and one retraction we owed.
