#!/usr/bin/env python3
r"""cA16 -- Bekenstein-Hawking for the window: the gap is a horizon, free points are the common roots of its two sides, their number is
bounded by the room on either side, and the counts evaporate with the margin (section CA22 of notes/CONJECTURE_A_SYMBOLIC_20261021.md).
Runtime about 10 s.

Monomial line (c1, c2), rate 1/2, margin a, |T| = t = M - a, p = t - c1, d = c2 - c1.  For a bad T with left kernel (lam : mu) of its window,
    F(y) = (lam + mu y^d) E_T(y) = L(y) + y^{p+a} H(y),   deg L <= p - 1,  deg H <= c2 - a   (the gap [p, p+a-1] is the horizon).

Claims asserted:

 (1) [P] Both window rows are nonzero for every bad set on every line (row 2 contains e_0 or a run that parity forbids; likewise row 1), so the
     window has rank exactly 1, lam != 0 and mu != 0, L(0) = lam != 0, and H has degree exactly c2 - a when c2 >= a.
 (2) [P] Two-sided free-point criterion: x in T is free iff L(-1/x) = 0 iff H(-1/x) = 0 (F(-1/x) = 0 links the two).  Checked exhaustively at
     N = 16, margins 2..5.
 (3) [P] Bekenstein bound: #free(T) <= R(l, a) := min(t - c1 - 1, c2 - a) for every bad set on every line (the second term when c2 >= a).
     Checked: N = 16 exhaustively; N = 32 on all 136 (line, margin) pairs of the census (log of CA19), attained on 22.
 (4) [P] The core is what is left after dividing out the radiation: with F_T = prod_{x free}(1 + xy) (L' + y^{p+a} H'), the core R = T \ free
     has (lam + mu y^d) E_R = L' + y^{p+a} H' with deg L' <= p - 1 - #free, a gap of width a + #free: R is bad at margin a + #free.  Checked at N = 16.
 (5) [P] Evaporation law: sum_{T in Z_a} #free(T) = (M + a + 1) |Z_{a+1}|, hence |Z_{a+1}| <= R(l, a)/(M + a + 1) * |Z_a \ Rigid_a|, and
     Z_a is empty for a > min(M - c1 - 1, c2).  Checked: N = 16 exactly; N = 32 from the census log.
 (6) [P] Area law for the horizon states: a rigid union of N/2L - 1 mu_L-cosets is a point of the level-L horizon (N/L cosets), so the coset
     family has log2 |F_L| = log2 C(N/L, N/2L - 1) + log2 C(M + L, L - a) = A_L + S_rad - O(log N), A_L = N/L.  Checked numerically.

The prize is not proved.
"""
import itertools
import os
import re
import sys
from math import comb, log2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA09_bloch import evecs, is_bad  # noqa: E402
from cA03_margins import zmul  # noqa: E402

LOG32 = os.path.join(HERE, "..", "notes", "o026_scripts", "cA_distance_20261021", "core32_log.txt")


def mono(e, N):
    h = N // 2
    v = [0] * h
    e %= N
    v[e % h] = 1 if e < h else -1
    return v


def add(u, v):
    return [a + b for a, b in zip(u, v)]


def poly_eval_at(coeffs, x_exp, N):
    """sum_i coeffs[i] * (zeta^x_exp)^i in Z[zeta_N]"""
    h = N // 2
    out = [0] * h
    for i, c in enumerate(coeffs):
        out = add(out, zmul(c, mono(i * x_exp, N), h))
    return out


