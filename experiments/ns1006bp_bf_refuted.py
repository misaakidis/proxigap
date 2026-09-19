r"""The butterfly inequality (BF) is FALSE.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 91 (and an [X] for notes/THE_TOTAL_DEPTH_LAW_20260918.md section 3 1/2).
(BF):  D(S u U) <= D(S) + D(U) + |S||U|  for the even / odd exponent classes S, U of a pair-free T,  D(T) = sum_{0<j<|T|} v(e_j(T)),  v = the (1 - zeta)-adic valuation.
  F1  the counterexample T = {4,7,8,12,18,26,28,34,47,54} in Z/64: D(T) = 74 > 48 + 8 + 16 = 72; valuations computed twice (division by 1 - zeta, and v_2 of the norm).  (TD) holds: 74 <= Omega = 144.
  F2  exact structure with two odd points x_1, x_2 (|U| = 2):   v(e_j(T)) = min(delta_j, beta + alpha_{j-1}) + [delta_j = beta + alpha_{j-1}],
      alpha_i = v(e_i(S)), beta = v(x_1 + x_2), delta_j = v(a_j - omega a_{j-2}) = v(e_j(S u {+-rho})),  rho^2 = omega = -x_1 x_2   (the antipodal pair on the diameter parallel to the chord x_1 x_2)
  F3  n = 32, |U| = 2: exhaustive up to rotation - no violation.   n = 64: random search for |U| = 2, 3, 4: violations, their size, and (TD)."""
import sys, random, itertools, collections
sys.path.insert(0, 'experiments')
from ns1006g_two_metrics import val, INF
from ns1006ar_parity_grading import mul, mono
def recs(n, T):
    h = n // 2; E = [[1] + [0] * (h - 1)] + [[0] * h for _ in T]
    for i, e in enumerate(T):
        x = mono(h, e)
        for j in range(i + 1, 0, -1): E[j] = [a + b for a, b in zip(E[j], mul(h, E[j - 1], x))]
    return E
def fold(c):
    A, B = c[0::2], c[1::2]; hh = len(A)
    if hh == 1: return [A[0] * A[0] + B[0] * B[0]]
    A2 = mul(hh, A, A); B2 = mul(hh, B, B); eB2 = [-B2[-1]] + B2[:-1]
    return [a - b for a, b in zip(A2, eB2)]
def v2norm(c):
    while len(c) > 1: c = fold(c)
    N = abs(c[0]); v = 0
    while N % 2 == 0: N //= 2; v += 1
    return v
def D(n, T, E=None):
    E = E or recs(n, T); return sum(val(n, E[j]) for j in range(1, len(T)))
def omega(T): return sum(2 ** (((a - b) & -(a - b)).bit_length() - 1) for a, b in itertools.combinations(T, 2))
if __name__ == "__main__":
    n = 64; T = [4, 7, 8, 12, 18, 26, 28, 34, 47, 54]; S = [e for e in T if e % 2 == 0]; U = [e for e in T if e % 2]
    E = recs(n, T); v1 = [val(n, E[j]) for j in range(1, len(T))]; v2 = [v2norm(E[j]) for j in range(1, len(T))]; assert v1 == v2
    print(f"F1  T = {T}: v(e_j) = {v1}, D(T) = {sum(v1)};  D(S) = {D(n, S)}, D(U) = {D(n, U)}, |S||U| = {len(S) * len(U)}:  {sum(v1)} > {D(n, S) + D(n, U) + len(S) * len(U)}  -- (BF) FAILS;   Omega(T) = {omega(T)}: (TD) holds")
    h = n // 2; ES = recs(n, S); al = [val(n, ES[i]) for i in range(len(S) + 1)]; x1, x2 = U
    beta = val(n, [a + b for a, b in zip(mono(h, x1), mono(h, x2))]); om = mono(h, (x1 + x2 + h) % n); de = []
    for j in range(1, len(S) + 2):
        aj = ES[j] if j <= len(S) else [0] * h; aj2 = ES[j - 2] if 0 <= j - 2 <= len(S) else [0] * h
        de.append(val(n, [a - b for a, b in zip(aj, mul(h, om, aj2))]))
    pred = [min(d, beta + al[j]) + (d == beta + al[j]) for j, d in enumerate(de)]
    print(f"F2  alpha = {al}, beta = {beta}, delta = {[d if d < INF else 'inf' for d in de]}:  predicted v(e_j) = {pred}  ==  {v1}: {pred == v1}")
    # F3: n = 32, |U| = 2, exhaustive up to rotation (first odd point = zeta)
    n = 32; h = 16; bad = 0; cnt = 0
    for mS in range(1, 9):
        for Aex in itertools.combinations(range(8), mS):
            for sg in itertools.product((0, 1), repeat=mS):
                S = [2 * (a + 8 * s) for a, s in zip(Aex, sg)]; dS = None
                for b in range(1, 8):
                    for s2 in (0, 1):
                        U = [1, 2 * (b + 8 * s2) + 1]; T = S + U
                        if dS is None: dS = D(n, S) if mS > 1 else 0
                        cnt += 1; bad += D(n, T) > dS + D(n, U) + 2 * mS
    print(f"F3  n = 32, |U| = 2, every pair-free S, U = {{zeta, .}} (all cases up to rotation): {cnt} nodes, violations of (BF): {bad}")
    n = 64; h = 32; rng = random.Random(21)
    for mU in (2, 3, 4):
        viol = collections.Counter(); td = 0; N = 2500
        for _ in range(N):
            mS = rng.randrange(4, 12); S = [2 * (a + 16 * rng.randrange(2)) for a in rng.sample(range(16), mS)]; U = [2 * (a + 16 * rng.randrange(2)) + 1 for a in rng.sample(range(16), mU)]
            T = S + U; dT = D(n, T); ex = dT - (D(n, S) + D(n, U) + mS * mU); td += dT > omega(T)
            if ex > 0: viol[ex] += 1
        print(f"F3  n = 64, |U| = {mU}: {N} random nodes (|S| = 4..11): violations of (BF) by excess: {dict(sorted(viol.items()))};  violations of (TD): {td}")
