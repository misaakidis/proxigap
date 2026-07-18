# From MCA to the cluster count \(N_t\)

*A self-contained primer in the language of Arnon–Boneh–Fenzi, ePrint 2026/680.  
Audience: a reader who knows finite fields and Hamming distance, but not proximity gaps.  
Goal: make the following sentence precise and inevitable.*

> Turn mutual correlated agreement above the Johnson bound into a counting problem about sporadic codewords on a line (\(N_t\)), prove the reduction to line decoding (hence to MCA), then bound \(N_t\) on smooth domains with a subfield-aware annealed benchmark — without claiming that a list-size bound alone is enough.

Parent index: [CORPUS.md](CORPUS.md). Technical companions: [`../lines_above_johnson.md`](../lines_above_johnson.md), [`../bridging_lemma.md`](../bridging_lemma.md).  
**Next:** operative attack plan [Nt_attack.md](Nt_attack.md) (coset Track A + FRI Track B).

---

## 1. Reed–Solomon codes

Let \(\mathbb F\) be a finite field with \(q:=|\mathbb F|\) elements, and let \(\mathcal L\subseteq\mathbb F\) be a nonempty evaluation domain of size \(n:=|\mathcal L|\). For an integer \(k\) with \(1\le k\le n\), the **Reed–Solomon code**
\[
\mathcal C \;:=\; \mathrm{RS}[\mathbb F,\mathcal L,k]
\]
is the \(\mathbb F\)-linear subspace of \(\mathbb F^n\) consisting of all evaluations of polynomials of degree at most \(k-1\) on \(\mathcal L\). Equivalently, after fixing an ordering of \(\mathcal L\), a word \(f\in\mathbb F^n\) is a codeword if and only if it agrees with some \(P\in\mathbb F[X]_{\le k-1}\) at every point of \(\mathcal L\).

The **rate** is \(\rho:=k/n\). The code is MDS: its minimum relative distance is
\[
\delta_{\min}(\mathcal C) \;=\; 1-\rho+\tfrac1n.
\]
We write \(\Delta(f,g)\) for the relative Hamming distance between words \(f,g\in\mathbb F^n\), and \(\Delta(f,\mathcal C):=\min_{c\in\mathcal C}\Delta(f,c)\).

### 1.1 Smooth domains (680 Def. 2.12)

In STARKs and related systems one almost always takes \(\mathcal L\) to be **smooth**: \(\mathcal L\) is a coset of a multiplicative subgroup of \(\mathbb F^\times\) of order a power of two. Smoothness supplies an FFT and a compatible **folding** map used by FRI. It also introduces algebraic relations among roots of unity (vanishing sums) that are absent for a random evaluation set. Throughout, “smooth RS” means \(\mathrm{RS}[\mathbb F,\mathcal L,k]\) with \(\mathcal L\) smooth.

---

## 2. List decoding and the classical radii

**Definition (680 Def. 2.8).** For \(f\in\mathbb F^n\) and \(\delta\in[0,1]\), the **list** of \(\mathcal C\) around \(f\) at distance \(\delta\) is
\[
\Lambda(\mathcal C,\delta,f)
\;:=\;
\bigl\{\,c\in\mathcal C:\Delta(f,c)\le\delta\,\bigr\}.
\]
Write \(|\Lambda(\mathcal C,\delta)|:=\max_f|\Lambda(\mathcal C,\delta,f)|\).

Three radii organize the subject:

| Radius | Formula (constant-rate RS) | Meaning |
|---|---|---|
| Unique decoding | \(\delta_{\min}(\mathcal C)/2\) | At most one nearby codeword |
| **Johnson** | \(J(\delta_{\min}):=1-\sqrt{1-\delta_{\min}}\) (often written \(1-\sqrt\rho\) for large \(n\)) | Classical list decoding: \(|\Lambda|\) is a controlled function of \(\delta\) |
| Capacity / Singleton | \(\delta_{\min}(\mathcal C)\approx 1-\rho\) | Information-theoretic limit for nonzero rate |

Between Johnson and capacity, the behaviour of \(|\Lambda(\mathcal C,\delta)|\) for **smooth** RS is a grand challenge of 680. For **random** evaluation domains and for **folded** RS / subspace-design codes, list decoding (and, as we will see, MCA) can reach near capacity. Smooth plain RS is the remaining case of cryptographic interest.

---

## 3. Affine lines of words

