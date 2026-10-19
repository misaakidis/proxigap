"""Ideal mass of pair-poor configurations at the conductor-32 model.

One-class line (x^alpha, x^beta) on mu_32, RS dimension 16, rung a: holes T with |T| = 16 - a.
Syndromes of x^alpha over S are (up to sign) e_{alpha + m - c}(T), so the 2x2 minors are
  m_{jj'} = e_{A+j} e_{B+j'} - e_{A+j'} e_{B+j},  A = alpha - c, B = beta - c,  j,j' < a.
For a >= 3 there are >= 2 independent minors.  The ideal I_T = (m_{jj'}) of Z[zeta_32] has norm
dividing gcd of the norms N(m_{jj'}).  A prime of norm >= r divides I_T iff T is an accidental
witness at that prime.  We sample pair-poor T (>= a antipodal singles) and record the gcd.
Exact arithmetic in Z[x]/(x^16+1); norms by product over the 16 embeddings at 800-bit precision.
"""
import random, math, sys
N = 32; PHI = 16
rng = random.Random(1)

def mul(p, q):           # in Z[x]/(x^16+1), lists of length 16
    r = [0]*PHI
    for i, a in enumerate(p):
        if a == 0: continue
        for j, b in enumerate(q):
            if b == 0: continue
            k = i + j
            if k >= PHI: r[k-PHI] -= a*b
            else: r[k] += a*b
    return r
def add(p, q): return [a+b for a, b in zip(p, q)]
def sub(p, q): return [a-b for a, b in zip(p, q)]
def zeta_pow(k):         # zeta^k as element
    k %= N; r = [0]*PHI
    if k < PHI: r[k] = 1
    else: r[k-PHI] = -1
    return r
def esym(T):             # e_0..e_|T| of {zeta^t : t in T}
    E = [[0]*PHI for _ in range(len(T)+1)]; E[0][0] = 1
    for t in T:
        z = zeta_pow(t)
        for k in range(len(T), 0, -1):
            E[k] = add(E[k], mul(E[k-1], z))
    return E
def bareiss(M):          # exact integer determinant
    n = len(M); M = [row[:] for row in M]; sign = 1; prev = 1
    for k in range(n-1):
        if M[k][k] == 0:
            sw = next((i for i in range(k+1, n) if M[i][k] != 0), None)
            if sw is None: return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k+1, n):
            for j in range(k+1, n):
                M[i][j] = (M[i][j]*M[k][k] - M[i][k]*M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n-1][n-1]
def norm(p):             # N(p) = det of multiplication by p on Z[x]/(x^16+1)
    cols = []
    cur = p[:]
    for i in range(PHI):
        cols.append(cur)
        cur = mul(cur, zeta_pow(1))
    M = [[cols[j][i] for j in range(PHI)] for i in range(PHI)]
    return bareiss(M)

def small_part(g, bound=1<<24):
    f = 1; x = g
    for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]:
        while x % p == 0: x //= p; f *= p
    d = 2
    return f, x   # x = cofactor with no prime factor <= 97

def run(a, alpha, beta, samples):
    h = 16 - a; c = 15 + a
    A, B = alpha - c, beta - c
    stats = {"n":0, "gcd1":0, "gcd_small":0, "gcd_big":0, "exact":0}
    bigs = []
    while stats["n"] < samples:
        T = sorted(rng.sample(range(N), h))
        singles = sum(1 for t in T if (t+16) % N not in T)
        if singles < a: continue                 # pair-poor only
        E = esym(T)
        def e(k): return E[k] if 0 <= k <= h else [0]*PHI
        mins = []
        for j in range(a):
            for jp in range(j+1, a):
                m = sub(mul(e(A+j), e(B+jp)), mul(e(A+jp), e(B+j)))
                mins.append(m)
        if all(all(x == 0 for x in m) for m in mins):
            stats["exact"] += 1; stats["n"] += 1; continue
        norms = [abs(norm(m)) for m in mins if any(m)]
        g = 0
        for nn in norms: g = math.gcd(g, nn)
        stats["n"] += 1
        if g == 1: stats["gcd1"] += 1
        else:
            sm, cof = small_part(g)
            if cof == 1: stats["gcd_small"] += 1
            else:
                stats["gcd_big"] += 1
                if len(bigs) < 6: bigs.append((T, sm, cof.bit_length()))
    return stats, bigs

if __name__ == "__main__":
    samples = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    for a, alpha, beta in [(3, 20, 18), (4, 20, 18), (3, 21, 17), (5, 20, 18)]:
        st, bigs = run(a, alpha, beta, samples)
        print(f"rung a={a} line (x^{alpha},x^{beta}) holes={16-a}: {st}")
        for T, sm, bits in bigs: print("   big cofactor:", T, "small part", sm, "cofactor bits", bits)

def probe_single(a, alpha, beta, samples):
    """a = 2: one minor; report the 2-adic part and bit-length of its norm (principal ideal => mass = norm)."""
    h = 16 - a; c = 15 + a; A, B = alpha - c, beta - c
    out = []
    n = 0
    while n < samples:
        T = sorted(rng.sample(range(N), h))
        singles = sum(1 for t in T if (t+16) % N not in T)
        if singles < a: continue
        E = esym(T)
        def e(k): return E[k] if 0 <= k <= h else [0]*PHI
        m = sub(mul(e(A), e(B+1)), mul(e(A+1), e(B)))
        if not any(m): continue
        nm = abs(norm(m)); v2 = (nm & -nm).bit_length()-1
        out.append((v2, (nm >> v2).bit_length())); n += 1
    return out

if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "single":
    res = probe_single(2, 20, 18, 40)
    print("a=2 single minor: (v2 of norm, bits of odd part):", res[:12])
    print("odd part bits: min %d max %d" % (min(b for _, b in res), max(b for _, b in res)))
