"""O026w -- THE BORN BOUND ON THE CROSS-PAIR EDGE IS A THEOREM: d* <= 1  [P], verified on every cross-pair member at h = 32, 64.

Cross pair:  S = 2A u (2Bbar+1), A = C_r u C_{r+1} (classes mod 4 of Z/n), n = h/2 >= 16, |Bbar| = 2 mod 4, Bbar phase to n-6+beta digits.
Over Z[eta] = Z[x]/(x^n+1), pi = 1-eta, q = 1+eta^2 = pi^2 u_q:   a+ = 2 eta^r/(pi q),  p2 = 0,  p3 = 2 eta^{3r}/(sigma3(pi) sigma3(q)),
e2(A+) = 2 eta^{2r}/(pi q)^2, and (O026 §24)  e = EE+/2 = eta^{3r}/(3 sigma3(pi) sigma3(q)) + 4 eta^{3r}/(3 pi^3 q^3) + eta^{r+1} e2(Bbar)/(pi q).
The middle term has depth 2n-9 >= n (n >= 16), so mod 2:  e = N / w'^3  with  N = eta^{3r}/u3^3 + eta^{r+1} e2(Bbar)  (mod w'^6),
using u_q = 1 and sigma3(u_q) = 1 over F2 (1 + eta^2 = w'^2 exactly), u3 = sigma3(pi)/pi.
  * integrality of e (phase) forces  e2(Bbar) = eta^{2r-1}/u3^3 (mod w'^3), i.e. (1,0,1,1) for r even and (1,0,0,1) for r odd as
    a four-digit target; so E'_0 = 1, E'_1 = 0 (hence beta >= 2), and  e_0 = digit 3 of N = E'_3 + 1  (the target's digit 3 is 1 in both cases).
  * mirror shape (the cross pair is the odd half): the same computation on OO+ with eta^{2r+1}/u3^3 gives o_0 = E'_3 + 1.
  * E'_3 = #{pairs of Bbar with s+t = 3 mod 4} = c0 c3 + c1 c2 = 0  because beta >= 2 gives c0 = c2, c1 = c3 (mod 2).
THEOREM.  e_0 = 1 (or o_0 = 1 in the mirror shape), hence d*(S) = [e_0 = o_0] <= 1: every cross-pair padding has d* <= 1.  No sign word is needed.
Run: python3 experiments/o026w_crosspair_born_bound.py   (~4 min)"""
import sys, os, itertools, time, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026u_sign_operator import pincer
from o026_radial_escape import phase_shadows, dstar, superset_zeta, families64
from o026b_spine_defect import ek, depth
from collections import Counter
T0 = time.time()
def bits(u, n): return superset_zeta([p & 1 for p in u], n)
def vw(f, n): return depth(f, n) if any(f) else 99
def e3zero(S, h):
    v = [0] * h
    for a, b, c in itertools.combinations(S, 3): v[(a + b + c) % h] ^= 1
    return not any(v)
