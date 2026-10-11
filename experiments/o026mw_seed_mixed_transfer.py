"""o026mw -- the seed square in the true model: around the double diameter a seed's certificate is two openings plus a mixed term, and the
mixed term has the depth of the char-2 square of section 184 below half a turn (framework section 189).

Setting.  A seven-point seed S = r + {x_a, i x_a} + {x_b, i x_b} (three singles r, two quarter-turn pairs; lifts allowed).  Write the second point of
each pair as -u x_a, -w x_b: u = w = 1 is the double diameter, the seed is a corner u, w in {i, -i} (proxigap-f6's M23, proxigap-56's section 182
claim 7).  h_c = 2 - eta_c^2 is the hole factor of section 116.  Folded five-point set: {x_a, x_b} + r (each pair collapsed to one point);
dl = ord(x_a - x_b) = 2^v2(k_a - k_b); d = ord(e1 e4 + e5) - ord(e5) of the folded set (section 186); E = sum of chord depths (o026ic energy).

Claims.
  (1) [P] the exact split.  By section 116 and G_3 = 0, G(u, 1) = -h_b^2 G_5(r + P_a), G(1, w) = -h_a^2 G_5(r + P_b), G(1, 1) = 0, so
              G(S) = O_a + O_b + M,   O_a = -h_b^2 G_5(r + P_a),  O_b = -h_a^2 G_5(r + P_b),
          with M the second difference of G in (u, w), divisible by (u - 1)(w - 1): the openings carry the first order and M everything mixed.
          Checked exactly (double diameter zero, sum identity), and v(O_a) = n + 28 + E(r + P_a) on every seed (five-point lemma, plus v(h^2) = 8).
  (2) [T] transfer of the seed square.  v(M) = 2n + 28 + 2 dl + 2 d, which is n (one turn: the factor 2 and the two openings (u - 1)(w - 1) of depth
          n/2 each) plus the depth of section 184's square delta^2 (xbar_a xbar_b eta_a eta_b)^2 (q1 folded)^2.  Exact on every seed with d < n/2 at
          level 64 (850 of 1000 random seeds, and all four corners of 101 of them: lift-independent) and on all 200 random seeds at level 128;
          a scratch run of 400 seeds at 128 found one exception below n/2.
          d >= n/2 happens only when the folded set holds a top quad (pairs at n/4 crossing at n/8, d = 5n/8 - 4, the sharp case of the five-point
          Pell law); there the true depth moves by -8, 0, +8 according to dl = n/4, n/8, n/16 at 64.  The exception at 128 below n/2 is also a
          folded top quad, with the pair chord dl = n/4 (true mixed term 24 deeper); a top quad at 128 with dl = n/16 and d = 5n/8 - 4 is 8
          shallower (both asserted): carries reach the square only on top quads.
  (3) [T] the birth excess.  Whenever v(O_a + O_b) != v(M), v(G) = min(v(O_a + O_b), v(M)): an even tie of the openings is capped by the mixed
          term.  The cap mu = v(M) - min(v(O_a), v(O_b)) is at most n at 64 and n + 24 at 128 (scratch run of 400); the birth excess over the cheapest
          opening is at most 56 at 64 and 72 at 128.  The remaining case v(O_a + O_b) = v(M) (an O-M tie, where G is deeper) is rare: 12 of 1000 seeds at 64, 2 of 200 at 128.
          At 64: 740 dominated (unequal openings), 210 led by the openings' tie remainder, 38 by the mixed term; at 128: 157, 41, 0.
  (4) [P] at an even tie (v(O_a) = v(O_b), i.e. equal chord sums from the singles to x_a and x_b) the cap is a five-point quantity of the folded
          set:  mu = n/2 + 3 dl + 2 d - E(folded),  checked wherever (2) is exact.
  (5) [T] the cap is linear: over the folded five-point sets of even ties with d < n/2, max mu = 56 at 64 (all class sets), 152 at 128 (25,000
          random class sets) and 312 at 256 (8,000), i.e. mu <= 5n/4 - 8 for n >= 128, attained with the pair chord dl = n/4 (scratch runs of 60,000 and
          30,000 sets agree).  So wherever the transfer (2) is exact and there is no O-M tie, a seed's birth excess over its cheapest opening is
          at most 5n/4 - 8, whatever the openings' tie does.
Runtime: about 2 min.
"""
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import energy  # noqa: E402
import o026kt_square_waves as sw  # noqa: E402

sw.M = 1200
sw.MASK = (1 << 1200) - 1


