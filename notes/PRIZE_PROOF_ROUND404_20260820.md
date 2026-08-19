# THE PRIZE — ROUND 404 (EXPERIMENT ROUND, sanctioned; two audits, one refutation, one sharp new theorem): **the machine says NO to the 136-B chord route and YES to something better: the experiment refutes the conditional kill of 403-B (chord norms have large odd parts — `839067521, …` — not `2`-powers, not squares, no imaginary structure), and it refutes the archimedean box the whole M2 apparatus quoted (`|σ(e_j(T))| ≤ \sqrt n` is FALSE for dense obstructions: measured `7.1\times10^6` against `\sqrt{128} = 11.3` at `n = 128`, growing exponentially) — the boxes hold only for SPARSE objects, which identifies the true obstruction once and for all as the **ternary vector** `\;D(ε) = \sum_c ε_c ζ^{a_c},\ ε ∈ \{0,±1\}^{n/4}\;`, for which everything becomes identities: the move difference is `(ε_c - ε'_c)ζ^{a_c}` (one line, no ledger), and the canonical embedding of a `2`-power cyclotomic field makes the power basis ORTHOGONAL, `\;\|α\|_{\rm can}^2 = d\,\|ε\|_2^2\;`, so AM–GM on `\;p ≤ |N(α)| ≤ (\|α\|^2_{\rm can}/d)^{d/2}\;` yields in two lines the **weight floor `\;w ≥ p^{2/d}\;`** — at the prize `w ≥ 16` (recovering R387's floor as a corollary, not an input) and, sharply, `\;p > (n/4)^{n/4} = 2^{384} \Rightarrow N_0(p) = 0\;` **unconditionally: a 640-bit improvement on R388's `n^{n/2} = 2^{1024}`, proved by an identity and an inequality with no arithmetic estimates — exactly the paper's currency**; and the direct measurement of the dirt (`519` admissible primes at `n=16`, `383` at `n=24`) shows `N_0(p)` tracking the pure heuristic `3^{n/4}/p` with no exceptional primes anywhere and witnesses always of low Hamming weight (short lattice vectors) — at the prize `3^{64}/p = 2^{-153.6}`, so `N_0 = 0` is expected with `153` bits of room against a demand of `2^{26.5}`; the barrier is therefore quantified exactly: **norm/box mechanisms cannot reach the prize's own prime (they need `p > 2^{384}`, the prize has `p < 2^{256}` — a `128`-bit deficit), so the per-prime residue is not a missing trick but a lattice-minimum question about `𝔭 ⊂ ℤ[ζ_{256}]` — finite, certifiable, and the campaign's long-flagged kernel certificate** — **(404-A)** 136-B chord property REFUTED; **(404-B)** the box `\sqrt n` REFUTED for dense objects, sparse objects identified as the true ledger species; **(404-C)** the move identity, exact, both species; **(404-D)** the weight floor and the sharp `2^{384}` theorem; **(404-E)** the dirt measured; **(404-F)** what remains to prove the prize, in three lines

**2026-08-20.** **Experiment round** (sanctioned by the user). Scripts:
`experiments/tie_chords_20260820.py`, `experiments/tie_chords_square_20260820.py`,
`experiments/dirt_direct_20260820.py`, plus a box audit. Corrects R386/R401/R403 where quoted;
supersedes R388's threshold.

---

## 1. 404-A — the 136-B chord route is refuted [measured]

R403-B made its kill conditional on the tie-coordinate chords having `2`-power norms. Measured
in `ℤ[ζ_n]` (`n = 16, 32`), cores pair-free, `D = e_{n/8}`, chords
`W = Δ_e^{12}Δ_o^{13} - Δ_e^{13}Δ_o^{12}`:

| `n` | one-move triples with `|N(W)|` a `2`-power | generic triples | odd parts (sample) |
|---|---|---|---|
| 16 | 12/40 | 4/40 | `9, 17, 41, 49, 73` |
| 32 | 1/40 | 0/40 | `839067521, 299814393617, 90797153` |

Also tested: `\mathrm{odd}(N(W))` a perfect square (7/29 at `n=16`, **0/30** at `n=32`) and
`\overline W = ±y^kW` (2/29, **0/30**). **The property is false**; 403-B's conditional theorem
is withdrawn as stated (notice added). 403-A (the dirty class is a line mod `p`) and the
elimination step (`𝔭_{128} \mid W`) stand — only the kill of `W` fails.

