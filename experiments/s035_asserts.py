#!/usr/bin/env python3
"""S035: the owed assert stack.

SAFETY backlog 8.12-8.15 + the S023/S025/S026/S027/S031/S032/S033 owed asserts.
Zero-failure reporting; every block names the identity it falsifies on failure.

Conventions: a "member" is an all-even set S in Z/h (censuses h=8,16,32); its
canonical signed word is T = S viewed in Z/2h with all-positive lifts (b = 0).
M_u = triple-sum counts of T mod 2h; c_s = counts of S mod h; F_s = digit1(M_s)
XOR digit1(M_{s+h}) (the kill class); gamma_s = (c_s/2) mod 2; Q = middle band.
"""

import itertools, random
from collections import defaultdict

rng = random.Random(35)

# ---------- helpers ----------

def rot(v, a, n):
    a %= n
    if a == 0:
        return v
    return ((v << a) | (v >> (n - a))) & ((1 << n) - 1)

def f2mul(u, v, n):
    out = 0
    a = 0
    while u >> a:
        if (u >> a) & 1:
            out ^= rot(v, a, n)
        a += 1
    return out

def iconv(u, v, n):
    out = [0] * n
    for a, ua in enumerate(u):
        if ua:
            for b, vb in enumerate(v):
                if vb:
                    out[(a + b) % n] += ua * vb
    return out

def tcounts(S, n):
    c = [0] * n
    for a, b, d in itertools.combinations(S, 3):
        c[(a + b + d) % n] += 1
    return c

def dcounts(S, n):
    c = [0] * n
    for a in S:
        for b in S:
            if a != b:
                c[(2 * a + b) % n] += 1
    return c

def paircounts(S, n):
    c = [0] * n
    for a, b in itertools.combinations(S, 2):
        c[(a + b) % n] += 1
    return c

def vec2mask(vec):
    return sum(1 << s for s, x in enumerate(vec) if x % 2)

def d1mask(vec):
    return sum(1 << s for s, x in enumerate(vec) if (x >> 1) & 1)

