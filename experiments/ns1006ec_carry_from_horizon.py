r"""Carrying the circuits from the horizon: an induction on the level of the tree.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 166.
Exact arithmetic in Z[zeta_16] (h = 8), pi = zeta - 1, valuation read in the Eisenstein basis of powers of w = zeta - 1.   (n, N) = (16, 8).
  CH1  THE DEPTH OF A SET ON A LINE.  With the line saturated at pi, M_T = [Phi_T u | Phi_T w] (Phi_T the a Hankel functionals of the locator of T, unimodular) has Smith form
       diag(pi^d1, pi^d2); T is a certificate iff d2 = infinity, and delta_l(T) = d2 is the precision to which T is a certificate.  The descent below finds exactly the
       sets of infinite depth (checked against the exhaustive list on every line)
  CH2  AT PRECISION pi^k THE n-GON IS THE 2^j-GON WITH MULTIPLICITIES (2^(j-1) < k <= 2^j): x = y mod pi^(2^(v_2(b-b'))).  So certificates are carried from the root of the tree
       level by level as MULTISETS on Z/2^j; a multiset survives iff the minors of its Hankel matrix vanish mod pi^(2^j + d1); every certificate survives at every level
  CH3  [measured] what the horizon sees.  generic lines die at level 0 (the first digit); PERIODIC lines have a small frontier, branch only down to the level log2(n/M) and below it
       every survivor splits EVENLY at every node (the fold): (e0,e4), a = 4: 1, 3, 6, 4, 4;  (e0,e2), a = 2: 1, 4, 16, 56, 56;
       lines in a SPARSE BOX are not pruned at all down to level 2 (1, 5, 35 of 1, 5, 35): every line of a box is 2-adically deep, its certificates are invisible from the horizon
"""
import itertools, random, collections, math
n = 16; h = 8; N = 8
def mul(a, b):
    out = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k >= h: out[k - h] -= x * y
                    else: out[k] += x * y
    return out
def add(a, b): return [x + y for x, y in zip(a, b)]
def sub(a, b): return [x - y for x, y in zip(a, b)]
def zeta(k):
    k %= n; v = [0] * h
    if k < h: v[k] = 1
    else: v[k - h] = -1
    return v
def val(a):
    """pi-adic valuation of a in Z[zeta_16], pi = zeta - 1: write in powers of w = zeta - 1 (Eisenstein basis)"""
    if not any(a): return math.inf
    c = [0] * h
    for j, x in enumerate(a):
        for i in range(j + 1): c[i] += x * math.comb(j, i)
    best = math.inf
    for i, x in enumerate(c):
        if x: best = min(best, h * ((x & -x).bit_length() - 1) + i)
    return best
ZERO = [0] * h; ONE = zeta(0)
def locator(T):
    L = [ONE]
    for k in T:
        x = zeta(k); new = [ZERO] * (len(L) + 1)
        for j, c in enumerate(L):
            new[j] = add(new[j], c); new[j + 1] = sub(new[j + 1], mul(x, c))
        L = new
    return L                                  # L(Y) = prod (1 - x Y), ascending
def vx(k): return [zeta(k * s) for s in range(N)]
def lin(coefs):                                # sum c_x v_x, c_x small integers
    s = [ZERO] * N
    for k, c in coefs.items():
        v = vx(k); s = [add(si, [c * y for y in vi]) for si, vi in zip(s, v)]
    return s
def minor_val(u, w, pts, a):
    """pts: list of positions with repetition (a multiset); returns (d1, min valuation of 2x2 minors)"""
    L = locator(pts); t = len(pts); fu = []; fw = []
    for i in range(a):
        su = ZERO; sw = ZERO
        for j in range(t + 1): su = add(su, mul(L[j], u[i + t - j])); sw = add(sw, mul(L[j], w[i + t - j]))
        fu.append(su); fw.append(sw)
    d1 = min(val(x) for x in fu + fw)
    m = min(val(sub(mul(fu[i], fw[j]), mul(fu[j], fw[i]))) for i in range(a) for j in range(i + 1, a))
    return d1, m
