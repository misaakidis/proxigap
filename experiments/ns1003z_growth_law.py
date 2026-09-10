#!/usr/bin/env python3
"""NS1003 §58 — THE EXACT GROWTH LAW of the worst family T_h = [0,h)∖{0,h/2} at the middle layer j = h/2−1.

Split e_j(T) = P + ζQ, P, Q ∈ Z[ξ] (ξ = ζ²); P = even-index part, ζQ = odd-index part of the coefficient vector;
v(e_j) = min(v(P), v(ζQ)) whenever they differ.  Self-similarity T_h = 2T_{h/2} ⊔ (2H'+1), H' = [0,h/2), gives
   e_j(T_h) = Σ_l ζ^{l²} [h/2,l]_ξ e_{j−l}(T_{h/2}),   ζQ = Σ_{l odd}(…),  P = Σ_{l even}(…).
Measured laws (conductor-2h units), b = v_2(j+1), j odd:
   (Q-law)  v(ζQ_j) = h + 2^{b+1} − 6 + (h/2)·[j = h/2−1]          (all odd j, h = 8..64; middle up to 512)
   (P-law)  v(P_{h/2−1}) = h/2 + 2 M(h/2)                            (middle; h = 8..128)
Hence  M(h) := v(e_{h/2−1}(T_h)) = min(h/2 + 2M(h/2), 5h/2 − 6),  M(4) = 2:
   M = 2, 8, 24, 64, 154, 314, 634, 1274 at h = 4..512, i.e. M(h) = 5h/2 − 6 for h ≥ 64 — the depth SATURATES at 2
   (v/h → 5/2), correcting §57's "unbounded".  The fast exact evaluation uses Gaussian-binomial units:
   e_l(H) = ζ^{l(l−1)/2}[h−1,l−1]_ζ·2/(1−ζ^l), [h−1,l]_ζ = ∏_{m≤l} U_{h−m}U_m^{−1}, U_m = (1−ζ^m)/(1−ζ^{2^{v_2 m}}).
"""
import sys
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
def family(h): return [x for x in range(h) if x not in (0, h // 2)]

def check_components():
    out = {}
    for h in (8, 16, 32, 64):
        T = family(h); E = erec(T, h); bad = 0; rows = []
        for j in range(1, len(T), 2):
            P = [c if i % 2 == 0 else 0 for i, c in enumerate(E[j])]; zQ = [c if i % 2 else 0 for i, c in enumerate(E[j])]
            vP, vQ, v = val(P, h), val(zQ, h), val(E[j], h)
            b = v2(j + 1); mid = (j == h // 2 - 1)
            pred_Q = h + 2 ** (b + 1) - 6 + (h // 2 if mid else 0)
            if vQ != pred_Q: bad += 1
            if vP != vQ and v != min(vP, vQ): bad += 1
            if mid: rows.append((vP, vQ, v))
        out[h] = (bad, rows[0])
        print(f"(A,B) h={h}: Q-law v(ζQ_j) = h + 2^{{b+1}} − 6 + (h/2)[middle] and v = min(vP, vQ): {bad} failures; middle (vP, vQ, v) = {rows[0]}")
        assert bad == 0
    M = {4: 2}
    for h in (8, 16, 32, 64):
        M[h] = out[h][1][2]
        assert out[h][1][0] == h // 2 + 2 * M[h // 2], "P-law at the middle"
        assert M[h] == min(h // 2 + 2 * M[h // 2], 5 * h // 2 - 6)
    print(f"(B) P-law v(P_mid) = h/2 + 2M(h/2) and M(h) = min(h/2 + 2M(h/2), 5h/2 − 6): OK, M = {M}")
    return 0

def geom(e, c, h):
    r = [0] * h
    for k in range(c): r = add(r, mono(k * e, h))
    return r
def fastM(h):
    """exact v(e_{h/2−1}(T_h)) via Gaussian-binomial units, O(h^3)"""
    n = 2 * h; one = [1] + [0] * (h - 1); two_over = {}
    for b in range(0, h.bit_length()):
        ordw = n // (2 ** b); acc = one
        for c in range(3, ordw, 2): acc = mul(acc, [a - b_ for a, b_ in zip(one, mono(2 ** b * c, h))], h)
        two_over[b] = acc
    def U(m):
        b = v2(m); e = 2 ** b; return geom(e, m // e, h)
    def Uinv(m):
        b = v2(m); e = 2 ** b; c = m // e; return geom(e * c, pow(c, -1, n // e), h)
    j = h // 2 - 1; binom = one; total = [0] * h; iexp = h // 2
    for l in range(1, h // 2):
        el = mul(mul(binom, mono(l * (l - 1) // 2, h), h), mul(two_over[v2(l)], Uinv(l), h), h)
        if l % 2 == 1:
            total = add(total, mul(el, mono(iexp, h), h) if l % 4 == 1 else el)
        elif l % 4 == 2:
            total = [a - b for a, b in zip(total, mul(add(one, mono(iexp, h)), el, h))]
        binom = mul(mul(binom, U(h - l), h), Uinv(l), h)
    return val(total, h)

def check_law():
    vals = {}
    for h in (8, 16, 32, 64, 128, 256):
        vals[h] = fastM(h)
    print(f"(C) M(h) by the fast unit evaluation: {vals}")
    assert vals[8] == 8 and vals[16] == 24 and vals[32] == 64
    assert all(vals[h] == 5 * h // 2 - 6 for h in (64, 128, 256)), "M(h) = 5h/2 − 6 for h ≥ 64"
    assert vals[64] == val(erec(family(64), 64)[31], 64)   # cross-check fast vs direct
    return 0

def main():
    bad = check_components() + check_law()
    assert bad == 0
    print("\nPASS — NS1003 §58.  M(h) = min(h/2 + 2M(h/2), 5h/2 − 6) with M(4) = 2, so M(h) = 5h/2 − 6 for h ≥ 64\n"
          "(verified through h = 256 here, 512 in scratch): the worst family's depth saturates at 2, v/h → 5/2.\n"
          "The ζ-odd component obeys v(ζQ_j) = h + 2^{v_2(j+1)+1} − 6 (+h/2 at the middle).  The prize is not proved.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
