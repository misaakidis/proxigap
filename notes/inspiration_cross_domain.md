# Cross-domain inspiration for the two leftovers

*2026-07-18. Analogues and metaphors. Flags: **[INSPIRE]** / **[TRANSFER?]** / **[BREAKS]** / **[SETTLED]** / **[LITERAL]**.*

*Sync reply (same day).* Structured half of the B/F dichotomy is **[SETTLED]**
(restriction prop, commit `5d170f6`); open half is the game-form generic
representative. Sparse-root transfer **[BREAKS]** as written (type mismatch).
Lee–Yang upgraded to **[LITERAL]**. Levenshtein: take methods, not template.
Namespace: MDS-coset slices live in `bridging_lemma.md` as B11–B21 — registered
in `objects.md` (distinct from MCA ladder B1–B10).

Problems:
1. **\(N_t\)** — sporadic clusters / MDS-coset low weights of \(D=\mathrm{RS}+\langle f_2\rangle\).
2. **Persistent sector** — lists on adversarial agreement sets \(Z_v=\mathrm{Agr}(f_2,v)\).

**Focus rule.** Analogues only if they suggest a mid-\(W\) \(N_t\) or generic-\(Z\) lemma.
Demote further metaphor mining until A2 moves. Canonical: [`../objects.md`](../objects.md) § Prize focus.

---

## A. Statistical physics

| Analogue | Maps to | Flag |
|---|---|---|
| REM quenched vs annealed | \(A(t)\) vs quenched \(N_t\); B8 half-quenched | **[INSPIRE]** in use |
| Complex REM / Lee–Yang zeros | Bad challenges as zeros of a line “partition function” | **[LITERAL]** — see A′ |
| 1D Ising cluster-size law | Spatially local agreement runs (FRI fold geometry only) | **[INSPIRE]** weak |

### A′. Lee–Yang is literal, not metaphor

By `dichotomy_lemma.md` Lemma 3, per (member, fiber) the S-activity locus is
the vanishing set of the explicit product \(\Phi_+(\gamma)\cdot\Phi_-(\gamma)\) of
**affine** factors in \(\gamma\). The line’s partition function in the challenge
variable **factors completely into linear pieces** — exactly the algebraic
content behind the pointwise dichotomy. A generating-function identity that
counts `mcaBadFrac` as zeros of \(\prod\Phi\) is a live independent route for
B1-type counting, not a physics metaphor.

---

## B. Sparse polynomials / fewnomials — corrected

| Analogue | Maps to | Flag |
|---|---|---|
| Tao uncertainty / CFK / Bi–Cheng–Rojas sparse-root bounds | Bound zeros of **fewnomials** (monomial-sparse) | **[BREAKS]** for leaders: \(f_2\) is **Hamming-sparse**, not monomial-sparse |
| Khovanskii fewnomials | Philosophy only | **[INSPIRE]** weak |

**Type mismatch (do not invest in sparse-root transfer as stated).**
Any \(Z\) whose complement has weight \(<d/2\) is realizable as a unique
coset-leader zero set (set \(f_2=0\) on \(Z\), nonzero off it). Leader
Hamming-sparsity constrains **nothing** about \(Z\)’s multiplicative geometry.

**What survives — the dichotomy, in game form** (`bridging_lemma.md` post-probe).

| Branch | Status |
|---|---|
| \(Z\) a union of large \(\mu_m\)-cosets / fiber-aligned | **[SETTLED]** bad. Restriction proposition: C.6 survives \(Z\supseteq\psi^{-1}(Q)\); verified `experiments/persistent_sector_c6.py` (\(p=7681,\mu_{32},k=5\)): six C.7 members = entire exact list at \(2.75\cdot10^4\times\) annealed; same word lists **zero** on a random subset. Commit `5d170f6`. |
| “\(C=O(1)\)” / no large vanishing coset | **Misstated target** if sourced from leader sparsity (impossible constraint). |

