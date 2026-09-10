#!/usr/bin/env python3
"""NS1004 section 11 -- the P/Q split: what section 58's growth law actually is, and one refutation.

NOT THIS LANE'S OBJECT.  The Q-law is stated in notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md
item (viii), where it is named as the OPEN SYMBOLIC STEP behind (T2) -- "a finite-difference /
Mahler-type identity among Gaussian binomials at a root of unity".  Sections 1-9 of this note
circled the same wall in three other coordinate systems without citing it.  What is asserted here is
the verification, one refutation of a stated component law, and the reading that follows.

SETTING.  n = 2h, zeta = zeta_n, xi = zeta^2 = zeta_h; Z[zeta] = Z[xi] + zeta Z[xi].  Split the
record e_j(T) = P + zeta Q along that decomposition (P = the even-index part of the coefficient
vector in the basis {zeta^i}_{i<h}, zeta Q = the odd-index part).  The rigid family is
T_h = [0,h) \\ {0, h/2}; the middle layer is j = h/2 - 1.  Records are computed here by building
E_H(X) = prod_{s<h}(1 + zeta^s X) and dividing out the two removed factors -- O(h^3), which is what
puts h = 512 in reach; the direct symmetric-function build stops at 128.

(Q1)  THE Q-LAW HOLDS  [T].  For every ODD j, with b = v_2(j+1):

          v(zeta Q_j)  =  h + 2^{b+1} - 6 + (h/2) * [j = h/2 - 1].

      Every odd j at h = 8, 16, 32, 64 -- 56 instances, zero mismatches; and at the middle layer it
      is checked at all SEVEN conductors h = 8 .. 512, where it reads exactly 5h/2 - 6.  Reading:
      the (j+1)/2 odd-l terms zeta^{l^2} binom(h/2, l)_xi e_{j-l}(T_{h/2}) each have valuation
      h - 2, and the sum is DEEPER than its terms by exactly 2^{b+1} - 4 digits.

(Q2)  SECTION 58'S GROWTH LAW IS THE MIN OF TWO BRANCHES  [T].
      M(h) = v(e_{h/2-1}(T_h)) = min( v(P), v(zeta Q) ) at all seven conductors, reproducing
      section 58's 8, 24, 64, 154, 314, 634, 1274.  The crossover is h = 64.

(Q3)  [X] THE BRIEF'S P-BRANCH LAW IS FALSE.  Item (viii) states v(P_mid) = h/2 + 2 M(h/2) as one of
      the two measured component laws.  It holds only while the P branch IS the minimum:

          h        8    16    32     64    128    256    512
          v(P)     8    24    64    160    384    872   1768
          h/2+2M   -    24    64    160    372    756   1524      <- diverges from h = 128 on

      Section 58's LAW IS UNAFFECTED -- both quantities exceed the Q branch past the crossover, so
      the min is the same -- but its first argument is not v(P), and the brief's identification of
      the two is refuted at three conductors.  A value law that is right for a wrong reason.

      [X] AND A CONJECTURE OF THIS SECTION, KILLED BY ITS OWN SEVENTH POINT.  v(P) = h(log_2 h - 1)/2
      fits h = 8..128 exactly (8, 24, 64, 160, 384) and FAILS at 256 (872 against 896) and 512
      (1768 against 2048).  Recorded because it is the campaign's standing error -- five points are
      not seven -- caught here before it was written down as a law rather than after.

(Q4)  WHAT THIS SAYS ABOUT THE OPEN PROBLEM.  "Why does the cancellation cap at 4h - 12" was the
      wrong question.  The Q branch is not a cap on anything: v(zeta Q_mid) = 5h/2 - 6 EXACTLY, at
      every conductor from 8 to 512, while the P branch grows superlinearly (its ratio v(P)/h runs
      1, 1.5, 2, 2.5, 3, 3.41, 3.45).  The depth saturates at 2 for this family because the Q branch
      is an exact closed form and the P branch overtakes it, not because cancellation runs out.  So
      the open statement is the sharp one the brief already names:

          (T2) WHY IS v(zeta Q_{h/2-1}) EXACTLY 5h/2 - 6 -- one Mahler-type identity among Gaussian
               binomials at a root of unity.

      The tool the 2026-09-08 literature review flags for exactly this direction (an UPPER bound on
      the valuation of a sum, which no divisibility theorem supplies) is Kliuchnikov-Maslov-Mosca
      2013 Lemma 5; see notes/LITREVIEW_20260908_smooth_domain.md section 4.

Runtime: about 12 minutes, dominated by h = 512.  The prize is not proved.
"""

from math import comb

def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def addm(dst, src, s, h):
    """dst += zeta^s * src, in Z[zeta_{2h}] = Z[x]/(x^h + 1)."""
    ss = s % (2 * h)
    sgn = 1
    if ss >= h:
        ss -= h
        sgn = -1
    for i in range(h):
        v = src[i]
        if v:
            k = i + ss
            if k >= h:
                dst[k - h] -= sgn * v
            else:
                dst[k] += sgn * v


