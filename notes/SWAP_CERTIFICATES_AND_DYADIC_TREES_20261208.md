# Swap certificates and dyadic trees

8 December 2026. Session findings on (B′), following [round note §§382–384](PRIZE_PROOF_O026_20260902.md). The prize remains open.


## General mechanism

[P] A fibre is a set of supports with fixed size, label product, and pole product. Two supports give a swap after cancelling their intersection. Fixing the labels of known swaps partitions the fibre. Within each part, Johnson packing turns a fibre-size bound into a bound on the number of applicable short swaps per support. The arithmetic question is therefore local: **how many replacements of one support can all preserve its pole product?**

For neighbours of a fixed support, define
\[
F_i(X)=P_{B_i}(X)/P_{A_i}(X),
\qquad R_i(X)=F_i(X)/F_1(X).
\]
Here \(A_i\) and \(B_i\) are the removed and added sets, with equal sizes and products. After cancellation the \(R_i\) are the normalized residue-row ratios on columns shared by all the rows. They have only simple label poles. More importantly, at an off-domain coincidence they share three values:
\[
R_i(0)=R_i(\beta)=R_i(\infty)=1.
\]
The first comes from the label product, the second from the pole product, and the third from the swap size.

Let \(H(X)\) be the monic least common denominator of the reduced ratios, of degree \(d\). It has no roots at \(0,\beta\), or at shared columns. For any combination through the point \((1,\ldots,1)\), meaning \(\sum_i c_i=0\), one has
\[
H(X)\sum_i c_iR_i(X)=X(X-\beta)\,G(X),
\qquad \deg G\le d-3,
\]
unless the combination vanishes identically. Thus:

- At most \(d-3\) shared columns can lie in a nonidentity hyperplane through \((1,\ldots,1)\). Evaluations on \(d-2\) distinct shared columns determine whether such a relation is an identity. If \(d<3\), every such combination is already an identity.
- The span of the differences \(R_i-1\) has dimension at most \(\max(d-2,0)\). In particular, eight independent differences require at least ten distinct poles.
- A general affine hyperplane has up to \(d\) shared-column roots unless it gives an identity. For two cubic ratios with denominator overlap of degree \(h\), this gives \(6-h\) roots in general and \(3-h\) through \((1,1)\) for a nonidentity. The latter improves the bound from zero and infinity alone by using the actual collision at \(\beta\).

For a rational-function identity, use its **residues**. A private pole forces its coefficient to vanish. A pole shared by exactly two active rows propagates the ratio of their coefficients. In a component of double occurrences, the identity exists exactly when these ratios multiply to one around every cycle. For higher pole multiplicities use the full sparse residue equations. The dyadic tree gives exact valuations of the factors in a cycle, and an odd-norm bound can exclude an accidental balance at \(r\).

[D] This gives two finite obstructions to a local cluster of neighbours: too many column zeros for a nonidentity, or an identity in the sparse residue system. The first is a degree calculation. The second is where the overlap and the dyadic tree have to do the work. It is still necessary to show that the medium swaps forced by packing yield enough shared columns, or another configuration to which these tests apply.

## Full fibres and torsion projections

[P] Let \(r\) be the BLS12-381 scalar prime, \(g=7^{(r-1)/256}\) in \(\mathbf F_r\), and \(V_\beta(U)=\prod_{y\in U}(\beta-y)\). At fixed support size and label product, the full fibre fixes \(V_\beta(U)\), and the odd fibre fixes \(V_\beta(U)^{2^{32}}\). The full fibre lies inside the odd fibre. The pole \(0\) belongs to the group-law case, since \(V_0(U)=(-1)^{|U|}\prod U\).

Write \(P_A(X)=\prod_{a\in A}(X-a)\). Cancelling the common labels of two supports gives a disjoint swap \(A,B\), with equal sizes and products. Its odd coincidence equation is \(P_A(\beta)=\xi P_B(\beta)\) for \(\xi\in\mu_{2^{32}}\). Full coincidences have \(\xi=1\). A swap of size \(j\), with the product fixed at \(\pi\), contributes to ordered collision energy once for every common completion \(C\) disjoint from \(A\cup B\) with \(|C|=N-j\) and \(\prod C=\pi/\prod A\).

[P] For two pairs with common product \(p\) and sums \(s_A,s_B\), the ratio is \((w-s_A)/(w-s_B)\), where \(w=\beta+p/\beta\). At a nonzero pole there is no full collision between distinct pairs. For \(\xi\ne1\), the poles obey
\[
w=(s_A-\xi s_B)/(1-\xi),\qquad \beta^2-w\beta+p=0.
\]

[T] For the exponent pairs \((1,255)\) and \((2,254)\), the ratio is \(-1\) at the chiral pole \(\texttt{0x36570c12fea0aa75c6c4262b0c74cc42b91cc2a34bb9cd17a54365b4331719}\). This corrects the unrestricted reading of §384 that the odd and full projections always distinguish the same supports at chiral poles.

[T] The sign-only census finds one 2-swap at each of \(2{,}024{,}448\) chiral poles on the full polygon, and zero at every other nonzero chiral pole. To reproduce it, enumerate pairs of distinct two-label sets with product \(p=1\) or \(g\). These classes have 127 and 128 two-label sets. For each swap set \(w=(s_A+s_B)/2\) and compute \(I=\beta^{256}+\beta^{-256}\) by eight doublings, starting at \(S_1=w\) and using \(S_{2j}=S_j^2-2p^j\). The bins \(I=2,-2\) contain 63 and 64 swaps. All 8001 chiral bins contain two swaps. Of these bins, 3954 split over \(\mathbf F_r\), checked using the quadratic character of \(w^2-4p\). Each split chiral bin gives 512 poles and one swap per pole, since the two normalizing rotations differ by \(-1\). In the fibre defined by \(V_\beta(U)^2\), that swap acts by a matching on supports.

## Conditioning at a heavy prize pole

[T] At the heavy pole in the [§384 harness](../experiments/o026zzzzzy20_angular_radial_split.py), there are 50 full 3-swaps and 96 full 4-swaps on the full polygon. Together they touch the following 28 labels, given by exponents of \(g\).

    0 8 16 20 24 28 32 44 48 64 72 88 96 100 104 128 148 156
    168 172 176 192 208 216 224 228 240 248

