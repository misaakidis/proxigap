# R660 -- THE DIRECT ROUTE: the kernel of the Artin-Schreier operator, and what it buys.
#
#  On the Gaussian stratum the Q-half of the kill decouples into ONE additive operator on R_N:
#        L(q) = x*sigma3(q) + gamma*q .
#  L(q) = 0  <=>  sigma3(q)/q = gamma/x, i.e. q is a level set of the LOGARITHMIC sigma3-derivative
#  L0(q) := sigma3(q)/q -- which is MULTIPLICATIVE, since sigma3 is a ring homomorphism.  Hence any
#  two kernel elements differ by a factor fixed by sigma3, and the relevant invariant is
#        Fix(sigma3) = {u : sigma3(u) = u} = span of the <3>-ORBIT SUMS on Z/N,
#  of dimension = #orbits = 2*log2(N) - 1  [verified N = 4..128] -- LOGARITHMICALLY small.
#
#  THE VALUATION DICHOTOMY [P + verified] -- this is what the kernel buys:
#     v(x sigma3 q) = v(q)  and  v(gamma q) = v(gamma) + v(q), so
#     * v(gamma) >= 1 : no cancellation, v(L q) = v(q) exactly => L is INJECTIVE => im L = R_N
#                       => NO certificate of any kind exists at that node.
#     * gamma a unit  : the leading terms cancel, v(L q) >= v(q) + 1; in particular
#                       L(w^{N-1}) = (x + gamma) w^{N-1} = eps(x+gamma) w^{N-1} = 0,
#                       so the SOCLE lies in the kernel, and dually eps(L q) = 0:
#                       **eps annihilates the image** -- the origin view, one level down.
#
#  F IS NOT ARBITRARY [P + verified].  With a = e1, b = e2, c = sigma3(e1) as INTEGER elements,
#  3e3 = 3ab - a^3 + c; the Boolean phase says ab + a^3 + c = 2H (H := the CARRY of the relation),
#  and then 3e3 = 2(H + ab - a^3), so
#        F = H + e1*(e2 + e1^2) = H + sigma3(e1).
#  Measured: sigma3(e1), H and F are ALL outside Psi(V_S) (44/44 at h = 8,16); since
#  [F] = [H] + [sigma3 e1] in the quotient and all three classes are nonzero, the image has
#  CODIMENSION >= 2 -- a one-functional certificate can never suffice.
#
#  WHAT IT DOES NOT BUY.  The ladder assembled from these certificates (descend by the P/Q parity
#  split, certify by the origin/depth view at each node) leaves 22 of 656 uncertified at h = 32.
#  The direct route therefore does NOT close safety(3); it sharpens where the obstruction is.
#
from collections import defaultdict, Counter

def rot(a, k, n): k %= n; return ((a << k) | (a >> (n - k))) & ((1 << n) - 1) if k else a
def mul2(a, b, n):
    o = 0
    for i in range(n):
        if (b >> i) & 1: o ^= rot(a, i, n)
    return o
def sig3(a, n):
    o = 0
    for i in range(n):
        if (a >> i) & 1: o ^= 1 << ((3 * i) % n)
    return o
def dig(g, k, n): return sum(1 for s in range(n) if (g >> s) & 1 and (s & k) == k) % 2
def val(g, n): return next((k for k in range(n) if dig(g, k, n)), n)
def pi(g, n):
    m = n // 2; o = 0
    for s in range(n):
        if (g >> s) & 1: o ^= 1 << (s % m)
    return o
def zmul(a, b, h):
    o = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k < h: o[k] += ai * bj
                    else:     o[k - h] -= ai * bj
    return o
def e_int(S, h):
    E = [[0] * h for _ in range(4)]; E[0][0] = 1
    for s in S:
        u = [0] * h; u[s] = 1
        for i in range(3, 0, -1):
            t = zmul(E[i - 1], u, h); E[i] = [p + q for p, q in zip(E[i], t)]
    return E
def in_span(vs, t):
    B = {}
    for v in vs:
        cur = v
        for p in sorted(B, reverse=True):
            if (cur >> p) & 1: cur ^= B[p]
        if cur: B[cur.bit_length() - 1] = cur
    x = t
    for p in sorted(B, reverse=True):
        if (x >> p) & 1: x ^= B[p]
    return x == 0, len(B)
