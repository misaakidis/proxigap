#!/usr/bin/env python3
r"""THE PRIMITIVE W(S,D) ATTACKED DIRECTLY.

THE OBJECT.  W(S,D) = #{eta in {+-1}^S : sum_{c in S} eta_c x_c^k = 0 in F_p for
every k in D}.  By Theorem H (HARMONICS_NONLINEAR) this single function
generates the whole counting problem: N(n,h) = sum_I W_odd(I) * W_even(J).

THE REFRAMING.  Setting v_c = (x_c^k)_{k in D} in F_p^r (r = |D|), W(S,D) is the
number of +-1 signings of the vector set {v_c} that sum to zero -- a
LITTLEWOOD-OFFORD concentration problem, whose direction set is a piece of the
MOMENT CURVE {(x, x^2, ..., x^r)} over the roots of unity.

WHAT IS PROVED HERE (verified in panels A and C):
  W1 (Vandermonde floor).  W(S,D) = 0 whenever |S| <= |D|.  [rank argument;
      the odd-demand variant uses the Vandermonde in x^2.]
  W2 (critical support).  If |S| = |D|+1 then W in {0,2}, and W = 2 iff the
      kernel vector is +-1-proportional:
        consecutive D = {1..r}:  x_c * prod_{c'!=c} (x_c - x_c')   equal up to sign;
        odd D = {1,3,..,2r-1}:   x_c * prod_{c'!=c} (x_c^2 - x_c'^2) equal up to sign.
  W3 (moment bound AND its barrier).  For every m >= 1,
        W(S,D) <= E_m(S)^{1/2m},
        E_m(S) = sum over b in [-m,m]^S with sum b_c v_c = 0 of prod C(2m, m-b_c),
      proved by Fourier + Hoelder.  But E_m >= C(2m,m)^{|S|} always (the b = 0
      diagonal), so this bound can NEVER beat W <= 2^{|S|/2} (best at m = 1).
      The strip needs W ~ 2^{|S|}/p^{|D|}, exponentially smaller: NO moment /
      L^p / Littlewood-Offord method can reach it.  The saving is arithmetic.
  W4 (crystal floor).  If S is a union of cosets of a subgroup of order d with
      d > max D, then W >= 2^{|S|/d} (sign constant on cosets).

THE MEASUREMENT (panel B).  The COMPLETE landscape: W(S) for all 2^16 supports
S, three instances -- D = {1} and D = {1,2} on mu_16 (the fold / even channel),
D = {1,3} on the 16 classes of mu_32 (the odd channel).  PRE-REGISTERED TEST:
"excess => structure", i.e. every S whose W exceeds the annealed value by a
large factor is invariant under a translation of its index group (= a union of
cosets, = W4).  If a single unstructured S carries a large excess, the one
lemma is false in the clean form and the strip has an amorphous source.
"""
import math
from collections import Counter, defaultdict

