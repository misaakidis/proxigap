"""o026sn -- the induction across digits: the carry ladder, the turn-to-turn formula with its dichotomy, and the Frobenius tower to the
third digit.  (A) [P] the carry polynomial S = sum_(0<i<h) C(h,i)/2 t^i has v2(S_i) = k - 1 - v2(i) (Kummer): the odd rotations of the
2^(m+1)-gon enter at digit m, and the square's coefficient is -1 mod 4.  (B) [P] when the reduced record R = P mod (t^h + 1) is even, with
P = P0 + 2 P1, Q0 = P0/(t^h + 1) over F2 and K = (P0 - (t+1)^h Q0)/2, the next digit is R/2 = K + P1 + t^(h/2) Q0 mod (2, (t+1)^h); hence with
J0 = J - h: J1 = J0 if ord(K + P1) > J0 (no accident), J1 = ord(K + P1) if < J0 (a loss), and if ord(K + P1) = J0 (a tie) J1 =
min(ord(K + P1 - Q0), J0 + h/2) unless the two coincide (a double coincidence), which is the only way past the half turn.  [T] at conductor
128 on the rigid fold (base, parity, mod-4, ten random sections) and a two-point defect (base, parity, four random), layers 31, 30, 16, 7:
the formula is exact on all 32 single-turn readings; 6 no-accident, 9 losses, 4 ties with J1 = 12, 14, 16, 38 against J0 + h/2 = 42, 42, 42, 66,
and no double coincidence.  (C) [P] the Frobenius tower (NS1003 section 54): e_j^(N)(S) = e_j^(2N)(S)^2 + 2 (-1)^j sum_(i<j) (-1)^i
e_i^(2N) e_(2j-i)^(2N), exact in Z[zeta_2N]; [T] 155 of 155 at (32, 64) and at (64, 128) on random fold-injective sets; its composition gives
the record modulo 8 in the conductor-4n records of the lift, e_j^(n) = A_j^2 + 4(A_j B_j + B_j^2) + 2 sum s_i A_i A_(2j-i) + 4 sum s_i (A_i B_(2j-i)
+ B_i A_(2j-i)) with A_l = (e_l^(4n))^2, B_l = (-1)^l sum_(i<l) (-1)^i e_i^(4n) e_(2l-i)^(4n), s_i = (-1)^(i+j): 75 of 75 exact.  So the
induction across digits is the induction across octaves of the integer lift, each step a Frobenius square plus an interference of layers
(i, 2j - i), and (K1++) is one parity identity in the conductor-4n shadows (framework section 252, places note section 21).
Runtime: about 10 s.
"""
import sys, random, itertools, time
from math import comb
import numpy as np
h = 64; N = 2*h
def raw_record(T, j):
    """unreduced coefficient array of sum over j-subsets of t^(sum I) with signs: T given as list of (v, sign)."""
    maxe = sum(sorted(v for v, s in T)[-j:]) + 1
    dp = [np.zeros(maxe, dtype=object) for _ in range(j+1)]
    dp[0][0] = 1
    for v, s in T:
        for jj in range(min(j, len(T)), 0, -1):
            shifted = np.zeros(maxe, dtype=object)
            shifted[v:] = dp[jj-1][:maxe-v]
            dp[jj] = dp[jj] + s*shifted
    return [int(c) for c in dp[j]]
def ord1(poly2):
    b = [c % 2 for c in poly2]
    while b and b[-1] == 0: b.pop()
    if not b: return None
    m = 0
    while True:
        if sum(b) % 2: return m
        q, r = [0]*(len(b)-1), 0
        for i in range(len(b)-1, 0, -1):
            q[i-1] = b[i] ^ r; r = q[i-1]
        b, m = q, m+1
        while b and b[-1] == 0: b.pop()
        if not b: return None
def div_f2(P0, h):
    """P0 (0/1 list) divided by t^h + 1 over F2: returns quotient (0/1 list) and remainder."""
    p = [c % 2 for c in P0]
    q = [0]*max(1, len(p)-h)
    for d in range(len(p)-1, h-1, -1):
        if p[d]:
            q[d-h] = 1; p[d] ^= 1; p[d-h] ^= 1
    return q, p[:h]
def reduce_mod(P, h):
    out = [0]*h
    for i, c in enumerate(P):
        e = i % (2*h)
        if e >= h: out[e-h] -= c
        else: out[e] += c
    return out
def polymul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for jj, y in enumerate(b): r[i+jj] += x*y
    return r
def addmod2_reduce(*polys):
    acc = [0]*h
    for p in polys:
        for i, c in enumerate(p):
            if c % 2:
                e = i % (2*h)
                acc[e % h] ^= 1  # over F2, t^h = 1
    return acc
