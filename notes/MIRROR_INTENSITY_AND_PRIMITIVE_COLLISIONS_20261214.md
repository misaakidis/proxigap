# Mirror intensity, octave folds and primitive collisions

Exploratory research note, 2026-12-14. Continues the [smooth-domain reductions](SMOOTH_DOMAIN_CLOSING_REDUCTIONS_20261214.md) and [odd-coordinate fold](ODD_COORDINATE_FOURIER_FOLD_20261214.md). The prize is open.

**[D] Main result.** For the exceptional orbit \(\beta^{256}=-1\), the fibre bound follows if the total weight of **primitive** ordered balanced intensity relations is below \(2.4453\). Sections 4–7 derive this conditional result. The activity bound is open. Ordinary poles also require a separate argument. The finite checks below used exploratory scratch programs. The enumeration rules and inputs are included for reproduction.

## 1. Geometry of the target and a standing-wave bound

**[P]** Work at the BLS12-381 scalar prime
\(r=52435875175126190479447740508185965837690552500527637822603658699938581184513\).
Write \(b=7^{(r-1)/512}\), \(w=b^2\), \(\Omega=\langle w\rangle\), and take \(\beta\ne0\) outside \(\Omega\). For 128-subsets \(U\), let
\[
 C(U)=\prod_{y\in U}y,\quad P_\beta(U)=\prod_{y\in U}(\beta-y),
 \quad F=\#\{U:C(U)=c,\ P_\beta(U)=g\}.
\]
The target is \(F<B=r2^{-128}\). In spin coordinates \(2\,1_U-1\), the inner product at swap distance \(s=|U\setminus V|\) is \(256-4s\).

Here is a strengthening of the Johnson-ball bound in the earlier note. On the Boolean cube take a radial function with
\[
 a_0=1,\quad a_1=\lambda/256,\qquad
 (256-i)a_{i+1}=\lambda a_i-ia_{i-1}.
\]
Set all terms from the first nonpositive term onward to zero. Cube adjacency \(A\) satisfies \(Aa\ge\lambda a\), including at the cutoff. For the unnormalized Walsh transform put
\[
 K(x)=(256-2|x|-h)\widehat a(x)^2,\quad h<\lambda.
\]
Then \(\widehat K=2^{256}((A-hI)a)*a\ge0\), where convolution uses counting measure. Its constant Fourier coefficient divided by \(2^{256}\) is at least \((\lambda-h)\|a\|_2^2\). If classes have size at most \(L\), write \(R\) for the sum of positive parts of \(K(U\triangle V)\) over ordered cross-class pairs. Fourier positivity and \(K(x)\le K(0)\) give
\[
 (\lambda-h)\|a\|_2^2 F^2\le L(256-h)\|a\|_1^2 F+R.
\]
Only \(s<(256-h)/4\) contributes to \(R\).

**[T]** With \(R=0\), the following are sufficient cutoffs. Compute \(\|a\|_p^p=\sum_i\binom{256}i a_i^p\) by the rational recurrence. Log bounds are rounded upward.

| \(\log_2 L\) | \(h,\lambda\) | Last positive radius of \(a\) | Last swap distance to exclude | Upper bound on \(\log_2 F\) |
|---:|---:|---:|---:|---:|
|0|140,142|27|28|123.55|
|10|132,134|25|30|124.65|
|20|124,125|22|32|126.03|
|32|112,114|18|35|125.57|

## 2. The antipodal fold and its failure mode

**[P]** Fold by \(y\mapsto y^2,\ \beta\mapsto\beta^2\), keeping multiplicities. At a pair with occupations \(m_+,m_-\), the Haar coordinates are \(s=m_++m_-\), \(d=m_+-m_-\). Then \(s^2+d^2=2(m_+^2+m_-^2)\) and
\[
 P_\beta^2=\prod_{\{y,-y\}}(\beta^2-y^2)^s
       \left(\frac{\beta-y}{\beta+y}\right)^d.
\]
After \(k\) squarings with block size \(D=2^k\), the charge is \(c^D\). For \(M=256/D\), count profiles by extracting the coefficient of \(t^{128}\) in
\[
 \prod_{j=0}^{M-1}\sum_{i=0}^D t^i x^{ij}\pmod{x^M-1}.
\]
**[T]** Maximizing over folded charges gives log base two counts \(137.774,91.236,55.767,31.251,15.483,6.022\) for \(D=4,8,16,32,64,128\). At \(D=8\) the maximum is 2916722097848158179793988765.

