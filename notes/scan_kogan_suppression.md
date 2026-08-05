# Scan: Kogan (char-2 Hamiltonian-cycle-polynomial/permanent) + Fourier-interferometer suppression law

Sourced fetches only. Verbatim quotes with citations; no interpretation, no connection to
the crystal/proxigap program (left to the reasoner).

---

## 1. Kogan's result: Hamiltonian cycle polynomial, permanent, characteristic 2/3

### Primary source used
Wikipedia, "Computing the permanent" article, raw wikitext fetched directly via
`https://en.wikipedia.org/w/index.php?title=Computing_the_permanent&action=raw`
(rendered article: https://en.wikipedia.org/wiki/Computing_the_permanent).
This is where the article's Kogan(1996) harvtxt citations (the "[16]"-type reference in
the rendered page) live. Attempts to reach the original Kogan 1996 FOCS paper directly
(IEEE Xplore document 548469, Semantic Scholar record) returned empty/unrenderable
content via WebFetch — see UNSOURCED note below.

### Verbatim statement A — char-3 permanent formula attributed to Kogan (1996)
> "Second, for {{mvar|p}} = 3 there is the following formula for an n×n-matrix
> <math>A</math>, involving the matrix's principal [[minor (linear algebra)|minors]]
> ({{harvtxt|Kogan|1996}}):
> :<math>\operatorname{per} (A) = (-1)^n \sum_{J\subseteq\{1,\dots,n\}} \det(A_J)\det(A_\bar{J}),</math>
> where <math>A_J</math> is the submatrix of <math>A</math> induced by the rows and
> columns of <math>A</math> indexed by <math>J</math>, and <math>\bar J</math> is the
> complement of <math>J</math> in <math>\{1, \dots, n\}</math>, while the determinant of
> the empty submatrix is defined to be 1."

(source: wikitext line 48–51 of Computing_the_permanent)

confidence: fetched-verbatim (Wikipedia text; formula is attributed to Kogan(1996) by the
article but this is Wikipedia's paraphrase/restatement of Kogan's paper, not Kogan's own
wording — the underlying FOCS paper itself was not directly fetched)

### Verbatim statement B — the char-2 Hamiltonian-cycle-polynomial identity (derived from A in char 2)
> "In characteristic 2 the latter equality turns into <math>\operatorname{ham} (A) =
> \sum_{J\subseteq \{2,\dots,n\}} \det(A_J)\operatorname{det}(A_\bar{J})</math> what
> therefore provides an opportunity to polynomial-time calculate the [[Hamiltonian
> path|Hamiltonian cycle]] polynomial of any [[unitary matrix|unitary]] <math>U</math>
> (i.e. such that <math>U^\textsf{T} U = I</math> where <math>I</math> is the identity
> ''n''×''n''-matrix), because each minor of such a matrix coincides with its algebraic
> complement: <math>\operatorname{ham} (U) = \operatorname{det}^2(U + I_{/1})</math>
> where <math>I_{/1}</math> is the identity ''n''×''n''-matrix with the entry of indexes
> 1,1 replaced by 0."

(source: wikitext line 67 of Computing_the_permanent. Note: this sentence is a direct
continuation of the paragraph introducing the "ham" convolution formula
`ham(A) = Σ_{J⊆{2,...,n}} det(A_J) per(A_J̄) (-1)^|J|` given in char-0, at line 64–65 of
the same article, immediately preceding the char-2 specialization. The char-0 formula
itself is not attributed by name to Kogan in the surrounding text — the sentence
attributing to Kogan(1996) is the char-3 permanent formula (Statement A) and the
k-semi-unitary result (Statement C) below.)

confidence: fetched-verbatim (Wikipedia text)

### Verbatim statement C — THE key statement: Kogan's k-semi-unitary result and its
### explicit char-2/Hamiltonian-cycle-polynomial parallel (this is the closest the article
### comes to a direct "Kogan's result relating computing the Hamiltonian cycle polynomial
### to the permanent, especially over char 2" statement)
> "It was also shown ({{harvtxt|Kogan|1996}}) that, if we define a square matrix
> <math>A</math> as k-semi-unitary when <math>\operatorname{rank}(A^\textsf{T} A - I) =
> k</math>, the permanent of a 1-semi-unitary matrix is computable in polynomial time
> over fields of characteristic 3, while for {{mvar|k}} > 1 the problem becomes
> [[Sharp-P-complete|#3-P-complete]]. (A parallel theory concerns the [[Hamiltonian
> path|Hamiltonian cycle]] polynomial in characteristic 2: while computing it on the
> unitary matrices is polynomial-time feasible, the problem is #2-P-complete for the
> k-semi-unitary ones for any ''k'' > 0)."

(source: wikitext line 79 of Computing_the_permanent, immediately following statement B)

