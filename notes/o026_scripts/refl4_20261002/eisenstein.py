# The Eisenstein form of the horizon field: O_L = Z_2[c_n], c_n a root of V_N(c) = c^N - N c^(N-2) + ... + 2 (N = n/8, Eisenstein at 2),
# so c_n is a uniformizer and c_n^N = -2 - 4 u_1 c_n^(N/2) - 8(...) - ...  (the dyadic cascade: fold, half-fold, quarter-folds).
# Horizon value Z = P_k(c_n) with P_k in Z[c] unfolded (degree ~ 14 N); reduce P_k mod V_N to the power basis sum_{j<N} p_j c^j and check
#   v_L(Z) = min_j (j + N v_2(p_j))   (Newton polygon in the uniformizer, no ties),
#   p_j = P_j - 2 P_{j+N} (mod 4)       (two bands fold with weight -2),
#   p_j = sum_l (-2)^l P_{j+lN} - 4 u_1 P_{j+N-N/2}... (mod 8: the half-fold term) -- checked as: reduction mod (8, V_N) equals reduction mod (8, c^N + 2 + 4 u1 c^(N/2)).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shadow import build, val_level
from periods import integer_part, v2

def V(N):                                   # Lucas/Dickson V_N(c) as list of coefficients, index = degree
    a, b = [2], [0, 1]                      # V_0 = 2, V_1 = c
    for _ in range(N - 1):
        c = [0] + b                          # c * V_k
        for i, x in enumerate(a): c[i] -= x
        a, b = b, c
    return b if N >= 1 else a

def polmod(P, M):                            # P mod M (M monic), integer coefficients, lists index = degree
    P = P[:]
    dM = len(M) - 1
    for d in range(len(P) - 1, dM - 1, -1):
        q = P[d]
        if q:
            for i, x in enumerate(M): P[d - dM + i] -= q * x
    return P[:dM]

def Pk_unfolded(f):                          # P_k(c) = sum_j g_{4j+2} (1 + sum_{i<=j} V_i(c)),  f = sum_{e>0} g_e (t^e - t^-e)
    g = {e: c for e, c in f.items() if e > 0}
    J = max(g) // 4
    P = [0] * (J + 1)
    Vs = [V(i) for i in range(J + 1)]
    for e, ge in g.items():
        j = (e - 2) // 4
        P[0] += ge
        for i in range(1, j + 1):
            for d, x in enumerate(Vs[i]): P[d] += ge * x
    return P

def analyse(ks, n):
    N = n // 8
    Q1, Q2, G = build(ks)
    f = integer_part(G)
    P = Pk_unfolded(f)
    VN = V(N)
    p = polmod(P, VN)
    Gpp = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    v = val_level(Gpp, n); vL = (v - 4) // 8
    newton = min(j + N * v2(p[j]) for j in range(N))
    # two-band law mod 4
    Pp = P + [0] * (3 * N)
    two_band_ok = all((p[j] - (Pp[j] - 2 * Pp[j + N])) % 4 == 0 for j in range(N))
    # mod 8: V_N = c^N + 2 + u c^(N/2) + (multiples of 8)?  check the coefficient pattern
    v2s = [v2(x) if x else None for x in VN]
    small = {d: VN[d] % 8 for d in range(N) if VN[d] % 8}
    # Eisenstein check: all non-leading coefficients even, constant term 2 mod 4
    eis = all(VN[d] % 2 == 0 for d in range(N)) and VN[0] % 4 == 2
    return dict(N=N, degP=len(P) - 1, v=v, vL=vL, newton=newton, ok=(vL == newton), p=p, two_band_ok=two_band_ok,
                VN_mod8_nonzero=small, eis=eis)

if __name__ == "__main__":
    n = 64
    print("V_8(c) =", V(8), " V_16(c) =", V(16))
    for name, ks in [("centred", [1, 17, 33, -15, 9, 5, 37]), ("uncentred", [1, 17, 33, 49, 9, 5, 37]),
                     ("regime 3", [-63, -59, -55, -31, -27, -15, 17]), ("control", [61, 53, 13, -39, -31, 5, -27]),
                     ("nine pairs", [1, 5, 9, 13, 17, 21, 25, 29, 33])]:
        r = analyse(ks, n)
        print(name, ks, f"deg P_k = {r['degP']} = {r['degP']/r['N']:.1f} N; v = {r['v']}, v_L = {r['vL']}, Newton min_j(j + N v2 p_j) = {r['newton']} ok={r['ok']}; "
              f"two-band law mod 4: {r['two_band_ok']}; V_N mod 8 nonzero coefficients {r['VN_mod8_nonzero']} Eisenstein {r['eis']}")
        print("   p_j =", r["p"], " v2 =", [v2(x) if x else None for x in r["p"]], flush=True)
    # horizon 128 one configuration
    n = 128
    ks = [1, 5, 9, 13, 17, 21, 25, -99]
    ks = [((k + n) % (2 * n)) - n for k in [1, 29, 57, 85, 101, 117, 125]]
    r = analyse(ks, n)
    print("n=128", ks, f"deg P_k = {r['degP']}; v = {r['v']}, v_L = {r['vL']}, Newton = {r['newton']} ok={r['ok']}; two-band {r['two_band_ok']}; V_16 mod 8: {r['VN_mod8_nonzero']}")
    print("   v2(p_j) =", [v2(x) if x else None for x in r["p"]])