**Correct open half (ranked experiment #1, restated):**

> Does **every** coset of \(\mathrm{RS}[\mathbb F,\mu_n,k]\) contain a representative \(v\) whose agreement set \(Z_v=\mathrm{Agr}(f_2,v)\) avoids coset-aligned / fiber-aligned badness at window agreements?

Genericity must be sourced from **optimization over the coset** (supplier picks \(v\)), not from Hamming-sparsity of a single leader. Adversary must make every translate’s agreement set bad simultaneously; single bad translates are already constructive.

---

## C. Fourier analysis

| Analogue | Flag |
|---|---|
| Weil / Gauss / Pólya–Vinogradov for \(N_t\) | **[BREAKS]** (\(\sqrt{q}\) vacuous) |
| Sidon / quasi-independence criteria for “\(Z\) looks random” | **[INSPIRE]** only for classifying agreement sets in the game form — not for leaders |

---

## D. Spiked models / rank-one updates (\(N_t\))

| Analogue | Flag |
|---|---|
| Spiked covariance / rank-one update | **[INSPIRE]** for \(D=\mathrm{RS}+\langle f_2\rangle\) |
| Secular equation | **[INSPIRE]** — Bonneau is the MDS secular identity |

Namespace: the closed MDS-coset slices are **`bridging_lemma.md` B15–B19**
(MDS; \(W=1\); \(W\ge d-1\); unique-decoding strip; \(W=d-2\)). Distinct from
MCA ladder **B1–B10**. Intermediate \(W\in[2,d-2]\) remains open.

---

## E. Levenshtein / multi-observation — corrected

Union skeleton **already here**: \(N_t=|\cup_\gamma\Lambda(g_\gamma)|\) is B7’s framing;
per-codeword challenge cap is dichotomy Lemma 2 / Lean `card_sporChallenges_le`
(= per-channel budget).

| What to take | Flag |
|---|---|
| Exact-threshold / covering-code channel counts | **[INSPIRE]** for constants only |
| **Cross-read correlation / second-moment-across-channels** methods | **[TRANSFER?]** — the missing *cluster-clustering* ingredient |

Do not re-import the union template. Read reconstruction papers for
second-moment and cross-channel dependence only.

---

## F. Phase retrieval / rigidity — half measured

| Slogan | Status |
|---|---|
| “Rigidity fails exactly on coset structure” | **[SETTLED]** as a measured fact on the structured branch (aligned \(Z\) bad; random \(Z\) flat — probe + C.6 restriction) |
| Unstructured / game-form generic representative | **OPEN** — same as B’s corrected #1 |

---

## G. What not to chase (converges with sweeps #1–3)

| Temptation | Why **[BREAKS]** |
|---|---|
| Weil / character sums for \(N_t\) | \(\sqrt{q}\) vacuous |
| Spielman–Teng smoothed analysis | Wrong object; also wrong for **B8’s** \(\forall f_1/\)almost-all-\(f_2\) quantifier (sweep #3 Q1) — do not reopen |
| Sparse-root / fewnomial bounds on **leader** zero sets | Type mismatch (Hamming ≠ monomial sparse); realizability |
| Literal Khovanskii real bounds | Wrong field |
| Generic continuous phase-retrieval counts | Wrong ambient |

---

## Ranked next moves (post-reply + game probe)

1. **Leader genericity census.** On random \(f_2\) with non-aligned approx
   leaders (probe: 0/40 aligned), exact-list persistent sector vs annealed.
2. **Intersection-of-exceptionals.** Measure how often every large-agr
   translate is aligned-bad (planted: yes on a singleton locus). This is
   the certification-game adversary from `bridging_lemma.md`.
3. **\(\prod\Phi\) generating function** for `mcaBadFrac` (dichotomy Lemma 3).
4. **Levenshtein second moments** for \(N_t\) cluster-clustering.
5. **MDS high-band \(B_*\)** (B21; open for \(W\le\tau\) at \(t=k+2\) and \(W>\tau\)).

*Lit.* Deep-hole classification **[NOT FOUND]** for fiber-alignment of
leader zero sets on \(\mu_n\). Full recon: [lit_sweep4_restricted_list_Z.md](lit_sweep4_restricted_list_Z.md).

*Non-edge.* Rung window vs cluster window — still two kernels (`objects.md`).
*680.* July update — recheck section numbers before citation freeze.
