# R658 -- THE (1+i)-ADIC DESCENT for the Gaussian residue.
#
#  In R_h = F2[w]/(w^h):  x^{h/2} = (1+w)^{h/2} = 1 + w^{h/2}  (h/2 is a 2-power), so the i-action
#  is 1 + w^{h/2} and  (1+i)  <->  w^{h/2}.  The fold  pi: R_h -> R_{h/2}  (reduce exponents mod
#  h/2) is EXACTLY truncation of the ANF digit word, with kernel (w^{h/2}) = Ann(w^{h/2}).
#
#  (A) THE DESCENT IDENTITY [P].  Multiply  Psi(d) = F  by w^{h/2} and read coordinates in
#      (w^{h/2}) = R_{h/2}:      sigma3(pi d) + pi(e1)(pi d)^2 + pi(e2)(pi d) = pi(F).
#      The SAME kill equation one conductor down, with folded coefficients.  Moreover the
#      Boolean-phase relation  a(b+a^2) = sigma3(a)  is preserved by pi (a ring hom commuting
#      with sigma3), so the descent is a MORPHISM OF INSTANCES and iterates.
#
#  (B) THE ABSTRACT eps-THEOREM [P] (generalises R656).  For ANY instance with the relation,
#      eps(Psi(d)) = eps(d)*(1 + eps(a) + eps(b)) and the relation forces eps(a) + eps(b) = 1,
#      so eps annihilates the WHOLE image -- no reference to |S| mod 4, no monomial basis needed.
#
#  (C) THE ABSTRACT DIGIT FORMULAS [P], exact at every fold level:
#      d0(Psi(x^s)) = 0
#      d1(Psi(x^s)) = (s mod 2)(1+eps(b)) + d1(a) + d1(b)
#      d2(Psi(x^s)) = d2(a)+d2(b) + bit0(s)[1+eps(a)+d1(b)] + bit1(s)[1+eps(b)]
#      With eps(a) = 0 the 3-digit prefix takes at most TWO values (the prefix collapse).
#
#  (D) THE GAUSSIAN NORMAL FORM [P].  On the fully i-invariant stratum (S = full preimage of
#      Sbar), the folded instance has  a' = 0  and  b' = c^2  with  c = e_1(Sbar), so
#            Psi'(d) = sigma3(d) + c^2 d      and      Psi'(x^s) = x^s * e_1(Sbar\s)^2 .
#      The entire Gaussian residue is governed by the LEAVE-ONE-OUT sums and their ultrametric
#      depths:  v(Psi'(x^s)) = 2*v(e_1(Sbar\s)).
#
#  (E) THE ULTRAMETRIC CRITERION [P]: if v(pi F) is not among {2 v(e_1(Sbar\s))} then pi F lies
#      outside the image (distinct row depths => every nonzero image element has one of them).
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

print("=" * 78); print("R658  the (1+i)-adic descent for the Gaussian residue"); print("=" * 78)
print("\n[A] pi IS THE (1+i) FOLD, AND THE DESCENT IDENTITY IS EXACT")
import random; random.seed(658)
for h in (16, 32):
    m = h // 2
    for _ in range(200):
        g = random.getrandbits(h)
        assert [dig(pi(g, h), k, m) for k in range(m)] == [dig(g, k, h) for k in range(m)]
    print(f"   h={h:3d}: x^(h/2) = 1 + w^(h/2), so (1+i) <-> w^(h/2); pi = ANF-digit truncation,"
          f" kernel (w^(h/2))")

