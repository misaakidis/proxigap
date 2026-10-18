"""exact zeros (proxy: two 31-bit primes = 1 mod N) of the true horizon minor D_n = e_(2n) e_(2n-3) - e_(2n-4) e_(2n+1)
on configurations of size t = N/2 - 2 in mu_N, by number of antipodal pairs; complete at N = 16, complete for <= 2 singles at N = 32,
sampled beyond."""
import itertools, random, collections, numpy as np
from sympy import isprime, nextprime
def primes_1modN(N, k=2, start=2**31):
    out, q = [], start
    while len(out) < k:
        q = nextprime(q)
        if (q - 1) % N == 0: out.append(q)
    return out
def prim_root(p, N):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // N, p)
        if pow(r, N // 2, p) != 1: return r
def records(EXP, p, r, N, t):
    pw = np.array([pow(r, m, p) for m in range(N)], dtype=np.int64)
    X = pw[EXP]
    E = np.zeros((EXP.shape[0], t + 1), dtype=np.int64); E[:, 0] = 1
    for k in range(t):
        x = X[:, k]
        for j in range(k + 1, 0, -1):
            E[:, j] = (E[:, j] + x * E[:, j - 1]) % p
    return E
def zeros(EXP, N, t, ns):
    out = {n: np.ones(EXP.shape[0], dtype=bool) for n in ns}
    for p in primes_1modN(N):
        r = prim_root(p, N); E = records(EXP, p, r, N, t)
        for n in ns:
            D = (E[:, 2*n] * E[:, 2*n - 3] - E[:, 2*n - 4] * E[:, 2*n + 1]) % p
            out[n] &= D == 0
    return out
def npairs(E, N):
    s = set(E); return sum(1 for m in E if (m + N // 2) % N in s) // 2
# N = 16 complete
N, t = 16, 6
fam = np.array(list(itertools.combinations(range(N), t)), dtype=np.int64)
pc = np.array([npairs(E, N) for E in fam])
Z = zeros(fam, N, t, [2])
print("N=16 t=6 n=2: exact zeros by #pairs:", dict(collections.Counter(pc[Z[2]].tolist())), "family by #pairs:", dict(collections.Counter(pc.tolist())))
for E in fam[Z[2] & (pc < 3)][:12]: print("   non-paired zero:", E.tolist())
# N = 32: all configurations with 6 pairs + 2 singles
N, t = 32, 14
rows = []
for P in itertools.combinations(range(16), 6):
    rest = [c for c in range(16) if c not in P]
    for S in itertools.combinations(rest, 2):
        for s in itertools.product((0, 1), repeat=2):
            rows.append([c for c in P] + [c + 16 for c in P] + [S[0] + 16 * s[0], S[1] + 16 * s[1]])
fam2 = np.array(rows, dtype=np.int64)
Z2 = zeros(fam2, N, t, [2, 3, 4, 5, 6])
print("N=32 t=14, 6 pairs + 2 singles (", fam2.shape[0], "configs): exact zeros per n:", {n: int(z.sum()) for n, z in Z2.items()})
for n, z in Z2.items():
    for E in fam2[z][:3]:
        sing = sorted(E[12:].tolist()); print(f"   n={n} zero: singles {sing}, singles' classes differ by {(sing[1]-sing[0]) % 16}")
# paired: all 11440
rowsP = [[c for c in P] + [c + 16 for c in P] for P in itertools.combinations(range(16), 7)]
famP = np.array(rowsP, dtype=np.int64)
ZP = zeros(famP, N, t, [2, 3, 4, 5, 6])
print("N=32 paired (", famP.shape[0], "): exact zeros per n:", {n: int(z.sum()) for n, z in ZP.items()})
# samples with 4..14 singles
rng = random.Random(3)
for k in (5, 4, 3, 2, 1, 0):
    u = t - 2 * k
    rows = set()
    while len(rows) < 20000:
        cls = rng.sample(range(16), k + u)
        P, S = cls[:k], cls[k:]
        rows.add(tuple(sorted([c for c in P] + [c + 16 for c in P] + [c + 16 * rng.randrange(2) for c in S])))
    famS = np.array(sorted(rows), dtype=np.int64)
    ZS = zeros(famS, N, t, [2, 3, 4, 5, 6])
    print(f"N=32 sample {k} pairs + {u} singles (20000): exact zeros per n:", {n: int(z.sum()) for n, z in ZS.items()})
