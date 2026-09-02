"""O026b -- THE KILL IN CLOSED FORM: the carry is the second Z-block of the mod-2 amplitude at the
doubled conductor, and the parity split turns it into ONE operator, the spine defect.

Let T in Z/2h be pair-free (no two elements h apart), h = 2^kappa, with parity halves
A = T_even/2, B = (T_odd - 1)/2 in Z/h (each pair-free in Z/h: no two elements h/2 apart).
In R = F2[y]/(y^h - 1) = F2[w]/(w^h), w = 1 + y, put

    a = e1(A),  b = e1(B),  E2 = e2(A) + y*e2(B),   gamma(x) = x^2 + sigma3(x)/x   (spine defect;
    gamma(f) = 0  <=>  sigma3(f) = f^3 is SAFETY.md 4's Gaussian spine equation),

    EE = e3(A) + y*e1(A)*e2(B) = a * (gamma(a) + E2),
    OO = e2(A)*e1(B) + y*e3(B) = b * (y*gamma(b) + E2).

THEOREM (verified below).  In F2[Y]/(Y^{2h} - 1) = F2[Z]/(Z^{2h}):
    e3bar(T) = EE(Y^2) + Y*OO(Y^2),   hence   v(e3bar(T)) = min( 2 v(EE + OO),  2 v(OO) + 1 ).
Phase  <=> v >= h  <=> EE, OO in (w^{h/2}).   The kill target of O026 is the carry Q, with
    e3bar(T) = Z^h * Q   (Q = the second Z-block),  and  d*(S) = max_b v(Q + A b) = max_b v(F(b)):
the escape depth is the SAME with target Q as with target gamma + Q (4828/4828), i.e. the pattern
part gamma lies in im A + (z^6) on every member.  Therefore

    BORN BOUND  <=>  no mixed-parity pair-free T in Z/2h has v(e3bar(T)) >= h + 6
                <=>  no nonempty pair-free A, B in Z/h have  EE, OO in (w^{h/2 + 3})
                <=>  E2 never matches gamma(a) to depth h/2+3-v(a) AND y*gamma(b) to depth h/2+3-v(b).

Run: python3 experiments/o026b_spine_defect.py     (~4 minutes)
"""
import os, sys, itertools, random
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, families64, mixed, dstar, reduce_t, superset_zeta

def e3bar(T, n):
    v = [0] * n
    for a, b, c in itertools.combinations(T, 3): v[(a + b + c) % n] ^= 1
    return v
def ek(S, k, n):
    v = [0] * n
    for c in itertools.combinations(S, k): v[sum(c) % n] ^= 1
    return v
def depth(bits, n):
    Z = superset_zeta(bits, n)
    return next((j for j in range(n) if Z[j]), n)
def mul(u, v, n):
    r = [0] * n
    for i, x in enumerate(u):
        if x:
            for j, y in enumerate(v):
                if y: r[(i + j) % n] ^= 1
    return r
def add(u, v): return [x ^ y for x, y in zip(u, v)]
def ymul(u, n): return [u[(i - 1) % n] for i in range(n)]
def wmul(u, v, n):
    r = [0] * n
    for i, x in enumerate(u):
        if x:
            for j, y in enumerate(v):
                if y and i + j < n: r[i + j] ^= 1
    return r
def winv(u, n):
    assert u[0] == 1
    nil = list(u); nil[0] = 0; inv = [1] + [0] * (n - 1); p = inv[:]
    for _ in range(n):
        p = wmul(p, nil, n)
        if not any(p): break
        inv = add(inv, p)
    return inv
def sigma3(u, n):
    r = [0] * n
    for i, x in enumerate(u):
        if x: r[(3 * i) % n] ^= 1
    return r
def gamma(a, n):
    """spine defect a^2 + sigma3(a)/a in the w-basis (a != 0)."""
    aw = superset_zeta(a, n); al = depth(a, n)
    v = aw[al:] + [0] * al
    s3 = superset_zeta(sigma3(a, n), n); assert not any(s3[:al])
    q = wmul(s3[al:] + [0] * al, winv(v, n), n)
    return add(wmul(aw, aw, n), q)
