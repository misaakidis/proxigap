# The fold of \(\omega^m\)

**2026-10-16.** Independent of the shared framework. One recursion, on the vertex sequence of a cyclic \(2\)-power subgroup of \(\mathbb{F}_p^\times\). It evaluates the linear field statistic exactly, and it stops at the first nonlinear coefficient.

Let \(p\) be an odd prime, \(\zeta = \exp(2\pi i/p)\), and let \(H \subset \mathbb{F}_p^\times\) be the cyclic subgroup of order \(2^k\), which exists precisely when \(p \equiv 1 \pmod{2^k}\). Write \(\omega\) for a generator, so the vertices are \(\omega^m\) for \(m = 0, \ldots, 2^k-1\).

## 1. The sequence is pure imbalance `[P]`

The order of \(\omega\) is \(2^k\), so

\[
\omega^{m+2^{k-1}} = -\omega^m.
\]

The fold of the sequence about that antipode is \(\omega^m + \omega^{m+2^{k-1}} = 0\). The imbalance is \(\omega^m - \omega^{m+2^{k-1}} = 2\omega^m\). The same holds one level down: \((\omega^2)^m\) is a pure twist on the subgroup of squares. Every coarser vertex sequence on this tower is imbalance, with fold zero.

A character sum against the vertices therefore sees only the imbalance of the weight. For a function \(W\) on \(\mathbb{Z}/2^k\mathbb{Z}\),

\[
\sum_{m=0}^{2^k-1} W(m)\,\omega^m = \sum_{m=0}^{2^{k-1}-1} \bigl(W(m)-W(m+2^{k-1})\bigr)\,\omega^m.
\]

The right-hand side is the same kind of sum, of half the length, on the generator \(\omega\). Unrolling it is the butterfly: after \(k\) steps the sum is an integer linear combination of \(1\), with coefficients read off the imbalance of \(W\) at every scale.

## 2. Subset sums multiply across the two cosets `[P]`

Let \(H_0 = H^2\), the unique subgroup of index \(2\), and let \(N_H(a)\) be the number of subsets of \(H\) with sum \(a\) in \(\mathbb{F}_p\). Every subset of \(H\) splits uniquely as \(S_0 \cup \omega S_1\) with \(S_0, S_1 \subset H_0\), and the sum is \(\sum S_0 + \omega \sum S_1\). Therefore

\[
N_H(a) = \sum_{b \in \mathbb{F}_p} N_{H_0}(b)\, N_{H_0}\bigl(\omega^{-1}(a-b)\bigr).
\]

In generating functions, \(G_H(X) = \prod_{y \in H}(1+X^y)\) factors as

\[
G_H(X) = G_{H_0}(X)\, G_{H_0}(X^\omega).
\]

The same factorization holds with a tracking variable \(T\) for the cardinality,

\[
\prod_{y \in H}(1 + T X^y) = \prod_{z \in H_0}(1 + T X^z) \cdot \prod_{z \in H_0}(1 + T X^{\omega z}).
\]

Every elementary symmetric function of the vertices is a coefficient of this product, so every layer folds by the same convolution. There is no separate law for weight \(1\) and weight \(t\): both are coefficients of one factored product. The coefficient of \(T^t\) at level \(k\) is the convolution of the two level-\((k-1)\) distributions.

Writing \(N_H(a) = 2^{|H|}/p + e_H(a)\), the cross terms drop because \(e_H\) sums to zero, and the error itself folds by autocorrelation:

\[
e_H = e_{H_0} \star\, (e_{H_0} \circ \omega^{-1}).
\]

The discrepancy at one level is the \(\omega\)-twisted autocorrelation of the discrepancy one level down. The base of the tower is \(H = \{1\}\), whose subset sums are \(\{0, 1\}\), each with multiplicity one.

## 3. Doubling evaluates the linear coefficient `[P]`

The linear statistic is the case \(T = 1\): the Fourier multiplier

\[
F_H(\lambda) = \prod_{y \in H}(1 + \zeta^{\lambda y}), \qquad \lambda \in \mathbb{F}_p.
\]

The double-angle factorization \(1+\zeta^a = (1-\zeta^{2a})/(1-\zeta^a)\), valid because \(p\) is odd and \(\zeta^a \neq -1\), gives

\[
F_H(\lambda) = \prod_{y \in H} \frac{1-\zeta^{2\lambda y}}{1-\zeta^{\lambda y}}.
\]

As \(y\) runs through \(H\), the field element \(2y\) runs through the coset \(2H\). The numerator is the product of \(1-\zeta^{\lambda u}\) over \(u \in 2H\), and the denominator is the same product over \(H\). These two products are equal for every \(\lambda\) if and only if \(2H = H\), if and only if the field element \(2\) lies in \(H\), if and only if the multiplicative order of \(2\) modulo \(p\) divides \(|H|\).

**Whenever \(\mathrm{ord}_p(2)\) divides \(|H|\),**

\[
F_H(\lambda) = 1 \qquad \text{for every } \lambda \neq 0.
\]

On a prime for which the order of \(2\) has an odd factor, \(2\) lies in no subgroup of \(2\)-power order, and every level of the tower leaves the coefficient as the ratio of the \((1-\zeta)\)-product over \(H\) to the same product over the distinct coset \(2H\). Folding does not remove that ratio: the butterfly of §2 splits it into two ratios of half the length, of the same shape.

The identity uses \(T^2 = T = 1\). For a general \(T\) the same algebra is the factorization \((1-T^2 z^2) = (1-Tz)(1+Tz)\), which returns the product to itself. The doubling evaluates the linear coefficient and no other.

## 4. The distribution is two consecutive integers `[P]`

Under the hypothesis of §3 the Fourier inversion is elementary. \(\sum_{\lambda \neq 0} \zeta^{-\lambda a}\) equals \(p-1\) at \(a = 0\) and equals \(-1\) otherwise, so

\begin{align*}
N_H(0) &= \frac{2^{|H|} + p - 1}{p}, \\
N_H(a) &= \frac{2^{|H|} - 1}{p} \quad (a \neq 0).
\end{align*}

Both are integers precisely because \(2^{|H|} \equiv 1 \pmod p\), which is the same condition \(\mathrm{ord}_p(2) \mid |H|\). The subset sums of \(H\) take two values, differing by \(1\). The mean is \(2^{|H|}/p\), and the error is \((p-1)/p\) at \(0\) and \(-1/p\) elsewhere.

Enumerated directly at \(p = 17\), where the order of \(2\) is \(8\): the subsets of \(\mathbb{F}_{17}^\times\) give \(N(0) = 3856\) and \(N(a) = 3855\), and the subgroup \(\langle 2 \rangle\) of order \(8\) gives \(N(0) = 16\) and \(N(a) = 15\).

This is the linear case of the field half, settled by an identity, on every prime for which \(2\) is a power of \(\omega\). A prime with \(p \equiv 1 \pmod{2^{20}}\) need not have that property. For those that do not, §3 leaves \(F_H(\lambda)\) as a ratio of two products of length \(2^{20}\).

## 5. The subgroup of squares is the same identity `[P]`

Let \(H = (\mathbb{F}_p^\times)^2\), the subgroup of index \(2\), and \(\alpha = \prod_{h \in H}(1+\zeta^h)\). The product over all of \(\mathbb{F}_p^\times\) is \(1\), because \(y \mapsto 2y\) merely reorders it:

\[
\prod_{u=1}^{p-1}(1+\zeta^u) = \prod_{u=1}^{p-1}\frac{1-\zeta^{2u}}{1-\zeta^u} = 1.
\]

The complementary coset therefore contributes \(\alpha^{-1}\).

The field element \(2\) lies in \(H\) if and only if \(\bigl(\frac{2}{p}\bigr) = 1\), if and only if \(p \equiv \pm 1 \pmod 8\). Section 3 then gives \(\alpha = 1\).

For the remaining classes, compare \(\alpha\) with the Legendre-weighted product \(\gamma = \prod_{u=1}^{p-1}(1-\zeta^u)^{(u/p)}\). The factorization \(1+\zeta^u = (1-\zeta^{2u})/(1-\zeta^u)\) and the substitution \(v = 2u\), using \(\bigl(\frac{2}{p}\bigr) = -1\), give \(\alpha^2 = \gamma^{-2}\).

For \(p \equiv 3 \pmod 4\) and \(p > 3\), one has \(\gamma = -1\). Indeed \(1-\zeta^u = e^{i\pi u/p}\,(-2i)\,\sin(\pi u/p)\) with the principal square root, the factor \((-2i)^{\sum (u/p)}\) equals \(1\), and the sines cancel in pairs because \(\bigl(\frac{-1}{p}\bigr) = -1\). The phase that remains is \(e^{i\pi S/p}\) with \(S = \sum_{u=1}^{p-1} u\bigl(\frac{u}{p}\bigr)\). For a primitive root \(g\), and \(p > 3\) so that \(g \neq -1\),

\[
S \equiv \sum_{j=0}^{p-2}(-g)^j = \frac{1-(-g)^{p-1}}{1+g} = 0 \pmod p.
\]

The same sum is odd: pairing \(x\) with \(p-x\) leaves \((p-1)/2\) terms of the form \((2x-p)\bigl(\frac{x}{p}\bigr)\), each odd, and \((p-1)/2\) is odd. So \(S/p\) is an odd integer and the phase is \(-1\).

Thus for \(p \equiv 3 \pmod 8\), \(p > 3\), one has \(\alpha = \pm 1\). Reducing modulo the prime \(\mathfrak{p} = (1-\zeta)\), every root of unity is \(1\) and \(\alpha \equiv 2^{(p-1)/2} \equiv \bigl(\frac{2}{p}\bigr) = -1 \pmod{\mathfrak{p}}\), so \(\alpha = -1\).

The table is therefore:

| \(p \bmod 8\) | \(\alpha\) |
|---|---|
| \(1\) or \(7\) | \(1\) |
| \(3\), and \(p>3\) | \(-1\) |
| \(5\) | the ratio of the two \((1-\zeta)\)-products; real, and not forced to \(\pm 1\) |

At \(p = 3\) the primitive root is \(-1\), the geometric sum is not defined, and \(\alpha = e^{i\pi/3}\). Exact arithmetic in \(\mathbb{Z}[x]/(\Phi_p)\) confirms the table: \(\alpha = 1\) at \(p = 7, 23, 31\) and \(\alpha = -1\) at \(p = 11, 19, 43\).

## 6. Where the fold stops

At the answer point the domain is the subgroup of order \(2^{20}\). Its subset-sum distribution is the pair of consecutive integers of §4 if and only if \(\mathrm{ord}_p(2)\) divides \(2^{20}\). Those are the primes, congruent to \(1\) modulo \(2^{20}\), that divide \(2^{2^{20}}-1\). On every other prime the linear coefficient remains the ratio of §3, a quotient of two products of length \(2^{20}\), one over the subgroup and one over the coset \(2H\).

A window of positive length in the cardinality \(T\) is a higher coefficient of the product in §2. Doubling does not evaluate it. The butterfly still writes that coefficient as one convolution of two half-size distributions, twisted by \(\omega\), and the error as one autocorrelation. That convolution is the linear field half pushed down one level.

## 7. The amplitude is a cyclotomic unit `[P]`

Each factor of the linear product is already a ratio of cyclotomic terms,

\[
1+\zeta^{a}=\frac{1-\zeta^{2a}}{1-\zeta^{a}}=\frac{\zeta^{2a}-1}{\zeta^{a}-1}\cdot\zeta^{-a},
\]

and \((\zeta^{c}-1)/(\zeta-1)\) is a unit of \(\mathbb{Z}[\zeta_p]\) whenever \(p\nmid c\). A product of such ratios is a cyclotomic unit. The distribution relation for these units, \(\prod_{pb=a}(e^{2\pi ib}-1)=e^{2\pi ia}-1\), is the same telescope as §3, written for an arbitrary integer multiplier in place of \(2\). It evaluates the product when the set of exponents is a complete fibre of \(b\mapsto mb\). On a \(2\)-power subgroup that fibre stays inside the subgroup precisely when the multiplier lies in the subgroup.

Gauss's multiplication formula evaluates a different product, \(\prod_{j=0}^{k-1}\sin\pi(x+j/k)=2^{1-k}\sin(k\pi x)\), whose arguments are an arithmetic progression. One step of it is the duplication formula, which is the magnitude of the coboundary. The angles \(\lambda\omega^{m}/p\) are a geometric progression in \(\mathbb{F}_p\). The Hasse–Davenport lifting relation is the finite-field form of the same multiplication formula, for Gauss sums rather than for this product; a Gauss sum is the Fourier transform of the indicator of \(H\), of size \(\sqrt{p}\), and \(\sqrt{p}\) exceeds \(|H|\) throughout the range below.

## 8. The subset-sum walk needs an additive deficit `[P]`

Order the subset-sum distribution of §2 as the law of a walk on \(\mathbb{F}_p\) that includes each point of \(H\) with probability \(1/2\), independently. Its Fourier multiplier at frequency \(\lambda\) is \(F_H(\lambda)=\prod_{h\in H}(1+\zeta^{\lambda h})\). Write \(\delta(h)\) for the distance from \(\lambda h/p\) to the nearest integer, and

\[
S(\lambda)=\sum_{h\in H}\cos(2\pi\lambda h/p),\qquad D(\lambda)=|H|-S(\lambda).
\]

Two comparisons give the multiplier in terms of the deficit. First, \(\lvert\cos(\pi\delta)\rvert\le\exp(-(\pi^{2}/2)\delta^{2})\) on \([0,1/2]\), because \(-\log\cos x\ge x^{2}/2\) for \(\lvert x\rvert\le\pi/2\). Second, \(\delta^{2}\ge(1-\cos(2\pi\delta))/(2\pi^{2})\), because \(\lvert\sin x\rvert\le\lvert x\rvert\). Therefore

\[
\lvert F_H(\lambda)\rvert\le 2^{|H|}\exp(-D(\lambda)/4).
\]

The error of \(N_H\) below the mean \(2^{|H|}/p\) is at most \(\max_{\lambda\neq 0}\lvert F_H(\lambda)\rvert\). It does not exceed the mean once \(D(\lambda)\ge 4\ln p\) for every \(\lambda\neq 0\). At a prime of size \(2^{256}\) the right-hand side is about \(710\), against a sum of length \(2^{20}\).

The same deficit adds across the fold. The cosine sum splits as the generating function does,

\[
S_H(\lambda)=S_{H_0}(\lambda)+S_{H_0}(\lambda\omega),
\]

and \(|H|=2|H_0|\), so \(D_H(\lambda)=D_{H_0}(\lambda)+D_{H_0}(\lambda\omega)\). Unrolled,

\[
D_H(\lambda)=\sum_{y\in H}\bigl(1-\cos(2\pi\lambda y/p)\bigr).
\]

