# Lit sweep #28: Near-minimum-weight ternary codewords of split \(p\)-ary BCH codes

*2026-07-21. Object.* Prime \(p\), \(n\mid p-1\) a \(2\)-power, \(g\in\mathbb F_p\) primitive \(n\)th root.
Cyclic code \(\mathcal C_w\subseteq\mathbb F_p^n\) with defining set \(\{g^0,\ldots,g^w\}\) (so
\(\prod_{j=0}^w(X-g^j)\mid D(X)\)). BCH bound \(d\ge w+2\). Count ternary balanced
codewords \(\delta\in\{-1,0,1\}^n\) of weight \(2s\) with \(w<s\le 2w-1\) (window just above
designed distance). Regime: \(w=\gamma n\) (\(\gamma\) fixed small \(\Rightarrow\) rate \(\to1\)),
\(p\approx n^{1/\alpha}\) with \(\alpha=\log n/\log p\) near \(1\).

**Decisive question.** Is this count \(\mathrm{poly}(n)\), or can it be exponential?

**Decisive answer.** **No published theorem bounds it by \(\mathrm{poly}(n)\) in this regime.**
Classical BCH weight-distribution technology is almost entirely about **extension-field**
codes (length \(q^m-1\) over \(\mathbb F_q\)) with designed distance **not** a constant fraction
of length, and about **full** \(\mathbb F_q\)-alphabet weight enumerators — not
\(\{-1,0,1\}\)-valued words of a **split** code over the prime field. The count remains
open; heuristics (main term \(\binom ns^2/p^w\)) suggest it is typically \(0\) or tiny when
\(p\) is large, but that is not a theorem.

*Internal reformulation.* Exact match to the “gas” in
[`gas_at_large_w.md`](gas_at_large_w.md): window collisions \(\Leftrightarrow\) weight-\(2s\)
ternary codewords of \(\mathcal C_w\) that are not \(\mu_{d_0}\)-invariant.

---

## Critical distinction (read first)

| Feature | Classical BCH literature | This code \(\mathcal C_w\) |
|---|---|---|
| Alphabet / length | \(\mathbb F_q\), \(n=q^m-1\) (or divisor) | \(\mathbb F_p\), \(n\mid p-1\) |
| Roots \(g^j\) | live in **extension** \(\mathbb F_{q^m}\) | live in **base field** \(\mathbb F_p\) (**split**) |
| Designed distance \(\delta\) | often fixed \(t\), or special algebraic \(\sim q^{m/2}\) | \(\delta=\Theta(n)=\gamma n+O(1)\) |
| Rate | often moderate | \(\to 1\) (\(k=n-w-1\)) |
| Alphabet of counted words | all of \(\mathbb F_q^\times\) | **ternary** \(\{-1,0,1\}\), balanced |

Results that require \(\mathbb F_{2^m}\) / non-split defining sets **do not apply verbatim**.
Where a method could in principle adapt, no paper was found that carries it out for the
split constant-fraction-\(\delta\) ternary count.

---

## Headline

| # | Line | Gives \(\mathrm{poly}(n)\) in our regime? | Flag |
|---|---|---|---|
| 1 | Classical weight enumerators / Assmus–Mattson / MacWilliams | **No** | Wrong alphabet/length/\(\delta\)-scale |
| 2 | Krasikov–Litsyn / LP / Krawtchouk | **No** | Binary, small-\(t\) BCH; binomial near \(n/2\) |
| 3 | Ding–Li–Helleseth et al. exact \(A_d\) | **No match** | Extension length \(q^m-1\); special \(\delta\) |
| 4 | Sparse polys divisible by consecutive factors | **Partial adjacent only** | Dual/hardness; poly count **[NOT FOUND]** |
| 5 | Coppersmith / Howgrave-Graham / lattices | **No** (search, not upper bound) | Count bound **[NOT FOUND]** |
| 6 | Ternary / balanced / vanishing sums | Char-0 structure **FOUND**; mod-\(p\) poly count **[NOT FOUND]** | Lam–Leung classifies, does not bound gas |

---

## Item 1 — Classical weight distribution / Assmus–Mattson / MacWilliams

### What exists

