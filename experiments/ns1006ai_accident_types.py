"""A trigonometric classification of accidental concurrencies (n = 32).  Three chords (s_i, d_i): the concurrency determinant is the six-sine sum
    D = sum_i [ sin(t_i + d_i) + sin(t_i - d_i) ],  t_i = s_j - s_l   (arguments in units of pi/n).
Exact concurrency: D = 0, all six cancel in pairs.  Accident at a prime P above p: D != 0 but D = 0 mod P.
PROVED:  a single sine, and any PRODUCT of sines, has 2-power norm, so it is never divisible by P.  Hence the residual of an accident
(what is left of D after exact cancellations) has at least 3 independent sines and is not a product of sines; in particular
sin A +- sin B = 2 sin((A+-B)/2) cos((A-+B)/2) can never alias.
MEASURED: for every accidental triple found at several primes - the length r of the residual, which exact relation (if any) survives
(PI-same = a diameter, PI-cross = a side perpendicular to a chord, N-same = parallel, N-cross = shared endpoint), and whether the residual factors."""
import sys, itertools, collections
sys.path.insert(0, 'experiments')
from ns1006c_orthocentre import concurrent_exact
n = 32
def six(ch):
    s = [a + b for a, b in ch]; d = [a - b for a, b in ch]; out = []
    for i in range(3):
        t = s[(i + 1) % 3] - s[(i + 2) % 3]
        out += [((t + d[i]) % (2 * n), (i, '+')), ((t - d[i]) % (2 * n), (i, '-'))]
    return out
def canon(k):                      # sin(pi k/n) = sg * sin(pi kk/n), 0 <= kk <= n/2
    sg = 1
    if k >= n: k -= n; sg = -1
    if k > n // 2: k = n - k
    return kk_sign(k, sg)
def kk_sign(k, sg): return (k, sg if k else 0)
def analyse(ch):
    terms = [(canon(k), lab) for k, lab in six(ch)]
    coef = collections.Counter(); labs = collections.defaultdict(list)
    for (k, sg), lab in terms:
        if k: coef[k] += sg; labs[k].append((sg, lab))
    resid = {k: c for k, c in coef.items() if c}
    rel = []
    for k, L in labs.items():
        pos = [l for sg, l in L if sg > 0]; neg = [l for sg, l in L if sg < 0]
        for l1, l2 in zip(pos, neg): rel.append("same" if l1[0] == l2[0] else "cross")
    zero = sum(1 for (k, sg), _ in terms if k == 0)
    # does the residual factor?  two sines, or four sines a+b+c+d with a pairing having equal half-sum or half-difference (mod n)
    ks = [(k if c > 0 else -k) for k, c in resid.items() for _ in range(abs(c))]
    fact = False
    if len(ks) == 2: fact = True
    if len(ks) == 4:
        for (i, j) in ((0, 1), (0, 2), (0, 3)):
            rest = [x for x in range(4) if x not in (i, j)]
            a, b, c, d = ks[i], ks[j], ks[rest[0]], ks[rest[1]]
            if (a + b - c - d) % (2 * n) == 0 or (a - b - c + d) % (2 * n) == 0 or (a - b + c - d) % (2 * n) == 0 or (a + b + c + d) % (2 * n) == 0: fact = True
    return len(ks), tuple(sorted(rel)), zero, fact
def accidents(p):
    g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1); w = pow(g, (p - 1) // n, p); X = [pow(w, i, p) for i in range(n)]
    chords = [(a, b) for a in range(n) for b in range(a + 1, n)]; S = [((X[a] + X[b]) % p, X[a] * X[b] % p) for a, b in chords]
    pts = collections.defaultdict(set)
    for i, j in itertools.combinations(range(len(chords)), 2):
        (s1, c1), (s2, c2) = S[i], S[j]
        if c1 == c2 or len(set(chords[i] + chords[j])) < 4: continue
        wp = (s1 - s2) * pow(c1 - c2, p - 2, p) % p; ww = (s1 - wp * c1) % p
        if ww == 0 and wp == 0: continue
        pts[(ww, wp)].add(i); pts[(ww, wp)].add(j)
    for s in pts.values():
        for tr in itertools.combinations(sorted(s), 3):
            ch = [chords[i] for i in tr]
            if not concurrent_exact(n, ch): yield ch
if __name__ == "__main__":
    tot = collections.Counter()
    for p in (3041, 3137, 17729, 30113, 32257, 156353):
        c = collections.Counter(analyse(ch) for ch in accidents(p)); tot += c
        print(f"p={p}: " + "; ".join(f"r={r} exact={rel} zero-terms={z} factorable={f}: {v}" for (r, rel, z, f), v in sorted(c.items())))
    print("all primes:", {k: v for k, v in sorted(tot.items())})
    assert not any(f for (r, rel, z, f) in tot), "a factorable residual aliased"
    print("PASS: no accident has a residual of fewer than 3 sines or a residual that is a product of sines")
