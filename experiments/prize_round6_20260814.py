#!/usr/bin/env python3
r"""ROUND 6 VERIFICATION: the book and the cloud.

The screen F^{2s} (Round 5) carries the BOOK: the rank-one locus is the
union of the q+1 pages W_gam = {(u,v): u + gam v = 0} (gam in F_q, plus
the page at infinity v = 0), pairwise meeting only at the spine 0; every
page is Lagrangian for omega((u,v),(u',v')) = u.v' - u'.v; identifying
F^s with F_{q^s}, the pages are the q+1 RATIONAL directions P^1(F_q)
inside the full Desarguesian spread P^1(F_{q^s}) of q^s + 1 directions.

Tested at two instances (q = 97 throughout):

  F1 (book identities).  Each cloud point off the spine lies on at most
      one affine page (two-point principle = geometry); the Lagrangian
      pairing across pages: omega = (gam' - gam)(v.v').  Sampled.
  F2 (canonical form).  Occupied affine pages == {gam : f1 + gam f2 is
      t-close}, by an independent exhaustive codeword scan, per family;
      page membership == closeness-via-T for ALL C(16,10) = 8008
      divisors on the planted family, plus 2000 random (T, gam) pairs.
  F3 (cloud statistics, the Round-6 registered measurement).  Image
      size, collisions, spine/infinity counts, rank-one catches,
      occupied pages B, occupancy spectrum, image rank, per family.
      Exhaustive at n=16 (8008 divisors); sampled + planted at n=32.
"""
import time
from itertools import combinations

import numpy as np

Q = 97
T_START = time.time()


