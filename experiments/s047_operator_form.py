#!/usr/bin/env python3
"""S047: the odd-kernel law in chain-ring operator form.

(1) THE IDENTITY: for k in ker Psi(Z), embed Z in Z/2H (reps in [0,H)) and let
    PsiHat(v) = E2hat.v + Ghat.v^2 + sigma3(v) in F2[y]/(y^{2H}-1). Then
    PsiHat(khat) = eps.(Rk)hat exactly, eps = 1+y^H.  [derived; assert]
(2) THE EQUIVALENCE: Rk in im Psi <=> PsiHat(khat) in eps.im(PsiHat|slots).
    [formal; assert]
(3) THE LAW OFF-CENSUS: enumerate ALL all-even multisets on the mass sieve at
    small conductors (H = 2, 4, 8; bounded mass/multiplicity) and test the
    odd-kernel middle-band law [Rk] != 0 for every odd k in ker Psi — does the
    lemma need a hypothesis beyond all-even + sieve?
"""
import itertools
from collections import defaultdict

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

def kernel_basis(cols, n):
    aug = [(cols[i], 1 << i) for i in range(n)]
    basis = []
    kern = []
    for v, tag in aug:
        for bv, bt in basis:
            if v ^ bv < v:
                v ^= bv; tag ^= bt
        if v:
            basis.append((v, tag)); basis.sort(reverse=True)
        else:
            kern.append(tag)
    return kern

def f2mul(u, v, n):
    out = 0
    a = 0
    while u >> a:
        if (u >> a) & 1:
            out ^= ((v << a) | (v >> (n - a))) & ((1 << n) - 1) if a else v
        a += 1
    return out

def sub3(f, n):
    out = 0
    for s in range(n):
        if (f >> s) & 1:
            out ^= 1 << ((3 * s) % n)
    return out

def sys_at(Z, H):
    n = len(Z)
    cols = [0] * n
    R = [0] * n
    Q = 0
    c = [0] * H
    for i, j, k in itertools.combinations(range(n), 3):
        sig = Z[i] + Z[j] + Z[k]
        s = sig % H
        c[s] += 1
        if (sig // H) & 1:
            Q ^= 1 << s
        bit = 1 << s
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
        if sig // H == 1:
            R[i] ^= bit; R[j] ^= bit; R[k] ^= bit
    return cols, R, Q, c

def hat_objects(Z, H):
    """E2hat, Ghat at conductor 2H for the embedded multiset (reps in [0,H))."""
    N = 2 * H
    G = 0
    for t in Z:
        G ^= 1 << t          # multiplicity parity
    E2 = 0
    for i, j in itertools.combinations(range(len(Z)), 2):
        E2 ^= 1 << ((Z[i] + Z[j]) % N)   # sums < 2H: no wrap
    return E2, G

def psihat(v, E2, G, N):
    return f2mul(E2, v, N) ^ f2mul(G, f2mul(v, v, N), N) ^ sub3(v, N)

def load32():
    out = []
    with open("experiments/s002_census32_members.txt") as f:
        for line in f:
            out.append(tuple(int(x) for x in line.split(",")))
    return out

def censusN(h):
    out = []
    for bits in range(1 << h):
        S = [s for s in range(h) if (bits >> s) & 1]
        if len(S) < 3:
            continue
        c = [0] * h
        for i, j, k in itertools.combinations(S, 3):
            c[(i + j + k) % h] += 1
        if all(x % 2 == 0 for x in c):
            out.append(tuple(S))
    return out

print("== (1)+(2) the identity and the equivalence on census shadows ==")
fails = defaultdict(int)
mem = {16: censusN(16), 32: load32()}
for h in (16, 32):
    H = h // 2
    N = 2 * H
    seen = set()
    for S in mem[h]:
        Z = sorted(a % H for a in list(S))
        key = tuple(Z)
        if key in seen:
            continue
        seen.add(key)
        n = len(Z)
        cols, R, Q, c = sys_at(Z, H)
        E2h, Gh = hat_objects(Z, H)
        kb = span_basis(kernel_basis(cols, n))
        bP = span_basis(cols)
        # im PsiHat on slot words (basis: PsiHat(y^t) over occupied t, distinct)
        imh = span_basis([psihat(1 << t, E2h, Gh, N) for t in set(Z)])
        eps_imh = span_basis([f2mul((1 | (1 << H)), v, N) for v in
                              [psihat(1 << t, E2h, Gh, N) for t in set(Z)]])
        for k in kb:
            khat = 0
            for i in range(n):
                if (k >> i) & 1:
                    khat ^= 1 << Z[i]   # multiset: parity of marked slots per position
            Rk = 0
            for i in range(n):
                if (k >> i) & 1:
                    Rk ^= R[i]
            lhs = psihat(khat, E2h, Gh, N)
            rhs = f2mul(1 | (1 << H), Rk, N)  # eps * (Rk embedded in [0,H))
            fails["(1) identity"] += lhs != rhs
            inim = in_span(bP, Rk)
            inim2 = in_span(eps_imh, lhs)
            fails["(2) equivalence"] += inim != inim2
print("   failures:", dict(fails) or "none")

print("== (3) the law off-census: exhaustive small all-even sieve multisets ==")
for H in (2, 4, 8):
    tested = odd_tested = violations = 0
    # multisets over Z/H with multiplicities <= 3, mass on sieve (= 2 mod 4), mass <= 10
    maxmass = 10
    from itertools import product
    for mult in product(range(4), repeat=H):
        m = sum(mult)
        if m % 4 != 2 or m < 3 or m > maxmass:
            continue
        Z = []
        for t in range(H):
            Z += [t] * mult[t]
        cols, R, Q, c = sys_at(Z, H)
        if any(x % 2 for x in c):
            continue
        tested += 1
        n = len(Z)
        kb = kernel_basis(cols, n)
        kbs = span_basis(kb)
        bP = span_basis(cols)
        dim = len(kbs)
        if dim > 14:
            continue
        for bits in range(1, 1 << dim):
            k = 0
            for i in range(dim):
                if (bits >> i) & 1:
                    k ^= kbs[i]
            if bin(k).count("1") % 2 == 0:
                continue
            odd_tested += 1
            Rk = 0
            for i in range(n):
                if (k >> i) & 1:
                    Rk ^= R[i]
            if in_span(bP, Rk):
                violations += 1
                if violations <= 3:
                    print(f"   VIOLATION H={H} Z={Z} k={bin(k)}")
    print(f" H={H}: all-even sieve multisets: {tested}; odd kernel vectors: {odd_tested}; "
          f"violations: {violations}")