Fix two words \(f_1,f_2\in\mathbb F^n\). The associated **affine line** in \(\mathbb F^n\) is the map
\[
\gamma\;\longmapsto\; f_1+\gamma\cdot f_2,\qquad\gamma\in\mathbb F.
\]
(If \(f_2=0\), or more generally \(f_2\in\mathbb F\cdot f_1\), the line is **scalar / degenerate**; otherwise it is **non-degenerate**.)

FRI analyses repeatedly ask: if many points on such a line are close to \(\mathcal C\), what can one conclude about \(f_1\) and \(f_2\)? The modern vocabulary for that question is *correlated agreement* and its strengthenings.

---

## 4. From proximity gaps to mutual correlated agreement

680 organizes several related notions. We need only two endpoints of the ladder.

### 4.1 \(S\)-closeness

A word \(u\) is **\((S,\delta)\)-close** to \(\mathcal C\) if there exists \(c\in\mathcal C\) with \(|S|\ge(1-\delta)n\) such that \(u\) and \(c\) agree on every coordinate in \(S\subseteq\mathcal L\) (identified with \([n]\)). Ordinary \(\delta\)-closeness is the existence of some such \(S\).

If \(u_0\) and \(u_1\) are both \((S,\delta)\)-close, then every linear combination \(u_0+\gamma u_1\) is \((S,\delta)\)-close as well: agreement on a fixed \(S\) is preserved by affine combinations. This is the easy direction.

### 4.2 Mutual correlated agreement (MCA)

**Mutual correlated agreement** is a quantitative converse for lines. Informally (680 Def. 4.3): for every line \(f_1+\gamma f_2\), whenever a point on the line is \((S,\delta)\)-close to \(\mathcal C\), the generators \(f_1,f_2\) themselves must be \((S,\delta)\)-close to \(\mathcal C\) — except for a small set of exceptional challenges \(\gamma\). The measure of that exceptional set is the **MCA error** \(\varepsilon_{\mathrm{mca}}(\mathcal C,\delta)\).

**Why SNARKs care.** In Basefold / WHIR-style analyses, the verifier checks a random linear combination by spot queries. MCA lets an extractor recover a common error support \(S\) for the generators and finish by **erasure** decoding rather than list decoding. Larger usable \(\delta\) means fewer spot checks and shorter proofs. The **grand MCA challenge** of 680 asks for the largest \(\delta^*\) such that \(\varepsilon_{\mathrm{mca}}(\mathcal C,\delta^*)\le\varepsilon^*\) (e.g. \(2^{-128}\)) for smooth constant-rate RS.

---

## 5. Line decoding: what coding theorists prove

**Definition (680 Def. 4.21; GG25 Def. 3.1).** The code \(\mathcal C\) is **\((\delta,\alpha,\beta)\)-line-decodable** if for every \(f_1,f_2\in\mathbb F^n\) and every assignment \(U:\mathbb F\to\mathcal C\), the following holds. Writing
\[
G\;:=\;\bigl\{\,\gamma\in\mathbb F:\Delta\bigl(f_1+\gamma f_2,\,U(\gamma)\bigr)\le\delta\,\bigr\},
\]
whenever \(|G|\ge\alpha\,q\), there exist \(u_1,u_2\in\mathcal C\) such that
\[
U(\gamma)\;=\;u_1+\gamma u_2
\]
for at least a \(\beta\)-fraction of all \(\gamma\in\mathbb F\).

In pictures: if many points of the line have a chosen nearby codeword \(U(\gamma)\), then many of those chosen codewords must themselves lie on an affine line **inside** \(\mathcal C\).

### 5.1 The relation theorem

**Theorem (680 Thm. 4.22 / GG25 Thm. 3.5).**  
If \(\mathcal C\) is \(\bigl(\delta,\,\alpha,\,(n+1)/q\bigr)\)-line-decodable, then
\[
\varepsilon_{\mathrm{mca}}(\mathcal C,\delta)\;\le\;\alpha.
\]
The proof is a short pigeonhole on \(n+1\) subsets of an \(n\)-set; it does **not** require \(\delta\) to be below the Johnson bound. (For degree-\(\ell\) **curves** used in batching, one replaces \(n+1\) by \(\ell n+1\).)

Thus, for the purposes of the MCA challenge, **it is enough to establish line decoding**. Below Johnson, classical results (BCIKS, BCHKS, Haböck, …) give line decoding / MCA. Above Johnson, for smooth RS, this is open — and is exactly the prize.