A spike is a frequency where this sum is smaller than \(4\ln p\). It is a coset of \(H\) pressed against \(0\) on the circle. The second moment \(\sum_{\lambda}S(\lambda)^{2}=p|H|\) puts the typical size of \(S\) at \(\sqrt{|H|}\). Completing the sum to a Gauss sum replaces that typical size by \(\sqrt{p}\), which is a worse upper bound than the trivial \(|S|\le|H|\) whenever \(|H|<\sqrt{p}\).

## 9. The deficit clears the threshold in the scanned range `[T]`

The inequality of §8 was checked by computing \(\log\lvert F\rvert\) and \(D\) at every frequency. The slack \(\log\lvert F\rvert-(|H|\log 2-D/4)\) is negative: \(-17.6\) at \((p,|H|)=(193,64)\) and \((449,64)\), \(-53.2\) at \((641,128)\), \(-11.1\) at \((97,32)\).

The minimal deficit, over every frequency and over every prime \(p\equiv 1\pmod{2^{k}}\) in the stated range, stays above \(4\ln p\) once \(|H|\ge 64\). The worst surplus in each range:

| order \(|H|\) | primes | worst prime | minimal \(D\) | \(4\ln p\) | surplus |
|---|---|---|---|---|---|
| \(64\) | \(p<5000\), twenty-one primes | \(4993\) | \(44.70\) | \(34.1\) | \(10.6\) |
| \(128\) | \(p<8000\), fourteen primes | \(7937\) | \(91.27\) | \(35.9\) | \(55.4\) |
| \(256\) | \(p<12000\), eight primes | \(7937\) | \(216.00\) | \(35.9\) | \(180.1\) |

Below that order the threshold is not always met, and the absolute-value bound does not see flatness: at \(p=41\), \(|H|=8\), the minimal deficit is \(4.94\) against \(4\ln 41=14.9\). The harness is `experiments/o026sz_subgroup_deficit.py`.

## 10. What a spike would be

Suppose \(D(\lambda)<4\ln p\). Then \(\sum\delta(h)^{2}\) is \(O(\ln p)\), so all but \(O(\ln p/\varepsilon^{2})\) elements of the coset \(\lambda H\) lie in the arc of fractional half-width \(\varepsilon\). For \(\varepsilon=1/20\) and \(|H|=2^{20}\), a deficit below \(710\) puts all but a few tens of thousands of the points inside \([-p/20,p/20]\).

A subset \(A\) of a finite group with \(\lvert A\rvert>\lvert H\rvert/2\) satisfies \(AA^{-1}=H\). A spike of that strength would make every element of \(H\) a ratio of two elements of the arc. The set of modular ratios of an interval of half-width \(M\) has cardinality at most \((2M+1)^{2}\), so this counting forbids a spike only when the arc is shorter than \(\sqrt{|H|}\). At \(|H|=2^{20}\) that is an arc of length \(2^{10}\), fractional width \(2^{-246}\) at a prime of size \(2^{256}\). The deficit hypothesis forces an arc of fractional width about \(10^{-2}\). The two widths do not meet, and the counting does not yet forbid the spike.

The seed does not double on its own. The order-\(4\) element lies in the index-\(2\) subgroup, so it contributes to only one of the two cosets in the recurrence of §8; the other coset can be small. A lower bound of \(1\) on the deficit at order \(2^{10}\), doubled ten times by the recurrence, would clear \(710\) at order \(2^{20}\). No such seed is proved. In the scanned range the deficit is already \(|H|-O(\sqrt{|H|})\), which is stronger than \(4\ln p\) and is the square-root size the second moment suggests.

The linear statistic is therefore reduced to one separation: a coset of a subgroup of order \(2^{20}\) is not within additive deficit \(710\) of \(0\). A window of positive degree is the same separation for the joint law of several symmetric functions, whose off-diagonal spike would be a positive-dimensional family of configurations with one window value.

## 11. Two circles `[P]`

The same centroid is taken on two circles.

On the regular \(2^{k}\)-gon the vertices are \(e^{2\pi i m/2^{k}}\). They live in the plane. A subset has centroid at the origin when \(\sum_{m\in E} e^{2\pi i m/2^{k}}=0\). Rotation by a half turn sends each vertex to its antipode and multiplies the vector by \(-1\), so the contribution of a pair \(\{m, m+2^{k-1}\}\) is \((\varepsilon_{m}-\varepsilon_{m+2^{k-1}})\) times one vertex. The half-range of vertices that remains is a basis of the cyclotomic field over \(\mathbb{Q}\): the only way for the sum to vanish is if every pair is taken equally. The centroid vanishes if and only if the set is a union of antipodal pairs. Higher moments are the same statement on the polygon wound \(m\) times, the regular \((2^{k}/\gcd(m,2^{k}))\)-gon. That is the exact half, read as Euclidean geometry.

On the regular \(p\)-gon the vertices are \(e^{2\pi i a/p}\). The classical chord product, from the factorization of \(X^{p}-1\) at \(X=1\), says that the product of the chords from one vertex to the others is \(p\):

\[
\prod_{a=1}^{p-1} 2\bigl\lvert\sin(\pi a/p)\bigr\rvert = p.
\]

A subgroup cuts this product into cosets. Write \(q(x)=2\bigl(1-\cos(2\pi x/p)\bigr)\), the squared length of the chord from \(1\) to \(e^{2\pi i x/p}\). The double-angle formula is the identity

\[
q(2x)=q(x)\bigl(4-q(x)\bigr).
\]

It is the logistic map at parameter \(4\), conjugate to doubling angles on the circle. While \(0\le q\le 1\), one has \(q(4-q)\ge 3q\): a chord in the cap where \(1-\cos(2\pi x/p)\le 1/2\), that is \(\mathrm{dist}(x/p,\mathbb{Z})\le 1/6\), at least triples in squared length when the vertex is doubled.

Let \(C, 2C, 2^{2}C, \ldots\) be the orbit of a coset under doubling, of period \(L\), the order of \(2\) in \(\mathbb{F}_{p}^{\times}/H\). Suppose every point of every coset in the orbit lay in that cap. The sum \(Q=\sum q\) would satisfy \(Q(2C)\ge 3Q(C)\), hence \(Q\ge 3^{L}Q\) after one period. The only solution is \(Q=0\). No vertex of the regular \(p\)-gon lies at \(1\), so \(Q>0\). **Some coset in every doubling orbit meets the complement of the cap.** Equivalently, some vertex lies at angular distance greater than \(1/6\) from the positive real axis. Its own sagitta contributes more than \(1/2\) to the deficit of that one coset.

If \(2\in H\) the orbit has period \(1\), so the subgroup itself meets the complement of the cap. The chord products give more. Doubling permutes the vertices, the factors \(\lvert e^{2i\alpha}-1\rvert/\lvert e^{i\alpha}-1\rvert=\lvert e^{i\alpha}+1\rvert\) telescope, and

\[
\prod_{h\in H}\lvert e^{2\pi i h/p}+1\rvert = 1.
\]

The geometric mean of the distances from the vertices to the antipodal point \(-1\) is \(1\). Each distance is at most \(2\), so the vertices cannot cluster at \(1\). This is the case §3 already evaluates, read as a product of chords.

## 12. Where the sagitta stops

The cap argument bounds the largest deficit in a doubling orbit. The walk needs the smallest. A cluster pressed against \(1\) doubles to a wider cluster, and the preimage of a cluster at \(1\) is a cluster at \(-1\), where \(q\) is near \(4\) and the logistic map sends it back to \(0\). The sagitta of the preimage is large; the sagitta of the cluster is small. The identity relates them and does not force the small one upward, once the period is longer than \(1\).

One far vertex does not by itself make the deficit \(710\). It would, if the rest of the subgroup were a tight cluster about \(1\): multiplying the far vertex by the cluster drags a whole coset out of the cap, and the sum of sagittas would be of order \(\lvert H\rvert\). The configuration the geometry has to exclude is the intermediate one, in which every vertex is only moderately close to \(1\), close enough that the dragged copies have not yet paid \(710\), and far enough that products of chord-lengths wrap around the circle.

The threshold says how close that is. If every vertex of a coset satisfied \(\mathrm{dist}(x/p,\mathbb{Z})\le\varepsilon\), then \(D\le \lvert H\rvert\cdot 2\pi^{2}\varepsilon^{2}\). For \(\lvert H\rvert=2^{20}\) this lies under \(710\) only when \(\varepsilon\lesssim 6\cdot 10^{-3}\), an arc of half-width about \(p/170\). On that arc the sagitta of the circle is about \(10^{-4}\) of the radius, so the arc is indistinguishable from a straight segment. Two points of the segment have product greater than \(p\), and so wrap around the circle, precisely when \(p\) exceeds about \(3\cdot 10^{4}\). Below that size the product does not wrap: the modular inverse of the smallest integer greater than \(1\) in the segment falls outside the segment, and a \(2\)-power subgroup cannot fit inside it. Above that size the product wraps, the segment is no longer a Euclidean object closed under the group law, and the chord computation stops.

The prize is not proved.

## 13. The recurrence, and what the smooth domain adds `[P]`

The general fact belongs to any field and any finite set. Let \(E\subset F^{\times}\) with \(\lvert E\rvert=T\), and assume the characteristic does not divide \(T\). The power sums \(u_j=\sum_{x\in E}x^j\) obey the linear recurrence whose characteristic polynomial is \(M(t)=\prod_{x\in E}(t-x)\). The constant term is, up to sign, the product of the elements, so the recurrence determines every term from any \(T\) consecutive terms, in either direction. A run of \(T\) zeros would make the sequence identically zero, including \(u_0=T\). **No such set has \(T\) consecutive vanishing power sums.**

The same count is the BCH bound, read on the cyclic group: \(T-1\) consecutive zero frequencies force the weight to be at least \(T\). Cosets show that \(T-1\) is sharp. If \(u_1=\cdots=u_{T-1}=0\), Newton’s identities put every intermediate elementary symmetric coefficient to zero, so \(M(t)=t^T-c\). The roots are a coset of the group of \(T\)-th roots of unity. In the other direction a coset of \(\mu_T\) has \(u_j=0\) for every \(j\) not divisible by \(T\), a run of length \(T-1\), and a nonzero spike at the multiples of \(T\).

The smooth domain enters as a restriction on that equality case, not as a new estimate. The only roots of unity available in \(\mu_{2^k}\) are \(2\)-power roots, so \(T\) must be a power of \(2\) and the coset must be a coset of a subgroup of the domain. The subgroup lattice is a chain, so there is exactly one candidate at each order.

Squaring preserves the domain and is the Graeffe transformation on these polynomials: it sends a root to its square, with kernel the antipode \(\{1,-1\}\). A run of length \(g\) has even subsequence a run of length \(\lfloor g/2\rfloor\) for the squared multiset,

\[
u_{2i}(E)=\sum_z m(z)\,z^i,
\]

where \(m(z)\in\{0,1,2\}\) is the number of square roots of \(z\) that lie in \(E\). For a coset of \(\mu_{2^v}\) the run has length \(2^v-1\), the image is a coset of \(\mu_{2^{v-1}}\), and

\[
\big\lfloor(2^v-1)/2\big\rfloor=2^{v-1}-1,
\]

so the fold sends extremal sets to extremal sets and the shape \(2^v-1\) to itself one level down. The induction that classifies the long runs is this descent along the chain. It uses nothing about the prime.

Over \(\mathbb{Z}[\zeta_{2^k}]\) the descent classifies every run, not only the extremal ones. The kernel of \(\mathbb{Z}[C_{2^k}]\to\mathbb{Z}[\zeta_{2^k}]\) is the principal ideal \((1+X^{2^{k-1}})\): a sum of \(2\)-power roots of unity vanishes if and only if the coefficients are constant on antipodal pairs. For \(j\) odd, \(x\mapsto x^j\) is an automorphism of the domain commuting with the antipode, so \(u_j(E)=0\) if and only if \(E=-E\). Every odd frequency is the same condition. The even frequencies are the power sums of the image under squaring, which is the same problem on \(\mu_{2^{k-1}}\). A set that is not a union of cosets of \(\mu_{2^v}\) therefore cannot have a zero run of length \(2^v-1\) in characteristic zero: each such run is the gap between consecutive multiples of \(2^v\), and it occurs precisely when \(\mu_{2^v}\) stabilizes the fully folded image.

The field half is the step that leaves this ring. Reduction modulo a prime \(p\equiv 1\pmod{2^k}\) keeps the recurrence and keeps the equality case, so a run as long as \(\lvert E\rvert-1\) is still a coset. A shorter run folds, by the same halving, to a single power sum of a folded image. That integer vanishes in characteristic zero exactly on the cosets already listed. It vanishes in \(\mathbb{F}_p\) exactly when the prime above \(p\) divides it. The property that would make the two vanish together is that every nonzero subset sum in \(\mathbb{Z}[\zeta_{2^k}]\) is a unit times a power of \(1-\zeta\), hence invisible to odd primes. That property holds for \(\mu_4\). It fails for \(\mu_{16}\): the three-term sum \(1+\zeta_{16}+\zeta_{16}^3\) is divisible by \(17\), and \(17\) splits completely in the \(16\)-th cyclotomic field. The exact structural guarantee of the recurrence therefore stops at runs of length \(\lvert E\rvert-1\). Every shorter window is one subset sum of a folded image, and from the \(16\)-gon onward an odd split prime can divide that sum.

## 14. The Laplacian names the deficit; the doubling map diagonalizes the fold `[P]`

The cosine deficit of §8 is a Laplacian eigenvalue and nothing further. On the Cayley graph of an abelian group with symmetric connection set \(S\), the adjacency eigenvalues are \(\sum_{s\in S}\chi(s)\) as \(\chi\) runs through the characters, and the Laplacian eigenvalues are \(|S|\) minus those sums. For \(S\) the image of \(H\) in the additive group, that difference is \(D(\lambda)\). Cheeger's inequality compares the gap to the edge expansion of the same graph, which is the same sum read the other way.

The continuous Laplacian on the circle has eigenfunctions \(e^{in\theta}\) and eigenvalues \(-n^{2}\). Its heat kernel is the theta function. Poisson summation exchanges the theta function with its dual, and that exchange completes a sum over the subgroup to a Gauss sum of size \(\sqrt{p}\).

The operator that diagonalizes the fold is the transfer operator of the doubling map \(x\mapsto 2x \bmod 1\). On polynomials its spectrum is discrete: the eigenvalue \(2^{-n}\) has eigenfunction the \(n\)th Bernoulli polynomial. A set invariant under this map and carried by a proper closed subset of the circle is supported on periodic points, and those points are rationals of odd denominator. The additive angles \(\lambda h/p\) are rationals of denominator \(p\). They are invariant under doubling precisely when multiplication by \(2\) preserves the subgroup, which is the case the chord product of §11 evaluates.