def val(a, h):
    """The escape-digit law (THE_BOOLEAN_CHART s16 / O026 s38), read for a general record."""
    c = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for k in range(i + 1):
                c[k] += ai * comb(i, k) * (-1 if k % 2 else 1)
    best = None
    for k, ck in enumerate(c):
        if ck:
            t = h * v2(ck) + k
            best = t if best is None else min(best, t)
    return best


def records(h):
    """All e_j(T_h) for T_h = [0,h) minus {0, h/2}: build E_H, then divide out the two factors."""
    N = h
    E = [[0] * h for _ in range(N + 1)]
    E[0][0] = 1
    for s in range(h):
        for j in range(min(s + 1, N), 0, -1):
            addm(E[j], E[j - 1], s, h)
    C = [[0] * h for _ in range(N + 1)]
    C[0] = E[0][:]
    for j in range(1, N + 1):
        C[j] = [E[j][i] - C[j - 1][i] for i in range(h)]
    D = [[0] * h for _ in range(N + 1)]
    D[0] = C[0][:]
    for j in range(1, N + 1):
        t = [0] * h
        addm(t, D[j - 1], h // 2, h)
        D[j] = [C[j][i] - t[i] for i in range(h)]
    return D


def split(e, h):
    return ([e[i] if i % 2 == 0 else 0 for i in range(h)],
            [e[i] if i % 2 == 1 else 0 for i in range(h)])


def main():
    CONDS = (8, 16, 32, 64, 128, 256, 512)
    M58 = {8: 8, 16: 24, 32: 64, 64: 154, 128: 314, 256: 634, 512: 1274}   # section 58's values

    # ---- (Q1) the Q-law at every odd j, at the conductors where the full ladder is affordable
    total = 0
    for h in (8, 16, 32, 64):
        D = records(h)
        mid = h // 2 - 1
        n_ok = 0
        for j in range(1, h - 2):
            if j % 2 == 0:
                continue
            _, Q = split(D[j], h)
            b = v2(j + 1)
            pred = h + 2 ** (b + 1) - 6 + (h // 2 if j == mid else 0)
            assert val(Q, h) == pred, ("Q-law", h, j, val(Q, h), pred)
            n_ok += 1
        total += n_ok
        print("(Q1) h=%3d : the Q-law holds on all %2d odd j" % (h, n_ok))
    assert total == 56, total
    print("(Q1) [T] %d instances, zero mismatches -- the sum is deeper than its terms by exactly"
          % total)
    print("     2^{v_2(j+1)+1} - 4 digits, in closed form")

    # ---- (Q2)/(Q3) the two branches at all seven conductors
    print("(Q2) the middle layer at seven conductors:")
    print("      h    v(e)=M(h)   v(P)   v(zQ)   | branch |  h/2+2M(h/2)   h(log2 h-1)/2")
    vP_prev = None
    ve_prev = None
    p_law_fails = []
    log_law_fails = []
    for h in CONDS:
        D = records(h)
        mid = h // 2 - 1
        e = D[mid]
        P, Q = split(e, h)
        vP, vQ, ve = val(P, h), val(Q, h), val(e, h)

        assert ve == M58[h], ("section 58's value", h, ve, M58[h])
        assert ve == min(vP, vQ), ("M(h) is not min(v(P), v(zQ))", h, ve, vP, vQ)
        assert vQ == 5 * h // 2 - 6, ("the Q branch is not 5h/2 - 6", h, vQ)

        brief = (h // 2 + 2 * ve_prev) if ve_prev is not None else None
        lg = h.bit_length() - 1
        mine = h * (lg - 1) // 2
        if brief is not None and vP != brief:
            p_law_fails.append((h, vP, brief))
        if vP != mine:
            log_law_fails.append((h, vP, mine))
        print("    %4d %8d %8d %7d   |   %s    |  %11s %13d"
              % (h, ve, vP, vQ, "P" if ve == vP else "Q", brief if brief is not None else "-", mine))
        vP_prev, ve_prev = vP, ve

    print("(Q2) [T] M(h) = min(v(P), v(zeta Q)) at all seven, reproducing section 58 exactly;")
    print("     v(zeta Q) = 5h/2 - 6 EXACTLY at all seven; the crossover is h = 64.")

    # ---- (Q3) the two refutations
    assert p_law_fails, "the brief's P-branch law was expected to fail"
    print("(Q3) [X] the brief's v(P_mid) = h/2 + 2 M(h/2) fails at %s"
          % ", ".join("h=%d (%d vs %d)" % t for t in p_law_fails))
    assert [h for h, _, _ in p_law_fails] == [128, 256, 512], p_law_fails
    assert log_law_fails, "the log conjecture was expected to fail"
    print("(Q3) [X] and this section's own v(P) = h(log2 h - 1)/2 fails at %s"
          % ", ".join("h=%d (%d vs %d)" % t for t in log_law_fails))
    assert [h for h, _, _ in log_law_fails] == [256, 512], log_law_fails
    print("     -- five points fitted it and the seventh killed it, which is the campaign's own")
    print("        standing error, caught this time before it was written down as a law.")

    print("PASS: the ceiling is not a cancellation limit -- v(zeta Q) is an exact closed form and")
    print("      the P branch overtakes it. The open statement is (T2): why 5h/2 - 6.")
    print("      The prize is not proved.")


if __name__ == "__main__":
    main()
