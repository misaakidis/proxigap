# THE PRIZE — ROUND 307 (analytic): what the qubit factorisation is *for* — six applications, one of which is a theorem the campaign has been circling for a hundred rounds: **307-A — the bond dimension of the list across any cut is `p^{\mathrm{rank}(Λ)}`, and it collapses to `n^{\mathrm{rank}}` exactly on the free structures, because there the message is a *phase*: the campaign's `8`-versus-`255` bits IS the log of a bond dimension** (`P_T = P_{T_A}P_{T_B}` makes the condition a bilinear form whose matrix is the Hankel matrix of `Λ`, so bond dimension = Prony rank — **R300's rank flag and R306's complexity dichotomy are one measure**); **307-B**: the rectangle decomposition across a cut *is* R264's two-pool Vandermonde, so the campaign has been doing communication complexity without naming it; **307-C**: in tensor coordinates the seam becomes *"can a `\{0,\pm1\}`-tensor of format `2^{\otimes7}` annihilate a point of the rational normal curve — the product-state locus?"*, which puts **slice rank / Croot–Lev–Pach** (flagged untried since R226) on a live target; **307-D**: the coding-theory rhyme with teeth — **MDS codes attain the *maximum* trellis state complexity** while the free families attain the minimum, so the prize reads *"can a high-state-complexity family of agreement sets be large?"*; **307-E**: the protocol reading — the power generators of the literature are **partial re-entanglement** of the fold, and the bad set is torsion-valued because the entangling gates are; and **307-F**: the honest null — **nothing here is a quantum algorithm, and no speedup is claimed or available**

**2026-08-18.** Analytic. Question: what are the applications of the qubit factorisation? Six, with
their tools, plus one non-application stated plainly.

---

## 1. 307-A — bond dimension = Prony rank, and the free structures speak in phases

Cut the positions `μ_n = A ⊔ B`. Divisors factor: `P_T = P_{T_A}\,P_{T_B}`. So the membership
condition is a **bilinear form**:

> `Λ(P_T) \;=\; \mathcal B\big(P_{T_A}, P_{T_B}\big)`, `\qquad \mathcal B(f,g) := Λ(fg)`, whose matrix
> in the monomial basis is the **Hankel matrix** `H_{ij} = Λ(z^{i+j})`.

To decide membership, the `A`-side must transmit `H\,c(T_A)` — a vector in the column space of `H`.
Hence:

> ### **The bond dimension of `Z_m(Λ)` across any cut is `p^{\mathrm{rank}(H)} = p^{\mathrm{rank}(Λ)}`** — the Prony rank of the functional (Kronecker). **R300's rank flag and R306's complexity dichotomy are the same measure**, and the qubit lens supplies the proof rather than the analogy.

And now the free structures, computed:

| `Λ` | the message | #messages | `\log_2` |
|---|---|---|---|
| `\mathrm{ev}_c` (rank 1) | "is `c ∈ T_A`?" | **2** | 1 bit |
| phase `a[1]+b[z^m]` (rank 2) | `\prod T_A ∈ μ_n` | **`n = 256`** | **8 bits** |
| crystal (confluent rank 2) | the paired-order parity datum | `O(n)` | 8 bits |
| generic rank `r` | `H\,c(T_A) ∈ 𝔽_p^{\,r}` | `p^{\,r}` | `255r` bits |

> ### **The free structures are exactly those whose cut-message is *torsion-valued* rather than field-valued.** The campaign's oldest number — one free condition costs `8` bits where a generic one costs `255` — is precisely `\log_2 n` versus `\log_2 p` **as bond dimensions across a cut**. "Free = low complexity" is now a computation, not a slogan.

## 2. 307-B — the rectangle decomposition is the two-pool Vandermonde

Communication complexity's standard move: a family with `M` messages decomposes into `≤ M`
**combinatorial rectangles** `A_μ × B_{\barμ}`, whence `|Z| = \sum_μ|A_μ|\,|B_{\barμ}|`. For the
phase functional this is `\sum_{μ∈μ_n}` of a product of two subset-counts — **exactly R264's
two-pool Vandermonde assembly** (`M_ς = \sum_kC(64,k)C(\text{free},\cdot)`), and R192-A's
`35 = \sum_kC(4,k)C(3,3-k)` is its small instance.

> ### The campaign has been running rectangle decompositions since R192 without the name. *Consequence*: the **rectangle bound** and its refinements (discrepancy, corruption, the log-rank machinery) are available and unused — and they bound families by *message distribution*, which is the exact shape of the S2 sectors.

## 3. 307-C — the seam as tensors against the product-state locus

Write the exponent in binary: `α^i = \prod_{j}\big(α^{2^j}\big)^{i_j}`. So for `ε ∈ \{0,\pm1\}^{128}`
(seven qubits),

> `D(α) \;=\; \big\langle\, \tilde ε\;,\; \textstyle\bigotimes_{j=0}^{6}\,(1,\ α^{2^j})\,\big\rangle`,
> with `\tilde ε` the **`\{0,\pm1\}`-tensor** of format `2^{\otimes 7}`.

The right-hand vector is a **rank-1 (product) tensor**, and as `α` varies it traces the **rational
normal curve** — the moment curve of `GEOMETRIC_PRIZE` §1.ii, now recognised as *the product-state
locus of the qubit factorisation*. So:

> ### **The seam: can a ternary `2^{\otimes7}` tensor annihilate a given point of the product-state locus?** A hyperplane meets the degree-127 rational normal curve in at most 127 points, so each tensor is bad for at most 127 values of `α` — the per-prime companion of 288-A's per-vector statement.
>
> *Tool this opens*: **slice rank and the Croot–Lev–Pach polynomial method** — designed for exactly "sparse/low-rank tensors versus product structure", flagged as untried since R226 and now with a target sharp enough to aim at. It is also the first framing in which the seam's object is a *tensor* rather than a lattice vector, which matters because the CLP method is insensitive to the metric obstruction (R276 §7) that killed the Hilbert-space routes.

## 4. 307-D — trellis complexity: the code is maximal, the attacks are minimal

Coding theory's own bond dimension is the **trellis state complexity**. For an `[n,k]` code the
minimal trellis has `s_i = k - \max(0,\,i-(n-k)) - \max(0,\,k-i)` at cut `i`, and for `n = 2k` this
peaks at `s_{n/2} = k`:

> ### **MDS codes attain the maximum possible trellis state complexity at every cut** (`p^{128}` states at the middle for our code) — the classical fact that MDS codes have the worst trellises. Meanwhile the free attack families have state complexity `n` or `2` (§1).
>
> So the prize, in native coding-theoretic complexity language: **the code is the most complex object at every cut; the adversary's structures are the least; can anything in between be large?** This is a question with a real classical literature (Muder's bound, the Wolf bound, sectionalisation, Kschischang–Sorokine) and it is a *different* literature from every one the campaign has priced.

## 5. 307-E — the protocol reading

From 306-B (FRI = the QFT circuit with each controlled phase replaced by a random product phase,
then that qubit measured):

- **Power generators are partial re-entanglement.** The literature's `\mathrm{Gen}(ℓ;α) = (1,α,\dots,α^{ℓ-1})`
  ([ACFY24b], and the batched/weighted variants) uses an *index-dependent* phase where plain FRI
  uses a global one. In the circuit picture that is a partial restoration of the controlled gate —
  which is a *design axis*, not a trick: **how much of the twiddle's control do you buy back, and at
  what verifier cost?**
- **Why the bad set is small, structurally.** The honest twiddles are `μ_n`-valued, so a random
  product phase can only coincide with the controlled one on the torsion alphabet: **`≤ n` bad
  challenges out of `p`** — R148's measured law ("bad challenges lie ON the arc"), now with its
  reason.
- **Tower exposure is a qubit count.** `v_2(p-1)` is the number of qubits the field supports; a
  relation lifts up the tower (R304 §4), so the per-field certificate of 301-A must be run per
  supported level — i.e. once per qubit.

## 6. 307-F — the honest null: no quantum anything

Stated plainly so no later round over-claims:

> **Nothing here is a quantum algorithm.** The "qubits" are bookkeeping for the radix-2 FFT; no
> quantum resource, no superposition, no speedup is used or implied. The prize is a *combinatorial*
> question requiring **non-existence**, which no algorithm — quantum or classical — answers. Grover
> on the divisor space would be irrelevant; the Ring-SIS instance of 301-A needs a *certificate of
> absence*, and the quantum lattice literature offers nothing for that direction. The lens's value
> is entirely classificatory and complexity-theoretic.

Likewise: **no norms** (R306 §7) — bond dimension bounds description length, never counts.

## 7. Ranking, with tools attached

```
307-C  seam as ternary tensor vs the product-state locus -> SLICE RANK / CLP.        [best new tool]
307-A  bond dimension = Prony rank; free = torsion-valued message; 8 vs 255 bits
       is a bond-dimension gap.                                                       [PROVED here]
307-D  MDS = maximal trellis complexity, free families minimal -> the trellis
       literature (Muder/Wolf/sectionalisation), a genuinely new one for us.          [new literature]
307-B  rectangles = R264's two-pool Vandermonde -> rectangle/discrepancy bounds.      [tool, unused]
307-E  protocol: power generators = partial re-entanglement; bad set torsion-valued;
       tower exposure = qubit count.                                                  [write-up value]
307-F  no quantum anything.                                                           [guardrail]
```

## Fences

307-A is displayed: `P_T = P_{T_A}P_{T_B}`, the bilinear form's matrix is Hankel, the message is
`H\,c(T_A)`, and `\mathrm{rank}(H)` is the Prony rank by Kronecker; the message counts in the table
are computed per family (the crystal row is stated at grade — the paired-order datum is `O(n)` and
the exact constant is not pinned here). 307-B is an identification of a decomposition already in
the corpus, not a new bound. 307-C's tensor identity is exact; the "≤127 bad `α` per tensor" is
Bézout against the rational normal curve; **slice rank is named as an available method, with no
claim that it applies** — CLP-type results need a suitable field/format hypothesis that has not been
checked. 307-D's trellis formula is the classical minimal-trellis state profile and the MDS maximality
is standard; the *analogy* between the code's trellis and the list family's bond dimension is a
rhyme (the objects are dual, not equal) and is flagged as such — what is exact is each side
separately. 307-E's first bullet is a reading of the literature's generators, not a claim about
their provenance. No computation was run.

**The prize is not proved.** But the lens now has a job list rather than a metaphor: it computed the
campaign's oldest constant as a bond dimension, named the decomposition the campaign was already
using, handed the seam to the one polynomial method that was flagged and never tried, and pointed at
a coding-theory literature — trellis complexity — that a hundred rounds of packing, lattices and
LPs never touched.
