# The odd ideals of the margin-2 minor at conductor 16 (2026-10-21)

Harness `experiments/o026wj_minor_ideal_census.py` (about 15 s) checks the counts below. The pictures at one prime are `experiments/o026wk_prime113_plots.py`, written to `notes/o026_scripts/sporadic_small_prime_20261021/`. Tags as in `AGENTS.md`. The characteristic-zero zero set of this window is the 296 structured sets of `experiments/o026vu_conjAB_check.py`. The prize is not proved.

**Setting.** \(N = 16\), \(t = 6\), \(D = e_1 e_4 - e_5\) on all \(C(16, 6) = 8008\) six-subsets of \(\mu_{16}\). The power basis is \(1, \zeta, \ldots, \zeta^7\) with \(\zeta^8 = -1\). A **signature** of a nonzero minor is the list of odd prime ideals dividing the principal ideal \((D)\), with multiplicity. The **shape** of a set is the number of antipodal pairs it contains, together with its Johnson distance \(6 - |T \cap S|\) to the nearest characteristic-zero zero. Every nonzero minor has \(v_{1-\zeta} \ge 3\).

There is no characteristic-zero sporadic on this window. The 296 zeros are 56 antipodal triple-pairs and 240 sets made of one \(\mu_4\)-coset plus two singles. An **accident** is a nonzero minor that lies in some prime ideal.

## 1. Accidents at one non-Fermat prime `[T]`

The prime is \(p = 113\) (\(1 \bmod 16\)). At the degree-one prime \(\mathfrak p = (113, \zeta - \omega)\) there are **80** accidents.

- Every one is at distance 2 from a structured zero: it shares 4 of its 6 points with one.
- None of them contains a full \(\mu_4\)-coset.
- 32 contain no antipodal pair, and the odd part of \(N(D)\) is \(7^2 \cdot 113\).
- 48 contain one antipodal pair, and the odd part is \(113\).

The same split, read by Galois, is the whole prime above 113. The norm \(113\) occurs for 384 minors and \(7^2 \cdot 113\) for 256, which is \(8 \cdot 48\) and \(8 \cdot 32\): one block for each of the eight prime ideals above 113, and no minor is divisible by \(113^2\).

**Archimedean place `[M]`.** The four plots average or continue the same 80 sets.

- `circle_occupancy.png`. Structured zeros, accidents, and generic sets each contain every 16th root about \(3/8\) of the time. The circle does not show a preferred root.
- `value_plane.png`. At the principal embedding the structured zeros sit at the origin. The accidents sit in the same band as generic minors, on the line \((1/8)\log_2 113\). Vanishing at 113 is not a small complex value at \(\zeta_{16}\).
- `polar_continuation.png` and `trajectories.png`. Writing \(f(\theta) = \sum c_k e^{ik\theta}\), the accidents pass closer to 0 than generic minors do: median minimum \(0.053\) against \(0.190\) on a sample of 400. A generic minor makes a large loop; an accident makes a tight loop about the origin. The close approach sits between the roots of unity.

**Coefficient length `[T]`.** The shortest accident has squared coefficient length 8. Of the 7632 minors that do not vanish at \(\omega\), 1568 are strictly shorter and 272 are equal. The accidents are not the short vectors of the ideal.

## 2. Fourteen odd norms `[T]`

The odd part of \(N(D)\) takes fourteen values on the 7712 nonzero minors, and no others.

| odd part | sets | antipodal pairs | distance |
|---|---:|---|---|
| \(1\) (a power of 2) | 2720 | 0, 1 or 2 | 1 or 2 |
| \(17\) | 1920 | 0 or 1 | 1 or 2 |
| \(17^2\) | 640 | 0 or 1 | 2 |
| \(7^2\) | 512 | 0 or 1 | 1 or 2 |
| \(113\) | 384 | 1 | 2 |
| \(7^2 \cdot 113\) | 256 | 0 | 2 |
| \(7^2 \cdot 17\) | 256 | 0 | 2 |
| \(3^4\) | 256 | 1 | 1 |
| \(1009\) | 128 | 0 | 2 |
| \(353\) | 128 | 1 | 2 |
| \(17 \cdot 433\) | 128 | 0 | 2 |
| \(7^4\) | 128 | 0 | 2 |
| \(4513\) | 128 | 1 | 2 |
| \(1777\) | 128 | 1 | 2 |

The only odd primes that divide any minor are \(3, 7, 17, 113, 353, 433, 1009, 1777, 4513\). The exponents are the residue degrees in \(\mathbb Q(\zeta_{16})\): \(3\) has degree \(4\), so a prime ideal has norm \(81\); \(7\) has degree \(2\), so a prime ideal has norm \(49\); the other seven primes are \(1 \bmod 16\), so a prime ideal has norm \(p\). Distance 1 occurs only for the odd parts \(1\), \(17\), \(7^2\), and \(3^4\).

## 3. The accidents fill the ideal `[T]`

Unramified place, one prime. The ideal \((113, \zeta - \omega)\) has covolume \(113\). The 48 accidents whose odd part is exactly \(113\) span a lattice of covolume \(904 = 8 \cdot 113\), and so do all 80 accidents together. That lattice is \(\mathfrak p_{113} \cap (1 - \zeta)^3\). The 32 accidents also divisible by \(7^2\) span the full further intersection, of covolume \(904 \cdot 49\).

Reduction inside this lattice returns short elements of the ideal. The accidents generate the whole module, and section 1 records that they are not its short vectors.

