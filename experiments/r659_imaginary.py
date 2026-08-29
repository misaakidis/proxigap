# R659 -- THE IMAGINARY HYPERPLANE: the Gaussian stratum as the imaginary (hyper)plane of the
# boolean/duadic ring; why its sporadics CANCEL when seen from the origin; and how one rung below
# the horizon explains them.
#
#  LEVEL CONVENTION -- CORRECTED.  An earlier draft leaned on R447 / item 55 ("the horizon is the
#  Merkle root; the origin is the leaf side").  That is NOT safely banked: the corpus uses "horizon"
#  in incompatible senses -- item 57 folds ONTO the horizon (coarse end), R586 calls the horizon
#  "the all-leaves-occupied tree" (fine end), item 280 distinguishes the ROOT tree from the HORIZON
#  tree, and R447's line is a mid-round metaphor on the RUNG axis.  Stated without the word:
#        LEVEL 0 = the full domain mu_h (h cells, finest resolution), where the words are given;
#        each (1+i) fold MERGES antipodal cells, mu_h -> mu_{h/2}: one level COARSER.
#  The ladder runs fine -> coarse.  The ORIGIN VIEW is unaffected and unambiguous (CHAIN_PAPER 22,
#  "sums of roots of unity vanish about the origin"): seen from the origin = the SUM = eps.
#
#  THE COMPLEX STRUCTURE.  tau := multiplication by x^{h/2}.  Since h/2 is a 2-power,
#  x^{h/2} = 1 + w^{h/2}, so tau - 1 = w^{h/2} and (tau-1)^2 = w^h = 0: mod 2 the "complex"
#  structure is a DUAL NUMBER, not a field -- i is a nilpotent direction.  Hence
#        I := (w^{h/2}) = ker(tau-1) = im(tau-1) = ker(pi)
#  is a SELF-ANNIHILATING hyperplane of dimension h/2: THE IMAGINARY HYPERPLANE.
#
#  THE ORIGIN CANNOT SEE IT.  eps(I) = 0.  The census is rotation-closed (S -> S+1 sends F -> x^3 F),
#  and 3 is invertible mod h, so the origin-view of a whole rotation orbit is
#        sum_k x^{3k} F = (sum_j x^j) F = w^{h-1} F = eps(F) * w^{h-1}.
#  The Gaussian sporadics are exactly those with eps(F) = 0: THEY CONTRIBUTE ZERO -- they cancel
#  from the origin, which is precisely why R656's origin certificate misses them.
#
#  ONE FOLD COARSER EXPLAINS THEM.  I ~ R_{h/2} via g -> g/w^{h/2}, so the same origin view, applied
#  one rung below, sees what the horizon could not: eps(g/w^{h/2}) = digit_{h/2}(g).  Operationally
#  the real projection pi (= R658's (1+i) descent) resolves every one of them.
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


def hi(g, n):
    m = n // 2; d = [dig(g, k, n) for k in range(m, n)]
    o = 0
    for s in range(m):
        if sum(d[k] for k in range(m) if (k & s) == s) % 2: o |= 1 << s
    return o

print("=" * 78); print("R659  the imaginary hyperplane, the origin, and one rung below"); print("=" * 78)

print("\n[1] THE IMAGINARY HYPERPLANE  I = (w^(h/2))")
import random; random.seed(659)
for h in (16, 32):
    m = h // 2
    for _ in range(400):
        g = random.getrandbits(h)
        inI = val(g, h) >= m
        assert inI == (mul2(1 << m, g, h) == g), "I = fixed space of the i-action tau"
        assert inI == (pi(g, h) == 0), "I = ker(pi)"
        if inI: assert dig(g, 0, h) == 0, "eps kills I"
        assert mul2(1 << m, mul2(1 << m, g, h), h) == g, "tau^2 = 1"
    # (tau-1)^2 = 0 : the complex structure is a DUAL NUMBER mod 2
    for _ in range(200):
        g = random.getrandbits(h)
        t1 = mul2(1 << m, g, h) ^ g                       # (tau-1)g = w^{h/2} g
        assert (mul2(1 << m, t1, h) ^ t1) == 0, "(tau-1)^2 = 0"
        assert val(t1, h) >= m or t1 == 0, "im(tau-1) inside I"
    print(f"   h={h:3d}: (tau-1)^2 = 0 (dual number, not a field);"
          f" I = ker(tau-1) = im(tau-1) = ker(pi), dim {m}; eps(I) = 0")

print("\n[2] THE ORIGIN VIEW OF AN ORBIT  =  eps(F) * w^(h-1)")
BANK = {8: 4, 16: 40, 32: 656}
CEN = {}
for h in (8, 16, 32):
    cen = census_merge(h) if h == 32 else census_bf(h)
    assert len(cen) == BANK[h]
    CEN[h] = cen
    soc = sum(1 << j for j in range(h))
    assert val(soc, h) == h - 1
    tot = 0; cnt = Counter()
    for msk in cen:
        S = [s for s in range(h) if (msk >> s) & 1]
        E = e_int(S, h)
        F = sum(1 << i for i, c in enumerate(E[3]) if (c // 2) % 2)
        tot ^= F
        osum = 0
        for k in range(h): osum ^= mul2(1 << ((3 * k) % h), F, h)
        assert osum == (soc if dig(F, 0, h) else 0), "orbit origin-view"
        cnt['eps(F)=1 : contributes the socle' if dig(F, 0, h) else
            'eps(F)=0 : contributes ZERO (Gaussian sporadic)'] += 1
    assert tot == 0
    print(f"   h={h:3d}: {dict(sorted(cnt.items()))};  XOR of all F over the census = 0")
print("   => the Gaussian sporadics are INVISIBLE from the origin; the census as a whole cancels there.")

print("\n[3] THE THREE VIEWS, AND WHAT EACH CERTIFIES")
for h in (8, 16, 32):
    res = Counter()
    for msk in CEN[h]:
        S = [s for s in range(h) if (msk >> s) & 1]
        E = e_int(S, h)
        a = sum(1 << i for i, c in enumerate(E[1]) if c % 2)
        b = sum(1 << i for i, c in enumerate(E[2]) if c % 2)
        F = sum(1 << i for i, c in enumerate(E[3]) if (c // 2) % 2)
        Ps = lambda d: sig3(d, h) ^ mul2(a, mul2(d, d, h), h) ^ mul2(b, d, h)
        rows = [Ps(1 << s) for s in S]
        if dig(F, 0, h) == 1: res['(i)  ORIGIN at level 0          eps(F) = 1'] += 1; continue
        nz = [r for r in rows if r]; vr = min(val(r, h) for r in nz) if nz else h
        if F != 0 and val(F, h) < vr: res['(ii) depth at level 0           v(F) < nu'] += 1; continue
        if not in_span([pi(r, h) for r in rows], pi(F, h))[0]:
            res['(iii) ONE FOLD COARSER          real projection pi'] += 1; continue
        res['UNCERTIFIED'] += 1
    assert res['UNCERTIFIED'] == 0
    print(f"   h={h:3d}: {len(CEN[h]):4d} survivors")
    for k, v in sorted(res.items()): print(f"          {v:4d}  {k}")
print("   Every Boolean survivor is certified: 4/4, 40/40, 656/656.  View (i) is R656's theorem;")
print("   view (iii) is exactly the (1+i) descent -- the origin view one fold coarser.")
print("\n" + "=" * 78); print("all assertions passed"); print("=" * 78)
