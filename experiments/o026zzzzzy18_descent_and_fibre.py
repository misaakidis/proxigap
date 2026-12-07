"""Round note §382: characteristic-0 descent for rich lines; the exact fibre inequality for (B'); data at r (seconds).

Claims.
 (a) [P]+[T] Descent (characteristic 0).  A line through split locators of degree t on mu_n (= a rational map
     phi = V_E1/V_E2 with k full fibres in mu_n).  The fibre relation R = {phi(x) = phi(y), x != y} has bidegree
     (t-1, t-1); its transport by the Galois automorphism zeta -> zeta^3 pulled back along cubing has bidegree
     (3(t-1), 3(t-1)).  k full fibres give k t(t-1) common points against the Bezout number 6(t-1)^2, so k >= 6 forces a
     common component: a block system (phi decomposes: one fold) or a semiconjugacy phi^sigma(z^3) = h(phi(z)), deg h = 3
     (Ritt-Pakovich: power or Chebyshev type; the classification step is cited, not reproved).  Census at p near 1e9
     (2-adicity small): every line with >= 4 points is a fold (cyclic coset or dihedral reflection); non-fold lines have
     <= 3 points (n = 16, t = 2, 4 here; t = 5, 6 and n = 32, t = 3 in the scratch run).
 (b) [P]+[T] Fibre inequality.  For a pole beta, labels Y, logs l_y = log(beta - y) mod m = r - 1:
        max_kappa |U_kappa| <= 2^|Y| E_{H_beta} prod_y |cos pi x_y| = (4/pi)^|Y| Theta(Lambda'_beta),
     Theta = sum over the swap lattice of prod 1/(4k_y^2 - 1).  Checked at p = 449 (max fibre 4, bound about 37).
 (c) [P]+[T] Half labels beta in mu_2L \\ mu_L, sigma(y) = beta^2/y: replacing S by sigma(S) keeps V_U(beta) and the
     product iff |S| even and prod_S y = beta^|S| (and, by the independence of 2-power cyclotomic units, nothing else
     collides in characteristic 0).  Horizon: max fibre 4 = prediction.  Prize (255 labels, 127 sigma-pairs + 1, N = 131):
     at least 3 pairs are forced, 124 swappable labels, max fibre about 2^123 / 256 = 2^115.
 (d) [T] At r (scratch run swap3/, 13 min on 8 cores): 56,228,361 three-swap pairs in one product class (all classes by
     rotation, gcd(3, 256) = 1); every root beta outside mu_256 has <= 50 three-swaps (nine exact classes of 50).  4-swaps
     through beta (discrete logs mod 2^32 * 2508409): 96 at the heaviest 3-swap roots, 337,344 at half labels (reflection
     moves), 0 at quarter labels and random beta.  These run numbers are stated, not recomputed here.
 (e) [T]+[X] Energy T_j(beta + mu_L) at L = 16, p = 100417: random beta near-trivial, worst beta R_6 < 2 (characteristic
     0).  [X] The moment route T_j -> fibre bound is insufficient: the Gaussian tail of character sums at L = 256 caps it
     at 2^-41.5 against the needed 2^-128.1; Theta in (b) is the right object.
Open: Theta(Lambda'_beta) <= 2^37.9 for every beta, i.e. an exponential-scale inverse Littlewood-Offord bound for the
discrete-log vector of beta - mu_256 (small-ball probability <= 2^-115.6 unless short relations, all counted, force it).
"""
import itertools, math, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def isprime(q):
    if q < 2: return False
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if q % a == 0: return q == a
    d, s = q - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, q)
        if x in (1, q - 1): continue
        for _ in range(s - 1):
            x = x * x % q
            if x == q - 1: break
        else: return False
    return True


