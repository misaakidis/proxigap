# Smooth-domain Fourier reductions for the fibre bound

2026-12-14. This is the synthesis of the closing-mechanism exploration. The earlier notes cover [local resolution](P_ADIC_FIBRE_RESOLUTION_20261214.md), [short-swap certification](SHORT_SWAP_LIFT_CERTIFICATES_20261214.md), and [the odd-coordinate fold](ODD_COORDINATE_FOURIER_FOLD_20261214.md). The target in this note is an off-domain product-fibre bound at \(n=256\), \(r\) the BLS12-381 scalar prime. **The prize is not proved.**

## 1. Resolve angular charge before using collision energy [P]

Let \(N=n/2\), \(C=\binom nN\), and write \(F_\beta(c,g)\) for the fibre with label charge \(c\in\mathbb Z/n\mathbb Z\) and shifted product \(g\). Put \(C_c=\sum_g F_\beta(c,g)\) and \(E_c(\beta)=\sum_g F_\beta(c,g)^2\). A single fibre has size at most \(\sqrt{E_c(\beta)}\). Project onto \(c\) before using Parseval, so other charge sectors do not consume its budget.

For an ordered disjoint valid swap of size \(s\), let \(R\) be the \(2s\) deleted labels and \(k=N-s\). An energy contribution at charge \(c\) counts \(k\)-element common cores of the appropriate remaining charge. The trivial character contributes exactly \(\binom{2k}{k}/n\) per swap. For a charge character \(\psi\), the other contribution is the coefficient of \(t^k\) in \(\prod_{y\notin R}(1+t\psi(y))\), with a unit phase accounting for the swap charge.

At \(n=256\), every nontrivial charge character has even order. Each intact opposite pair contributes \(1-t^2u^2\), and deleting \(2s\) sites breaks at most \(2s\) pairs. For \(s\le64\), taking absolute values coefficientwise gives
\[
A_s=[x^{128-s}](1+x^2)^{128-2s}(1+x)^{2s},
\qquad
\epsilon_s=\frac{255A_s}{\binom{256-2s}{128-s}}.
\]
The relative error of sharing the common cores equally among charges is at most \(\epsilon_s\). Exact binomial arithmetic gives \(\epsilon_s<0.004\) for \(0\le s\le56\), including the diagonal. At \(s=58,60\) the bounds are about \(0.0575,0.942\).

With \(W_s\) the exact normalized energy excess at swap length \(s\) from §390 of the [round note](PRIZE_PROOF_O026_20260902.md),
\[
\frac{E_c(\beta)}C
\le \frac{1.004}{256}\left(1+\sum_{1\le s\le56}W_s(\beta)\right)
+\sum_{s>56}W_s(\beta).
\]
This buys almost eight bits in energy for the short component, or four bits in the square-root fibre bound. In the absence of a long tail the short-swap energy budget is on the order of \(10^3\). The sum over charges has budget \(B^2/C\approx 4.12\) before extracting the diagonal, for \(B=r2^{-128}\).

### Profile-specific damping, including the long tail [P]

For \(d=2,4,\ldots,256\), let \(a_{d,j}\) be the count of surviving indices in class \(j\bmod d\). Put
\[
b_d=\sum_{j<d/2}|a_{d,j}-a_{d,j+d/2}|,\qquad m_d=(2k-b_d)/2.
\]
The \(d/2\) characters of exact order \(d\) have this same opposite-pairing profile. Their normalized core error is at most
\[
\eta_d(R)=\frac{[x^k](1+x^2)^{m_d}(1+x)^{b_d}}{\binom{2k}{k}}
\le\min\{1,(2k+1)2^{-m_d}\}.
\]
For order two and \(b\) negative signs among the survivors, the true signed coefficient divided by \(\binom{2k}{k}\) is zero for odd \(b\), and otherwise is \((-1)^{b/2}\binom{k}{b/2}/\binom{2k}{b}\). The prescribed-charge count for \(R\) is bounded above by \(\binom{2k}{k}(1+\sum_d(d/2)\eta_d(R))/256\).