---

## 6. Why a list bound alone is not enough

A natural hope is:

> If \(|\Lambda(\mathcal C,\delta)|\) is small, then \(\varepsilon_{\mathrm{mca}}(\mathcal C,\delta)\) is small at the **same** \(\delta\).

This would collapse the two grand challenges of 680 into one. It is **false in general**, and not known for smooth RS at the same radius.

**Reason.** A list bound controls each point \(\gamma\) separately: only few codewords lie near \(f_1+\gamma f_2\). MCA (and line decoding) demand **coherence across \(\gamma\)**: those nearby codewords must align on a common affine family with a common agreement set \(S\). One can have tiny lists at every point while the nearby codewords jump around and produce MCA errors.

680 §5 records that implications from list decoding to CA/MCA, when they exist, typically lose radius (e.g. a “double Johnson” loss), and that there are codes that are list-decodable yet fail CA at the same \(\delta\). The **converse** direction — strong CA/MCA \(\Rightarrow\) list bounds — *is* established (Crites–Stewart; BCHKS): one cannot obtain capacity-MCA without capacity-scale lists. That kills optimistic capacity conjectures; it does not replace line decoding.

**Moral.** To reach MCA at a target \(\delta\), one must prove a coherence property at that \(\delta\). Line decoding is that property. A list bound is necessary input to the counting, not a substitute for it.

---

## 7. Anatomy of codewords close to a line

Fix a line \(f_1+\gamma f_2\) and write
\[
Z\;:=\;\{\,x\in\mathcal L:f_2(x)=0\,\}.
\]
For a codeword \(c\in\mathcal C\) and a challenge \(\gamma\), split the agreement set into coordinates in \(Z\) (**persistent** agreement with \(f_1\)) and coordinates outside \(Z\) (**sporadic** agreement with the moving word \(f_1+\gamma f_2\)).

### 7.1 Pointwise dichotomy

Outside \(Z\), the equation \(c(x)=f_1(x)+\gamma f_2(x)\) determines at most one \(\gamma\) for each \(x\) (unless \(f_2(x)=0\), which was excluded). Consequently, as \(\gamma\) varies, the agreement of a fixed \(c\) with the moving word is an **affine** function of \(\gamma\): either \(c\) tracks a whole collinear family, or it can be \(\delta\)-close for only a bounded number of challenges.

**Dichotomy (informal).** Every codeword that is ever \(\delta\)-close to the line falls into one of two classes:

1. **Collinear / family members** — of the form \(U(\gamma)=u_1+\gamma u_2\) for some fixed \(u_1,u_2\in\mathcal C\). These are exactly the witnesses demanded by Def. 4.21. On FRI lines they are tied to the symmetry locus \(Z\) (antipodal structure of the committed word on a smooth domain).
2. **Sporadic codewords** — each contributes to only few challenges. Their population is the obstruction to line decoding once families are accounted for.

### 7.2 The cluster count

**Definition.** For an integer \(t\) in a window slightly above the dimension \(k\) and at most about Johnson-scale agreement, define the **cluster count**
\[
N_t
\;:=\;
\#\Bigl\{\,
c\in\mathcal C
\;:\;
\exists\,\gamma\in\mathbb F
\text{ such that \(c\) agrees with \(f_1+\gamma f_2\)
on at least \(t\) coordinates of \(\mathcal L\setminus Z\)
\,\Bigr\}.
\]
Equivalently: \(N_t\) counts codewords whose **ratio word**
\[
R_c(x)\;:=\;\frac{c(x)-f_1(x)}{f_2(x)}\qquad(x\notin Z)
\]
has a level set of size at least \(t\); or, after a change of variables, the number of low-weight vectors in a coset of the \((k+1)\)-dimensional code \(\mathrm{RS}_k+\langle f_2\rangle\).

The **annealed** (average-case) benchmark is of order
\[
A(t)\;\asymp\;\binom{n}{t}\,q^{k+1-t}.
\]
Past the cutoff where \(A(t)\ll 1\), one expects \(N_t\) to be at most \(\mathrm{poly}(n)\) on typical lines. Scalar-degenerate lines genuinely have \(q\)-scaling counts; they are handled by a separate scaling argument and priced by \(|\Lambda|\), not by \(N_t\).

---