def foldv(v, h):
    out = 0
    for s in range(h // 2):
        if ((v >> s) ^ (v >> (s + h // 2))) & 1:
            out |= 1 << s
    return out

def slot_system(pos, h):
    """Columns, middle-band Q, gamma, counts c, carry vectors K[0..kap] at level h."""
    kap = h.bit_length() - 1
    N = len(pos)
    cols = [0] * N
    Q = 0
    c = [0] * h
    K = [0] * (kap + 1)
    for i, j, k in itertools.combinations(range(N), 3):
        sig = pos[i] + pos[j] + pos[k]
        s = sig % h
        c[s] += 1
        if (sig // h) & 1:
            Q ^= 1 << s
        bit = 1 << s
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
        carry = 0
        for d in range(kap + 1):
            if carry & 1:
                K[d] ^= 1 << s
            tot = ((pos[i] >> d) & 1) + ((pos[j] >> d) & 1) + ((pos[k] >> d) & 1) + carry
            carry = tot >> 1
    gamma = sum(1 << s for s in range(h) if (c[s] // 2) & 1)
    return cols, Q, gamma, c, K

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
        if all(v % 2 == 0 for v in tcounts(S, h)):
            out.append(tuple(S))
    return out

def member_pack(S, h):
    """M (counts at 2h), F, and slot system at h, for the canonical b=0 word."""
    M = tcounts(S, 2 * h)
    F = 0
    for s in range(h):
        if (((M[s] >> 1) ^ (M[s + h] >> 1)) & 1):
            F |= 1 << s
    cols, Q, gamma, c, K = slot_system(list(S), h)
    return M, F, cols, Q, gamma, c, K

def rnd_subset(n, lo, hi):
    m = rng.randrange(lo, hi + 1)
    return sorted(rng.sample(range(n), m))

def rnd_twinfree(n):
    """Random twin-free subset of Z/n: pick pairs, one lift each."""
    H = n // 2
    ps = rng.sample(range(H), rng.randrange(3, H))
    return sorted((p + H * rng.getrandbits(1)) % n for p in ps)

mem8, mem16, mem32 = censusN(8), censusN(16), load32()
CENSUS = [(8, mem8), (16, mem16), (32, mem32)]
FAILS = defaultdict(int)

def chk(name, ok):
    if not ok:
        FAILS[name] += 1

# =====================================================================
print("== BLOCK 1 (S025): meet-norm commutator, digit rules, R700 expansion, F = fold(D) ==")

# 1a. [beta,eps](g) = g AND x^h g; zero on sections.
for _ in range(500):
    N = rng.choice([8, 16, 32])
    h = N // 2
    g = rng.getrandbits(N)
    prod = [((g >> s) & 1) + ((g >> ((s - h) % N)) & 1) for s in range(N)]
    chk("1a commutator", d1mask(prod) == g & rot(g, h, N))
for _ in range(200):
    N = rng.choice([8, 16, 32])
    h = N // 2
    sec = 0
    for p in range(h):
        if rng.getrandbits(1):
            sec |= 1 << ((p + h * rng.getrandbits(1)) % N)
    prod = [((sec >> s) & 1) + ((sec >> ((s - h) % N)) & 1) for s in range(N)]
    chk("1a section-vanishing", d1mask(prod) == 0 and (sec & rot(sec, h, N)) == 0)

# 1b. Digit calculus: sum rule, 3-term sum rule, product rule with mu.
for _ in range(300):
    N = 16
    a = [rng.randrange(8) for _ in range(N)]
    b = [rng.randrange(8) for _ in range(N)]
    c3 = [rng.randrange(8) for _ in range(N)]
    a0, a1 = vec2mask(a), d1mask(a)
    b0, b1 = vec2mask(b), d1mask(b)
    c0, c1 = vec2mask(c3), d1mask(c3)
    s2 = [x + y for x, y in zip(a, b)]
    chk("1b sum rule", d1mask(s2) == a1 ^ b1 ^ (a0 & b0))
    s3 = [x + y + z for x, y, z in zip(a, b, c3)]
    chk("1b 3-term sum rule",
        d1mask(s3) == a1 ^ b1 ^ c1 ^ (a0 & b0) ^ (a0 & c0) ^ (b0 & c0))
    p = iconv(a, b, N)
    mu = d1mask(iconv([(a0 >> s) & 1 for s in range(N)],
                      [(b0 >> s) & 1 for s in range(N)], N))
    chk("1b product rule",
        d1mask(p) == f2mul(a0, b1, N) ^ f2mul(a1, b0, N) ^ mu)

# 1c. R700 expansion: e3 = E1^3 + E1*E2 + 3*sigma3(E1)  (mod 4), universal.
def r700_rhs(T, N):
    E1 = [0] * N
    for t in T:
        E1[t % N] += 1
    E2 = paircounts(T, N)
    S3 = [0] * N
    for t in T:
        S3[(3 * t) % N] += 1
    cube = iconv(iconv(E1, E1, N), E1, N)
    rhs = iconv(E1, E2, N)
    return [cube[s] + rhs[s] + 3 * S3[s] for s in range(N)]

for h, mems in CENSUS:
    for S in mems:
        M = tcounts(S, 2 * h)
        rhs = r700_rhs(S, 2 * h)
        chk("1c R700 mod4", all((M[s] - rhs[s]) % 4 == 0 for s in range(2 * h)))
for _ in range(200):
    N = rng.choice([16, 32])
    T = rnd_subset(N, 3, N - 1)
    M = tcounts(T, N)
    rhs = r700_rhs(T, N)
    chk("1c R700 mod4 random", all((M[s] - rhs[s]) % 4 == 0 for s in range(N)))

# 1d. F = fold(digit1(RHS)); term-by-term expansion; F = gamma + Q; K[kap] = Q;
#     F = fold(D) for every section, section-independent.
for h, mems in CENSUS:
    kap = h.bit_length() - 1
    for S in mems:
        M, F, cols, Q, gamma, c, K = member_pack(S, h)
        rhs = r700_rhs(S, 2 * h)
        chk("1d F=fold(digit1 R700)", F == foldv(d1mask(rhs), 2 * h))
        # term-by-term via the 3-term sum rule
        N = 2 * h
        E1 = [0] * N
        for t in S:
            E1[t] += 1
        E2 = paircounts(S, N)
        S3 = [0] * N
        for t in S:
            S3[(3 * t) % N] += 1
        t1 = iconv(iconv(E1, E1, N), E1, N)
        t2 = iconv(E1, E2, N)
        t3 = [3 * x for x in S3]
        d1sum = (d1mask(t1) ^ d1mask(t2) ^ d1mask(t3)
                 ^ (vec2mask(t1) & vec2mask(t2))
                 ^ (vec2mask(t1) & vec2mask(t3))
                 ^ (vec2mask(t2) & vec2mask(t3)))
        chk("1d term-by-term", F == foldv(d1sum, N))
        chk("1d F=gamma+Q", F == gamma ^ Q)
        chk("1d K[kap]=Q", K[kap] == Q)
        for _ in range(3):
            Y = [0] * N
            for s in range(h):
                if M[s] & 1:
                    Y[s + h * rng.getrandbits(1) if False else (s if rng.getrandbits(1) else s + h)] = 1
            eY = [Y[u] + Y[(u - h) % N] for u in range(N)]
            chk("1d section parity", all((M[u] - eY[u]) % 2 == 0 for u in range(N)))
            D = [(M[u] - eY[u]) // 2 for u in range(N)]
            chk("1d F=fold(D)", F == foldv(vec2mask(D), N))

# =====================================================================
print("== BLOCK 2 (S026): the meet-sum formula (tree-independent) ==")

def tree_meet(bits):
    if len(bits) == 1:
        return bits[0] & 1, 0
    cut = rng.randrange(1, len(bits))
    pl, ml = tree_meet(bits[:cut])
    pr, mr = tree_meet(bits[cut:])
    return pl ^ pr, ml ^ mr ^ (pl & pr)

for _ in range(500):
    bits = [rng.getrandbits(1) for _ in range(rng.randrange(1, 40))]
    tot = sum(bits)
    p, m = tree_meet(bits)
    chk("2 meet-sum", p == tot % 2 and m == (tot >> 1) % 2)
# applied per class: F_s from meet-summation over a random tree of the class's bits
for h, mems in [(16, mem16)]:
    for S in mems:
        M, F, *_ = member_pack(S, h)
        for s in range(h):
            bits_s = [1] * M[s]
            bits_sh = [1] * M[s + h]
            m1 = tree_meet(bits_s)[1] if bits_s else 0
            m2 = tree_meet(bits_sh)[1] if bits_sh else 0
            chk("2 per-class", ((F >> s) & 1) == m1 ^ m2)

# =====================================================================
print("== BLOCK 3 (S031): the complement equation, all censuses + random sets ==")

def complement_eq_fail(S, n):
    R = sorted(set(range(n)) - set(S))
    r = len(R)
    cS = tcounts(S, n)
    dR = dcounts(R, n)
    tR = tcounts(R, n)
    inv3 = pow(3, -1, n)
    Rset = set(R)
    bad = []
    for s in range(n):
        Ps = sum(1 for u in R if (u - s) % 2 == 0)
        rhs = (1 + r + Ps + ((inv3 * s) % n in Rset)
               + r * (r - 1) // 2 + dR[s] + tR[s])
        if (cS[s] - rhs) % 2 != 0:
            bad.append(s)
    return bad

for h, mems in CENSUS:
    for S in mems:
        chk("3 complement eq (members)", complement_eq_fail(S, h) == [])
for n in (8, 16, 32):
    for _ in range(300):
        S = rnd_subset(n, 0, n)
        chk("3 complement eq (random)", complement_eq_fail(S, n) == [])

# =====================================================================
print("== BLOCK 4 (S033): the mirror decomposition — exact coefficients ==")

for n in (16, 32):
    H = n // 2
    for _ in range(300):
        S = rnd_twinfree(n)
        Sset = set(S)
        if len(S) < 3:
            continue
        Mir = [(a + H) % n for a in S]
        E0 = [e for e in range(H) if e % H not in {a % H for a in S}]
        P = sorted([e for e in E0] + [e + H for e in E0])
        R = sorted(set(range(n)) - Sset)
        # 4a. decomposition
        chk("4a decomposition", sorted(Mir + P) == R and not (set(Mir) & set(P)))
        # 4b. mirror shifts
        tS, tM = tcounts(S, n), tcounts(Mir, n)
        dS, dM = dcounts(S, n), dcounts(Mir, n)
        chk("4b t-mirror", all(tM[s] == tS[(s - H) % n] for s in range(n)))
        chk("4b D-mirror", all(dM[s] == dS[(s - H) % n] for s in range(n)))
        # 4c. D(S) = f^3 + sigma3(f) mod 2
        f = sum(1 << a for a in S)
        cube = f2mul(f2mul(f, f, n), f, n)
        sig3 = 0
        for a in S:
            sig3 ^= 1 << ((3 * a) % n)
        chk("4c D=f3+sigma3", vec2mask(dS) == cube ^ sig3)
        # 4d. pullback closed forms (exact where claimed)
        tP, dP = tcounts(P, n), dcounts(P, n)
        dE0 = dcounts(E0, H)
        # distinct-cell triples lift in fours (4 even + 4 odd top-bit patterns),
        # so the defect is 0 mod 4, not 0 exactly
        chk("4d t(P)=D_H(E0) mod2",
            all((tP[s] - dE0[s % H]) % 2 == 0 for s in range(n)))
        chk("4d t(P)=D_H(E0) mod4 refinement",
            all((tP[s] - dE0[s % H]) % 4 == 0 for s in range(n)))
        E0set = set(E0)
        for s in range(n):
            claim = (sum(1 for x in E0 if (3 * x) % n == s)
                     + sum(1 for x in E0 if (3 * x + H) % n == s))
            chk("4d D(P) closed form", (dP[s] - claim) % 2 == 0)
        # 4e. cross terms
        for s in range(n):
            # t: 2 mirror + 1 pullback  == #{({a,b} in M, x in E0): a+b+x = s mod H} exactly
            x21 = sum(1 for (a, b) in itertools.combinations(Mir, 2) for y in P
                      if (a + b + y) % n == s)
            cl21 = sum(1 for (a, b) in itertools.combinations(Mir, 2) for x in E0
                       if (a + b + x - s) % H == 0)
            chk("4e t-cross-21 exact", x21 == cl21)
            # t: 1 mirror + 2 pullback == #{(a in M, x in E0): a+2x+H = s} mod 2
            x12 = sum(1 for a in Mir for (y, z) in itertools.combinations(P, 2)
                      if (a + y + z) % n == s)
            cl12 = sum(1 for a in Mir for x in E0 if (a + 2 * x + H) % n == s)
            chk("4e t-cross-12 mod2", (x12 - cl12) % 2 == 0)
            # D: u in M, v in P == #{(u in M, x in E0): 2u+x = s mod H} mod 2
            xMP = sum(1 for u in Mir for v in P if (2 * u + v) % n == s)
            clMP = sum(1 for u in Mir for x in E0 if (2 * u + x - s) % H == 0)
            chk("4e D-cross-MP mod2", (xMP - clMP) % 2 == 0)
            # D: u in P, v in M == 0 mod 2
            xPM = sum(1 for u in P for v in Mir if (2 * u + v) % n == s)
            chk("4e D-cross-PM kill", xPM % 2 == 0)
        # 4f. assembled mirror form of the complement equation (exact Phi):
        # c_s(S) + c_{s-H}(S) + D_{s-H}(S) == 1 + r + P_s + [3^-1 s in R] + C(r,2)
        #   + D_s(P) + t_s(P) + crosses   (mod 2)
        r = len(R)
        inv3 = pow(3, -1, n)
        Rset = set(R)
        ok = True
        for s in range(n):
            Ps = sum(1 for u in R if (u - s) % 2 == 0)
            dPcl = (sum(1 for x in E0 if (3 * x) % n == s)
                    + sum(1 for x in E0 if (3 * x + H) % n == s))
            tPcl = dE0[s % H]
            cl21 = sum(1 for (a, b) in itertools.combinations(Mir, 2) for x in E0
                       if (a + b + x - s) % H == 0)
            cl12 = sum(1 for a in Mir for x in E0 if (a + 2 * x + H) % n == s)
            clMP = sum(1 for u in Mir for x in E0 if (2 * u + x - s) % H == 0)
            rhs = (1 + r + Ps + ((inv3 * s) % n in Rset) + r * (r - 1) // 2
                   + dS[(s - H) % n] + dPcl + clMP
                   + tS[(s - H) % n] + tPcl + cl21 + cl12)
            if (tS[s] - rhs) % 2 != 0:
                ok = False
        chk("4f assembled mirror form", ok)

# =====================================================================
print("== BLOCK 5 (S027): the twin-column identity ==")

for h, mems in CENSUS:
    H = h // 2
    for S in mems:
        cols, Q, gamma, c, K = slot_system(list(S), h)
        g = sum(1 << a for a in S)
        dg = vec2mask(paircounts(S, h))
        idx = {a: i for i, a in enumerate(S)}
        for a in S:
            if (a + H) % h in idx and a < (a + H) % h:
                lhs = cols[idx[a]] ^ cols[idx[(a + H) % h]]
                rhsv = rot(dg, a, h) ^ (1 << ((3 * a) % h))
                rhs = rhsv ^ rot(rhsv, H, h)
                chk("5 twin-column identity", lhs == rhs)

# =====================================================================
print("== BLOCK 6 (S032): the section choice-function lemma ==")

for n in (8, 16, 32):
    H = n // 2
    cH = tcounts(range(H), H)
    dH = dcounts(range(H), H)
    chk("6 totals odd", all(v % 2 == 1 for v in cH) and all(v % 2 == 1 for v in dH)
        and all(v == (H - 1) * (H - 2) // 6 for v in cH)
        and all(v == H - 1 for v in dH))
    for _ in range(100):
        T0 = sorted(w + H * rng.getrandbits(1) for w in range(H))
        tT, dT = tcounts(T0, n), dcounts(T0, n)
        for s in range(H):
            chk("6 t-projection exact", tT[s] + tT[s + H] == cH[s % H])
            chk("6 D-projection exact", dT[s] + dT[s + H] == dH[s % H])
            chk("6 one-odd-per-pair",
                (tT[s] % 2) + (tT[s + H] % 2) == 1
                and (dT[s] % 2) + (dT[s + H] % 2) == 1)

# =====================================================================
print("== BLOCK 7 (S023): the chain identities at doubled conductor ==")

def E2m(f, N):
    S = [s for s in range(N) if (f >> s) & 1]
    return vec2mask(paircounts(S, N))

def E3m(f, N):
    S = [s for s in range(N) if (f >> s) & 1]
    return vec2mask(tcounts(S, N))

for N in (16, 32):
    n2 = N // 2
    for _ in range(300):
        fset = rnd_twinfree(N)
        if len(fset) < 3:
            continue
        f = sum(1 << a for a in fset)
        iof = rot(f, n2, N)
        chk("7 twin-free sanity", f & iof == 0)
        Pm = f | iof
        df, dP = E2m(f, N), E2m(Pm, N)
        # 7a. E2(P) = E2(f) + E2(iota f) + f*iota f ; E2(iota f) = E2(f)
        chk("7a d(iota f)=df", E2m(iof, N) == df)
        chk("7a dP rule", dP == df ^ df ^ f2mul(f, iof, N) ^ 0 if False else
            dP == (df ^ E2m(iof, N) ^ f2mul(f, iof, N)))
        # 7b. eps(f^3) = P^3 + P*(f*iota f)
        f3 = f2mul(f2mul(f, f, N), f, N)
        P3 = f2mul(f2mul(Pm, Pm, N), Pm, N)
        chk("7b P3=0", P3 == 0)
        chk("7b eps(f3)", (f3 ^ rot(f3, n2, N)) == P3 ^ f2mul(Pm, f2mul(f, iof, N), N))
        # 7c. E3(P) = (1+x^n)E3(f) + eps(f * df)   [unconditional form]
        e3P = E3m(Pm, N)
        cross = f2mul(f, df, N)
        chk("7c E3(P) unconditional",
            e3P == (E3m(f, N) ^ rot(E3m(f, N), n2, N)) ^ (cross ^ rot(cross, n2, N)))
        chk("7c iota-invariance", e3P == rot(e3P, n2, N))
        # 7e. pi(f * iota f) = fZ^2
        fZ = foldv(f, N)
        chk("7e deck norm avatar", foldv(f2mul(f, iof, N), N) == f2mul(fZ, fZ, n2))
    # 7d. avatar of E3(pullback E) = sigma3(1_E) + 1_E^3 over F2[x]/(x^n-1), any E
    for _ in range(200):
        E = rnd_subset(n2, 0, n2)
        if len(E) < 1:
            continue
        Pm = sum(1 << e for e in E) | sum(1 << (e + n2) for e in E)
        e3P = E3m(Pm, N)
        chk("7d avatar iota-inv", e3P == rot(e3P, n2, N))
        av = e3P & ((1 << n2) - 1)
        g = sum(1 << e for e in E)
        sig3 = 0
        for e in E:
            sig3 ^= 1 << ((3 * e) % n2)
        chk("7d avatar closed form", av == sig3 ^ f2mul(f2mul(g, g, n2), g, n2))

# =====================================================================
print("== BLOCK 8 (S008/S011): the gauge package ==")

def rho3(v, h):
    return rot(v, 3, h)

for h, mems in CENSUS:
    tests = [list(S) for S in mems] + [rnd_subset(h, 3, h - 1) for _ in range(100)]
    for S in tests:
        S = sorted(S)
        cols, Q, gamma, c, K = slot_system(S, h)
        S1 = sorted((a + 1) % h for a in S)
        cols1, Q1, gamma1, c1, K1 = slot_system(S1, h)
        idx = {a: i for i, a in enumerate(S)}
        idx1 = {a: i for i, a in enumerate(S1)}
        # A and gamma covariance (exact, all states)
        okA = all(cols1[idx1[(a + 1) % h]] == rho3(cols[idx[a]], h) for a in S)
        chk("8a A covariance", okA)
        chk("8a gamma covariance", gamma1 == rho3(gamma, h))
        chk("8a c covariance", all(c1[(s + 3) % h] == c[s] for s in range(h)))
        # turn anomaly with unconditional boundary: Q(S+1) = rho3(Q + col_{h-1} + beta),
        # beta_s = c_s mod 2 on s in {h-3,h-2,h-1}
        colw = cols[idx[h - 1]] if (h - 1) in idx else 0
        beta = sum((c[s] & 1) << s for s in (h - 3, h - 2, h - 1))
        chk("8a turn anomaly", Q1 == rho3(Q ^ colw ^ beta, h))
        member = all(v % 2 == 0 for v in c)
        if member:
            chk("8a member anomaly", Q1 == rho3(Q ^ colw, h))
        # A*1 = c mod 2 (so 1 in ker A exactly on members)
        acc = 0
        for v in cols:
            acc ^= v
        chk("8b A.1=c", acc == vec2mask(c))
        # digit lemma with boundary: A b^(d) = K[d] + s_d * c  (d < kap); K[kap] = Q
        kap = h.bit_length() - 1
        for d in range(kap):
            Ab = 0
            for i, a in enumerate(S):
                if (a >> d) & 1:
                    Ab ^= cols[i]
            bound = sum((c[s] & 1) << s for s in range(h) if (s >> d) & 1)
            chk("8c digit lemma", Ab == K[d] ^ bound)
            if member:
                chk("8c digit lemma member", Ab == K[d])
        chk("8c one-more-carry K[kap]=Q", K[kap] == Q)

# lift gauge: Q_odd -> Q_odd + A.b exactly, arbitrary lifts, all configurations
for _ in range(300):
    h = rng.choice([8, 16, 32])
    S = rnd_subset(h, 3, min(h - 1, 12))
    b = [rng.getrandbits(1) for _ in S]
    pos0 = list(S)
    pos1 = [a + h * bi for a, bi in zip(S, b)]
    cols, Q0, *_ = slot_system(pos0, h)
    _, Q1, _, _, _ = slot_system(pos1, h)
    Ab = 0
    for i, bi in enumerate(b):
        if bi:
            Ab ^= cols[i]
    chk("8d lift gauge Q+=A.b", Q1 == Q0 ^ Ab)

# =====================================================================
print("== BLOCK 9 (S007): Tate-form equivalences + rank/kernel census ==")

rank_table = defaultdict(set)
ker_window = defaultdict(int)
for h, mems in CENSUS:
    H = h // 2
    for S in mems:
        cols, Q, gamma, c, K = slot_system(list(S), h)
        basis = span_basis(cols)
        rank = len(basis)
        twins = sum(1 for a in S if (a + H) % h in set(S)) // 2
        rank_table[(h, len(S))].add(rank)
        # Tate form: v in im(A)+im(1+iota)  <=>  fold(v) in im(fold A)
        halfmask = (1 << H) - 1
        aug = list(cols) + [((1 << s) | (1 << (s + H))) for s in range(H)]
        baug = span_basis(aug)
        fbasis = span_basis([foldv(v, h) for v in cols])
        for v in (Q, gamma, gamma ^ Q):
            chk("9a Tate equivalence", in_span(baug, v) == in_span(fbasis, foldv(v, h)))
        # kernel census: 1 and b^(0) in ker A on members; window
        acc = 0
        for v in cols:
            acc ^= v
        chk("9b 1 in ker A", acc == 0)
        b0 = 0
        for i, a in enumerate(S):
            if a & 1:
                b0 ^= cols[i]
        chk("9b b0 in ker A", b0 == 0)
        ker_window[(h, len(S) - rank)] += 1
print("   rank(A) by (h, m):", {k: sorted(v) for k, v in sorted(rank_table.items())})
print("   dim ker A window by (h, dim):", dict(sorted(ker_window.items())))
r32 = set()
for v in rank_table:
    if v[0] == 32:
        r32 |= rank_table[v]
print("   h=32 rank set:", sorted(r32),
      " (S002 measured {3,7,8,9,11,14,15,16,17,21,23})")

# =====================================================================
print("== BLOCK 10 (S009): the collapse ladder L_j ==")

ladder = defaultdict(lambda: defaultdict(int))
for h, mems in CENSUS:
    kap = h.bit_length() - 1
    for S in mems:
        chk("10 mass sieve m=2 mod 4", len(S) % 4 == 2)
        cols, Q, gamma, c, K = slot_system(list(S), h)
        cur = list(cols)
        lvl = h
        j = 0
        while lvl > 2:
            cur = [foldv(v, lvl) for v in cur]
            lvl //= 2
            j += 1
            dim = len(span_basis(cur))
            ladder[(h, lvl)][dim] += 1
            if lvl == 4:
                chk("10 conductor-4 collapse dim<=1", dim <= 1)
                for bv in span_basis(cur):
                    chk("10 conductor-4 2-periodic", ((bv >> 0) & 3) == ((bv >> 2) & 3))
            if lvl == 2:
                chk("10 bottom collapse L=0", dim == 0)
print("   dim L_j histogram {(h, conductor): {dim: count}}:")
for k in sorted(ladder):
    print("    ", k, dict(sorted(ladder[k].items())))

# spine members: fold^j(Q) measurement (no closed form asserted)
spineQ = defaultdict(set)
for h, mems in CENSUS:
    for S in mems:
        mv = defaultdict(int)
        for a in S:
            mv[a % (h // 2)] += 1
        if all(v == 2 for v in mv.values() if v):
            cols, Q, *_ = slot_system(list(S), h)
            v, lvl = Q, h
            while lvl > 2:
                v = foldv(v, lvl); lvl //= 2
                spineQ[(h, lvl)].add(v)
print("   spine fold^j(Q) values {(h, conductor): values}:",
      {k: sorted(v) for k, v in sorted(spineQ.items())})

# =====================================================================
print()
if FAILS:
    print("FAILURES:")
    for k, v in sorted(FAILS.items()):
        print(f"  {k}: {v}")
else:
    print("ALL ASSERTS PASS — zero failures.")
