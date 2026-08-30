#!/usr/bin/env python3
"""S042: (A) the one-fold exit at h = 64 on the 2016 constructible spine
members; (B) row-realization profiles + kill-safe-row coverage on the censuses.

(A) Spine members at h = 64: B u (B+32) for supp(f) = B, f a nonzero
    non-monomial solution of sigma3(f) = f^3 at h = 32. Check: (i) phase
    (all-even at 64); (ii) the one-fold exit fold(F) not-in L1, with
    L1 = im A_32(doubled multiset) via S040's projection identity, and F
    computed from triple counts at conductor 128 by numpy convolution.

(B) For every census member (h = 8, 16, 32), every point i: the ledger row
    v(g'(u_i)) = E_i with terms tau_j = h*v2(m-j) + v(e_j), j = 0..m-1
    (v = q-adic valuation in Z[zeta_{2h}], exact). Tabulate which j realize
    the row minimum; count KILL-SAFE ROWS: E_i < 2h and every j != 3 term
    > E_i (such a row forces v(e3) = E_i < 2h, so kill cannot fail).
    Coverage: members having at least one kill-safe row are safety(3)-
    certified by the ledger alone.
"""
import itertools
import numpy as np
from collections import defaultdict

# ---------- shared ----------
def foldv(v, h):
    out = 0
    for s in range(h // 2):
        if ((v >> s) ^ (v >> (s + h // 2))) & 1:
            out |= 1 << s
    return out

def span_basis(vs):
    basis = []
    for v in vs:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v); basis.sort(reverse=True)
    return basis

def in_span(basis, t):
    for bv in basis:
        t = min(t, t ^ bv)
    return t == 0

def f2mul(u, v, h):
    out = 0
    a = 0
    while u >> a:
        if (u >> a) & 1:
            out ^= ((v << a) | (v >> (h - a))) & ((1 << h) - 1) if a else v
        a += 1
    return out

def sub_pow(f, k, h):
    out = 0
    for s in range(h):
        if (f >> s) & 1:
            out ^= 1 << ((s * k) % h)
    return out

def is_spine_sol(f, h):
    return sub_pow(f, 3, h) == f2mul(f, sub_pow(f, 2, h), h)

def cconv(a, b):
    n = len(a)
    return np.rint(np.fft.irfft(np.fft.rfft(a) * np.fft.rfft(b), n)).astype(np.int64)

def triple_counts(S, N):
    """Unordered distinct-triple counts mod N (numpy, exact)."""
    a = np.zeros(N, dtype=np.int64)
    for t in S:
        a[t % N] += 1
    p2 = np.zeros(N, dtype=np.int64)
    p3 = np.zeros(N, dtype=np.int64)
    for t in S:
        p2[(2 * t) % N] += 1
        p3[(3 * t) % N] += 1
    c3 = cconv(cconv(a, a), a)
    ordered = c3 - 3 * cconv(p2, a) + 2 * p3
    assert np.all(ordered % 6 == 0)
    return ordered // 6

def profile_cols(mult, H):
    Gbar = sum((1 << t) for t in range(H) if mult[t] % 2)
    Nw = [0] * H
    for t in range(H):
        for t2 in range(t + 1, H):
            Nw[(t + t2) % H] += mult[t] * mult[t2]
        Nw[(2 * t) % H] += mult[t] * (mult[t] - 1) // 2
    E2 = sum((1 << w) for w in range(H) if Nw[w] % 2)
    cols = {}
    for t in range(H):
        if mult[t] >= 1:
            c = 0
            for s in range(H):
                if (E2 >> s) & 1:
                    c ^= 1 << ((s + t) % H)
            a2, a3 = (2 * t) % H, (3 * t) % H
            g = Gbar
            c ^= (((g << a2) | (g >> (H - a2))) & ((1 << H) - 1)) if a2 else g
            c ^= 1 << a3
            cols[t] = c
    return cols

print("== (A) the one-fold exit at h = 64 on all 2016 spine members ==")
sols16 = [f for f in range(1 << 16) if is_spine_sol(f, 16)]
# lift 16 -> 32 (affine; validated in s041)
def lift_solutions(sols, H):
    H2 = 2 * H
    out = []
    for g in sols:
        C = sub_pow(g, 3, H2) ^ f2mul(g, sub_pow(g, 2, H2), H2)
        eps = 1 | (1 << H)
        colsL = [f2mul(eps, (1 << ((3 * s) % H2)) ^ f2mul(1 << s, sub_pow(g, 2, H2), H2), H2)
                 for s in range(H)]
        basis = []
        for sdx, v in enumerate(colsL):
            tag = 1 << sdx
            for bv, bt in basis:
                if v ^ bv < v:
                    v ^= bv; tag ^= bt
            if v:
                basis.append((v, tag)); basis.sort(reverse=True)
        t0, r = 0, C
        for bv, bt in basis:
            if r ^ bv < r:
                r ^= bv; t0 ^= bt
        if r:
            continue
        kern = []
        for sdx, v in enumerate(colsL):
            tag = 1 << sdx
            for bv, bt in basis:
                if v ^ bv < v:
                    v ^= bv; tag ^= bt
            if v == 0 and tag:
                kern.append(tag)
        kb = span_basis(kern)
        for bits in range(1 << len(kb)):
            t = t0
            for i in range(len(kb)):
                if (bits >> i) & 1:
                    t ^= kb[i]
            f = g
            for sdx in range(H):
                if (t >> sdx) & 1:
                    f ^= (1 << sdx) | (1 << (sdx + H))
            out.append(f)
    return out

sols32 = lift_solutions(sols16, 16)
spine32 = [f for f in sols32 if f and bin(f).count("1") > 1]
print(f"   solutions at 32: {len(sols32)}; spine (nonzero, non-monomial): {len(spine32)}")

h = 64
notphase = noexit = 0
firstexit_only = 0
for f in spine32:
    B = [s for s in range(32) if (f >> s) & 1]
    S = sorted(B + [b + 32 for b in B])
    M = triple_counts(S, 128)
    # phase at 64: M_s = M_{s+64} mod 2
    if any((M[s] - M[s + 64]) % 2 for s in range(64)):
        notphase += 1
        continue
    F = 0
    for s in range(64):
        if ((int(M[s]) >> 1) ^ (int(M[s + 64]) >> 1)) & 1:
            F |= 1 << s
    fF = foldv(F, 64)
    mult = [0] * 32
    for a in S:
        mult[a % 32] += 1
    L1 = span_basis(list(profile_cols(mult, 32).values()))
    if in_span(L1, fF):
        noexit += 1
print(f"   not-phase: {notphase}; one-fold-exit failures (fold F in L1): {noexit} / {len(spine32)}")

print("\n== (B) row-realization profiles + kill-safe coverage ==")

def val(a, hh, cap=None):
    a = list(a)
    if cap is None:
        cap = 40 * hh
    for i in range(cap):
        s = sum(a)
        if s % 2:
            return i
        b = [0] * hh
        b[0] = a[0] - s // 2
        for j in range(1, hh):
            b[j] = b[j - 1] + a[j]
        a = b
    return None

def zrot(a, e, hh):
    e %= 2 * hh
    sgn = 1
    if e >= hh:
        e -= hh; sgn = -1
    out = [0] * hh
    for i, ai in enumerate(a):
        if ai:
            k = i + e
            if k >= hh:
                out[k - hh] -= sgn * ai
            else:
                out[k] += sgn * ai
    return out

def elementary(T, hh):
    m = len(T)
    e = [[0] * hh for _ in range(m + 1)]
    e[0][0] = 1
    cnt = 0
    for t in T:
        cnt += 1
        for j in range(cnt, 0, -1):
            u = zrot(e[j - 1], t, hh)
            e[j] = [x - y for x, y in zip(e[j], u)]
    return e

def v2(x):
    r = 0
    while x % 2 == 0:
        x //= 2; r += 1
    return r

def load32():
    out = []
    with open("experiments/s002_census32_members.txt") as f:
        for line in f:
            out.append(tuple(int(x) for x in line.split(",")))
    return out

def censusN(hh):
    out = []
    for bits in range(1 << hh):
        S = [s for s in range(hh) if (bits >> s) & 1]
        if len(S) < 3:
            continue
        c = [0] * hh
        for i, j, k in itertools.combinations(S, 3):
            c[(i + j + k) % hh] += 1
        if all(x % 2 == 0 for x in c):
            out.append(tuple(S))
    return out

mem = {8: censusN(8), 16: censusN(16), 32: load32()}
INF = float("inf")
for hh in (8, 16, 32):
    realizer_hist = defaultdict(int)
    killsafe_members = 0
    pinned_checks = ok_pinned = 0
    for S in mem[hh]:
        T = list(S)
        m = len(T)
        N2 = 2 * hh
        e = elementary(T, hh)
        ve = {}
        for j in range(m):
            if j == 0:
                ve[0] = 0  # e_0 = 1
            else:
                ve[j] = val(e[j], hh)
        tau = {}
        for j in range(m):
            coef = m - j
            tau[j] = (hh * v2(coef) if coef else INF) + (ve[j] if ve[j] is not None else INF)
        has_killsafe = False
        for a in T:
            Ei = sum(2 ** v2((a - b) % N2) for b in T if b != a)
            mn = min(tau.values())
            realizers = tuple(sorted(j for j in tau if tau[j] == mn))
            realizer_hist[realizers] += 1
            # kill-safe row: E_i < 2h and every j != 3 term > E_i
            if Ei < 2 * hh and all(tau[j] > Ei for j in tau if j != 3):
                has_killsafe = True
                # then v(e3) must equal Ei exactly (m-3 odd on the sieve)
                pinned_checks += 1
                if ve.get(3) == Ei:
                    ok_pinned += 1
        killsafe_members += has_killsafe
    print(f" h={hh}: members with a kill-safe row: {killsafe_members}/{len(mem[hh])};"
          f" pinned v(e3)=E_i checks: {ok_pinned}/{pinned_checks}")
    top = sorted(realizer_hist.items(), key=lambda kv: -kv[1])[:6]
    print(f"   top row-min realizer sets: {top}")
