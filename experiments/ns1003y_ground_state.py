#!/usr/bin/env python3
"""NS1003 §57 — THE GROUND STATE, THE TWISTED PRODUCT, AND THE REFUTATION OF (K1⁺).

 (A) GROUND STATE H = [0,h): e_l(H) = ζ^{l(l−1)/2} [h choose l]_ζ (q-binomial theorem), and
        v(e_l(H)) = g(h) − g(h−l) − g(l) = h − 2^{v_2(l)}   (0 < l < h),   g(N) = Σ_{m≤N} 2^{v_2 m},
     by v(1−ζ^m) = 2^{v_2 m} and the Kummer-type identity g(l) + g(h−l) = g(h) − h + 2^{v_2 l}.  Also E_H(X)E_H(−X) = 1 − X^n.
 (B) TWISTED PRODUCT: every fold-injective T = (V∖s) ∪ (s+h), V = H∖W, has E_T(X) = E_H(X)·E_s(−X)/(E_W(X)E_s(X)).
 (C) REFUTATION of (K1⁺) "4 ∤ e_j(T)": at n = 64, T = [0,32)∖{0,16}, j = 15: e_15(T) ≠ 0 but every coefficient
     is ≡ 0 mod 4 (v = 64 = 2h).  The family T_h = [0,h)∖{0,h/2}, j = h/2 − 1 has v = 2, 8, 24, 64, 154 at
     n = 8, 16, 32, 64, 128 (scratch family.py for 128): v/h = 0.5, 1, 1.5, 2, 2.4 — the depth ⌊v/h⌋ grows, so no
     fixed number of section-ladder rungs proves (K1).  (K1) itself (nonvanishing) holds on the family.
"""
import itertools, random

def mul(a, b, L):
    r = [0] * L
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < L: r[k] += x * y
                    else:     r[k - L] -= x * y
    return r
def mono(e, L, c=1):
    e %= 2 * L; s = c
    if e >= L: e -= L; s = -s
    r = [0] * L; r[e] = s; return r
def add(a, b): return [x + y for x, y in zip(a, b)]
def erec(T, L):
    P = [[1] + [0] * (L - 1)]
    for t in T:
        z = mono(t, L); Q = [list(c) for c in P] + [[0] * L]
        for i, c in enumerate(P): Q[i + 1] = add(Q[i + 1], mul(c, z, L))
        P = Q
    return P
def divpi(x, L):
    if sum(x) % 2: return None
    y = [(x[0] - sum(x[1:])) // 2]
    for i in range(1, L): y.append(y[-1] + x[i])
    return y
def val(x, L, cap=10 ** 6):
    if not any(x): return cap
    v = 0
    while True:
        y = divpi(x, L)
        if y is None: return v
        x = y; v += 1
def v2(x):
    c = 0
    while x % 2 == 0: x //= 2; c += 1
    return c
def g(N): return sum(2 ** v2(m) for m in range(1, N + 1))

def check_A():
    for n in (8, 16, 32, 64):
        h = n // 2; E = erec(list(range(h)), h)
        vals = [val(E[l], h) for l in range(h + 1)]
        assert vals == [0] + [h - 2 ** v2(l) for l in range(1, h)] + [0], (n, vals)
        assert all(g(l) + g(h - l) == g(h) - h + 2 ** v2(l) for l in range(1, h))
        # E_H(X)E_H(−X) = 1 − X^n
        prod = [[0] * h for _ in range(2 * h + 1)]
        for i in range(h + 1):
            for k in range(h + 1):
                prod[i + k] = add(prod[i + k], [((-1) ** k) * c for c in mul(E[i], E[k], h)])
        assert prod[0] == [1] + [0] * (h - 1) and prod[2 * h] == [-1] + [0] * (h - 1) and all(not any(p) for p in prod[1:2 * h])
    print("(A) v(e_l([0,h))) = h − 2^{v_2 l}, the g-identity, and E_H(X)E_H(−X) = 1 − X^n: n = 8, 16, 32, 64")
    return 0

def series_inv(P, h, deg):
    inv = [[1] + [0] * (h - 1)]
    for i in range(1, deg + 1):
        acc = [0] * h
        for k in range(1, min(i, len(P) - 1) + 1):
            acc = [a - b for a, b in zip(acc, mul(P[k], inv[i - k], h))]
        inv.append(acc)
    return inv
def series_mul(A, B, h, deg):
    C = []
    for i in range(deg + 1):
        acc = [0] * h
        for k in range(i + 1):
            if k < len(A) and i - k < len(B): acc = add(acc, mul(A[k], B[i - k], h))
        C.append(acc)
    return C
def check_B(rng):
    bad = tests = 0
    for n in (16, 32):
        h = n // 2; EH = erec(list(range(h)), h)
        for _ in range(30):
            V = sorted(rng.sample(range(h), rng.randint(2, min(h, 9)))); W = [x for x in range(h) if x not in V]
            s = [v for v in V if rng.randint(0, 1)]; T = [v for v in V if v not in s] + [v + h for v in s]
            ET = erec(T, h); k = len(T); Es = erec(s, h); EsN = [[((-1) ** i) * c for c in row] for i, row in enumerate(Es)]
            c = series_mul(EsN, series_inv(series_mul(erec(W, h), Es, h, k), h, k), h, k)
            for j in range(k + 1):
                acc = [0] * h
                for i in range(j + 1): acc = add(acc, mul(EH[j - i], c[i], h))
                tests += 1; bad += (acc != ET[j])
    print(f"(B) twisted product E_T = E_H·E_s(−X)/(E_W E_s): {tests} records, {bad} failures")
    assert bad == 0
    return 0

def check_C():
    out = []
    for n in (8, 16, 32, 64):
        h = n // 2; a = h.bit_length() - 1; T = [x for x in range(h) if x not in (0, h // 2)]; j = h // 2 - 1
        E = erec(T, h); v = val(E[j], h); out.append((n, v, (h // 2) * (a - 1), any(E[j]), all(c % 4 == 0 for c in E[j])))
    print("(C) family T = [0,h)∖{0,h/2}, j = h/2−1: (n, v, (h/2)(a−1) [fits n ≤ 64 only], nonzero, 4 | e_j) = " + str(out))
    assert all(v == p and nz for n, v, p, nz, d in out)
    assert out[-1][4] and out[-1][0] == 64            # the counterexample to (K1⁺) at n = 64
    assert not any(d for n, v, p, nz, d in out[:-1]) # and 4 ∤ e_j at n ≤ 32
    return 0

def main():
    rng = random.Random(57)
    bad = check_A() + check_B(rng) + check_C()
    assert bad == 0
    print("\nPASS — NS1003 §57.  The ground state [0,h) has v(e_l) = h − 2^{v_2 l} (Kummer); every fold-injective set is\n"
          "the ground state twisted at its defect; and (K1⁺) is FALSE at n = 64: 4 | e_15([0,32)∖{0,16}) ≠ 0, with the\n"
          "family's depth growing with the conductor (v/h = 0.5, 1, 1.5, 2, 2.4).  (K1) still holds on it.\n"
          "The prize is not proved.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