# (A) carry ladder as a valuation statement: v2(C(h,i)/2) = k - 1 - v2(i) (Kummer), so position u h/2^m carries exactly 2^(m-1)
Sc = [0] + [comb(h, i)//2 for i in range(1, h)]
k = h.bit_length() - 1
def v2(n): return (n & -n).bit_length() - 1
assert all(v2(Sc[i]) == k - 1 - v2(i) for i in range(1, h))
assert Sc[h//2] % 4 == 3  # the square's coefficient is -1 mod 4, not +1
print("(A) carry ladder: v2(C(h,i)/2) = k-1-v2(i) for all 0<i<h (Kummer); the 2^(m+1)-gon odd rotations carry exactly 2^(m-1); the square coefficient is -1 mod 4")
binom_h = [comb(h, i) for i in range(h+1)]
t0 = time.time()
rng = random.Random(5)
V = [v for v in range(h) if v not in (0, 32)]
secs = [("base", {v: 0 for v in V}), ("parity", {v: v % 2 for v in V}), ("mod4", {v: int(v % 4 == 0) for v in V})]
secs += [(f"rnd{i}", {v: rng.randrange(2) for v in V}) for i in range(10)]
Vd = [v for v in range(h) if v not in (0, 8)]
secs_d = [("dbase", {v: 0 for v in Vd}), ("dparity", {v: v % 2 for v in Vd})] + [(f"drnd{i}", {v: rng.randrange(2) for v in Vd}) for i in range(4)]
stats = {"formula_ok": 0, "formula_n": 0, "nocancel": 0, "cancel_within_half": 0, "double": 0, "J>=2h": 0, "content0": 0}
examples = []
for Vset, slist in ((V, secs), (Vd, secs_d)):
    for sname, s in slist:
        T = [(v, 1 - 2*s[v]) for v in Vset]   # sign = (-1)^s(v): t^(v + h s) = (-1)^s t^v
        for j in (31, 30, 16, 7):
            P = raw_record(T, j)
            P0 = [c % 2 for c in P]
            J = ord1(P0)
            R = reduce_mod(P, h)
            if any(c % 2 for c in R):
                stats["content0"] += 1; continue
            if J >= 2*h:
                stats["J>=2h"] += 1
            Q0, rem = div_f2(P0, h)
            assert not any(rem)
            # K = (P0 - (t+1)^h Q0)/2 mod 2 (integer polynomial arithmetic)
            prod = polymul(binom_h, Q0)
            diff = [(P0[i] if i < len(P0) else 0) - (prod[i] if i < len(prod) else 0) for i in range(max(len(P0), len(prod)))]
            assert all(d % 2 == 0 for d in diff)
            K = [(d//2) % 2 for d in diff]
            P1 = [((c - (c % 2))//2) % 2 for c in P]
            rhs = addmod2_reduce(K, P1, [0]*(h//2) + Q0)   # t^(h/2) Q0
            lhs = [(c//2) % 2 for c in R]
            stats["formula_n"] += 1
            stats["formula_ok"] += (rhs == lhs)
            J0 = J - h
            J1 = ord1(lhs)
            KP1 = addmod2_reduce(K, P1)            # K + P1 mod 2
            oK = ord1(KP1)
            KPQ = addmod2_reduce(K, P1, Q0)        # K + P1 - Q0 mod 2
            oKPQ = ord1(KPQ)
            if J1 is None or J0 >= h:
                stats["deep"] = stats.get("deep", 0) + 1; continue
            if oK is None or oK > J0:
                stats["nocancel"] += 1; assert J1 == J0, (sname, j, J0, J1, oK)
            elif oK < J0:
                stats["loss"] = stats.get("loss", 0) + 1; assert J1 == oK, (sname, j, J0, J1, oK)
            else:  # tie: accident
                pred = min(x for x in (oKPQ, J0 + h//2) if x is not None)
                if oKPQ == J0 + h//2:
                    stats["double_candidate"] = stats.get("double_candidate", 0) + 1
                    stats["double"] += (J1 > J0 + h//2)
                else:
                    assert J1 == pred, (sname, j, J0, J1, oK, oKPQ)
                if J1 <= J0 + h//2: stats["cancel_within_half"] += 1
                examples.append((sname, j, J0, J1, oKPQ, J0 + h//2))
assert stats["formula_ok"] == stats["formula_n"] == 32 and stats["nocancel"] == 6 and stats["loss"] == 9 and stats["cancel_within_half"] == 4 and stats["double"] == 0, stats
assert sorted(e[3] for e in examples) == [12, 14, 16, 38], examples
print("(B) stats:", stats, f"t {time.time()-t0:.0f}s")
print("    accident examples (section, j, J0, J1, ord(K+P1-Q0), J0+h/2):", examples[:16])

# ---- (C) the Frobenius tower
from o026gi_coset_law import Cyc
def rec(C, S, j, scale):
    """e_j of the set {zeta^{scale*s}} in Cyc C (Cyc(M) = Z[zeta_{2M}])."""
    e = [C.mono(0)] + [[0]*C.n for _ in range(j)]
    for s in S:
        x = C.mono(scale*s)
        for i in range(j, 0, -1):
            e[i] = C.add(e[i], C.mul(x, e[i-1]))
    return e
def identity(C, S, j, scale):
    """check e_j at conductor N (scale 2 in Cyc(N)) against the conductor-2N records (scale 1): returns (lhs, rhs) in Cyc(N)."""
    E2 = rec(C, S, 2*j, scale)          # conductor 2N records: scale*s with scale=1 means zeta_{2N}^s
    E1 = rec(C, S, j, 2*scale)          # conductor N records as elements of Z[zeta_2N]: zeta_N = zeta_2N^2
    lhs = E1[j]
    rhs = C.mul(E2[j], E2[j])
    for i in range(j):
        term = C.mul(E2[i], E2[2*j-i])
        sign = 2 * (-1)**j * (-1)**i
        rhs = C.add(rhs, C.scal(sign, term))
    return lhs, rhs, E2
rng = random.Random(7)
h = 16; n = 2*h
C64 = Cyc(32)    # Z[zeta_64]: conductor 2n records (scale 1), conductor n records (scale 2)
C128 = Cyc(64)   # Z[zeta_128]: conductor 4n (scale 1), 2n (scale 2), n (scale 4)
t0 = time.time()
ok1 = ok2 = tot = 0
digits = {}
for trial in range(40):
    size = rng.randrange(5, 12)
    V = rng.sample(range(h), size)
    T = sorted(v + h*rng.randrange(2) for v in V)   # fold-injective subset of Z/32, as integers in [0,32)
    for j in range(2, min(6, size)):
        tot += 1
        lhs, rhs, _ = identity(C64, T, j, 1)
        ok1 += (lhs == rhs)
        lhs2, rhs2, _ = identity(C128, T, j, 2)   # conductor 2n from 4n
        ok2 += (lhs2 == rhs2)
        # the tower: e_j^(n)(T) in Z[zeta_128] via scale 4; its valuation in C128 units (v(2) = 64): turns of n = v/16... content r = floor(v/16)?? careful:
        v = C128.val(rec(C128, T, j, 4)[j])   # valuation in pi_128-units; conductor n: v(2) = 64, one turn at conductor n = 64... 
        # at conductor n = 32 (h=16) the turn is h = 16 in pi_32-units = 64 in pi_128-units
        r, J = (None, None) if v is None else divmod(v, 64)
        digits[r] = digits.get(r, 0) + 1
assert ok1 == tot == 155 and ok2 == 155, (ok1, ok2, tot)
print(f"(C) identity exact: {ok1}/{tot} at (n, 2n) and {ok2}/{tot} at (2n, 4n)", f"t {time.time()-t0:.0f}s")
# explicit second digit via the carry law: 2 | e_j^(n) iff shadow of e_j^(2n) in nu A'; verify on the sample that content>=1 iff e_j^(2n)(T) = 0 mod (2, (t+1)^h)...
# and the three-digit composition: mod 8, e_j^(n) = A^2 + 4(AB + B^2) + 2 sum_i s_i A_i A_{2j-i} + 4 sum_i s_i (A_i B_{2j-i} + B_i A_{2j-i}) where
# A_l = e_l^(4n)^2, B_l = (-1)^l sum_{i<l} (-1)^i e_i^(4n) e_{2l-i}^(4n) (so e_l^(2n) = A_l + 2 B_l exactly), s_i = (-1)^{i+j}.
ok3 = 0; tot3 = 0
for trial in range(25):
    size = rng.randrange(5, 12)
    V = rng.sample(range(h), size)
    T = sorted(v + h*rng.randrange(2) for v in V)
    for j in range(2, min(5, size)):
        tot3 += 1
        E4 = rec(C128, T, 4*j, 1)   # conductor 4n records
        def AB(l):
            A = C128.mul(E4[l], E4[l])
            B = [0]*C128.n
            for i in range(l):
                B = C128.add(B, C128.scal((-1)**(l+i), C128.mul(E4[i], E4[2*l-i])))
            return A, B
        Aj, Bj = AB(j)
        total = C128.add(C128.mul(Aj, Aj), C128.scal(4, C128.add(C128.mul(Aj, Bj), C128.mul(Bj, Bj))))
        for i in range(j):
            Ai, Bi = AB(i); Ak, Bk = AB(2*j - i)
            s = (-1)**(i+j)
            total = C128.add(total, C128.scal(2*s, C128.mul(Ai, Ak)))
            total = C128.add(total, C128.scal(4*s, C128.add(C128.mul(Ai, Bk), C128.mul(Bi, Ak))))
        lhs = rec(C128, T, j, 4)[j]
        diff = C128.sub(lhs, total)
        ok3 += all(d % 8 == 0 for d in diff)
assert ok3 == tot3 == 75, (ok3, tot3)
print(f"(C) three-digit tower formula exact: {ok3}/{tot3}")
print(f"runtime {time.time()-t0:.0f} s. The prize is not proved.")
