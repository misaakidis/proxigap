import random
def counts_mod(T, n, j, mod):
    N = [[0] * n for _ in range(j + 1)]; N[0][0] = 1
    for s in T:
        for jj in range(j, 0, -1):
            row = N[jj]; prev = N[jj - 1]
            for c in range(n):
                if prev[c]: row[(c + s) % n] = (row[(c + s) % n] + prev[c]) % mod
    return N[j]
def delta(V, eps, h, j, mod):
    n = 2 * h; T = [v + h * e for v, e in zip(V, eps)]; N = counts_mod(T, n, j, mod)
    return [(N[c] - N[c + h]) % mod for c in range(h)]
def solve_affine(A, b):
    red = []
    for i in range(len(A)):
        r, bb = A[i], b[i]
        for pr, pb, pc in red:
            if r >> pc & 1: r ^= pr; bb ^= pb
        if r == 0:
            if bb: return None
            continue
        pc = r.bit_length() - 1
        red = [((pr ^ r) if pr >> pc & 1 else pr, (pb ^ bb) if pr >> pc & 1 else pb, ppc) for pr, pb, ppc in red]
        red.append((r, bb, pc))
    return red
def locus(V, h, j):
    m = len(V); D0 = delta(V, [0] * m, h, j, 4)
    if any(d % 2 for d in D0): return None
    cols = []
    for v in range(m):
        e = [0] * m; e[v] = 1; Dv = delta(V, e, h, j, 4); cols.append([((D0[c] - Dv[c]) // 2) % 2 for c in range(h)])
    A = [sum(cols[v][c] << v for v in range(m)) for c in range(h)]; b = [(D0[c] // 2) % 2 for c in range(h)]
    return solve_affine(A, b)
def param(red, m):
    piv = {pc: (r, bb) for r, bb, pc in red}; free = [c for c in range(m) if c not in piv]
    def point(yfree):
        x = 0
        for f, bit in yfree.items():
            if bit: x |= 1 << f
        for pc, (r, bb) in piv.items():
            val = bb
            for c in free:
                if r >> c & 1 and x >> c & 1: val ^= 1
            if val: x |= 1 << pc
        return [x >> c & 1 for c in range(m)]
    return free, point
def family(h, fam):
    if fam == "rigid": W = {0, h // 2}; j = h // 2 - 1
    elif fam.startswith("two"): W = {0, int(fam[3:])}; j = h // 2 - 1
    elif fam.startswith("four"): c = int(fam[4:]); W = {0, c, 2 * c % h, (c + h // 2) % h}; j = h // 2 - 2
    return [v for v in range(h) if v not in W], j
def interpolate(V, h, j, red):
    m = len(V); free, point = param(red, m); d = len(free)
    def b2(yfree):
        D = delta(V, point(yfree), h, j, 8); assert all(x % 4 == 0 for x in D); return [(x // 4) % 2 for x in D]
    q0 = b2({}); qi = [[x ^ y for x, y in zip(b2({free[a]: 1}), q0)] for a in range(d)]; qik = {}
    for a in range(d):
        for b_ in range(a + 1, d):
            v = b2({free[a]: 1, free[b_]: 1}); qik[(a, b_)] = [v[c] ^ qi[a][c] ^ qi[b_][c] ^ q0[c] for c in range(h)]
    return free, point, b2, q0, qi, qik
def form_vectors(h, d, q0, qi, qik):
    pair_index = {}; idx = 1 + d
    for a in range(d):
        for b_ in range(a + 1, d): pair_index[(a, b_)] = idx; idx += 1
    vecs = []
    for c in range(h):
        v = 0
        if q0[c]: v |= 1
        for a in range(d):
            if qi[a][c]: v |= 1 << (1 + a)
        for (a, b_), val in qik.items():
            if val[c]: v |= 1 << pair_index[(a, b_)]
        vecs.append(v)
    return vecs
def certificate(vecs):   # lambda with sum lambda_c vec_c = 1 (constant), or None; also kernel dimension
    basis = {}
    for c, v in enumerate(vecs):
        combo = 1 << c
        while v:
            p = v.bit_length() - 1
            if p in basis: v ^= basis[p][0]; combo ^= basis[p][1]
            else: basis[p] = (v, combo); break
    t = 1; combo = 0
    while t:
        p = t.bit_length() - 1
        if p in basis: t ^= basis[p][0]; combo ^= basis[p][1]
        else: return None, len(vecs) - len(basis)
    return combo, len(vecs) - len(basis)