def seeds(n, rng, count):
    out, cls = [], list(range(1, 2 * n, 4))
    while len(out) < count:
        a, b = rng.sample(cls, 2)
        pa, pb = (a, (a + n // 2) % (2 * n)), (b, (b + n // 2) % (2 * n))
        if len(set(pa) | set(pb)) < 4:
            continue
        r = rng.sample([k for k in cls if k not in pa + pb], 3)
        ks = r + list(pa) + list(pb)
        ok = True
        for x, y in itertools.combinations(ks, 2):
            dd = (x - y) % (2 * n)
            if dd in (0, n) or (dd % n == n // 2 and {x, y} not in ({*pa}, {*pb})):
                ok = False
        if ok:
            out.append((r, pa, pb))
    return out


def q15(ks):
    clmul, xpow = sw.clmul, sw.xpow
    e = [1] + [0] * 5
    for k in ks:
        v = xpow(k) ^ xpow(-k)
        for j in range(5, 0, -1):
            e[j] ^= clmul(v, e[j - 1])
    return clmul(e[1], e[4]) ^ e[5]


def split(C, r, pa, pb):
    n = C.n
    (a, a2), (b, b2) = pa, pb
    da, db = (a + n) % (2 * n), (b + n) % (2 * n)
    G = C.G(r + [a, a2, b, b2])
    Oa, Ob = C.G(r + [a, a2, b, db]), C.G(r + [a, da, b, b2])
    assert all(c == 0 for c in C.G(r + [a, da, b, db]))
    return G, Oa, Ob, C.sub(C.sub(G, Oa), Ob)


def study(n, count, seed, corners=0):
    C = Cyc(n)
    order, xpow = sw.order, sw.xpow
    rng = random.Random(seed)
    dev, kinds = Counter(), Counter()
    mu_max = exc_max = 0
    lift_free = 0
    for t, (r, pa, pb) in enumerate(seeds(n, rng, count)):
        G, Oa, Ob, M = split(C, r, pa, pb)
        vG, va, vb, vM, vO = C.val(G), C.val(Oa), C.val(Ob), C.val(M), C.val(C.add(Oa, Ob))
        assert va == n + 28 + energy(r + list(pa), n) and vb == n + 28 + energy(r + list(pb), n)
        a, b = pa[0], pb[0]
        dl = order(xpow(a) ^ xpow(b))
        d = order(q15([a, b] + r)) - 10
        pred = 2 * n + 28 + 2 * dl + 2 * d
        dev[(d < n // 2, dl, vM - pred)] += 1
        lead = min(va, vb)
        mu_max = max(mu_max, vM - lead)
        if va == vb and vM == pred:
            assert vM - lead == n // 2 + 3 * dl + 2 * d - energy([a, b] + r, n)
        if vO == vM:
            kinds["O-M tie"] += 1
        else:
            assert vG == min(vO, vM)
            kinds["dominated" if va != vb else ("openings" if vO < vM else "mixed")] += 1
        exc_max = max(exc_max, vG - lead)
        if t < corners and d < n // 2:
            vals = set()
            for la in (0, n):
                for lb in (0, n):
                    qa, qb = (pa[0], (pa[1] + la) % (2 * n)), (pb[0], (pb[1] + lb) % (2 * n))
                    vals.add(C.val(split(C, r, qa, qb)[3]))
            assert vals == {pred}, (r, pa, pb, vals, pred)
            lift_free += 1
    return dev, kinds, mu_max, exc_max, lift_free


def cap_max(n, samples):
    cls = list(range(1, n, 4))
    if samples is None:
        src = ((a, b, list(r)) for a, b in itertools.combinations(cls, 2) for r in itertools.combinations([c for c in cls if c not in (a, b)], 3))
    else:
        rng = random.Random(n)
        src = ((lambda s: (s[0], s[1], s[2:]))(rng.sample(cls, 5)) for _ in range(samples))
    v2 = lambda x: (x & -x).bit_length() - 1
    best = {}
    for a, b, r in src:
        five = [a, b] + r
        if any((x - y) % n in (0, n // 2) for x, y in itertools.combinations(five, 2)):
            continue
        if sum(2 ** v2((c - a) % (2 * n)) for c in r) != sum(2 ** v2((c - b) % (2 * n)) for c in r):
            continue
        dl = 2 ** v2((a - b) % (2 * n))
        d = sw.order(q15(five)) - 10
        if d < n // 2:
            best[dl] = max(best.get(dl, -10 ** 6), n // 2 + 3 * dl + 2 * d - energy(five, n))
    return best


def run():
    out = {}
    caps = {64: cap_max(64, None), 128: cap_max(128, 25000), 256: cap_max(256, 8000)}
    assert {n: max(c.values()) for n, c in caps.items()} == {64: 56, 128: 152, 256: 312}, caps
    assert caps[128][32] == 152 and caps[256][64] == 312, caps
    out["cap"] = {n: max(c.values()) for n, c in caps.items()}
    dev, kinds, mu, exc, lf = study(64, 1000, 3, corners=120)
    assert all(k[2] == 0 for k, v in dev.items() if k[0]), dev
    assert {k[1]: k[2] for k in dev if not k[0]} == {4: 8, 8: 0, 16: -8}, dev
    assert mu <= 64 and exc <= 56, (mu, exc)
    assert sum(v for k, v in dev.items() if k[0]) == 850 and lf == 101, (dev, lf)
    assert kinds == {"dominated": 740, "openings": 210, "mixed": 38, "O-M tie": 12}, kinds
    out[64] = (dict(kinds), mu, exc, lf, sum(v for k, v in dev.items() if k[0]))
    dev, kinds, mu, exc, lf = study(128, 200, 2)
    assert all(k[0] and k[2] == 0 for k in dev), dev
    C = Cyc(128)
    for r, pa, pb, shift in (([21, 153, 181], (101, 165), (5, 69), 24), ([25, 9, 185], (193, 1), (233, 41), -8)):
        M = split(C, r, pa, pb)[3]
        dl = sw.order(sw.xpow(pa[0]) ^ sw.xpow(pb[0]))
        d = sw.order(q15([pa[0], pb[0]] + r)) - 10
        assert C.val(M) - (2 * 128 + 28 + 2 * dl + 2 * d) == shift, (r, pa, pb)
    assert mu <= 128 + 24 and exc <= 72, (mu, exc)
    assert kinds == {"dominated": 157, "openings": 41, "O-M tie": 2}, kinds
    out[128] = (dict(kinds), mu, exc, sum(v for k, v in dev.items() if k[0]))
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    res = run()
    print(f"(1)-(4) exact split, mixed depth 2n + 28 + 2 dl + 2 d below half a turn; (kinds, max cap mu, max birth excess, ...) by level: {res}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
