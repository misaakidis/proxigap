"""B-family search at N = 32: pair-free U0 of size u in mu_32 and U1 subset of mu_16 (size u/2 - 1) with
s_(2i+1)(U0) = s_1(U0) e_i(U1) for i = 1..u/2-1 (two 31-bit primes); then build E = pairs realising U1 (+ mu_4-cosets to fill) + U0 and test
the true minor at odd n."""
import sys, itertools, collections, numpy as np
from sympy import nextprime
N, t = 32, 14
def prime_list(k=2):
    q, out = 2**31, []
    while len(out) < k:
        q = nextprime(q)
        if (q - 1) % N == 0: out.append(q)
    return out
def prim_root(p):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // N, p)
        if pow(r, N // 2, p) != 1: return r
PR = [(p, prim_root(p)) for p in prime_list()]
def recs(EXP, p, r, deg):
    pw = np.array([pow(r, m, p) for m in range(N)], dtype=np.int64); X = pw[EXP]
    E = np.zeros((EXP.shape[0], deg + 1), dtype=np.int64); E[:, 0] = 1
    for k in range(EXP.shape[1]):
        x = X[:, k]
        for j in range(min(k + 1, deg), 0, -1):
            E[:, j] = (E[:, j] + x * E[:, j - 1]) % p
    return E
u = int(sys.argv[1]); k1 = u // 2 - 1
# all pair-free U0 of size u: choose u classes of 16, sheets
U0 = []
for C in itertools.combinations(range(16), u):
    for s in itertools.product((0, 1), repeat=u):
        U0.append([c + 16 * b for c, b in zip(C, s)])
U0 = np.array(U0, dtype=np.int64)
# U1: subsets of mu_16, represented by exponents of zeta_32 (even exponents 2c), size k1, no antipodes at level 1 (2c and 2c+16)
U1s = [list(S) for S in itertools.combinations(range(0, 32, 2), k1) if all(((m + 16) % 32) not in S for m in S)]
hits = collections.Counter(); found = []
for p, r in PR[:1]:
    s = recs(U0, p, r, u)  # s_0..s_u of U0
    for S in U1s:
        e = recs(np.array([S], dtype=np.int64), p, r, k1)[0]  # e_0..e_k1 of U1 (kappa = zeta^m)
        ok = np.ones(U0.shape[0], dtype=bool)
        for i in range(1, k1 + 1):
            ok &= (s[:, 2 * i + 1] - s[:, 1] * e[i]) % p == 0
        idx = np.nonzero(ok)[0]
        for j in idx: found.append((tuple(S), tuple(U0[j].tolist())))
# confirm with the second prime
p2, r2 = PR[1]
conf = []
for S, U in found:
    s = recs(np.array([U], dtype=np.int64), p2, r2, u)[0]; e = recs(np.array([S], dtype=np.int64), p2, r2, k1)[0]
    if all((s[2 * i + 1] - s[1] * e[i]) % p2 == 0 for i in range(1, k1 + 1)): conf.append((S, U))
print(f"u = {u}: {U0.shape[0]} pair-free U0, {len(U1s)} level-1 sets U1 of size {k1}: solutions {len(conf)}")
for S, U in conf[:8]: print("   U1 exps", S, " U0", U)
# build witnesses: realise U1 by pairs {c, c+16} with 2c = kappa exponent, fill with mu_4-cosets to size 14, test true minor at odd n
tests = 0; zero = 0
for S, U in conf[:400]:
    used = set(m % 16 for m in U)
    pairs = []
    okb = True
    for kap in S:
        c = (kap // 2) % 16
        cand = [c, (c + 8) % 16]  # c and c + 8 square to the same kappa (2c = 2(c+8) mod 32)
        cc = next((x for x in cand if x not in used), None)
        if cc is None: okb = False; break
        pairs.append(cc); used.add(cc)
    if not okb: continue
    need = (t - u - 2 * len(pairs)) // 4  # mu_4-cosets: classes {c, c+8} at level 0 -> 2 pair classes
    cos = [c for c in range(8) if c not in used and (c + 8) not in used and all((x % 8) != c for x in pairs)]
    if len(cos) < need: continue
    E = sorted(list(U) + [c for c in pairs] + [c + 16 for c in pairs] + [m for c in cos[:need] for m in (c, c + 8, c + 16, c + 24)])
    if len(E) != t: continue
    EXP = np.array([E], dtype=np.int64)
    zs = []
    for p, r in PR:
        e = recs(EXP, p, r, t)[0]
        zs.append(all((e[2*n] * e[2*n - 3] - e[2*n - 4] * e[2*n + 1]) % p == 0 for n in (3, 5)))
    tests += 1; zero += all(zs)
print(f"constructed witnesses tested: {tests}, exact zeros at n = 3 and 5: {zero}")
