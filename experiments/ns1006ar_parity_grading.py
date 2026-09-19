"""The parity grading proves the degree-2 case of Schur-(K1) for every m.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 51.
Z[zeta] = Z[eta] + zeta Z[eta] (eta = zeta^2).  Split a pair-free T by the parity of the exponent: X = {eta^b : b in B0}, X' = zeta {eta^b : b in B1} (with signs).
      h_2(T) = [h_2(X) + h_2(X')]  +  zeta * U V,        e_2(T) = [e_2(X) + e_2(X')] + zeta * U V,        U = sum +-eta^b (B0),  V = sum +-eta^b (B1),
the bracket in Z[eta], the last term in zeta Z[eta].  If B0, B1 are both non-empty, U and V are non-zero mod 2 (distinct exponents mod g = h/2), so
v_pi(U) = u = ord_w F_B0 <= g-1, v_pi(V) = s <= g-1 (pi = 1 - eta, v_pi(2) = g) and v_pi(UV) = u + s <= 2g - 2 < v_pi(4).
  G1  odd part of h_2(T) and of e_2(T) equals U V                                (exact, in Z[zeta])
  G2  v_pi(U V) = ord F_B0 + ord F_B1 <= 2g - 2                                  (so h_2, e_2 are not 0 mod 4)
  G3  v_zeta(h_2(T)), v_zeta(e_2(T)) <= 2 (u + s) + 1 < 2h = v_zeta(4)
n = 16: every pair-free set with both parities.  n = 32, 64: random sets, and at n = 64 every lift of the four first-digit survivors of section 9.
"""
import sys, itertools, random
sys.path.insert(0, 'experiments')
from ns1006g_two_metrics import val, INF
def mul(h, a, b):
    out = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k >= h: out[k - h] -= x * y
                    else: out[k] += x * y
    return out
def mono(h, e):
    v = [0] * h; e %= 2 * h
    if e >= h: v[e - h] = -1
    else: v[e] = 1
    return v
def ord2(g, B):
    """order of F_B = sum q^b in F_2[q]/(q^g - 1) = F_2[w]/w^g"""
    c = [0] * g
    for b in B: c[b % g] ^= 1
    r = 0
    while r < g:
        if sum(c) % 2: return r
        q = [0] * g; s = 0                                  # divide by (1 + q):  c = (1+q) * q',  q'_k = c_{k+1} + ... + c_{g-1}
        for k in range(g - 1, 0, -1):
            s ^= c[k]; q[k - 1] = s
        c = q; r += 1
    return g
def check(n, T):
    h = n // 2; g = h // 2
    xs = [mono(h, e) for e in T]; t = len(T)
    e2 = [0] * h; p2 = [0] * h
    for i in range(t):
        p2 = [a + b for a, b in zip(p2, mono(h, 2 * T[i]))]
        for j in range(i + 1, t): e2 = [a + b for a, b in zip(e2, mono(h, T[i] + T[j]))]
    h2 = [a + b for a, b in zip(e2, p2)]
    ev = [e for e in T if e % 2 == 0]; od = [e for e in T if e % 2]
    U = [0] * h; V = [0] * h                                                     # as elements of Z[zeta]; V carries the factor zeta
    for e in ev: U = [a + b for a, b in zip(U, mono(h, e))]
    for e in od: V = [a + b for a, b in zip(V, mono(h, e))]
    UV = mul(h, U, V)
    for f in (h2, e2):
        assert [f[k] if k % 2 else 0 for k in range(h)] == UV, "G1"
    u = ord2(g, [e // 2 for e in ev]); s = ord2(g, [e // 2 for e in od])
    assert u <= g - 1 and s <= g - 1 and val(n, UV) == 2 * (u + s), "G2"         # v_zeta = 2 v_pi on Z[eta]; the factor zeta is a unit
    return max(val(n, h2), val(n, e2)), 2 * (u + s) + 1
def lifts(n, A):
    h = n // 2
    for eps in itertools.product((0, 1), repeat=len(A) - 1):
        yield [A[0]] + [a + h * e for a, e in zip(A[1:], eps)]
if __name__ == "__main__":
    random.seed(1)
    for n, mode in ((16, "all"), (32, "random"), (64, "random")):
        h = n // 2; cnt = 0; worst = 0; slack = 10**9
        if mode == "all":
            gen = (list(T) for k in range(2, h + 1) for A in itertools.combinations(range(h), k) for T in lifts(n, list(A)))
        else:
            gen = (sorted(a + h * random.randrange(2) for a in random.sample(range(h), random.randrange(2, h + 1))) for _ in range(20000))
        for T in gen:
            if len({e % 2 for e in T}) < 2: continue
            v, bound = check(n, T); assert v <= bound < 2 * h, "G3"
            worst = max(worst, v); slack = min(slack, 2 * h - v); cnt += 1
        print(f"PASS G1-G3  n={n} ({mode}): {cnt} pair-free sets with both parities; max v_zeta(h_2 or e_2) = {worst}, v_zeta(4) = {2*h}, smallest gap {slack}")
    C32 = [(0, 1, 2, 4, 6, 8, 9, 10, 17, 20, 22, 25), (0, 1, 3, 5, 7, 8, 11, 16, 17, 23, 24, 29), (0, 1, 3, 5, 8, 9, 15, 16, 19, 21, 23, 24), (0, 1, 3, 7, 8, 11, 13, 16, 17, 21, 23, 24)]
    for A in C32:
        vs = [check(64, T) for T in lifts(64, list(A))]
        print(f"PASS  first-digit survivor {A}: 2^11 lifts, max v_zeta(h_2 or e_2) = {max(v for v, _ in vs)}, bound 2(u+s)+1 = {vs[0][1]}, v_zeta(2) = 32, v_zeta(4) = 64")