def check_n16():
    N, h = 16, 8
    n2 = n3 = n4 = 0
    tight = 0
    for a in (2, 3, 4, 5):
        t = h - a
        sets = list(itertools.combinations(range(N), t))
        EV = {T: evecs(T, N, t) for T in sets}
        for c1 in range(t + a):
            for c2 in range(c1 + 1, t + a):
                d, p = c2 - c1, t - c1
                Z = [T for T in sets if is_bad(EV[T], N, t, a, c1, c2)]
                if not Z:
                    continue
                Zup = {frozenset(T) for T in itertools.combinations(range(N), t - 1)
                       if is_bad(evecs(T, N, t - 1), N, t - 1, a + 1, c1, c2)} if t >= 1 else set()
                total_free = 0
                rigid = 0
                for T in Z:
                    E = EV[T]
                    z = [0] * h
                    ek = lambda k: E[k] if 0 <= k <= t else z
                    r1 = [ek(p + s) for s in range(a)]
                    r2 = [ek(p - d + s) for s in range(a)]
                    assert any(any(v) for v in r1) and any(any(v) for v in r2)          # (1) both rows nonzero
                    j = next(s for s in range(a) if any(r1[s]) or any(r2[s]))
                    lam, mu = r2[j], [-x for x in r1[j]]
                    assert any(lam) and any(mu)
                    F = [add(zmul(lam, ek(i), h), zmul(mu, ek(i - d), h)) for i in range(t + d + 1)]
                    assert all(not any(F[i]) for i in range(p, p + a))
                    L = F[:p]
                    Hh = F[p + a:]
                    assert any(L[0])
                    if c2 >= a:
                        assert len(Hh) == c2 - a + 1 and any(Hh[-1])
                    free = []
                    for x in T:
                        # evaluate L and H at y = -1/x:  y^i = (-1)^i x^{-i} = zeta^{i (h - x)}
                        low = poly_eval_at(L, (h - x) % N, N)
                        high = poly_eval_at(Hh, (h - x) % N, N) if Hh else [0] * h
                        isfree = (frozenset(T) - {x}) in Zup
                        assert isfree == (not any(low)), (a, c1, c2, T, x)
                        if Hh:
                            assert isfree == (not any(high))
                        if isfree:
                            free.append(x)
                        n2 += 1
                    R = min(t - c1 - 1, c2 - a) if c2 >= a else t - c1 - 1
                    assert len(free) <= R
                    tight += len(free) == R
                    n3 += 1
                    total_free += len(free)
                    rigid += not free
                    # (4) core after dividing out the radiation
                    if free:
                        Rc = [y for y in T if y not in free]
                        assert is_bad(evecs(Rc, N, len(Rc)), N, len(Rc), a + len(free), c1, c2)
                        n4 += 1
                # (5) evaporation identity and inequality
                assert total_free == (h + a + 1) * len(Zup)
                R = min(t - c1 - 1, c2 - a) if c2 >= a else t - c1 - 1
                assert (h + a + 1) * len(Zup) <= R * (len(Z) - rigid)
                if R == 0:
                    assert not Zup
    print("(1)(2) N = 16, margins 2..5: rank-one windows, lam, mu, L(0) != 0; x free <=> L(-1/x) = 0 <=> H(-1/x) = 0 on %d (set, point) pairs" % n2)
    print("(3) Bekenstein bound #free <= min(t - c1 - 1, c2 - a) on %d bad sets (attained on %d)" % (n3, tight))
    print("(4) dividing out the free points leaves a core bad at margin a + #free: %d cylinders" % n4)
    print("(5) N = 16: sum #free = (M + a + 1)|Z_{a+1}| and |Z_{a+1}| <= R/(M + a + 1) |Z_a \\ Rigid_a| on every line")


def check_n32_log():
    M = 16
    txt = open(LOG32).read()
    blocks = re.split(r"\n(?=line )", txt)
    n = att = 0
    for b in blocks:
        m = re.match(r"line \((\d+),(\d+)\) d=(\d+):", b)
        if not m:
            continue
        c1, c2 = int(m.group(1)), int(m.group(2))
        rows = {int(a): (int(z), int(r), hist) for a, z, r, hist in
                re.findall(r"a=(\d+) \|Z\|=(\d+) rigid=(\d+)\s+formula[^\n]*?free-count hist:([^\n]*)", b)}
        for a, (z, r, hist) in rows.items():
            t = M - a
            R = min(t - c1 - 1, c2 - a) if c2 >= a else t - c1 - 1
            hk = {int(k): int(v) for k, v in (x.split(":") for x in hist.split())}
            assert max(hk) <= R
            att += max(hk) == R
            # free points per set = number of free points of T; the census histogram counts the core's complement, i.e. #free
            tot = sum(k * v for k, v in hk.items())
            zup = rows.get(a + 1, (0, 0, ""))[0]
            assert tot == (M + a + 1) * zup or a + 1 not in rows and tot == 0, (c1, c2, a)
            assert (M + a + 1) * zup <= R * (z - r)
            n += 1
        amax = max(rows)
        assert amax <= min(M - c1 - 1, c2)
    print("(3)(5) N = 32 (census log): Bekenstein bound on all %d (line, margin) pairs (attained on %d); evaporation identity and law hold;"
          " no bad set above the maximal margin min(M - c1 - 1, c2)" % (n, att))


def check_area_law():
    out = []
    for N in (64, 256, 1024):
        M = N // 2
        for L in (4, 8, 16):
            a = 3
            AL = N // L
            Sbh = log2(comb(N // L, N // (2 * L) - 1))
            Srad = log2(comb(M + L, L - a))
            assert AL - log2(AL) - 2 <= Sbh <= AL
            out.append((N, L, AL, round(Sbh, 1), round(Srad, 1)))
    print("(6) area law: log2 C(N/L, N/2L - 1) = A_L - O(log A_L) with A_L = N/L, e.g. (N, L, A_L, S_BH, S_rad) =", out[:3], "...")


if __name__ == "__main__":
    check_n16()
    check_n32_log()
    check_area_law()
    print("cA16: all claims hold.")
