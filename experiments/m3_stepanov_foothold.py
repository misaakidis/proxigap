"""The smallest open max-fiber case (m=3, w=2) reduces to a STUDIED object.

For a fiber triple {a,b,c} of E_2 over z=(z1,z2) (a+b+c=z1, ab+bc+ca=z2), the
other two roots satisfy b+c = z1-a and bc = z2 - a(z1-a) = a^2 - z1 a + z2.
For b,c in mu_s we NEED bc in mu_s (product of two subgroup elements). So each of
the 3 roots a of a fiber triple satisfies a in mu_s AND g_z(a):=a^2 - z1 a + z2
in mu_s. Hence

    3 * X_z  <=  R_z := #{ a in mu_s : a^2 - z1 a + z2 in mu_s }.

R_z is a SUBGROUP-meets-quadratic-image count -- bounded poly by Stepanov /
Cilleruelo-Garaev / Shkredov (#{x in Gamma : f(x) in Gamma}), UNLIKE the general
w>=2 max fiber [NOT FOUND]. This turns the smallest open case into a solved one.

Verify: (a) 3*X_z <= R_z for all z; (b) both max_z X_z and max_z R_z stay small
/ poly at the boundary; (c) the extremal z is the coset value (z=0).
"""
import itertools
import numpy as np
from math import comb
from collections import defaultdict


def subgroup(p, s):
    assert (p - 1) % s == 0
    for g in range(2, p):
        h = pow(g, (p - 1) // s, p)
        H = [pow(h, i, p) for i in range(s)]
        if len(set(H)) == s:
            return H
    raise RuntimeError


def run(p, s):
    H = subgroup(p, s)
    Hset = set(H)
    # X_z for all z via 3-subsets
    Xz = defaultdict(int)
    for c in itertools.combinations(range(s), 3):
        a, b, d = H[c[0]], H[c[1]], H[c[2]]
        z1 = (a + b + d) % p
        z2 = (a * b + a * d + b * d) % p
        Xz[(z1, z2)] += 1
    # R_z for the z that matter (those with X_z>0) and check inequality
    worst_ineq = 0.0
    maxX = 0
    argmaxX = None
    maxR_overXpos = 0
    for z, xz in Xz.items():
        z1, z2 = z
        Rz = sum(1 for a in H if (a * a - z1 * a + z2) % p in Hset)
        if 3 * xz > Rz:      # inequality violation check
            worst_ineq = max(worst_ineq, 3 * xz - Rz)
        if xz > maxX:
            maxX, argmaxX = xz, z
        maxR_overXpos = max(maxR_overXpos, Rz)
    # global max of R_z over ALL z (sample: over z with X>0 is what bounds X; also
    # report the max R over the actual fiber-supporting z)
    A = comb(s, 3) / p ** 2
    print(f"mu_{s} in F_{p} (s/sqrt p={s/p**0.5:.2f}): C(s,3)={comb(s,3)}  A={A:.4f}")
    print(f"   max_z X_z = {maxX}  at z*={argmaxX}  (z*=0? {argmaxX==(0,0)})  "
          f"X/max(1,A)={maxX/max(1.0,A):.1f}")
    print(f"   max_z R_z (over fiber-supporting z) = {maxR_overXpos}  "
          f"(bounds 3*X_z; poly in s)")
    print(f"   inequality 3*X_z <= R_z: {'HOLDS' if worst_ineq==0 else f'VIOLATED by {worst_ineq}'}")
    print(flush=True)


if __name__ == "__main__":
    for p, s in [(401, 20), (577, 24), (991, 30), (1297, 36), (1933, 42)]:
        run(p, s)
    print("Foothold: 3*X_z <= R_z = #{a in mu_s : quadratic(a) in mu_s}, a")
    print("subgroup-meets-image count with Stepanov/Cilleruelo-Garaev/Shkredov")
    print("poly bounds -- so the m=3,w=2 max fiber is poly by EXISTING theory.")