- **Kasami–Peterson–Berlekamp / Kasami–Lin:** true \(d=\) designed distance for many
  **binary primitive** BCH / extended BCH families; affine invariance of extended codes;
  partial weight enumerators for small designed distance.
- **Assmus–Mattson:** if dual has \(\le d-t\) nonzero weights in \(\{1,\ldots,n-t\}\), then
  supports of weight-\(i\) words form a \(t\)-design (binary and \(q\)-ary versions).
- **MacWilliams identities:** relate \(A_i(C)\) and \(A_i(C^\perp)\); used to compute full
  enumerators when dual is simple (e.g. few weights).

### Ranges / mismatch

Assmus–Mattson **does not** produce an upper bound \(A_{2s}\le\mathrm{poly}(n)\) for a
rate-\((1-\gamma)\) code with \(d=\gamma n\). Designs give combinatorial regularity of
supports; the number of blocks is typically
\(\sim\binom n{2s}/\mathrm{Aut}\) scale — **exponential**, not polynomial, when \(s=\Theta(n)\).

For \(\mathcal C_w\), the dual is essentially the span of the rows
\((1,g^j,g^{2j},\ldots)\) for \(j=0,\ldots,w\) — an evaluation / generalized Reed–Solomon
type dual of dimension \(w+1\). Dual has many weights; Assmus–Mattson hypotheses for
large \(t\) fail. No paper applies AM to split \(p\)-ary BCH with \(\delta=\Theta(n)\) to
bound near-minimum \(A_i\).

**Verdict for our regime.** **Does not give \(\mathrm{poly}(n)\).** Applicable exact
enumerator for split \(\mathbb F_p\), \(\delta=\gamma n\), ternary subcount: **[NOT FOUND]**.

---

## Item 2 — Krasikov–Litsyn and LP / Krawtchouk successors

### Exact shape (representative)

**Cite.** I. Krasikov, S. Litsyn, *On spectra of BCH codes*, IEEE TIT **41** (1995);
*On the distance distribution of duals of BCH codes*, IEEE TIT **45** (1999);
Ashikhmin–Barg–Litsyn, *Estimates of the distance distribution…*, IEEE TIT.

**What they bound.** For **binary** (extended) BCH codes correcting a **fixed** or slowly
growing number \(t\) of errors (designed distance \(2t+1\ll n\)), the distance distribution
\(A_i\) is close to the **binomial** spectrum in a wide range of \(i\) (especially near
\(n/2\)), with explicit error via Krawtchouk / linear programming. Duals: Carlitz–Uchiyama
controls dual weights; LP upper-bounds \(B_i\).

### Ranges

- Binary Hamming scheme; \(t\) small relative to \(n\).
- Binomiality near the middle of the spectrum — **opposite** end from weight \(O(w)=O(\gamma n)\)
  with \(\gamma\) small (near-minimum for a high-rate code).

**Verdict.** **Does not give \(\mathrm{poly}(n)\)** for ternary near-minimum words of
rate-\((1-\gamma)\) \(p\)-ary split BCH. Extension of KL to that setting: **[NOT FOUND]**.

*(Note: binomial heuristic for a random \([n,n-w-1]_p\) code predicts
\(\mathbb E[A_{2s}]\asymp\binom n{2s}(p-1)^{2s}/p^{w+1}\), which at \(s\sim\gamma n\),
\(p\sim n\) is **exponentially small**, not exponential large — consistent with
`gas_at_large_w.md` main-term analysis. KL-style theorems do not prove the ternary
restriction of this.)*

---

## Item 3 — Ding / Li / Helleseth / Kløve exact minimum-weight counts (2015–2024)

### Exact shape

Large literature computing \(d=\delta\) and sometimes full weight distributions for
narrow-sense / antiprimitive BCH codes over \(\mathbb F_q\) of length \(n=q^m-1\),
\((q^m-1)/2\), \((q^m-1)/(q-1)\), etc., with designed distances of special form
(e.g. \(\delta=(q-\ell_0)q^{m-\ell_1-1}-1\), \(\delta=q^t+1\), small fixed \(\delta\le q-1\)).