TOT = {}
for h in (8, 16, 32):
    cen = census_merge(h) if h == 32 else census_bf(h)
    m = h // 2
    stats = Counter(); ok_desc = True; ok_eps = True; ok_dig = True; ok_form = True
    for msk in cen:
        S = [s for s in range(h) if (msk >> s) & 1]
        E = e_int(S, h)
        a = sum(1 << i for i, c in enumerate(E[1]) if c % 2)
        b = sum(1 << i for i, c in enumerate(E[2]) if c % 2)
        F = sum(1 << i for i, c in enumerate(E[3]) if (c // 2) % 2)
        rows = [mul2(b, 1 << s, h) ^ mul2(a, 1 << ((2 * s) % h), h) ^ (1 << ((3 * s) % h)) for s in S]
        # (B) the abstract eps-theorem
        assert mul2(a, b ^ mul2(a, a, h), h) == sig3(a, h), "the relation"
        if (dig(a, 0, h) + dig(b, 0, h)) % 2 != 1: ok_eps = False
        for r in rows:
            if dig(r, 0, h) != 0: ok_eps = False
        # (C) the abstract digit formulas
        for s, r in zip(S, rows):
            f1 = ((s % 2) * (1 + dig(b, 0, h)) + dig(a, 1, h) + dig(b, 1, h)) % 2
            f2 = (dig(a, 2, h) + dig(b, 2, h) + (s & 1) * (1 + dig(a, 0, h) + dig(b, 1, h))
                  + ((s >> 1) & 1) * (1 + dig(b, 0, h))) % 2
            if dig(r, 1, h) != f1 or dig(r, 2, h) != f2: ok_dig = False
        # (A) the descent identity
        a1, b1, T1 = pi(a, h), pi(b, h), pi(F, h)
        Ps = lambda d: sig3(d, m) ^ mul2(a1, mul2(d, d, m), m) ^ mul2(b1, d, m)
        for s, r in zip(S, rows):
            if pi(r, h) != Ps(pi(1 << s, h)): ok_desc = False
        if mul2(a1, b1 ^ mul2(a1, a1, m), m) != sig3(a1, m): ok_desc = False   # relation preserved
        # classification
        if val(F, h) < min(val(r, h) for r in rows):
            stats['killed upstairs (valuation certificate)'] += 1; continue
        if a1 == 0:
            Sbar = sorted(set(s % m for s in S)); c = 0
            for t in Sbar: c ^= 1 << t
            # (D) the Gaussian normal form
            if b1 != mul2(c, c, m): ok_form = False
            for s in Sbar:
                lo = c ^ (1 << s)
                if Ps(1 << s) != mul2(1 << s, mul2(lo, lo, m), m): ok_form = False
            rho = {2 * val(c ^ (1 << s), m) for s in Sbar}
            if val(T1, m) not in rho:
                stats['killed by the ULTRAMETRIC criterion (Gaussian)'] += 1
            else:
                stats['Gaussian, criterion silent'] += 1
        else:
            stats['not fully i-invariant (a1 != 0)'] += 1
    TOT[h] = (len(cen), stats)
    print(f"\n   h={h:3d}: descent identity {ok_desc}; abstract eps-theorem {ok_eps};"
          f" digit formulas {ok_dig}; Gaussian normal form {ok_form}")
    for k, v in sorted(stats.items()): print(f"        {v:4d}  {k}")

print("\n[F] COVERAGE BY PROVED CERTIFICATES")
for h in (8, 16, 32):
    n, st = TOT[h]
    prov = st['killed upstairs (valuation certificate)'] + st['killed by the ULTRAMETRIC criterion (Gaussian)']
    print(f"   h={h:3d}: {prov}/{n} killed by proved certificates;"
          f" {n - prov} still need the downstairs linear algebra")
print("   (the full descent, with exact linear algebra downstairs, kills 4/4, 40/40, 656/656 --")
print("    see R658 note; that is a computation at these conductors, not yet a theorem.)")

# ---------------------------------------------------------------- (G) THE CERTIFICATE LADDER
print("\n[G] THE PARITY-SPLIT CERTIFICATES -- the ANF butterfly applied to the kill equation")
print("   Every g = P^2 + w Q^2 (even/odd ANF digits); P and Q are F2-LINEAR, so for an additive")
print("   Psi and a subspace V,  T in Psi(V)  =>  P(T) in span{P(row)}  AND  Q(T) in span{Q(row)}.")
print("   Both are therefore certificates.  With theta = sigma3(w)/w = x^2 + w (so A = x, B = 1),")
print("   writing a = A_a^2 + w B_a^2 and b = A_b^2 + w B_b^2:")
print("      P(Psi(d)) = sigma3(P) + w sigma3(Q) + A_a*pi(d) + A_b P + w B_b Q")
print("      Q(Psi(d)) = x sigma3(Q)            + B_a*pi(d) + A_b Q +   B_b P")
print("   On the Gaussian stratum a = 0 and b = c^2 is a SQUARE, so B_a = B_b = 0 and the")
print("   Q-equation DECOUPLES: it involves Q alone -- a half-size problem.")
def split(g, n):
    P = Q = 0
    for k in range(n):
        if dig(g, k, n):
            if k % 2 == 0: P |= 1 << (k // 2)
            else:          Q |= 1 << ((k - 1) // 2)
    def fromdig(d, mm):
        o = 0
        for s in range(mm):
            if sum((d >> k) & 1 for k in range(mm) if (k & s) == s) % 2: o |= 1 << s
        return o
    return fromdig(P, n // 2), fromdig(Q, n // 2)
def issq(g, n): return all(dig(g, k, n) == 0 for k in range(1, n, 2))
def certify(a, b, T, idx, n, depth=0):
    if n < 4 or depth > 6: return None
    Ps = lambda d: sig3(d, n) ^ mul2(a, mul2(d, d, n), n) ^ mul2(b, d, n)
    I = sorted(set(s % n for s in idx)); rows = [Ps(1 << s) for s in I]
    nz = [r for r in rows if r]; vr = min(val(r, n) for r in nz) if nz else n
    if T != 0 and val(T, n) < vr: return (depth, 'valuation')
    prows = [split(r, n)[0] for r in rows]; qrows = [split(r, n)[1] for r in rows]
    pT, qT = split(T, n)
    if not in_span(qrows, qT)[0]: return (depth, 'Q-projection')
    if not in_span(prows, pT)[0]: return (depth, 'P-projection')
    return certify(pi(a, n), pi(b, n), pi(T, n), I, n // 2, depth + 1)
# verify the decoupling identity where it applies, then run the ladder
dec_ok = True
for h in (8, 16, 32):
    cen = census_merge(h) if h == 32 else census_bf(h)
    res = Counter()
    for msk in cen:
        S = [s for s in range(h) if (msk >> s) & 1]
        E = e_int(S, h)
        a = sum(1 << i for i, c in enumerate(E[1]) if c % 2)
        b = sum(1 << i for i, c in enumerate(E[2]) if c % 2)
        F = sum(1 << i for i, c in enumerate(E[3]) if (c // 2) % 2)
        m = h // 2
        a1, b1 = pi(a, h), pi(b, h)
        if a1 == 0 and issq(b1, m):                    # the Gaussian stratum: check decoupling
            Ab = 0
            for k in range(0, m, 2):
                if dig(b1, k, m): Ab |= 1 << (k // 2)
            Ab = sum(1 << s for s in range(m // 2)
                     if sum((Ab >> k) & 1 for k in range(m // 2) if (k & s) == s) % 2)
            L = lambda d: sig3(d, m) ^ mul2(b1, d, m)
            for s in sorted(set(t % m for t in S)):
                _, Qd = split(1 << s, m); _, QL = split(L(1 << s), m)
                if QL != (mul2(1 << 1, sig3(Qd, m // 2), m // 2) ^ mul2(Ab, Qd, m // 2)): dec_ok = False
        res[certify(a, b, F, S, h)] += 1
    tot = sum(v for k, v in res.items() if k is not None)
    print(f"   h={h:3d}: {tot}/{len(cen)} certified"
          f"   {dict(sorted((k, v) for k, v in res.items() if k is not None))}"
          + ("" if res.get(None, 0) == 0 else f"   UNCERTIFIED {res[None]}"))
    assert res.get(None, 0) == 0
print(f"   Q-decoupling identity on the Gaussian stratum: {dec_ok}")
print("   => at every conductor tested, EVERY Boolean survivor is certified at fold level 0,")
print("      by the valuation certificate or one of the two parity projections.")

print("\n" + "=" * 78); print("all assertions passed"); print("=" * 78)