def census_bf(n):
    out = []; a = [0] * (1 << n); b = [0] * (1 << n); c = [0] * (1 << n)
    for mask in range(1, 1 << n):
        lb = mask & -mask; s = lb.bit_length() - 1; r = mask ^ lb
        a[mask] = a[r] ^ (1 << s); b[mask] = b[r] ^ rot(a[r], s, n); c[mask] = c[r] ^ rot(b[r], s, n)
        if c[mask] == 0 and bin(mask).count('1') >= 3: out.append(mask)
    return out
def census_merge(n):
    m = n // 2; MK = (1 << m) - 1
    def wmul(p, q):
        o = 0
        while q:
            lb = q & -q; k = lb.bit_length() - 1; o ^= (p << k) & MK; q ^= lb
        return o
    Mono = [sum(1 << k for k in range(m) if (k & s) == k) for s in range(m)]
    X = Mono[1]; N = 1 << m
    A1 = [0] * N; A2 = [0] * N; A3 = [0] * N
    for mask in range(1, N):
        lb = mask & -mask; s = lb.bit_length() - 1; r = mask ^ lb; ms = Mono[s]
        A1[mask] = A1[r] ^ ms; A2[mask] = A2[r] ^ wmul(A1[r], ms); A3[mask] = A3[r] ^ wmul(A2[r], ms)
    v_ = lambda g: (g & -g).bit_length() - 1 if g else m
    def uinv(u):
        inv = 1
        for k in range(1, m):
            if sum(((u >> i) & 1) & ((inv >> (k - i)) & 1) for i in range(1, k + 1)) % 2: inv |= 1 << k
        return inv
    buck = defaultdict(list)
    for B in range(N): buck[A2[B]].append(B)
    out = []
    for A in range(N):
        a_ = wmul(X, A1[A]); c_ = A3[A]; ta = v_(a_)
        if a_ == 0: cos = list(buck.keys()) if c_ == 0 else []
        else:
            tc = v_(c_)
            if c_ != 0 and tc < ta: continue
            g0 = 0 if c_ == 0 else (wmul(c_ >> tc, uinv(a_ >> ta)) << (tc - ta)) & MK
            cos = [g0 ^ (k << (m - ta)) for k in range(1 << ta)] if ta else [g0]
        for g in cos:
            for B in buck.get(g, ()):
                if wmul(A2[A], A1[B]) == wmul(X, A3[B]) and bin(A).count('1') + bin(B).count('1') >= 3:
                    mm = 0
                    for i in range(m):
                        if (A >> i) & 1: mm |= 1 << (2 * i)
                        if (B >> i) & 1: mm |= 1 << (2 * i + 1)
                    out.append(mm)
    return out


from collections import deque
def orbits3(N):
    seen = set(); out = []
    for s in range(N):
        if s in seen: continue
        o = []; t = s
        while t not in seen:
            seen.add(t); o.append(t); t = (3 * t) % N
        out.append(o)
    return out