The factor \(4\) in the logistic map of §11 is this same doubling, seen on the quadratic eigenvalue of the Laplacian: the mode \(e^{in\theta}\) is sent to the mode \(e^{i(2n)\theta}\), and \(-(2n)^{2}=4\cdot(-n^{2})\). Differential Galois theory sees the power-sum recurrence as a linear equation whose group is a \(2\)-group, hence solvable, which is why the fold terminates. Solvability does not forbid an odd split prime dividing the folded sum. These operators act on continuous objects, so none of them is a finite configuration and none of them enlarges the census.

## 15. A vanished spike merges two gaps `[P]`

Let \(H=\mu_{2^v}\subset\mathbb{F}_p^\times\), with \(p\) odd, so the roots of \(X^{2^v}-1\) are simple. The sum of one coset is a geometric series. In \(\mathbb{F}_p\),

\[
\sum_{h\in H}h^j=
\begin{cases}
|H| & \text{if }2^v\mid j,\\
0 & \text{otherwise.}
\end{cases}
\]

Thus if \(E\) is any union of cosets of \(H\), the power sum \(u_j(E)\) vanishes whenever \(2^v\) does not divide \(j\), and at the multiples \(j=2^v\cdot i\) it equals \(|H|\) times the power sum of the set \(R\) of coset representatives. The integers not divisible by \(2^v\) already form runs of length \(2^v-1\). When the representative sequence itself vanishes on a consecutive run of length \(L(R)\), those vanished spikes sit between structural gaps and join them. The merged run has length

\[
L(E)=2^v\bigl(L(R)+1\bigr)-1.
\]

One vanished spike, \(L(R)\ge 1\), produces a run of length \(2^{v+1}-1\).

The shape is visible at the first split prime. In \(\mathbb{F}_{17}\), which contains \(\mu_{16}\), the set \(\{1,4,6,7,10,11,13,16\}\) is invariant under multiplication by \(4\) and under no larger \(2\)-power. Its power sums vanish at every exponent not divisible by \(4\), and also at the single spike \(j=8\). The two gaps of length \(3\) and that spike merge into a run of length \(4\cdot(1+1)-1=7\).

The answer-point window has length \(8193=2^{13}+1\). It sits one past the structural gap \(2^{13}-1\) of \(\mu_{2^{13}}\) and short of the next pure gap \(2^{14}-1\). A union of cosets of \(\mu_{2^{13}}\) does not cover the window. One vanished spike on its set of representatives does: the merged run has length \(2^{14}-1\). At a coarser stabilizer the same formula demands a longer run on a smaller quotient. Folding the window is this recursion. The sets that meet the window are the lifts, through a symmetry \(\mu_{2^v}\), of a quotient configuration that meets the shortened window. The recursion ends at a set stabilized by nothing, whose run is a vanished power sum with no structural gap underneath it.

## 16. The spike is an indeterminate form, and the fold resolves it `[P]`

The structural zero of §15 is a geometric series. For \(m=2^v\) and \(r^m=1\), \(r\neq 1\),

\[
\sum_{t=0}^{m-1} r^t=\frac{1-r^m}{1-r}=0.
\]

At \(r=1\) the same expression is \(0/0\). The value there is not given by the formula. It is given by continuity, or by one differentiation in the angle: if \(r=e^{i\varepsilon}\), then

\[
\frac{\sin(m\varepsilon/2)}{\sin(\varepsilon/2)}\xrightarrow[\varepsilon\to 0]{} m.
\]

That limit is the spike. The Dirichlet kernel \(D_m(\varepsilon)=\sin(m\varepsilon/2)/\sin(\varepsilon/2)\) is the continuous extension of the spike across the circle of angles. Its only indeterminacy is the point \(\varepsilon=0\), and the resolution of that point is the order of the group.

Doubling the order produces a second kernel on the same circle, and the two are glued by a cosine:

\[
D_{2m}(\varepsilon)=2\cos(m\varepsilon/2)\,D_m(\varepsilon),
\]

wherever \(D_m\) is defined and nonzero. At the points where \(D_m\) itself vanishes the right-hand side is again \(0/0\), and the same differentiation resolves it. The identity extends through those points by continuity. In particular \(D_{2m}(0)=2m\) and \(D_m(0)=m\), and the cosine factor equals \(1\) there.

A vanished spike is the imposition that the resolved value be zero rather than \(m\). The representative sum of §15 is a factor in front of \(D_m\). When that factor has a zero at the spike, the product \(D_m\) is cancelled at \(\varepsilon=0\) and the first nonvanishing piece is the kernel of the doubled order. The cosine in the gluing identity is zero at the half-turn \(\varepsilon=\pi/m\), which is the boundary between two adjacent gaps; cancelling the spike removes that boundary, and the two gaps become the single gap of \(D_{2m}\). The length count of §15 is this cancellation read on the integer exponents: a gap of length \(m-1\), a resolved zero, and another gap of length \(m-1\), making \(2m-1\).

The dynamic picture is the exponent as time. Through a gap every root of unity in the coset sums to zero, so the constraint is vacuous and the state of the recurrence stays at the origin. At the spike the phases align, the series is indeterminate, and the state jumps to the resolved value \(m\) times the representative sum. The fold replaces that jump by a coordinate on the quotient circle. Asking the jump to be zero is asking the coordinate to vanish, which is the same problem one group-order down.

The answer-point window has length \(2^{13}+1\). It covers one full gap of \(\mu_{2^{13}}\) and one step into the spike at each end. The gap itself contributes zeros. The window is entirely zero only when the indeterminate value at the spike resolves to zero, which is one condition on the quotient, or when a larger symmetry has already removed the spike. That is the recursion of §15, read as the resolution of \(0/0\).

## 17. Odd frequencies see only the asymmetry `[P]`

Let \(j\) be odd. Then \((-x)^j=-x^j\), so an antipodal pair cancels in every odd power sum:

\[
x^j+(-x)^j=0.
\]

Write \(E=E_{\mathrm{sym}}\cup E_{\mathrm{asym}}\), where \(E_{\mathrm{sym}}=E\cap(-E)\) is a union of antipodal pairs and \(E_{\mathrm{asym}}\) meets each pair in at most one point. The symmetric part is invisible to every odd frequency, so \(u_j(E)=u_j(E_{\mathrm{asym}})\).

On \(\mu_{2^k}\) an odd exponent is an automorphism. The map \(\varphi_j:x\mapsto x^j\) is a bijection and commutes with the antipode, hence

\[
u_j(E)=\sum_{y\in\varphi_j(E_{\mathrm{asym}})}y,
\]

the centroid of an automorphic copy of the asymmetric part. Over \(\mathbb{Z}[\zeta_{2^k}]\) that centroid vanishes for one odd \(j\) if and only if it vanishes for every odd \(j\), if and only if \(E_{\mathrm{asym}}\) is empty. Over \(\mathbb{F}_p\) the automorphisms remain, and the centroid of one copy may vanish while the set is unbalanced.

The odd exponents in a consecutive window form an arithmetic progression of difference \(2\). If \(a\) is the first odd exponent in a window of length \(g\), the odd constraints are

\[
u_{a+2t}(E)=\sum_{x\in E_{\mathrm{asym}}}x^a\,(x^2)^t=0
\]

for \(\lfloor g/2\rfloor\) or \(\lceil g/2\rceil\) consecutive integers \(t\). Grouping by \(z=x^2\), a square with both preimages in \(E\) has cancelled, and a square with one preimage contributes a sign times one fixed square root. The odd subwindow is a consecutive window of half the length, for a signed configuration on the subgroup of squares.

At the answer point \(g=8193=2^{13}+1\). Any \(8193\) consecutive integers contain either \(2^{12}=4096\) odds or \(2^{12}+1=4097\) odds. The structural gap of \(\mu_{2^{12}}\) has length \(4095\). The odd subwindow is again one step past a structural gap, one fold down, and the symmetric part has dropped out. Section 15 applies to the asymmetric sheet alone.

## 18. The asymmetric run on a small smooth domain `[T]`

Every subset of \(\mu_{16}\) and of \(\mu_8\) that is not invariant under \(x\mapsto -x\) was scanned, for every prime \(p<3000\) with \(8\mid(p-1)\) in the order-\(8\) case, and for the primes \(17,97,113,193,241,257\) in the order-\(16\) case. The longest consecutive blank run of the power sums:

| domain | primes | longest asymmetric run |
|---|---|---|
| \(\mu_8\) | all such \(p<3000\), one hundred and one primes | \(1\) |
| \(\mu_{16}\), proper in \(\mathbb{F}_p^\times\) | \(97\) through \(929\), fifteen primes | \(2\) |
| \(\mu_{16}=\mathbb{F}_{17}^\times\) | \(17\) | \(3\) |

The one run of length \(3\) occurs when the smooth domain is the whole multiplicative group. On every proper domain in the scan, an asymmetric set leaves a nonzero cell at least every third step.

A proved bound of \(2\), or any bound below \(2^{12}\), on a proper smooth domain would finish the odd subwindow of the answer point. That subwindow has length \(4096\) or \(4097\) and sees only the asymmetric sheet. The fold-halving of a run does not yield a bound this small: a run of length \(L\) hands the image about \(L/2\) consecutive odd constraints, and iterating that estimate grows, it does not stay linear in the conductor. The coupling between an odd cell and the neighbouring even cell is what the scan is seeing, and it is not proved.

## 19. The sign is a gauge and the carry is a symmetry of its support `[P]` identities, `[D]` reading

The fold calculus already names both objects. On the clock \(\mathbb{Z}/2n\), the half-turn relation is \(\zeta^{e+n}=-\zeta^e\). Choosing the lift \(e\) or \(e+n\) multiplies the amplitude by \(-1\). That choice is the sheet. The stage-\(0\) fold is the integer vector \(c_e=u_e-u_{e+n}\), and the certificate vanishes if and only if this vector vanishes. Later turns measure the depth of a nonzero certificate; they do not create or destroy a zero.

A carry at the next turn is a symmetry of the leading pattern under that turn's half shift. Leading digits lie in \(\mathbb{F}_2\), and \(-1\equiv 1\pmod 2\), so the gauge is invisible to the test. The carry sees the support of the lone sheets. The three fibers:

- both sheets occupied: the swap factor is \(1+(-1)^d\), an exact zero for odd \(d\) and a full carry \(2\) for even \(d\);
- one sheet: there is no partner, the bin is a unit \(\pm 1\), and the sign is only the gauge of the lift;
- opposite gauges on a shift-symmetric support: the sum of the two bins is \(0\), one extra carry, while the twiddle term \((\omega-1)B\) keeps the butterfly at exactly one half-carry.

Opposite signs therefore deepen a sum without extinguishing the bin. The only exact zero is an empty asymmetric support.

At a prize prime the depth helix is flat: \(\pi=\zeta-1\) reduces to a unit, so a \(2\)-adic carry has nowhere to be stored. What survives is the symmetry test on the support, together with the gauge. A nonzero stage-\(0\) vector may still reduce to zero in \(\mathbb{F}_p\). That reduction is one bin dying, as with \(1+\zeta_{16}+\zeta_{16}^3\) at \(17\). It is not a stack of sign-carries, and it is not a signed function outside the class of subsets. The legal object remains a \(0\)-\(1\) subset; its sign pattern is the pattern of its lifts.

The odd subwindow is the stage-\(0\) gauge pattern, read on the smaller smooth domain. A carry along that window is a symmetry of the support under the next turn, which is the spike-merge case already classified. The unclassified step is a gauge pattern with no such symmetry whose odd bins all reduce to zero across \(4096\) consecutive odd frequencies. The prize is not proved.

## 20. A DFT on the prize prime `[D]`

Two Fourier transforms are already native to \(\mathbb{F}_p\).

The additive transform has length \(p\) and kernel \(\zeta_p^{\lambda x}\). Multiplication by \(2\) is an automorphism of \((\mathbb{F}_p,+)\), so the doubling map permutes its bins. Restricted to a smooth domain this is the subset-sum transform whose chord deficit was estimated in §8.

The multiplicative transform has length \(p-1\) and kernel a character of \(\mathbb{F}_p^\times\). Since \(\mathbb{F}_p^\times=\mu_{2^k}\times(\text{odd part})\), it is the tensor product of the smooth power-sum tape with the DFT on the odd-order factor. The odd-order factor is coprime to the fold.

A radix-\(p\) butterfly on the address group does not exist: \(\mathrm{Hom}(\mu_{2^k},\mu_p)=0\) for \(p\) odd. Every character of the smooth domain takes values in \(\mu_{2^k}\), which already lies in \(\mathbb{F}_p\). The power-sum tape is that DFT, written over \(\mathbb{F}_p\).

The depth that the flat helix lost can be restored one digit above \(\mathbb{F}_p\). The polynomial \(X^{2^k}-1\) is separable at each root in \(\mathbb{F}_p\), so Hensel lifts \(\mu_{2^k}\) uniquely into \(\mathbb{Z}/p^2\mathbb{Z}\). The same smooth DFT, evaluated on the lifted roots, takes values in \(\mathbb{Z}/p^2\mathbb{Z}\). A bin that vanishes in \(\mathbb{F}_p\) then has a second digit, the ghost component of the length-\(2\) Witt vector, equal to \(p\) times a unit or to \(0\). The first case is a reduction zero of depth one. The second is a zero that survives the lift, the symmetry case of §19. The second digit labels the open gauge window. It does not forbid a first digit from being zero, so a run of \(4096\) first-digit zeros remains the unclassified step. The prize is not proved.

## 21. All value digits against the FRI stopping size `[D]`

