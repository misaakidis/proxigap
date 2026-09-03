"""O026aj -- THE KERNEL IN CLOSED FORM: generators of K_n = ker(sigma3 - 3), their cocycle carries, the Leibniz formula
with the product carry, and the finite type table of the pure-fibre branch.

GENERATORS [P: membership; M: generation].  With u = w + w^2 = w x, H_i = 2^i Z/n, and for n >= 16:
   x,   g_i = 1 + e1(H_i) = 1 + w^{n - 2^i}  (0 <= i <= m-2;  g_i^2 = 1, sigma3(g_i) = g_i, so c(g_i) = 0),
   c_n = x^3 + w^{n-6} = {3} u 8Z/n u (8Z/n + 2)   (c(c_n) = w^{n-6}[x^6 + (1+u)^{n-6}] = 0 since (1+u)^{n-6} = x^6 mod w^6),
   and the Frobenius ancestors F^j(c_{n/2^j}) = x^{3 2^j} + w^{n - 6 2^j}  (0 <= j <= m-4).
   They generate a subgroup of order n * 2^{m-1} * 2^{m-3} = n^3/16 = |K_n|  (= K_n exactly for n <= 64; order at 128).
CARRIES [P].  gamma(f) = W-component of c(base lift of f) in R_2n.  Exactly:
   gamma(g_i) = x^{2^i} (1 + u^{n-2^i}) / (1 + u^{2^i}) + w^{n - 2^{i+1}},   so   gamma(g_i) = F^i( x/(1+u) )  mod w^6,
   gamma(c_n)  = 1 + w^2 + w^4 mod w^6 (n >= 32),   gamma(F^j f) = F^j(gamma(f)).
LEIBNIZ WITH THE PRODUCT CARRY [P].  For any lifts f~, g~ of c-null f, g:  c(f~ g~) = W (gamma_f~ sigma3(g) + sigma3(f) gamma_g~).
The product of BASE lifts is not a section: its W-component delta (the wrap of the multiplication) is arbitrary in R_n, so the
base-lift carry of fg is gamma_f sigma3(g) + sigma3(f) gamma_g + Lambda_fg(delta) with Lambda_fg(delta) = F(fg) delta + sigma3(delta)
ranging over the FULL image, not the section image.  For the generators delta mod w^6 is n-independent (e.g. delta(c_n g_0) = x^2,
delta(c_n g_1) = x, all others 0 for large n), so the escape class of every product pattern is n-independent: a finite TYPE TABLE.
Run: python3 experiments/o026aj_kernel_generators.py [256]   (~3 min; with 256 about 30 min)"""
import sys, os, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import kernel, pmul, sig, c, dig, digs, wpow, dstar_pure
from o026_radial_escape import lead_basis, reduce_t
from collections import Counter
def vw(u, n):
    D = dig(u, n); return next((k for k in range(n) if D[k]), n)
def inv(u, n):
    e = (1 << (n - 1)) - 1; r = 1; base = u
    while e:
        if e & 1: r = pmul(r, base, n)
        base = pmul(base, base, n); e >>= 1
    return r
def carry(f, n): return c(f, 2 * n) >> n
def frob(f, n): return sig(f, 2, n)
def gens(n):
    m = n.bit_length() - 1; x = 1 << 1
    g = [1 ^ wpow(n - (1 << i), n) for i in range(m - 1)]
    cc = [(1 << (3 << j)) ^ wpow(n - 6 * (1 << j), n) for j in range(m - 3)]
    return x, g, cc