**IMPORTANT caveat on attribution, stated plainly (not interpretation, just what the text
itself indicates):** the parenthetical sentence about the char-2 Hamiltonian-cycle-polynomial
being "polynomial-time feasible" on unitary matrices and "#2-P-complete" for k-semi-unitary
matrices (any k > 0) is presented by the Wikipedia article as "a parallel theory" in the
same sentence/paragraph as the Kogan(1996)-cited char-3 permanent result, but it does NOT
carry its own explicit `{{harvtxt|Kogan|1996}}` citation marker — only the preceding
char-3/permanent clause is directly tagged to Kogan(1996) in the wikitext. Whether the
char-2/Hamiltonian-cycle-polynomial half is also from Kogan(1996) specifically, or is the
Wikipedia article's own "parallel theory" extension/restatement, is not disambiguated by
the wikitext's citation markup itself.

confidence: fetched-verbatim (Wikipedia text) for the quoted sentence; the
attribution-scope caveat above is a direct textual observation, not an inference about
Kogan's paper's actual contents.

### Wikipedia's exact bibliographic entry for Kogan (1996)
> "*{{citation| first = Grigoriy |last = Kogan
>   |title = Proceedings of 37th Conference on Foundations of Computer Science
>  |chapter = Computing permanents over fields of characteristic 3: Where and why it becomes difficult
>  |pages = 108–114
>  | year = 1996
>   |doi = 10.1109/SFCS.1996.548469
>  |isbn = 0-8186-7594-2
>  |s2cid = 39024286
>  }}"

(source: wikitext line 181–189 of Computing_the_permanent; renders as: Kogan, Grigoriy
(1996), "Computing permanents over fields of characteristic 3: Where and why it becomes
difficult", Proceedings of 37th Conference on Foundations of Computer Science
[= 37th Annual Symposium on Foundations of Computer Science, FOCS 1996], pp. 108–114,
doi:10.1109/SFCS.1996.548469, ISBN 0-8186-7594-2, S2CID 39024286.)

confidence: fetched-verbatim (Wikipedia text)