All 146 lift to the same characteristic-zero pole. For \(A=(0,8,208)\) and \(B=(32,88,96)\), interpreted as exponents of \(\zeta_{256}\), the lift is
\[
\tilde\beta=\frac{e_2(A)-e_2(B)}{e_1(A)-e_1(B)}.
\]
Its denominator is a unit at the chosen prime. The check substituted this fraction into each \((P_I-P_J)/X\), cleared the denominator, and reduced modulo \(Z^{128}+1\), with \(Z=\zeta_{256}\). Every numerator was zero.

[T] There is no full 5-swap avoiding the 28 labels. The scratch census enumerated all \(\binom{228}{5}=4{,}912{,}679{,}520\) subsets across all 256 product classes and found four projected collision pairs. Direct multiplication modulo \(r\) rejected all four. The following describes the exact enumeration.

1. Set \(Q=2^{32}\cdot2508409\cdot3\). Compute \(\ell_i\bmod Q\) by discrete logs in its smooth factors and verify \(7^{(r-1)\ell_i/Q}=(\beta-g^i)^{(r-1)/Q}\) modulo \(r\).
2. For each product class \(k\), enumerate increasing available four-label prefixes \(a,b,c,d\). Calculate \(e=(k-a-b-c-d)\bmod256\) and keep it if available and greater than \(d\).
3. Group by \(\sum\ell_i\bmod Q\). Verify every projected collision with the full product. Independently verify coverage with a subset-sum dynamic program that adds \(D_{j-1,k-i}\) to \(D_{j,k}\) when adding label \(i\), updating in descending \(j\).

The size-three and size-four checks group all subsets by exponent sum and projected log sum, followed by direct multiplication for disjoint candidate pairs. There were 12,596 projected size-four pairs, of which 96 were disjoint and all passed the full-product check.

[P] For the \(J(255,131)\) fibre, partition by the intersection with the 28 labels. Join two supports within a part if their swap size is at most 32. If each support has at most seven neighbours, eight colours suffice. Each colour class has minimum swap distance 33. The sphere-packing sum over parts is
\[
8\sum_{j=0}^{28}\binom{28}{j}
\frac{\binom{227}{131-j}}{\sum_{i=0}^{16}\binom{131-j}{i}\binom{96+j}{i}}
<8\cdot2^{123.7832}<r2^{-128}.
\]
At this pole the untested neighbours in this sufficient condition have sizes 6–32.

[T] Fresh modular coincidences can survive repeated conditioning. On the 32-gon over \(\mathbf F_{65537}\), with generator \(-8\) and pole \(299\), the following three swaps have pairwise disjoint labels and preserve the full product.

| Size | Removed exponents | Added exponents |
|---|---|---|
| 3 | \(2,11,22\) | \(5,12,18\) |
| 4 | \(0,3,4,21\) | \(6,10,15,29\) |
| 5 | \(1,7,14,16,20\) | \(9,13,17,25,26\) |

For the swap polynomials divided by \(X\), the absolute norms of the resultants of size three with sizes four and five are \(65537^2\cdot149426176\) and \(65537^2\cdot114576373317632\). Both are nonzero. At this pole, excluding the six size-three labels leaves 25 size-four swaps and 316 size-five swaps. Excluding the displayed size-four labels as well leaves five size-five swaps. On the embedded 32-gon at \(r\), six rotation classes with maximal size-three multiplicity and six with multiplicity one had no size-four or size-five swap after excluding their size-three labels.

## Residues, collinearity, and coprime pencils