def crosspair_members(h):
    """all phase S in Z/h of the shape cross pair ⊔ (2B+1) or its mirror: h = 32 from the census; h = 64 from the near-phase search of o026r"""
    n = h // 2; out = set()
    if h == 32:
        for S in phase_shadows(32):
            A = [s // 2 for s in S if s % 2 == 0]; B = [s // 2 for s in S if s % 2]
            for X, Y in ((A, B), (B, A)):
                if len(X) == n // 2 and vw(ek(X, 1, n), n) == n - 3: out.add(tuple(S))
        return sorted(out)
    N = 16; mask = (1 << N) - 1
    ctz = np.full(1 << N, N, dtype=np.int8)
    for x in range(1, 1 << N): ctz[x] = (x & -x).bit_length() - 1
    sets = [m for m in range(1 << N) if bin(m).count('1') % 2 == 0 and m]
    b2i = lambda v: sum(b << i for i, b in enumerate(v))
    E1 = np.zeros(len(sets), dtype=np.int64); E2 = np.zeros(len(sets), dtype=np.int64); E3 = np.zeros(len(sets), dtype=np.int64)
    for i, m in enumerate(sets):
        X = [j for j in range(N) if m >> j & 1]
        E1[i] = b2i(superset_zeta(ek(X, 1, N), N)); E2[i] = b2i(superset_zeta(ek(X, 2, N), N)); E3[i] = b2i(superset_zeta(ek(X, 3, N), N))
    ymul = lambda f: (f ^ (f << 1)) & mask
    def mulc(c, V):
        r = np.zeros_like(V)
        for k in range(N):
            if c >> k & 1: r ^= (V << k) & mask
        return r
    YE3 = ymul(E3); Bs = []
    for i in range(len(sets)):
        b1, e21, e31 = int(E1[i]), int(E2[i]), int(E3[i])
        Ep = e31 ^ ymul(mulc(b1, E2)); Op = mulc(e21, E1) ^ YE3
        ok = (ctz[Ep ^ Op] >= 13) & (ctz[Op] >= 13)
        for j in np.nonzero(ok)[0]:
            B1 = [t for t in range(16) if sets[i] >> t & 1]; B2 = [t for t in range(16) if sets[int(j)] >> t & 1]
            B = sorted([2 * x for x in B1] + [2 * x + 1 for x in B2])
            if len(B) % 4 == 2: Bs.append(B)
    for B in Bs:
        for r in range(4):
            A = [i for i in range(32) if i % 4 in (r, (r + 1) % 4)]
            for S in (sorted([2 * a for a in A] + [2 * b + 1 for b in B]), sorted([2 * b for b in B] + [2 * a + 1 for a in A])):
                if e3zero(S, 64): out.add(tuple(S))
    return sorted(out)
C = Counter()
for h in (32, 64):
    n = h // 2; mem = crosspair_members(h)
    for S in mem:
        A = [s // 2 for s in S if s % 2 == 0]; B = [s // 2 for s in S if s % 2]          # true even / odd halves
        cross_even = len(A) == n // 2 and vw(ek(A, 1, n), n) == n - 3
        X, Y = (A, B) if cross_even else (B, A)                                          # X = the cross pair, Y = the other half
        r = next(k for k in range(4) if set(x % 4 for x in X) == {k, (k + 1) % 4})
        y_ = bits(ek(Y, 1, n), n); beta = next(j for j in range(n) if y_[j]); e2Y = bits(ek(Y, 2, n), n)
        c = [sum(1 for s in Y if s % 4 == k) for k in range(4)]
        # the mod-w'^3 pin of the other half's pair record:  eta^{2r-1}/u3^3 (cross pair even)  or  eta^{2r+1}/u3^3 (cross pair odd)
        k = (2 * r - 1) if cross_even else (2 * r + 1)
        target = (1, 0, 1, 1) if k % 4 == 3 else (1, 0, 0, 1)
        assert beta >= 2 and tuple(e2Y[:3]) == target[:3] and (c[0] * c[3] + c[1] * c[2]) % 2 == e2Y[3] == 0
        EEp, OOp, ap, bp, E2p = pincer([(s, 0) for s in A], [(s, 0) for s in B], n)
        e = bits([p // 2 for p in EEp], n); o = bits([p // 2 for p in OOp], n)
        assert (e[0] if cross_even else o[0]) == 1                                       # the theorem's digit: 1 + E'_3 with E'_3 = 0
        dS = dstar(list(S), h)[0]; assert dS == (1 if e[0] == o[0] else 0) and dS <= 1
        C[(h, 'cross even' if cross_even else 'cross odd', beta, e3zero(Y, n), dS)] += 1
    print(f"h={h}: {len(mem)} cross-pair members; (h, side, beta, other half phase?, d*): {dict(sorted((k, v) for k, v in C.items() if k[0] == h))}  [{time.time()-T0:.0f}s]")
assert sum(C.values()) >= 128 + 1024
print("all assertions passed")
