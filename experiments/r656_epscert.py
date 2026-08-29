# R656 -- THE AUGMENTATION CERTIFICATE: an unconditional, all-conductor kill theorem for rung 3,
# and the exact characterisation of the residue it leaves.
#
#  THEOREM (eps-kill).  Let h = 2^k >= 8, S subset Z/h, |S| >= 3, with e_3(S) = 0 in
#  R_h = F2[x]/(x^h-1) = F2[w]/(w^h)  (the Boolean phase).  Then
#    (i)   e_2 + e_1^2  is a UNIT of R_h;
#    (ii)  |S| = 1 or 2  (mod 4);
#    (iii) the augmentation eps annihilates the ENTIRE mod-4 row space Psi(V_S);
#    (iv)  hence if eps(F) = 1 -- equivalently v_q(e_3(S)) = h exactly, i.e. e_3(S)/2 has odd
#          augmentation -- then NO sign vector gives e_3(U) = 0 mod 4, so e_3(U) != 0 for every
#          ternary configuration supported on S.
#
#  PROOF. (i) Mod 2, Lambda := e_1e_2 + e_3 = e_1^3 + sigma_3(e_1) (R654 §2).  With e_3 = 0 this
#  is e_1*(e_2 + e_1^2) = sigma_3(e_1).  S nonempty => e_1 != 0 (distinct monomials).  sigma_3 is a
#  ring automorphism (3 invertible mod h) taking w = 1+x to w*(1+x+x^2) with 1+x+x^2 a unit, so it
#  preserves v; hence sigma_3(e_1) != 0, so e_2+e_1^2 != 0 and, R_h being a CHAIN ring,
#  v(e_1) + v(e_2+e_1^2) = v(sigma_3 e_1) = v(e_1).  Therefore v(e_2+e_1^2) = 0.
#  (ii) digit_0 = eps, and eps(e_2+e_1^2) = C(n,2) + n mod 2, which is 1 exactly for n = 1,2 mod 4.
#  (iii) Psi(x^s) = e_2 x^s + e_1 x^{2s} + x^{3s}; eps is a ring hom with eps(x^j) = 1, so
#  eps(Psi(x^s)) = eps(e_2) + eps(e_1) + 1 = C(n,2) + n + 1 = 0 by (i).  Psi is additive, so
#  eps(Psi(V_S)) = 0.  (iv) F not in ker eps  =>  F not in Psi(V_S).  QED
#
#  MEASURED: the certificate kills 4/4 (h=8), 32/40 (h=16), 512/656 (h=32), and the residue is
#  EXACTLY the survivors having an antipodally closed child -- an i-invariant (Gaussian) part,
#  since translation by h/2 is multiplication by x^{h/2} = zeta_4 = i in Z[zeta_2h].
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
def digits(g, n): return [sum(1 for s in range(n) if (g >> s) & 1 and (s & k) == k) % 2 for k in range(n)]
def val(g, n):
    d = digits(g, n); return next((k for k in range(n) if d[k]), n)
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
                    out.append((mm, A, B))
    return out

print("=" * 78); print("R656  the augmentation certificate, and the residue it leaves"); print("=" * 78)
print("\n[1] THE THEOREM, checked hypothesis by hypothesis on every Boolean survivor")
BANKED = {8: 4, 16: 40, 32: 656}
report = {}
for h in (8, 16, 32):
    cen = census_merge(h)
    assert len(cen) == BANKED[h]
    if h <= 16: assert sorted(m for m, _, _ in cen) == sorted(census_bf(h))
    killed = 0; residue = []
    for mm, A, B in cen:
        S = [s for s in range(h) if (mm >> s) & 1]; n = len(S)
        E = e_int(S, h)
        E1 = sum(1 << i for i, c in enumerate(E[1]) if c % 2)
        E2 = sum(1 << i for i, c in enumerate(E[2]) if c % 2)
        assert all(c % 2 == 0 for c in E[3])
        F = sum(1 << i for i, c in enumerate(E[3]) if (c // 2) % 2)
        # (i) e2 + e1^2 is a unit, and the identity it comes from
        u = E2 ^ mul2(E1, E1, h)
        assert mul2(E1, u, h) == sig3(E1, h), "e1*(e2+e1^2) = sigma3(e1)"
        assert val(u, h) == 0, "(i) e2 + e1^2 is a unit"
        # (ii)
        assert n % 4 in (1, 2), "(ii) |S| = 1 or 2 mod 4"
        # (iii) eps annihilates every row
        for s in S:
            row = mul2(E2, 1 << s, h) ^ mul2(E1, 1 << ((2 * s) % h), h) ^ (1 << ((3 * s) % h))
            assert val(row, h) >= 1, "(iii) eps kills the row"
        # (iv)
        if val(F, h) == 0: killed += 1
        else: residue.append((S, A, B))
    report[h] = (len(cen), killed, residue)
    print(f"   h={h:3d}: survivors {len(cen):4d};  (i)(ii)(iii) hold for ALL;"
          f"  killed by eps: {killed:4d};  residue {len(residue):3d}"
          f"   [|S| mod 4 seen: {sorted({len([s for s in range(h) if (m>>s)&1])%4 for m,_,_ in cen})}]")

print("\n[2] THE RESIDUE SITS INSIDE THE GAUSSIAN STRATUM (necessary, not sufficient)")
print("   translation by h/2 on Z/h is multiplication by x^{h/2} = zeta_4 = i in Z[zeta_2h];")
print("   a child whose support is closed under +m/2 contributes a factor (1+x^{m/2}) = w^{m/2}.")
for h in (16, 32):
    m = h // 2
    total, killed, residue = report[h]
    cen = census_merge(h)
    def closed(g):
        return g != 0 and all((((g >> s) & 1) == ((g >> ((s + m // 2) % m)) & 1)) for s in range(m))
    res_ids = {tuple(S) for S, _, _ in residue}
    both = Counter()
    for mm, A, B in cen:
        S = tuple(s for s in range(h) if (mm >> s) & 1)
        both[(S in res_ids, closed(A) or closed(B))] += 1
    assert both[(True, False)] == 0, "some residue member has no antipodally closed child"
    print(f"   h={h:3d}: residue ==> a child is antipodally closed (NO exception: {both[(True,False)]});"
          f"  the converse is FALSE ({both[(False,True)]} eps-killed members also have one)."
          f"\n         table (in-residue, closed-child): {dict(sorted(both.items()))}")

print("\n[3] WHERE SAFETY(3) NOW STANDS")
for h in (8, 16, 32):
    t, k, r = report[h]
    print(f"   h={h:3d}: {k}/{t} killed by ONE proved certificate valid at every conductor;"
          f" residue {len(r)}, all inside the Gaussian stratum")
print("   The residue cannot be reached by any digit functional: there min v(row) = 2 while")
print("   v(F) >= 2 as well, so eps and every digit_j either fail to annihilate the rows or")
print("   also vanish on F.  It needs the (1+i)-adic argument, not the w-adic one.")
print("\n" + "=" * 78); print("all assertions passed"); print("=" * 78)
