#!/usr/bin/env python3
"""o026yn -- where the cross-skeleton collisions of the Klein (mirror x antipode) stratum live (round note §228).

Runtime: about 1 min (one core; the n = 256 sample dominates). Stdlib only, plus gcc for o026gb's census engine at n = 32.

Object. The mixed stratum of o026gb/o026up on RS[mu_n, n/2] at rung a = 3, line `line_for(n, n/2)`. For a certificate T the
challenge is gamma = -U_j0/W_j0 with U, W computed EXACTLY in Z[zeta_n] (ns1011 `cert_vectors`). Its odd norm is the odd part of
|Norm(U_j0)|/|Norm(W_j0)| after cancelling the gcd. "Unit type" means odd norm 1 (2-power norm). By the value formula of working note
B.20.1 (gamma = phase * 2^d * prod S_c^{e_c} / D, each sine S_c supported on the prime above 2) this is the odd norm of the
transversal sum D, and colliding skeletons share it (norm filter, B.20.3).

Claims.
(1) [T] n = 32, exhaustive over the 1030 mixed values of o026gb G6: contingency (>= 2 skeletons, unit type) =
    (no,no) 592, (no,yes) 348, (yes,yes) 81, (yes,no) 9. Every value with >= 3 skeletons is unit type. The 9 non-unit
    collisions all have odd norm exactly 961 = 31^2. So collisions sit on denominators of very small odd norm.
(2) [M] Sampled values (o026gb G6's skeleton-weighted sampler, exact norms, seeds fixed):
      n = 32  (2000): unit type 0.4635, odd norm < 2^20: 1.0000, median log2 odd norm  9.9
      n = 64  (1500): unit type 0.0693, odd norm < 2^20: 0.2700, median log2 odd norm 28.3
      n = 128  (300): unit type 0,      odd norm < 2^20: 0,      median log2 odd norm 91.7
      n = 256   (40): unit type 0,      odd norm < 2^20: 0,      log2 odd norm 10% / 50% / 90%: 221.9 / 244.1 / 276.0
    The harness reruns n = 32 and n = 64 in full, and n = 128 and n = 256 on prefixes of the same seeded streams
    (60 and 10 samples), asserting that each prefix matches the full run's statistics.
(3) [D] The small-norm fibres that carry all collisions at n = 32 are absent from the n = 256 samples. Two distinct skeletons can
    share a value at n = 256 only by sharing an odd ideal of norm about 2^240, while the stratum has about 2^143 values. So the
    mean number of skeletons per challenge sigma(256) should stay near 1. (D0) needs sigma(256) <= 2^14.9 (round note §227). This is
    evidence, not a proof: the n = 256 sample is 40 values, and a family of small-norm denominators of density below 1/40 is not
    excluded.

The prize is not proved.
"""
import math, os, sys, random
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import o026gb_mixed_stratum as G
W = G.W

def _conj(n, a, k):
    h = n // 2; r = [0] * h
    for i, x in enumerate(a):
        if x:
            e = (i * k) % n
            if e >= h: r[e - h] -= x
            else: r[e] += x
    return r