def rich_lines(n, t):
    p = 10 ** 9 + 1
    while not (isprime(p) and ((p - 1) & -(p - 1)) == 2 * n): p += 2
    g = next(g for g in range(2, 10 ** 6) if pow(pow(g, (p - 1) // n, p), n // 2, p) != 1)
    z = pow(g, (p - 1) // n, p); mu = [pow(z, i, p) for i in range(n)]
    def loc(E):
        c = [1]
        for i in E: c = [((c[j - 1] if j else 0) - mu[i] * (c[j] if j < len(c) else 0)) % p for j in range(len(c) + 1)]
        return c[:t]
    subs = list(itertools.combinations(range(n), t)); V = [loc(E) for E in subs]
    def is_fold(ex):
        cyc = any(all(set((i + n // d * j) % n for i in E for j in range(d)) == set(E) for E in ex) for d in (2, 4, 8, 16) if d <= n)
        dih = any(all(set((c - i) % n for i in E) == set(E) for E in ex) for c in range(n))
        return cyc or dih
    best_fold = best_nonfold = 0
    for a, Ea in enumerate(subs):
        sa = set(Ea); dirs = {}
        for b, Eb in enumerate(subs):
            if b == a or sa & set(Eb): continue
            d = [(x - y) % p for x, y in zip(V[b], V[a])]
            j = next(i for i in range(t) if d[i]); iv = pow(d[j], p - 2, p)
            dirs.setdefault(tuple(x * iv % p for x in d), []).append(b)
        for lst in dirs.values():
            k = len(lst) + 1
            if k >= 3:
                if is_fold([subs[a]] + [subs[b] for b in lst]): best_fold = max(best_fold, k)
                else: best_nonfold = max(best_nonfold, k)
    return best_fold, best_nonfold


def fourier_check():
    p = 449; L = 16; N = 6; m = p - 1
    g = next(g for g in range(2, p) if all(pow(g, m // q, p) != 1 for q in (2, 7)))
    z = pow(g, m // L, p); mu = [pow(z, i, p) for i in range(L)]
    labels = [y for y in mu if y != 1]; ex = np.array([mu.index(y) for y in labels])
    dl = {pow(g, i, p): i for i in range(m)}
    out = []
    for beta in (5, 300):
        ell = np.array([dl[(beta - y) % p] for y in labels]); cnt = {}
        for U in itertools.combinations(range(len(labels)), N):
            key = (int(ex[list(U)].sum()) % L, int(ell[list(U)].sum()) % m); cnt[key] = cnt.get(key, 0) + 1
        th = (np.arange(64) + 0.5) / 64; tot = 0.0
        for a in range(L):
            Xg = (np.outer(np.arange(m), ell) / m + a * ex / L)[:, :, None] + th[None, None, :]
            tot += np.prod(np.abs(np.cos(np.pi * Xg)), axis=1).mean()
        out.append((max(cnt.values()), 2 ** len(labels) * tot / L))
    return out


def half_label_horizon():
    import functools
    p = 400321; L = 16; N = 6
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in (2, 3, 5, 139)))
    z = pow(g, (p - 1) // L, p); mu = [pow(z, i, p) for i in range(L)]; labels = [y for y in mu if y != 1]
    beta = pow(g, (p - 1) // (2 * L), p)
    cls = {}
    for U in itertools.combinations(labels, N): cls.setdefault(functools.reduce(lambda s, y: s * y % p, U, 1), []).append(U)
    best = 0
    for fam in cls.values():
        fib = {}
        for U in fam:
            v = 1
            for y in U: v = v * (beta - y) % p
            fib[v] = fib.get(v, 0) + 1
        best = max(best, max(fib.values()))
    sig = lambda y: beta * beta % p * pow(y, p - 2, p) % p; pred = 0
    for U in itertools.combinations(labels, N):
        if any(sig(y) in U for y in U): continue
        cnt = sum(1 for k in range(0, N + 1, 2) for S in itertools.combinations(U, k)
                  if functools.reduce(lambda s, y: s * y % p, S, 1) == pow(beta, k, p))
        pred = max(pred, cnt)
    return best, pred


if __name__ == "__main__":
    t0 = __import__("time").time()
    r2 = rich_lines(16, 2); r4 = rich_lines(16, 4)
    print(f"(a) n=16: t=2 (largest fold line, largest non-fold line) = {r2}; t=4: {r4}")
    assert r2 == (8, 3) and r4 == (4, 3)
    fc = fourier_check(); print("(b) (max fibre, Fourier bound) at p=449:", [(a, round(b, 1)) for a, b in fc])
    assert all(a <= b for a, b in fc) and all(abs(b - (4 / math.pi) ** 15) < 2 for _, b in fc)
    hb, hp = half_label_horizon(); print(f"(c) half label at L=16: max fibre {hb}, reflection prediction {hp}")
    assert hb == hp == 4
    assert abs(math.log2((4 / math.pi) ** 255) - 88.87) < 0.01 and abs((math.log2(2 ** 123 / 256)) - 115) < 1e-9
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001; B = math.log2(r) - 128
    assert abs(B - 88.87 - 37.99) < 0.05
    best = min(math.lgamma(j + 1) / math.log(2) - j * (8 + 2 * math.log2(0.35)) for j in range(1, 80))
    print(f"(e) [X] moment route at L=256 with threshold 0.35 L reaches only 2^{best:.1f} (needed 2^-128.1)")
    assert best > -45
    print(f"ok ({__import__('time').time() - t0:.0f}s)")
