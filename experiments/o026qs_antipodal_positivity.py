"""o026qs -- antipodal positivity: the session synthesis of 2026-10-12 (note notes/ANTIPODAL_POSITIVITY_20261012.md).

Claims (tags as in the campaign; numbers asserted below):
  Part A, the characteristic-2 Stieltjes data of Box points (F_2[[u]], y_k = D_k(s)/s, centred):
  (A1) [T] the 2-adic Stieltjes property is not generic: random centred points of order >= 1 fail it (a seeded witness is
       found), Box points pass (20 sets, N = 5).
  (A2) [T] translations K+4 and the dilation 3K leave the Stieltjes data fixed.  [X] Fold-time K -> 2K-1 does NOT double it
       exactly (an earlier scratch reading was a counter bug): an odd excess tick is carried as 2e+1, e.g.
       K = (5,9,37,49,69,81,105): ord sigma_3 13 -> 27, and K = (5,25,45,53,65): ord tau_5 25 -> 51.  Exact Frobenius is
       K -> 2K (chord_2K = s chord_K^2), which is what the sigma-convexity reduction of the note uses.
  (A3) [T] the Stieltjes data is a function of the 2-adic tree: invariant under random tree isometries.
  (A4) [P]/[T] tropical Hermite-Biehler: with E = (ord sigma_1, ord tau_1, ord sigma_3, ord tau_3, ...), the step-2 slopes
       F_i = E_(i+1) - E_(i-1) alternate sigma- and tau-slopes and ord g_i = F_(i+1) - F_i (identity); Stieltjes <=> the
       sigma- and tau-slopes interlace strictly; checked on every tree with N = 5 (bits <= 5).
  (A5) [T] a birth costs at most one tick: at a root split of depth d = 1, ord sigma_m(K) - min_j[ord sigma_j(A)
       + ord sigma_(m-j)(B) + j(m-j)] is 0 or 1 (every tree, N = 5, bits <= 6).
  (A6) [T] sigma-convexity: every sigma-profile f(j) = ord sigma_j(X) (j = |X| mod 2) has second differences >= 2, minimum
       exactly 2 (every tree, 3 <= N <= 6, bits <= 5).  With (A2) exact and (A5) this is the inductive invariant of the
       note's sec. 2 (inf-convolution with the cross term j(m-j)d = m^2/2 - j^2/2 - (m-j)^2/2).
  (A7) [P]/[T] circle formula: sigma_m(K) = t^C(m,2) sum_B SV(p_B) W(B)^2 with p_a = t^a, SV = Vand/(prod p)^(m-1),
       W(B) = prod_{a<b} [(a+b)/2]_t (checked on 4 sets); dropping the sum-class twist W changes the order on
       K = (25,57,69,81,113), m = 3 (box 52, untwisted 56 in e-units): the literal "sum class is invisible" is [X].
  Part B, records e_j(T) of pair-free T in Z[zeta_2h] (vectors mod x^h + 1, v(pi) = 1, v(2) = h):
  (B1) [P] one-tick law: e_j(T) = P + zeta Q (radix split, P, Q in Q(zeta^2)) has v(e_j) in {min(vP, vQ), min + 1}.
  (B2) [P] Wick: J! e_J(T) = haf[z_a + z_b] (z = zeta^s); numerically checked on 4 sets.
  (B3) [P] fold as exp map: E_T(X) = E_2T(-X^2)^(1/2) exp(sum_(k odd) p_k X^k / k) and X B/A = tanh(sum_s artanh(zeta^s X))
       (Moebius sum of the points); checked numerically at X = 0.3 e^(0.7i).
  (B4) [T] RSC and DAP at h = 16, |T'| = 5 (up to rotation and Galois): 292 classes, 12 self-conjugate = 12 reflective,
       DAP holds for all (scratch: also h = 16, |T'| = 7: 36/36 and h = 32, |T'| = 5: 33/33).
  (B5) [T] rigidity: the middle record coincides under a tree isometry only when the image is dihedral (sample, h = 16).
  (B6) [T] fold-by-fold inheritance at h = 8, every pair-free set (exhaustive): no record vanishes; a whole parity class
       (P or Q) with terms present cancels in 64 records, always in a 3-term radix expansion; classes of >= 3 terms
       (128) and 4-term expansions (1792) never cancel.  (Scratch: off the middle layer this persists at h = 16, 32;
       on the middle layer larger cancellations occur, 67/72 with both halves reflective.)
  (B7) [T] shortest swap: for sets WITH antipodes, every vanishing record's minimum-swap antipodal pairing of j-subsets
       contains a single swap a -> a + h (131/131 at h = 8, seeded sample).
  (B8) [T] records are shallow but can pass one turn: h = 16 sample, deepest v = 24 = 1.5 turns, exactly one record >= 1 turn.
  (B9) [P] Clark: a Blaschke fibre over a boundary point of z^L b(z) carries a positive design of strength L - 1 (numeric).
  (B10) [T] archimedean positivity fails: four lines at 0, 1, 32, ~103 degrees, no two within 78 degrees of perpendicular
        (|cos| >= 0.2), have vanishing middle hafnian (sign change).
Runtime: about 3 s (measured 2-3 s).  The prize is not proved.
"""
import cmath, itertools, math, random, sys, time
import numpy as np

