"""Set up the Stepanov attack: reduce the w=2 max fiber to a Dickson-polynomial
value count on the subgroup.

Fixing the k=m-2 free roots F, the two determined roots r,r' are the roots of
Q(t)=t^2 - B t + C, with (Newton, e_j(all)=z_j):
    B = r+r' = z1 - e1(F),   C = r r' = z2 - e2(F) - e1(F)*B.
"Q splits into mu_s"  <=>  r,r' in mu_s  <=>  r^s = r'^s = 1
   <=>  r^s + r'^s = 2  AND  (r r')^s = 1
   <=>  D_s(B,C) = 2  AND  C^s = 1,
where D_s is the Dickson polynomial (r^s+r'^s as a poly in B=r+r', C=rr'),
computed by the recurrence q_0=2, q_1=B, q_n = B q_{n-1} - C q_{n-2}.

So  X_z = (1/w!·...) #{ free F in mu_s^k : D_s(B(F),C(F))=2 and C(F)^s=1 }.
The count is #mu_s-points on the HIGH-DEGREE (deg ~ s) Dickson hypersurface --
the Stepanov-amenable object. This script VERIFIES the reduction is exact.
"""
import itertools
from math import comb


def subgroup(p, s):
    for g in range(2, p):
        h = pow(g, (p - 1) // s, p)
        H = [pow(h, i, p) for i in range(s)]
        if len(set(H)) == s:
            return H
    raise RuntimeError


def dickson_qs(B, C, s, p):
    """q_s = r^s + r'^s where r+r'=B, r r'=C, via the recurrence."""
    q0, q1 = 2 % p, B % p
    if s == 0:
        return q0
    for _ in range(2, s + 1):
        q0, q1 = q1, (B * q1 - C * q0) % p
    return q1


def e1e2(F, p):
    e1 = sum(F) % p
    e2 = sum(F[i] * F[j] for i in range(len(F)) for j in range(i + 1, len(F))) % p
    return e1, e2


def run(p, s, m):
    H = subgroup(p, s)
    Hset = set(H)
    k = m - 2
    # direct fibers
    from collections import defaultdict
    Xz = defaultdict(int)
    for M in itertools.combinations(H, m):
        e1 = sum(M) % p
        e2 = sum(M[i] * M[j] for i in range(m) for j in range(i + 1, m)) % p
        Xz[(e1, e2)] += 1
    # pick a few z (including the max) and verify via Dickson count
    zs = sorted(Xz, key=lambda z: -Xz[z])[:4]
    allok = True
    for z in zs:
        z1, z2 = z
        cnt = 0
        for F in itertools.combinations(H, k):        # distinct free roots in mu_s
            e1F, e2F = e1e2(F, p)
            B = (z1 - e1F) % p
            C = (z2 - e2F - e1F * B) % p
            if pow(C, s, p) == 1 and dickson_qs(B, C, s, p) == 2 % p:
                # the two determined roots must also be DISTINCT from F and each
                # other and actually lie in mu_s; the Dickson conditions give
                # r,r' in mu_s; count free tuples, then each fiber m-set arises
                # from choosing which k of its m roots are "free": C(m,k) ways,
                # but the determined pair must be disjoint from F. Count raw here
                # and compare to Xz[z]*C(m,k)-corrections empirically.
                # verify roots really in mu_s and disjoint:
                # roots of t^2-Bt+C:
                disc = (B * B - 4 * C) % p
                # find r by trial (small s): r in H with r^2 - B r + C = 0
                roots = [r for r in H if (r * r - B * r + C) % p == 0]
                if len(set(roots)) == 2 and not (set(roots) & set(F)):
                    cnt += 1
        # each m-set with E_2=z is counted C(m,2) times (choose which 2 are the
        # determined pair) among ordered? Here F is an unordered k-set and the
        # pair is unordered, so each fiber m-set -> #{ways to split into (free k-set,
        # determined 2-set)} = C(m,2) if all splits valid. Compare:
        predicted = Xz[z] * comb(m, 2)
        ok = (cnt == predicted)
        allok = allok and ok
        print(f"  z={z}: X_z={Xz[z]}  Dickson-count={cnt}  "
              f"X_z*C(m,2)={predicted}  {'OK' if ok else 'MISMATCH'}")
    print(f"  => reduction exact: {allok}")
    print(flush=True)


if __name__ == "__main__":
    for p, s, m in [(41, 20, 3), (41, 20, 4), (61, 30, 3), (61, 30, 4)]:
        print(f"=== mu_{s} in F_{p}, m={m} (w=2, k={m-2}) ===")
        run(p, s, m)
    print("If exact: X_z <-> #mu_s-points on {D_s(B(F),C(F))=2, C(F)^s=1}, the")
    print("Dickson value-set on the subgroup = the Stepanov target for w=2.")
