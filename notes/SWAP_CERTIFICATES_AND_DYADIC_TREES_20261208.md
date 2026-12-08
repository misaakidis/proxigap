# Swap certificates and dyadic trees

8 December 2026. Session findings on (B′), following [round note §§382–384](PRIZE_PROOF_O026_20260902.md). The prize remains open.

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

[P] Normalize the row ratios with one reference row \(R_1=1\). Each other ratio has the form \(R_i=1+\sum_a\rho_{ia}/(X-a)\) with simple poles at labels. An identity \(\sum_i c_i R_i=0\) requires \(\sum_i c_i=0\) and zero residue \(\sum_i c_i\rho_{ia}=0\) at every pole. If there are \(d\) distinct poles, a nonidentity has at most \(d\) shared-column roots, or at most \(d-2\) if \(\sum_i c_i=0\).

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
