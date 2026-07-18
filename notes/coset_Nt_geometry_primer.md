# Coset geometry of \(N_t\): primer + Track B

*2026-07-18. Background for the open cluster-count problem.  
Audience: comfortable with finite fields and Hamming distance; not assumed to know proximity gaps.  
Parents: [primer_approach_680.md](primer_approach_680.md), [`../bridging_lemma.md`](../bridging_lemma.md), [Nt_attack.md](Nt_attack.md).  
Canonical focus: [`../objects.md`](../objects.md) § Prize focus.*

---

## 0. The one-sentence goal

Prove that, on smooth Reed–Solomon codes in the prize band (above Johnson, short of capacity), the **sporadic cluster count** \(N_t\) on adversarial lines is at most \(\mathrm{poly}(n)\) times a subfield-aware annealed benchmark. Together with list bounds, that yields line decoding and hence MCA (680 Thm. 4.22).

This note explains *why* that count is the right object, how it becomes a **coset weight** problem for an MDS code \(D=\mathrm{RS}_k+\langle f_2\rangle\), what geometry we already used, what remains open, and why an FRI-only **Track B** is a legitimate weaker submission path.

---

## 1. Why MCA / why lines

### 1.1 Reed–Solomon, smooth domains

Fix a field \(\mathbb F\) with \(q=|\mathbb F|\) and an evaluation domain \(\mathcal L\subset\mathbb F\) of size \(n\). The code
\[
\mathcal C=\mathrm{RS}[\mathbb F,\mathcal L,k]
\]
is the evaluations of polynomials of degree \(<k\) on \(\mathcal L\). Rate \(\rho=k/n\); MDS distance \(\delta_{\min}\approx 1-\rho\).

**Smooth** means \(\mathcal L\) is a coset of a multiplicative subgroup of \(2\)-power order — the STARK/FRI setting (FFT + fold). Smoothness also creates algebraic structure (roots-of-unity relations) absent for random domains.

### 1.2 The STARK question

Protocols repeatedly look at an **affine line** of words
\[
\gamma\;\longmapsto\; f_1+\gamma f_2,\qquad\gamma\in\mathbb F.
\]
If many points on the line are close to \(\mathcal C\), must \(f_1\) and \(f_2\) themselves be close to \(\mathcal C\) **on a common agreement set**?

That quantitative converse is **mutual correlated agreement (MCA)**. The easy direction is free: if \(f_1,f_2\) both agree with codewords on a fixed set \(S\), every linear combination does too. The hard direction is the gap / correlated-agreement theorem.

### 1.3 Radii

| Radius | Role |
|---|---|
| Unique decoding \(\delta_{\min}/2\) | At most one nearby codeword |
| **Johnson** \(J\approx 1-\sqrt{\rho}\) | Classical list / MCA comfort zone (BCIKS, BCHKS) |
| Capacity \(\approx 1-\rho\) | Information-theoretic ceiling; **fails** for smooth RS within \(O(1/\log n)\) (KKH) |

**Prize band:** between Johnson and capacity minus \(\Omega(1/\log n)\). Classical MCA stops at Johnson. The open challenge is to go higher on **smooth** plain RS.

### 1.4 Reduction used here

\[
\text{bound }N_t\text{ (+ lists)}
\;\Rightarrow\;
\text{line decoding}
\;\Rightarrow\;
\text{MCA}
\quad\text{(bridging B1–B3 + 680 Thm. 4.22).}
\]
So the program isolates a counting problem. Until \(N_t\) is controlled, this route does not deliver \(\varepsilon_{\mathrm{mca}}\) above Johnson — a **reduction barrier**, not a new upper bound on the decoding radius.

---

## 2. Dichotomy: persistent vs sporadic

Fix a non-degenerate line (\(f_2\notin\mathbb F\cdot f_1\)). Write \(Z=\mathrm{zeros}(f_2)\). Off \(Z\), for each codeword \(c\) and each position \(x\),
\[
c(x)=f_1(x)+\gamma f_2(x)
\]
is **affine in \(\gamma\)**: zero, one, or (degenerately) all solutions.

