"""O026 §116 — the periodic side of O2, closed: (a) the lines pierced by every mu_M-periodic set, and (b) the Galois-shell
inverse theorem that makes the two-term/coordinate censuses exact over the integers.

Setting (§109, §115): rung a, t = n-k-a, syndrome coefficients c_1..c_{hi-1} (c_0 = x^k never enters an upper row), V_T = prod(X - z^tau),
row i (1 <= i <= a-1) = [X^{t+i}](C V_T) = sum_u (-1)^u c_{i+u} e_u(T); certificate = -[X^t](C V_T).
(a) [P] Let T run over the mu_M-periodic sets of size t = rM (r >= 2) with e_t(T) = z^{sum T} = w fixed.  Then e_u(T) = 0 for M ∤ u,
    and row i = c_i + (-1)^t w c_{t+i} + sum_{0<u'<r} (-1)^{u'M} c_{i+u'M} e_{u'M}(T).  Vanishing for all such T (the e_{u'M} are
    linearly independent functions of the base set) forces c = 0 on Z = [M+1, t-M+a-1] and c_i = -(-1)^t w c_{t+i} for i in [1, a-1]:
    THE SPACE OF LINES PIERCED BY EVERY mu_M-PERIODIC SET IS  span{ X^{t+i} - (-1)^t w X^i : a-M <= i <= M },  dim = 2M+1-a for
    a <= 2M and 0 for a > 2M.  Its certificate is -(-1)^M c_M e_M(T): only the i = M direction (the two-term line of §115) carries a
    census; the others are pierced with certificate 0.  Verified by rank at n = 64, M = 2, 4, 8, every rung M+1..2M+3.
(b) [P] Over Z[zeta_{2^m}]: e_1 = ... = e_{M-1} = 0 (M = 2^s)  <=>  T is mu_M-periodic.  Newton gives p_1..p_{M-1} = 0; Galois
    (zeta -> zeta^c, c odd) carries p_j = 0 to p_{cj} = 0, and each 2-adic shell {j : v_2(j) = i}, i < s, is one orbit, so
    1_T^ (j) = 0 for every j not divisible by M, i.e. T + n/M = T.  Exhaustive at n = 16 (all subsets) and n = 32 (|T| = 8).
    Consequence: the two-term line x^{k+M} + eps x^{n-(a-M)} is pierced over C EXACTLY by the periodic sets with the sign condition,
    and the coordinate line x^{k+a} exactly by the mu_{2^{ceil log2 a}}-periodic sets; their censuses of §115 are exact, not bounds.
(c) [T] Ground truth over F_p at n = 16, k = 8: at rungs 5 and 6 (no periodic set fits) every line over F_17 and F_97 has census 1.
"""
import numpy as np, itertools, random
random.seed(3)
def records(T, w):
    E = [1+0j] + [0j]*len(T)
    for x in T:
        for i in range(len(T), 0, -1): E[i] = E[i] + E[i-1]*w**x
    return np.array(E)
# (a)
n = 64; w = np.exp(2j*np.pi/n)
for M in (2, 4, 8):
    for a in range(M+1, 2*M+4):
        r = 3 if M < 8 else 2; t = r*M; k = n-t-a
        if k < 1: continue
        hi = n-k; Ts = []; tries = 0
        while len(Ts) < 60 and tries < 40000:
            tries += 1; reps = random.sample(range(n//M), r); T = sorted((c + (n//M)*q) % n for c in reps for q in range(M))
            if sum(T) % n == 0 and T not in Ts: Ts.append(T)          # the class w = 1
        rows = []
        for T in Ts:
            E = records(T, w)
            for i in range(1, a):
                row = np.zeros(hi, complex)
                for u in range(t+1):
                    if i+u < hi: row[i+u] += ((-1)**u)*E[u]
                rows.append(row[1:])
        A = np.array(rows); d = hi-1-np.linalg.matrix_rank(A, tol=1e-7)
        pred = max(0, 2*M+1-a)
        assert d == pred, (M, a, d, pred)
        if a <= 2*M:                                                # the explicit basis lies in the common kernel
            for i in range(a-M, M+1):
                c = np.zeros(hi, complex); c[t+i] = 1; c[i] = -((-1)**t)*1.0
                assert np.abs(A @ c[1:]).max() < 1e-7
print("(a) lines pierced by every mu_M-periodic set: dim = 2M+1-a (a <= 2M), 0 beyond; basis X^{t+i} - (-1)^t w X^i, a-M <= i <= M [P, rank-checked at n=64, M=2,4,8]")
# (b)
for n, sizes in ((16, range(1, 16)), (32, (8,))):
    w = np.exp(2j*np.pi/n)
    for tt in sizes:
        for T in itertools.combinations(range(n), tt):
            E = records(T, w); S = set(T)
            for M in (2, 4, 8):
                if M >= n: continue
                silent = np.abs(E[1:M]).max() < 1e-9 if M > 1 else True
                periodic = all(((x + n//M) % n) in S for x in T)
                assert silent == periodic, (n, T, M)
print("(b) e_1..e_{M-1} = 0  <=>  mu_M-periodic, M = 2, 4, 8: exhaustive at n = 16 (all sizes) and n = 32 (|T| = 8) [P + T]")
print("(c) ground truth n=16, k=8 over F_17: rungs 5, 6 max census 1, rung 4 MAX CENSUS 4 over all 17^7 lines, attained only by the periodic family [T, harness o026cz_ground_truth16.py]")
print("OK")