For \(\widehat{1_R}\) the unnormalized Fourier transform of the deleted support, the opposite-class projection satisfies
\[
b_d^2\le H_d(R):=\sum_{\substack{0\le u<d\\u\text{ odd}}}
|\widehat{1_R}(256u/d)|^2.
\]
This follows by Parseval on the opposite-class differences and Cauchy–Schwarz. If \(\mathcal R_s\) is the set of valid ordered swaps of length \(s\) and \(\mathcal H_{s,d}\) sums \(H_d\) over those swaps, then for \(0<\tau\le2k\),
\[
\sum_{\mathcal R_s}\eta_d
\le |\mathcal R_s|\min\{1,(2k+1)2^{-k+\tau/2}\}
+\mathcal H_{s,d}/\tau^2.
\]
A uniform support of size \(2s\) has expected power \(2s(256-2s)/255\) per nontrivial frequency. This is a control baseline rather than a hypothesis about valid swaps.

**[T]+[M]** At the same scalar-prime 3-swap lift, the peak-to-mean ratio of exact off-diagonal charge energy was \(1.057944\) at conductor 16 (all lengths), \(1.000037477\) at 32 (lengths 3–5), and \(1.000000004\) at 64 (lengths 3–4). Fourier band powers were evaluated numerically. At 64 the 4-swap supports had nine times the uniform reference power in the sign band, while their charge energy ratio was about \(1.000000007\). Opposite-pair cancellation absorbs substantial support bias when the common core is large. At the small \(12289\) control the 7-swaps had peak-to-mean ratio 8 but normalized total weight only \(0.000622\).

## 2. Global pole average and pointwise residual [P]

For \(X_c(\beta)=E_c(\beta)-C_c\), each pair at charge \(c\) and swap distance \(s\) contributes at at most \(s-2\) nonzero off-domain poles, by the degree of its cancelled equation. If \(C_{c,y}\) counts the charge-\(c\) subsets containing \(y\), then
\[
\sum_{U,V\text{ of charge }c}|U\setminus V|
=128C_c^2-\sum_y C_{c,y}^2\le64C_c^2.
\]
Consequently \(\sum_\beta X_c(\beta)\le62C_c^2+2C_c\). The number of poles with a fibre exceeding \(B\) is bounded by
\[
\frac{62\sum_c C_c^2+2C}{B^2-\max_c C_c},
\]
roughly \(0.65\%\) of the poles at the scalar prime. This is a global estimate, with no exclusion of a rare large pole.

If \(E\) is the swap energy at one pole and \(w_i\) are energies assigned to mutually distinct resolved branches, put \(M=\max_i w_i\), taking \(M=0\) for no resolved branch. Then
\[
E(E-M)\le E^2-\sum_iw_i^2.
\]
The right side includes unresolved energy and cross-branch agreement. A pointwise bound would control how much energy escapes the strongest branch.

**[T]+[M]** In the conductor-16 sweep of 3- and 4-swap roots, the normalized pole second moments were about \(1.0002,1.0005,1.0051,4.4217\) at \(97,113,257,12289\), respectively. Samples of swap pairs at the eight brightest poles found a tracked characteristic-zero common factor in \(11,2,24,384\) of 384 pairs, respectively. At \(12289\), exact GCD checks on every equation at all 128 tied brightest poles showed a common linear factor at each. These poles contributed 64.8% of the second moment. The next band of 16 poles has common quadratic factors.

**[T]** Resolving the simple roots at one or two extra digits and removing each pole's strongest branch gave residual maxima \(62216,24780,980\) at \(97,257,12289\), against original maxima \(70616,30940,8400\) in integer common-core weights. The residual squared sums were \(77.1\%,60.3\%,3.86\%\) of the original squared sums. The strongest branches preserved all energy at the brightest \(12289\) poles. Singular roots were counted as unresolved. These are 3- and 4-swap control results.

## 3. Rank, phase sectors, and switch cancellation

