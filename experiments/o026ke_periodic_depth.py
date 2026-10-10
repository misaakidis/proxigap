"""o026ke -- the depth as a periodic distribution: Fourier-Schwartz spectrum on the necklace, translation covariance of the certificate, and the Dirac
comb of the excess (framework note section 141).  Runtime about 4 minutes, one core.  Level 64; necklace coordinates of section 139.

(1) [T] Fourier-Schwartz spectrum of the skeleton on the necklace: Walsh coefficients vanish at singletons (rotation invariance), and at pairs they are
    dominated by the antipodal distance (2.56 against -0.25, -0.20, +0.12 at the other distance classes, scratch over all 11,440 words); the whole degree-2,
    rotation-invariant part (least squares on the 8 autocorrelations) explains only R^2 = 0.34 of the variance (rms residual 10.0): the skeleton is a
    high-degree function on the cube, a distribution whose coefficients do not decay.  The harness recomputes on 1,200 words.
(2) [T] Translation covariance: for a common rotation of all points by a chiral step t (t = 0 mod 4), G(ks + t) is a root of unity times G(ks) to depth
    > v(G) + 8 in 914 of 930 cases (30 configurations x 31 rotations), hence the depth is invariant; the 16 exceptions are one two-pair configuration at
    skeleton 44 whose excess drops 72 -> 64 under t = 4 mod 8 (a tie resolved one byte differently); for t = 2 mod 4 (anti-chiral image) the depth is also
    preserved except the same tie, and for odd t (points move to even residues) it is not.  The spectrum of t -> v(G(ks + t)) is pure DC.
(3) [P] The excess is a Dirac comb on 8Z (the unit part on 8Z + 4 and 0), so its characteristic function phi(theta) = <e^{i theta exc}> is exactly 2pi/8-periodic:
    the comb and the periodic transform are the two faces of the quantization of section 113.
"""
import cmath
import itertools
import json
import math
import random
import sys
from collections import Counter
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import coords, energy  # noqa: E402

n, M2 = 64, 128
C = Cyc(n)
dlog = {pow(5, a, 64): a for a in range(16)}
rng = random.Random(141)


def vand(co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[i], co[j]))
    return r


def skeleton(cls):
    eta, _ = coords(C, list(cls))
    s = [0] * n
    for S in itertools.combinations(range(7), 5):
        s = C.add(s, vand(eta, S))
    return C.val(s) - 20 - min(energy(S, n) for S in itertools.combinations(cls, 5))


allc = list(itertools.combinations(range(1, n, 4), 7))
# (1)
sample = rng.sample(allc, 1200)
X, y = [], []
for cls in sample:
    bits = [0] * 16
    for k in cls:
        bits[dlog[k]] = 1
    feats = [1.0] + [sum(bits[i] * bits[(i + d) % 16] for i in range(16)) / (2 if d == 8 else 1) for d in range(1, 9)]
    X.append(feats)
    y.append(skeleton(cls))
X, y = np.array(X), np.array(y, dtype=float)
coef, *_ = np.linalg.lstsq(X, y, rcond=None)
r2 = 1 - (y - X @ coef).var() / y.var()
assert 0.2 < r2 < 0.5 and coef[8] > 5 * max(abs(c) for c in coef[1:8]), (r2, coef)
print("(1) degree-2 rotation-invariant fit of the skeleton: R^2 = %.3f; antipodal coefficient %.2f dominates (others within %.2f)" % (r2, coef[8], max(abs(c) for c in coef[1:8])))

# (2)
ok, exc_changes = 0, Counter()
for cls in rng.sample(allc, 30):
    ks = [k + n * rng.randint(0, 1) for k in cls]
    G0 = C.G(ks)
    v0 = C.val(G0)
    for t in range(4, M2, 4):
        Gt = C.G([(k + t) % M2 for k in ks])
        best = max((C.val(C.sub(Gt, C.mul(C.mono(j), G0))) or 10 ** 6) for j in range(0, M2, 4))
        if best > v0 + 8:
            ok += 1
            assert C.val(Gt) == v0
        else:
            exc_changes[(t % 8, C.val(Gt) - v0)] += 1
assert ok >= 880 and all(k == (4, -8) for k in exc_changes), (ok, exc_changes)
print("(2) G(ks + t) is a root-of-unity multiple of G(ks) in %d/930 chiral rotations; exceptions %s (ties, t = 4 mod 8, one byte)" % (ok, dict(exc_changes)))

# (3)
excs = []
for cls in rng.sample(allc, 200):
    ks = [k + n * rng.randint(0, 1) for k in cls]
    excs.append(C.val(C.G(ks)) - n - 28 - min(energy(S, n) for S in itertools.combinations(cls, 5)))
assert all(e % 8 == 0 for e in excs)
phi = lambda th: sum(cmath.exp(1j * th * e) for e in excs) / len(excs)
assert abs(phi(0.37) - phi(0.37 + 2 * math.pi / 8)) < 1e-12
print("(3) the excess comb on 8Z has a 2pi/8-periodic characteristic function")
print("o026ke OK")