T0 = time.time()

# ---------------------------------------------------------------- Part A: F_2[[u]] arithmetic
PREC = 400
MASK = (1 << PREC) - 1
def mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a = (a << 1) & MASK; b >>= 1
    return r
def ordu(a): return (a & -a).bit_length() - 1 if a else None
_D = {0: 0, 1: 2}
def Dk(i):
    if i not in _D:
        for j in range(2, i + 1):
            if j not in _D: _D[j] = mul(2, _D[j - 1]) ^ _D[j - 2]
    return _D[i]
def y(k):
    hh = (abs(k) - 1) // 2; r = 1
    for i in range(1, hh + 1): r ^= Dk(i)
    return r & MASK
def centred(K):
    Y = [y(k) for k in K]; t = 0
    for v in Y: t ^= v
    return [v ^ t for v in Y]
def esym2(vals, k):
    e = [1] + [0] * k
    for v in vals:
        for i in range(k, 0, -1): e[i] ^= mul(e[i - 1], v)
    return e[k]
def V(B):
    r = 1
    for a, b in itertools.combinations(B, 2): r = mul(r, a ^ b)
    return r
def sig_tau(W, m):
    s = t = 0
    for B in itertools.combinations(W, m):
        v = V(B); s ^= v; t ^= mul(v, esym2(B, m - 1))
    return s, t