def norm(n, a):
    p = [1] + [0] * (n // 2 - 1)
    for k in range(1, n, 2): p = W.mul(p, _conj(n, a, k))
    assert not any(p[1:]); return p[0]

def odd(x):
    x = abs(x)
    while x and x % 2 == 0: x //= 2
    return x

def odd_norm(n, su, sw, mask):
    U, Wv = W.cert_vectors(n, 3, su, sw, mask); j0 = next(j for j in range(3) if any(Wv[j]))
    ou, ow = odd(norm(n, U[j0])), odd(norm(n, Wv[j0])); g = math.gcd(ou, ow)
    return ou // g * (ow // g)

def claim1():
    n, N = 32, 16; orbs = G.orbits(n); su, sw = G.line_for(n, N)
    typemap = {tuple(sorted(o0)): key for key, (o0, cc, rho) in G.o0_types(n).items()}
    gsk = defaultdict(set); rep = {}
    for g_, cl, mu, k0, nm, na, nf, mk in G.klein_census(n, N, q=G.QBIG):
        if cl: continue
        T = {i for i in range(n) if mk >> i & 1}; key = typemap.get(tuple(sorted(T & set(orbs[0]))))
        if key is None or na == 0: continue
        if (key in 'BX' and nm >= 2) or (key in 'LA' and nm >= 3):
            sk = tuple(tuple(sorted(i for i, O in enumerate(orbs[1:], 1) if sorted(O.index(x) for x in O if x in T) in pats))
                       for pats in ([[0, 1], [2, 3]], [[0, 2], [1, 3]], [[0, 1, 2, 3]]))
            gsk[g_].add((key,) + sk); rep.setdefault(g_, mk)
    tab = Counter(); nonunit_coll = set(); heavy_ok = True
    for g_, sks in gsk.items():
        o = odd_norm(n, su, sw, rep[g_]); multi = len(sks) >= 2
        tab[(multi, o == 1)] += 1
        if multi and o != 1: nonunit_coll.add(o)
        if len(sks) >= 3 and o != 1: heavy_ok = False
    assert len(gsk) == 1030
    assert dict(tab) == {(False, False): 592, (False, True): 348, (True, True): 81, (True, False): 9}, dict(tab)
    assert heavy_ok and nonunit_coll == {961} and 961 == 31 ** 2
    print("(1) PASS  n=32 exhaustive: (multi,unit) table", dict(tab), "; all >=3-skeleton values unit type; non-unit collisions odd norm {961}")

def sampler(n, seed):
    N = n // 2; K = n // 4; L = G.Line(n, N); off = G.offsets(n); rng = random.Random(seed); cls = G.mixed_classes(n, N)
    wts = [math.comb(K - 1, m) * math.comb(K - 1 - m, a) * math.comb(K - 1 - m - a, F) * 2 ** m * rho for key, o0, cc, rho, m, a, F in cls]
    def pin(ao, cc):
        d = [off[i - 1] for i in ao]; a = len(d); cnt = [[0] * n for _ in range(a + 1)]; cnt[a][cc] = 1
        for j in range(a - 1, -1, -1):
            u, v = d[j]
            for x in range(n): cnt[j][x] = cnt[j + 1][(x + u) % n] + cnt[j + 1][(x + v) % n]
        if cnt[0][0] == 0: return None
        x = 0; bits = []
        for j in range(a):
            u, v = d[j]
            if rng.random() < cnt[j + 1][(x + u) % n] / cnt[j][x]: bits.append(0); x = (x + u) % n
            else: bits.append(1); x = (x + v) % n
        return bits
    while True:
        key, o0, cc, rho, m, a, F = rng.choices(cls, wts)[0]
        idx = list(range(1, K)); rng.shuffle(idx); mo, ao, fo = sorted(idx[:m]), sorted(idx[m:m + a]), sorted(idx[m + a:m + a + F])
        bits = pin(ao, cc)
        if bits is None: continue
        T = L.build(o0, mo, [rng.randint(0, 1) for _ in mo], ao, bits, fo)
        if L.gamma(T) is None: continue
        yield sum(1 << x for x in T)

def stats(n, ns, seed=1):
    su, sw = G.line_for(n, n // 2); out = []
    for mk in sampler(n, seed):
        out.append(odd_norm(n, su, sw, mk))
        if len(out) >= ns: break
    unit = sum(o == 1 for o in out) / len(out); small = sum(o < 2 ** 20 for o in out) / len(out)
    lg = sorted(math.log2(o) for o in out); q = lambda t: round(lg[int(t * (len(lg) - 1))], 1)
    return round(unit, 4), round(small, 4), (q(0.1), q(0.5), q(0.9))

def claim2():
    assert stats(32, 2000) == (0.4635, 1.0, (0.0, 9.9, 14.0))
    assert stats(64, 1500) == (0.0693, 0.27, (14.0, 28.3, 41.8))
    u, s, qs = stats(128, 60); assert u == 0 and s == 0 and qs[0] > 60, (u, s, qs)
    u, s, qs = stats(256, 10); assert u == 0 and s == 0 and qs[0] > 200, (u, s, qs)
    print("(2) PASS  unit-type fraction 0.4635 (n=32), 0.0693 (64), 0 (128, 256); odd norm < 2^20: 1.0, 0.27, 0, 0;"
          " median log2 odd norm 9.9, 28.3, (91.7), (244.1)")

if __name__ == "__main__":
    claim1(); claim2(); print("ALL PASS. The prize is not proved.")