## 2. 404-B — the archimedean box: refuted for dense objects, and the species identified

The ledger's box (R386, quoted by R387/R401/R403) reads `|N(D)| ≤ 128^{64} = 2^{448} < p^2`,
i.e. **`|σ(D)| ≤ \sqrt{128}` per embedding**. Measured for `D = e_{n/8}(T)`, `T` a pair-free
core, over all embeddings and `4000` random cores:

| `n` | `\max_T\max_σ|σ(e_j)|` | `\sqrt n` | median | `\binom{m}{j}` |
|---|---|---|---|---|
| 16 | 5.3 | 4.0 | 4.0 | 6 |
| 32 | 52.8 | 5.7 | 17.4 | 70 |
| 64 | 2919 | 8.0 | 202 | `1.3·10^4` |
| **128** | **`7.09·10^6`** | **11.3** | `1.4·10^4` | `6.0·10^8` |

The dense obstruction's box grows like a constant fraction of `\binom{m}{j}` — exponentially.
**Any step assuming `|σ| ≤ \sqrt n` for an `e_j`-type object is unsound.** What *does* satisfy
it is the **sparse** species: `D(ε) = \sum_c ε_c ζ^{a_c}` with `ε ∈ \{0,±1\}^{n/4}` has
`|σ(D)| ≤ w = \|ε\|_0` by the triangle inequality — and `|N(D)| ≤ 64^{64} = 2^{384} < p^2`
at the prize, which is the box R386 actually needs and gets. **The ternary vector is the
obstruction; the symmetric function is not.** Rounds 401 and 403 manipulated `(D_e, D_o)` as
halves of an `e_j` while quoting the sparse box: their *algebra* survives (404-C), their
*arithmetic* must be re-run on the sparse species (notices added).

## 3. 404-C — the move identity, exact in both species [proved; verified]

**Dense form** (verified EXACT at `n = 16, 32`): for `T' = (T ∖ a) ∪ a'`,

> `\;e_j(T) - e_j(T') = (x^a - x^{a'})\,e_{j-1}(T∖a),\;` *proof:* `e_j(T) = e_j(T∖a) + x^a e_{j-1}(T∖a)`, subtract. ∎

**Sparse form** (trivial): `D(ε) - D(ε') = (ε_c - ε'_c)\,ζ^{a_c}` for vectors differing in one
cell. Since `ε_c - ε'_c ∈ \{±1, ±2\}` and `ζ^{a_c}` is a unit, an **odd** `𝔭` divides it never:

> ### **No two dirty ternary vectors differ in exactly one cell.** The dirty set is a code of minimum Hamming distance `≥ 2` — the CA one-witness lemma, inside the dirt, with no ledger input at all.

(The same argument at distance `2` requires `|N(δζ^{a} + δ'ζ^{a'})| < p`, i.e.
`4^{128} = 2^{256}` against `p > 2^{254}` — the two-bit window of 403-C, in its correct
species.)

## 4. 404-D — the weight floor, and a sharp unconditional theorem [proved]

For `n` a `2`-power, `d = φ(n) = n/2`, the canonical embedding makes the power basis
**orthogonal**: `\;\|α\|^2_{\rm can} = \sum_σ |σα|^2 = d\,\sum_c |ε_c|^2 = d\,w\;` for a
ternary `α = \sum ε_c ζ^{a_c}` of weight `w` (character orthogonality — the same DFT that is
the fold). AM–GM on the `d` embeddings gives `|N(α)|^{2} ≤ (\|α\|^2_{\rm can}/d)^{d} = w^{d}`.
If `𝔭 \mid α` and `α ≠ 0` then `p ≤ |N(α)|`, hence:

> ### **Weight Floor.** `\;w \;≥\; p^{2/d}\;` for every ternary vector in `𝔭`.
> **Corollary (sharp large-`p`).** If `\;p > (n/4)^{n/4}\;` then no ternary core of weight `≤ n/4` lies in `𝔭`: `\;N_0(p) = 0\;` **unconditionally**.