**[P]** For disjoint equal-charge swaps \(A,B'\) of length \(s\), the comparison \(Q=(P_X(A)-P_X(B'))/X\) has degree at most \(s-2\). Persistence at every point of \(\beta\mu_D\) implies \(X^D-\beta^D\mid Q\), hence \(s\ge D+2\). At \(D=2\), both the even and odd parts in \(Q(X)=E(X^2)+XO(X^2)\) vanish at \(\beta^2\). This forces resultant divisibility at the selected prime when the resultant is nonzero. Equality of folded products alone at larger \(D\) is weaker than full orbit persistence.

**[T]** On \(\mu_{16}\), enumerate all 12,870 midpoint sets, group by charge and shifted product, then compare products at block sizes \(1,2,4,8\) within each group. At the scalar prime use the pole of the triples with indices \((0,2,9),(5,8,14)\) in powers of \(5^{(r-1)/16}\). At 12289 use generator \(11^{768}\). A one marks equality.

| Pole | 1000 | 1001 | 1011 | Other |
|---|---:|---:|---:|---:|
| Scalar triple |1440|1582|1258|0|
| 12169 over 12289 |1446|1598|1258|0|
| 1026 over 12289 |134|38|26|0|

Every return here matched identical folded occupations. Over all 98 rotation classes of scalar-prime 16-gon triple poles, the first occupation profile distinguished every member of each fibre. For a separate control using the same triple indices in powers of \(w^{16}\), both octagons separately had injective fixed-size product maps, yet fixing their sizes, total charge and joint output gave 40 fibres of size four. Local multiplicities cannot simply be multiplied.

**[T]** At 256, factoring the comparison polynomials of disjoint equal-size subsets of \(\mu_8\) and grouping roots by \(\beta^{256}\) gives 46 admissible rotation classes with internal octagon collisions, two with local charge preserved. Each class has only one value of \(\beta^8\) among those roots, hence at most one affected octagon per pole. Maximum local multiplicities were three and two respectively.