**Cite (samples).** Ding–Du–Zhou, IEEE TIT **61** (2015); Ding, IEEE TIT **61** (2015);
Ding–Fan–Zhou, FFA **45** (2017); Zhu–Shi–Wang–Helleseth, IEEE TIT (2021); recent
arXiv:2604.23594 (locator polynomials, \(d=\delta\) for many families).

### Match to “length \(n\mid p-1\), over \(\mathbb F_p\), \(\delta=\Theta(n)\)”?

**No.** These codes have length exponential in the extension degree; alphabet is \(\mathbb F_q\)
with \(q\) small or \(q=p^e\); designed distance is **not** a fixed fraction \(\gamma\) of a
prime-field length \(n\mid p-1\). Exact \(A_d\) when computed is typically a **quasi-polynomial
in \(q^m\)** (exponential in \(m\)), not a bound of \(\mathrm{poly}(n)\) ternary words.

**Verdict.** Families matching the split constant-fraction regime: **[NOT FOUND]**.
Exact counts from this line: **do not answer** the decisive question.

---

## Item 4 — Sparse polynomials divisible by \(\prod_{j=0}^w(X-g^j)\)

### Reformulation

A ternary codeword is a polynomial \(D(X)=\sum\delta_i X^i\) with \(\delta_i\in\{-1,0,1\}\),
\(\mathrm{wt}(D)=2s\), divisible (in \(\mathbb F_p[X]/(X^n-1)\)) by the degree-\((w+1)\) factor
\(P(X)=\prod_{j=0}^w(X-g^j)\). Equivalently: \(P\mid D\) in the cyclic ring.

### Adjacent literature

| Result | Direction | Fit |
|---|---|---|
| Bi–Cheng–Rojas / Canetti et al. | Bound **roots of sparse** \(t\)-nomials | Dual: sparse \(\Rightarrow\) few roots; not “few sparse multiples of dense \(P\)” |
| Plaisted / recent CoNP-hardness | Sparse divisibility decision hard | Complexity, not counting upper bound |
| Tao–Meshulam uncertainty | Sparse \(\Rightarrow\) cannot vanish on large subgroups | Suggests structured vanishing; not a \(\mathrm{poly}(n)\) census |
| Augot–Charpin–Sendrier | Locator polynomials of **min-weight** BCH words (binary) | Algebraic form of supports; binary extension setting |

**Over \(\mathbb C\):** vanishing power sums / consecutive DFT zeros for \(\{-1,0,1\}\) sequences
reduce to Lam–Leung / Mann / Sivek-type classification (Item 6) — finitely many / structured
families, hence \(\mathrm{poly}(n)\) (actually \(O(1)\) types per weight in the window by
char-0 vacuity when \(d_0\nmid s\)).

**Over \(\mathbb F_p\):** reduction accidents; counting bound \(\mathrm{poly}(n)\): **[NOT FOUND]**.

