# Odd-coordinate Fourier fold and cross-pattern compensation

Exploratory synthesis, 2026-12-14. This follows the [p-adic fibre-resolution note](P_ADIC_FIBRE_RESOLUTION_20261214.md). The prize is not proved.

## Which coordinate must resolve the fibre

**[P]** At the BLS12-381 scalar prime, \(v_2(r-1)=32\). The label product on \(\mu_{256}\) contributes at most eight bits. Together with the dyadic shifted-product coordinate, these give at most \(2^{40}\) bins for the \(\binom{256}{128}\) midpoint subsets. Some bin therefore has at least \(2^{211.7}\) members, above the roughly \(2^{126.9}\) fibre budget. Dyadic folding is useful as a decomposition of the input polygon. The odd product coordinate has to supply much of the remaining resolution.

**[T]** At conductor 16 and the scalar prime, the largest fibres in the dyadic, odd, and full projections were all 5 at the tested 3-swap pole, all 810 at zero, and all 1 at poles 2 and 3. All projections retained the label-product condition. The dyadic projection split none of the odd fibres at these four poles. This is a horizon test.

## Exact conditional fold [P]

Choose representatives \(y\) for the antipodal pairs. A pair is empty, doubled, or singly occupied. Write \(D\) for doubled pairs and \(S\) for singly occupied pairs. Let \(J\subset S\) mark which singletons choose \(-y\). The shifted product is \(B(D)O(S,J)\), where
\[
B(D)=\prod_{y\in D}(\beta^2-y^2),\qquad
O(S,J)=\prod_{y\in S}(\beta-y)
       \prod_{y\in J}\frac{\beta+y}{\beta-y}.
\]
The formula also holds in any multiplicative quotient. The label product is \((-1)^{|D|+|J|}\prod_{y\in D}y^2\prod_{y\in S}y\). For fixed \(S\), parity \(e=|J|\bmod2\), subset size, and label product, the allowed \(D\) and \(J\) form a Cartesian product: \(D\) avoids \(S\), has the prescribed size and folded label product, and \(J\) can be any subset of \(S\) of parity \(e\). Hence the product-label counting measure in this stratum is an exact multiplicative convolution. A character transforms it into a product of two amplitudes. The orientation amplitude, up to the baseline character phase, is
\[
\tfrac12\left[
\prod_{y\in S}(1+\chi(\rho_y))
+(-1)^e\prod_{y\in S}(1-\chi(\rho_y))
\right],
\qquad \rho_y=(\beta+y)/(\beta-y).
\]
The other amplitude is the fixed-size folded subset sum on the complement of \(S\). Different singleton sets and parities still have to be added coherently.

## Where the collisions occur [T]+[M]

At the scalar-prime 3-swap pole at conductor 16, the odd-coordinate fibre contains no colliding pair within one occupancy pattern \((D,S)\). Of 4,280 colliding pairs, 4,253 change both \(D\) and \(S\) and change the folded product \(B\). The other 27 keep the same doubled set. This distinguishes the target from a proof based only on damping the orientation amplitude inside each pattern.

For each pole, count unordered pairs with equal label product and equal odd shifted product, but distinct folded double products. Shuffle the folded products among subsets within a stratum of fixed label product and **number** of singles. The control preserves both marginal product distributions within each stratum and breaks their pairing.

| Pole | Actual compensating pairs | Median of 16 shuffles |
|---|---:|---:|
| Scalar-prime 3-swap lift | 4,253 | 250 |
| Heavier control over 12289 | 1,141,003 | 1,142,908 |
| Lighter control over 12289 | 1,144,606 | 1,144,481 |

At the scalar-prime lift the shuffled range was 240–277. The exact counts are [T]; the randomized comparisons are [M]. The effect to explain is the coupled equality \(O/O'=B'/B\). Independent bounds on the two marginal spectra do not capture it.

## Closing target [C]

Use the exact conditional convolution to quantify interference **between** distinct singleton sets and parities. A uniform bound has to distinguish accidental alignments from alignments forced by the same algebraic pole or symmetry. The conductor-16 observations constrain that choice of statistic. They give no uniform bound at conductor 256.

## Conditioning on the actual aperture [T]+[M]

Checked the Cartesian product identity including product multiplicities in all 1,338 nonempty strata at each of the three control poles. In the same compensation statistic, repeat the 16 shuffles with increasingly fine conditioning:

| Pole | Actual | Charge and number of singles | Charge and singleton set | Charge, singleton set and parity |
|---|---:|---:|---:|---:|
| Scalar-prime 3-swap lift | 4,253 | 250 | 2,441 | 4,240 |
| Heavier control over 12289 | 1,141,003 | 1,142,717 | 1,141,633 | 1,141,181 |
| Lighter control over 12289 | 1,144,606 | 1,144,653 | 1,145,795 | 1,144,733 |

The shuffle columns are medians. At the scalar-prime pole the finest shuffle ranged from 4,193 to 4,279, enclosing the exact count. The exact conditional convolution is the primary identity. Shuffling its finite sample without replacement gives a diagnostic, not an exact preservation of the joint histogram in each run. The large excess over the coarse shuffle can be recovered by retaining the actual singleton set and orientation parity. A useful estimate should control how the conditional product distributions overlap across these strata.