For octagon-profile-preserving triple swaps normalize one vertex to 1. Take exponents \(A=(0,j,k)\), \(0<j<k<256\), and \(B'=(32t,j+32u,k-32(t+u))\) modulo 256 for \(1\le t,u\le7\). Require six distinct sites. Solve \(\beta=\Delta e_2/\Delta e_1\) where the denominator is nonzero. Rotate back, deduplicate unordered swaps and group by pole. At most ten swaps occur together, touching at most five octagons. Thus each component generated by these moves has at most \(2^{10}\) vertices by projecting its affine span onto independent indicator coordinates.

**[X]** A uniform \(2^{35}\) cap within one three-fold profile would suffice, but is false. For four-site flips \(A\leftrightarrow -A\), the pole equation is \(\beta^2=-e_3(A)/e_1(A)\). **[T]** Normalize one site to 1 and take three different remaining antipodal pairs with either sign, giving \(8\binom{127}3=2667000\) tests. Keep nonzero square values \(t=\beta^2\) with \(t^{128}\ne1\). Group by \(t^{128}\) and divide counts by four for the normalized site. Multiplicities \(1,2,3,4,5,6,7,4032\) occur on \(300182,6546,4992,178,74,32,6,1\) pole orbits respectively.

**[P]** The exceptional orbit is \(\beta^{256}=-1\). Partition into 64 quartets \(\{\pm y,\pm\beta^2/y\}\). Choose \(\{y,-\beta^2/y\}\) or its negative. Each switch preserves charge and antipodal occupation and negates the shifted product. Even parity gives \(2^{63}\) members in one fibre with identical profiles at every positive fold. Switching two quartets accounts for \(2\binom{64}2=4032\) unordered flip equations.

## 3. Mirror intensity and octave geometry

**[P]** Rotate to \(\beta=b\). The involution \(y\mapsto b^2/y\) pairs all sites. Its invariant is
\[
 T(y)=\frac{(b-y)^2}{y},\qquad
 q(y)=-T(y)/b=2-u-u^{-1},\quad u=y/b.
\]
On the complex circle this is squared chord length \(4\sin^2(\theta/2)\) for \(u=e^{i\theta}\). In either field
\[
 q(-y)=4-q(y),\quad q(y)q(-y)=2-u^2-u^{-2}.
\]
The two children of intensity \(a\) are \(2\pm\sqrt{4-a}\). For \(P_0=X-2,\ P_{k+1}=P_k^2-2\), the roots of \(P_7\) are the 128 intensities. Their product is 2. Equivalently, \(1-z^{2^k}=(1-z)\prod_{i<k}(1+z^{2^i})\). In the complex model
\[
 \log q(\theta)=-2\sum_{n\ge1}\cos(n\theta)/n,\qquad 0<\theta<2\pi.
\]
Even frequencies descend to half the log intensity at the doubled angle. The odd frequencies supply the relative mode.

Choose representatives \(y_j=w^{2j}\), \(0\le j<128\), and put \(T_j=T(y_j)\). An occupation \(m_j\in\{0,1,2\}\) has \(v_j=m_j-1\) and
\[
 \sum_j v_j=0,\qquad \prod_j T_j^{v_j}=h=\frac{g^2}{c\prod_j T_j}.
\]
A singleton orientation switch multiplies the shifted product by \(-b/y_j=b^{257-4j}\). A fixed profile has at most the largest coefficient of \(\prod_j(1+X^{257-4j})\) modulo \(X^{512}-1\), since adding switches convolves with nonnegative factors containing a constant term. **[T]** Iterating the cyclic shift-and-add gives \(2^{119}+72057594071483402\), so 231 compatible profiles would suffice.

## 4. The central energy at one prime

**[P]** Define
\[
 W(h)=\sum_{\substack{v\in\{-1,0,1\}^{128}\\\sum v_j=0,\ \prod T_j^{v_j}=h}}2^{-\|v\|_1}.
\]
Each profile with \(m\) singleton sites carries weight \(2^{m-128}\). It has \(2^m\) orientations before imposing the phase. For \(N_k(g)\) counting \(k\)-subsets of intensity indices with product \(g\), expanding ordered pairs gives
\[
 W(h)=2^{-128}\sum_{k,g}N_k(g)N_k(hg)\le W(1)=:E.
\]
Indeed each zero coordinate of a difference permits two common bits. Cauchy–Schwarz gives the inequality. Equivalently, with \(\phi_j=\arg\chi(T_j)\),
\[
 E=\mathbb E_{\chi}\int_0^{2\pi}\prod_j(1+\cos(\theta+\phi_j))\,\frac{d\theta}{2\pi}
 =1+\sum_{s=1}^{64}M_s4^{-s},
\]
where \(M_s\) counts ordered disjoint balanced equal-product swaps of size \(s\). The integral imposes equal size and character averaging imposes equal product. This is a finite Riesz product calculation.

## 5. A phase bound and a packing certificate

**[T]** All \(\binom{131}4=11716640\) four-factor products with repetition are distinct up to sign. For reproduction form the sorted-index pairs \(i\le j\), combine with \(k\le l\) where \(k\ge j\), and reduce the product to \(x\in[1,r-1]\). Even the low 64 bits of \(\min(x,r-x)\) have no duplicates. Thus \(T_j^2\) is multiplicatively \(B_4\). Padding proves the shorter exclusions, so \(M_1=\cdots=M_4=0\).

**[P]** Fix the \(m\) singleton sites. Among the other \(2k=128-m\) sites, the \(k\) doubled sites have prescribed product of squared intensities. Two choices differ by at least five exchanges. Their shadows of size \(k-4\) are disjoint. Thus for \(k\ge4\) the weight at this fixed singleton support is at most
\[
 w_m=\frac{\binom{2k}{k-4}}{2^{2k}\binom{k}4}.
\]

The phase probability is the maximum fraction of subsets of the singleton exponents \(a_j=257-4j\bmod512\) giving the same sum. The exponents are distinct and all \(1\bmod4\), so equal sums force equal sizes modulo four. Adding independent choices can only decrease the maximum.

- At \(m=0,2\) the bounds are \(1,1/4\).
- At four sites the bound is \(1/16\) except for a zero total or equal disjoint pair sums, when it is \(2/16\). **[T]** There are 335328 exceptional supports. For each distinct triple \(i,j,k\) complete by \(i+j-k,i+k-j,j+k-i,1-i-j-k\bmod128\) and deduplicate four-element sets.
- At six sites, sizes 0 and 4 together give at most three choices. Four would require three complementary pairs of equal sum \(s\) and total \(3s=s\), impossible since \(s=2\bmod4\). Complementation handles sizes 2 and 6. Sizes 1 and 5 together give at most two. Equal-sum triples share at most one site and each site occurs at most twice. Four triples force every site to occur twice and each pair of triples to meet once. Label them \(abc,ade,fbe,fdc\). Equating sums gives \(2(b-d)=0\bmod512\), and similarly for the other opposite pairs. Thus four choices require three antipodal exponent pairs. There are \(\binom{64}3\) such supports. Else the bound is \(3/64\).
- With at least eight sites one can select six that are not a union of antipodal pairs by retaining one site and omitting its opposite. The \(3/64\) bound follows.

**[P]** Combining the estimates above gives
\[
 64F/2^{128}\le3E+\epsilon,\qquad
 \epsilon=61w_0+13\binom{128}2w_2+
 \left(\binom{128}4+4\cdot335328\right)w_4+\binom{64}3 w_6.
\]
Here \(\epsilon<1.205752\) by rational arithmetic. Consequently **\(E<9.2587\) suffices** since \(3(9.2587)+1.205752<64r/2^{256}\). This supersedes the earlier sufficient bounds 3.61014 and 9.25.

## 6. Two tests of harmonic separation

### Galois orbit versus one observation

**[T]** For \(M=8,16,\ldots,512\) doubling each time, let \(n=M/4,\ z=b^{512/M}\) and order the intensities as \(q_i=2-z^{5^i}-z^{-5^i}\) for \(0\le i<n\). For \(\ell=11,19\) encode \(q_i^{(r-1)/\ell}=(7^{(r-1)/\ell})^{a_i}\) by a lookup table. At every octave,
\[
 \gcd_{\mathbb F_\ell[X]}\left(\sum_i a_iX^i,X^n-1\right)=1.
\]
For comparison the gcd modulo 3 is \(X+1\) at every octave. At \(n=128,\ell=11\) the inverse starts with coefficients \(0,2,7,9,1,4,7,2,8,10,10,1\). A balanced nonzero ternary relation vector gives at least four nonzero cyclic character responses. To check, normalize one nonzero response to 1 at position zero. Balance forces the sum to zero. For two positions test 127 placements with remaining value \(-1\). For three test \(9\binom{127}2=72009\) choices. Multiplying by the inverse modulo \(X^{128}-1\) always produces at least two distinct nonzero values up to sign, impossible for scaled ternary input.

**[P]** This certifies multiplicative independence in characteristic zero. A relation among the positive real cyclotomic intensities holds under every conjugation \(\zeta\mapsto\zeta^{5^j}\). Reducing all translates at the chosen prime and applying the order-11 character gives cyclic correlation zero. The gcd certificate forces all integer exponents divisible by 11. Positivity lets us divide the exponents by 11 and repeat indefinitely. A relation observed only modulo one prime need not hold at its conjugates.

### Two Walsh folds

**[T]** Start with \(v_j=2-b^{2j+1}-b^{-(2j+1)}\) in angle order. On a list of length \(2n\), define
\[
 (L_e v)_j=v_jv_{2n-1-j}^{\,e},\quad 0\le j<n,\quad e=\pm1.
\]
For all four choices of \(e,f\), the 32 entries of \(L_f L_e v\) have no nonzero ternary product relation even up to sign. The four sign patterns on each ordered quartet are the rows of a Walsh matrix \(H_4\), with \(H_4^2=4I\) in standard symmetric ordering. The all-plus channel is the ordinary twice-folded spectrum. Its central energy is exactly one.

For each channel split into halves of 16. Enumerate all \(3^{16}=43046721\) signed products per half by multiplying two lists for eight sites each. Compare sorted low-64-bit tags of \(\min(x,r-x)\). Inversion is covered by negating the exponents in one half. The intersection contained only tag 1, once on each side, accounted for by the empty relation. A tag collision could require an exact follow-up, but distinct tags exclude equality. This covers \(3^{32}\) vectors per channel.

**[X]** Separate channel independence plus the four-factor certificate does not imply full independence. **[T]** Take \(p=2930561,\ z=2435252\) of order 64, and \(q_j=2-z^{2j+1}-z^{-(2j+1)}\) for \(0\le j<16\) modulo \(p\). All four channels pass the signed test and all four-factor multiset products are distinct up to sign. Yet
\[
 q_1q_3q_5q_9q_{12}=q_0q_7q_{11}q_{13}q_{14}=162118.
\]
Enumerating disjoint equal-product pairs of equal size through eight gives only this unordered pair. Hence \(E=1+2/4^5=1.001953125\). A mixed collision is compatible with very low energy.

## 7. Primitive collisions and a deletion induction

**[P]** Call an ordered disjoint equal-product balanced relation \(P=(A,B')\) primitive if it is nonempty and contains no proper nonempty balanced subrelation with the same orientation. Write \(s(P)=|A|=|B'|\), \(D(P)=A\cup B'\), \(u(P)=4^{-s(P)}\), and \(\mathcal A=\sum_P u(P)\) over ordered primitive relations. For a set of indices \(S\), let \(Z(S)\) sum products of weights over unordered collections of primitives with pairwise disjoint supports in \(S\), including the empty collection.

Every relation splits into primitives by removing a minimal subrelation and iterating. Weights multiply. Multiple decompositions can only overcount. With \(I\) the full index set,
\[
 E\le Z(I)\le\prod_P(1+u(P))\le\exp(\mathcal A).
\]
There is a stronger packing bound. Join primitives with disjoint supports. Each clique has size at most 12 because each support uses at least ten indices. For nonadjacent vertices, the clique sum is affine in their weights with no cross term. Move their combined weight to the larger coefficient, keeping the other at zero. Iterating on positive vertices leaves a clique of size at most 12 without decreasing the sum. Pad by zeros and apply AM–GM to obtain
\[
 E\le Z(I)\le(1+\mathcal A/12)^{12}.
\]
Thus **\(\mathcal A<2.4453\)** suffices for the exceptional orbit.

For any site \(y\in S\), split collections according to the unique primitive using \(y\), if any. This gives the exact hard-core partition recursion
\[
 Z(S)=Z(S\setminus\{y\})+
 \sum_{y\in D(P)\subseteq S}u(P)Z(S\setminus D(P)),\qquad Z(\varnothing)=1.
\]
In particular, choose any \(1<\lambda<9.2587^{1/128}\). If every nonempty \(S\) has a site satisfying
\[
 \lambda^{-1}+\sum_{y\in D(P)\subseteq S}4^{-s(P)}\lambda^{-2s(P)}\le1,
\]
then induction gives \(Z(S)\le\lambda^{|S|}\), closing the exceptional fibre bound. The strict choice of \(\lambda\) keeps the final energy strictly below the stated threshold.

**[C] Remaining problem.** Bound the total primitive activity or prove the local deletion condition at the selected prime. The channel checks exclude pure Walsh relations. They give no quantitative control over the number of mixed primitives. The mirror permutation used here requires \(\beta^2\in\Omega\), which for a nonzero off-domain pole is exactly the exceptional orbit. The ordinary-pole estimate and the prize remain open.

## 8. Moving the observer at an ordinary pole

**[P]** Write \(\Psi_U(z)=P_z(U)\). For any \(a\in\Omega\), reflection \(y\mapsto a/y\) preserves the polygon. Its invariant \(J_a(z)=z+a/z\) satisfies
\[
 J_{a^2}(z^2)=J_a(z)^2-2a,\qquad
 \frac{\Psi_U(\beta)\Psi_U(a/\beta)}{C(U)}
 =\prod_{y\in U}\bigl(J_a(y)-J_a(\beta)\bigr).
\]
The first formula commutes with octave doubling. The second follows by factoring each difference. Section 3 is the fixed-observer case \(a=\beta^2\). Two other exact identities, with \(p_k(U)=\sum_{y\in U}y^k\), are
\[
 \Psi_U(z)\Psi_{U^c}(z)=z^{256}-1,\qquad
 (z^{256}-1)\frac{\Psi'_U(z)}{\Psi_U(z)}
 =\sum_{k=0}^{255}p_k(U)z^{255-k}.
\]
The second uses the finite geometric series for each resolvent \(1/(z-y)\). Boolean occupation gives \(\sum_j p_jp_{k-j}=256p_k\) with indices modulo 256.

For \(\beta^2\notin\Omega\), two distinct members of the same fibre at distance \(s\) agree at at most \(s-3\) of the reflected observers \(a/\beta\). Their cancelled comparison polynomial from §2 has degree at most \(s-2\), and the root \(\beta\) is separate from all reflected observers. The reflected evaluation words therefore have distance at least \(259-s\ge131\). If \(E_a\) counts ordered pairs in the fibre agreeing at \(a/\beta\), then
\[
 \sum_a(E_a-F)\le61F^2+3F.
\]
Indeed the sum of swap distances over ordered pairs is \(128F^2-\sum_y n_y^2\le64F^2\), where \(n_y\) counts members containing \(y\). This controls reflected coincidences. The next argument bounds the original fibre directly.

## 9. Standing waves and primitive swaps at every admissible pole

**[P]** Use §1 with \(h=140,\lambda=142\), normalizing the kernel to one at the origin. For swap distance \(s\) put
\[
 \Psi(s)=\sum_{i=0}^{27}a_i\sum_{j=0}^i(-1)^j
 \binom{2s}{j}\binom{256-2s}{i-j},\qquad
 K_s=\frac{116-4s}{116}\left(\frac{\Psi(s)}{\Psi(0)}\right)^2,
 \qquad Z_\star=\frac{116\|a\|_1^2}{2\|a\|_2^2}.
\]
The norms include the cube multiplicities from §1. For any fibre \(\mathcal F\) of size \(F\),
\[
 \sum_{U,V\in\mathcal F}K_{|U\setminus V|}\ge F^2/Z_\star.
\]
Since \(K_{29}=0\) and \(K_s\le0\) thereafter, an oversized fibre \(F\ge B\) forces some row to have off-diagonal weight at least \(B/Z_\star-1\) through distance 28.

**[T]** Exact rational evaluation gives \(B/Z_\star=9.9026127101\ldots\), \(K_s>0\) for \(3\le s\le28\), and \(K_s^2\ge K_{s-1}K_{s+1}\) for \(4\le s\le27\). The table gives rounded weights.

| \(s\) | 3 | 4 | 5 | 6 | 8 | 12 | 16 | 20 | 24 | 28 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(K_s/K_3\) | 1 | 0.362689 | 0.128689 | 0.044621 | 0.004981 | \(4.42\,10^{-5}\) | \(2.24\,10^{-7}\) | \(5.29\,10^{-10}\) | \(3.86\,10^{-13}\) | \(2.04\,10^{-17}\) |

**[P]** For a fixed \(U\), use swaps \(P=(A,B')\) with \(A\subseteq U,\ B'\subseteq\Omega\setminus U\) preserving size, original charge and shifted product. A primitive swap contains no proper nonempty subpair satisfying all three conditions. These are swaps on the original 256 sites, distinct from the 128 intensity relations in §7. Their length is at least three by §2. Define
\[
 \mathcal A_\beta(U)=\sum_{\substack{P\ {\rm primitive\ at}\ U\\s(P)\le28}}
 \frac{K_{s(P)}}{K_3}.
\]
Every swap splits into disjoint primitives by cancellation. Log-concavity gives, for \(s_i\ge3\) and \(\sum_i s_i\le28\),
\[
 K_{\sum_i s_i}\le K_{3j}\prod_{i=1}^j\frac{K_{s_i}}{K_3}.
\]
Start at \(3j\) and append \(s_i-3\) increments for each \(i\). Successive ratios are nonincreasing, so each group of increments costs at most the corresponding ratio starting at 3. Each disjoint collection determines one endpoint and has \(j!\) orderings. Extending the resulting nonnegative sum to all ordered tuples gives
\[
 \sum_{V\in\mathcal F}K_{|U\setminus V|}
 \le\sum_{j=0}^{9}\frac{K_{3j}}{j!}\mathcal A_\beta(U)^j.
\]
The constant term includes the diagonal. **[T]** At 51 the right side is \(9.6072609545\ldots<B/Z_\star\).

**[P] General sufficient condition.** Every fibre with \(F\ge B\) contains a member \(U\) with \(\mathcal A_\beta(U)>51\). This removes the long tail from this sufficient test at every pole.

## 10. Counting poles that can evade the bound

**[P]** Let \(D_s\) count unordered disjoint equal-charge comparisons of length \(s\) on \(\Omega\), before imposing the shifted product. For characters of \(\Omega\), set
\[
 G_\chi(x,y)=\prod_{z\in\Omega}(1+x\chi(z)+y\chi(z)^{-1}),
 \qquad D_s=\frac1{512}\sum_\chi[x^sy^s]G_\chi\quad(s>0).
\]
Character orthogonality imposes charge and the extra factor two removes ordering. For reproduction let \(f_d(a,b)\) be the coefficient at \(x^ay^b\) for character order \(d\mid256\), with \(f_d(0,0)=1\). Apply \(x\partial_x+y\partial_y\) to the formal logarithm of \(G_\chi\) and multiply by \(G_\chi\). For \(a+b>0\) this yields
\[
 (a+b)f_d(a,b)=256
 \sum_{\substack{0\le i\le a,\ 0\le j\le b\\i+j>0,\ d\mid i-j}}
 (-1)^{i+j-1}\binom{i+j}{i}f_d(a-i,b-j).
\]
Use \(512D_s=\sum_{d\mid256}\varphi(d)f_d(s,s)\). **[T]** Through degree 28 this integer recurrence gives, in particular, \(D_3=14394460416\) and \(D_4=56008792478016\).

**[P]** Each comparison can hold at at most \(s-2\) admissible poles. Count all poles admitting any swap through length 14 by a union bound. At each remaining pole two primitives require distance at least 30. More directly, each short neighbour in a fixed row corresponds to a different unordered comparison. Thus any remaining pole supporting an oversized fibre consumes at least \(B/Z_\star-1\) in total comparison weight at lengths 15 through 28. Summing over poles gives
\[
 \#\{\beta:\max_{c,g}F_\beta(c,g)\ge B\}\le
 \sum_{s=3}^{14}(s-2)D_s+
 \frac{\sum_{s=15}^{28}(s-2)D_sK_s}{B/Z_\star-1}.
\]
**[T]** The right side has base-two logarithm \(176.1513942\ldots\). Dividing by the \(r-257\) admissible poles gives \(2.0287331\ldots\times10^{-24}<2^{-78}\). The strict comparison was checked with rational arithmetic using the displayed recurrences in the scratch programs wave_primitives.py and countpol.py.

**[D] Frontier.** This improves the global estimate in §2 of the smooth-domain note. The count still permits rare bad poles. A pointwise proof could bound the weighted primitive swaps incident to each configuration or classify the concentrations above 51 and handle those families separately. The mirror orbit in §§3–7 illustrates why a concentration may need a different argument. The uniform fibre bound and the prize remain open.

## 11. Closing intuition — how many configurations sustain the resonance?

**[D]** Think of \(U\) as an aperture and \(P_\beta(U)\) as the amplitude at one detector. A short swap preserves the reading through a local change in the aperture. A mirror symmetry can produce many such changes around a single state. The standing wave in §9 measures how often this local freedom occurs throughout the fibre. Its positivity holds on every subfamily. This gives a way to remove highly resonant states and charge them to a separate count.

### A test against the mirror orbit

**[P]** Take any state of the even-parity family of §2. Flipping any two of its 64 quartets produces a distinct neighbour at swap distance four. Each swap is primitive since a proper decomposition would require at least two swaps of length at least three. Thus every one of these \(2^{63}\) states satisfies
\[
 \mathcal A_\beta(U)\ge\binom{64}{2}K_4/K_3>731.
\]
**[X]** A universal ceiling of 51 on individual rows is false. The implication in §9 still holds. The mirror example explains how many primitive moves can share a small set of underlying choices.

### A necessary population of high-activity states

**[P]** Put
\[
 p(t)=\sum_{j=0}^9 K_{3j}t^j/j!,\qquad
 H_t=\{U\in\mathcal F:\mathcal A_\beta(U)>t\}.
\]
Apply §9 to \(\mathcal L=\mathcal F\setminus H_t\), retaining the original primitive counts. Every positive contribution in a restricted row was already counted in the full primitive expansion. For \(t\ge0\),
\[
 \frac{|\mathcal L|^2}{Z_\star}
 \le\sum_{U,V\in\mathcal L}K_{|U\setminus V|}
 \le|\mathcal L|p(t),\qquad
 F\le Z_\star p(t)+|H_t|.
\]
This also covers the empty subfamily. In particular, if \(F\ge B\), then
\[
 \frac{|H_{51}|}{F}\ge 1-\frac{Z_\star p(51)}{B}
 =0.0298256393\ldots,\qquad |H_{51}|>2^{121}.
\]
**[T]** Substituting the rational recurrence of §9 gives
\(2^{121}<B-Z_\star p(51)<2^{122}\), with base-two logarithm about \(121.790\). The explicit mirror family is smaller than this threshold. Other states in its fibre still need to be counted.

**[P]** One can keep the whole distribution. Set \(d_U=p(\mathcal A_\beta(U))\ge1\). Give state \(U\) amplitude \(x_U=1/d_U\). Fourier positivity bounds the quadratic form below by \((\sum_U x_U)^2/Z_\star\). Discard negative entries for the upper bound and use \(2x_Ux_V\le x_U^2+x_V^2\). The positive row sums are at most \(d_U\) by §9, so
\[
 \frac{(\sum_U x_U)^2}{Z_\star}
 \le\sum_{U,V}x_Ux_V K_{|U\setminus V|}
 \le\sum_U d_Ux_U^2=\sum_U x_U.
\]
Hence \(\sum_{U\in\mathcal F}1/d_U\le Z_\star\). This is a weighted packing inequality for one fixed pole and output.

### The proposed arithmetic step

**[D]** For a primitive comparison \(P=(A,B')\), the aperture must include \(A\) and avoid \(B'\). The comparison polynomial fixes the candidate poles. For a collection of simultaneous moves, put \(I=\bigcup A\) and \(J=\bigcup B'\). If \(I\cap J\ne\varnothing\), the collection is impossible at a single state. Otherwise write \(U=I\sqcup D\). The remaining count is exactly a smaller product-fibre problem on \(\Omega\setminus(I\cup J)\), of size \(128-|I|\), charge \(c/C(I)\) and output \(g/P_\beta(I)\). The mirror example suggests grouping moves with the same symmetry before counting their completions. For moves sharing a residue root, their polynomial gcd modulo the prime identifies the common observation. A characteristic-zero gcd can explain persistent families, while a nonzero resultant divisible at the selected prime records a coincidence created by reduction.

**[C]** A sufficient closing lemma would bound the union of compatible completion families defining \(H_t\) by strictly less than \(B-Z_\star p(t)\) for some \(t\) with positive margin, separately for each pole and output. At \(t=51\), even the simpler bound \(|H_{51}|\le2^{121}\) would suffice. The missing estimate must control overlap among these families and the loss of polygon symmetry after sites are fixed. The global count of poles in §10 does not provide that estimate. The general proof remains open.