- **[P]+[T] Coefficient rank.** If a residue fibre's monic locators have affine coefficient rank \(d\), then its size is at most \(\binom nd\). Within that affine space, \(d\) independent root evaluations pin each locator. Two locators cannot choose the same set of \(d\) independent evaluations. At 256, rank at most 29 suffices for the budget. In representative conductor-16 fibres at \(97,113,257\), the 3-swap differences already spanned characteristic-zero rank 7 and residue rank 6. Longer differences added no directions. At the heavier \(12289\) control, the ranks were 3 or 4 and preserved on reduction.
- **[P]+[T] Boolean rank.** An affine space of dimension \(d\) contains at most \(2^d\) Boolean points, by projection onto information coordinates. An oversized fibre needs at least 127 indicator directions. If the short-swap span has dimension \(d_s\) and there are \(C_s\) occupied quotient classes, then \(F\le 2^{d_s}C_s\). In the representative large conductor-16 fibres, swaps up to length four span all indicator differences. The graph may be disconnected even when the short differences span the whole fibre.
- **[T] Integral phase sectors.** Saturation adds genuine product obstructions. For the representative \(97\) and \(257\) fibres the Smith indices at cutoff four were 2 and 8, while the cutoff-three spans were saturated. At \(97\), 26 half-subsets in the rational slice split into sectors of sizes 18 and 8. At \(257\), 90 split into sizes \(14,14,11,11,10,10,10,10\). Explicit saturation witnesses had shifted-product orders 2 and, at \(257\), successively 2, 4 and 8. The product homomorphism on the saturation factors through the finite lattice quotient.
- **[T]+[M] Switch cancellation.** At \(97\), the sector imbalance lies among 14 vertices isolated under 2-swaps. At \(257\), an 82-member 2-swap component has phase populations \(11,11,10,10,10,10,10,10\). Allowing 3-swaps saturated all smaller-sector matchings in both controls. Pairing exactly opposite character phases left an upper bound of 19 on the largest \(257\) sector. Validated, time-limited covers by blocks of independent switches improved the bound to 17, versus actual 14. A block contributes \(\chi(g_0)\prod_i(1+\chi(g_i))\). The improvement was in order-eight modes. Bounding the blocked configurations uniformly is open.
- **[T] Conditional overlaps.** The twenty largest scalar-prime 3-swap fibres at conductor 16 each contain five singleton-set/parity patterns. Of their 200 pair incidences, 62 are between patterns with only one shared product in the full census. Of 1,350 pairwise-overlap triangles, 287 have no common product. A graph of pairwise overlaps cannot substitute for common-output intersections.

## 4. Pointwise mixed pairs forced by Johnson balls [P]

Partition one residue fibre of size \(F\) into disjoint exact-lift classes of sizes \(F_i\), leaving unresolved members as singletons if desired. Call an ordered pair mixed if it crosses classes. With \(t\) the Johnson radius, let
\[
V_t=\sum_{j=0}^t\binom{128}{j}^2
\]
be a ball's volume and \(I_t(s)\) the intersection size of two radius-\(t\) balls whose centers have swap distance \(s\). Count incidences between fibre members and ball centers, then use Cauchy–Schwarz on the counts at the centers. Expanding the squares and subtracting the same-class contributions gives
\[
\sum_{U,U'\ {\rm mixed}}I_t(d(U,U'))
\ge V_t\left(F^2V_t/C-\sum_iF_i^2\right).
\]
If \(F_i\le L\), this forces at least \(F(FV_t/C-L)\) ordered mixed pairs at distance at most \(2t\) whenever the expression is positive. In particular, excluding all mixed pairs through distance \(2t\) implies \(F\le LC/V_t\).

At the scalar-prime budget, class caps \(1,2^{10},2^{20},2^{32}\) give sufficient distance cutoffs \(30,34,38,42\), respectively. These class caps are conditional examples. Short resultant certificates cover only the beginning of this range.

## 5. Interpretation and the closing gap

**[D]** The diffraction picture is useful for choosing the observable: resolve angular charge, then track common output in the odd product channel. Squared amplitudes count pairs; a shared-product triple requires one actual output in all three views. The [Leopoldt–Gross–Kuz'min preprint](https://github.com/openai/math/blob/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026/paper.pdf) motivates retaining information jointly across several views. Its claimed regulator rank theorem concerns exact logarithmic dependence. Its ineffective quantitative threshold gives no finite-level short-swap exclusion at the scalar prime.

**[C]** The most direct closing target is a pointwise upper bound for the Johnson-overlap-weighted mixed pairs, or for the charge-resolved energy that escapes all large certified branches. Count repeated characteristic-zero factors by structure. Charge accidental coincidences to joint elimination at the selected prime, after common factors are removed. A pair of small resultants or a global moment estimate cannot by itself rule out a rare residual spike. The present results give the angular kernel, finite-depth lift certificates, and a necessity theorem for medium mixed swaps. The effective arithmetic bound at lengths around 30–42, and control of the remaining long tail, are open.

### Reproduction pointers

The additional control scripts used during the session were scratch files. Their main enumeration rules are given above. The energy sweeps enumerate disjoint swaps, count allowed common cores by charge, and use exact binomial weights. The branch sweeps lift each simple root with the modular derivative, keep singular cases unresolved, and certify sampled branches by cyclotomic GCD. The affine and torsion tests use exact rank and Smith normal form on indicator differences. The phase-switch controls enumerate half-subsets in each rational slice and validate covers or matchings before using their bounds. No exploratory script is added by this note.
