from itertools import combinations
from math import comb

def run(p, n=16, k=8):
    # find a generator of mu_n
    g = None
    for a in range(2, p):
        if pow(a, n, p) == 1 and all(pow(a, d, p) != 1 for d in range(1, n)):
            g = a; break
    L = [pow(g, i, p) for i in range(n)]
    assert len(set(L)) == n
    w = {x: (pow(x, n-1, p) + pow(x, k, p)) % p for x in L}

    def interp(S):
        # solve for degree<k poly through (x, w[x]) for x in S (|S| = k+1): consistent?
        m = [[pow(x, j, p) for j in range(k)] + [w[x]] for x in S]
        rows = len(m); col = 0; piv = []
        r = 0
        for c in range(k):
            pr = next((i for i in range(r, rows) if m[i][c] % p), None)
            if pr is None: continue
            m[r], m[pr] = m[pr], m[r]
            inv = pow(m[r][c], p-2, p)
            m[r] = [v*inv % p for v in m[r]]
            for i in range(rows):
                if i != r and m[i][c] % p:
                    f = m[i][c]
                    m[i] = [(a - f*b) % p for a, b in zip(m[i], m[r])]
            piv.append(c); r += 1
        for i in range(r, rows):
            if m[i][k] % p: return None      # inconsistent
        coef = [0]*k
        for i, c in enumerate(piv): coef[c] = m[i][k]
        return tuple(coef)

    polys = set(); nsets = 0
    for S in combinations(L, k+1):
        c = interp(S)
        if c is not None:
            nsets += 1; polys.add(c)
    return nsets, len(polys)

for p in (1153, 97):
    ns, npoly = run(p)
    print(f"p={p}: agreement-9 subsets that interpolate = {ns}; distinct codewords = {npoly}")
print("C(16,9)/16 =", comb(16,9)//16, "   packing bound C(16,8)/C(9,8) =", comb(16,8)//comb(9,8))