[P] Fix one support \(U\). Its neighbours remove \(A_i\subset U\) and add \(B_i\subseteq D\setminus U\). For \(S=\bigcup_i A_i\), partial fractions give
\[
\frac{P_{B_i}(X)/P_{A_i}(X)-1}{X}
=\sum_{a\in S}\frac{m_{ia}}{X-a},
\qquad
m_{ia}=\frac{P_{B_i}(a)}{aP'_{A_i}(a)}\quad(a\in A_i),
\]
with zero entries elsewhere. Equal products remove the apparent pole at zero. Every coincidence annihilates the vector \((1/(\beta-a))_{a\in S}\). Eight independent rows can eliminate seven columns, leaving a numerator of degree at most \(|S|-8\). Direct coefficient elimination on eight independent swap polynomials \((P_{A_i}-P_{B_i})/X\) of degree at most 30 gives degree at most 23. Both constructions still need height control.

[P] For two rows, cancel the intersection of \(B_i\cup A_j\) and \(B_j\cup A_i\), leaving \(C,D\) of common product \(p\). The ratio of the two entries at any shared column \(x\) is \(P_C(x)/P_D(x)\). Thus the zero-minor classes have size at most \(|C|\). For \(C=\{c,e\},D=\{d,f\}\), the cross determinant at \(a,b\) factors as
\[
P_C(a)P_D(b)-P_D(a)P_C(b)
=\frac{(a-b)(c-d)(d-e)(ab-p)}d.
\]
Each nonzero factor is a unit at \(r\).

[P] For triples, put \(u=ab\), \(W=\{a,b,p/(ab)\}\) with multiplicities, and let \(s_X,t_X\) be the first two symmetric sums. The cross determinant is \((a-b)puE\), where
\[
E=(s_C-s_D)\overline{(s_W-s_D)}-\overline{(s_C-s_D)}(s_W-s_D).
\]
The equality \(t_X=p\bar s_X\) gives a collinearity test on the points \((s_X,t_X)\) in the residue field. A nonzero \(E\) acquiring a zero at \(r\) has norm divisible by \(r^2\), since \(\bar E=-E\) and the chosen and conjugate primes are distinct. In the canonical basis, Parseval and AM–GM give \(|N(E)|\le(\sum_j e_j^2)^{64}\), so \(\sum_j e_j^2\le249\) excludes such a zero. Expansion leaves at most 54 signed terms. A newly vanishing triple minor must therefore have a canonical coefficient of magnitude at least five.

[P] Label \(x\) lies in the triple represented by \((s,t)\) precisely when \(t=xs+p/x-x^2\). A nonvertical secant \(t=ms+k\) gives the pencil \(F_s(X)=X^3+kX-p+sX(m-X)\), with
\[
\operatorname{Res}(F_s,F_{s'})=(s'-s)^3pF_s(m).
\]
The only possible nonzero common root is \(m\), which would belong to every member. A pencil through disjoint triples therefore has pairwise coprime distinct members, including after reduction. For a vertical line the difference is \((t'-t)X\) and coprimality also holds. Each label can occur in at most one split member, so the third label of a zero-minor pair \(a,b\) must be \(p/(ab)\). Four shared columns guarantee a nonzero two-row pivot in this case.

[P] With three rows and two normalized cubic ratios \(A/B,C/D\), an oblique line clears to \(\alpha AD+\gamma CB+\delta BD=0\). A nonidentity contains at most \(6-\deg\gcd(B,D)\) shared columns, or \(4-\deg\gcd(B,D)\) when the line goes through \((1,1)\), using cancellation at zero and infinity. An identity with \(\alpha\gamma\ne0\) forces \(B=D\) by coprimality, and \(A,C,B\) belong to one affine cubic pencil.

## Residue cycles and the dyadic tree

[P] Normalize the row ratios with one reference row \(R_1=1\). Each other ratio has the form \(R_i=1+\sum_a\rho_{ia}/(X-a)\) with simple poles at labels. An identity \(\sum_i c_i R_i=0\) requires \(\sum_i c_i=0\) and zero residue \(\sum_i c_i\rho_{ia}=0\) at every pole. If there are \(d\) distinct poles, a nonidentity has at most \(d\) shared-column roots, or at most \(d-3\) for a nonidentity with \(\sum_i c_i=0\), using the shared value at \(eta\).

A private pole forces its coefficient to vanish. After peeling these rows, components in which every pole occurs in exactly two active rows admit a graph description. The edge \(i\to j\) at pole \(a\) propagates \(c_j=-\rho_{ia}c_i/\rho_{ja}\). A connected component supports a nonzero relation exactly when the product of these ratios around every cycle is one. Propagation along a spanning tree proves sufficiency.

[P] For \(a_i=\zeta_{256}^i\) and \(i\ne j\), the normalized dyadic valuation is \(v_2(a_i-a_j)=2^{v_2(i-j)-7}\). Group indices by congruence modulo \(2^j\). If \(C_j(a)\) is the cluster containing \(a\), the tree gives
\[
v_2(m_{ia})=\frac1{128}
+\sum_{j=1}^7 2^{j-8}
\left(|B_i\cap C_j(a)|-|(A_i\setminus\{a\})\cap C_j(a)|\right).
\]
A cleared cycle compares signed products \(U_0,V_0\) of chord differences. If their tree weights differ, \(E=U_0-V_0\ne0\) and \(v_2(E)=\min(v_2(U_0),v_2(V_0))\) by ultrametricity. Ties require a separate cancellation check. The odd part of the absolute norm is \(|N(E)|/2^{128v_2(E)}\), because \(2\) is totally ramified. An odd part below \(r\) excludes a zero modulo the prize prime. For the anti-conjugate triple certificate, the threshold is \(r^2\), so a sufficient test is
\[
\left(\frac{\sum_j e_j^2}{2^{2v_2(E)}}\right)^{64}<r^2.
\]

## Closing obligation and transfer

[D] Character orthogonality gives the fibre as a coefficient of \(\prod_{y\in D}(1+t\psi(y)\chi(\beta-y))\). Packing forces fresh equations if concentration persists after conditioning. Independent swap vectors can all satisfy the same residue condition, so their number alone gives no independent norm divisibilities. The compatible-swap geometry must supply private poles, sparse pivots, or additional constraints.

[D] The [December 7 public archive](https://alpo.ge/statements_only.tar.gz) contains Lean statements with proof placeholders for the announced \(abc\), Vojta, and related results. The separate [Lean development around \(abc\)](https://github.com/tommac/abc-formalization-lean) gives a precedent for exact certificates and conditional interfaces. Global height bounds could help individual swap certificates. A direct implication for the uniform fixed-prime fibre bound has not been established.

[C] At the tested pole, the proposed route is to show eight applicable size 6–32 swaps force enough private-pole eliminations, sparse pivots, or cycle discrepancies with small odd norm to contradict the collision equations. Higher pole multiplicities and tied or balanced cycles remain open, as does the uniform bound over chiral poles.

## 6. Distinguishing blocks and the rank bound

[P] One block of 130 labels on which the map
\[
W\longmapsto (|W|,\ \prod W,\ V_\beta(W))
\]
has maximum multiplicity three suffices at a pole. Fixing the support outside the block determines the three entries inside it, so a global fibre has size at most \(3\cdot2^{125}<r2^{-128}\). A fixed block is injective outside fewer than \(2^{213}\) poles, by the root bound on at most \(3^{130}\) disjoint signed assignments. A bad pole must have a fourfold local coincidence in every block. The four indicator vectors have affine rank two or three. In rank two, project onto two coordinates determining the plane. The four projected points are the Boolean square, and every other affine Boolean coordinate depends on at most one of its two coordinates. Thus the square consists of two label-disjoint commuting swaps. In rank three there are three independent swaps from one support, with compatible signs wherever they use the same label.

[P] Let \(\mathcal H_\beta\) be the distinct active label sets of these squares and triples of independent compatible swaps, after deleting common labels. A bad pole requires every 130-label block to contain an \(H\in\mathcal H_\beta\). Therefore a sufficient condition for the fibre bound is
\[
\sum_{H\in\mathcal H_\beta,\ |H|\le130}
 \frac{\binom{255-|H|}{130-|H|}}{\binom{255}{130}}<1.
\]
This is a union bound over a uniformly chosen block. It counts distinct active label sets rather than equations.

[P] There is also a rank version of the packing argument. Let \(L_{<d}\) be the rational span of full swap vectors of size less than \(d\), and let \(k=\dim L_{<d}\). Fix \(k\) pivot coordinates on which projection is injective on \(L_{<d}\). Supports with the same values on these coordinates have minimum swap distance \(d\), since any smaller difference is in \(L_{<d}\) and vanishes on the pivots. Consequently
\[
|F_\beta|\le
\sum_{j=0}^{k}\binom{k}{j}
\frac{\binom{255-k}{131-j}}{
\displaystyle\sum_{i=0}^{\lfloor(d-1)/2\rfloor}
\binom{131-j}{i}\binom{124-k+j}{i}}.
\]
[T] For \(d=31\), the bound at \(k=17\) is below \(2^{126.846}<r2^{-128}\), and the bound also holds for \(0\le k<17\). At the heavy pole, the 50 size-three swaps span rank 15, and adding the 96 size-four swaps leaves that rank unchanged. Thus fixing all 28 touched labels is unnecessary for those two sizes.

## 7. Private primes and the full exact relation space

[T] For the heavy lift write \(\omega=\zeta_{32}\) and
\[
a=1+\omega-\omega^4-\omega^{10}-\omega^{11}-\omega^{12},
\qquad
b=1+\omega+\omega^7-\omega^{10}-\omega^{11}-\omega^{15}.
\]
This is the size-three anchor of §2, written in its smaller field. It gives \(\tilde\beta=b/a\). Both absolute norms in \(\mathbf Q(\omega)\) are \(2^3\cdot97\). In \(\mathbf Q(\eta)\), \(\eta=\zeta_{64}\), the gcds of \(a,b\) with \(Z^{32}+1\) modulo 97 are \(Z^2+46,Z^2+19\) respectively, so \(a,b\) share no odd prime ideal.

[P] Put \(u_i=b-a\zeta_{256}^i\). An odd prime ideal dividing \(u_i\) cannot divide another \(u_j\): their difference is \(a\) times a difference of distinct dyadic roots of unity, a unit away from \(2\) after removing \(a\). If the ideal divided \(a\) it would also divide \(b\). Valuation at such a prime forces the coefficient of label \(i\) to vanish in every exact multiplicative relation among the \(u_i\).

[T] The norms select exactly 30 labels for which \(u_i\) has no odd prime divisor. They are the 28 labels in §2 and exponents \(124,252\). To reproduce the computation in \(\mathbf Q(\eta)\), use the norms of \(b-a\eta^{i/4}\) for \(4\mid i\), of \(b^2-a^2\eta^{i/2}\) for \(i\equiv2\bmod4\), and of \(b^4-a^4\eta^i\) for odd \(i\). Repeated powers in the absolute norm do not change its odd prime support.

[T] On the 30 labels, a matrix with rows \(\log|\sigma(u_i)|\) and the all-ones size row has rank at least 14. An interval check gives a nonzero minor with embeddings \(5,23,27,9,29,11,13,21,1,17,31,25,19\) of \(\mathbf Q(\eta)\), the size row, and columns
\[
252,172,124,44,176,216,148,228,156,224,128,64,24,100.
\]
Its determinant is between \(130076372.3189\) and \(130076372.3190\) in that row and column order. Hence all exact equal-size relations have rank at most 16. The size-five swap
\[
(0,48,100,228,248)\quad\leftrightarrow\quad(16,64,124,168,252)
\]
is exact by multiplication in \(\mathbf Q(\eta)\) and is independent of the rank-15 short cluster. The exact swap space therefore has rank **16**, at all sizes. Private prime valuations explain its support and the embedding logarithms bound its rank.

## 8. Conjugate primes and height transfer

[T] One has \(b=\kappa\bar a\) for \(\kappa=-\eta^{22}\). Thus \(\bar u_y=-\kappa^{-1}y^{-1}u_y\). For an equal-size, equal-product swap, conjugation multiplies both terms of
\[
E=\prod_{y\in A}(b-ay)-\prod_{y\in B}(b-ay)
\]
by the same root of unity. If \(E\ne0\) vanishes at the prize prime, the conjugate prime also divides it. The odd absolute norm must therefore be divisible by \(r^2\). Moreover, the constant and leading terms in the symmetric-sum expansion cancel, so \(F=E/(ab)\) is integral. Dividing by \(ab\) removes the odd norm \(97^4\) in \(\mathbf Q(\eta)\), or \(97^2\) when the quotient is in \(\mathbf Q(\omega)\).

[P] Keep the same supports across all embeddings when bounding the height. For one embedding per conjugate pair, set \(P_\sigma(A)=\prod_{y\in A}|\sigma(u_y)|\). Then
\[
|N(E)|^{1/2}
\le\prod_\sigma(P_\sigma(A)+P_\sigma(B))
=\sum_J\prod_{\sigma\in J}P_\sigma(A)
       \prod_{\sigma\notin J}P_\sigma(B).
\]
In each term, a label receives the sum of its log chord lengths over the corresponding embeddings. With disjoint supports of fixed size, maximize the weighted sum by sorting labels by the difference of their two scores. An optimal assignment has the selected \(A\)-labels before the selected \(B\)-labels in this order, by the two-label exchange inequality. Scan split points and take the best labels on each side. The dyadic correction is a subtraction from the scores of whichever product has smaller dyadic valuation.

[T] On \(\mu_{64}\), the interval-certified upper bounds on \(\log_2\operatorname{odd}|N(E)|\) for sizes 16–19 are \(480.713,501.917,522.255,541.491\), respectively. The corresponding bounds at smaller sizes also suffice. Dividing by the odd norm of \(ab\) proves exact transfer through size 18. At size 19 one gets \(\operatorname{odd}|N(F)|<42r^2\). An extra odd prime ideal of \(\mathbf Q(\eta)\) would have norm congruent to \(1\bmod64\), hence norm at least \(65\). A nonlifting size-19 swap within \(\mu_{64}\) would therefore satisfy \((F)_{\rm odd}=\mathfrak p\bar{\mathfrak p}\).

[T] This exceptional ideal is principal, and it passes the separate-embedding height tests. In the real subfield, using \(\theta=\eta+\eta^{-1}\), the following coefficients in the basis \(1,\eta^j+\eta^{-j}\) for \(1\le j\le15\) give a generator \(\rho\) with absolute norm \(r\) and the required zero at the reduced \(\theta\).

    -8061 -1906 13039 9400 -29807 11695 -5378 -10138
    -8333 -4012 25603 9645 58397 -10852 6996 -5137

Put \(\lambda=2-\theta\), of norm \(2\), and \(c_j=\eta^{-j}(1-\eta^{2j+1})/(1-\eta)\) for \(1\le j\le15\). With the exponents below, the element \(F_*=\rho\lambda^{61}\prod_jc_j^{n_j}\) has absolute norm \(r^2 2^{122}\) in \(\mathbf Q(\eta)\).

    7 9 13 10 20 -1 6 6 -1 20 10 12 8 6 -2

It is real, as is the size-19 quotient in the product class \(\eta^{10}\), and its dyadic norm exponent 122 is the first even exponent allowed by the uniform lower bound of 121. At each embedding its modulus is less than \(1.46\%\) of the corresponding separate chord ceiling. This supplies a field element with the necessary ideal and coarse heights. It does not supply a split-product representation by a single pair \(A,B\). The quotient of an actual swap must also encode the same difference of symmetric coefficients at every place.

## 9. Balanced butterfly transfer on the full polygon

[P] For a signed swap word \(d\), the antipodal butterfly identity is
\[
\bigl((\beta-y)^{d_y}(\beta+y)^{d_{-y}}\bigr)^2
=(\beta^2-y^2)^{d_y+d_{-y}}
 \left(\frac{\beta-y}{\beta+y}\right)^{d_y-d_{-y}}.
\]
The pair total descends to the squared domain. The imbalance is carried by the wing ratio. These two parts must be kept together for the full-product collision.

[T] At the heavy pole, every full modular swap of size at most 30 that is constant on the orbits of \(\operatorname{Gal}(\mathbf Q(\zeta_{256})/\mathbf Q(\omega))\) lifts exactly. This includes balanced swaps using labels outside \(\mu_{64}\). The automorphisms act by \(i\mapsto(1+32t)i\bmod256\) for \(0\le t<8\). There are 32 singleton orbits and 16 orbits of each length \(2,4,8\). A balanced word adds or removes whole orbits, and for an orbit \(O\) through \(y\) of length \(m\),
\[
\prod_{z\in O}(b-az)=b^m-a^m y^m\in\mathbf Q(\omega).
\]
Thus the quotient \(F=E/(ab)\) is in a degree-16 field while an orbit still costs \(m\) labels. The bound uses the same joint-embedding expansion, now with eight conjugate pairs. For each of the \(2^8\) terms, maximize the score over orbit sets of total cost \(j\) using a cardinality knapsack. Allowing the two sets to overlap in this maximization is an upper bound. The score of each orbit at each embedding is an outward-rounded upper bound for \(\log_2|b^m-a^m y^m|\). The uniform dyadic contribution to \(|N(E)|\) is at least \(2^{3j}\), and the odd norm of \(ab\) is \(97^2\). Subtract these logarithms from the resulting norm bound. The result is below \(2\log_2 r\) at every \(1\le j\le30\), with \(\log_2\operatorname{odd}|N(F)|<396.473\) at size 30. A residue-only coincidence would require the two distinct conjugate primes over \(r\), which is impossible under this bound.

[T] All 16 basis vectors of the exact swap space are fixed by these automorphisms. In particular, on the \(\mu_{64}\) subpolygon the five odd-index antipodal pairs of unit labels have zero imbalances for every exact relation.

[C] Balanced transfer controls individual short words. Two imbalanced short words can cancel their wing components in a linear combination whose resulting balanced support is longer than the transfer cutoff. To close the heavy-pole rank bound, it suffices to show that the span of swaps of size below 31 adds at most one direction beyond the rank-16 exact space. A folding argument needs to control both the rank of the new wing directions and the balanced combinations they leave behind. The uniform bound over other chiral poles remains open.

## 10. Exact quotient-lattice tests of the butterfly

[P] At the heavy pole let \(V\) be the rank-16 exact swap space and project the modular congruence lattice orthogonally to \(V^\perp\). Its defining congruences are
\[
\sum_i d_i=0,\qquad
\sum_i i d_i=0\bmod256,\qquad
\sum_i d_i\ell_i=0\bmod(r-1),
\qquad 7^{\ell_i}=\beta-g^i .
\]
The odd check uses \((r-1)/2^{32}\) in the last row. An orbit constrained to have constant coefficient \(c\) contributes \(|O|c^2\) to the squared Euclidean length. In particular, a size-\(j\) swap has squared length \(2j\). Projection cannot increase it. If the projected lattice has no nonzero vector through a cutoff, every congruence vector of that length belongs to \(V\). Its pole-product ratio at the lift is torsion, since an integral multiple is a combination of exact relations. For the full check the ratio equals one, because reduction is injective on the roots of unity of \(\mathbf Q(\zeta_{256})\). The odd check gives the rank conclusion without excluding nontrivial dyadic torsion.

[T] All 256 field logs were verified by exponentiation. The certificate eliminates the size and product constraints integrally, constructs a basis of the congruence lattice, and uses a unimodular change of coordinates to put the saturation of \(V\) first. It projects the remaining basis vectors and clears a common denominator. LLL and BKZ supply convenient bases; they do not certify exclusion. The proof uses a determinant check and exact fraction-free Gram elimination. Enumeration rounds the Gram–Schmidt squared lengths down, encloses the coefficients in dyadic intervals, and visits every integer branch allowed by the resulting lower bounds.

| Domain or constraint at the heavy pole | Squared cutoff | Exact coverage |
|---|---:|---|
| \(\mu_{64}\), unrestricted | 60 | Gram–Schmidt lower bound greater than 300 |
| 96-label Galois-stable enlargement of \(\mu_{64}\) | 60 | 278,182 enumeration nodes up to sign |
| Full polygon, balanced on every orbit over \(\mathbf Q(\zeta_{32})\) | 1500 | 48,554,119 enumeration nodes up to sign |
| Full polygon, at most one specified orbit unbalanced, full check | 256 | All 48 nonsingle orbits |
| Full polygon, at most one specified orbit unbalanced, odd check | 60 | All 48 nonsingle orbits |
| Full polygon, at most two specified orbits unbalanced, full check | 120 | 24 sampled pairs, four per unordered orbit-size pair |

[P] For this pole, the full-check certificate at squared cutoff 256 says that two supports in a modular fibre which differ in wing profile on at most one orbit are exactly equivalent. Equivalently, after quotienting by exact relations, deleting any one orbit from the wing signature is still injective in the fibre. This holds at all swap sizes. The sampled two-orbit result also excludes a new relation from the difference of two size-30 swaps if its wing imbalance is confined to a sampled pair. It does not establish a uniform statement for two erasures.

[P] The balanced cutoff also tests relations between profiles. If four size-\(\le30\) modular swaps satisfy a wing rectangle, their signed combination has zero wings and squared norm at most \(16\cdot60=960\), so it is exact. For an equality between sums of three wings on each side from neighbours of one support, the signed words have nonnegative pairwise inner products. The balanced difference has squared norm at most \(2\cdot9\cdot60=1080\) and is therefore exact. More generally any balanced combination of these short modular swaps with integral coefficients of total absolute value at most five has squared norm at most 1500, so is exact. This verifies additive consistency of the return map on these short identities, without showing that its full rank is small.

[T] A disjoint signed-word dynamic program on the full polygon counts the unordered, disjoint, equal-product swaps through size 30. Each label can be unused, assigned to the positive side, or assigned to the negative side. Track the two sizes and the difference of label exponents modulo 256, then sum the states with equal sizes and exponent difference zero and divide by two. This gives
\[
47978707525676188312639222466576537122917947603685456617263169503479934928.
\]
[D] The independent uniform-log benchmark divides this count by the check modulus. It gives roughly \(0.000915\) coincidences per pole for the full check, and \(3.93\cdot10^6\) for the odd check. This benchmark ignores forced exact relations. It is not a count or bound on actual accidents. It illustrates the effect of dropping the 32 angular bits, despite the exact one-orbit exclusion for both checks at the packing scale.

The scratch entry points for this run were `proxigap_quotient_logs.py` (verified logarithms), `proxigap_quotient_lattice.py` and `proxigap_quotient_orbit.py` (projected bases), `proxigap_ql_exact_export.py` and `proxigap_ql_exact_search.cpp` (exact enclosures and search), and `proxigap_ql_signed_volume.py` (signed-word count), all in `/tmp`. The 96-label domain is the 64-gon enlarged by taking the first whole Galois orbits in order of least exponent that fit the size budget.

[T] Larger exploratory searches on the 128-gon, the eight-largest-orbit release, and the balanced squared cutoff 1920 were stopped without certificates.

[C] The results identify two features of the upward lift: it is rigid under a single erasure, and respects short additive identities of wing profiles. The unresolved step is a bound on how many independent directions can be carried jointly by several orbits. The unrestricted full-polygon exclusion and the uniform prize bound remain open.

## 11. A direct test of two new wing directions

[T] Keep the heavy characteristic-zero lift \(b/a\) fixed and reduce at the first 12 primes \(p\equiv1\bmod256\) above each of \(2^{18},2^{22},2^{26},2^{30},2^{36},2^{40}\). For each prime use all 16 embeddings of the lift's field, choosing the corresponding primitive \(256\)th root \(g\) in the residue field. Each of the 1152 cases is nonzero and chiral. In each case exhaustively enumerate disjoint swaps of sizes 3–5 in each of two 32-label domains, the subgroup \(\mu_{32}\) and its primitive coset \(g\mu_{32}\). Within each domain, size and label product reduce to the subset size and the sum of label indices modulo 32. Group subsets by these checks and the pole product, and compare disjoint pairs in each group.

Rank is measured modulo the same characteristic-zero swap space of §7, using integer linear forms annihilating that space. A compatible pair can be oriented so that no label is added by one swap and removed by the other. Both swaps then act on a single support. In the primitive coset check, also require the two wing vectors to be independent after subtracting an anchor on each of the four length-eight orbits. All nonzero primitive-coset swaps are nonexact by the private-prime support test.

| Prime band | Full-check primitive cases of new rank at least two | With a compatible pair of independent wing directions |
|---|---:|---:|
| \(2^{18}\) | 192/192 | 192/192 |
| \(2^{22}\) | 192/192 | 192/192 |
| \(2^{26}\) | 162/192 | 126/192 |
| \(2^{30}\) | 6/192 | 2/192 |
| \(2^{36}\) | 0/192 | 0/192 |
| \(2^{40}\) | 0/192 | 0/192 |

For comparison, at \(2^{26}\) the \(\mu_{32}\) domain has 14 cases of rank at least two beyond its exact space and two compatible pairs. At \(2^{30}\) and above it has no full-check case with even one new direction. These are counts of prime and embedding cases, not independent trials.

[T] An explicit full-check witness from the \(2^{30}\) band uses \(p=1073770241\), \(g=433557578\), and \(\beta=189839275\). Here \(a(g^8)\beta=b(g^8)\). The swaps, as exponents of \(g\), are
\[
(25,89,105,137,225)\leftrightarrow(17,41,65,209,249),
\qquad
(49,57,137,145,193)\leftrightarrow(9,73,97,153,249).
\]
Their full pole products, checked by direct multiplication within each swap, are \(852369937\) and \(497697804\). The removed labels are disjoint from the union of added labels, and the wing minor at exponents \(41,49\), using the least exponent in each orbit as anchor, is \(-2\). Thus two independent mixed-wing directions can coexist at the same lifted pole and act on the same support at a smaller reduction prime.

[T] Rerunning the primitive coset at the very same \(2^{36}\) primes and embeddings with only the odd pole-product check raises the number of cases of rank at least two from 0 to 130 out of 192, of which 100 have compatible independent wing directions. At \(2^{40}\), the odd check has two cases of rank at least two and no compatible independent pair. The full check has none at either band.

[T] At the prize prime, exact projected-lattice enumeration at squared cutoff 60 excluded nonzero quotient vectors in **all 120 pairs of length-eight orbit releases**. Every short relation whose wings are confined to two of those orbits, with all other orbits balanced, lifts exactly. Together with the single-orbit exclusions, this rules out a short accident localized to one or two primitive branches at this pole. It does not test all pairs of short relations whose individual wings already spread over more branches.

[D] This test distinguishes two ingredients of the conjectured closing proof. The butterfly and exact unit structure do not forbid two compatible new directions by themselves, as the \(2^{30}\) witness demonstrates at the identical lift. Keeping the full residue and reaching the prize scale matter. The theorem still needed is a joint bound on spread-out short relations at the prize prime, not a scale-free classification of mixed wings.

The scratch entry points are `/tmp/proxigap_rank_prime_input.py`, `/tmp/proxigap_rank_prime_sweep.cpp`, `/tmp/proxigap_rank_prime_analyze.py`, and the `--largest-pairs` mode of `/tmp/proxigap_ql_profile_sweep.py`.

## 12. Two-copy packing and the correction torus

[P] The Euler product over labels has a two-copy local difference factor. If \(X,Y\) are the records for the two wings of an antipodal pair, then
\[
(2+X+X^{-1})(2+Y+Y^{-1})
=\underbrace{4+XY+(XY)^{-1}}_{\text{same wings}}
+\underbrace{2(X+X^{-1}+Y+Y^{-1})+X/Y+Y/X}_{\text{different wings}} .
\]
To preserve the two separate support sizes, start with \((1+sX)(1+tX^{-1})\) per label and extract \([s^Nt^N]\) at the end. The same-wing part descends because \(XY\) is the whole-pair record. At a merge, the full discrepancy distributions of the children matter: two nonzero child discrepancies can cancel modulo \(r\) without cancelling at the lift.

[P] After fixing the 16 exact pivots at the heavy pole, weight off-diagonal collisions by the normalized overlap of two Johnson balls of radius \(t\),
\[
K_t(U,U')=\frac{|B_t(U)\cap B_t(U')|}{V_t},
\qquad
V_t=\sum_{j=0}^t\binom nj\binom{L-n}{j}.
\]
Here \(L,n\) are the free domain and support sizes for the pivot assignment. This is the Gram kernel of normalized ball indicators. With \(P_w=\binom Ln/V_t\) and \(W_w\) the sum of \(K_t\) over ordered distinct pairs in the fibre part \(w\), Cauchy–Schwarz on the covered centres gives \(M_w^2/P_w\le M_w+W_w\). Summing and applying Cauchy–Schwarz again gives \(M^2\le P(M+W)\), where \(P=\sum_wP_w\) and \(W=\sum_wW_w\). At prize budget \(R=r2^{-128}\), it suffices to show \(W\le R^2/P-R\). At \(t=16\) the weight vanishes beyond swap size 32. This gives a weighted alternative to excluding every new medium swap.

[P] For a Galois orbit \(O\), use an anchor to write a signed word as \(d_i=q_O+\delta_i\). The modular size, label-product, and pole-product constraints give an explicit correction coset at the heavy pole. The balanced labels have orbit exponent sums divisible by eight, so the angular carry must satisfy \(\sum_i i\delta_i=0\bmod8\). Choose
\[
k=-\frac18\sum_i i\delta_i\bmod32,\qquad
d^{(0)}=\delta-\Bigl(\sum_i\delta_i\Bigr)e_0+k(e_8-e_0).
\]
[T] For \(v=e_{16}-2e_8+e_0\), the verified pole logs satisfy \(\gcd(\langle\ell,v\rangle,r-1)=1\). Thus an integer multiple of \(v\) can fix the pole check while preserving the first two checks. Every admissible wing request has an unrestricted integral payment. Its length is the obstruction.

[P] Let \(B\) be the balanced real space, \(V\subset B\) the exact rank-16 space, and \(\Gamma\) the balanced congruence lattice projected onto \(B\cap V^\perp\). There are 80 balanced orbit coordinates and one size equation, so \(\Gamma\) has rank 63. For \(w=P_{B^\perp}\delta\), a particular modular lift defines a unique class \(\phi(w)\) in \((B\cap V^\perp)/\Gamma\). The smallest squared length after projection off \(V\) is exactly
\[
\|w\|^2+\operatorname{dist}(\phi(w),\Gamma)^2 .
\]
A size-\(\le30\) swap requires this to be at most 60. On disjoint sets of orbits, wing costs add and the torus shifts add, subject to the angular carry. The signed-word constraint is stronger than this projected distance condition: on orbit \(O\), its balanced coordinate must satisfy
\[
-1-\min_{i\in O}\delta_i\le q_O\le 1-\max_{i\in O}\delta_i .
\]
Ranges zero, one, and two leave three, two, and one integral choices, respectively.

[P] Periodize a Gaussian over \(\Gamma\) and apply Poisson summation. Its dual coefficients are \(\tau^{-63/2}\exp(-\pi\|\xi\|^2/\tau)/\operatorname{covol}(\Gamma)\). At frequency \(\xi\), if the correction for an exponent change of eight has phase \(j_\xi/32\), the carry filter is
\[
\mathbf 1_{8\mid c}\exp(-2\pi i j_\xi c/256)
=\frac18\sum_{s=0}^{7}\exp(2\pi i(32s-j_\xi)c/256).
\]
The weighted wing transform therefore factors over the orbits in each of eight carry channels. A sufficient target is to bound the Gaussian mass off one line in wing space by \(e^{-60\pi\tau}\), since any short off-line relation contributes at least that much. Two proportional short profiles can be cancelled with integral coefficients of total magnitude at most three: their coordinates are in \([-2,2]\). The balanced difference has squared length at most \(9\cdot60\), inside the exact cutoff of §10. Thus a single line would suffice for at most one new rank direction.

[M] At \(\tau\approx0.62808\), the unrestricted zero Fourier mode, with the angular carry counted by cyclic convolution, is approximately \(2^{-171.6587}\), versus the threshold \(2^{-170.8009}\). This uses about 55.2 percent of the budget. It is a numerical zero-mode calculation, not a bound on the remaining modes. In particular the zero wing alone has Gaussian weight at least one and must be subtracted before bounding off-line mass.

## 13. Projective, reciprocal, and trace forms of the butterfly

[P] In Cayley coordinates \(y=(a+ib)/(a-ib)\), represent a label by \(v=(a,b)\) and its antipode by \(Jv=(-b,a)\). With \(F(a,b)=(a^2-b^2,2ab)\), the exact identity is
\[
\det(F(u),F(v))=2\det(u,v)\det(u,Jv),\qquad
\det(u,v)^2+\det(u,Jv)^2=\|u\|^2\|v\|^2 .
\]
The fold is projective complex squaring. The two original factors are a determinant and its quarter-turn dual, which is a dot product. In affine coordinates the map is \(t\mapsto2t/(1-t^2)\), with the two wings \(t\) and \(-1/t\).

[P] In polynomial coordinates, multiplication by \(X-y\) on \(E(Z)+XO(Z)\), \(Z=X^2\), uses the matrix \(\left(\begin{smallmatrix}-y&Z\\1&-y\end{smallmatrix}\right)\). The matrices for \(y,-y\) multiply to \((Z-y^2)I\). For two reduced swap defects \(R_i=U_i(Z)+XV_i(Z)\), define \(D=U_1V_2-V_1U_2\) and \(H=U_1U_2-ZV_1V_2\). Then
\[
R_1(-X)R_2(X)=H(X^2)+XD(X^2).
\]
If both swaps vanish at \(\beta\), the two folded polynomials vanish at \(\beta^2\). Each \(R_i=(P_{A_i}-P_{B_i})/X\) is a twisted palindrome of reciprocal grade \(j_i-2\), with twist \((-1)^{j_i}/\prod A_i\) under \(X\mapsto1/\bar X\) and coefficient conjugation. Equal reciprocal parities give a reciprocal determinant, with a minus sign in the odd–odd case. Mixed parity exchanges the determinant and its companion under reciprocity. Thus these certificates retain the conjugate-prime test at the folded lift.

[X] Identical primitive defects alone do not bound swap rank. When \(D\equiv0\), dividing each pair \((U_i,V_i)\) by its polynomial gcd yields proportional primitive pairs. But every pure wing swap \(B=-A\) of even size has an entirely scalar reduced defect \((P_A-P_B)/X\) downstairs. [T] On the 32-gon over \(\mathbf F_{65537}\) with generator \(-8\), the two disjoint pure wing swaps
\[
(0,1,2,4)\leftrightarrow(16,17,18,20),\qquad
(6,10,25,27)\leftrightarrow(9,11,22,26)
\]
both collide at the chiral pole \(32145\). Their vectors are independent and their folded determinant is identically zero. The rank-faithful transform is instead the logarithmic derivative,
\[
R_d'(X)/R_d(X)=
\sum_{\{y,-y\}}\frac{X(d_y+d_{-y})+y(d_y-d_{-y})}{X^2-y^2}.
\]
Its residues recover both channels. A fixed-pole multiplicative collision does not impose a vanishing derivative.

[P] Across embeddings of the heavy lift, \(p_{\sigma,y}=|\sigma(b-ay)|^2/(4|\sigma(a)|^2)\) has \(p_{\sigma,y}+p_{\sigma,-y}=1\). Hölder gives
\[
C_y=\operatorname{GM}_\sigma(p_{\sigma,y})
     +\operatorname{GM}_\sigma(p_{\sigma,-y})\le1.
\]
Summing the geometric-mean weights over singleton wing choices factors exactly as a product of the \(C_y\). [T] Interval arithmetic gives \(C_y<0.863\) for every antipodal pair on the full polygon and \(C_y<0.570\) for primitive labels.

[P] For a block of labels, the relative trace over the eight extensions of an embedding of \(\mathbf Q(\zeta_{32})\) kills all signed frequencies except \(\sum_i\epsilon_i i=0\bmod8\), with \(\epsilon_i\in\{-1,0,1\}\). Indeed its factor at extension \(h\) is
\[
p_i(h)=\tfrac12-\tfrac14\left(\beta^{-1}y_i\omega^{hi}+
                                    \beta y_i^{-1}\omega^{-hi}\right),
\qquad \omega^8=1.
\]
In a block with distinct finite dyadic valuations modulo eight, a nonempty signed sum has a unique lowest scale, so the mean normalized product is exactly \(2^{-|I|}\). The norm also records the variation the trace drops. In a binary tree of positive leaf weights, if a node's child means are \(M_v(1\pm d_v)\), then
\[
\operatorname{GM}(f)=\operatorname{AM}(f)
 \prod_v(1-d_v^2)^{\Pr(v)/2}.
\]
For complementary primitive residues, a two-wing contrast has relative weights \(M+\tfrac14\cos(\theta+\pi h/2)\). Pairing the four quadratures bounds their geometric mean by \(\sqrt{M^2-1/32}\). The surviving trace term therefore does not pass through the norm at full strength.

[C] These equations suggest a two-copy induction retaining the signed residue profiles, the angular carry, and the mean and imbalance of the norm weight. The even folded factors descend and the odd factors carry the loss. The missing estimate bounds the joint mixed-wing correlation after exact modes are removed; neither the primitive determinant nor the zero Fourier mode supplies that estimate alone.

## 14. Physical interpretation of the orbit

[D] For a circular Bohr orbit, Coulomb force balance is \(\mu v^2/R=\kappa/R^2\), and the quantization condition is \(L=\mu vR=n\hbar\). Hence \(R_n=n^2\hbar^2/(\mu\kappa)\). The useful analogy is phase closure, \(e^{2\pi iL/\hbar}=1\). The arithmetic orbit of a rotation by \(k\) labels on the \(N\)-gon closes after \(N/\gcd(N,k)\) steps. [Bohr model](https://openstax.org/books/university-physics-volume-3/pages/6-4-bohrs-model-of-the-hydrogen-atom)

[D] Maxwell's field equations and the Lorentz force give classical charge dynamics; a transverse velocity in a uniform magnetic field gives a circular radius \(\mu v_\perp/(|q|B)\). The closer analogy for the fold is the Fourier mode on a ring: \(e^{ik(\theta+\pi)}=(-1)^ke^{ik\theta}\). Adding antipodal samples selects the even modes that descend under \(2\theta\); subtracting them selects the odd wing channel. This is an analogy for phase and symmetry, with no physical dynamics needed for the modular argument. [Maxwell and Lorentz force](https://openstax.org/books/university-physics-volume-2/pages/16-1-maxwells-equations-and-electromagnetic-waves), [Fourier wave modes](https://openstax.org/books/university-physics-volume-2/pages/16-2-plane-electromagnetic-waves)
