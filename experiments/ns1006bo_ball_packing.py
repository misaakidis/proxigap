r"""Sets as packings by 2-adic balls, and the support of the locator.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 85.
2-adically the polygon is a tree of balls: the ball of 'radius' M around x is the coset x mu_M, and antipodal points are the CLOSEST pair (v(x - (-x)) = v(2)).  Every T in mu_n is uniquely a
disjoint union of MAXIMAL balls (cosets of 2-power subgroups contained in T) - the dyadic decomposition, = the octave normal form of section 59 - and a ball has a binomial locator:
      L_T(Y) = prod over maximal balls B of (Y^{|B|} - c_B),     c_B = x^{|B|}.                     pair-free  <=>  every maximal ball is a point  <=>  T is a PACKING at the finest scale.
So L_T has at most 2^{b(T)} monomials, b = number of balls, and its support is contained in the subset sums of the ball sizes.
  B1  the product formula, exactly in Z[zeta][Y]
  B2  GENERALISED NON-LACUNARITY (test):  supp L_T  ==  { subset sums of the ball sizes }   - no cancellation between balls of different sizes.   (For pair-free T this is (K1).)"""
import sys, itertools, random
sys.path.insert(0, 'experiments')
def shift(v, e, h):
    """multiply the negacyclic vector v (length h) by zeta^e"""
    e %= 2 * h; out = [0] * h
    for i, x in enumerate(v):
        if x:
            k = i + e; s = 1
            while k >= h: k -= h; s = -s
            out[k] += s * x
    return out
def locator(T, h):
    """coefficients of prod (Y - zeta^e): list c[j] = coefficient of Y^(t-j), each a vector in Z^h"""
    c = [[1] + [0] * (h - 1)]
    for e in T:
        new = [c[0]] + [[0] * h for _ in c]
        for j in range(1, len(c) + 1):
            a = c[j] if j < len(c) else [0] * h; b = shift(c[j - 1], e, h)
            new[j] = [x - y for x, y in zip(a, b)]
        c = new
    return c
def balls(T, n):
    """maximal cosets of 2-power subgroups inside T: list of (size, representative exponent)"""
    T = set(T); out = []; size = 1; cur = {e: 1 for e in T}                 # current level: exponents mod n/size of balls of that size
    level = set(T); mod = n
    while True:
        half = mod // 2; nxt = set(); used = set()
        for x in level:
            if (x + half) % mod in level and mod > 1: nxt.add(x % half); used.add(x); used.add((x + half) % mod)
        for x in level - used: out.append((size, x))
        if not nxt: break
        level = nxt; mod = half; size *= 2
    return out
def subset_sums(sizes):
    S = {0}
    for m in sizes: S |= {s + m for s in S}
    return S
if __name__ == "__main__":
    rng = random.Random(12); tot = bad = 0; worst = None
    def check(T, n):
        global tot, bad, worst
        h = n // 2; c = locator(sorted(T), h); B = balls(T, n); assert sum(s for s, _ in B) == len(T)
        prod = [[1] + [0] * (h - 1)]
        for size, x in B:                                                   # multiply by (Y^size - zeta^(x*size... )) : c_B = (zeta^x')^size with x' a representative in Z/n
            rep = next(e for e in T if e % (n // size) == x % (n // size)); cB = (rep * size) % n
            new = [[0] * h for _ in range(len(prod) + size)]
            for j, v in enumerate(prod):
                new[j] = [a + b for a, b in zip(new[j], v)]
                new[j + size] = [a - b for a, b in zip(new[j + size], shift(v, cB, h))]
            prod = new
        assert prod == c, "B1"
        supp = {j for j, v in enumerate(c) if any(v)}; pred = subset_sums([s for s, _ in B]); tot += 1
        if supp != pred:
            bad += 1
            if worst is None: worst = (n, sorted(T), sorted(B), sorted(pred - supp))
    for mask in range(1, 1 << 15):
        T = [0] + [i + 1 for i in range(15) if mask >> i & 1]; check(T, 16)
    a16 = tot; print(f"B1 PASS, B2: n=16: all {a16} subsets containing the vertex 1: support != subset sums in {bad} cases" + (f"; first: {worst}" if worst else ""))
    for n, reps in ((32, 3000), (64, 800)):
        t0, b0 = tot, bad
        for _ in range(reps):
            k = rng.randrange(2, n // 2 + 6); T = set(rng.sample(range(n), k))
            for e in list(T)[:rng.randrange(0, 5)]: T |= {(e + n // 2) % n, (e + n // 4) % n, (e + 3 * n // 4) % n} if rng.random() < 0.5 else {(e + n // 2) % n}
            check(sorted(T), n)
        print(f"B1 PASS, B2: n={n}: {tot - t0} random sets with planted balls: support != subset sums in {bad - b0} cases" + (f"; first: {worst}" if worst and worst[0] == n else ""))
