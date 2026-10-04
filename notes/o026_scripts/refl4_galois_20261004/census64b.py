# Orbit census at horizon n0 extended: per orbit records w0, h2, h3, (Steep), the pair sum P = sum_{i<l} 2^{v2(k_i-k_l)},
# the band sum S = sum_r D_r (= 2 sum_{e>0} g_e (-1)^{floor(e/n0)}, g = coefficients of -iG''), the deep-hole imbalance d,
# and writes one JSON line per orbit.  Same ring and digit validity as census64.py (folded ring Z[t]/(t^M - 1), M = 8 n0, mod 2^24).
import sys, itertools, json, numpy as np, time
from multiprocessing import Pool
n0 = int(sys.argv[1]); n1 = int(sys.argv[2]); out = sys.argv[3]; M = 8 * n0; MOD = 1 << 24
def canon(ks):
    o = []
    for k in ks:
        k %= 2 * n0
        if k % 4 == 3: k = (-k) % (2 * n0)
        if k > n0: k -= 2 * n0
        o.append(k)
    return tuple(sorted(o))
CS = list(range(1, 2 * n0, 4))
def orbit_min(ks): return min(canon([c * k for k in ks]) for c in CS)
def mul(f, g):
    h = np.convolve(f, g) % MOD
    o = h[:M].copy()
    for s in range(M, len(h), M):
        seg = h[s:s + M]; o[:len(seg)] = (o[:len(seg)] + seg) % MOD
    return o
def mono(k):
    f = np.zeros(M, dtype=np.int64); f[k % M] = 1; return f
def signed(x):
    x %= MOD
    return x - MOD if x >= MOD // 2 else x
def analyse(ks):
    m = (n1 - 1) // 2
    ys = [(mono(k) + mono(-k)) % MOD for k in ks]
    e = [np.zeros(M, dtype=np.int64)]; e[0][0] = 1
    for y in ys:
        e = [e[0]] + [(e[k] + mul(e[k - 1], y)) % MOD for k in range(1, len(e))] + [mul(e[-1], y)]
    a = np.zeros(M, dtype=np.int64); b = np.zeros(M, dtype=np.int64)
    for j in range(m + 1):
        a = (a + (2 ** (m - j)) * e[2 * j]) % MOD; b = (b - (2 ** (m - j)) * e[2 * j + 1]) % MOD
    Q1 = (mul(e[1], a) + b) % MOD; Q2 = (mul(e[3], a) + mul(e[2], b)) % MOD
    idx = np.arange(M); cls = idx % 4
    def twist(Q):
        T = Q.copy(); T[cls == 3] = -T[cls == 3]; T[(cls == 0) | (cls == 2)] = 0; return T
    # exact (int64, no modulus) product for the band sum: entries of Q1, Q2 are small, Gi entries < 2^40
    def mulx(f, g):
        h = np.convolve(f, g); o = h[:M].copy()
        for s_ in range(M, len(h), M):
            seg = h[s_:s_ + M]; o[:len(seg)] = o[:len(seg)] + seg
        return o
    def lift(X): return np.where(X >= MOD // 2, X - MOD, X)   # symmetric lift of the residues (true entries are small)
    Q1x, Q2x = lift(Q1), lift(Q2)
    Gix = mulx(Q2x, twist(Q1x)) + mulx(twist(Q2x), Q1x) + 2 * (n1 - 1) * mulx(Q1x, twist(Q1x))
    assert not np.any(Gix % 2) and np.abs(Gix).max() < (1 << 40)
    fx = Gix // 2                                          # -iG'' folded mod t^M - 1, exact
    C = fx.reshape(-1, 2 * n0).sum(axis=0)
    D = C[:n0] - C[n0:]
    S = int(D.sum()); Dv = [int(x) for x in D]
    f = fx % MOD
    # pair sum and deep-hole imbalance
    P = 0
    for i in range(n1):
        for l in range(i + 1, n1):
            dlt = (ks[i] - ks[l]) % (2 * n0)
            P += (dlt & -dlt)
    p = sum(1 for k in ks if k % 8 == 1); d = p - (n1 - p)
    # Taylor digits at t=1
    J = 4 * n0 + 2; c = []
    for j in range(J):
        c0 = int(f.sum() % MOD); c.append(c0)
        f[0] = (f[0] - c0) % MOD
        f = (np.cumsum(f[::-1])[::-1] - f) % MOD
    def v2(x):
        if x == 0: return 99
        return (x & -x).bit_length() - 1
    vs = [v2(x) for x in c]
    w0 = next((j for j, v in enumerate(vs) if v == 0), None)
    h = {r: next((j for j, v in enumerate(vs) if v < r), None) for r in (2, 3, 4)}
    steep = w0 is not None and all((h[r] is None) or (h[r] > w0 - (r - 1) * n0) for r in (2, 3, 4))
    return dict(ks=list(ks), w0=w0, h2=h[2], h3=h[3], h4=h[4], steep=steep, P=P, S=S, d=d, D=Dv)
if __name__ == "__main__":
    t0 = time.time()
    labels = [1 + 4 * j for j in range(n0 // 2)]
    reps = set()
    for labs in itertools.combinations(labels, n1):
        if any((x + n0) % (2 * n0) in labs for x in labs): continue
        reps.add(orbit_min(labs))
    reps = sorted(reps)
    print(f"n0={n0} n1={n1}: {len(reps)} orbits; enumeration {time.time()-t0:.0f}s", flush=True)
    with Pool(8) as pool, open(out, "w") as fh:
        for i, r in enumerate(pool.imap(analyse, reps, chunksize=16)):
            fh.write(json.dumps(r) + "\n")
            if i % 5000 == 0: print(f"  {i} orbits {time.time()-t0:.0f}s", flush=True)
    print(f"done {time.time()-t0:.0f}s", flush=True)