PIP = ONE
for j in range(3, n, 2): PIP = mul(PIP, sub(ONE, zeta(j)))                    # prod_{odd j != 1} (1 - zeta^j) = 2 / (1 - zeta)
assert mul(PIP, sub(ONE, zeta(1))) == [2] + [0] * (h - 1)
def divpi(vec):                                                               # divide every coordinate by pi = zeta - 1 (exact)
    out = []
    for x in vec:
        y = mul(x, PIP); assert all(c % 2 == 0 for c in y); out.append([-c // 2 for c in y])
    return out
res = lambda x: sum(x) & 1                                                    # residue mod pi: zeta -> 1
def saturate(u, w):
    steps = 0
    while True:
        ru = [res(x) for x in u]; rw = [res(x) for x in w]
        if not any(ru): u = divpi(u); steps += 1; continue
        if not any(rw): w = divpi(w); steps += 1; continue
        if ru == rw: w = divpi([sub(y, x) for x, y in zip(u, w)]); steps += 1; continue
        return u, w, steps
def descend_sets(u, w, t, a, m=4):
    level = [(t,)]; out = []
    for j in range(0, m + 1):
        cap = 1 << (m - j); surv = []
        for ms in level:
            if any(x > cap for x in ms): continue
            d1, mv = minor_val(u, w, [c for c, mult in enumerate(ms) for _ in range(mult)], a)
            need = (1 << j) + (d1 if d1 < (1 << j) else 0)
            if (mv == math.inf) if j == m else (mv >= need): surv.append(ms)
        out.append(surv)
        if j == m: break
        nxt = set()
        for ms in surv:
            for choice in itertools.product(*[[(x - y, y) for y in range(x + 1)] for x in ms]):
                child = [0] * (2 << j)
                for c, (lo, hi) in enumerate(choice): child[c] = lo; child[c + (1 << j)] = hi
                nxt.add(tuple(child))
        level = sorted(nxt)
    return out
e = lambda i: [ONE if s == i else ZERO for s in range(N)]
def exhaustive(u, w, t, a):
    return {T for T in itertools.combinations(range(n), t) if minor_val(u, w, list(T), a)[1] == math.inf and minor_val(u, w, list(T), a)[0] != math.inf}
def as_set(ms): return tuple(c for c, x in enumerate(ms) if x)
def main():
    rng = random.Random(1); out = {}
    u, w, _ = saturate([[rng.randrange(-1, 2) for _ in range(h)] for _ in range(N)], [[rng.randrange(-1, 2) for _ in range(h)] for _ in range(N)])
    lv = descend_sets(u, w, 4, 4); assert [len(x) for x in lv] == [0, 0, 0, 0, 0] and not exhaustive(u, w, 4, 4)
    print("PASS CH3  a generic line dies at level 0: its reduction mod pi already misses the common space of all the W_T")
    for name, (i, j, t, a, j0, want) in {"(e0,e4), a = 4, period 4": (0, 4, 4, 4, 2, [1, 3, 6, 4, 4]), "(e0,e2), a = 2, period 2": (0, 2, 6, 2, 3, [1, 4, 16, 56, 56])}.items():
        u, w, st = saturate(e(i), e(j)); lv = descend_sets(u, w, t, a); assert [len(x) for x in lv] == want
        assert {as_set(ms) for ms in lv[4]} == exhaustive(u, w, t, a)
        for lev in range(j0, 4):
            for ms in lv[lev + 1]:
                half = len(ms) // 2; assert all(ms[c] == ms[c + half] for c in range(half))
        print(f"PASS CH2/CH3  periodic line {name}: survivors per level {want} = the exhaustive certificates at the leaves; below level {j0} every survivor splits evenly at every node")
    rng = random.Random(7); profs = []
    for trial in range(3):
        S = rng.sample(range(n), 5); u, w, st = saturate(lin({k: rng.randrange(1, 6) for k in S}), lin({k: rng.randrange(-5, 6) or 1 for k in S}))
        lv = descend_sets(u, w, 4, 4); sizes = [len(x) for x in lv]; assert sizes[:3] == [1, 5, 35] and {as_set(ms) for ms in lv[4]} == exhaustive(u, w, 4, 4) and sizes[4] >= 5
        profs.append((sorted(S), st, sizes))
    print("PASS CH3  lines in a sparse box (S, saturation steps, survivors per level):", profs)
    print("         nothing is pruned down to level 2 (all 1, 5, 35 multisets survive): box lines are 2-adically deep, their certificates are invisible from the horizon")
if __name__ == "__main__":
    main()
