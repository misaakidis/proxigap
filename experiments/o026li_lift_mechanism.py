"""o026li -- the mechanism of the lift law: the sign of the top quad's product moves the rotation zeros (framework section 163).

Notation (sections 147, 150, 162).  Rotation pencil G(y t) = t^(-2N) P_y(t^4), content mu, kappa = mu - n - E_min, rho = v(G) - mu - 4N =
sum over rotation zeros of (closeness - 4) plus the escape term; the lift term u = excess - skeleton.

Claims.
  (1) [T] u = (kappa - skeleton) + rho on every configuration below (the split of section 147).
  (2) [T] level 64, all 28 Galois orbits of octagon-equality class sets (W = 48, skeleton 44), each with the lift pattern 0 and with one quad point
          lifted (the two values of the quad's sign bit):
          - exactly one of the two signs is the escaped state: residue s (s + 1)^5, one zero at closeness 0 and one below 0, kappa - skeleton = 12,
            rho = -8, u = 4;
          - the other sign is the approaching state: two rotation zeros above closeness 4 (closeness pairs (8, 8), (12, 12), (16, 8), (16, 16),
            (24, 8), (20, 20)), kappa - skeleton = 4, rho = 8t > 0, u = 4 + 8t.
          So the sign of the quad's product toggles a pair of rotation zeros between escaped (to 0 and infinity) and approaching.
  (3) [T] level 128, the peer's separators (section 131): on the lift-dependent W = 80 and W = 72 orbits the approach is unpaired, (40, 8) or
          (48, 8), and the sign bit moves the large zero by one byte (to 32 or 40); on the lift-independent orbits of the same families the zeros do
          not move (escaped (0, -24 / -40), or (8, 8)).
Runtime: about 2 min.
"""
import itertools
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402
from o026km_lagrange_pencil import newton, pencil  # noqa: E402
from o026ky_lift_law import quads  # noqa: E402


def anatomy(C, cfg, Emin, sk):
    n = C.n
    co, Gs = pencil(C, cfg)
    mu = min(v for d, (e, v) in co.items() if v is not None)
    pts, roots = newton(C, cfg, co)
    vG = C.val(Gs[1])
    u = vG - 28 - n - Emin - sk
    kappa, rho = mu - n - Emin, vG - mu - 28
    assert u == (kappa - sk) + rho
    return u, kappa - sk, rho, sorted((x for x in roots if x != 4), reverse=True)


def claim_2():
    n, C = 64, Cyc(64)
    reps = set()
    for cls in itertools.combinations(range(1, n, 4), 7):
        reps.add(min(tuple(sorted((a * k) % n for k in cls)) for a in range(1, n, 4)))
    count, pairs = 0, set()
    for ks in sorted(reps):
        Emin = min(energy(B, n) for B in itertools.combinations(ks, 5))
        sk = (C.val(D5(C, list(ks))) - 40 - 2 * Emin) // 2
        if sk != 44:
            continue
        count += 1
        top = [q for q in quads(list(ks), n) if q[4] == 5 and q[3] >= 3]
        _, (p, q), (r, s), _, _ = top[0]
        states = []
        for flip in (0, 1):
            cfg = [k + (n if (flip and i == p) else 0) for i, k in enumerate(ks)]
            u, ks_, rho, off = anatomy(C, cfg, Emin, sk)
            if len(off) == 2 and 0 in off:
                assert off[1] < 0 and ks_ == 12 and rho == -8 and u == 4
                states.append("escaped")
            else:
                assert len(off) == 2 and min(off) > 4 and ks_ == 4 and rho > 0 and rho % 8 == 0 and u == 4 + rho, (ks, flip, off, u)
                pairs.add(tuple(int(x) for x in off))
                states.append("approaching")
        assert sorted(states) == ["approaching", "escaped"], (ks, states)
    assert count == 28
    assert pairs == {(8, 8), (12, 12), (16, 8), (16, 16), (24, 8), (20, 20)}, pairs
    return count, sorted(pairs)


def claim_3():
    n, C = 128, Cyc(128)
    cases = {"W80 dep": ([1, 65, 17, 81, 21, 25, 29], [(40, 8), (32, 8)]), "W80 non": ([1, 65, 17, 81, 5, 9, 13], None),
             "W72 dep": ([1, 65, 9, 73, 5, 37, 21], [(48, 8), (40, 8)]), "W72 non": ([1, 65, 9, 73, 5, 21, 53], [(8, 8), (8, 8)])}
    out = {}
    for lab, (ks, expect) in cases.items():
        Emin = min(energy(B, n) for B in itertools.combinations(ks, 5))
        offs, us = [], []
        for flip in (0, 1):
            cfg = [k + (n if (flip and i == 0) else 0) for i, k in enumerate(ks)]
            co, Gs = pencil(C, cfg)
            mu = min(v for d, (e, v) in co.items() if v is not None)
            pts, roots = newton(C, cfg, co)
            offs.append(tuple(int(x) for x in sorted((x for x in roots if x != 4), reverse=True)))
            us.append(C.val(Gs[1]))
        if expect is None:
            assert all(o[0] == 0 and o[1] < 0 for o in offs) and us[0] == us[1], (lab, offs)
        else:
            assert offs == expect, (lab, offs)
            assert (us[0] != us[1]) == (offs[0] != offs[1])
        out[lab] = offs
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    c, pairs = claim_2()
    print(f"(1)(2) level 64: on all {c} octagon-equality orbits one quad sign gives escaped zeros (u = 4), the other an approaching pair "
          f"(closeness pairs {pairs}, u = 4 + rho)")
    print(f"(3) level 128 separators: {claim_3()}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