Consequence: a codeword cannot be “medium-close for half the challenges” in an unstructured way. It falls into one of two classes:

- **Persistent / collinear.** Close for almost all \(\gamma\). Agreement is explained by a fixed set (including mass on \(Z\)). These are the witnesses line decoding wants.
- **Sporadic.** Close for only a few \(\gamma\), each with a large agreement set of size \(\ge t\).

The **sporadic cluster count** \(N_t\) is the number of codewords that ever achieve sporadic agreement \(\ge t\). Each such codeword uses up a few exceptional challenges. If \(N_t\) is huge, MCA error can blow up; if \(N_t\) is \(\mathrm{poly}(n)\) on the right scale, exceptions stay \(\mathrm{poly}(n)/q\).

*(There is a parallel **persistent-sector** problem: lists of \(\mathcal C\) restricted to adversarial agreement sets \(Z_v=\mathrm{Agr}(f_2,v)\). Fiber-aligned \(Z\) are settled bad; generic non-aligned \(Z_v\) are the other open half. This note focuses on the sporadic/\(N_t\) face.)*

---

## 3. Coset dictionary: \(N_t\) as low weight in one coset

### 3.1 The code \(D\)

Let
\[
D\;:=\;\mathcal C+\langle f_2\rangle
\;=\;
\{\,c+\alpha f_2:c\in\mathcal C,\,\alpha\in\mathbb F\,\}.
\]
Dimension is at most \(k+1\). Define the **excess agreement**
\[
e_2\;:=\;m_2-k,\qquad m_2=\max_{u\in\mathcal C}\mathrm{agr}(f_2,u).
\]
If \(e_2=0\) (generator not too close to \(\mathcal C\)), then \(D\) is MDS of type \([n,k+1,d]\) with \(d=n-k\) (bridging B15).

### 3.2 Weight \(\leftrightarrow\) agreement

After translating so the line is centered and restricting off \(Z\),
\[
\begin{aligned}
&\text{codeword agrees with the line on }\ge t\text{ points} \\
&\qquad\Longleftrightarrow\qquad
\text{a vector of Hamming weight }\le n-t\text{ lies in the coset }f_1+D.
\end{aligned}
\]
Hence
\[
N_t
\;=\;
\sum_{w\le n-t} B_w(f_1+D),
\]
where \(B_w\) is the number of weight-\(w\) vectors in that coset.

**Coset weight** \(W\): the minimum weight of any vector in \(f_1+D\) (weight of a leader). The zero coset has \(W=0\) (line meets the code). Nontrivial cosets have \(W\ge 1\).

### 3.3 Dictionary table

| Line language | Coset language |
|---|---|
| Sporadic agr \(\ge t\) | Weight \(\le n-t\) in \(f_1+D\) |
| \(N_t\) | \(\sum_{w\le n-t}B_w\) |
| \(e_2=0\) | \(D\) MDS, \(d=n-k\) |
| Max sporadic agr | \(n-W\) |
| Annealed edge \(t=k+2\) | Weights \(\le d-2\) |

---

## 4. MDS geometry (what we use)

Assume \(e_2=0\), so \(D\) is MDS \([n,k+1,d]\) with \(d=n-k\). Let
\[
\tau\;:=\;\bigl\lfloor\tfrac{d-1}{2}\bigr\rfloor
\]
(the unique-decoding radius of \(D\)).

### 4.1 Unique decoding

Any coset contains **at most one** vector of weight \(\le\tau\). So if \(W\le\tau\), the leader is unique.

### 4.2 Adding a codeword raises weight

Fix a leader \(e\) of weight \(W\le\tau\), support \(S=\mathrm{supp}(e)\). Any other coset vector is \(e+c\) for nonzero \(c\in D\). Because \(D\) has distance \(d\) and \(e\) is sparse, a short calculation with zeros shows
\[
\mathrm{wt}(e+c)\;\ge\;d-W,
\]
with equality only for minimum-weight \(c\) that match \(-e\) on \(S\).

So for \(W\le\tau\):

```
weights:  0 … W … τ … | … d−W … d−2 | d−1 … n
          ^ leader only
                        ^ MID empty
                                      ^ HIGH BAND
```

