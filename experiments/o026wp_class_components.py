"""o026wp: the knife-edge residue at BLS12-381 as a class-group statement (notes/CONDITIONAL_THEOREM_20261022.md 9.11).

Setting.  K_s = Q(zeta_{2^s}), G_s = (Z/2^s)^* = <-1> x <5>.  For an odd prime l exactly dividing h^-(K_s), Cl(K_s)[l] = F_l with G_s
acting through a character psi_l; by Stickelberger / Mazur-Wiles it is the unique odd psi with B_{1,psi^{-1}} = 0 mod l, where
B_{1,psi} = (1/2^s) sum_{a odd < 2^s} psi(a) a.  The window ideal is a_W = p^{theta_W}, theta_W = sum_{k in W} sigma_k^{-1}
(p_k = sigma_k^{-1}(p) = (r, zeta - a^k)), so theta_W acts on Cl(K_s)[l] by c_l(W) = sum_{k in W} psi_l^{-1}(k) mod l.

Claims.
  1. [T] Components.  h^-(K_6) = 17, h^-(K_7) = 17 * 21121, h^-(K_8) = 17 * 21121 * 29102880226241 (the last factor prime, = 1 mod 64);
     for each (s, l) exactly one odd psi has B_{1,psi^{-1}} = 0 mod l.  Asserted.
  2. [T] The prize window W = {1, 3, 5, 7} has c_17 = 9, c_21121 = 18729, c_c3 = 8619613113108, all nonzero: theta_W acts
     invertibly on all three components, so theta_W is not in Ann(Cl^-) (hence not in the minus Stickelberger ideal), and a_W is
     principal only if the prime above r has trivial class in the corresponding component (section 9.11 lift).  Asserted.
  3. [T] Coverage of the all-window form (U) at conductor 512: of the C(256,4) = 174 792 640 windows, 10 285 568 have c_17 = 0,
     504 064 have c_21121 = 0, 132 224 have both, 32 320 have all three zero; the 32 320 split by stabiliser in G_9 as
     16 128 (trivial; one antipodal pair and one -257 pair), 8 064 (<-1>), 8 064 (<-257>), 64 (Klein {+-1, +-257}).  Asserted.
  4. [T] 9-sets of odd residues mod 1024 (the rung-10 instance of 9.8): 5.88 % have c_17 = 0.  Asserted to 1e-4.

Runtime: about 40 s (the window enumeration).
"""
import math
from collections import Counter, defaultdict
import numpy as np

R_BLS = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
C3 = 29102880226241


def primitive_root(l):
    phi, fac, m, q = l - 1, [], l - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    return next(g for g in range(2, l) if all(pow(g, phi // q, l) != 1 for q in fac))


def is_prime(n):
    if n < 4:
        return n in (2, 3)
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def action_character(s, l):
    """Return psi_inv(a) = psi_l^{-1}(a) for the unique odd psi with B_{1,psi^{-1}} = 0 mod l."""
    N = 2 ** s
    order5 = N // 4
    log5, x = {}, 1
    for i in range(order5):
        log5[x] = (0, i)
        log5[(-x) % N] = (1, i)
        x = x * 5 % N
    z = pow(primitive_root(l), (l - 1) // order5, l)
    invN = pow(N, -1, l)
    hits = []
    for j in range(order5):
        def psi(a, j=j):
            e, i = log5[a % N]
            return (-1) ** e * pow(z, i * j, l) % l
        if invN * sum(pow(psi(a), -1, l) * a for a in range(1, N, 2)) % l == 0:
            hits.append(j)
    assert len(hits) == 1, (s, l, hits)
    j = hits[0]

    def psi_inv(a):
        e, i = log5[a % N]
        return (-1) ** e * pow(z, -i * j, l) % l
    return psi_inv


def main():
    assert is_prime(C3) and C3 % 64 == 1 and 10449592865393414737 == 17 * 21121 * C3
    p17, p21, pc3 = action_character(6, 17), action_character(7, 21121), action_character(8, C3)
    W = (1, 3, 5, 7)
    c = [sum(f(k) for k in W) % l for f, l in ((p17, 17), (p21, 21121), (pc3, C3))]
    assert c == [9, 18729, 8619613113108], c
    # 3. coverage at conductor 512
    res = list(range(1, 512, 2))
    v1, v2, v3 = [p17(k) for k in res], [p21(k) for k in res], [pc3(k) for k in res]
    S = np.zeros((5, 17, 21121), dtype=object)
    S[0, 0, 0] = 1
    for a, b in zip(v1, v2):
        for t in range(4, 0, -1):
            S[t] += np.roll(np.roll(S[t - 1], a, axis=0), b, axis=1)
    z17, z21, zboth = int(S[4, 0, :].sum()), int(S[4, :, 0].sum()), int(S[4, 0, 0])
    assert (z17, z21, zboth) == (10285568, 504064, 132224), (z17, z21, zboth)
    buckets = defaultdict(list)
    n = len(res)
    for i in range(n):
        for j in range(i + 1, n):
            buckets[((v1[i] + v1[j]) % 17, (v2[i] + v2[j]) % 21121)].append((i, j))
    found = set()
    for (s1, s2), plist in buckets.items():
        tgt = ((-s1) % 17, (-s2) % 21121)
        for (i, j) in plist:
            for (k, l) in buckets.get(tgt, ()):
                if k not in (i, j) and l not in (i, j):
                    found.add(tuple(sorted((i, j, k, l))))
    assert len(found) == zboth
    triple = [Wd for Wd in found if sum(v3[i] for i in Wd) % C3 == 0]
    assert len(triple) == 32320, len(triple)

    def stab(Wd):
        ks = set(res[i] for i in Wd)
        return tuple(sorted(u for u in range(3, 512, 2) if all(u * k % 512 in ks for k in ks)))
    cnt = Counter(stab(Wd) for Wd in triple)
    assert cnt[()] == 16128 and cnt[(511,)] == 8064 and cnt[(255,)] == 8064 and cnt[(255, 257, 511)] == 64, cnt
    # 4. 9-sets at conductor 1024, 17-component
    w = [p17(k) for k in range(1, 1024, 2)]
    T = np.zeros((10, 17), dtype=object)
    T[0, 0] = 1
    for a in w:
        for t in range(9, 0, -1):
            T[t] += np.roll(T[t - 1], a)
    frac9 = int(T[9, 0]) / math.comb(512, 9)
    assert abs(frac9 - 0.0588) < 1e-4, frac9
    print("c_l(W) for W = {1,3,5,7}:", dict(zip((17, 21121, C3), c)))
    print("conductor 512 windows: c17=0:", z17, "c21121=0:", z21, "both:", zboth, "all three:", len(triple), "stabilisers:", dict(cnt))
    print("9-sets mod 1024 with c17 = 0: %.4f" % frac9)
    print("o026wp: class-group components and window coverage verified; the class of (r, zeta_64 - a^8) is the lane's item 15")


if __name__ == "__main__":
    main()
