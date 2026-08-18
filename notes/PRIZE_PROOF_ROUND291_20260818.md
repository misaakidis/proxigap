# THE PRIZE — ROUND 291 (analytic): where the word lives — **the horizon is the word-free stratum, and the word lives on it *dually*: one symbol per horizon dimension** (the syndrome sequence has exactly `n-k` entries — the word *is* the potential that lifts the horizon's total degeneracy, rung by rung = order by order of perturbation theory); the objects the user lists each get their exact home — **the word as stream: rung-`a` membership = the syndrome sequence is predicted for `a` steps by a length-`m` LFSR with roots in `μ_n`, and the memory recursion 290-A is the counting shadow of the Berlekamp–Massey discrepancy iteration** (determined = nonzero discrepancy, amnesia = zero discrepancy); the word as matrix: a **Hankel operator**, distance-to-code = its Prony rank (finite Kronecker), the shift on syndrome space is **nilpotent — one Jordan flag, the chain ring again** — and its projective eigenvectors are the dual RNC = the distance-1 words (R288's degenerate locus, now as spectrum); configurations/vertices never move (the cube is word-independent; the word only re-weights degeneracy) — **degenerate perturbation theory: the prize says all protected degeneracy is symmetry-protected**, four bits from sharp; information/commitments: the committed word mod code = `n-k` symbols, each rung demands one symbol (255 bits) of prediction, the free structures pay 8; plus **Lemma 291-B: the phase functional's `Q/P = (m-1)/n` verified exactly** — including the half-sized correction term that a naive count misses

**2026-08-18.** Analytic. Question: is the horizon where the words (configurations, generating
functions, eigenvalues/vectors, vertices, matrices, information, commitments) live? Answer: **dually
— and each noun has an exact seat.** Then the program continues with the new lens.

---

## 1. The duality: invisible there, resident on it

The horizon is the unique rung where the count is word-independent (H1): **the word is invisible at
the horizon.** But the word's entire content (mod the code — all that matters) is the syndrome
sequence `W = (W_1,\dots,W_{n-k})`:

> ### **exactly one symbol per horizon dimension.** The word is not *in* the horizon; it is the **functional ladder on it** — the potential whose successive orders are the rungs. At order 0 the potential is unread (total degeneracy); order `a` reads `a` consecutive shifts of `W`.

So both readings are exact: the horizon is the word-free stratum, *and* the word's natural
coordinates are horizon-indexed. That is the duality the question is circling.

## 2. Each noun, seated

**Configurations / vertices.** The `\binom{n}{n-k}` horizon configurations = the vertices of the
Boolean cube (H4). **They never move**: no word changes which configurations exist, only which stay
degenerate. The cube is the stage; the word is lighting.

**Generating functions / streams — the Berlekamp–Massey identification.** The rung-`a` condition
`\sum_j c_j(T)\,W_{j+1+l} = 0` (`l < a`) says precisely:

> ### the sequence `W` satisfies the linear recurrence with characteristic polynomial `P_T` for `a` consecutive steps — i.e. **`T` is a rung-`a` solution iff the length-`m` shift register with taps `P_T` and all roots in `μ_n` *predicts the committed stream for `a` steps*.** The list is a census of valid shift registers; the prize bounds how many `μ_n`-rooted registers can share a 2-step prediction window.
>
> And the memory recursion is an algorithm the field already owns: `Λ_l(P_A)` is the **Berlekamp–Massey discrepancy** of the length-`(m-1)` register `A` at step `l`; *memory* (a forced unique tap `φ(A)`) is BM's nonzero-discrepancy branch, *amnesia* (`A ∈ Z_{a+1}`, all extensions valid) is the zero-discrepancy branch. **Theorem 290-A is the counting shadow of Berlekamp–Massey**, run over register space instead of along one synthesis path. (And FRI's fold maps registers to registers — R148's covariance law `\mathrm{fold}_β(x^r-λx^{r-1}) = y^{r/2}-(λβ)y^{r/2-1}` was the register picture already.)

**Matrices / eigenvalues / eigenvectors.** The word *is* a matrix: the **Hankel operator** of `W`;
rung `a` imposes `a` of its rows. Three spectral facts, each already met once:

- **distance-to-code = Prony/Hankel rank** (the finite Kronecker theorem): the word's rank profile
  is its agreement profile — R147's border-rank ladder, as linear algebra.
- the shift on syndrome space is **nilpotent** — `𝔽_p[S]/(S^{n-k})`, a single Jordan flag: **the
  chain ring of R186, reappearing as the word's own module structure.** A generic word is a cyclic
  vector; the flag is the only invariant structure.
- the **projective eigenvectors** of the shift are the geometric sequences `W_r = λμ^r` — the
  **dual rational normal curve = the words at distance 1 from the code** — exactly R288's
  degenerate locus, now recognised as *the spectrum of the word space*. A word's own "eigenvalues"
  are the roots of its minimal recurrence (its Prony frequencies); the prize asks how many **fake
  `μ_n`-spectra** a word can sustain at 2-step precision.

