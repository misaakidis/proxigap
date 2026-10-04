# The shadow as a square: Gbar = Y^2 with Y = sum_{m in M} t^m (M odd residues mod 128, mirror-symmetric); Lucas criterion:
# ord Y = 2 * alpha_min(J), J = {(m-1)/2 : m in M, m < 64}, alpha_min = smallest mask on which an odd number of j in J are constant.
import sys; sys.path.insert(0, '.')
from lucas1 import shadow_parts, red, ordx
def M_of(G):            # exponents of Gbar (mod 256, all = 2 mod 4) -> M = e/2 mod 128
    return {(e // 2) % 128 for e in red(G)}
def J_of(M): return sorted((m - 1) // 2 for m in M if m < 64)
def N(J, alpha): return sum(1 for j in J if (j & alpha) == alpha or (j & alpha) == 0)
def alpha_min(J):
    for a in range(64):
        if N(J, a) % 2: return a
    return None
fold = [1, 17, 33, 49, 5, 37, 9]
print("lift                        | ord Gbar | 4*alpha_min(J) | alpha_min | J")
for flip in [None] + list(range(7)):
    ks = fold[:]
    if flip is not None: ks[flip] = ks[flip] + 64
    q1, q2, P, Pp, G = shadow_parts(ks); M = M_of(G); J = J_of(M); a = alpha_min(J)
    assert M == {(-m) % 128 for m in M}, "mirror"
    lab = "base (even)" if flip is None else f"flip {fold[flip]:3d}"
    print(f"{lab:27s} | {ordx(G):8d} | {4 * a:14d} | {a:3d} = {a:06b} | {J}")
# the generic configuration (w0 = 92 < 128: no x^128 factor): the same criterion with the full J
q1, q2, P, Pp, G = shadow_parts([61, 53, 13, -39, -31, 5, -27]); M = M_of(G); J = J_of(M); a = alpha_min(J)
print(f"generic [61,...]            | {ordx(G):8d} | {4 * a:14d} | {a:3d} = {a:06b} | |J| = {len(J)}")
# balance tables (the proof): for the even and odd lifts, J_0 = J restricted below 16 (the x^128 factor contributes 31 - J_0)
for lab, ks in (("even", fold), ("odd", [1, 17, 33, 49 + 64, 5, 37, 9])):
    q1, q2, P, Pp, G = shadow_parts(ks); J = J_of(M_of(G)); J0 = [j for j in J if j < 16]; J1 = [j for j in J if j >= 16]
    assert sorted(31 - j for j in J0) == J1, "x^128 factor: J = J0 u (31 - J0)"
    print(f"{lab}: J0 = {J0}  (and J1 = 31 - J0 from the factor x^128)")
    rows = []
    for a in range(1, 40):
        rows.append(f"{a:2d}:{N(J, a)}")
    print("   N_J(alpha) for alpha = 1..39 :", " ".join(rows))
    print("   first odd at alpha =", alpha_min(J), "-> ord Gbar =", 4 * alpha_min(J))