## 8. From \(N_t\) and lists to line decoding

**Bridging principle (680 language).**  
Suppose one has:

- an upper bound \(\overline N\) on \(N_t\) (sporadic population), and  
- a list bound \(\overline L\) at a slightly larger radius \(\delta+t/n\) (controlling the persistent class on \(Z\)),  

together with the ordinary list size \(L:=|\Lambda(\mathcal C,\delta)|\) for the scalar-line case. A direct counting argument then shows that any assignment \(U\) with too many \(\delta\)-close challenges must draw \(n+1\) of them from a single affine family inside \(\mathcal C\). That is precisely
\[
\bigl(\delta,\,\alpha,\,(n+1)/q\bigr)\text{-line decodability}
\]
for an explicit
\[
\alpha\;=\;O\bigl((\,\overline N+\overline L+L\,)/q\bigr).
\]
Invoking Thm. 4.22 yields
\[
\varepsilon_{\mathrm{mca}}(\mathcal C,\delta)
\;\le\;
O\bigl((\,\overline N+\overline L+L\,)/q\bigr).
\]
All steps after the bound on \(N_t\) are elementary (and, in the companion notes, machine-checked at small fields). In particular the implication holds **above the Johnson bound**.

**Domination.** The cluster count does not evade the list challenge: embedding a single word on a zero-free line shows \(N_t\ge|\Lambda(\mathcal C,1-t/n,f)|\). Thus \(N_t\) is at least as hard as list decoding at a reduced radius; its added value is the coherence MCA requires.

---

## 9. Smooth domains and the subfield-aware benchmark

Two facts specific to the STARK setting refine the open problem.

1. **Smoothness obstructs capacity.** On smooth \(\mathcal L\), proximity gaps / MCA fail within \(\Theta(1/\log n)\) of capacity (KKH; packaged in 680). The same root-of-unity symmetry that enables FFT/FRI creates structured, fold-invariant lists. Folded and random RS avoid or consume that free symmetry and can reach capacity; plain smooth RS cannot “for free.”

2. **Challenge fields are extensions.** Protocols often sample \(\gamma\) in an extension \(\mathbb F/\mathbb B\) while the committed word lives over a small base field. Structured base-field configurations can appear as large clusters for extension lines. An annealed benchmark that uses only the top-field cardinality \(q=|\mathbb F|\) can therefore be optimistically small. The correct comparison is **subfield-aware**: take the maximum of \(A_B(t)\) over intermediate fields \(B\) between the base and the challenge field.

---

## 10. The sentence, fully expanded

We can now read the target sentence with 680’s dictionary.

| Phrase | Meaning |
|---|---|
| “MCA above the Johnson bound” | Bound \(\varepsilon_{\mathrm{mca}}(\mathcal C,\delta)\) for smooth \(\mathrm{RS}[\mathbb F,\mathcal L,k]\) with \(\delta>J(\delta_{\min})\) |
| “counting problem about sporadic codewords on a line (\(N_t\))” | Control the non-collinear class in Def. 4.21 via the cluster count of §7 |
| “reduction to line decoding (hence to MCA)” | Bridging count \(\Rightarrow\) Def. 4.21 with \(\beta=(n+1)/q\) \(\Rightarrow\) Thm. 4.22 |
| “bound \(N_t\) on smooth domains” | The remaining open kernel for plain smooth RS |
| “subfield-aware annealed benchmark” | Compare \(N_t\) to \(\max_B A_B(t)\), not only top-field \(A(t)\) |
| “without claiming list size alone is enough” | §6: coherence is mandatory; lists are an input, not a substitute |

**One-line summary in 680 symbols.**  
Prove a bound on \(N_t\) (and use \(|\Lambda|\) at nearby radii); conclude \((\delta,\alpha,(n+1)/q)\)-line decodability; apply Thm. 4.22 to bound \(\varepsilon_{\mathrm{mca}}(\mathcal C,\delta)\) for smooth \(\mathcal C\) above Johnson.

---

## 11. What is “the problem”? Barrier vs conjecture

### 11.1 The problem (one paragraph)