def stieltjes(W):
    """(H0, H1, g): H0[k] = ord sigma_(2k+1), H1[k] = ord tau_(2k+1), k >= 1; g = S-fraction orders."""
    N = len(W); H0 = [0]; H1 = [0]
    for k in range(1, (N - 1) // 2 + 1):
        s, t = sig_tau(W, 2 * k + 1); H0.append(ordu(s)); H1.append(ordu(t))
    g = []
    for k in range(1, len(H0)):
        if None not in (H1[k], H0[k - 1], H0[k], H1[k - 1]): g.append(H1[k] + H0[k - 1] - H0[k] - H1[k - 1])
        if k + 1 < len(H0) and None not in (H0[k + 1], H1[k - 1], H0[k], H1[k]):
            g.append(H0[k + 1] + H1[k - 1] - H0[k] - H1[k])
    return H0, H1, g
def gK(K): return stieltjes([w & MASK for w in centred(K)])
CHIRAL = [k for k in range(1, 128) if k % 4 == 1]

# (A1)
rng = random.Random(1)
for _ in range(20):
    assert min(gK(rng.sample(CHIRAL, 5))[2]) >= 1
found = None
rng = random.Random(3)
for _ in range(400):
    W = [(rng.getrandbits(40) << 1) & MASK for _ in range(6)]
    tot = 0
    for w in W: tot ^= w
    W.append(tot)
    if len(set(W)) < 7: continue
    g = stieltjes(W)[2]
    if None not in g and min(g) < 1: found = g; break
assert found is not None
print(f"(A1) Box points pass (20 sets); a random centred 7-point set fails: g = {found}")

# (A2), (A3)
def tree_iso(K, r, top_bits=8):
    if len(K) <= 1: return K
    b = 0
    while len({k >> b & 1 for k in K}) == 1: b += 1
    A = [k for k in K if not (k >> b) & 1]; B = [k for k in K if (k >> b) & 1]
    A, B = tree_iso(A, r), tree_iso(B, r)
    c = r.randrange(0, 8)
    return A + [k + (c << (b + 1)) for k in B]
rng = random.Random(4)
for _ in range(10):
    K = rng.sample(CHIRAL, 5); g = gK(K)[2]
    assert gK([k + 4 for k in K])[2] == g and gK([3 * k for k in K])[2] == g
    assert gK(tree_iso(K, rng))[2] == g
a7, b7 = gK([5, 9, 37, 49, 69, 81, 105]), gK([2 * k - 1 for k in [5, 9, 37, 49, 69, 81, 105]])
assert a7[0] == [0, 13, 28, 68] and b7[0] == [0, 27, 56, 136]
a5, b5 = gK([5, 25, 45, 53, 65]), gK([2 * k - 1 for k in [5, 25, 45, 53, 65]])
assert a5[1] == [0, 6, 25] and b5[1] == [0, 12, 51]
print("(A2) g(K+4) = g(3K) = g(K) on 10 sets; [X] 2K-1 is not exact doubling: sigma_3 13 -> 27, tau_5 25 -> 51;"
      "  (A3) tree-isometry invariant on 10 sets")

# trees
def classes(Tr, base=1):
    if Tr == 'L': return [base]
    b, A, B = Tr
    return classes(A, base) + classes(B, base + (1 << b))
def shapes(n, minbit, maxbit):
    if n == 1:
        yield 'L'; return
    for b in range(minbit, maxbit + 1):
        for n0 in range(1, n // 2 + 1):
            for A in shapes(n0, b + 1, maxbit):
                for B in shapes(n - n0, b + 1, maxbit):
                    if n0 == n - n0 and repr(A) > repr(B): continue
                    yield (b, A, B)
def sig_orders(K):
    Y = [y(k) for k in K]; out = {0: 0}
    for m in range(1, len(K) + 1):
        s = 0
        for B in itertools.combinations(Y, m): s ^= V(B)
        out[m] = ordu(s) if s else 10**9
    return out

# (A4)
ntrees = 0
for Tr in shapes(5, 2, 5):
    H0, H1, g = gK(classes(Tr))
    E = []
    for k in range(len(H0)): E += [H0[k], H1[k]]
    F = [E[i + 1] - E[i - 1] for i in range(1, len(E) - 1)]
    gaps = [F[i + 1] - F[i] for i in range(len(F) - 1)]
    assert gaps == g[:len(gaps)] and all(x >= 1 for x in gaps)
    ntrees += 1
print(f"(A4) ord g_i = gaps of the interlaced sigma/tau slopes, strictly increasing, on all {ntrees} trees (N = 5)")

# (A5)
hist = {}
for Tr in shapes(5, 2, 6):
    if Tr[0] != 2: continue
    A, B = classes(Tr[1]), classes(Tr[2], 5)
    sK, sA, sB = sig_orders(A + B), sig_orders(A), sig_orders(B)
    for m in (3, 5):
        trop = min(sA[j] + sB[m - j] + j * (m - j) for j in range(m + 1) if j <= len(A) and m - j <= len(B))
        ex = sK[m] - trop; assert ex in (0, 1); hist[ex] = hist.get(ex, 0) + 1
print(f"(A5) birth excess over the tropical gluing in {{0, 1}}: {hist}")

# (A6)
worst = {}
for N in range(3, 7):
    for Tr in shapes(N, 2, 5):
        f = sig_orders(classes(Tr)); js = [j for j in range(N + 1) if (j - N) % 2 == 0]
        for a, b, c in zip(js, js[1:], js[2:]):
            sd = f[c] - 2 * f[b] + f[a]; worst[N] = min(worst.get(N, 99), sd)
assert all(v >= 2 for v in worst.values()) and min(worst.values()) == 2
print(f"(A6) sigma-profile second differences >= 2 on every tree, minima by N: {worst}")

# (A7) circle formula in e = t - 1 (F_2[[e]], precision 3000)
P2 = 3000; M2 = (1 << P2) - 1
def mul2(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a = (a << 1) & M2; b >>= 1
    return r
def ord2(a): return (a & -a).bit_length() - 1 if a else None
def inv2(a):
    r = 1; p = 1
    while p < P2:
        p *= 2; r = mul2(mul2(r, r), a) & ((1 << min(p, P2)) - 1)
    return r & M2
def tpow(a):
    r = 1; i = 0
    while a:
        if a & 1 and (1 << i) < P2: r = mul2(r, 1 | (1 << (1 << i)))
        a >>= 1; i += 1
    return r
def pw2(a, n):
    r = 1
    while n:
        if n & 1: r = mul2(r, a)
        a = mul2(a, a); n >>= 1
    return r
def circle_sigma(K, m, twist):
    ps = [tpow(k) for k in K]; s = 0
    for B in itertools.combinations(range(len(K)), m):
        pr = 1
        for i in B: pr = mul2(pr, ps[i])
        vd = 1
        for i, j in itertools.combinations(B, 2): vd = mul2(vd, ps[i] ^ ps[j])
        term = mul2(vd, inv2(pw2(pr, m - 1)))
        if twist:
            W = 1
            for i, j in itertools.combinations(B, 2): W = mul2(W, (1 ^ tpow((K[i] + K[j]) // 2)) >> 1)
            term = mul2(term, mul2(W, W))
        s ^= term
    return ord2(s)
def box_sigma_e(K, m):
    s = 0
    for B in itertools.combinations([y(k) for k in K], m): s ^= V(B)
    return 4 * ordu(s)
rng = random.Random(1)
for _ in range(4):
    K = rng.sample(CHIRAL, 5)
    assert circle_sigma(K, 3, True) == box_sigma_e(K, 3)
Kx = [25, 57, 69, 81, 113]
assert box_sigma_e(Kx, 3) == 52 == circle_sigma(Kx, 3, True) and circle_sigma(Kx, 3, False) == 56
print("(A7) circle formula exact on 4 sets; dropping the sum-class twist moves (25,57,69,81,113), m = 3 from 52 to 56")
print(f"   Part A done [{time.time() - T0:.0f} s]")

# ---------------------------------------------------------------- Part B: Z[zeta_2h]
def mulx(f, g, h):
    r = [0] * h
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g):
                if b:
                    k = i + j
                    if k >= h: r[k - h] -= a * b
                    else: r[k] += a * b
    return r
def mono(c, h):
    c %= 2 * h; v = [0] * h
    if c >= h: v[c - h] = -1
    else: v[c] = 1
    return v
def val(f, h):
    if not any(f): return None
    S = [1] * h; r = 0
    while True:
        if sum(f) % 2: return r
        g = mulx(f, S, h); f = [x // 2 for x in g]; r += 1
def esym(T, h):
    E = [[1] + [0] * (h - 1)]
    for s in T:
        z = mono(s, h); new = E + [[0] * h]
        for j in range(len(E), 0, -1):
            t = mulx(E[j - 1], z, h); new[j] = [a + b for a, b in zip(new[j], t)]
        E = new
    return E
def pairfree(T, h):
    S = {t % (2 * h) for t in T}
    return len(S) == len(T) and all((t + h) % (2 * h) not in S for t in S)

# (B1)
rng = random.Random(2); h = 16; nchk = 0
for _ in range(120):
    T = rng.sample(range(2 * h), rng.randrange(3, 10))
    if not pairfree(T, h): continue
    for D in esym(T, h)[1:-1]:
        Pv = [d if y_ % 2 == 0 else 0 for y_, d in enumerate(D)]; Qv = [d if y_ % 2 else 0 for y_, d in enumerate(D)]
        vs = [v for v in (val(Pv, h), val(Qv, h)) if v is not None]
        v = val(D, h); assert v is not None and v in (min(vs), min(vs) + 1); nchk += 1
print(f"(B1) one-tick law v(e_j) in {{min(vP,vQ), +1}} on {nchk} records (h = 16)")

# (B2), (B3)
def haf(G, idx):
    if not idx: return 1
    a = idx[0]; s = 0
    for k in range(1, len(idx)):
        s += G[a][idx[k]] * haf(G, idx[1:k] + idx[k + 1:])
    return s
rng = random.Random(2); hn = 16; z = cmath.exp(1j * math.pi / hn); X = 0.3 * cmath.exp(0.7j)
for _ in range(4):
    while True:
        T = rng.sample(range(2 * hn), rng.choice([4, 6]))
        if pairfree(T, hn): break
    pts = [z ** s for s in T]; e = [1] + [0] * len(T)
    for p in pts:
        for j in range(len(T), 0, -1): e[j] += e[j - 1] * p
    J = len(T) // 2
    Gm = [[pts[a] + pts[b] for b in range(len(T))] for a in range(len(T))]
    assert abs(math.factorial(J) * e[J] - haf(Gm, list(range(len(T))))) < 1e-9
    ET = np.prod([1 + p * X for p in pts]); E2 = np.prod([1 - p * p * X * X for p in pts])
    odd = sum(sum(p ** k for p in pts) * X ** k / k for k in range(1, 400, 2))
    assert abs(ET - cmath.sqrt(E2) * cmath.exp(odd)) < 1e-9
    A = sum(e[2 * i] * X ** (2 * i) for i in range(len(T) // 2 + 1)); XB = sum(e[2 * i + 1] * X ** (2 * i + 1) for i in range(len(T) // 2))
    assert abs(XB / A - cmath.tanh(sum(cmath.atanh(p * X) for p in pts))) < 1e-9
print("(B2) J! e_J = haf[z_a + z_b];  (B3) E_T = E_2T(-X^2)^(1/2) exp(odd band), XB/A = tanh(sum artanh) -- on 4 sets")

# (B4) RSC / DAP census
def conj(v, h):
    r = [0] * h
    for y_, d in enumerate(v):
        if d:
            c = (-y_) % (2 * h)
            if c >= h: r[c - h] -= d
            else: r[c] += d
    return r
h = 16; H = 32; t = 5; J = 3; units = list(range(1, H, 2))
ncls = nself = nrefl = 0
for rest in itertools.combinations(range(1, h), t - 1):
    for signs in range(1 << (t - 1)):
        T = [0] + [(p + h * ((signs >> i) & 1)) % H for i, p in enumerate(rest)]; Ts = sorted(T)
        if min(tuple(sorted((u * (x - c)) % H for x in T)) for u in units for c in T) != tuple(Ts): continue
        ncls += 1
        x = esym(T, h)[J]; xc = conj(x, h)
        ms = [m for m in range(H) if mulx(xc, mono(m, h), h) == x]
        isrefl = any(sorted((a - c) % H for c in T) == Ts for a in range(H))
        nrefl += isrefl
        if ms:
            nself += 1; assert isrefl
            sig = sum(T) % H
            for m in ms:
                s = (m - sig - h) % H; assert s in T or (s + h) % H in T
assert (ncls, nself, nrefl) == (292, 12, 12)
print(f"(B4) h = 16, |T'| = 5: {ncls} classes, {nself} self-conjugate = {nrefl} reflective, DAP holds")

# (B5) rigidity
def iso_set(T, r, H):
    if len(T) <= 1: return T
    b = 0
    while len({x >> b & 1 for x in T}) == 1: b += 1
    A = [x for x in T if not (x >> b) & 1]; B = [x for x in T if (x >> b) & 1]
    A, B = iso_set(A, r, H), iso_set(B, r, H)
    c = r.randrange(0, 8)
    return sorted({x % H for x in A} | {(x + (c << (b + 1))) % H for x in B})
rng = random.Random(3); h = 16; H = 32; dih = non = 0
for _ in range(80):
    tt = rng.choice([3, 5, 7]); T = sorted(rng.sample(range(H), tt))
    if not pairfree(T, h): continue
    Jm = (tt + 1) // 2; x = esym(T, h)[Jm]
    dset = {tuple(sorted((u * c + a) % H for c in T)) for u in (1, H - 1) for a in range(H)}
    for _ in range(10):
        g = iso_set(T, rng, H)
        if len(g) != tt or not pairfree(g, h): continue
        if esym(g, h)[Jm] == x:
            if tuple(g) in dset: dih += 1
            else: non += 1
assert non == 0 and dih > 0
print(f"(B5) middle record equal under a tree isometry: {dih} times, always a dihedral image")
print(f"   B1-B5 done [{time.time() - T0:.0f} s]")

# (B6) inheritance, h = 8 exhaustive
h = 8; cnt = {}; zero = 0
for t in range(2, h + 1):
    for Vv in itertools.combinations(range(h), t):
        for sg in range(1 << (t - 1)):
            T = [v + h * ((sg >> (i - 1)) & 1) if i else v for i, v in enumerate(Vv)]
            if not pairfree(T, h): continue
            E = esym(T, h)
            two = len({x % 2 for x in T}) == 2
            nS = sum(1 for x in T if x % 2 == 0); nU = len(T) - nS
            for j in range(1, len(T)):
                if not any(E[j]): zero += 1
                if not two: continue
                L = sum(1 for r in range(nU + 1) if 0 <= j - r <= nS)
                dead = (not any(E[j][0::2])) or (not any(E[j][1::2]))
                cnt[(min(L, 6), dead)] = cnt.get((min(L, 6), dead), 0) + 1
assert zero == 0
assert cnt == {(2, False): 6880, (3, False): 5216, (3, True): 64, (4, False): 1792, (5, False): 128}
print(f"(B6) h = 8 exhaustive: no zero record; (radix terms, a class cancelled) -> {dict(sorted(cnt.items()))}")

# (B7) shortest swap
def hungarian(C):
    n = len(C); INF = 10**9
    u = [0] * (n + 1); v = [0] * (n + 1); p = [0] * (n + 1); way = [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i; j0 = 0; minv = [INF] * (n + 1); used = [False] * (n + 1)
        while True:
            used[j0] = True; i0 = p[j0]; delta = INF; j1 = 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = C[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]: minv[j] = cur; way[j] = j0
                    if minv[j] < delta: delta = minv[j]; j1 = j
            for j in range(n + 1):
                if used[j]: u[p[j]] += delta; v[j] -= delta
                else: minv[j] -= delta
            j0 = j1
            if p[j0] == 0: break
        while True:
            j1 = way[j0]; p[j0] = p[j1]; j0 = j1
            if j0 == 0: break
    return [(p[j] - 1, j - 1) for j in range(1, n + 1)]
h = 8; H = 16; rng = random.Random(1); nvan = nsingle = 0
for _ in range(4000):
    t = rng.randrange(3, 10); T = rng.sample(range(H), t)
    if all((a + h) % H not in T for a in T): continue
    for j in range(1, t):
        cls = {}
        for S in itertools.combinations(T, j): cls.setdefault(sum(S) % H, []).append(frozenset(S))
        if any(len(cls.get(c, [])) != len(cls.get((c + h) % H, [])) for c in range(H)): continue
        nvan += 1; dmin = 10**9
        for c in range(h):
            A, B = cls.get(c, []), cls.get(c + h, [])
            if not A: continue
            C = [[len(a - b) for b in B] for a in A]
            dmin = min(dmin, min(C[i][k] for i, k in hungarian(C)))
        nsingle += dmin == 1
assert nvan == nsingle == 131
print(f"(B7) sets with antipodes: {nvan} vanishing records, the minimum-swap pairing contains a single swap in all {nsingle}")

# (B8) depth
h = 16; rng = random.Random(1); worst = 0; over = 0
for _ in range(1500):
    t = rng.randrange(2, min(h, 14) + 1); T = rng.sample(range(2 * h), t)
    if not pairfree(T, h): continue
    for e in esym(T, h):
        v = val(e, h); assert v is not None
        worst = max(worst, v); over += v >= h
assert worst == 24 and over == 1
print(f"(B8) deepest record v = {worst} = {worst / h} turns; records >= one turn: {over}")

# (B9) Clark
r9 = np.random.default_rng(1); L, gz = 6, 3
a = (r9.random(gz) * 0.7) * np.exp(2j * np.pi * r9.random(gz)); alpha = np.exp(2j * np.pi * 0.123)
num = np.poly1d([1] + [0] * L) * np.poly1d(np.poly(a)); den = np.poly1d([1.0 + 0j])
for ai in a: den = den * np.poly1d([-np.conj(ai), 1])
rts = (num - alpha * den).roots
dB = (num.deriv() * den - num * den.deriv())
w = 1 / abs(dB(rts) / den(rts) ** 2)
assert np.allclose(abs(rts), 1) and (w > 0).all() and abs(w.sum() - 1) < 1e-9
assert all(abs((w * rts ** m).sum()) < 1e-9 for m in range(1, L)) and abs((w * rts ** L).sum()) > 1e-3
print("(B9) Clark: Blaschke fibre of z^6 b(z) carries a positive design of strength 5 (moment 6 nonzero)")

# (B10)
def haf4(al):
    G = lambda i, j: math.cos(al[i] - al[j])
    return G(0, 1) * G(2, 3) + G(0, 2) * G(1, 3) + G(0, 3) * G(1, 2)
al1 = [0, math.pi / 180, 32 * math.pi / 180, 102 * math.pi / 180]; al2 = al1[:3] + [103 * math.pi / 180]
assert haf4(al1) * haf4(al2) < 0
assert min(abs(math.cos(p - q)) for p, q in itertools.combinations(al2, 2)) > 0.2
print("(B10) real lines at 0, 1, 32, 102..103 degrees: middle hafnian changes sign, no near-perpendicular pair")

print(f"all claims hold [{time.time() - T0:.0f} s].  The prize is not proved.")
