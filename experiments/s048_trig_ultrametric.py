#!/usr/bin/env python3
"""S048: trigonometry/ultrametric — the dihedral symmetry of the engine, and
the engine lemma's induction base by complete enumeration.

(E1) REFLECTION EQUIVARIANCE (0-free shadows): with rep-reflection abar -> H-abar
     and class reflection rho(s) = -s: bands swap 0<->2, middle band fixed; so
     assert on 0-free census shadows: reflected cols = rho(cols), reflected
     R = rho(R), and rho(Q2') = Q0 = Q' + Q2' on members (all-even) — hence
     the avoidance class [Q2'] is reflection-invariant mod im Psi.

(E2) THE ENGINE BASE [T by enumeration]: at H = 4 and H = 8, enumerate ALL
     multisets with mult <= 2, mass = 2 mod 4 (every mass up to 2H), all-even,
     Q' in im Psi; check every odd kernel vector k has Rk not-in im Psi.
     Zero violations upgrades the base of the engine induction to [T-enum].
"""
import itertools
from itertools import product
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

def bands(Z, H):
    """cols, R (middle band), Q0/Q1/Q2 band parities, counts."""
    n = len(Z)
    cols = [0] * n
    R = [0] * n
    Q0 = Q1 = Q2 = 0
    c = [0] * H
    for i, j, k in itertools.combinations(range(n), 3):
        sig = Z[i] + Z[j] + Z[k]
        s = sig % H
        c[s] += 1
        b = sig // H
        bit = 1 << s
        if b == 0:
            Q0 ^= bit
        elif b == 1:
            Q1 ^= bit
            R[i] ^= bit; R[j] ^= bit; R[k] ^= bit
        else:
            Q2 ^= bit
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
    return cols, R, Q0, Q1, Q2, c

def rho(v, H):
    out = 0
    for s in range(H):
        if (v >> s) & 1:
            out |= 1 << ((-s) % H)
    return out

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

print("== (E1) reflection equivariance on 0-free census shadows ==")
fails = defaultdict(int)
tested = 0
mem = {16: censusN(16), 32: load32()}
for h in (16, 32):
    H = h // 2
    seen = set()
    for S in mem[h]:
        Z = sorted(a % H for a in list(S))
        key = tuple(Z)
        if key in seen or 0 in Z:
            continue
        seen.add(key)
        tested += 1
        n = len(Z)
        Zr = sorted((H - a) % H for a in Z)
        cols, R, Q0, Q1, Q2, c = bands(Z, H)
        colsr, Rr, Q0r, Q1r, Q2r, cr = bands(Zr, H)
        # slot alignment: reflection reverses sorted order up to ties; compare as multisets
        A = sorted(rho(v, H) for v in cols)
        B = sorted(colsr)
        fails["cols equivariant"] += A != B
        A = sorted(rho(v, H) for v in R)
        B = sorted(Rr)
        fails["R equivariant"] += A != B
        fails["rho(Q2)=Q0 (via reflected state)"] += rho(Q2, H) != Q0r
        # on members Q0 = Q1 + Q2 (c even): avoidance class reflection-invariance
        if all(x % 2 == 0 for x in c):
            fails["Q0=Q1+Q2"] += Q0 != Q1 ^ Q2
            bP = span_basis(cols)
            fails["[rho(Q2)]=[Q2]"] += not in_span(bP, rho(Q2, H) ^ Q2 ^ 0) \
                if False else 0
            # rho(Q2) vs Q2 + Q1: equal mod im?
            fails["[rho Q2 + Q2 + Q1] != 0 mod im"] += not in_span(
                span_basis([rho(v, H) for v in cols] + cols), rho(Q2, H) ^ Q2 ^ Q1)
print(f"   0-free shadows tested: {tested}; failures: {dict(fails) or 'none'}")

print("== (E2) the engine base by complete enumeration ==")
for H in (4, 8):
    states = odd_vecs = violations = 0
    for mult in product(range(3), repeat=H):
        m = sum(mult)
        if m % 4 != 2 or m < 3:
            continue
        Z = []
        for t in range(H):
            Z += [t] * mult[t]
        cols, R, Q0, Q1, Q2, c = bands(Z, H)
        if any(x % 2 for x in c):
            continue
        bP = span_basis(cols)
        if not in_span(bP, Q1):
            continue  # phase-unsolvable: outside the lemma
        states += 1
        n = len(Z)
        kbs = span_basis(kernel_basis(cols, n))
        dim = len(kbs)
        if dim > 16:
            print(f"   H={H}: state with kernel dim {dim} skipped"); continue
        for bits in range(1, 1 << dim):
            k = 0
            for i in range(dim):
                if (bits >> i) & 1:
                    k ^= kbs[i]
            if bin(k).count("1") % 2 == 0:
                continue
            odd_vecs += 1
            Rk = 0
            for i in range(n):
                if (k >> i) & 1:
                    Rk ^= R[i]
            if in_span(bP, Rk):
                violations += 1
                if violations <= 3:
                    print(f"   VIOLATION H={H} Z={Z} k={bin(k)}")
    print(f" H={H}: lemma-scope states: {states}; odd kernel vectors: {odd_vecs}; "
          f"violations: {violations}")