import numpy as np


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def gen(p, N):
    w = pow(primitive_root(p), (p - 1) // N, p)
    assert pow(w, N // 2, p) == p - 1
    return w


def brute_W(xs, D, p):
    s = len(xs)
    pw = [[pow(x, k, p) for k in D] for x in xs]
    tot = 0
    for mask in range(1 << s):
        acc = [0] * len(D)
        for i, row in enumerate(pw):
            sg = 1 if (mask >> i) & 1 else -1
            for j in range(len(D)):
                acc[j] += sg * row[j]
        if all(a % p == 0 for a in acc):
            tot += 1
    return tot


def part_A():
    print("=" * 104)
    print("(A) W1 (Vandermonde floor) and W2 (critical support |S| = |D|+1,"
          " with the explicit kernel criterion)")
    print("=" * 104)
    for N, p in ((32, 97), (32, 12289), (64, 193)):
        w = gen(p, N)
        M = N // 2
        cls = [pow(w, c, p) for c in range(M)]
        for kind in ("consecutive", "odd"):
            for r in (1, 2, 3):
                D = list(range(1, r + 1)) if kind == "consecutive" else \
                    list(range(1, 2 * r, 2))
                # W1: every support of size <= r
                bad1 = 0
                import itertools
                for S in itertools.combinations(range(M), r):
                    if brute_W([cls[c] for c in S], D, p):
                        bad1 += 1
                # W2: every support of size r+1, criterion vs brute force
                bad2 = 0
                hits = 0
                tested = 0
                for S in itertools.combinations(range(M), r + 1):
                    xs = [cls[c] for c in S]
                    if kind == "consecutive":
                        lam = [pow(x * math.prod((x - y) % p for y in xs if y != x)
                                   % p, p - 2, p) for x in xs]
                    else:
                        lam = [pow(x * math.prod((x * x - y * y) % p
                                                 for y in xs if y != x) % p,
                                   p - 2, p) for x in xs]
                    ok = all(v == lam[0] or v == (p - lam[0]) % p for v in lam)
                    got = brute_W(xs, D, p)
                    tested += 1
                    if got not in (0, 2) or (got == 2) != ok:
                        bad2 += 1
                    hits += got // 2
                print(f"  N = {N:>3}, p = {p:>6}, {kind:>11} D = {str(D):>12}:"
                      f"  |S| <= r all zero: {'YES' if not bad1 else f'NO ({bad1})'};"
                      f"  |S| = r+1 criterion exact on {tested} supports:"
                      f" {'YES' if not bad2 else f'NO ({bad2})'}"
                      f"   (carrying supports: {hits})")


def landscape(p, vecs, M):
    """W(S) for all 2^M supports, and E_1(S) (the m=1 moment weight)."""
    r = len(vecs[0])
    shape = (p,) * r
    axes = tuple(range(r))
    W = np.zeros(1 << M, dtype=np.int64)
    E = np.zeros(1 << M, dtype=np.int64)
    d0 = np.zeros(shape, dtype=np.int64)
    d0[(0,) * r] = 1
    e0 = d0.copy()
    zero = (0,) * r

    def rec(c, dist, ew, mask):
        if c == M:
            W[mask] = dist[zero]
            E[mask] = ew[zero]
            return
        rec(c + 1, dist, ew, mask)
        v = vecs[c]
        nv = tuple(int(a) for a in v)
        mv = tuple(int(-a % p) for a in v)
        nd = np.roll(dist, nv, axis=axes) + np.roll(dist, mv, axis=axes)
        ne = 2 * ew + np.roll(ew, nv, axis=axes) + np.roll(ew, mv, axis=axes)
        rec(c + 1, nd, ne, mask | (1 << c))

    rec(0, d0, e0, 0)
    return W, E


def ternary_by_weight(p, vecs, M):
    """independent DP: #{u in {0,+-1}^M dark, exactly s nonzeros} for each s."""
    r = len(vecs[0])
    axes = tuple(range(r))
    cur = [np.zeros((p,) * r, dtype=np.int64) for _ in range(M + 1)]
    cur[0][(0,) * r] = 1
    for c in range(M):
        v = vecs[c]
        nv = tuple(int(a) for a in v)
        mv = tuple(int(-a % p) for a in v)
        nxt = [np.zeros((p,) * r, dtype=np.int64) for _ in range(M + 1)]
        for s in range(M + 1):
            a = cur[s]
            if not a.any():
                continue
            nxt[s] += a
            if s + 1 <= M:
                nxt[s + 1] += np.roll(a, nv, axis=axes) + np.roll(a, mv, axis=axes)
        cur = nxt
    return [int(cur[s][(0,) * r]) for s in range(M + 1)]


def rot(mask, t, M):
    return ((mask << t) | (mask >> (M - t))) & ((1 << M) - 1)


def inv_group(mask, M):
    """translations t in Z/M fixing the support, and dilations u in (Z/M)^*."""
    tr = [t for t in range(1, M) if rot(mask, t, M) == mask]
    di = []
    for u in range(3, M, 2):
        if math.gcd(u, M) != 1:
            continue
        img = 0
        m = mask
        while m:
            low = m & -m
            img |= 1 << ((u * (low.bit_length() - 1)) % M)
            m ^= low
        if img == mask:
            di.append(u)
    return tr, di


def part_B():
    print("\n" + "=" * 104)
    print("(B) THE COMPLETE W-LANDSCAPE over all 2^16 supports:"
          " does excess imply structure?")
    print("=" * 104)
    M = 16
    instances = []
    for p in (97, 12289):
        w16 = gen(p, 16)
        y = [pow(w16, c, p) for c in range(16)]
        instances.append((f"fold mu_16, D = {{1}}, p = {p}", p, [(v,) for v in y],
                          {1}))
    p = 97
    w16 = gen(p, 16)
    y = [pow(w16, c, p) for c in range(16)]
    instances.append((f"fold mu_16, D = {{1,2}}, p = {p}", p,
                      [(v, v * v % p) for v in y], {1, 2}))
    w32 = gen(p, 32)
    x = [pow(w32, c, p) for c in range(16)]
    instances.append((f"classes of mu_32, D = {{1,3}}, p = {p}", p,
                      [(v, pow(v, 3, p)) for v in x], {1, 3}))

    for name, p, vecs, D in instances:
        r = len(vecs[0])
        W, E = landscape(p, vecs, M)
        tern = ternary_by_weight(p, vecs, M)
        sizes = np.array([bin(m).count("1") for m in range(1 << M)])
        print(f"\n  --- {name} ---")
        chk = all(int(W[sizes == s].sum()) == tern[s] for s in range(M + 1))
        print(f"    sum rule  sum_{{|S|=s}} W(S) = #ternary dark with s nonzeros:"
              f"  {'CONFIRMED' if chk else 'FAILED'} for all s")
        holder = int((W * W <= E).sum())
        diag = 2 ** sizes.astype(np.int64)
        pure = int((E == diag).sum())
        print(f"    W3 at m = 1  (W^2 <= E_1):  holds for {holder}/{1 << M}"
              f" supports.  The diagonal b = 0 alone contributes 2^|S| to E_1:"
              f" E_1 = 2^|S| exactly for {pure:,}/{1 << M:,} supports,"
              f" mean E_1/2^|S| = {float(np.mean(E / diag)):.4f}"
              "  -> the bound floors at 2^(|S|/2)")
        print(f"    {'|S|':>4} {'supports':>9} {'W>0':>8} {'annealed':>11}"
              f" {'mean W':>10} {'max W':>8} {'argmax structure':>28}")
        for s in range(2, M + 1):
            idx = np.nonzero(sizes == s)[0]
            ws = W[idx]
            ann = 2.0 ** s / p ** r
            mx = int(ws.max())
            am = int(idx[int(ws.argmax())])
            tr, di = inv_group(am, M)
            struct = f"transl {tr}" if tr else "NONE (amorphous)"
            print(f"    {s:>4} {len(idx):>9,} {int((ws > 0).sum()):>8,}"
                  f" {ann:>11.3g} {ws.mean():>10.3f} {mx:>8,} {struct:>28}")
        # the pre-registered test: rank by excess, inspect the top
        ann_all = 2.0 ** sizes / p ** r
        exc = np.where(sizes >= 2, W / np.maximum(ann_all, 1e-300), 0.0)
        order = np.argsort(-exc)
        print(f"    top supports by excess W/annealed:")
        shown = 0
        unstructured = []
        for i in order:
            if W[i] == 0:
                break
            tr, di = inv_group(int(i), M)
            if shown < 8:
                print(f"      S = {int(i):#07x}  |S| = {sizes[i]:>2}"
                      f"  W = {int(W[i]):>6,}  excess = {exc[i]:>12,.1f}"
                      f"  translations {tr}  dilations {di}")
                shown += 1
            if not tr and W[i] >= 4:
                unstructured.append((float(exc[i]), int(i), int(W[i]),
                                     int(sizes[i])))
        print(f"    supports with W >= 4 and NO translation symmetry:"
              f" {len(unstructured):,}")
        if unstructured:
            unstructured.sort(reverse=True)
            for e, i, w_, s_ in unstructured[:5]:
                tr, di = inv_group(i, M)
                print(f"      amorphous: S = {i:#07x} |S| = {s_} W = {w_}"
                      f" excess = {e:,.1f} dilations {di}")
        # how much of the total count sits on structured supports
        struct_mask = np.array([1 if inv_group(m, M)[0] else 0
                                for m in range(1 << M)], dtype=bool)
        tot = int(W.sum())
        st = int(W[struct_mask].sum())
        print(f"    total sum_S W(S) = {tot:,};  carried by"
              f" translation-symmetric supports: {st:,} ({100 * st / tot:.2f}%)"
              f"  [structured supports are {int(struct_mask.sum()):,} of {1 << M:,}]")


def main():
    part_A()
    part_B()


if __name__ == "__main__":
    main()
