#!/usr/bin/env python3
"""NS1003 §52 — the smooth-domain properties applied to the minimal core problem.

(a) The minimal form: for a fold V ⊂ [0,h) and a section s ∈ {0,1}^V, T_s = {v + h s_v} and
    e_j(T_s) = Σ_{|S|=j} (−1)^{⟨s,1_S⟩} ζ^{ΣS}  — the Walsh coefficient at s of the layer-j wave W_j(S) = ζ^{ΣS}.
    (K1) ⟺ every layer wave has full Walsh support.  Checked exactly against the negacyclic e_j.
(b) "Signs cost h digits":  e_j(T_s) = e_j(V) − 2·e_j^odd(V,s),  e_j^odd = Σ_{|S∩s| odd} ζ^{ΣS}.  Exact.
(c) The filter: at odd p the power basis is NOT orthogonal under the trace form (Tr(ζ^a) = 0 unless n/p | a),
    and (Z/p^m)^× is cyclic — so §47's parity-of-energy lemma, §49's cubic lattice and §46's ⟨−1⟩×⟨3⟩ / Q(√2) /
    Pell mechanisms have no p-analogue.  Checked at n = 9, 27, 25.
(d) The minimal open instance: which (k,j) survive the three SECTION-FREE rungs — rung 0 (p ∤ C(k,j)), the
    shadow Σ(p,h), and the lonely coset — exhaustively at n = 16 and n = 27: none survive.  Scratch min3b.py
    (DP counts, sampled): n = 25 none; n = 32 1 069 of 30 000 sets' pairs survive, smallest (k,j) = (8,4);
    n = 64 22 survivors, all k ≥ 22 at j ≈ k/2; n = 81 28 survivors, all (25,8) and (25,17); n = 128 (3 000 sampled) none.
"""
import itertools, math, cmath
from math import comb

def mul(a, b, h):
    r = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < h: r[k] += x * y
                    else:     r[k - h] -= x * y
    return r
def mono(e, h, c=1):
    e %= 2 * h; s = c
    if e >= h: e -= h; s = -s
    r = [0] * h; r[e] = s; return r
def add(a, b): return [x + y for x, y in zip(a, b)]
def erec(V, N):
    h = N // 2; P = [[1] + [0] * (h - 1)]
    for t in V:
        z = mono(t, h); Q = [list(c) for c in P] + [[0] * h]
        for i, c in enumerate(P): Q[i + 1] = add(Q[i + 1], mul(c, z, h))
        P = Q
    return P
def Nj(V, j, M):
    F = [0] * M
    for S in itertools.combinations(V, j): F[sum(S) % M] += 1
    return F

def check_walsh_and_digits():
    """(a) and (b) for every fold V ⊂ [0,8) and every section at n = 16"""
    N, h = 16, 8; bad_a = bad_b = 0; tot = 0
    for k in range(1, h + 1):
        for V in itertools.combinations(range(h), k):
            for s in itertools.product((0, 1), repeat=k):
                T = [v + h * sv for v, sv in zip(V, s)]
                E = erec(T, N); tot += 1
                for j in range(k + 1):
                    walsh = [0] * h; odd = [0] * h; plain = [0] * h
                    for S in itertools.combinations(range(k), j):
                        tot_sum = sum(V[i] for i in S)
                        m = mono(tot_sum, h)
                        sign = -1 if sum(s[i] for i in S) % 2 else 1
                        walsh = add(walsh, [sign * x for x in m]); plain = add(plain, m)
                        if sign < 0: odd = add(odd, m)
                    if walsh != E[j]: bad_a += 1
                    if [p - 2 * o for p, o in zip(plain, odd)] != E[j]: bad_b += 1
    print(f"(a) e_j(T_s) = Walsh coefficient of the layer wave: {tot} (V,s) pairs at n = 16, {bad_a} failures\n"
          f"(b) e_j(T_s) = e_j(V) − 2 e_j^odd(V,s): {bad_b} failures")
    assert bad_a == 0 and bad_b == 0
    return 0

def check_filter():
    out = []
    for p, m in ((2, 4), (3, 2), (3, 3), (5, 2)):
        n = p ** m; phi = n - n // p
        # trace form on the power basis ζ^0..ζ^{phi-1}: Tr(ζ^a) = Σ_{c coprime} ζ^{ac}
        def tr(a):
            return round(sum(cmath.exp(2j * math.pi * a * c / n) for c in range(n) if math.gcd(c, n) == 1).real)
        offdiag = sum(1 for i in range(phi) for k in range(i + 1, phi) if tr(i - k) != 0)
        # cyclicity of (Z/n)^×: is there a generator?
        units = [c for c in range(1, n) if math.gcd(c, n) == 1]
        def order(c):
            x, o = c, 1
            while x != 1: x = x * c % n; o += 1
            return o
        cyclic = any(order(c) == len(units) for c in units)
        out.append((n, offdiag, cyclic))
    print("(c) filter: (n, #nonzero off-diagonal trace pairs in the power basis, (Z/n)^× cyclic): " + str(out))
    assert out[0][1] == 0 and not out[0][2]                 # n = 16: orthogonal basis, group not cyclic
    assert all(o > 0 and c for n, o, c in out[1:])           # odd p: not orthogonal, cyclic
    return 0

def check_minimal_instance():
    res = {}
    for p, m in ((2, 4), (3, 3)):
        n = p ** m; q = n // p; cosets = [[u + q * i for i in range(p)] for u in range(q)]
        stat = {'r0': 0, 'sh': 0, 'lf': 0, 'open': 0}; surv = {}
        for choice in itertools.product(range(p + 1), repeat=q):
            V = [cosets[u][c] for u, c in enumerate(choice) if c < p]; k = len(V)
            if k < 2: continue
            Vb = [v % q for v in V]
            for j in range(1, k):
                if comb(k, j) % p: stat['r0'] += 1; continue
                if any(x % p for x in Nj(Vb, j, q)): stat['sh'] += 1; continue
                F = Nj(V, j, n)
                if any(min(F[u + q * i] for i in range(p)) == 0 < max(F[u + q * i] for i in range(p)) for u in range(q)):
                    stat['lf'] += 1; continue
                stat['open'] += 1; surv[(k, j)] = surv.get((k, j), 0) + 1
        res[n] = (stat, surv)
        print(f"(d) n={n}: certified by rung 0 / shadow / lonely coset: {stat['r0']} / {stat['sh']} / {stat['lf']}; "
              f"survivors needing the section: {stat['open']} {sorted(surv.items())[:12]}")
    assert res[16][0]['open'] == 0
    return 0

def main():
    bad = check_walsh_and_digits() + check_filter() + check_minimal_instance()
    assert bad == 0
    print("\nPASS — NS1003 §52.  The minimal core problem is the full Walsh support of the layer wave ζ^{ΣS} on the\n"
          "cube of a fold V; the section enters only through 2·e_j^odd, so the shadow is the sign-free part and the\n"
          "problem is the integral equation e_j(V) ≠ 2 e_j^odd(V,s).  The 2-specific mechanisms (⟨−1⟩×⟨3⟩, Q(√2),\n"
          "Pell, the orthogonal power basis, parity of energy) have no p-analogue and cannot be essential if (K1_p)\n"
          "holds.  The prize is not proved.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