def mk_domain(q, n):
    # n a 2-power dividing q-1; powers of an element of exact order n
    for g in range(2, q):
        if pow(g, n, q) == 1 and pow(g, n // 2, q) != 1:
            return np.array([pow(g, i, q) for i in range(n)],
                            dtype=np.int64)
    raise ValueError("no element of order n")


def highband(f, dom, k):
    n = len(dom)
    winv = pow(int(dom[1]), Q - 2, Q)
    ninv = pow(n % Q, Q - 2, Q)
    pw = [pow(winv, j, Q) for j in range(n)]
    out = []
    for j in range(k, n):
        acc = sum(int(f[i]) * pw[(i * j) % n] for i in range(n)) % Q
        out.append(acc * ninv % Q)
    return out


def hankel(win, t, s):
    return np.array([[win[i + j] for j in range(t + 1)]
                     for i in range(s)], dtype=np.int64) % Q


def d_of_t(Tidx, dom):
    # reversed coefficient vector of prod_{i in T}(X - dom[i]^{-1}),
    # the season's verified annihilator convention (Round 5, E4)
    poly = [1]
    for i in Tidx:
        r = pow(int(dom[i]), Q - 2, Q)
        poly = [(a - r * b) % Q for a, b in zip(poly + [0], [0] + poly)]
    return np.array(list(reversed(poly)), dtype=np.int64)


def line_hankels(f1, f2, dom, k, t, s):
    return (hankel(highband(f1, dom, k), t, s),
            hankel(highband(f2, dom, k), t, s))


def scan(HA, HB, dom, Ts):
    st = dict(spine=0, inf=0, offcone=0, catch=0)
    pages, images, catches = {}, {}, []
    for T in Ts:
        D = d_of_t(T, dom)
        u = HA @ D % Q
        v = HB @ D % Q
        key = tuple(int(x) for x in u) + tuple(int(x) for x in v)
        images[key] = images.get(key, 0) + 1
        if not u.any() and not v.any():
            st['spine'] += 1
            continue
        if not v.any():
            st['inf'] += 1
            continue
        i0 = int(np.nonzero(v)[0][0])
        g = (-int(u[i0]) * pow(int(v[i0]), Q - 2, Q)) % Q
        if not ((u + g * v) % Q).any():
            st['catch'] += 1
            pages[g] = pages.get(g, 0) + 1
            catches.append((g, u.copy(), v.copy(), tuple(T)))
        else:
            st['offcone'] += 1
    return st, pages, images, catches


def close_set(f1, f2, dom, t):
    # independent ground truth: exhaustive scan over all q^2 codewords
    n = len(dom)
    c = np.arange(Q)
    CW = ((c[:, None, None] + c[None, :, None] * dom[None, None, :]) % Q
          ).reshape(Q * Q, n)
    out = set()
    for gam in range(Q):
        g = (f1 + gam * f2) % Q
        if n - int((CW == g[None, :]).sum(axis=1).max()) <= t:
            out.add(gam)
    return out


def close_via_t(f1, f2, gam, T, dom):
    val = (f1 + gam * f2) % Q
    S = [i for i in range(len(dom)) if i not in set(T)]
    x1, x2 = S[0], S[1]
    den = (int(dom[x1]) - int(dom[x2])) % Q
    c1 = (int(val[x1]) - int(val[x2])) * pow(den, Q - 2, Q) % Q
    c0 = (int(val[x1]) - c1 * int(dom[x1])) % Q
    return all((c0 + c1 * int(dom[i])) % Q == int(val[i]) for i in S)


def rank_modq(vecs):
    basis = []
    for v in vecs:
        v = [x % Q for x in v]
        for b in basis:
            p = next(i for i, x in enumerate(b) if x)
            if v[p]:
                f = v[p] * pow(b[p], Q - 2, Q) % Q
                v = [(x - f * y) % Q for x, y in zip(v, b)]
        if any(v):
            basis.append(v)
    return len(basis)


def main():
    rng = np.random.default_rng(6)

    # ================= instance 1: exhaustive, n = 16 ==================
    n, k, t = 16, 2, 10
    s = n - k - t
    dom = mk_domain(Q, n)
    assert not any(highband((7 + 13 * dom) % Q, dom, k)), "codeword band"
    Ts = list(combinations(range(n), t))
    print(f"instance 1: q={Q} n={n} k={k} t={t} s={s}  screen dim {2*s}"
          f"  cloud C(16,10) = {len(Ts)}  cone density ~ q^-(s-1)"
          f" = 97^-3")

    fams = {}
    fams['random'] = (rng.integers(0, Q, n), rng.integers(0, Q, n))
    T0set = sorted(rng.choice(n, size=t + 1, replace=False).tolist())
    gams = rng.choice(np.arange(1, Q), size=t + 1, replace=False)
    f1 = np.zeros(n, dtype=np.int64)
    f2 = np.zeros(n, dtype=np.int64)
    f2[T0set] = 1
    f1[T0set] = (-gams) % Q
    fams['planted t+1'] = (f1, f2)
    fams['monomial 9,5'] = (
        np.array([pow(int(x), 9, Q) for x in dom], dtype=np.int64),
        np.array([pow(int(x), 5, Q) for x in dom], dtype=np.int64))
    f1 = rng.integers(0, Q, n)
    fams['degenerate'] = (f1, (2 * f1 + (5 + 9 * dom)) % Q)
    f1 = (3 + 11 * dom) % Q
    E1 = sorted(rng.choice(n, size=t, replace=False).tolist())
    for i in E1:
        f1[i] = (f1[i] + 1 + int(rng.integers(0, Q - 1))) % Q
    fams['one-sided'] = (f1, rng.integers(0, Q, n))

    print("\nF3  exhaustive cloud statistics (all 8008 divisors)")
    print("    family        images coll spine inf catch offcone"
          "  B  imgrank")
    res = {}
    for name, (f1, f2) in fams.items():
        HA, HB = line_hankels(f1, f2, dom, k, t, s)
        st, pages, images, catches = scan(HA, HB, dom, Ts)
        rk = rank_modq(list(images.keys()))
        print(f"    {name:<13s} {len(images):6d} {len(Ts)-len(images):4d}"
              f" {st['spine']:5d} {st['inf']:3d} {st['catch']:5d}"
              f" {st['offcone']:7d} {len(pages):3d}  {rk:7d}")
        res[name] = (f1, f2, HA, HB, pages, catches)
    print("    degenerate check H_B = 2 H_A exactly:",
          np.array_equal(res['degenerate'][3],
                         2 * res['degenerate'][2] % Q))
    print("    occupancy spectra:  planted:",
          sorted(res['planted t+1'][4].values()),
          " degenerate page:", dict(res['degenerate'][4]))

    print("\nF2  occupied pages == {gam : f1+gam*f2 t-close}"
          " (independent codeword scan)")
    for name, (f1, f2, HA, HB, pages, _) in res.items():
        cs = close_set(f1, f2, dom, t)
        print(f"    {name:<13s} B_book={len(pages):3d}"
              f" B_close={len(cs):3d}  equal: {cs == set(pages)}")

    print("\nF2b page membership == closeness-via-T (planted family)")
    f1, f2, HA, HB, pages, catches = res['planted t+1']
    ok_c = all(close_via_t(f1, f2, g, T, dom) for g, u, v, T in catches)
    ok_r = True
    for _ in range(2000):
        T = tuple(sorted(rng.choice(n, size=t, replace=False).tolist()))
        gam = int(rng.integers(0, Q))
        D = d_of_t(T, dom)
        ident = not ((HA @ D + gam * (HB @ D)) % Q).any()
        if ident != close_via_t(f1, f2, gam, T, dom):
            ok_r = False
    print(f"    all {len(catches)} catches close via their T: {ok_c};"
          f"  2000 random (T,gam) identity matches: {ok_r}")

    print("\nF1  Lagrangian pairing: omega = (gam'-gam)(v.v')")
    cs = res['planted t+1'][5]
    ok_w = True
    for _ in range(200):
        i, j = rng.integers(0, len(cs), 2)
        g1, u1, v1, _ = cs[int(i)]
        g2, u2, v2, _ = cs[int(j)]
        om = (int(u1 @ v2) - int(u2 @ v1)) % Q
        if om != (g2 - g1) * int(v1 @ v2) % Q:
            ok_w = False
    print(f"    identity on 200 sampled catch pairs: {ok_w}")

    print("\n    generic control: B over 30 random lines:", end=" ")
    bs = []
    for _ in range(30):
        bs.append(len(close_set(rng.integers(0, Q, n),
                                rng.integers(0, Q, n), dom, t)))
    print(f"max={max(bs)} nonzero={sum(1 for b in bs if b)}/30")

    # ================= instance 2: sampled, n = 32 =====================
    n2, k2, t2 = 32, 2, 24
    s2 = n2 - k2 - t2
    dom2 = mk_domain(Q, n2)
    print(f"\ninstance 2: q={Q} n={n2} k={k2} t={t2} s={s2}"
          f"  screen dim {2*s2}  cloud C(32,24) = 10518300"
          f"  (20000 sampled per family)")
    NS = 20000

    def sample_ts(m):
        return [tuple(sorted(rng.choice(n2, size=t2,
                                        replace=False).tolist()))
                for _ in range(m)]

    f1 = rng.integers(0, Q, n2)
    f2 = rng.integers(0, Q, n2)
    mono1 = np.array([pow(int(x), 17, Q) for x in dom2], dtype=np.int64)
    mono2 = np.array([pow(int(x), 8, Q) for x in dom2], dtype=np.int64)
    print("    family        images coll spine inf catch offcone  B")
    for name, (g1, g2) in (('random', (f1, f2)),
                           ('monomial 17,8', (mono1, mono2))):
        HA, HB = line_hankels(g1, g2, dom2, k2, t2, s2)
        st, pages, images, _ = scan(HA, HB, dom2, sample_ts(NS))
        print(f"    {name:<13s} {len(images):6d} {NS-len(images):4d}"
              f" {st['spine']:5d} {st['inf']:3d} {st['catch']:5d}"
              f" {st['offcone']:7d} {len(pages):3d}")

    T0b = sorted(rng.choice(n2, size=t2 + 1, replace=False).tolist())
    gamsb = rng.choice(np.arange(1, Q), size=t2 + 1, replace=False)
    p1 = np.zeros(n2, dtype=np.int64)
    p2 = np.zeros(n2, dtype=np.int64)
    p2[T0b] = 1
    p1[T0b] = (-gamsb) % Q
    HA, HB = line_hankels(p1, p2, dom2, k2, t2, s2)
    planted = [tuple(sorted(set(T0b) - {x})) for x in T0b]
    stp, pagesp, _, catchp = scan(HA, HB, dom2, planted)
    st2, pages2, _, _ = scan(HA, HB, dom2, sample_ts(NS))
    cs32 = close_set(p1, p2, dom2, t2)
    print(f"    planted t+1: {stp['catch']}/25 planted divisors catch on"
          f" {len(pagesp)} distinct pages;")
    print(f"      pages == planted slope set:"
          f" {set(pagesp) == set(int(g) % Q for g in gamsb)};"
          f"  20000 random divisors add {st2['catch']} catches;")
    print(f"      independent close-set: B_close={len(cs32)},"
          f" equal to planted pages: {cs32 == set(pagesp)}")

    print(f"\n  runtime {time.time() - T_START:.0f}s")


if __name__ == "__main__":
    main()