**Verdict.** No Turán / Descartes / sparse-divisibility theorem yields
\(\#\{\text{ternary }D:P\mid D\}\le n^{O(1)}\) for \(\deg P=\gamma n\).

---

## Item 5 — Coppersmith / Howgrave-Graham / lattice methods

### What exists

- **Coppersmith / Howgrave-Graham:** lattice reduction to find **small roots** of modular
  polynomials / short vectors corresponding to low-weight relations.
- **Low-weight polynomial multiples via lattices** (e.g. ePrint 2007/423): algorithms to
  **find** sparse multiples of a fixed \(f\) over \(\mathbb F_2\); notes that over \(\mathbb F_p\)
  the short-vector \(\leftrightarrow\) sparse-multiple correspondence breaks and one seeks
  small \(\ell^2\) multiples instead.
- **Chen / Coppersmith–Seroussi:** search algorithms for minimum distance of cyclic /
  QR codes — computational, not asymptotic upper bounds on \(A_w\).
- **arXiv:2407.18398:** formulas for \(A_2,A_3\) of cyclic codes via diagonal equations —
  fixed tiny weights, not \(s=\Theta(n)\).

### What they do **not** do

Provide a theorem that the number of weight-\(O(w)\) vectors in a lattice / code with
\(w+1\) spectral constraints is \(\le\mathrm{poly}(n)\). Lattice-point counting in
dimension \(\Theta(n)\) with \(w=\gamma n\) constraints is consistent with
**exponential** or **sub-exponential** counts depending on volume; Coppersmith gives
**existence/search** radii, not polynomial enumerative bounds.

**Verdict.** **Does not give \(\mathrm{poly}(n)\).** Enumerative Coppersmith-type bound for
this count: **[NOT FOUND]**.

---

## Item 6 — Ternary / balanced constraint

### Char-0 (**FOUND**, structural)

**Cite.** Lam–Leung, *On vanishing sums of roots of unity*, J. Algebra **224** (2000)
(arXiv:math/9511209); Mann; Sivek refinements; programme `char0_general_mw.md`.

Vanishing of the first \(w+1\) DFT coefficients over \(\mathbb C\) forces
\(\mu_{d_0}\)-invariance for \(2\)-power \(n\). In the window \(w<s<d_0\), **no such
\(\delta\) exists** — char-0 count \(=0\).

### Mod \(p\)

The ternary+balanced constraint is essential (gas = \(1_A-1_B\)), but **no** published
additive-combinatorics theorem was found that upgrades this to
\[
\#\{\delta\in\{-1,0,1\}^n_{\mathrm{bal}}:\widehat\delta(g^j)=0,\;j\le w,\;\mathrm{wt}=2s\}
\le n^{O(1)}
\]
uniformly for \(w=\gamma n\) and all primes \(p\equiv1(n)\).

Related: bounds on \(\pm1\) combinations of roots of unity (Beck–Fiala, discrepancy,
flat polynomials) control **archimedean** size, not the number of modular solutions.

**Verdict.** Ternary reduces the problem relative to full \(\mathbb F_p\)-alphabet
(exponentially many codewords of weight \(O(w)\) may exist in \(\mathcal C_w\) as a linear
space), but a **proved** reduction to \(\mathrm{poly}(n)\) mod \(p\): **[NOT FOUND]**.

---

## Regime heuristic (not a citation)

From orthogonality (`gas_at_large_w.md`):
\[
\#\{\text{disjoint colliding }(A,B)\}\;=\;\frac{\#\{\text{disjoint pairs}\}}{p^w}+\text{error}.
\]
Main term at \(s=\Theta(n)\), \(p\sim n^{1/\alpha}\) with \(\alpha\approx1\):
\[
\frac{\binom ns^2}{p^w}\;=\;2^{\,2nH(s/n)-\gamma n\log_2 p+o(n)}\;\longrightarrow\;0
\]
**super-exponentially**. So the **expected** gas is far below \(1\) whenever the character-sum
error is not pathological. This supports “typically \(0\) / not exponential,” but the
**error term** is the same analytic wall as elsewhere — not controlled by BCH enumerator
literature.

---

## Programme implications

1. **Do not cite** Kasami / Krasikov–Litsyn / Ding et al. as giving \(\mathrm{poly}(n)\) gas
   bounds — wrong regime and alphabet.
2. The open input remains: bound the **modular** ternary near-minimum codeword count of
   this **split** BCH code (equivalently, control the character-sum error in the
   orthogonality formula).
3. Char-0 already kills the window; the entire question is reduction mod \(p\).
4. Closest external *shapes*: low-weight cyclic-code formulas for \(A_2,A_3\) (tiny weights);
   sparse-multiple lattices (algorithmic); Lam–Leung (char-0 only).

---

## Bibliography (anchors)

1. Kasami–Lin; Peterson; Berlekamp — classical binary BCH weights.
2. Assmus–Mattson — designs from few dual weights.
3. Krasikov–Litsyn, IEEE TIT 1995/1999; Ashikhmin–Barg–Litsyn — binomial spectra, small \(t\).
4. Ding–Du–Zhou / Ding / Ding–Fan–Zhou / Helleseth collaborations — \(q\)-ary BCH parameters
   for length \(q^m-1\) families.
5. Lam–Leung, J. Algebra 2000 — vanishing sums of roots of unity.
6. Bi–Cheng–Rojas; Canetti et al. — roots of sparse polynomials over \(\mathbb F_q\).
7. ePrint 2007/423 — lattice search for low-weight polynomial multiples.
8. arXiv:2407.18398 — \(A_2,A_3\) for cyclic codes.
9. Internal: `gas_at_large_w.md`, `char0_general_mw.md`.