**Degenerate perturbation theory (the physics seat).** Horizon = fully degenerate ground manifold;
word = perturbation; rung `a` = the `a`-th–order splitting; the list = degeneracy surviving at
order `a`; the free structures = **symmetry-protected** degeneracy (the involutions and the
character). The prize, in the slogan of that field:

> ### **all protected degeneracy is symmetry-protected** — quantitatively, to within `2^{127}`, with the symmetry-protected part measured at `2^{123.17}`: the slogan is four bits from sharp, and those four bits are `\sqrt{πn/4}`.

**Information / commitments.** The committed word mod the code carries `n-k = 128` symbols
(`≈ 2^{15}` bits) — the horizon's dimension count, again. Each rung *demands* one symbol (255 bits)
of successful prediction from the adversary; the free structures pay **8 bits** (a phase) instead —
the 8-versus-255 of the whole campaign, now as an information price. The prize is a **binding
statement**: no commitment admits more than `2^{127}` simultaneous two-step predictions. (`ε^*|𝔽| =
2^{127}` = half the committed bits per symbol — the allowance is one symbol's worth of ambiguity,
squared away.)

## 3. Lemma 291-B: the equality case, audited to the constant

R278 claimed the phase functional is the equality case of `Q ≥ \frac{m-1}{n}P`. Verified exactly
this round, with a subtlety worth recording. For `Λ(f) = f(0) - γ[z^m]f`, `γ ∈ μ_n`, `\gcd(m,n)=1`:

- `Λ(P_A) = (-1)^{m-1}\prod A ≠ 0` and `φ(A) = c/\prod A ∈ μ_n` **always** (`c = (-1)^mγ`): `P = \binom{n}{m-1}`.
- `|Z| = \binom nm/n` exactly (free `μ_n`-translation, `\gcd(m,n)=1`), `D` empty (parity, R172), so
  `|R| = m|Z|` and `Q = P - m\binom nm/n = \binom{n}{m-1}\frac{m-1}{n}`. **`Q/P = \frac{m-1}{n}` exactly.**
- *The subtlety:* the naive direct count of `Q` (pairs `(B,ζ)` with `ζ^2 = c/\prod B`) gives
  `≈\binom{n}{m-2}` — nearly **double** the truth. The missing half is the constraint `ζ ∉ B`, which
  bites with probability `≈ \frac{m-2}{n} ≈ \tfrac12` at rate `1/2` — *the square roots of a
  uniform phase land back inside `B` half the time.* Any future attack on S2 by direct counting
  must carry this correction; it is exactly the size of the whole inequality.

## 4. The program, continued in the register lens

- **S2 (the rung-1 memory lemma) in BM terms**: among length-`(m-1)` registers with nonzero
  discrepancy whose forced tap lands in `μ_n`, at least the chance fraction `\frac{m-1}{n}` land
  **on an existing tap** (a "tap collision" — the LARS tie of R279 §6, the double point of R278).
  The horizon supplies the mean and `L^2` of the discrepancy map; 291-B fixes the equality case to
  the constant; 288 §1 classifies the degenerate registers (the dual RNC). What is missing is
  unchanged in substance — a max-fibre input — but the statement is now one a coding theorist can
  read: **shift-register synthesis over `μ_n`-rooted registers ties at the chance rate.**
- **S3**: unchanged (the seam), with the register lens adding one remark: a rung-2 register is one
  whose *two* discrepancies vanish — a register that predicts two steps for free — and 281-C says
  the only chars-0 way is the crystal's factorisation through `z^2`; everything else is a sparse
  `𝔭`-divisibility.
- **S4**: untouched; the lattice language still owns it.

## Fences

§1–§2 are dictionaries with exact statements: the BM identification is the definition of the
discrepancy read against 290-A's proof (no BM theorem is invoked — only the vocabulary is
borrowed); the nilpotent-shift/Jordan-flag facts are standard linear algebra; "distance = Hankel
rank" is the finite Prony statement used throughout the corpus (R147), not re-proved here. The
perturbation-theory and commitment paragraphs are framings; the 8-versus-255 price and the
`2^{127}`-binding statement are restatements of proved counts, not new bounds. Lemma 291-B is a
displayed computation (`\gcd(m,n) = 1` used twice; `D = ∅` from R172's parity, which holds for the
binomial word); the "half the time" in the subtlety is the exact asymptotic of the displayed count,
stated to the constant, not a new theorem. No computation was run.

**The prize is not proved.** But the question's answer is now sharp: the horizon is where the word
is invisible, and the word lives on it dually — one symbol per dimension, read one shift per rung —
and in the oldest vocabulary available: the prize asks how many shift registers rooted in the
domain can predict a committed stream for two steps, and answers *no more than the symmetry
provides, plus four bits*.