- Mid-band \(\{W+1,\ldots,d-W-1\}\) is empty.  
- The only possible contributors to \(N_{k+2}=\sum_{w\le d-2}B_w\) are the leader and the **high band** \(\{d-W,\ldots,d-2\}\).

This is bridging **B21** (special cases \(W=1,2\) were B16/B20).

### 4.3 Universal edges

- **\(W=1\):** Bonneau / MDS: full low-weight profile is parameter-only; \(N_{k+2}\le 1\) (B16).  
- **\(W\ge d-1\):** nothing of weight \(\le d-2\); \(N_{k+2}=0\) (B17).  
- **\(W=d-2\):** \(N_t=0\) for \(t\ge k+3\) (B19).

### 4.4 The \(W=2\) high-band bound (B22)

For \(W=2\), the high band is a single coefficient \(B_{d-2}\): number of weight-\(d\) codewords of \(D\) matching the two nonzero leader coordinates.

MDS projection: each \((k-1)\)-subset \(Z'\) of the complement determines a unique candidate codeword with prescribed values at the two support points; that candidate has at most one extra zero. Hence
\[
B_{d-2}\;\le\;\binom{n-2}{k-1},
\qquad
N_{k+2}\;\le\;1+\binom{n-2}{k-1}.
\]
- If \(k=O(1)\): this is \(\mathrm{poly}(n)\) — **closes** annealed-edge \(W=2\) for bounded dimension.  
- If \(k=\Theta(n)\) (prize constant rate): the binomial is exponential — **not** enough.

Empirically \(B_{d-2}\) is tiny (\(\le 3\) in toys); the constant-rate proof has not caught up.

---

## 5. Annealed vs quenched

### 5.1 Annealed benchmark

Averaging over random data, the expected number of agreement-\(\ge t\) (or weight-\(\le n-t\)) configurations is on the order of
\[
A_{\mathbb F}(t)\;=\;\binom{n-|Z|}{t}\,q^{k+1-t}.
\]
For large \(q\), \(A(k+2)=\binom{n}{k+2}/q\) becomes \(\ll 1\): the **annealed cutoff**. Past cutoff, a random coset should contribute \(0\) to \(N_{k+2}\).

### 5.2 Quenched (what the prize needs)

For a **worst-case** adversarial line / coset, prove
\[
N_t\;\le\;\mathrm{poly}(n)\cdot\max\bigl(1,\max_B A_B(t)\bigr),
\]
where \(B\) runs over intermediate fields between the base and the challenge field (subfield-aware form — mandatory: top-field-only annealed is false under base-field planting).

Averages do not imply quenched bounds; smooth-domain structure can concentrate mass.

---

## 6. The open problem (precise)

At the annealed edge \(t=k+2\) (weights \(\le d-2\)), after B21–B22, the remaining work at **constant rate** \(\rho=\Theta(1)\) is:

1. **High band for \(2\le W\le\tau\).**  
   Bound \(\sum_{w=d-W}^{d-2}B_w\) by \(\mathrm{poly}(n)\), not by \(\binom{n}{k}\).  
   Model case: \(W=2\) needs \(B_{d-2}=\mathrm{poly}(n)\) with \(k=\Theta(n)\).

2. **Heavy cosets \(W>\tau\).**  
   Leaders need not be unique; mid-band may be live; bound \(\sum_{w\le d-2}B_w\) directly.

Same object: **quenched low-weight mass in one adversarial MDS coset of \(D\)**, past where the annealed average is \(\ll 1\).

That is the sporadic half of the kernel. The persistent half (lists on non-aligned leader \(Z_v\)) is the other named open count.

---

## 7. Track B — FRI fold lines (legitimate weaker path)

### 7.1 What Track A vs Track B ask

| | Track A (prize-shaped) | Track B (FRI-weakened) |
|---|---|---|
| Lines | All non-degenerate \(f_1+\gamma f_2\) on smooth \(\mathcal L\) | Only **fold lines** \(f_1=r_e\), \(f_2=r_o\) from a committed word \(r\) |
| Payoff | Full MCA via B3 + 680 Thm. 4.22 | Line-annealed / round-by-round FRI soundness |
| Hardness | Worst-case cosets of arbitrary \(D\) | Structured generators; descent available |

Track B does **not** claim the full MCA prize statement. It claims: for the lines FRI actually samples in a fold step, \(N_t\) (or a line-annealed error \(\varepsilon_{\mathrm{ll}}\)) stays controlled. That is enough for many **protocol soundness** writeups, and is explicitly weaker — say so in any draft.

### 7.2 Why fold lines are special

FRI folds by even/odd (or \(a_i\)-way) splitting on a smooth domain. One step takes a word \(r\) on \(\mathcal L\) and a challenge \(\gamma\), forming a combination of the even/odd parts \(r_e,r_o\) on the squared domain. In line language:
\[
f_1=r_e,\qquad f_2=r_o.
\]
The dichotomy lemma factors the fold \(S\)-condition into pointwise line conditions; **persistent** mass on FRI lines sits on the antipodal-symmetry locus of \(r\).

So Track B only needs \(N_t\) for this structured family of generators — not for arbitrary \(f_2\).

### 7.3 Descent dial (\(e_2\))

On a fold line, \(e_2\) of \(f_2=r_o\) measures how close the odd part is to the **child** RS code one domain down:

- \(r_o\) **far** from the child code \(\Rightarrow e_2\) small \(\Rightarrow\) closer to the \(e_2=0\) MDS regime where Track A lemmas apply (including B22 for small child dimension).  
- \(r_o\) **close** \(\Rightarrow\) charge structured list mass to the child rung certificate (descent), not to sporadic \(N_t\).

Empirics (`fri_escape_probe.py`): generic far words have annealed \(e_2\); near-codeword odd parts are reachable but largely handled by scalar/degenerate carve-outs (B2) or descent.

### 7.4 Target lemmas (Track B)

- **B1 (fold-line gas).** [OPEN] On FRI lines with small \(e_2\), \(N_t\le\mathrm{poly}(n)\cdot\max_B A_B(t)\) in the prize band (or line-annealed \(\varepsilon_{\mathrm{ll}}=O(1)/q\)).  
- **B2 (descent step).** [OPEN] Far odd part ⇒ B1 hypothesis; close odd part ⇒ charge child list.  
- **B3 (planting quietness).** [EMPIRICAL] A plant at one \(\gamma^*\) does not elevate \(N_t\) elsewhere on fold lines.

### 7.5 When to choose Track B

- Track A constant-rate high band stalls, **or**  
- the intended submission is FRI / round soundness rather than abstract MCA on all lines.

B22 already gives annealed-edge \(W=2\) control whenever the relevant dimension is \(O(1)\) — directly usable on small child codes in a fold tower.

---

## 8. Map of documents

| Need | Where |
|---|---|
| MCA → \(N_t\) in 680 language | [primer_approach_680.md](primer_approach_680.md) |
| Operative attack plan | [Nt_attack.md](Nt_attack.md) |
| Lemmas B1–B22, persistent sector | [`../bridging_lemma.md`](../bridging_lemma.md) |
| Prize focus / demotions | [`../objects.md`](../objects.md) |
| Dichotomy / FRI factorization | [`../dichotomy_lemma.md`](../dichotomy_lemma.md) |
| Lit on coset weights | [cluster_count_Nt.md](cluster_count_Nt.md) |
| Verifiers | `../experiments/verify_B21.py`, `verify_B22.py`, `midW_coset_census.py` |

---

## 9. Status snapshot (2026-07-18)

| Item | Status |
|---|---|
| Reduction \(N_t+\lvert\Lambda\rvert\Rightarrow\) MCA | **Theorem** (bridging + 680) |
| Spectrum collapse \(W\le\tau\) | **Theorem** (B21) |
| \(W=2\) high band \(\le\binom{n-2}{k-1}\) | **Theorem** (B22); poly iff \(k=O(1)\) |
| Constant-rate high band / \(W>\tau\) | **OPEN** (Track A kernel) |
| Persistent lists on non-aligned \(Z_v\) | **OPEN** (empirics benign) |
| Track B fold-line gas | **OPEN** (weaker, FRI-native) |