# ---------------------------------------------------------------- generators: sets, membership, and closed-form carries
for n in (16, 32, 64, 128):
    m = n.bit_length() - 1; x, g, cc = gens(n); u = pmul(1 << 1, 0b11, n)   # u = x w
    H = [sum(1 << j for j in range(n) if j % (1 << i) == 0) for i in range(m)]
    assert all(g[i] == 1 ^ H[i] for i in range(m - 1))
    assert cc[0] == sum(1 << t for t in range(n) if t == 3 or t % 8 in (0, 2)), n
    assert all(c(f, n) == 0 for f in [x] + g + cc)
    for i in range(m - 1):
        A = 1 << (1 << i)                                  # x^{2^i}
        u2i = u
        for _ in range(i): u2i = pmul(u2i, u2i, n)         # u^{2^i}
        # sum_{r<q} u^{r 2^i}, q = n/2^i - 1
        s = 0; term = 1
        for r in range(n // (1 << i) - 1): s ^= term; term = pmul(term, u2i, n)
        exact = pmul(A, s, n) ^ wpow(n - (2 << i), n)
        assert carry(g[i], n) == exact, (n, i)
        fx = pmul(1 << 1, inv(1 ^ u, n), n)                # x/(1+u)
        for _ in range(i): fx = frob(fx, n)
        assert digs(carry(g[i], n), n, 6) == digs(fx, n, 6), (n, i)
    if n >= 32: assert digs(carry(cc[0], n), n, 6) == digs(1 ^ wpow(2, n) ^ wpow(4, n), n, 6), n
    for j in range(1, m - 3):
        assert digs(carry(cc[j], n), n, 6) == digs(frob(carry(cc[j - 1], n), n), n, 6) or n < 32, (n, j)
    print(f"n={n}: generators x, g_i (i<={m-2}), c_n = x^3 + w^(n-6), F^j c (j<={m-4}) all c-null; gamma(g_i) exact and = F^i(x/(1+u)) mod w^6; gamma(c_n) = 1+w^2+w^4 mod w^6; gamma(F^j c) = F^j gamma(c)")
# ---------------------------------------------------------------- generation: the subgroup they generate has order n^3/16 = |K_n|
for n in (16, 32, 64, 128):
    t0 = time.time(); x, g, cc = gens(n); m = n.bit_length() - 1
    G = {1}; frontier = [1]
    while frontier:
        new = []
        for b in frontier:
            for h_ in [x] + g + cc:
                y = pmul(b, h_, n)
                if y not in G: G.add(y); new.append(y)
        frontier = new
    assert len(G) == n ** 3 // 16, (n, len(G))
    if n <= 64: assert G == set(kernel(n))
    print(f"n={n}: <x, g_i, F^j c> has order {len(G)} = n^3/16{' = K_n' if n <= 64 else ' (kernel not enumerated)'};  {time.time()-t0:.0f}s")
# ---------------------------------------------------------------- Leibniz with the product carry reproduces gamma exactly
def mask(n): return (1 << n) - 1
for n in (32, 64):
    x, g, cc = gens(n); allg = g + cc; bad = 0; tot = 0
    for I in range(1, 1 << len(allg)):
        for t in (0, 3, 5):
            base = 1 << t; f = 1 << t; acc = 0                  # product of base lifts in R_2n, and the fold
            for r, gen in enumerate(allg):
                if I >> r & 1: base = pmul(base, gen, 2 * n); f = pmul(f, gen, n)
            delta = base >> n                                    # W-component of the product of base lifts
            # Leibniz sum with the base-lift carries of the generators and the exact sigma3 factors
            lb = 0
            for r, gen in enumerate(allg):
                if I >> r & 1:
                    others = 1 << t
                    for r2, gen2 in enumerate(allg):
                        if I >> r2 & 1 and r2 != r: others = pmul(others, gen2, n)
                    lb ^= pmul(carry(gen, n), sig(others, 3, n), n)
            lam = pmul(sig(f, 2, n), delta, n) ^ sig(delta, 3, n)
            tot += 1
            if (lb ^ lam) != carry(f, n): bad += 1
    assert bad == 0, (n, bad, tot)
    print(f"n={n}: base-lift carry of every generator product = Leibniz sum + Lambda(product carry): {tot}/{tot}")
# ---------------------------------------------------------------- the type table: escape class of each generator pattern x rotation, across n
def pattern_table(n):
    x, g, cc = gens(n); m = n.bit_length() - 1; tab = {}; spec = Counter(); worst = 0
    for I in range(1 << len(g)):
        for J in range(1 << len(cc)):
            f = 1
            for i in range(len(g)):
                if I >> i & 1: f = pmul(f, g[i], n)
            for j in range(len(cc)):
                if J >> j & 1: f = pmul(f, cc[j], n)
            for t in range(8):
                ft = pmul(1 << t, f, n); P = [s_ for s_ in range(n) if ft >> s_ & 1]
                if len(P) < 3: continue
                mixed = any(s_ % 2 for s_ in P) and any(s_ % 2 == 0 for s_ in P)
                d = min(6, dstar_pure(ft, n))
                # the type: low indices explicitly, high indices by parity, plus the parity of adjacent (j, i) pairs among high
                # indices (i = j or j+1), whose product carry is nonzero
                Iset = [i for i in range(len(g)) if I >> i & 1]; Jset = [j for j in range(len(cc)) if J >> j & 1]
                hiI = [i for i in Iset if i >= 4]; hiJ = [j for j in Jset if j >= 3]
                kappa = sum(1 for j in hiJ for i in Iset if i in (j, j + 1)) % 2
                typ = (tuple(i for i in Iset if i <= 3), len(hiI) % 2, bool(hiI), tuple(j for j in Jset if j <= 2), len(hiJ) % 2, bool(hiJ), kappa, t)
                tab.setdefault(typ, set()).add((d, mixed))
                if mixed: spec[d] += 1; worst = max(worst, d)
    return tab, spec, worst
tabs = {}
for n in ([64, 128] + ([256] if '256' in sys.argv else [])):
    t0 = time.time(); tab, spec, worst = pattern_table(n); tabs[n] = tab
    amb = sum(1 for v in tab.values() if len(v) > 1)
    print(f"n={n} (h={2*n}): {len(tab)} types; types with a unique (d*, parity): {len(tab)-amb}; mixed spectrum {dict(sorted(spec.items()))}; max mixed d* = {worst};  {time.time()-t0:.0f}s")
    assert worst <= 5
    assert amb == 0, (n, amb)
big = max(tabs); small = sorted(tabs)[-2]
common = set(tabs[small]) & set(tabs[big])
stable = sum(1 for k in common if tabs[small][k] == tabs[big][k])
print(f"type classes agree between n={small} and n={big} on {stable}/{len(common)} common types")
assert stable == len(common)
print("all assertions passed")