def PQ(g, n):
    P = Q = 0
    for k in range(n):
        if dig(g, k, n):
            if k % 2 == 0: P |= 1 << (k // 2)
            else:          Q |= 1 << ((k - 1) // 2)
    def fd(d, mm):
        o = 0
        for s in range(mm):
            if sum((d >> k) & 1 for k in range(mm) if (k & s) == s) % 2: o |= 1 << s
        return o
    return fd(P, n // 2), fd(Q, n // 2)
def sig3z(a, h):
    o = [0] * h
    for i, ai in enumerate(a):
        if ai:
            k = (3 * i) % (2 * h)
            if k < h: o[k] += ai
            else:     o[k - h] -= ai
    return o

print("=" * 78); print("R660  the kernel of the Artin-Schreier operator, and what it buys"); print("=" * 78)

print("\n[1] Fix(sigma3) = span of the <3>-orbit sums;  dim = 2 log2(N) - 1")
for N in (4, 8, 16, 32, 64, 128):
    ob = orbits3(N)
    assert len(ob) == 2 * (N.bit_length() - 1) - 1, (N, len(ob))
    print(f"   N={N:4d}: #orbits = dim Fix(sigma3) = {len(ob):3d} = 2*{N.bit_length()-1} - 1")

print("\n[2] THE VALUATION DICHOTOMY for L(q) = x sigma3(q) + gamma q")
import random; random.seed(660)
for N in (8, 16, 32):
    soc = sum(1 << j for j in range(N))
    assert val(soc, N) == N - 1
    for _ in range(300):
        g = random.getrandbits(N)
        if g == 0: continue
        L = lambda q: mul2(1 << 1, sig3(q, N), N) ^ mul2(g, q, N)
        if dig(g, 0, N) == 1:
            assert L(soc) == 0, "socle in ker when gamma is a unit"
            for _ in range(6):
                q = random.getrandbits(N)
                assert dig(L(q), 0, N) == 0, "eps annihilates im L"
                if q: assert L(q) == 0 or val(L(q), N) >= val(q, N) + 1
        else:
            for _ in range(6):
                q = random.getrandbits(N)
                if q: assert val(L(q), N) == val(q, N), "L injective when v(gamma) >= 1"
    print(f"   N={N:3d}: v(gamma)>=1 => L INJECTIVE (im L = R_N, no certificate possible);"
          f"  gamma unit => socle in ker and eps(im L) = 0")

print("\n[3] F = H + sigma3(e1):  F is the CARRY of the Boolean-phase identity, plus sigma3(e1)")
for h in (8, 16):
    cen = census_bf(h); tab = Counter(); rk = Counter()
    for msk in cen:
        S = [s for s in range(h) if (msk >> s) & 1]
        E = e_int(S, h)
        a = sum(1 << i for i, c in enumerate(E[1]) if c % 2)
        b = sum(1 << i for i, c in enumerate(E[2]) if c % 2)
        F = sum(1 << i for i, c in enumerate(E[3]) if (c // 2) % 2)
        A3 = zmul(zmul(E[1], E[1], h), E[1], h)
        Gz = [p + q + r for p, q, r in zip(zmul(E[1], E[2], h), A3, sig3z(E[1], h))]
        assert all(v % 2 == 0 for v in Gz), "the Boolean phase makes it even"
        H = sum(1 << i for i, v in enumerate(Gz) if (v // 2) % 2)
        assert F == (H ^ sig3(a, h)), "F = H + sigma3(e1)"
        Ps = lambda d: sig3(d, h) ^ mul2(a, mul2(d, d, h), h) ^ mul2(b, d, h)
        rows = [Ps(1 << s) for s in S]
        assert Ps(a) == 0, "e1 is in the kernel"
        s1, r = in_span(rows, sig3(a, h)); s2, _ = in_span(rows, H); s3, _ = in_span(rows, F)
        tab[(s1, s2, s3)] += 1
        rk[(len(S), r, len(S) - r)] += 1
    assert set(tab) == {(False, False, False)}
    print(f"   h={h:3d}: identity exact; sigma3(e1), H, F ALL outside the image ({sum(tab.values())}/{sum(tab.values())})")
    print(f"          => [F] = [H] + [sigma3 e1] with all three classes nonzero: CODIM >= 2")
    print(f"          (|S|, rank, dim ker on V_S): {dict(sorted(rk.items()))}  -- kernel always odd, >= 3")

print("\n[4] WHAT THE LADDER FROM THESE CERTIFICATES REACHES -- and does not")
def ladder(rows, T, n, maxd=8):
    st = deque([(rows, T, n, "")])
    while st:
        rs, t, N, word = st.popleft()
        nz = [r for r in rs if r]
        vr = min(val(r, N) for r in nz) if nz else N
        if t != 0 and val(t, N) < vr: return word if word else "(root)"
        if N <= 2 or len(word) >= maxd: continue
        pr = [PQ(r, N)[0] for r in rs]; qr = [PQ(r, N)[1] for r in rs]
        pt, qt = PQ(t, N)
        st.append((qr, qt, N // 2, word + "Q")); st.append((pr, pt, N // 2, word + "P"))
    return None
for h in (8, 16, 32):
    cen = census_merge(h) if h == 32 else census_bf(h)
    res = Counter()
    for msk in cen:
        S = [s for s in range(h) if (msk >> s) & 1]
        E = e_int(S, h)
        a = sum(1 << i for i, c in enumerate(E[1]) if c % 2)
        b = sum(1 << i for i, c in enumerate(E[2]) if c % 2)
        F = sum(1 << i for i, c in enumerate(E[3]) if (c // 2) % 2)
        rows = [sig3(1 << s, h) ^ mul2(a, 1 << ((2 * s) % h), h) ^ mul2(b, 1 << s, h) for s in S]
        res[ladder(rows, F, h) is not None] += 1
    print(f"   h={h:3d}: certified {res[True]}/{len(cen)};  UNCERTIFIED {res[False]}")
print("   => the direct route sharpens the obstruction but does NOT close safety(3).")
print("\n" + "=" * 78); print("all assertions passed"); print("=" * 78)
