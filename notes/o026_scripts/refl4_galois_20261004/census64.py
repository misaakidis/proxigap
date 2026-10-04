# Exhaustive orbit census of (Steep) at horizon n0 in the folded ring Z[t]/(t^M - 1), M = 8 n0, digits valid by 68.1.
# One representative per <5>-orbit (free action). Records w0, h_r (r=2,3,4), the (Steep) verdict (68.2 form), shallowest reliable slope.
import sys, itertools, numpy as np, time
from multiprocessing import Pool
n0 = int(sys.argv[1]); n1 = int(sys.argv[2]); M = 8 * n0; MOD = 1 << 24
def canon(ks):
    out = []
    for k in ks:
        k %= 2 * n0
        if k % 4 == 3: k = (-k) % (2 * n0)
        if k > n0: k -= 2 * n0
        out.append(k)
    return tuple(sorted(out))
CS = list(range(1, 2 * n0, 4))
def orbit_min(ks): return min(canon([c * k for k in ks]) for c in CS)
def mul(f, g):
    h = np.convolve(f, g) % MOD
    out = h[:M].copy()
    for s in range(M, len(h), M): 
        seg = h[s:s + M]; out[:len(seg)] = (out[:len(seg)] + seg) % MOD
    return out
def mono(k):
    f = np.zeros(M, dtype=np.int64); f[k % M] = 1; return f
def analyse(ks):
    m = (n1 - 1) // 2
    ys = [(mono(k) + mono(-k)) % MOD for k in ks]
    e = [np.zeros(M, dtype=np.int64)]; e[0][0] = 1
    for y in ys:
        new = [e[0]] + [(e[k] + mul(e[k - 1], y)) % MOD for k in range(1, len(e))] + [mul(e[-1], y)]
        e = new
    a = np.zeros(M, dtype=np.int64); b = np.zeros(M, dtype=np.int64)
    for j in range(m + 1):
        a = (a + (2 ** (m - j)) * e[2 * j]) % MOD; b = (b - (2 ** (m - j)) * e[2 * j + 1]) % MOD
    Q1 = (mul(e[1], a) + b) % MOD; Q2 = (mul(e[3], a) + mul(e[2], b)) % MOD
    idx = np.arange(M); cls = idx % 4
    def twist(Q):            # Q(it)/i for odd Q: class 1 -> +, class 3 -> -
        T = Q.copy(); T[cls == 3] = (-T[cls == 3]) % MOD; T[(cls == 0) | (cls == 2)] = 0; return T
    Gi = (mul(Q2, twist(Q1)) + mul(twist(Q2), Q1) + 2 * (n1 - 1) * mul(Q1, twist(Q1))) % MOD     # G / i
    assert not np.any(Gi % 2), "G/i not even"
    f = (Gi // 2) % MOD                                                                             # G''/i folded
    # Taylor digits at t=1 by repeated division by (t-1), mod 2^24
    J = 4 * n0 + 2; c = []
    for j in range(J):
        c0 = int(f.sum() % MOD); c.append(c0)
        f[0] = (f[0] - c0) % MOD                        # f - c0 now divisible by (t-1): f_j = ... q_k = sum_{i>k} f_i (mod MOD)
        f = (np.cumsum(f[::-1]) [::-1] - f) % MOD      # q_k = sum_{i>k} f_i
        f = f % MOD
    def v2(x):
        if x == 0: return 99
        return (x & -x).bit_length() - 1
    vs = [v2(x) for x in c]
    w0 = next((j for j, v in enumerate(vs) if v == 0), None)
    if w0 is None: return (ks, None)
    h = {r: next((j for j, v in enumerate(vs) if v < r), None) for r in (2, 3, 4, 5)}
    steep = all((h[r] is None) or (h[r] > w0 - (r - 1) * n0) for r in (2, 3, 4, 5))
    # shallowest slope using reliable digits: digit r reliable for j < M/2^(r-1); use min(v, rmax(j)) where rmax(j) = largest r with j < M/2^(r-1)
    best = None
    for j in range(w0):
        rmax = 1
        while j < M >> rmax: rmax += 1          # digits 1..rmax valid (j < M/2^(rmax-1))
        v = min(vs[j], rmax)                    # if v >= rmax we only know v >= rmax
        s = (v, w0 - j)
        if best is None or s[0] * best[1] < best[0] * s[1]: best = s
    return (ks, (w0, h[2], h[3], h[4], steep, best))
if __name__ == "__main__":
    t0 = time.time()
    labels = [1 + 4 * j for j in range(n0 // 2)]              # residues 1 mod 4 in [1, 2n0): n0/2 of them; pairs {k,-k} distinct
    reps = set()
    for labs in itertools.combinations(labels, n1):
        # antipodal exclusion: k and k + n0 are both = 1 mod 4 (n0 = 0 mod 4) and antipodal on the 2n0-gon
        if any((x + n0) % (2 * n0) in labs for x in labs): continue
        reps.add(orbit_min(labs))
    reps = sorted(reps)
    print(f"n0={n0} n1={n1}: {len(reps)} orbits (x {n0//2} = {len(reps)*n0//2} configurations); enumeration {time.time()-t0:.0f}s", flush=True)
    with Pool(8) as pool:
        res = pool.map(analyse, reps, chunksize=16)
    from collections import Counter
    bad = [(ks, r) for ks, r in res if r is None or not r[4]]
    print(f"(Steep) failures: {len(bad)}  {bad[:5]}")
    print("w0 distribution:", sorted(Counter(r[0] for ks, r in res if r).items()))
    print("w0 - h2 distribution:", sorted(Counter(r[0] - r[1] for ks, r in res if r and r[1] is not None).items()))
    print("shallowest slope distribution (v, run):", sorted(Counter(r[5] for ks, r in res if r).items()))
    print(f"max w0 = {max(r[0] for ks, r in res if r)} (must be < 4 n0 = {4*n0} for the digit range)")
    print(f"done {time.time()-t0:.0f}s")