At the prize (`d = 128`, `p > 2^{254}`): `w ≥ 2^{3.97}`, i.e. **`w ≥ 16`** — R387's floor,
recovered here as a two-line corollary rather than assumed. And the threshold is
`64^{64} = 2^{384}`, against R388's `n^{n/2} = 2^{1024}`: **sharper by 640 bits**, and proved
with one identity (orthogonality) and one inequality (AM–GM) — no estimates, no arithmetic:
the paper's currency exactly.

## 5. 404-E — the dirt, measured directly

`N_0(p) = \#\{ε ≠ 0 : \sum_c ε_c g^{c} ≡ 0 \bmod p\}/2` over all admissible primes in a range
(meet-in-the-middle, exhaustive over the ternary cube):

| `n` | cells `d` | primes tested | `N_0 = 0` | `\max N_0` (at `p`) | heuristic `3^d/p` |
|---|---|---|---|---|---|
| 16 | 8 | 519 | **510/519** | 32 (`p = 113`) | 58 |
| 24 | 12 | 383 | 0/383 | 1384 (`p = 193`) | 2754 |

`N_0(p)` tracks `3^d/p` (at half the heuristic — exactly the global-sign quotient) with **no
exceptional prime anywhere**, and every witness has low Hamming weight (`4`–`5`): the dirty
vectors are *short lattice vectors*, appearing precisely when the cube outnumbers the prime.
At the prize the ratio is `3^{64}/p = 2^{-153.6}`: `N_0(p) = 0` expected with `153` bits of
room against a demand of `2^{26.5}`.

## 6. 404-F — what remains to prove the prize

```
(1) KEYSTONE (A): consistent pair-free SUPPORTS in a coset number <= the ladder.
    Prime-free, domain-free, no field values (R402-B).  Existence half proved.
(2) KEYSTONE (B): case-B words (f* in [3,63], f*+g* <= 127, P = A^2CH) are sporadic.
    Prime-free (R402-D).
(3) PER-PRIME DIRT at the prize's own prime: no ternary vector of weight <= 64 in p.
    - unconditional for p > 2^384 (404-D, NEW).  The prize has p < 2^256: a 128-BIT
      DEFICIT -- no norm/box argument can close it.  This is a barrier, not a gap.
    - holds for all but <= 2^182.5 admissible primes (R386's Markov, with the sparse
      box, which is the box that is actually true).
    - for a NAMED prime it is a finite, certifiable lattice-minimum computation on
      p subset Z[zeta_256] (lambda_1 in the canonical embedding vs sqrt(d*64) = 90.5):
      the campaign's long-flagged KERNEL CERTIFICATE, now precisely specified.
(4) Bookkeeping: the two routing branches composed once, level-uniformly (elementary).
(5) Lean: O2; kernel certificate.  (Pigeonhole collapse already machine-checked.)
```

Everything else — the whole reduction from MCA at `δ^\ast = 126/256` down to (1)–(3) — is
proved and prime-free: the line rung (398-C), the coupling (395), the schedule (396), the
cylinder classification (398-A), the descent and assembly (400: `2^{109.5} < 2^{127}`).

## Fences

404-A/B/E are measurements at `n ≤ 32` (chords, boxes) and `n ≤ 24` (dirt) — they refute
universally-quantified claims (which one counterexample suffices for) and *suggest* the
positive laws (which they do not prove). 404-C's sparse form and 404-D are proved in full;
the orthogonality is standard for `2`-power cyclotomics; the identification of the ledger's
obstruction with the sparse species is inferred from the box's shape (`64^{64}`), and the
write-up must confirm it against the ledger's own definition — if some ledger object is
genuinely dense, its box claim is false and its consequences fall (this round's main warning).
R386's a.a.-primes theorem is *not* refuted: it needs only the sparse box. No claim here
bounds `N_0(p)` for the prize's `p`.

**The prize is not proved.** The experiment did its job twice over: it killed a route
(chords), it killed a quoted constant (the dense box), and it handed back a sharp theorem in
the paper's own language — the weight floor `w ≥ p^{2/d}`, one identity and one inequality,
which closes every field above `2^{384}` and explains exactly why the prize's own field
cannot be closed that way: below the floor's reach, the truth is a *counting* truth
(`3^{64} ≪ p`, measured, with `153` bits of room) and its per-prime proof is a lattice
certificate, not an estimate.
