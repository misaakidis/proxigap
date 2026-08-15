# DIGEST — Cavicchioni, Meneghetti, Tognolini, *Information Set Decoding for Ring-Linear Codes*
**Read 2026-08-15 from the attached PDF (49 pp., preprint; Univ. Trento / DLR / Univ. Bari Aldo
Moro).** Source-verification status: **full text read** (pp. 1–30 in detail, later sections by
structure); no external cross-checks performed (web search is off per standing instruction).

## What the paper is

A general framework for **decoding codes over Galois rings** `R = GR(p^r, m)` (so `Z_{p^r}` and
`F_{p^m}` are the two extreme special cases), covering both archetypal hard problems —
**Syndrome Decoding (SDP)** and **Codeword Finding (CFP)** — in three metrics: **Hamming, Lee,
rank**. The stated question: *can ring-linear decoding beat a naive transposition of classical
ISD?* The answer: yes, by **projecting the instance onto a smaller alphabet** and decoding the
projected instance first.

## The core mechanism

- `R` is a finite chain ring: ideals are `⟨p^i⟩`, and every code has a **subtype**
  `(k_0,…,k_{r−1})` (free rank `k_0`, rank `K = Σk_i`). Codes are modules, not vector spaces.
- **Filtration subcodes** `C_i := C ∩ ⟨p^i⟩` form a chain `C_{r−1} ⊆ … ⊆ C_0 = C`; the last is
  the **socle**. Each `C_i` is identified (Lemma 3.10) with a code over the smaller ring
  `T_{r−i} = R/p^{r−i}R`, via the **i-th projection** `π^{(i)}`.
- **Prop. 4.6:** the minimum Hamming distance of `C` and of every filtration subcode
  **coincide**. Hence (Remark 4.2) the projected instance keeps the same minimum distance, so a
  solution unique at the uniqueness bound stays unique after projection — the projection is
  *free* in the Hamming metric.
- **Weight shrinkage under projection (Prop. 4.3/4.4, Cor. 4.5):** a random weight-`w` vector
  projects to expected weight `w̄ = w(1 − (q^i−1)/(q^r−1))` — a *linear* reduction (Fig. 1).
  Rank-metric analogue in Prop. 5.1/5.2 (Fig. 2), where the reduction is stronger.
- **Algorithm 4 (improved Prange, recursive):** decode the projected instance at reduced weight,
  use `Supp(ē^{(i)}) ⊆ Supp(e)` to shrink the search, recurse; complexity Prop. 4.7 is a max over
  levels of Prange-type exponents.

## Results and range of effectiveness

- Generalized **Lee–Brickell and Prange for any coordinate-additive metric** over Galois rings,
  with asymptotic average complexities (Prop. 3.5, 3.6; Hamming specializations Cor. 4.1, 4.2 in
  terms of the `q^r`-ary entropy `h_{q^r}`).
- **CFP over rings costs the same as over the field of the same residue size** — minimum-weight
  codewords always live in the socle (Rem. 4.1/5.1), so increasing `r` does not help the
  attacker. A clean, quotable statement.
- **Rank metric:** the projection preserves parameters, so the framework applies; the error
  support attack (Alg. 3, from ref. [38]) has complexity `O(m(n−k)n²u² · W(R,m,w)/W(R,u,w))`.
- **Lee metric is the exception:** the framework is fully proved only for `Z_4`-linear codes; for
  `Z_{p^r}` with `p^r > 4` only *sufficient conditions* are given — uniqueness after projection
  can fail. This is the paper's honest limitation and its main open problem.
- Open problem flagged by the authors: whether **random ring-linear codes attain the GV bound in
  the rank metric** (known for coordinate-additive weights [16] and for rank over fields
  [46,47]).

## Why it matters to our program (Round 13 onward)

Round 13 reduced the prize's safe half to a **coset weight-distribution** statement — the number
of weight-≤t words in a 2-dimensional extension of RS. That is precisely the *counting* side of
the SDP, and this paper states the same quantities in the standard vocabulary:

- **Prop. 3.3:** the expected number of SDP solutions is `|S| = B_d(R,n,w)/(q^r)^{n−k}` — for
  `r = 1` this is *exactly our* `μ` (the syndrome density) and hence the entropy floor `qμ`.
- **Def. 3.4 (uniqueness bound):** `w* = max{w : B_d(R,n,w)/(q^r)^{n−k} ≤ 1}` — *exactly our*
  GV-radius identification, and the paper adds the terminological caution we have also been
  making: the uniqueness bound and the GV *bound* coincide numerically but are semantically
  different (existence-of-codes vs uniqueness-of-solution). Our `δ*` is this uniqueness bound
  shifted by the 128-bit allowance.
- Consequence for us: the safe half is, in this vocabulary, a statement that **the SDP solution
  count never exceeds its expectation by more than `2^{11.1}` at the prize's tightest rate** —
  i.e. that the *average-case* count used throughout ISD complexity analysis is also a
  *worst-case* bound up to that factor. ISD security estimates implicitly assume exactly this;
  nobody proves it. That is a useful framing (and a caution: the assumption is load-bearing in
  code-based cryptography, not just in our prize).
- No technique in the paper bounds the *maximum* over instances, so nothing here closes (★).
  The projection/filtration idea has no analogue for us at `r = 1` (RS over a prime field is the
  degenerate case `r = 1`, where the whole framework collapses to classical ISD).

## Fences

Digest from a single read of the PDF; no independent verification of the complexity derivations,
and the later sections (Lee case details, Section 6, conclusions) were read structurally rather
than line by line. The relevance claims in the last section are *our* mapping, not claims made
by the authors — the paper never mentions proximity gaps.
