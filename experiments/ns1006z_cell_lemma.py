"""The cell lemma behind a 2WT-type bound.  Conditions of a certificate (T, gamma): V = L_T(X) (1 + gamma Z) F[X]_{<a}  in  F[X]_{<N} (x) F^2.
LEMMA.  If every T in F0 contains a block A, and T' is disjoint from A, then  rank(F0 + T') >= rank(F0) + min(a, |A|):
        the span of F0 vanishes on A, while evaluation on A is injective on c -> c L_T' restricted to deg c < min(a,|A|).
Checked on random instances mod p (n = 16)."""
import random, itertools
p = 1179649; n = 16
g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1); w = pow(g, (p - 1) // n, p); X = [pow(w, i, p) for i in range(n)]
def locator(T):
    L = [1]
    for i in T:
        x = X[i]; L = [((L[k - 1] if k > 0 else 0) - x * (L[k] if k < len(L) else 0)) % p for k in range(len(L) + 1)]
    return L                                   # coefficients, low degree first
def rows(T, gam, a, N):
    L = locator(T); out = []
    for s in range(a):
        v = [0] * N
        for k, c in enumerate(L): v[k + s] = c
        out.append(v + [(gam * c) % p for c in v])
    return out
def rank(M):
    M = [r[:] for r in M]; rk = 0
    for c in range(len(M[0]) if M else 0):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], p - 2, p)
        M[rk] = [(v * inv) % p for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
if __name__ == "__main__":
    random.seed(5); ok = 0
    for trial in range(200):
        a = random.choice((2, 3, 4)); N = 9; t = N - a; sizeA = random.randint(1, 4)
        A = random.sample(range(n), sizeA); rest = [x for x in range(n) if x not in A]
        F0 = [tuple(A) + tuple(random.sample(rest, t - sizeA)) for _ in range(random.randint(1, 3))]
        Tp = tuple(random.sample(rest, t))
        M0 = [r for T in F0 for r in rows(T, random.randrange(1, p), a, N)]
        r0 = rank(M0); r1 = rank(M0 + rows(Tp, random.randrange(1, p), a, N))
        assert r1 >= r0 + min(a, sizeA), (a, sizeA, r0, r1); ok += 1
    print(f"PASS cell lemma: rank(F0 + T') >= rank(F0) + min(a,|A|) in {ok} random instances")
