"""(E) at the horizon of conductor 16/32 (scratch): exact zeros over Q(zeta_N) of Toeplitz quadrics
Q(E) = [X^n](C1 L_E) [X^(n-2)](C2 L_E) - [X^(n-2)](C1 L_E) [X^n](C2 L_E), computed in the integer group ring Z[Z/N] (histograms);
Q(E) = 0 in Z[zeta_N] iff its histogram is N/2-periodic.  Family: all t-subsets of Z/N (t = N/2 - 2: 6 at N = 16, 14 at N = 32 sampled).
Words C_i: sparse, coefficients +-y^a; tuned words share a factor (1 + y^x0 X).  Also the first-turn zero count (mod 2, sheets forgotten)."""
import sys, time, random, itertools
import numpy as np
N = int(sys.argv[1]); t = N // 2 - 2; n = t // 2 + 1; NP = int(sys.argv[2]); SAMPLE = int(sys.argv[3]) if len(sys.argv) > 3 else 0
rng = random.Random(7)
def gr_mul(a, b):          # Z[Z/N] product, a,b int arrays (..., N)
    out = np.zeros(np.broadcast(a, b).shape, dtype=np.int64)
    for k in range(N):
        out += np.roll(a, k, axis=-1) * b[..., k:k + 1]
    return out
def locator(E):            # list of coefficient arrays a_0..a_t in Z[Z/N], shape (t+1, N)
    L = np.zeros((t + 1, N), dtype=np.int64); L[0, 0] = 1
    for m in E:
        new = L.copy()
        new[1:] += np.roll(L[:-1], m, axis=1)
        L = new
    return L
def rows(C, L):            # C: list of (deg+1) arrays; returns [X^k](C L) for k = 0..t+deg
    d = len(C) - 1; R = np.zeros((t + d + 1, N), dtype=np.int64)
    for i, ci in enumerate(C):
        if ci.any():
            R[i:i + t + 1] += gr_mul(L, ci)
    return R
def quad(C1, C2, L):
    R1, R2 = rows(C1, L), rows(C2, L)
    return gr_mul(R1[n], R2[n - 2]) - gr_mul(R1[n - 2], R2[n])
def is_zero(Q): return np.array_equal(Q[:N // 2], Q[N // 2:])
def first_turn_zero(Q):     # mod 2 with sheets forgotten: y^(m+N/2) = y^m; zero iff folded histogram is even
    f = (Q[:N // 2] + Q[N // 2:]) % 2
    return not f.any()
def rand_word(deg, terms, x0=None):
    C = [np.zeros(N, dtype=np.int64) for _ in range(deg + 1)]
    for _ in range(terms):
        C[rng.randrange(deg + 1)][rng.randrange(N)] += rng.choice((1, -1))
    if x0 is not None:  # multiply by (1 + y^x0 X)
        D = [np.zeros(N, dtype=np.int64) for _ in range(deg + 2)]
        for i in range(deg + 1):
            D[i] += C[i]; D[i + 1] += np.roll(C[i], x0)
        C = D
    return C
if SAMPLE:
    fam = list({tuple(sorted(rng.sample(range(N), t))) for _ in range(SAMPLE * 2)})[:SAMPLE]
    # add all fully paired configurations explicitly
    pairs_all = list(itertools.combinations(range(N // 2), t // 2))
    fam += [tuple(sorted([m for c in P for m in (c, c + N // 2)])) for P in pairs_all]
else:
    fam = list(itertools.combinations(range(N), t))
LOCS = np.stack([locator(E) for E in fam])          # (F, t+1, N)
F = LOCS.shape[0]
def rows_all(C):                                       # (F, t+deg+1, N)
    d = len(C) - 1; R = np.zeros((F, t + d + 1, N), dtype=np.int64)
    for i, ci in enumerate(C):
        if ci.any():
            R[:, i:i + t + 1] += gr_mul(LOCS, ci)
    return R
t0 = time.time()
results = []
for trial in range(NP):
    kind = trial % 3
    deg = rng.randrange(1, 4); terms = rng.randrange(1, 4)
    x0 = rng.randrange(N) if kind == 2 else None
    C1 = rand_word(deg, terms, x0); C2 = rand_word(deg, terms, x0)
    R1, R2 = rows_all(C1), rows_all(C2)
    Q = gr_mul(R1[:, n], R2[:, n - 2]) - gr_mul(R1[:, n - 2], R2[:, n])   # (F, N)
    ez = int(np.count_nonzero(np.all(Q[:, :N // 2] == Q[:, N // 2:], axis=1)))
    ft = int(np.count_nonzero(np.all(((Q[:, :N // 2] + Q[:, N // 2:]) % 2) == 0, axis=1)))
    Z = np.all(Q[:, :N // 2] == Q[:, N // 2:], axis=1)
    results.append((kind, ez, ft, deg, terms, x0, Z))
    print(f"trial {trial} kind {kind} deg {deg} terms {terms} x0 {x0}: exact zeros {ez}/{F}, first-turn zeros {ft}", flush=True)
paired = np.array([all(((m + N // 2) % N) in E for m in E) for E in fam])
npair = np.array([sum(((m + N // 2) % N) in E for m in E) // 2 for E in fam])
print("fully paired configurations in family:", int(paired.sum()))
nondeg = [r for r in results if r[1] < F]
print("non-degenerate pencils:", len(nondeg), "of", len(results), "; exact-zero counts sorted:", sorted(r[1] for r in nondeg))
for r in sorted(nondeg, key=lambda r: -r[1])[:6]:
    Z = r[6]
    print(f"  kind {r[0]} deg {r[3]} terms {r[4]} x0 {r[5]}: zeros {r[1]}; contains all paired: {bool(Z[paired].all())}; zeros by number of antipodal pairs:", {k: int((Z & (npair == k)).sum()) for k in range(t // 2 + 1)}, "family by pairs:", {k: int((npair == k).sum()) for k in range(t // 2 + 1)})
print("summary by kind (0,1 generic; 2 tuned): max exact, mean exact, mean first-turn")
for k in range(3):
    r = [x for x in results if x[0] == k]
    if r: print(k, max(x[1] for x in r), sum(x[1] for x in r) / len(r), sum(x[2] for x in r) / len(r))
print(f"time {time.time() - t0:.0f} s")