## 4. The signature `[T]`

There are **111** signatures.

**98 signatures, 2560 sets, have a single shape.** They are every product of two odd prime ideals, every square, and every prime ideal above \(3\), \(113\), \(353\), \(433\), \(1009\), \(1777\), and \(4513\).

| signature | signatures | sets each | pairs | distance | \(v_{1-\zeta}\) |
|---|---:|---:|---:|---:|---|
| one prime above \(3\) | 2 | 128 | 1 | 1 | 3 |
| one prime above \(113\) | 8 | 48 | 1 | 2 | 3 (32 sets) or 6 (16) |
| \(\mathfrak p_{17}^2\) | 8 | 32 | 0 | 2 | 3 |
| \(\mathfrak q_7^2\) | 4 | 32 | 0 | 2 | 3 |
| \(\mathfrak q_7 \cdot \mathfrak p_{113}\) | 8 | 32 | 0 | 2 | 3 |
| \(\mathfrak q_7 \cdot \mathfrak p_{17}\) | 8 | 32 | 0 | 2 | 6 |
| two primes above \(17\), a conjugate pair | 4 | 32 | 0 | 2 | 3 |
| two primes above \(17\), not conjugates | 16 | 16 | 1 | 2 | 3 |
| \(\mathfrak p_{17} \cdot \mathfrak p_{433}\) | 8 | 16 | 0 | 2 | 3 |
| one prime above \(1009\) | 8 | 16 | 0 | 2 | 6 |
| one prime above \(353\), \(1777\), or \(4513\) | 8 each | 16 | 1 | 2 | 3 |

A block of 16 sets in this table is one orbit under \(x \mapsto kx + b\) with \(k\) odd. A block of 32 is one or two such orbits. Each prime above \(113\) is three orbits, and each prime above \(3\) is two.

One prime ideal is coarser than the signature. Each prime above \(113\) contains 80 minors: the 48 whose signature is exactly that prime, and the 32 whose signature is that prime times a prime above \(7\). Those two blocks have different pair-counts. The signature separates them.

**Conjugation above 17 `[T]`.** Among minors divisible by two distinct primes above 17, a conjugate pair occurs for 128 sets and every one of them has no antipodal pair; a non-conjugate pair occurs for 256 sets and every one of them has one antipodal pair.

**13 signatures, 5152 sets, stay mixed.** They are the empty signature (2720 sets, no odd prime ideal), each of the eight primes above 17 (240 sets each), and each of the four primes above 7 (128 sets each).

## 5. The three mixed places `[T]`

**One prime above 17.** The \((1 - \zeta)\)-valuation splits each signature of 240 into three shapes.

| \(v_{1-\zeta}\) | sets | pairs | distance | affine orbits |
|---:|---:|---:|---:|---:|
| 4 or 5 | 192 | 1 | 1 | 12 |
| 6 or 8 | 32 | 0 | 2 | 2 |
| 10 | 16 | 1 | 2 | 1 |

**One prime above 7.** Valuation separates two of the three shapes and leaves the third split.

| \(v_{1-\zeta}\) | sets | pairs | distance | affine orbits of the shape |
|---:|---:|---:|---:|---:|
| 4 | 64 | 1 | 1 | 2 |
| 3 | 32 | 1 | 2 | both distance-2 cells together: 2 orbits |
| 8 | 16 | 0 | 2 | 1 |
| 8 | 16 | 1 | 2 | 1 |

At valuation 8 the two orbits are visibly different on residues modulo 4. The orbit with no antipodal pair meets three residue classes, two points in each (three pairs at distance 4). The orbit with one antipodal pair meets all four classes, with occupancies \((2, 2, 1, 1)\). Neither orbit is a reflection.

**No odd prime.** The 2720 minors of 2-power norm, in 34 affine orbits. Valuation runs from 3 to 11, and a single valuation still contains several shapes. At valuation 3 there are three: no pair at distance 2 (128), one pair at distance 1 (256), and two pairs at distance 1 (576). The full split is:

| pairs | distance | \(v_{1-\zeta}\) | sets |
|---:|---:|---|---:|
| 0 | 2 | 3, 8 | 128, 64 |
| 1 | 1 | 3, 4 | 256, 256 |
| 1 | 2 | 6, 8, 10, 11 | 128, 192, 64, 192 |
| 2 | 1 | 3, 4, 5, 6, 8 | 576, 256, 256, 288, 64 |

Both the 2-power minors and the odd signatures occupy the valuations \(3, 4, 5, 6, 8, 10\). Sharp content is not the condition that an odd prime divides the norm. The ramified place and the unramified place are independent on this window.

## 6. Reading `[D]`

On this window the odd signature names the shape whenever the signature is a product, a square, or a prime ideal above \(3\) or above a prime at least \(113\). Those classes are one or two affine orbits, except the primes above \(3\) and \(113\).

The signature does not name the shape for divisibility by \(2\), by \(7\), or by \(17\): the ramified prime, the prime of residue degree 2, and the smallest completely split prime. Inside a prime above 17 the ramified valuation finishes the split. Inside a prime above 7 it leaves two orbits at valuation 8. On the pure 2-power minors it does not finish the split at any valuation.

Round note §224 finds that the dominant sporadic shape at conductor 32 is supported on the same two odd primes, \(7\) and \(17\). The census here is the horizon of that observation for one margin-2 minor: those two primes, and the prime above 2, are exactly the signatures that still contain more than one shape. It does not count the sporadics at the prize.
