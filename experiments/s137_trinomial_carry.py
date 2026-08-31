# S137: the machine pass -- (A) the trinomial census (closes the (3,3) finisher at
# small conductors; parity descent lifts it) + the matching-branch solver with kill
# reasons; (B) the carry towers for the m = 1 mod 4 branch: survival depth v(e3-bar)
# histograms and maximizer structure (fold-phase at c <=> v >= c, so the linked tower
# is one number per set).

import itertools, random, time
T0 = time.time()

# ---------- A: trinomial census ----------
def census(h, verbose=True):
    """All normalized trinomial pairs T = 1 + y^a + y^b (0 < a < b < h):
    count products with weight 1 mod (2, y^h - 1)."""
    tris = [(a, b) for a in range(1, h) for b in range(a+1, h)]
    sols = []
    M = (1 << h) - 1
    masks = {}
    for (a, b) in tris:
        masks[(a, b)] = 1 | (1 << a) | (1 << b)
    for (a, b) in tris:
        for (c, d) in tris:
            # product of two trinomials: XOR of 9 monomials
            p = 0
            for e1 in (0, a, b):
                for e2 in (0, c, d):
                    p ^= 1 << ((e1 + e2) % h)
            if bin(p).count("1") == 1:
                sols.append(((a, b), (c, d), p.bit_length() - 1))
    if verbose:
        print(f"  h={h}: trinomial pairs={len(tris)}^2, weight-1 products: {len(sols)}")
        for s in sols[:10]: print(f"    T1=(1,{s[0][0]},{s[0][1]}) T2=(1,{s[1][0]},{s[1][1]}) -> y^{s[2]}")
    return sols

print("== A: trinomial census ==")
all_sols = {}
for h in (8, 16, 32):
    all_sols[h] = census(h)
print(f"  [{time.time()-T0:.0f}s]")
# h=64 with the wrap lemma filter (a cross term must equal exactly h): full census anyway (cheap enough?)
h = 64
tris = [(a, b) for a in range(1, h) for b in range(a+1, h)]
print(f"  h=64: {len(tris)}^2 = {len(tris)**2} pairs; running...")
sols64 = []
cnt = 0
for (a, b) in tris:
    for (c, d) in tris:
        # quick filter: some cross sum == h (wrap lemma) -- necessary
        if not (a+c == h or a+d == h or b+c == h or b+d == h):
            continue
        p = 0
        for e1 in (0, a, b):
            for e2 in (0, c, d):
                p ^= 1 << ((e1 + e2) % h)
        if bin(p).count("1") == 1:
            sols64.append(((a, b), (c, d), p.bit_length() - 1))
print(f"  h=64 (wrap-filtered): weight-1 products: {len(sols64)}")
for s in sols64[:10]: print(f"    {s}")
print(f"  [{time.time()-T0:.0f}s]")

# If solutions exist: check which are (3,3)-member-relevant (all exponents even => parity branch)
for h, sols in list(all_sols.items()) + [(64, sols64)]:
    par = [s for s in sols if s[0][0] % 2 == 0 and s[0][1] % 2 == 0 and s[1][0] % 2 == 0 and s[1][1] % 2 == 0]
    print(f"  h={h}: parity-branch (all-even-exponent) solutions: {len(par)}")

# ---------- B: carry towers ----------
print("\n== B: carry towers (m = 1 mod 4 survival depth) ==")
def e3_mask(S, h):
    N = 0
    for t in itertools.combinations(S, 3):
        N ^= 1 << (sum(t) % h)
    return N

def vdepth(N, h):
    if N == 0: return h
    for n in range(h):
        s, NN, a = 0, N, 0
        while NN:
            if NN & 1 and (a & n) == n: s ^= 1
            NN >>= 1; a += 1
        if s: return n
    return h

from collections import Counter
for h, m, mode, budget in ((32, 5, "exh", None), (32, 9, "rand", 400000), (32, 13, "rand", 300000), (64, 9, "rand", 200000)):
    hist = Counter(); best = (-1, None)
    if mode == "exh":
        it = itertools.combinations(range(h), m)
    else:
        random.seed(h * 100 + m)
        it = (tuple(sorted(random.sample(range(h), m))) for _ in range(budget))
    n = 0
    for S in it:
        n += 1
        if time.time() - T0 > 500: break
        v = vdepth(e3_mask(S, h), h)
        hist[v] += 1
        if v > best[0]: best = (v, S)
    print(f"  h={h} m={m} ({mode}, n={n}): v-histogram {dict(sorted(hist.items()))}")
    print(f"    max v = {best[0]} at S = {best[1]}")
    if best[1]:
        S = best[1]
        for c in (4, 8, 16, 32):
            if c > h: break
            cnt = [0]*c
            for x in S: cnt[x % c] += 1
            odd = [r for r in range(c) if cnt[r] % 2]
            print(f"    mod-{c} odd classes: {odd}")
print(f"done [{time.time()-T0:.0f}s]")
