"""
Proximity-prize exploration:

  A. Additive structure (energy, subset-sum distinctness) of power-of-two
     multiplicative subgroups in real FRI fields.
  B. Exact RS list-size vs radius for SMOOTH (subgroup) vs RANDOM evaluation
     domains -- the discriminator between the KKH-structured picture
     (delta* ~ Johnson) and the generic Shkredov picture (delta* higher).

Pure-Python, small scale; the point is qualitative signal, not scale.
"""
import itertools, math, random
random.seed(1)

# ---------- field / polynomial helpers ----------

def mulorder_subgroup(p, order):
    """Return a multiplicative subgroup of F_p^* of given order, or None."""
    if (p - 1) % order != 0:
        return None
    # find generator g of full group, then g^((p-1)/order)
    def is_gen(g):
        # check g has order p-1 by testing prime factors of p-1
        m = p - 1
        for q in prime_factors(m):
            if pow(g, m // q, p) == 1:
                return False
        return True
    g = 2
    while not is_gen(g):
        g += 1
    h = pow(g, (p - 1) // order, p)
    G = []
    x = 1
    for _ in range(order):
        G.append(x)
        x = x * h % p
    assert len(set(G)) == order
    return G

def prime_factors(n):
    fs = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            fs.add(d); n //= d
        d += 1
    if n > 1: fs.add(n)
    return fs

def additive_energy(G, p):
    """E+(G) = #{(a,b,c,d) in G^4 : a+b=c+d}."""
    from collections import Counter
    c = Counter((a + b) % p for a in G for b in G)
    return sum(v * v for v in c.values())

def subset_sum_stats(G, p, r):
    """distinct r-subset sums of G, and distinct all-subset sums."""
    rsub = set()
    for S in itertools.combinations(G, r):
        rsub.add(sum(S) % p)
    allsub = set()
    for k in range(len(G) + 1):
        for S in itertools.combinations(G, k):
            allsub.add(sum(S) % p)
    return len(rsub), math.comb(len(G), r), len(allsub), 2 ** len(G)

# ---------- exact RS list decoding at small scale ----------

def lagrange_through(points, p):
    """Coefficients-free: return a function evaluating the unique deg<k poly
    through the given k points (xi,yi), by Lagrange; returns None if xi clash."""
    xs = [x for x, _ in points]
    if len(set(xs)) != len(xs):
        return None
    def ev(x):
        total = 0
        for i, (xi, yi) in enumerate(points):
            num = 1; den = 1
            for j, (xj, _) in enumerate(points):
                if i == j: continue
                num = num * ((x - xj) % p) % p
                den = den * ((xi - xj) % p) % p
            total = (total + yi * num * pow(den, p - 2, p)) % p
        return total
    return ev

def poly_signature(ev, L, p):
    return tuple(ev(x) for x in L)

def list_at_radius(f_vals, L, k, p, delta):
    """Exact list: all deg<k codewords within relative distance <= delta of f.
    Enumerate k-subsets of L, interpolate, keep those with enough agreement."""
    n = len(L)
    thresh = math.ceil((1 - delta) * n)  # need agreement >= thresh
    fmap = dict(zip(L, f_vals))
    found = {}
    for idx in itertools.combinations(range(n), k):
        pts = [(L[i], fmap[L[i]]) for i in idx]
        ev = lagrange_through(pts, p)
        if ev is None:
            continue
        sig = poly_signature(ev, L, p)
        agree = sum(1 for a, b in zip(sig, f_vals) if a == b)
        if agree >= thresh:
            found[sig] = agree
    return found  # dict codeword-signature -> agreement

def johnson_radius(rho):
    return 1 - math.sqrt(rho)

# =====================================================================
print("=" * 70)
print("A. Additive structure of power-of-two subgroups in FRI fields")
print("=" * 70)
fields = {
    "BabyBear p=15*2^27+1": 15 * 2**27 + 1,
    "toy p=193 (2adic 6)": 193,
    "toy p=12289 (2adic 12)": 12289,
    "M31 p=2^31-1 (2adic 1!)": 2**31 - 1,
}
for name, p in fields.items():
    tad = 0
    m = p - 1
    while m % 2 == 0:
        m //= 2; tad += 1
    print(f"\n{name}: |F|~2^{p.bit_length()-1}, 2-adicity={tad}")
    for s in [8, 16]:
        if (p - 1) % s:
            print(f"  s={s}: no subgroup"); continue
        G = mulorder_subgroup(p, s)
        E = additive_energy(G, p)
        # normalized energy: E / |G|^3 (=1 iff Sidon/random-like, larger iff structured)
        rstats = subset_sum_stats(G, p, s // 2)
        dr, cr, da, ca = rstats
        print(f"  s={s}: E+/|G|^3={E/s**3:.3f}  "
              f"distinct (s/2)-subset sums={dr}/{cr} ({dr/cr:.3f})  "
              f"distinct all-subset sums={da}/{ca} ({da/ca:.3f})")

# =====================================================================
print("\n" + "=" * 70)
print("B. Exact RS list size vs radius: SMOOTH vs RANDOM domain")
print("=" * 70)
p = 193
n = 16
k = 3
rho = k / n
Jr = johnson_radius(rho)
dmin = 1 - rho  # ~capacity
print(f"p={p}, n={n}, k={k}, rate rho={rho:.3f}")
print(f"Johnson radius J={Jr:.3f}, capacity 1-rho={dmin:.3f}")

Gsmooth = mulorder_subgroup(p, n)
assert Gsmooth is not None
Lrandom = random.sample([x for x in range(p)], n)

def max_list_over_words(L, words, delta):
    best = 0; arg = None
    for w in words:
        lst = list_at_radius(w, L, k, p, delta)
        if len(lst) > best:
            best = len(lst); arg = w
    return best

# candidate words: random words + the KKH-structured word x^{k*?}...
# structured word: pick f that is x^(r*m) shape. Here domain is a subgroup of
# order n=16; take m=1 so psi=id, r=k gives distance 1-r/n. Use structured
# words f(x)=x^j for various j >= k (deep-hole-ish monomials).
rand_words = [[random.randrange(p) for _ in range(n)] for _ in range(8)]
struct_words_smooth = [[pow(x, j, p) for x in Gsmooth] for j in range(k, k + 6)]
struct_words_random = [[pow(x, j, p) for x in Lrandom] for j in range(k, k + 6)]

radii = [round(Jr - 0.05, 3), round(Jr, 3), round(Jr + 0.06, 3),
         round((Jr + dmin) / 2, 3), round(dmin - 0.02, 3)]
print(f"\nradii tested: {radii}")
print(f"{'delta':>7} | {'smooth:rand':>12} {'smooth:struct':>14} | "
      f"{'random:rand':>12} {'random:struct':>14}")
for delta in radii:
    sr = max_list_over_words(Gsmooth, rand_words, delta)
    ss = max_list_over_words(Gsmooth, struct_words_smooth, delta)
    rr = max_list_over_words(Lrandom, rand_words, delta)
    rs = max_list_over_words(Lrandom, struct_words_random, delta)
    tag = ""
    if abs(delta - Jr) < 1e-9: tag = "  <- Johnson"
    print(f"{delta:>7} | {sr:>12} {ss:>14} | {rr:>12} {rs:>14}{tag}")
print("\n(list size = # distinct deg<k codewords within relative distance delta)")