def Qvec(S, h):
    Z = superset_zeta(e3bar(S, 2 * h), 2 * h)
    assert not any(Z[:h])
    return sum(Z[h + j] << j for j in range(h))

if __name__ == "__main__":
    random.seed(0)
    mem = {8: phase_shadows(8), 16: phase_shadows(16), 32: phase_shadows(32)}
    fam = families64(mem[32]); mem[64] = sorted(set(S for F in fam.values() for S in F))
    # (1) the carry target gives the same escape depth as the full target
    same = tot = 0
    for h, M in mem.items():
        for S in M:
            d, t, basis = dstar(S, h)
            dQ = reduce_t(Qvec(S, h), basis); dQ = h if dQ is None else dQ
            tot += 1; same += (d == dQ)
    assert same == tot
    print(f"(1) d*(target Q) == d*(target gamma+Q) on {same}/{tot} members (h = 8..64)")
    # (2) closed forms + valuation formula on random lifts of mixed members
    ok = N = 0; comp = 0
    for h in (8, 16, 32):
        for S in mem[h]:
            if not mixed(S): continue
            for trial in range(4):
                T = [s + h * random.randint(0, 1) if trial else s for s in S]
                A = sorted((t // 2) % h for t in T if t % 2 == 0); B = sorted(((t - 1) // 2) % h for t in T if t % 2)
                n = h
                a, b = ek(A, 1, n), ek(B, 1, n); E2 = add(ek(A, 2, n), ymul(ek(B, 2, n), n))
                EE = add(ek(A, 3, n), ymul(mul(a, ek(B, 2, n), n), n)); OO = add(mul(ek(A, 2, n), b, n), ymul(ek(B, 3, n), n))
                ga, gb = gamma(a, n), gamma(b, n)
                yw = superset_zeta([0, 1] + [0] * (n - 2), n)
                EEw = wmul(superset_zeta(a, n), add(ga, superset_zeta(E2, n)), n)
                OOw = wmul(superset_zeta(b, n), add(wmul(yw, gb, n), superset_zeta(E2, n)), n)
                vT = depth(e3bar(T, 2 * h), 2 * h)
                N += 1
                ok += (EEw == superset_zeta(EE, n) and OOw == superset_zeta(OO, n) and vT == min(2 * depth(add(EE, OO), n), 2 * depth(OO, n) + 1))
                c = depth(superset_zeta(add(ga, wmul(yw, gb, n)), n), n) if False else next((j for j in range(n) if add(ga, wmul(yw, gb, n))[j]), n)
                comp += (c >= min(depth(EE, n) - depth(a, n), depth(OO, n) - depth(b, n)))
    assert ok == N and comp == N
    print(f"(2) EE = a(gamma(a)+E2), OO = b(y gamma(b)+E2), v(e3bar(T)) = min(2v(EE+OO), 2v(OO)+1): {ok}/{N};"
          f" compatibility gamma(a) = y gamma(b) to depth min(v(EE)-v(a), v(OO)-v(b)): {comp}/{N}")
    # (3) the spine defect at the bottom is quantized
    for n in (8, 16):
        tab = defaultdict(set); odd_deep = True; cnt = 0
        for mask in range(1, 1 << n):
            A = [i for i in range(n) if mask >> i & 1]
            if any((x + n // 2) % n in A for x in A): continue
            g = gamma(ek(A, 1, n), n); cnt += 1
            tab[(len(A) % 4, depth(ek(A, 1, n), n))].add(tuple(g[:6]))
            if len(A) % 2: odd_deep &= not any(g[:4])
        assert odd_deep
        print(f"(3) h={n}: {cnt} pair-free A; gamma(e1(A)) mod w^6 takes <= {max(len(v) for v in tab.values())} values per (|A| mod 4, v(a)) class;"
              f" |A| odd => gamma in (w^4): {odd_deep}")
    print("Safety(3) is not proved; the prize is not proved.")
