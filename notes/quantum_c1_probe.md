# Quantum C1 probe: exact linear opacity is forced; quantum source coding is a different task

*2026-07-24. Charge: resolve/fence the quantum-C1 flag in
`quantum_diamantane.md` §2.2. This note reads `w`-sparse as the full
alphabet of vectors of weight at most `w` over `F_p` (the exact-weight
version has the same conclusion under the ordinary nondegenerate
`p>2`, `n`-large regime). `r` is the number of emitted `F_p` qudits.
Tags retain the corpus convention; [COMPUTED] below is elementary
linear/dimension accounting, not a claimed literature theorem.*

---

## 0. VERDICT (read first)

**Sharp verdict: [FORCED opacity 2 for exact linear].**  If “linear/syndrome
coherent compressor” means the coherent lift of a single `F_p`-linear map
`H:F_p^n→F_p^r` which is exactly invertible on *every* `w`-sparse vector,
then `r≥2w`; RS/BCH with `r=2w` is optimal.  This is the classical
Singleton-distance converse, not an Ancheta converse and not a quantum
one. [VERIFIED source + COMPUTED]

**But the unrestricted compression question has a route, already
classically.**  The sparse alphabet has
`N = Σ_{j≤w} C(n,j)(p−1)^j` elements.  An arbitrary reversible enumeration
of it gives an exact coherent isometry into `ceil(log_p N)` qudits.  For a
flat sparse alphabet, this is `ceil(S(ρ)/log p)` and has opacity tending to
one in the domain-limited regime.  It is not linear, not a syndrome, and
does not retain Diamantane's decoder/check/update structure. [COMPUTED]

Thus “quantum C1” is **not** an open entropy-compression problem unless the
linear/syndrome/composable-interface restriction is retained.  With that
restriction, the factor two is already forced and no arithmetic
self-averaging question remains.  Without it, quantum mechanics supplies
no extra leverage: reversible classical indexing already gives the route.

---

## 1. The three tasks must not be merged

| task | exact requirement | governing lower bound | status |
|---|---|---|---|
| **Linear sparse sketch** | `H` injective on all `wt≤w` vectors | `r≥2w` | forced |
| **Exact coherent source compression** | isometry on `span{|x⟩:x∈A}` | `p^r≥dim span = |A|` | arbitrary indexing attains it |
| **Schumacher compression** | block CPTP encoder/decoder, entanglement fidelity `→1` | asymptotic rate `S(ρ)` | theorem |

The first is the coherent Diamantane interface.  The second is a zero-error
dimension problem.  The third is a vanishing-error, many-copy source-coding
problem.  A Knill--Laflamme code is yet a fourth task: protecting an
*unknown logical state* against a specified physical noise set.
[VERIFIED source + COMPUTED]

---

## 2. Classical C1 / syndrome coding

### Q1 — Is opacity ≈2 theorem-forced or only typical?

**Answer: theorem-forced for the precise exact, global linear promise;
otherwise neither Ancheta nor Singleton proves a factor-two statement.**

Let `C=ker H`.  Exact recovery of every `wt≤w` vector from `Hx` is
equivalent to

```
Hx = Hy, wt(x),wt(y) ≤ w  ⇒ x=y
              ⇔ d(C) ≥ 2w+1.
```

The kernel is an `[n,n−r,d(C)]_p` linear code.  Singleton says
`d(C)≤r+1`; hence `r≥2w`.  A length-`n≤p` MDS RS parity-check matrix with
`r=2w` reaches the bound.  This is a worst-case converse: it does not use a
source distribution, typicality, C1, or self-averaging. [VERIFIED source +
COMPUTED]

For an exact-weight-only alphabet, the same collision-to-low-weight-kernel
argument applies after the routine padding/partition reduction (in the
corpus regime `p>2`, enough spare coordinates).  Stating the theorem for
`wt≤w` avoids peripheral boundary cases. [COMPUTED]

**What Ancheta does and does not say.**  Ancheta proves that syndrome-source
coding can approach the entropy of a binary memoryless source with
arbitrarily small distortion, and gives a distortionless universal
construction for source ensembles.  It therefore disproves any blanket
claim that “linearity itself costs factor two.”  It does **not** state the
above sparse, zero-error, fixed-map Singleton converse, nor an exact
factor-two mismatch theorem. [VERIFIED source]