The Hensel lift of §20 continues to every digit: \(\mu_{2^k}\) lifts uniquely into \(\mathbb{Z}_p\), and the smooth DFT takes values in \(\mathbb{Z}_p\). The FRI fold \(a'_j=a_{2j}+\gamma a_{2j+1}\) is integral, so it runs on those values for every round.

The two towers stop for different reasons. The position tower is the FRI tower. Each round halves the smooth domain. In the reference prover the blowup is \(2^3\), so a domain of size \(2^{20}\) folds seventeen times and stops on eight points. At the prize rate \(1/2\) the same domain folds nineteen times and stops on two points. The value tower is the Witt tower \(p,p^2,p^3,\ldots\). The prize reads the corner where the position precision is one domain point and the value precision is one digit, modulo \(p\).

A \(256\)-bit prime already satisfies \(p>2^{128}\). The first value digit is larger than the FRI soundness budget, and the second digit is a modulus \(p^2\). The verifier works in \(\mathbb{F}_p\) and does not read it. A bin that is zero modulo \(p\) and a unit times \(p\) modulo \(p^2\) folds to a bin with the same first digit for every challenge \(\gamma\). The higher digits are carried along and discarded at the terminal layer.

So the full \(\mathbb{Z}_p\)-valued tower exists, and it folds down to the FRI terminal domain. The statement the terminal layer decides is still the first digit. The gauge window of \(4096\) odd bins is a statement modulo \(p\) at every layer.

The AIR verifier does walk every position digit of a query. In `rust/crystalline/src/air.rs` the domain is \(\mu_n\) with \(n=4L\), and each query opens one point of that horizon, rebuilds the DEEP batch there, then checks the fold identity at every layer until the terminal word of length \(2\), which is required to be constant. That walk is one field equality per octave, from the horizon down to the last pair. The constraint identity itself is checked once, at the out-of-domain point. The values in every equality are elements of \(\mathbb{F}_p\). The prize is not proved.

## 22. Vectors outside \(I\), on the polygon `[P]`

Let \(N=2^k\) with \(k\ge 2\), and let \(\zeta=\exp(2\pi i/N)\). Write a coefficient vector as \(\sum_a c_a x^a\) in \(\mathbb{Z}[x]/(x^N-1)\). The ideal \(I=(x^{N/2}+1)\) consists of the vectors with \(c_a=c_{a+N/2}\) for every \(a\): equal weight on every antipodal pair. Central symmetry of the regular \(N\)-gon gives \(v_{a+N/2}=-v_a\), so

\[
\sum_a c_a v_a=\sum_{a<N/2}(c_a-c_{a+N/2})v_a.
\]

The folded weights \(\varepsilon_a=c_a-c_{a+N/2}\) all vanish if and only if the vector lies in \(I\).

The half-range is a basis. The polynomial \(\Phi(x)=x^{N/2}+1\) is irreducible over \(\mathbb{Q}\): the translate \(\Phi(x+1)=(x+1)^{2^{k-1}}+1\) has constant term \(2\), leading coefficient \(1\), and every intermediate binomial coefficient even, so Eisenstein applies at \(2\). Hence \(1,\zeta,\ldots,\zeta^{N/2-1}\) are linearly independent over \(\mathbb{Q}\), and \(\sum_{a<N/2}\varepsilon_a\zeta^a=0\) forces every \(\varepsilon_a=0\).

An odd step \(r\) replaces \(\zeta\) by the primitive root \(\zeta^r\) and permutes the same basis. Therefore, for every odd \(r\),

\[
\sum_{a<N/2}\varepsilon_a\,e^{2\pi i\, r a/N}\ne 0
\]

whenever the vector lies outside \(I\). Every odd-step traversal of the weighted polygon misses the origin.

The same element can still reduce to zero at a split prime. The vector of \(1+\zeta_{16}+\zeta_{16}^3\) has unequal antipodal weights, so it lies outside \(I\) and its polygon sum misses the origin, while its image at \(17\) is \(1+11+5=17=0\). Membership in \(L_\omega\) is this reduction. The geometric statement keeps the vector out of the archimedean kernel and does not keep it out of \(L_\omega\). The prize is not proved.

## 23. Reading the same vector at \(2\) and at \(p\) `[P]`

Let \(S\) be the cyclotomic integer attached to the odd part \(\varepsilon\). Outside \(I\), \(S\neq 0\), so its field norm is a nonzero ordinary integer. That norm factors over the places. The factor at \(2\) is the carry depth \(v_2(S)\), which is finite. The factor at a split prime is the statement \(S\in L_\omega\).

The even part has infinite depth at every place, and it is already classified. For the odd part the two finite conditions ask about different prime factors. An element can be odd, hence of carry depth zero, and still be divisible by \(17\). The weighting \(1+\zeta_{16}+\zeta_{16}^3\) is that element: the polygon sum misses the origin, the \(2\)-adic leading digit is a unit, and the image at \(17\) is zero.

Weak approximation at the two places supplies the same pairing in general. A prescribed finite depth at \(2\) and a simple zero at one prime above \(p\) are compatible local conditions on a nonzero cyclotomic integer. The product formula bounds the size of the norm by the house of \(S\), at most the \(\ell^1\) mass of \(\varepsilon\), raised to \(\varphi(2^k)\). A prime of \(256\) bits fits inside that integer. The simultaneous reading therefore labels a field zero by its carry depth. It does not exclude one. The prize is not proved.

## 24. The parity lock on \(\mu_8\) and on a proper \(\mu_{16}\) `[T]`

An asymmetric subset meets each antipodal pair in at most one point, so its gauge is a vector \(\delta\) with coordinates in \(\{-1,0,1\}\) on a half-range of exponents. The power sum at exponent \(j\) is the image of one explicit element of \(\mathbb{Z}[\zeta_{2^k}]\). That element is the zero element if and only if \(j\) is even and the folded support lies in the ideal \(I\) of a smaller polygon. For odd \(j\) it is nonzero, by §22. A prime \(p\equiv 1\pmod{2^k}\) can kill the image only by dividing the norm.

On \(\mu_8\) every such norm is \(0\) or has odd part a power of \(3\). The prime \(3\) is not \(1\pmod 8\), so it supplies no embedding into an \(\mathbb{F}_p\) that contains \(\mu_8\). The identically zero sums all sit at even exponents, and no two are consecutive. Therefore, in every such field, an asymmetric subset of \(\mu_8\) has no vanishing odd power sum and no two consecutive vanishing power sums. The blank run has length at most \(1\).

On \(\mu_{16}\) the primes congruent to \(1\pmod{16}\) that divide any such norm are exactly

\[
\{17,97,113,193,241,337,353,401,433,577,881\}.
\]

Off this list the same argument gives a blank run of length at most \(1\). On the list, every gauge was evaluated in the field. At each proper prime the longest cyclic run has length \(2\). At \(17\), where \(\mu_{16}\) is the whole multiplicative group, the longest run has length \(3\). One run of length \(2\) is a structural zero at an even exponent, the folded image lying in \(I\), next to a single odd bin killed by the prime: at \(p=97\) the gauge \((1,-1,1,1,1,0,1,0)\) is identically zero at exponent \(12\), and the norm at exponent \(13\) is \(388=4\cdot 97\).

The two proved bounds are \(k-2\) for \(k=3\) and \(k=4\). A bound of \(k-2\) at every level would put the odd subwindow of the answer point, of length \(4096\), past the blank run of an asymmetric set. The passage from \(\mu_{16}\) to \(\mu_{32}\) is the decomposition of an odd sum into the two cosets, \(S=A+\zeta B\), and it is not proved. The prize is not proved.

## 25. The one-sided rule stops at \(\mu_{32}\) `[T]`

The fold splits a gauge \(\sigma\in\{-1,0,1\}^{2^{k-1}}\) into the occupancy string \(|\sigma|\) and the sign string \(\sigma\). Even exponents read the occupancy. Odd exponents read the sign. A block of consecutive zeros is the interleaving of the two. On \(\mu_8\) a zero digit sits only at an even exponent and never beside another zero. On a proper \(\mu_{16}\) the block \(000\) does not occur, so a structural even zero has a vanishing odd neighbor on at most one side.

That local rule is not preserved by the next fold. In \(\mathbb{F}_{97}\) the subgroup of order \(32\) is proper, since \(32\) divides \(96\) and is smaller than \(96\). The transversal

\[
\{96,19,27,69,50,20,89,55,22,67,85,63,33,45,79,46\}
\]

meets each antipodal pair once. Its power-sum tape is

\[
\cdot\cdot 0\cdot 0\cdot 0\cdot 0\cdot 0\cdot 0\cdot 00000\cdot 0\cdot 0\cdot 0\cdot 0\cdot 0\cdot 0\cdot,
\]

with five consecutive zeros. The bound \(2\) and the bound \(k-2\) both fail at \(k=5\): here \(k-2=3\) and the run is \(5\).

The splitting rule itself remains. A long occupancy gap is still allowed once signs are deleted, and the consecutive block is the sign digits that fall inside it. What fails is the claim that those sign digits vanish on at most one side of an occupancy zero. The prize is not proved.

## 26. A full sheet choice has structural even bins `[P]`, and on \(\mu_{32}\) its odd run is at most \(2\) `[T]`

Let \(E\) meet every antipodal pair of \(\mu_{2^k}\) exactly once, and let \(j\) be even. Then \(x^j=(-x)^j\), so each pair contributes its square once and

\[
u_j(E)=\sum_{y\in\mu_{2^{k-1}}}y^{j/2}.
\]

The sum of every element of a cyclic group of order \(M\), raised to \(t\), equals \(M\) when \(M\) divides \(t\) and equals \(0\) otherwise. Hence \(u_j=0\) in \(\mathbb{Z}\) whenever \(j\) is positive and even and not divisible by \(2^k\), while \(u_0=2^{k-1}\neq 0\) in \(\mathbb{F}_p\). Every positive even bin of a full sheet choice is a structural zero. Bin \(0\) is not.

The odd bins are the signed sums \(\sum_i\sigma_i\zeta^{i(2t+1)}\) with \(\sigma_i=\pm 1\). A run of \(L\) consecutive odd exponents in \(\{1,3,\ldots,2^k-1\}\), not crossing the nonzero bin at \(0\), is separated by those structural zeros and produces one blank block of length \(2L+1\). No blank block of a full sheet choice is longer.

For \(k=5\) the signed sum is an element \(\sum_{i=0}^{15}\sigma_i\zeta^i\) of \(\mathbb{Z}[\zeta_{32}]\). Every sign pattern was normed down the tower. Exactly \(67\) primes congruent to \(1\pmod{32}\) divide any of these norms, and the largest is \(70529\). At each of them every pattern was evaluated on the odd exponents. Three consecutive odd exponents never vanish. Two vanish only at \(p=97\). Therefore the blank run of a full sheet choice on \(\mu_{32}\) is at most \(5\), and for every prime other than \(97\) it is at most \(3\).

The length-\(5\) transversal of §25 is this bound attained: its occupancy is the whole subgroup of squares, its odd-run is \(2\), and \(2\cdot 2+1=5\). The same length is the maximum over every gauge in this one field, full or not: all \(3^{16}\) asymmetric gauges of \(\mu_{32}\) in \(\mathbb{F}_{97}\) were evaluated, and none has a blank run longer than \(5\).

A gauge that leaves a pair empty is not covered by the norm count at a general prime. The new zeros are cancellations \(A=-\zeta B\) between the two half-size sign patterns, each of which is nonzero. The prize is not proved.

## 27. The odd run is not bounded by \(2\) at the next fold `[P]` / `[T]`

On a proper \(\mu_{16}\) the odd digits of a full sheet are not merely short. Every \(\pm 1\) sum of length \(8\) was normed in \(\mathbb{Z}[\zeta_{16}]\). The only prime congruent to \(1\pmod{16}\) that divides any of them is \(17\), and at \(17\) the domain is the whole multiplicative group. For every larger prime the odd digits are all \(1\), the zero word is \(1010\ldots\), and the blank run has length \(1\).

The same count at the next order goes the other way. In \(\mathbb{F}_{193}\), where \(64\) divides \(192\), a full sheet choice on \(\mu_{64}\) has three consecutive odd exponents equal to zero. The even digits around an interior block of that length are structural zeros, so the blank run has length \(2\cdot 3+1=7\). The same odd-run \(3\) occurs in \(\mathbb{F}_{257}\). A bound of \(2\) on the odd run, and the blank-run bound \(5\) that it gives, stop at \(\mu_{32}\).

The binary description is unchanged. Full occupancy freezes every positive even digit at \(0\) and digit \(0\) at \(1\). The blank run is \(2L+1\), where \(L\) is the odd run of the sign string, or \(2L\) when the block sits against the nonzero digit at exponent \(0\). What the fold does to \(L\) is the cancellation \(A=-\zeta B\) between two half-size sign strings. At order \(16\) that cancellation never happens for a proper prime. At order \(32\) it happens at most twice in a row. At order \(64\) it happens three times in a row. The prize is not proved.

## 28. Order \(128\): the odd run is again \(3\), and copying a pattern does not keep it `[T]`

In \(\mathbb{F}_{257}\) the group \(\mathbb{F}_{257}^\times\) has order \(256\), so \(\mu_{128}\) has index \(2\). A full sheet choice with sign string

\[
+--------++++++--+++-+-----++++--+++--++++--+--+-+-++-+++-+++---
\]

has odd exponents \(77,79,81\) equal to zero and no other odd exponent equal to zero. The block is interior, so the blank run has length \(2\cdot 3+1=7\), the same length already seen on \(\mu_{64}\).

The sign string is balanced and is not a character. Its Walsh peak has size \(16\) out of \(64\). The runs of equal signs are irregular, the longest being eight minuses near the start. Repeating a length-\(32\) pattern that has odd-run \(3\), or negating the second half, or interleaving it with itself, does not produce an odd-run of \(3\) on \(\mu_{128}\). The zeros are not inherited from the child string. They are a cancellation between the two halves at this level, and the child that cancels is not the pattern that was long one fold down. The prize is not proved.

## 29. How long the odd run should be `[T]` calibration, `[D]` count

A full sheet has \(2^M\) sign patterns, \(M=2^{k-1}\). If the odd power sums are uniform in \(\mathbb{F}_p\) and independent for a short block, the longest odd run is the largest \(L\) with \(2^M/p^L\gtrsim 1\), that is \(L\approx M/\log_2 p\). The blank run is then about \(2L+1\).

On \(\mu_{64}\), where \(M=32\), every pattern can be reached by splitting the sign string in half. The longest odd run that occurs, over every placement of the block, is

| \(p\) | \(\log_2 p\) | \(32/\log_2 p\) | longest odd run found |
|---|---|---|---|
| \(193\) | \(7.6\) | \(4.2\) | \(4\), and \(5\) does not occur |
| \(257\) | \(8\) | \(4\) | \(4\), and \(5\) does not occur |
| \(1153\) | \(10.2\) | \(3.2\) | \(3\), and \(4\) does not occur |
| \(7681\) | \(12.9\) | \(2.5\) | \(2\), and \(3\) does not occur |

Small primes give the long runs. A \(256\)-bit prime gives the short ones. The samples at order \(128\), a few hundred thousand patterns out of \(2^{64}\), sit far below this length: at \(p=257\) the count says \(L\approx 8\), and the search stopped at \(3\).

At the prize, \(M=2^{19}\) and \(\log_2 p\approx 256\), so the same count gives an odd run of about \(2^{11}=2048\) and a blank run of about \(4097\). The answer-point window is \(8193\) consecutive bins, which asks for an odd run of about \(4096\). A full sheet is expected to reach about half that window and not the window itself. The count is not a proof. The prize is not proved.

## 30. Two automata `[P]` the machines, `[D]` the count

A full sheet separates into two machines.

The block transducer is finite and does not see the prime. Its input is the odd bit string \(o_t\in\{0,1\}\), where \(0\) means the odd bin vanishes. Its output is the full tape: bin \(0\) is \(1\), every positive even bin is \(0\), and bin \(2t+1\) is \(o_t\). A run of \(L\) input zeros, not crossing bin \(0\), is emitted as a blank block of length \(2L+1\).

The odd bits are produced by a linear automaton over \(\mathbb{F}_p\). For one root \(\alpha\) the state is a single field element, updated by Horner as the signs arrive,

\[
s\leftarrow \alpha s+\sigma_i,
\]

and the bit is \(0\) exactly when the final state is \(0\). For a block of \(L\) roots in geometric progression the state is \(L\) parallel accumulators, a point of \(\mathbb{F}_p^L\). The fold is the same machine on two halves: states \((A,B)\in\mathbb{F}_p^2\), even-indexed signs update \(A\), odd-indexed signs update \(B\), and the bit is \(0\) when \(A=-\alpha B\).

The same sign string produces different bits at different primes, so the second machine has to carry \(p\). A binary automaton on vanishing digits alone cannot make the fold step: both halves can be nonzero while \(A=-\alpha B\). The number of sign strings that drive the \(L\) accumulators to \(0\) is what §29 counts. The prize is not proved.

## 31. The odd gadget is a product over bits `[P]` for one character

The even gadget multiplies parents. Its closed form on a full block is \((1+X)^{2^m}=1+X^{2^m}\) in characteristic \(2\), one factor, and that factor is the structural zero.

The odd gadget keeps a sign on each bit. For a sign pattern that is a character of the bit group, \(\sigma_i=\prod_{b\,:\,\mathrm{bit}_b(i)=1}\varepsilon_b\) with \(\varepsilon_b=\pm 1\) and \(\sigma_0=1\),

\[
\sum_i\sigma_i X^i=\prod_{b=0}^{k-2}(1+\varepsilon_b X^{2^b}).
\]

Evaluate at an odd power \(\omega=\zeta^j\). A factor vanishes only if \(\omega^{2^b}=\pm 1\). The order of \(\zeta\) makes both equations impossible for every bit \(b\le k-2\) and every odd \(j\): \(\omega^{2^b}=1\) would force an odd integer to be divisible by a positive power of \(2\), and \(\omega^{2^b}=-1\) would force the same integer to be even. Every factor is nonzero in \(\mathbb{F}_p\), so the product is nonzero. A character has odd-run \(0\) at every odd prime. Checked for all \(8\) characters on \(\mu_{16}\) at \(p=97\) and all \(16\) on \(\mu_{32}\) at \(p=97\) and \(p=193\).

An odd zero is therefore not a hole in one product. It is a cancellation between two or more characters. The patterns that actually attain odd-run \(3\) on \(\mu_{64}\) have Walsh rank \(23\) and \(32\) out of \(32\), so the interference uses the whole bit group, not a short sum of products. The gadget is the product. The bound on a sum of many products is not proved. The prize is not proved.

## 32. The rank-\(4\) pattern reduces to one cubic `[P]` for adjacent bits

The smallest sign pattern with an odd zero is a flat of four characters. Up to a global sign and a translation of the bit labels its values are

\[
\sigma=\frac{1+\chi_a+\chi_b-\chi_{a+b}}{2}.
\]

When \(a\) and \(b\) are single bits, distance \(c\ge 1\) apart, the odd-vanishing equation \((R_a-1)(R_b-1)=2\) becomes

\[
(U-1)\bigl(U^{2^c}-1\bigr)=2,
\]

where \(U=\omega^{2^{b}}\) lies on the odd coset. For adjacent bits, \(c=1\), this is the cubic

\[
U^3-U^2-U-1=0.
\]

A second consecutive odd root sends \(U\) to \(\rho U\) with \(\rho\) a fixed power of \(\zeta\), \(\rho\neq 1\). Both \(U\) and \(\rho U\) are roots of the cubic if and only if

\[
\rho^6+4\rho^5+11\rho^4+12\rho^3+11\rho^2+4\rho+1=0.
\]

This sextic has no common factor with \(\Phi_{2^k}\) for \(3\le k\le 9\), so \(\rho\) is not a \(2\)-power root of unity in characteristic \(0\). Both consecutive equations can hold in \(\mathbb{F}_p\) only when \(p\) divides the norm of the sextic at \(\rho\). For \(\rho\) of order \(8,16,32,64\) that norm's only prime congruent to \(1\) modulo the order is \(257\), at order \(32\).

Thus, for a rank-\(4\) pattern on two adjacent bits, two consecutive odd zeros are impossible at every prime except possibly \(257\). Patterns on bits farther apart, and patterns of rank greater than \(4\), are not covered. The prize is not proved.

## 33. The general rank-\(4\) pattern `[P]`

Let \(z_b=X^{2^b}\) and let \(E_{\mathrm{odd}}(z_b:b\in S)\) be the sum of the elementary symmetric polynomials of odd degree in those variables. Then

\[
\prod_{b\in S}(1-z_b)-\prod_{b\in S}(1+z_b)=-2\,E_{\mathrm{odd}}(S).
\]

For a character ratio this is \(R_S-1=-2E_{\mathrm{odd}}(S)/\prod(1+z_b)\). On a rank-\(4\) pattern whose two bit-supports \(A\) and \(B\) are disjoint, the odd-vanishing equation \((R_A-1)(R_B-1)=2\) is therefore

\[
2\,E_{\mathrm{odd}}(A)\,E_{\mathrm{odd}}(B)=\prod_{b\in A\cup B}(1+X^{2^b}).
\]

The left side is the odd gadget, twice. The right side is the even gadget, the product that becomes \(1+X^{2^{|S|}}\) in characteristic \(2\). One bit on each side returns \((U-1)(U^{2^c}-1)=2\). A consecutive block of bits \(Y,Y^2,\ldots,Y^{2^{c-1}}\) has odd part \(Y+Y^2\) when \(c=2\), and \(Y+Y^2+Y^4+Y^7\) when \(c=3\). The cubic of §32 is the case of two adjacent single bits. The prize is not proved.

## 34. The row above the triangle, and its three symmetries `[P]`

The odd condition \((1-\omega)B(\omega)=1\) says that the \(0\)-\(1\) polynomial \(B\) agrees, at the odd root \(\omega\), with the series \(1/(1-X)=\sum_{k\ge 0}X^k\). That series is the continuation of Pascal’s triangle through the row above row \(0\): its coefficients are the unsigned entries of the negative row, and the signed continuation is \(\binom{-1}{k}=(-1)^k\).

Three symmetries of the triangle act on this condition.

Reflection \(X\mapsto X^{-1}\) reverses the coefficient string. A zero at an odd exponent \(j\) becomes a zero at \(-j\), also odd. Runs are studied up to inversion.

The sign flip \(X\mapsto -X\) multiplies the coefficient of \(X^i\) by \((-1)^i\), the character of the least bit. It moves a rank-\(4\) flat to another flat and preserves the length of an odd run.

Squaring \(X\mapsto X^2\) is the gasket symmetry, two copies of the smaller triangle. On the target series it is the even–odd split
\[
\frac{1}{1-X^2}=\frac12\left(\frac{1}{1-X}+\frac{1}{1+X}\right),\qquad \frac{X}{1-X^2}=\frac12\left(\frac{1}{1-X}-\frac{1}{1+X}\right).
\]
Writing \(B(X)=B_{\mathrm{e}}(X^2)+X B_{\mathrm{o}}(X^2)\) and \(\omega^2=Y\), one odd zero becomes the polynomial relation
\[
Y\bigl(B_{\mathrm{o}}(Y)-B_{\mathrm{e}}(Y)\bigr)^2=\bigl(1-B_{\mathrm{e}}(Y)+Y B_{\mathrm{o}}(Y)\bigr)^2.
\]
The next odd root advances \(Y\) by \(\zeta^4\), two steps on the half-sized coset. One zero upstairs is a square condition downstairs, not a copy of the same interpolation. The prize is not proved.

## 35. The squared branch is extraneous; a run is a run of the Wronskian `[P]` / `[T]`

Squaring \(B_{\mathrm{e}}+\omega B_{\mathrm{o}}=0\) produces a second formal root \(B_{\mathrm{e}}-\omega B_{\mathrm{o}}=0\). Every odd zero found so far lies on the first root only. On the rank-\(4\) patterns at \(p=97\) and on both odd-runs of length \(3\) at \(p=193\), each zero has \(B_{\mathrm{o}}\neq 0\) and \(B_{\mathrm{e}}=-\omega B_{\mathrm{o}}\). None is a zero of both halves.

Write the two halves as sign polynomials of half the length. A run of odd zeros at \(\omega,\omega\eta,\ldots,\omega\eta^{L-1}\) is
\[
\frac{B_{\mathrm{e}}(Y)}{B_{\mathrm{o}}(Y)}=-\omega,\qquad
\frac{B_{\mathrm{e}}(Y\rho)}{B_{\mathrm{o}}(Y\rho)}=-\omega\eta,\qquad \rho=\eta^2.
\]
Dividing two successive ratios removes \(\omega\):
\[
\eta\, B_{\mathrm{e}}(Y)\,B_{\mathrm{o}}(Y\rho)-B_{\mathrm{e}}(Y\rho)\,B_{\mathrm{o}}(Y)=0.
\]
So \(L\) odd zeros are \(L-1\) zeros of the Wronskian of the two halves, on the half-sized coset, stepped by \(\zeta^4\).

If the halves are proportional, the Wronskian is a constant times \(B_{\mathrm{e}}(Y)B_{\mathrm{e}}(Y\rho)\). A character has nonzero factors on the odd coset, so this is nowhere zero and there is no second odd zero. A longer run is a run of zeros of a polynomial built from two shorter sign polynomials. The prize is not proved.

## 36. The length does not drop by one per fold `[T]`

The coefficient of \(Y^k\) in the Wronskian is
\[
\sum_{i+j=k}a_i b_j\bigl(\eta\rho^j-\rho^i\bigr),
\]
a sum of several roots of unity, not a sign \(\pm 1\). Sign polynomials are not closed under the step, so the odd-run of the half-size sheet does not bound the Wronskian run.

The numbers refuse the inequality \(L(M)\le L(M/2)+1\). At \(p=97\) a full sheet on \(\mu_{32}\) has odd-run \(2\), while every full sheet on \(\mu_{16}\) has odd-run \(0\). At \(p=193\) a full sheet on \(\mu_{64}\) has odd-run \(4\), while every full sheet on \(\mu_{32}\) has odd-run at most \(1\). In both cases the \(L-1\) Wronskian zeros are more than the odd-run one fold down. The prize is not proved.

## 37. The cylinder: the seam is \(\pi^{2^m}=2\cdot(\mathrm{unit})\) `[P]` the valuation, `[D]` the spill

Roll the \(\pi\)-basis into a cylinder by the relation \(\pi^{2^m}=2\cdot u\) in \(\mathbb{Z}[\zeta_{2^{m+1}}]\). In the \(2\)-adic metric the seam lies strictly above \(v_\pi=2^m-1\), so
\[
f(\zeta)=\pm\pi^{2^m-1}+\text{(terms of valuation \(\ge 2^m\))}
\]
and the valuation is exact for every sign string. Modulo an odd prime, \(2\) is a unit, so the seam does not raise the degree: a cell with \(b_k\equiv 2\pmod 4\), divisible by \(2\) once, wraps around and lands at the same \(p\)-size as the final cell \(b_{M-1}=\pm 1\). An odd zero is that wrapped sum equaling \(\mp 1\).

There are at most \(M-1\) such cells, and the bound is achieved. For \(M=16\) the number of sign strings with \(r\) of them is \(2\binom{15}{r}\), so two strings have \(15\). Strings with an odd zero at \(p=97\) have between \(3\) and \(12\). The budget is too large to forbid a zero. The cylinder names the spill. It does not bound how often the spill hits \(\mp 1\). The prize is not proved.

## 38. What the cells actually do `[T]`

On the pure row \(n=2^m\), the \(2\)-adic valuation of every interior entry is not the same. Exactly one cell has valuation \(1\): the centre \(k=2^{m-1}\). For \(m=2,3,4,5,6\) that cell is \(k=2,4,8,16,32\). Every other interior cell is divisible by \(4\) or more. The two ends are odd.

A sign flip at index \(i\) does not touch the odd cells of the binomial transform except to swap \(1\) with \(3\) modulo \(4\). It toggles the sign layer, \(0\leftrightarrow 2\pmod 4\), exactly on the Sierpiński shadow of \(i\): the columns \(k\) whose bits sit inside the bits of \(i\), which is where \(\binom{i}{k}\) is odd. The kernel of the mod-\(4\) reading is therefore the flips that miss every such shadow. The sign layer of a general string is the symmetric difference of these shadows, one shadow per negative sign, starting from the all-plus layer which for \(M=16\) is the single column \(k=7\).

Columns are bit-inclusion. Rows that are powers of \(2\) have a single purple cell, the centre. The wrap \(\pi^{2^m}=2\cdot u\) identifies a column past \(2^m\) with the column \(2^m\) lower, multiplied by the unit \(2\). The prize is not proved.

## 39. Base-\(4\) carries and the four-part fold vector `[P]`

A carry digit in base \(2\) cannot see a sign, because \(-1\equiv 1\pmod 2\). In base \(4\) the digit \(-1\) is \(3\), and the digit \(2\) is the sign layer \(b_k\equiv 2\pmod 4\). Adding two signs:

- \(1+1=2\), no carry, one purple cell;
- \(1+3=0\) with carry \(1\);
- \(3+3=2\) with carry \(1\).

The purple cell is a collision of two odd digits that leaves residue \(2\). The carry into the next place is a separate bit. Sign and carry are the two digits of one base-\(4\) place.

The fold vector extends the same way. Split into residue classes modulo \(4\),

\[
f(X)=A_0(X^4)+X A_1(X^4)+X^2 A_2(X^4)+X^3 A_3(X^4).
\]

At an odd root \(\omega\), with \(Z=\omega^4\),

\[
f(\omega)=A_0(Z)+\omega A_1(Z)+\omega^2 A_2(Z)+\omega^3 A_3(Z).
\]

The odd zero is the dot product of the fold vector \((A_0,A_1,A_2,A_3)\) with \((1,\omega,\omega^2,\omega^3)\). The two-part split is the contraction \(B_{\mathrm{e}}=A_0+Y A_2\), \(B_{\mathrm{o}}=A_1+Y A_3\), \(Y=\omega^2\). Extending the vector from two parts to four separates the sign layer from the carry instead of adding them first. The dot product is still one condition in \(\mathbb{F}_p\). The prize is not proved.

## 40. Higher signs, and where the three square roots live `[P]` / `[T]`

For \(r\ge 3\),

\[
(\mathbb{Z}/2^r\mathbb{Z})^\times=\{ \pm 1\}\times\langle 5\rangle\cong C_2\times C_{2^{r-2}}.
\]

The factor \(\{\pm 1\}\) is the sheet sign. It is visible from modulus \(4\). The factor generated by \(5\) is the higher sign. At modulus \(8\) it has order \(2\), since \(5^2\equiv 1\pmod 8\). At modulus \(16\) it has order \(4\). At modulus \(2^r\) it has order \(2^{r-2}\). It lengthens as one cyclic tower. It does not add a new independent \(\pm 1\) at each dimension.

A cell \(c=2^v u\) with \(u\) odd displays exactly \(u\bmod 2^s\) when it is read modulo \(2^{v+s}\). Cancelling \(2^v\) is valid: \(2^v u_1\equiv 2^v u_2\pmod{2^{v+s}}\) if and only if \(u_1\equiv u_2\pmod{2^s}\). So the old sign, which is \(u\bmod 4\), appears once the modulus reaches \(2^{v+2}\), and the first new sign, \(u\bmod 8\), appears at \(2^{v+3}\). On the purple layer \(v=1\):

- modulo \(4\) every purple cell is \(2\);
- modulo \(8\) the cells are \(2\) or \(6\), and the units \(1\) with \(5\), and \(3\) with \(7\), are still glued together;
- modulo \(16\) the four residues \(2,6,10,14\) separate the four units.

Raising the modulus reads further digits of the same unit. The odd bin remains the one wrapped sum in \(\mathbb{F}_p\).

On the pure row \(n=2^a\), Kummer's count is \(v_2\binom{2^a}{j}=s_2(j)+s_2(2^a-j)-1\). This equals \(1\) if and only if both \(j\) and \(2^a-j\) are powers of \(2\), hence \(j=2^{a-1}\). One interior cell has carry depth \(1\), the centre. This upgrades the count in §38 from the rows that were inspected to every \(a\ge 1\). The count equals \(2\) if and only if the two popcounts are \(\{1,2\}\), hence \(j=2^{a-2}\) or \(j=3\cdot 2^{a-2}\), for \(a\ge 2\). Exactly two cells have carry depth \(2\).

The centre cell of row \(2^m\) has \(v_2=1\). Its odd part \(u_m\) satisfies

\[
v_2(u_m-u_{m-1})=3m-4
\]

for every \(m\) from \(3\) through \(16\). The higher signs of the centre settle: past row \(2^6\) the unit is constant modulo \(2^{16}\), equal to \(8483\). The two depth-\(2\) cells explain the first correction and no more. Their squares each have valuation \(4\), the two squares are equal, and every other interior square on the row has valuation at least \(6\), so that correction has valuation exactly \(5\). The measured gap \(3m-4\) is the cancellation of this correction against \(1-u+2u^2\). The cancellation is computed through \(m=16\). It is not proved for every \(m\).

The same four power-basis coordinates that hold the fold vector at level \(8\) already contain \(\sqrt 2\). With \(\zeta=\zeta_8\),

\[
\sqrt 2=\zeta-\zeta^3,
\]

because \(\zeta^7=-\zeta^3\) and \(\zeta+\zeta^7=\sqrt 2\). The higher sign's Gauss sum is that vector doubled. The character \(\chi(n)=(2/n)\) has \(\chi(1)=\chi(7)=1\), \(\chi(3)=\chi(5)=-1\), and

\[
\sum_{a\in(\mathbb{Z}/8\mathbb{Z})^\times}\chi(a)\,\zeta^a=2(\zeta-\zeta^3)=2\sqrt 2.
\]

So \(\sqrt 2\) is the chord joining two vertices of the octagon, and the Gauss sum of the new sign is twice that chord.

\(\sqrt p\) lives on the other circle. The discriminant of \(\mathbb{Q}(\zeta_{2^k})\) is a power of \(2\), so the only ramified prime is \(2\). The field \(\mathbb{Q}(\sqrt p)\) ramifies at \(p\). A subfield ramifies only at primes that ramify upstairs, and therefore \(\sqrt p\notin\mathbb{Q}(\zeta_{2^k})\). The Gauss sum \(\sum_{t=0}^{p-1}(t/p)\,\zeta_p^t\) has square \((-1)^{(p-1)/2}p\), in \(\mathbb{Q}(\zeta_p)\). It is not a value of a polynomial in \(\zeta_{2^k}\).

\(\sqrt\pi\) is the archimedean size of a cell, not a factor in either ring. Stirling's formula gives

\[
\binom{2n}{n}\sim\frac{4^n}{\sqrt{\pi n}}.
\]

The ratio of the two sides is \(0.9845, 0.9922, 0.9961\) at \(n=8,16,32\). The ordinary generating function of the central column is \(1/\sqrt{1-4x}\), with branch point at \(x=1/4\). An odd root of unity lies outside that disk. The series there does not evaluate an odd bin. For a random sign string of length \(M\) the root-mean-square of the complex sum is \(\sqrt M\), and the Gaussian approximation has mean \(\sqrt{\pi M}/2\). On the length-\(16\) sheet with mask \(2448\), the eight odd embeddings have magnitudes \(3.13,5.39,2.42,5.06,5.22,4.18,3.41,1.14\), against \(\sqrt{16}=4\). None is \(0\). In \(\mathbb{F}_{97}\) the bins at exponents \(3\) and \(29\) are \(0\). The complex vector misses the origin while the reduction at \(p\) hits it.

Each new address bit doubles the degree \(\varphi(2^{m+1})=2^m\), which is the length of the fold vector. An odd zero is still one linear form on that vector. The Johnson radius at rate \(1/2\), namely \(1-\sqrt{1/2}=1-1/\sqrt 2\), is this same real \(\sqrt 2\) used as a bound on agreement. It is not a cell of the triangle, and it is not an odd bin. The prize is not proved.

## 41. What the classical pages add `[P]`

The square decomposition of the centre is Vandermonde's identity on the diagonal,

\[
\binom{2n}{n}=\sum_{k=0}^{n}\binom{n}{k}^{2}.
\]

That is the sum of squares used in §40. The two cells of carry depth \(2\) and the one cell of carry depth \(1\) are the only squares that meet valuation \(4\) or \(2\). Naming the identity does not raise the computed range of \(v_2(u_m-u_{m-1})=3m-4\).

The alternating sum of row \(n>0\) is \((1-1)^n=0\). The evaluation point is \(-1\), the unique element of order \(2\). That is a structural even zero. An odd root is not a root of \(1-X\).

The sum of row \(n\) is \(2^n\). In the field this is the value of the full-group bin at exponent \(0\), and it is nonzero. A prime row has every interior entry divisible by that prime. The rows that enter a sheet of length \(2^m\) stop at \(2^m-1\). For a prize prime this is below \(p\), so those entries are nonzero in \(\mathbb{F}_p\), and an odd bin is a sum of nonzero cells.

Faulhaber's formula writes \(\sum_{k=1}^{n}k^{p}\) as a polynomial in \(n\) whose coefficients are Bernoulli numbers times binomial coefficients. Stirling numbers of the second kind are the change of basis between that monomial basis and the binomial basis already in use:

\[
i^{m}=\sum_{k}S(m,k)\,k!\,\binom{i}{k},\qquad \sum_{i}\sigma_{i}\,i^{m}=\sum_{k}S(m,k)\,k!\,b_{k}.
\]

The left-hand side is a power sum of the addresses. The odd bin is a power sum of the roots, \(\sum_{i}\sigma_{i}\zeta^{i}=\sum_{k}b_{k}(\zeta-1)^{k}\). Faulhaber's formula inverts the Pascal matrix on the monomials. The binomial transform of §37 multiplies the same shape of matrix by the sign vector. One does not decide the other.

Von Staudt–Clausen says that for even \(m>0\),

\[
B_{m}+\sum_{p-1\mid m}\frac{1}{p}
\]

is an integer. At a \(2\)-power index the primes in that sum are the primes \(p\) for which \(p-1\) is a power of \(2\), the Fermat primes, together with \(2\). The prime \(17\) enters at index \(16\), and \(257\) enters at index \(256\). These are primes at which \(\mathbb{F}_p^\times\) can be a \(2\)-group. They are not the list of primes that divide an odd bin. The prime \(97\), with \(96=2^5\cdot 3\), divides odd bins on \(\mu_{32}\) and is absent from every such denominator.

The same pages locate the remaining constants. The entry \(\binom{n}{2}\) counts the vertices of the \(n\)-cube at Euclidean distance \(\sqrt 2\) from a fixed vertex; the distance is \(\sqrt k\) for the \(k\) entries of the row, and the cell is only the count. Nilakantha's series writes \(\pi\) as an infinite alternating ratio of binomial coefficients, and the ratio of successive row-products tends to \(e\). Both are limits. Extending \(n!\) to \(\Gamma(z+1)\) packages the archimedean growth as \(\sqrt{2\pi z}\,(z/e)^{z}\), so \(\sqrt 2\) and \(\sqrt\pi\) occur together in Stirling's factor and in no finite cell. Reading row \(n\) in radix \(a\) recovers \((1+a)^{n}\) after carries; the mod-\(p\) digits of a row are the carry-free reading. The prize is not proved.

## 42. Cuts in the triangle: one corner per run `[P]`

Let \(\sigma_0,\ldots,\sigma_{M-1}\) be a full sheet and write \(b_r=\sum_{i=r}^{M-1}\sigma_i\binom{i}{r}\). Pascal's rule in the form \(\binom{i}{r}=\binom{i+1}{r+1}-\binom{i}{r+1}\) telescopes, and the coefficients that survive are the places where the sign changes:

\[
b_r=\sigma_{M-1}\binom{M}{r+1}+\sum_{j=r+1}^{M-1}(\sigma_{j-1}-\sigma_j)\binom{j}{r+1}.
\]

A run of constant sign is a triangle, and the hockey-stick identity says that triangle equals its opposite corner on row \(M\). Each sign change is a cut. At a cut, \(\sigma_{j-1}-\sigma_j=\pm 2\), so the cut contributes twice a cell of the next diagonal. A rhombus is the difference of two nested triangles: with no cut inside it, the rhombus equals the difference of its two outer corners; a cut inside it leaves the same double cell. The Star of David equates the greatest common divisors of the two triangles in a hexagon, which balances carries around a cell and does not see these cuts.

Let the runs be intervals \([a_s,a_{s+1})\) with signs \(\varepsilon_s\), so \(\varepsilon_{s+1}=-\varepsilon_s\), \(a_0=0\), \(a_R=M\). At an odd root \(\alpha\), one has \(\alpha^M=-1\) and \(\alpha\neq 1\), and the geometric sum on each run collapses to the two endpoints. The interior endpoints keep a coefficient \(\pm 2\) and the two ends merge through \(\alpha^M=-1\):

\[
(1-\alpha)\sum_{i=0}^{M-1}\sigma_i\alpha^i
=\varepsilon_0+\varepsilon_{R-1}+2\sum_{s=1}^{R-1}\varepsilon_s\alpha^{a_s}.
\]

The right-hand side has one term for each run. Its frequencies on a run of consecutive odd roots are distinct, because the cut positions are distinct modulo \(M\) and the step has order \(M\). A Vandermonde matrix on distinct nodes has full column rank, so the length \(L\) of an odd run satisfies \(L\le R-1\) when \(R\) is odd and \(L\le R-2\) when \(R\) is even. In particular \(R\le 2\) forces \(L=0\): a sheet with at most one sign change has no odd zero, at every odd prime.

The least-bit character \(\sigma_i\mapsto(-1)^i\sigma_i\) complements the set of cuts, replaces \(R\) by \(M+1-R\), and preserves \(L\). Both constraints apply. For \(M\) divisible by \(4\), which is every full sheet of length at least \(4\) on this tower,

\[
L\le\frac{M}{2}-2.
\]

At \(M=4\) the right-hand side is \(0\), and the bound is the whole statement: no full sheet of length \(4\) has an odd zero. At \(M=8\) it allows \(2\); the longest odd run on \(\mu_{16}\) is \(1\) at \(p=17\) and \(0\) at every proper prime. At \(M=16\), \(p=97\), it allows \(6\); the longest odd run that occurs is \(2\), and those strings have between \(7\) and \(10\) runs.

The blank run is at most \(2L+1\le M-3\). For a prize sheet \(M=2^{19}\) this is an odd run of at most \(2^{18}-2\) and a blank run of length at most \(2^{19}-3\), half the tape. The answer-point window has length \(8193\), inside that half. The triangles, the diagonals, and the rhombi see the cuts and not the prime. The prize is not proved.

## 43. Row \(n\) read modulo \(n\) `[P]`

The interior of row \(n\) is entirely \(0\) modulo \(n\) if and only if \(n\) is prime. One direction is the freshman's dream, \((1+X)^p\equiv 1+X^p\). The other: if \(p\) is the least prime divisor of a composite \(n\), then

\[
v_p\binom{n}{p}=v_p(n)-1,
\]

because the numerator \(n(n-1)\cdots(n-p+1)\) meets \(p\) only in the factor \(n\), and \(v_p(p!)=1\). So \(n\) does not divide \(\binom{n}{p}\). Through \(n\le 128\) the blank rows are exactly the primes.

On a power of \(2\) the same reading is a fold. For \(1\le b\le 2^a\),

\[
v_2\binom{2^a}{b}=a-v_2(b),
\]

since \(v_2(2^a-i)=v_2(i)\) for \(1\le i<2^a\), and therefore the product of the \(b-1\) terms below \(2^a\) contributes \(v_2((b-1)!)\). In the expansion \((1+2X+X^2)^{2^{m-1}}=\sum_b\binom{2^{m-1}}{b}(1+X^2)^{2^{m-1}-b}(2X)^b\), every summand with \(b\ge 1\) has \(2\)-valuation

\[
b+(m-1)-v_2(b)=m-1+(b-v_2(b))\ge m,
\]

because \(b\ge 2^{v_2(b)}\ge v_2(b)+1\). Those summands vanish modulo \(2^m\), and what remains is

\[
(1+X)^{2^m}\equiv(1+X^2)^{2^{m-1}}\pmod{2^m}.
\]

Odd places of row \(2^m\) are \(0\) modulo \(2^m\), with valuation exactly \(m\). Even places are row \(2^{m-1}\), reduced modulo \(2^m\). Checked for every entry through row \(256\). The odd bin is not one of these places. It is a signed sum of many rows, read at an odd prime, where \(2^m\) is a unit and this congruence does not apply. Row \(p\) is the first row whose interior is gone, and a sheet of length \(2^m\) stops at row \(2^m-1\), below that prime. The prize is not proved.

## 44. The pattern being sought `[D]`

The binomial triangle has been read modulo \(2\), modulo \(4\), modulo \(8\), modulo the row index, by diagonals, by rhombi, and by sign cuts. Those readings fix the even bins and give \(L\le M/2-2\) for the odd run. The prize asks for a shorter gap.

The row that has to carry the gap is the odd tape. For a sheet \(\sigma_0,\ldots,\sigma_{M-1}\) and a generator \(\omega\) of order \(2M\), set \(\alpha_t=\omega^{j+2t}\) and

\[
H(t,n)=\sum_{i=0}^{n-1}\sigma_i\alpha_t^i\in\mathbb{F}_p.
\]

The horizontal step is one sign. The vertical step is the next odd root. The finished sheet is the rightmost column \(H(t,M)\), and an odd run of length \(L\) is \(L\) consecutive zeros down that column. The even bins are already zero, so a blank run on the full tape is \(2L\) or \(2L+1\) according as the block sits against exponent \(0\).

Every sign string obeys the same rhombus law on this array. The horizontal increments have ratio \(\alpha_{t+1}/\alpha_t=q\), a square of \(\omega\), so

\[
H(t+1,n+1)-H(t+1,n)=q^n\bigl(H(t,n+1)-H(t,n)\bigr).
\]

The law is an identity. It holds whether or not the rightmost column is zero, so a rhombus of states does not force the next odd root to be nonzero. The bound \(L\le M/2-2\) is what the integer triangle can say. At \(M=2^{19}\) that permits an odd run of \(2^{18}-2\). The answer-point window needs the run to stop before \(4096\). The prize is not proved.

## 45. Building from the long row, as a proof `[P]`

The prover starts from the long row. That row is the sheet, read as the coefficient polynomial \(f(X)=\sum_{i=0}^{M-1}\sigma_i X^i\) and evaluated on \(\mu_{2M}\). Degree less than \(M\) on a domain of size \(2M\) is rate \(1/2\). The odd tape is this evaluation at the odd powers. Folding follows the same rule as the reference prover: from the pair \(f(x),f(-x)\) and a challenge \(\gamma\),

\[
f'(x^2)=\frac{f(x)+f(-x)}{2}+\gamma\,\frac{f(x)-f(-x)}{2x}.
\]

One fold lands in a row of half the length. After \(\log_2 M\) folds the row sent in the clear has two entries.

A zero descends for every challenge only when both members of the pair are zero. If \(f(x)=0\) and \(f(-x)\ne 0\), the child is

\[
f'(x^2)=f(-x)\,\frac{x-\gamma}{2x},
\]

so it vanishes for exactly one challenge, \(\gamma=x\). The partner of exponent \(j\) is exponent \(j+M\). A consecutive odd run steps by \(2\). For \(M\ge 4\) the partner is not the next odd root, so the run contains no antipodal pair. The two roots of the run at \(p=97\) on the sheet with mask \(5335\) sit at exponents \(15\) and \(17\); their partners \(31\) and \(1\) evaluate to \(12\) and \(67\), and the two children vanish at two different challenges.

One challenge per layer is one path through the proof. A run of length \(L\) asks for \(L\) different challenges. The two clear entries at the bottom of that path do not store the run. Building upward from those two entries recovers every sheet: each step chooses two half-sheets of signs. The odd run is decided only at the last combination, and the clear row does not constrain it. The prize is not proved.

## 46. Where Hilbert's tiling sits `[P]` the fitting, `[D]` the gap

The long row is tiled by the fold. One upward step cuts it into four quadrants, the parts \(A_0,A_1,A_2,A_3\) of §39, and the next row is those four tiles. The Hilbert curve is the same subdivision drawn so that the path leaves one quadrant where the next quadrant begins. The rotation that makes the edges match is a quarter turn of the fold plane, multiplication by \(\zeta\). Hilbert 90 says every norm-one element of that plane is a ratio \(x/\sigma(x)\): the rotation is the sheet gauge, the ratio of a vector to its half-turn conjugate. The seam where two tiles meet along an edge is one carry. At the bottom of the plane the metric is the Pell form \(X^2-2Y^2\), so \(\sqrt 2\) is the length of that edge, the same chord \(\zeta_8-\zeta_8^3\).

A consecutive odd run does not follow those edges. Inside one tile the partner of a point \(x\) is \(-x\), which is \(M\) steps away in the exponent, and the run steps by \(2\). The tiling pairs antipodes. The run pairs neighbors. The two roots at exponents \(15\) and \(17\) in §45 lie in tiles whose partners are nonzero, so each tile folds to zero for one challenge and the two challenges differ.

In the plane, two polygons of equal area can be cut into the same triangles. That is why a constant-sign triangle equals its opposite corner and a rhombus equals the difference of two corners: once the corners match, the tiling has no second invariant. The odd zero is the sum of those corners at roots of unity, read in \(\mathbb{F}_p\). The prime is outside the tiling. The prize is not proved.

## 47. The odd tiling `[P]` the empty diameter, `[T]` the marks

The odd exponents are a cycle of length \(M\), labelled \(t\in\mathbb{Z}/M\mathbb{Z}\) by the point \(\omega^{1+2t}\). Squaring still has two roots, and both are odd: the partner of \(t\) is \(t+M/2\). The odd tiling is the set of these diameters. A consecutive run steps by \(1\) along the cycle and so crosses from one diameter to the next.

Both ends of a diameter are zero if and only if the even-indexed half-sheet and the odd-indexed half-sheet vanish at the same odd root of the half-domain. A half of length \(4\) has no odd zero at any prime, by the cut bound. A half of length \(8\) has an odd zero only at \(p=17\), and \(32\) does not divide \(16\), so no sheet of length \(16\) lives there. Therefore on every sheet of length \(8\) or \(16\), every diameter carries at most one zero.

On length \(16\), the whole cycle was read at every prime \(97,193,257,353,449,577,641,673\). At \(97\) a sheet has \(0\), \(1\), or \(2\) odd zeros, in counts \(56064\), \(8192\), \(1280\). The circular distance between the two marks is \(1,2,3,5,6,7\), with counts \(192,256,192,192,256,192\), and never \(4\) or \(8\). Distance \(8\) is the empty diameter. At the other seven primes the cycle carries at most one mark. Two adjacent diameters form a plaquette of four points. At \(97\) every subset that does not contain a whole diameter occurs, and no other subset occurs. The prize is not proved.

## 48. Mersenne primes, the triforce, and the \(p\)-force `[P]`

The prize domain is \(\mu_{2^{20}}\subset\mathbb{F}_p^\times\), so the prime satisfies \(p\equiv 1\pmod{2^{20}}\). A Mersenne prime \(p=2^n-1\) has \(p-1=2(2^{n-1}-1)\) with the second factor odd, so the Sylow \(2\)-subgroup of \(\mathbb{F}_p^\times\) has order \(2\). The smooth domain that can live at such a prime sits on the circle, whose order divides \(p+1=2^n\).

The triforce is the mod-\(2\) atom. Rows \(0\) and \(1\) are solid, three cells, and row \(2\) is \(1,0,1\): one downward hole. The Tower of Hanoi graph with \(n\) disks is this atom iterated, three copies of the smaller graph joined at the corners. The shortest path has length \(2^n-1\), from the recurrence \(T(n)=2T(n-1)+1\), and the disk moved at step \(m\) is the ruler \(v_2(m)\). That is the same recursion as the fold, and the same carry count as Kummer. The central move, the largest disk, crosses the unique edge between subcopies. A consecutive odd run steps along a side, not across that edge.

The \(p\)-force is the same atom at an odd prime. Rows \(0\) through \(p-1\) are solid, \(p(p+1)/2\) cells, and row \(p\) opens the holes: it is \(1\), then zeros, then \(1\). The number of nonzero cells in rows \(0\) through \(p^k-1\) is \(\bigl(p(p+1)/2\bigr)^k\). Checked for \(p=2,3,5\) and \(k=1,2\): the counts are \(3,9\), \(6,36\), and \(15,225\). A sheet of length \(2^m\) uses rows below \(2^m\). For a prize prime that is below row \(p\), so the \(p\)-force has not opened. The triforce has. Its holes are the structural even zeros. An odd bin is a sum of cells the triforce still fills. The prize is not proved.

## 49. Winding, the star, and the simplex `[P]`

The odd cycle \(t\mapsto\omega^{1+2t}\), traversed once, is a closed curve. Its argument advances by \(2\pi\), so its winding number about the origin is \(1\). A consecutive run is an arc of that curve. An arc has no winding number. The antipodal step \(t\mapsto t+M/2\) is half a turn along the same curve, the diameter of §47. A regular star \(\{M/d\}\) arises by stepping \(d\) at a time, and its density is the number of turns; the neighbor step \(d=1\) is the convex polygon, density \(1\). At \(p=97\) on length \(16\) the empty distances are \(4\) and \(8\), while distance \(2\), which has the same style of repeated components, is occupied. The density does not select the empty distances.

The Star of David theorem equates the two triangles around a cell:

\[
\gcd\Bigl\{\binom{n-1}{k-1},\binom{n}{k+1},\binom{n+1}{k}\Bigr\}
=\gcd\Bigl\{\binom{n-1}{k},\binom{n}{k-1},\binom{n+1}{k+1}\Bigr\}.
\]

The same two triples have equal products, by writing each binomial in factorials, and the common gcd also equals the gcd of four consecutive entries in the row above. Equal products mean the two triangles carry the same prime exponents, not only the same minimum. The cells are unsigned. A sign cut is invisible to the gcd and to the product.

Pascal's pyramid is the trinomial, three parents per cell, layer sum \(3^n\). The simplex for \(m\) summands has multinomial entries, each the sum of \(m\) parents, and the layer sums to \(m^n\). The four-part fold \((A_0,A_1,A_2,A_3)\) is the case \(m=4\), one dimension past the pyramid. Each face, obtained by dropping one summand, is the simplex of one lower dimension. The odd zero remains the one linear form \(A_0+\omega A_1+\omega^2 A_2+\omega^3 A_3\). Extra parents enlarge the cell. They do not add a second condition. The prize is not proved.

## 50. How the patterns are joined `[P]` the graph, `[D]` the odd run

The Tower of Hanoi graph is the model of the joint. The graph on \(n\) disks is three copies of the graph on \(n-1\) disks, and the only edges between copies are three corner edges, the moves of the largest disk. The shortest path uses \(2^n-1\) moves and skips most of the \(3^n\) states. If moves between the end pegs are forbidden, that corner edge is deleted, the shortest transfer uses every state, and its length is \(3^n-1\). The middle peg holds every disk halfway.

The triforce is the unrestricted joint. Three copies of the smaller triangle meet at corners, and the downward hole is not a passage. Those holes are the structural even zeros. The fold uses the corner edge: it pairs \(x\) with \(-x\), one challenge, one move of the largest disk. A run of \(L\) odd zeros asks for \(L\) such edges, and one path through the proof carries one of them.

The odd tiling is the restricted joint. The diameters are the deleted end-to-end edges. On sheets of length \(8\) and \(16\) a diameter carries at most one zero, so that edge is not available as a pair of marks. What remains is the cycle, step \(1\), and a consecutive run is a walk along it. Deleting the diameters leaves the boundary, whose winding number is still \(1\).

The Star of David is the corner identification. The two triangles around a cell are the two copies that share a vertex, and the theorem says they carry the same prime exponents. The shared vertex has one state.

The \(p\)-force is the puzzle with more pegs. Its subcopies are \(p(p+1)/2\) to a layer, and the rule that joins them optimally is the Frame–Stewart recurrence, known and not proved best once there are four pegs. Inside a sheet the join has not opened: the rows in use lie below \(p\), where the triangle is solid and every small move is legal. The sign cuts are the corner edges that do exist, one per change of sign, and §42 bounds the odd run by the number of those edges. With a sheet of length \(M\) there may be \(M\) of them, and the bound remains \(L\le M/2-2\). The prize is not proved.

## 51. The square-root count sits on the window `[D]`

Let \(N(L)\) be the number of sheets of length \(M\) for which \(L\) given consecutive odd roots are zeros. Writing the conditions with additive characters over \(\mathbb{F}_p\),

\[
N(L)=p^{-L}\sum_{\lambda\in\mathbb{F}_p^L}\prod_{i=0}^{M-1}\Bigl(e(\beta_i(\lambda))+e(-\beta_i(\lambda))\Bigr),
\]

where \(\beta_i(\lambda)=\sum_{t<L}\lambda_t\alpha_t^i\). The term \(\lambda=0\) is \(2^M/p^L\). For \(\lambda\neq 0\) the sequence \(\beta_i\) is a nontrivial linear combination of \(L\) geometric progressions, so it vanishes for at most \(L-1\) indices. Every other factor has absolute value strictly less than \(2\).

The main term alone is \(<1\) when \(L>M/\log_2 p\). At the prize, \(M=2^{19}\) and \(\log_2 p\approx 256\), so this threshold is \(L\approx 2048\), a blank run of about \(4097\). The answer-point window has length \(8193\), which asks for \(L=4096\). Replacing \(p^L\) by \(p^{L/2}\) moves the threshold to \(L=4096\): the exponent of \(2\) in \(2^M/p^{L/2}\) is \(0\) at \(L=4096\) and \(-128\) at \(L=4097\). A square-root bound on \(N(L)\) therefore meets the window and the budget \(2^{-128}\) at the same place. The cut bound \(L\le M/2-2\) is the estimate with no cancellation. The character sum is where a cancellation would have to be proved. It applies to full sheets. The prize is not proved.

## 52. The same sum, read as a winding `[P]` the mean, `[T]` the products

Each factor in §51 is a chord of the unit circle,

\[
e(\beta)+e(-\beta)=2\cos\frac{2\pi\beta}{p}.
\]

Its logarithm averages to zero over a full turn:

\[
\frac1\pi\int_0^\pi\log\bigl|2\cos\theta\bigr|\,d\theta=0.
\]

So the geometric mean of the chord length is \(1\), not \(2\). A frequency whose phase \(\beta_i\) winds contributes a product near \(1\), while \(2^M\) is the contribution of the frequency that does not move.

On \(\mathbb{F}_{97}\), sheet length \(16\), one odd root, every one of the \(96\) nonzero frequencies has geometric mean of the chord length between \(0.870\) and \(1.156\). The products themselves have median \(0.902\) and maximum \(10.2\), against \(2^{16}=65536\). For two consecutive odd roots the largest product is \(6110\), still below \(2^{16}\) and above \(2^{8}=256\). The character sum is exactly \(32\) sheets, against the main term \(2^{16}/97^2\approx 6.97\). The nonzero frequencies line up enough to raise \(7\) to \(32\). They do not line up enough to approach \(2^{16}\).

The lift of the phase through the covering \(\mathbb{R}\to S^1\) is the winding number of §49, now taken on the phases \(\beta_i\) rather than on the odd cycle. The odd cycle winds once. These phases wind once per turn of \(\beta\), and the mean above says each such turn multiplies the count by \(1\). A bound on the frequencies that refuse to wind is a bound on \(N(L)\). The prize is not proved.

## 53. The next prime, \(193\) `[T]`

\(193\) is the next prime after \(97\) for which \(32\) divides \(p-1\). It is not a Fermat prime: \(193-1=64\cdot 3\). The same sheet length \(16\) gives the following.

For one odd root, the \(192\) nonzero frequencies have geometric mean of the chord length between \(0.662\) and \(1.390\), median \(1.087\). The products have median \(3.78\) and maximum \(194\), against \(2^{16}=65536\). The character sum is exactly \(288\) sheets. The main term is \(2^{16}/193\approx 339.6\). The moving phases pull the count down.

For two consecutive odd roots the largest product is \(4385\), again below \(2^{16}\). The main term is \(2^{16}/193^2\approx 1.76\), and the character sum is \(0\): the moving phases cancel the standing term. The exact count of sheets is \(0\). Three consecutive odd roots are likewise \(0\), against a main term \(0.009\).

At \(97\), one root is \(672\) sheets against \(2^{16}/97\approx 675.6\), and two consecutive roots are \(32\) against \(6.97\): there the phases raise the count. At \(193\) they lower it, and for two roots they remove it. The prize is not proved.

## 54. The pencil on the odd cycle `[T]`

A line \(F_1+\gamma F_2\) puts two field elements at each odd root, the evaluations of the two sheets. The value of the line is the linear form \(A_t+\gamma B_t\). One \(\gamma\) kills two consecutive roots if and only if the two points \((A_t,B_t)\) and \((A_{t+1},B_{t+1})\) lie on the same line through the origin, that is, the Wronskian \(A_t B_{t+1}-A_{t+1}B_t\) vanishes and the common slope is finite.

On every pair of sheets of length \(8\), at \(p=193\) and at \(p=97\), the common slope has run \(1\), \(2\), or \(8\). The run is \(8\) for exactly \(512\) pairs, and those are the pairs of sheets that are equal or negatives: the line is the zero word, with \(\gamma=\mp 1\). Every other repeated slope covers exactly one edge of the cycle. There are \(2560\) such pairs at \(193\) and \(5504\) at \(97\). No three consecutive odd roots share a slope.

In the character sum the second sheet multiplies in a second chord. With \(A_t=\sum_i\sigma_i\alpha_t^i\) and \(B_t=\sum_i\tau_i\alpha_t^i\), the frequency \(\lambda\) contributes
\[
\prod_i\Bigl(2\cos\frac{2\pi\beta_i}{p}\Bigr)\Bigl(2\cos\frac{2\pi\gamma\beta_i}{p}\Bigr),
\]
the same phase read twice, once at scale \(1\) and once at scale \(\gamma\). The prize is not proved.

## 55. The minimal pencil, and the induction that stops `[P]` / `[T]`

The smallest line is two sheets of length \(M\), and the odd roots are the roots of \(X^M+1\).

For \(M=2\) the cycle has two points. Vanishing at both means the line is divisible by \(X^2+1\) and has degree less than \(2\), so it is the zero word.

For \(M=4\), vanishing at three of the four roots means the line is
\[
h=c\,(X^3+\rho X^2+\rho^2 X+\rho^3)=c\frac{X^4+1}{X-\rho},
\]
with \(\rho^4=-1\) the root that was spared. The four coefficients \(c,c\rho,c\rho^2,c\rho^3\) are distinct. A coefficient of a pencil of two \(\pm 1\) sheets lies in the four-element set \(\{\pm 1\pm\gamma\}\), or in a two-element set if \(\gamma=\pm 1\). Four distinct values would have to be the whole set \(\{\pm 1\pm\gamma\}\), whose sum is \(0\). The geometric sum is \(c(1+\rho+\rho^2+\rho^3)=-2c/(\rho-1)\neq 0\) in odd characteristic. So a nonzero line on length \(4\) vanishes at most twice in a row on the odd cycle.

For every \(M>4\) the same shape gives a weaker bound that does travel up. Vanishing at \(M-1\) odd roots forces \(M\) distinct coefficients \(c\rho^k\), and only four values are allowed, so a nonzero line always misses at least two odd roots. At sheet length \(2^{19}\) that is an odd run of at most \(2^{19}-2\).

The sharp bound does not travel. On length \(8\), every pair of sheets at \(p=97\) and at \(p=193\) has common-slope run \(1\), \(2\), or \(8\), and \(8\) only for the zero word. On length \(16\) the bound \(2\) is false: at \(p=193\) the sheets `-+++++--+-+-+---` and `+-++++--+++---+` share the slope \(103\) on three consecutive odd roots, and at \(p=97\) a run of four occurs. The induction of "at most two" stops before the prize. The prize is not proved.

## 56. The plane of the pencil, and the pyramid that collapses onto it `[P]`

Since \(193\equiv 1\pmod 4\), the plane \(\mathbb{F}_{193}^2\) is the field \(\mathbb{F}_{193}(i)\). At each odd root the two sheets are one complex number \(F_1+i F_2\). The slope \(\gamma\) is constant precisely when these numbers lie on the line \(\mathbb{F}_p\cdot(-\gamma+i)\). On the length-\(16\) witness the slope \(103\) occurs at exponents \(27,29,31\), and also once at exponent \(3\), off the run. The three points of the run are three points of that one complex line. Two of them happen to be the same point \((118,160)\); among thirty runs of length at least \(3\) found by sampling, twenty-nine consist of distinct points. The repeated point is special to the witness.

Pascal's pyramid is the free trinomial, three parents at each cell. Setting the ratio of two of the parents equal to \(\gamma\) sums the third direction away and leaves a binomial row, the line \(F_1+\gamma F_2\). The odd zero is a zero of that collapsed row. The length-\(4\) prohibition is this collapse in numbers: the spared-root quotient has four distinct geometric coefficients, and the collapsed alphabet \(\{\pm 1\pm\gamma\}\) cannot hold them. Keeping the third parent would keep the multinomial cell, which is not the pencil. The prize is not proved.

## 57. The path integral, and what Wick rotation keeps `[P]` the identity, `[T]` the loss

The count of sheets is already a path integral. A path is a sign string \(\sigma\), the action is \(S(\sigma,\lambda)=\sum_i\sigma_i\beta_i(\lambda)\), and

\[
N(L)=p^{-L}\sum_{\lambda}\sum_{\sigma}\exp\Bigl(\frac{2\pi i}{p}S(\sigma,\lambda)\Bigr).
\]

The action is a sum of one term per sign, so the integral over paths factors into the product of chords in §51.

Wick rotation replaces the oscillatory weight \(\exp(i\theta)\) by a real weight. On each chord that real weight is the modulus \(\lvert 2\cos(2\pi\beta/p)\rvert\). The integral becomes a sum of positive terms. At \(p=193\), sheet length \(16\), two consecutive odd roots, the main term is \(1.76\) and the oscillatory sum is \(0\). The sum of the moduli is \(46.9\). The rotation keeps a positive quantity of size \(47\) and removes the cancellation that brought the count from \(1.76\) down to \(0\).

The same rotation, in the fold plane, replaces the circle \(X^2+Y^2\) by the hyperbola \(X^2-2Y^2\). That is the Pell form already attached to the bottom edge. It bounds archimedean size. The zero in \(\mathbb{F}_p\) is a cancellation on the circle, which the hyperbola does not record. The prize is not proved.

## 58. The rotation that sees the value `[P]`

A quarter turn in the fold plane, multiplication by \(\zeta\) or by \(i\), moves the root and preserves the 2-power circle. Wick rotation turns that circle into the Pell hyperbola. Neither asks whether a sum of nonzero cells is the zero element of \(\mathbb{F}_p\).

The indicator of that zero is the average over the value circle,

\[
1_{x=0}=\frac1p\sum_{\lambda\in\mathbb{F}_p}e(\lambda x).
\]

The summand \(e(\lambda x)=\exp(2\pi i\lambda x/p)\) is a rotation of the value, through an angle proportional to \(\lambda x\). The frequency \(\lambda\) is a new axis. Stacked over the binomial row, or over a layer of the pyramid, it makes one copy of that layer for each \(\lambda\in\mathbb{F}_p\). The copy \(\lambda=0\) is the plain count \(2^M/p^L\). Every other copy is the same layer with the cell of value \(v\) weighted by \(e(\lambda v)\).

Below row \(p\) the pyramid is solid: every multinomial cell in a sheet's range is nonzero in \(\mathbb{F}_p\). The holes of the \(p\)-force open at row \(p\), one full turn up that axis in the row index, and a sheet of length \(2^{20}\) stops before they open. The prize zero is not one of those holes. It is the sum along the frequency axis. At \(p=193\), two consecutive odd roots, the plain layer contributes \(1.76\) and the sum of all the layers is \(0\). The modulus of each layer, which is the Wick reading, adds to \(46.9\). The rotation that sees the cancellation is the one along \(\lambda\), and it has to be summed, not taken in absolute value. The prize is not proved.

## 59. What functional integration can evaluate `[P]`

A functional integral is an integral over a space of functions. The sign string is a function \(i\mapsto\sigma_i\) on a finite set, so the integral over paths is a finite sum, and the product measure \(\prod_i d\sigma_i\) is exactly the sum over \(\{\pm 1\}^M\). The action is a sum of one term per site, so the integral factors. That factoring is the product of chords. It is the step the general theory says can be done in closed form, and here it is exact.

The constraint that \(L\) odd roots vanish is the functional delta of the same calculus,
\[
1_{x=0}=\frac1p\sum_{\lambda}e(\lambda x),
\]
already used as the frequency axis. Inserting it and summing the signs leaves an ordinary sum over \(\lambda\in\mathbb{F}_p^L\), a region of dimension \(L\), not a space of functions.

The Gaussian evaluation on that page needs a quadratic action \(\frac12 fKf\). The sign action is linear, with the constraint \(\sigma_i^2=1\). Softening the constraint to a Gaussian of covariance \(K\) replaces the sum over signs by \((\det K)^{-1/2}\) times a source term. For \(L\) constraints the determinant is taken on an \(L\times L\) Gram matrix of the geometric columns \(\alpha_t^i\). Its square root is the factor \(p^{L/2}\) of §51. At the prize that factor meets the window \(8193\) and the budget \(2^{-128}\) at \(L=4097\). The Gaussian approximation is the square-root bound. The error of replacing \(\sigma_i^2=1\) by a Gaussian is the part still open. Grassmann variables would give a determinant rather than its square root, one power of \(p\) further, and they square to zero rather than to one. The prize is not proved.

## 60. The four triangles `[P]`

Four groups appear, and each has a triangle of its own.

The triangle of \(\mu_{2^m}\) is the dyadic one. A cell is a binomial coefficient read on a row of length a power of \(2\). Two parents, the butterfly. On row \(2^m\) the odd places are \(0\) modulo \(2^m\) and the even places repeat the previous row. Its holes are the triforce holes, and they are the structural even zeros of a full sheet. The odd cycle is the coset this triangle does not fill.

The triangle of \(\mathbb{F}_2\) is that same figure read as bits. Here \(-1=1\), so a sign is not a cell. Two parents add by XOR. A carry is invisible. This is the mod-\(2\) shadow of the \(\mu\) triangle, not a triangle inside \(\mathbb{F}_p\): the prize prime is odd, so \(\mathbb{F}_p\) does not contain \(\mathbb{F}_2\).

The triangle of \(\mathbb{F}_p\) is Pascal's triangle modulo \(p\). Rows \(0\) through \(p-1\) are solid. Row \(p\) is where the \(p\)-force opens. A sheet of length \(2^{20}\) uses rows below \(2^{20}\), and for a prize prime that is below row \(p\), so every cell the sheet touches is nonzero. The dual of this additive group is the frequency axis \(\lambda\). Stacking one copy of the triangle for each \(\lambda\) makes the \(p\)-direction. The copy \(\lambda=0\) counts. The other copies weight a cell of value \(v\) by \(e(\lambda v)\). The prize zero is the sum of that stack.

The triangle of \(\mathbb{F}_p^\times\) appears after the discrete logarithm, which turns multiplication into addition on \(\mathbb{Z}/(p-1)\mathbb{Z}\). Then \(p-1=2^v\cdot m\) with \(m\) odd, and the Chinese remainder theorem splits the triangle into the \(\mu_{2^v}\) triangle and the triangle modulo \(m\). On the odd triangle squaring is invertible, so a fold has nothing to carry. A character of \(\mathbb{F}_p^\times\) is a character of \(\mu\) times a character of the odd part, and the odd part does not move an odd bin.

The four triangles meet along edges. \(\mu\) supplies the addresses, \(\mathbb{F}_2\) the parity of those addresses, \(\mathbb{F}_p\) the values, and \(\mathbb{F}_p^\times\) the split of the exponent into a \(2\)-power and an odd part. No one of them has the prize zero as a cell. The prize is not proved.

## 61. The Schrödinger picture of the same sum `[P]`

The references for the Schrödinger picture are textbooks: Cohen-Tannoudji, Diu and Laloë; Messiah; Merzbacher; Landau and Lifshitz; Shankar; Sakurai. They record one fact in three frames. The state may move and the observable stay fixed, or the state stay fixed and the observable move, or both move. The three agree on matrix elements. Passage from the first frame to the second is an active transformation against a passive one.

On the odd cycle the state is the Horner accumulator. One sign updates it by
\[
s\leftarrow \alpha s+\sigma,
\]
and the observable is the question \(s=0\) at the last sign. That is the Schrödinger frame: the test is fixed, the vector in \(\mathbb{F}_p^L\) moves. The same number read as \(\sum_i\sigma_i\alpha^i\) holds the signs still and lets the monomial \(\alpha^i\) move. That is the Heisenberg frame. For \(L\) roots the step on the vector is diagonal, with entries \(\alpha_t\), plus a source proportional to \(\sigma\). The \(\alpha_t\) commute, so the exponential of one step needs no time ordering.

Time ordering appears at the fold. The two halves are operators that do not pass through each other: a zero of the sum \(A+\alpha B\) is not a zero of either half, and the length does not drop by one when the sheet is doubled. A character \(\prod_b(1+\varepsilon_b X^{2^b})\) is a stationary state. At an odd root every factor is nonzero, so the state only acquires a phase and never lands on \(0\). An odd zero is a superposition of several of these stationary states. The frequency sum along \(\lambda\) is still required to see that landing. The prize is not proved.

## 62. The same problem as a run of minors `[P]`

Let \(A_s\) and \(B_s\) be the two power sums of \(F_1\) and \(F_2\) along a window, \(s=0,1,\ldots,a-1\). The line \(F_1+\gamma F_2\) vanishes on that window for a single \(\gamma\) if and only if every consecutive minor vanishes,
\[
A_s B_{s+1}-A_{s+1}B_s=0,
\]
and the common slope is finite. The character sum of §51 counts these pairs \((A,B)\). The minor erases \(\gamma\).

On length \(4\) the three minors of a nonzero line cannot vanish together: three vanishing minors mean three roots of \(X^4+1\), and §55 shows the resulting coefficients do not lie in \(\{\pm 1\pm\gamma\}\). On length \(16\) at \(p=193\) the sheets of §55 make three consecutive minors vanish, with slope \(103\). The prize asks for \(8192\) consecutive minors, over every pair of words, and for the number of such pairs to be at most \(2^{-128}|\mathbb{F}|\). The prize is not proved.