Fix a non-degenerate line \(\gamma\mapsto f_1+\gamma f_2\) for smooth \(\mathcal C=\mathrm{RS}[\mathbb F,\mathcal L,k]\). Codewords that are ever \(\delta\)-close to the line are either **collinear** (the witnesses line decoding wants) or **sporadic** (close at only few challenges). The **problem** is to bound the sporadic population \(N_t\) in the prize band — between the Johnson radius and capacity minus \(\Omega(1/\log n)\) — against a **subfield-aware annealed** prediction. Via §8 and Thm. 4.22, that bound (plus nearby list bounds) yields MCA above Johnson. Without it, the reduction stops short of a prize theorem.

### 11.2 What is *not* a new barrier

Proxigap did **not** prove a new decoding-radius ceiling of the form “\(\delta^*\) cannot exceed \(X\).”

| Claim | Status | Whose |
|---|---|---|
| MCA / list fail within \(\Omega(1/\log n)\) of capacity on smooth \(\mathcal L\) | **Theorem** | KKH; 680 Thm. 4.17 |
| Numerical failure floor at one production point (e.g. KoalaBear) | **Audited computation** | companion notes §6 |
| Concentration of clusters below half-distance \(\delta<(1-\rho)/2\) | **Theorem** (classical mechanism recovered) | bridging B4; closes **no** above-Johnson case |
| MCA above Johnson \(\Leftarrow\) line decoding \(\Leftarrow\) \(N_t+|\Lambda|\) | **Theorem** (reduction) | bridging B3 + 680 Thm. 4.22 |

The last row is a **reduction barrier** for this route: until \(N_t\) is controlled, this path does not deliver \(\varepsilon_{\mathrm{mca}}\). It is not a new upper bound on \(\delta^*\).

### 11.3 The conjecture (open kernel)

Write \(A_B(t):=\binom{n-|Z|}{t}\,|B|^{k+1-t}\) for intermediate fields \(\mathcal L\subseteq B\subseteq\mathbb F\), and \(a_0:=\lceil(1-\delta)n\rceil\).

**Conjecture (subfield-aware cluster bound).**  
For smooth \(\mathcal L\), \(\delta\in\bigl(J(\delta_{\min}(\mathcal C)),\,\delta_{\min}(\mathcal C)-\Omega(1/\log n)\bigr)\), non-degenerate lines (\(f_2\notin\mathbb F\cdot f_1\)), and \(t\in(k,\,a_0-|Z|-1]\),
\[
N_t
\;\le\;
\mathrm{poly}(n)\cdot\max\bigl(1,\,\max_B A_B(t)\bigr).
\]

**Equivalent packaging (line-annealed).** In the same band, along a random challenge \(\gamma\) through a fixed word, the list stays near the \(\gamma\)-invariant structured part except with probability \(O(1)/q\) (modest additive slack \(T\)).

**Weaker packaging (two-fluid sufficiency).** Between Johnson and the capacity floor, the *generic* part of every list is negligible — not merely on average. The slogan “reserve \(=c/\log n\)” with \(c\approx 0.68\) is only a one-point calibration of that sufficiency conjecture, not a derived theorem.

**Correction.** A top-field-only bound \(N_t\lesssim A_{\mathbb F}(t)\) is **false** as a prize statement: base-field structured words produce lists that dominate as clusters on extension lines (domination + audited floors). The \(\max_B\) is mandatory.

### 11.4 What is proved, what is open

| Status | Content |
|---|---|
| Classical / 680 | Johnson MCA; capacity failure on smooth domains; Thm. 4.22 at every \(\delta\) |
| Structural (companion notes) | Dichotomy; bridging \(N_t+|\Lambda|\Rightarrow\) line decoding \(\Rightarrow\) MCA; scalar-line handling; domination |
| Empirical | Small-field censuses: non-degenerate \(N_t\) tracks annealed; subfield-aware elevation under planting |
| **Open / conjecture** | Quenched subfield-aware bound of §11.3 for adversarial smooth-domain lines in the prize window |

This primer does not solve the grand challenges. It isolates the single counting statement that, together with list bounds, would unlock MCA above Johnson for the codes STARKs actually use. A prize **submission** would be a peer-reviewed theorem establishing §11.3 (or another route to line decoding / \(\varepsilon_{\mathrm{mca}}\) above Johnson) — not this note alone.

**How to proceed:** [coset_Nt_geometry_primer.md](coset_Nt_geometry_primer.md) (coset/MDS geometry + Track B) → [Nt_attack.md](Nt_attack.md) — primary = constant-rate high-band / \(W>\tau\); Track B = FRI weakening if A stalls. Prize focus: [`../objects.md`](../objects.md) § Prize focus.