So classical C1's “residual syndrome incompressible” question survives only
for a weaker/different goal: e.g. a chosen source law, average error,
restricted decoder, or a proposed extra structured residual.  It cannot
lower the exact-global-linear `2w` floor.

---

## 3. Quantum converse ledger

### Q2 — Do Knill--Laflamme / CSS / stabilizer bounds force `2w`?

**No, not as a source-compression theorem.**  Knill--Laflamme characterizes
when a code subspace can perfectly recover from a *set of physical error
operators*: `P E_a†E_b P=c_ab P`.  It does not constrain the output
dimension of an isometry that merely relabels a known sparse basis alphabet.
[VERIFIED source]

The `2w` lower bound for the coherent syndrome map is inherited verbatim
from §2: on computational basis states it is `|x⟩→|Hx⟩`; isometry requires
the classical labels `Hx` be distinct.  Superposition/entanglement with a
reference strengthens this from “decode labels” to “the map must be
injective,” but adds no further factor. [COMPUTED]

**Do not use the quantum Singleton bound as `r≥2w`.**  A general
`[[n,k,d]]_p` quantum code obeys `k+2(d−1)≤n`.  To correct `w` arbitrary
Pauli errors requires `d≥2w+1`, hence quantum-code redundancy
`n−k≥4w`, not `2w`.  A CSS code may use a classical `2w`-check sector to
correct only one classical-type error (say `X` errors); that is an error
model statement, not the rate of a source compressor. [VERIFIED source +
COMPUTED]

### Q3 — Can coherence reach `S(ρ)` without a syndrome?

**Yes for a flat finite sparse alphabet, exactly; for a general i.i.d.
quantum source, only asymptotically with allowed error.**

For `A={x:wt(x)≤w}`, choose a bijection `i:A→{0,…,|A|−1}` and implement
reversibly
`|x⟩|0⟩ ↦ |0⟩|i(x)⟩`.  This is an isometry on the sparse subspace and
preserves every sparse-support superposition and reference entanglement.
Its output dimension is minimal by dimension counting.  If
`ρ=|A|^{-1}Σ_x |x⟩⟨x|`, then `S(ρ)=log₂|A|`, so it reaches the entropy
floor up to qudit rounding in one copy. [COMPUTED]

For nonuniform `ρ`, an exact isometry on its full support instead costs
`log₂ rank(ρ)`, which can exceed `S(ρ)`.  Schumacher's theorem reaches
`S(ρ)` per copy only for blocks with error/fidelity tending to zero.  Its
standard encoder performs a typical-subspace measurement/projection and an
isometry on the typical subspace; it is not an exact globally reversible
syndrome map. [VERIFIED source]

### Q4 — Quantum-specific obstruction or route?

The route is quantum-compatible but not quantum-specific: a reversible
classical enumerator lifts to a coherent isometry.  No-cloning is no
obstruction because decompression applies the inverse isometry and restores,
rather than copies, the input. [COMPUTED]

The quantum-specific distinctions are real but do not rescue a linear rate:

* **exact versus approximate:** exact compression is rank/dimension-limited;
  Schumacher's entropy statement is asymptotic vanishing-error.
  [VERIFIED source]
* **QEC versus compression:** KL/CSS constrain recovery from noise, not
  source-label indexing. [VERIFIED source]
* **entanglement assistance:** it may change communication primitives, but
  cannot make an exact isometry embed an `N`-dimensional source subspace in
  a smaller `p^r`-dimensional output without an external system that retains
  the missing information. [COMPUTED]

Accordingly, after imposing linear syndrome structure, quantum C1
**collapses to a classical linear-algebra statement, not classical
self-averaging wearing `S(ρ)`.**  After dropping that structure, generic
enumeration resolves the rate objective but abandons the interface whose
linearity was valued.

---

## 4. Rate accounting and corpus translation

For the exact-weight flat source,
`N=C(n,w)(p−1)^w` and

```
S(ρ)/log₂p = log_p N
            = w + log_p C(n,w) + w log_p(1−1/p).
```

When `log p≫log n`, the final two terms are lower order relative to `w`;
an enumerative isometry uses `≈w` `p`-qudits, whereas an exact linear
syndrome uses `2w`.  Thus opacity `≈2` is the price of the **exact
all-sparse, linear-syndrome interface**, not a von-Neumann-entropy
obstruction. [COMPUTED]

This preserves the valid corpus lessons:

* `it_lens_for_fri_starks.md` §2 remains right that entropy alone cannot
  settle arithmetic concentration/list-size interiors.  That barrier is
  irrelevant to the Singleton lower bound and to arbitrary enumeration.
  [ANALOGY / scope fence]
* `crystal_lessons_optimality.md` lessons 1--2 still motivate an explicit
  ground state and a sharp exact boundary.  The `2w` boundary is sharp
  *inside* the linear class. [ANALOGY + COMPUTED]
* The MDL note's cautious statement is the correct one: Ancheta supports
  matched/average syndrome coding, while the exact-factor claim requires
  the additional distance/Singleton hypothesis supplied here.
  [VERIFIED corpus + VERIFIED source]

---

## 5. Claim ledger

| claim | tag |
|---|---|
| Exact global `F_p`-linear recovery of all `wt≤w` vectors requires `r≥2w`; RS attains it | [VERIFIED source + COMPUTED] |
| Ancheta proves near-entropy small-distortion syndrome coding and a distortionless universal construction; not a factor-two converse | [VERIFIED source] |
| KL is necessary/sufficient for recovery from an error set, not a source-compression lower bound | [VERIFIED source] |
| Quantum Singleton gives `n−k≥4w` for arbitrary-quantum-error correction at distance `2w+1`; it must not be identified with compressor output rate | [VERIFIED source + COMPUTED] |
| Arbitrary exact coherent compression of a sparse subspace costs `ceil(log_p|A|)` qudits and can be achieved by reversible indexing | [COMPUTED] |
| Flat sparse source has `S(ρ)=log₂|A|`, hence indexing reaches opacity one up to rounding | [COMPUTED] |
| General Schumacher coding reaches `S(ρ)` only asymptotically with vanishing error, by typical-subspace machinery rather than an exact syndrome map | [VERIFIED source] |
| Quantum C1 as a request to beat exact linear `2w` is closed; as a request to preserve the Diamantane interface while changing its restrictions, its specification is [OPEN] | [OBSTRUCTION / OPEN] |

---

## 6. Sources checked this session

1. B. Schumacher, *Quantum coding*, Phys. Rev. A **51**, 2738 (1995),
   doi:10.1103/PhysRevA.51.2738; primary statement of the quantum source
   coding theorem and faithful/entangled-source formulation.
2. H. Barnum, C. Fuchs, R. Jozsa, B. Schumacher, *A general fidelity limit
   for quantum channels*, Phys. Rev. A **54**, 4707 (1996),
   arXiv:quant-ph/9603014; general converse below `S(ρ)`.
3. T. C. Ancheta Jr., *Syndrome-source-coding and its universal
   generalization*, IEEE TIT **22** (1976), doi:10.1109/TIT.1976.1055578;
   NASA report 19750019702.
4. E. Knill and R. Laflamme, *Theory of quantum error-correcting codes*,
   Phys. Rev. A **55**, 900 (1997), arXiv:quant-ph/9604034.
5. Classical Singleton bound; a parity-check matrix of redundancy `r`
   has kernel distance at most `r+1`.  Standard coding-theory result;
   RS codes meet it for `n≤p`.
6. R. Cleve, D. Gottesman, H.-K. Lo, *How to share a quantum secret*,
   Phys. Rev. Lett. **83**, 648 (1999), arXiv:quant-ph/9901025; standard
   quantum Singleton bound `k+2(d−1)≤n` (also originally Cerf--Cleve).
7. S. M. Braunstein, C. A. Fuchs, D. Gottesman, H.-K. Lo,
   *A quantum analog of Huffman coding*, IEEE TIT **46**, 1644 (2000),
   arXiv:quant-ph/9904020; coherent variable/indeterminate-length coding
   is compatible with superposition, but its fixed-budget source theorem
   remains asymptotic.

## 7. Non-claims

* This does **not** prove that a reversible enumerator has Diamantane's
  desired FFT locality, linear updates, syndrome verification, or efficient
  decoder.  Those requirements are exactly where a new constrained problem
  could remain.
* This does **not** claim a quantum code of redundancy `2w` corrects `w`
  arbitrary quantum errors; that would contradict the quantum Singleton
  accounting above.
* This does **not** use the result to settle the corpus's arithmetic C1
  about RS fibres/list sizes.  It fences a different question: exact linear
  sparse-source compression.