### UNSOURCED / not directly fetched
- The original Kogan 1996 FOCS paper text itself (via IEEE Xplore
  https://ieeexplore.ieee.org/document/548469 and via Semantic Scholar
  https://www.semanticscholar.org/paper/Computing-permanents-over-fields-of-characteristic-Kogan/0417babf0d312dbc8c4dd4436f0411cb15a4e198)
  could NOT be fetched — both WebFetch calls returned empty/no content (likely
  JS-rendered pages or access-gated). No statement from the primary paper itself is
  reported here; everything above is via the Wikipedia secondary source.
- A WebSearch result snippet asserted co-authorship as "Grigory P. Kogan and Johann A.
  Makowsky" — this is UNSOURCED (not verified against the primary paper or against
  Wikipedia's citation, which lists only "Grigoriy Kogan" as author). Do not treat the
  Makowsky co-authorship as established; it is flagged here only because it surfaced in
  search results and should not be silently dropped nor silently trusted.
- Whether the Hamiltonian-cycle-polynomial/char-2 clause in Statement C is Kogan's own
  result or a later restatement (e.g. by Knezevic & Cohen 2017, whose paper is cited
  immediately after in the same article for further extensions) is UNSOURCED beyond the
  textual attribution-scope caveat given above. The Knezevic & Cohen (2017) paper itself
  ("Some facts on Permanents in Finite Characteristics", arXiv:1710.01783) was located
  (https://arxiv.org/pdf/1710.01783) but its own text was not fetched/quoted in this scan.

---

## 2. Fourier-interferometer suppression / zero-transmission law (boson sampling)

### Primary source
Tichy, M. C., Tiersch, M., de Melo, F., Mintert, F., Buchleitner, A., "Zero-Transmission
Law for Multiport Beam Splitters", Physical Review Letters 104, 220405 (2010).
arXiv:1002.5038. Fetched via ar5iv HTML mirror:
https://ar5iv.labs.arxiv.org/html/1002.5038
(abstract also independently confirmed via https://arxiv.org/abs/1002.5038)

### Verbatim abstract
> "The Hong-Ou-Mandel effect is generalized to a configuration of n bosons prepared in
> the n input ports of a Bell multiport beam splitter. We derive a strict suppression law
> for most possible output events, consistent with a generic bosonic behavior after
> suitable coarse graining."

(source: arXiv:1002.5038 abstract, https://arxiv.org/abs/1002.5038)

confidence: fetched-verbatim

### Input configuration (matrix convention / setup)
> "arrangements of n particles in the n modes by a vector s→=(s₁,s₂,…sₙ), with sₖ the
> number of particles in the output mode k, and ∑ᵢ₌₁ⁿsᵢ=n"

Input state: one boson in each of the n input ports (initial state
|Ψ⟩ = ∏ᵢ₌₁ⁿ a†ᵢ|0⟩ per the ar5iv-fetched text) — i.e., the fixed Fock input (1,1,...,1),
generalizing two-photon Hong-Ou-Mandel to n photons into n modes of a Bell/Fourier
multiport beam splitter. The paper's derivation and the equation below are stated for
this specific input configuration; no sentence generalizing the law to arbitrary input
occupation patterns was found in the fetched text.

Interferometer matrix (Bell/Fourier multiport beam splitter), unitary Fourier(DFT) matrix:
> "U_{jk} = e^{2πi(j-1)(k-1)/n}/√n"
with indices j,k = 1,...,n.

confidence (both quoted items): paraphrased-from-fetch — obtained via WebFetch's
summarization of the ar5iv HTML page rather than a raw-text pull of the source; the
quoted strings are as returned by the fetch tool and are represented here as close to
verbatim as the tool provided, but the underlying LaTeX/unicode rendering could not be
independently double-checked against raw source in this scan.

### The suppression law itself (combinatorial vanishing condition)
Construction of the "arrangement" vector d(s→): concatenate, for each output port j
(j = 1,...,n), the port index j repeated sⱼ times — i.e.
d→ = ⊕ⱼ₌₁ⁿ ⊕ₖ₌₁^{sⱼ} (j)
Example given in the paper (as fetched): for s→ = (2,1,0,2,0), d→(s→) = (1,1,2,4,4).

Suppression law:
> "Events characterized by s→ are strictly suppressed if the sum of vector-components
> dₗ(s→) is not dividable by n: Q(s→):=Mod(∑ₗ₌₁ⁿdₗ(s→),n)≠0 ⇒ ⟨Ψ|Φ(s→)⟩=0"

In plain terms as returned by the fetch: if the sum of the components of d(s→) is not
divisible by n, the transition amplitude ⟨Ψ|Φ(s→)⟩ (a permanent of a DFT/Fourier
submatrix, per the paper's boson-sampling formalism) vanishes identically. This was
reported by the fetch as "Equation 6" of the paper.

confidence: paraphrased-from-fetch (ar5iv HTML summarized via WebFetch; equation-number
label "(6)" and the exact LaTeX rendering are as reported by the fetch tool, not
independently re-verified against raw source text in this scan)

### Related/follow-up paper checked (per task's "arXiv ~1305.xxxx" pointer) — NOT the
### suppression-law source; recorded for completeness
Task description mentioned "arXiv ~1305.xxxx" possibly referring to "Stringent and
efficient assessment of boson sampling devices". Two candidates were checked:
- arXiv:1305.4346 — fetched abstract: "We pose a generalized Boson Sampling problem...."
  (this is a DIFFERENT paper, on Gaussian-input boson sampling, NOT the Tichy et al.
  suppression-law/assessment paper; confirmed via WebFetch it does not discuss the
  zero-transmission law). confidence: fetched-verbatim (abstract only)
- The actual "Stringent and efficient assessment of Boson-Sampling devices" paper
  (Tichy, Mayer, Buchleitner, Mølmer) was located via WebSearch at arXiv:1312.3080
  (Phys. Rev. Lett. 113, 020502 (2014); https://arxiv.org/abs/1312.3080), NOT 1305.xxxx.
  Its full text/theorem statements were NOT fetched in this scan — only its existence,
  title, authors, arXiv ID, and venue were established via WebSearch snippets.
  confidence: UNSOURCED beyond bibliographic identification (title/authors/arXiv
  ID/venue only; no verbatim statement quoted from this paper).

### UNSOURCED / not directly fetched
- Full text of arXiv:1312.3080 ("Stringent and efficient assessment of Boson-Sampling
  devices") — only bibliographic metadata was obtained (via WebSearch snippets), not
  fetched and quoted directly.
- Raw/original LaTeX source of arXiv:1002.5038 was not pulled directly (e.g. via
  arxiv.org/e-print or the PDF); the ar5iv HTML mirror was used via WebFetch, which
  summarizes rather than returning raw text verbatim. Equation numbering ("(6)") and
  exact typography of the suppression-law formula should be treated as
  paraphrased-from-fetch, not a raw-source verbatim capture.

---

## Bibliographic references (as sourced above)

1. Kogan, Grigoriy (1996). "Computing permanents over fields of characteristic 3: Where
   and why it becomes difficult." Proceedings of 37th Conference on Foundations of
   Computer Science (FOCS 1996), pp. 108–114. doi:10.1109/SFCS.1996.548469.
   ISBN 0-8186-7594-2. S2CID 39024286.
   [via Wikipedia "Computing the permanent" citation list — primary paper not directly
   fetched]

2. Tichy, M. C., Tiersch, M., de Melo, F., Mintert, F., Buchleitner, A. (2010).
   "Zero-Transmission Law for Multiport Beam Splitters." Physical Review Letters 104,
   220405. arXiv:1002.5038. https://arxiv.org/abs/1002.5038
   [fetched via ar5iv mirror: https://ar5iv.labs.arxiv.org/html/1002.5038]

3. (bibliographic-only, not content-fetched) Tichy, M. C., Mayer, K., Buchleitner, A.,
   Mølmer, K. (2014). "Stringent and efficient assessment of Boson-Sampling devices."
   Physical Review Letters 113, 020502. arXiv:1312.3080.
   https://arxiv.org/abs/1312.3080
