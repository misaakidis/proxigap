"""The spin ladder of an accident.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 54.
alpha in Z[zeta_n] (n = 2^m, h = n/2), p = 1 mod n, omega a fixed primitive n-th root mod p.  Sheets: g odd mod n, alpha(omega^g) mod p.
Fold ladder: alpha_m = alpha, alpha_k = A_k(eta) + zeta_k B_k(eta) (parity grading), alpha_{k-1} = A_k^2 - eta B_k^2 = alpha_k * tau(alpha_k) in Z[zeta_{2^(k-1)}], ... , alpha_1 = N(alpha) in Z.
Spins: s_k = bit k-1 of g (k = 2..m) = the sign of the square root chosen at the k-th inverse fold.   With x_k = omega_k^{g mod 2^k}, omega_k = omega^{2^(m-k)}:
   L1  alpha(omega^g) = 0  =>  alpha_k(x_k) = 0 for every k, and p | N(alpha)                                  (descent: an accident folds to an accident)
   L2  ladder equation: at every level either  B_k(x_{k-1}) != 0 and  x_k = -A_k(x_{k-1}) / B_k(x_{k-1})  (POLARISED: the spin is determined by the spins below)
       or A_k(x_{k-1}) = B_k(x_{k-1}) = 0 (FREE: both spins are accidents)
   L3  the accident sheets of alpha are exactly the leaves reached from p | N(alpha) by the ladder;  v_p(N(alpha)) >= number of accident sheets
   L4  mirror law: e_k(T) has an accident on sheet g  iff  e_{t-k}(T) has one on sheet -g                         (all spins conjugated)
Records e_k(T), 1 <= k <= t-1, of all pair-free T in mu_32 with 0 in the support, |T| <= 5."""
import sys, itertools, collections
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006ar_parity_grading import mul, mono
n = 32; h = 16; m = 5
def root(p):
    for a in range(2, p):
        w = pow(a, (p - 1) // n, p)
        if pow(w, h, p) == p - 1: return w
def ev(c, x, p):
    r = 0
    for a in reversed(c): r = (r * x + a) % p
    return r
def split(c): return c[0::2], c[1::2]                                   # alpha = A(eta) + zeta B(eta)
def fold(c):
    A, B = split(c); hh = len(A)
    if hh == 1: return [A[0] * A[0] + B[0] * B[0]]                        # Z[i] -> Z
    A2 = mul(hh, A, A); B2 = mul(hh, B, B); eB2 = [-B2[-1]] + B2[:-1]     # eta * B^2 (negacyclic shift)
    return [a - b for a, b in zip(A2, eB2)]
def records(T):
    E = [[1] + [0] * (h - 1)] + [[0] * h for _ in T]
    for i, e in enumerate(T):
        x = mono(h, e)
        for j in range(i + 1, 0, -1): E[j] = [a + b for a, b in zip(E[j], mul(h, E[j - 1], x))]
    return E
if __name__ == "__main__":
    sets = [tuple([0] + [a + h * s for a, s in zip(A, S)]) for t in range(2, 6) for A in itertools.combinations(range(1, h), t - 1) for S in itertools.product((0, 1), repeat=t - 1)]
    print(f"{len(sets)} pair-free sets in mu_32 containing 1, sizes 2..5")
    for p in (97, 193, 257, 449, 641):
        w = root(p); gs = list(range(1, n, 2)); acc = collections.defaultdict(set)      # (T, k) -> accident sheets
        for t in range(2, 6):
            S = np.array([T for T in sets if len(T) == t], dtype=np.int64)
            for g in gs:
                pw = np.array([pow(w, g * e % n, p) for e in range(n)], dtype=np.int64); X = pw[S]
                E = [np.ones(len(S), dtype=np.int64)] + [np.zeros(len(S), dtype=np.int64) for _ in range(t)]
                for i in range(t):
                    for j in range(i + 1, 0, -1): E[j] = (E[j] + E[j - 1] * X[:, i]) % p
                for k in range(1, t):
                    for idx in np.nonzero(E[k] == 0)[0]: acc[(tuple(S[idx]), k)].add(g)
        stat = collections.Counter(); sheets = collections.Counter(); nodes = collections.Counter(); spins = collections.Counter()
        for (T, k), G in acc.items():
            al = records(T)[k]; assert any(al)
            lad = [al]
            while len(lad[-1]) > 1: lad.append(fold(lad[-1]))
            lad = lad[::-1]                                              # lad[0] = [N] in Z (level 1), lad[j] at level j+1, lad[m-1] = alpha
            N = lad[0][0]; assert N % p == 0, "L1"
            vp = 0
            while N % (p ** (vp + 1)) == 0: vp += 1
            # climb the ladder from the horizon: level 1 has the single node x_1 = -1 (g mod 2 = 1)
            live = [1]
            for lev in range(2, m + 1):
                wk = pow(w, 2 ** (m - lev), p); c = lad[lev - 1]; A, B = split(c); new = []
                for g0 in live:
                    x0 = pow(wk, 2 * g0, p)                              # x_{k-1} = x_k^2
                    a, b = ev(A, x0, p), ev(B, x0, p)
                    if a == 0 and b == 0: new += [g0, g0 + 2 ** (lev - 1)]; nodes["free"] += 1
                    elif b != 0:
                        x = (-a * pow(b, -1, p)) % p
                        hit = [gg for gg in (g0, g0 + 2 ** (lev - 1)) if pow(wk, gg, p) == x]
                        new += hit; nodes["polarised" if hit else "dead"] += 1
                    else: nodes["dead"] += 1
                live = new
            assert set(live) == G, "L3"; assert vp >= len(G), "L3"
            sheets[(len(G), vp)] += 1
            for g in G:
                spins[tuple((g >> b) & 1 for b in range(1, m))] += 1
                assert (-g) % n in acc.get((T, len(T) - k), ()), "L4"
        tot = sum(len(G) for G in acc.values()); expected = len([1 for T in sets for k in range(1, len(T))]) * h / p
        mn, mx = min(spins.values()), max(spins.values())
        print(f"PASS L1-L4  p={p}: {len(acc)} accident records, {tot} accident sheets (thermal expectation {expected:.0f}); ladder nodes {dict(nodes)};"
              f" (sheets, v_p(N)) -> count {dict(sorted(sheets.items()))}; per-spin-configuration counts between {mn} and {mx}")
