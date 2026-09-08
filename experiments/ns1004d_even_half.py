#!/usr/bin/env python3
"""NS1004 section 5 -- the even half IS (K1), and two documented dead ends.

THE EQUIVALENCE.
  (E-fwd) [P]  depth >= 1  =>  the minimiser count of (CE) is EVEN.
        Proof: by section 4's (P1), an odd count gives v(e_j(T)) = v_0, and the i = j term of
        (CE) is e_j(S)*h_0 = e_j(S) with v(e_j(S)) < h, so v_0 < h and the depth is 0.  QED
  (E-rev) [M]  every even-count record measured has depth >= 1.
        Exhaustive at h = 8, 16, 32 over |W| <= 3.
  Hence, since (K1) asserts v(e_j(T)) < infinity while every odd-count record already has
  v = v_0 < h:  (K1) <=> the digit stream terminates in the even cases.  THE EVEN HALF IS NOT A
  RESIDUE LEFT OVER BY THE PARITY ROUTE -- IT IS THE KEYSTONE.

DEAD END (a): (P1) DOES NOT ITERATE.
  Writing the minimal terms as c_i = pi^{v_0} u_i with u_i = 1 mod pi,
      x = pi^{v_0} (N + sum_i (u_i - 1)) + (higher terms).
  The integer N re-enters through v(N) = h * v_2(N), because v(2) = h.  So the second order mixes
  a level-1 term with a level-h term, and beyond the first digit the sum has CARRIES.  The carry
  law is NS1003 sections 55-56, and section 57 already showed the tower does not stop at rung 1
  ((K1+) is false).  There is no clean second parity criterion; the first digit is all this
  argument reaches.  Not asserted here -- recorded so the route is not re-walked.

DEAD END (b): THE v_2(N) BOUND IS TRUE AND USELESS.  [M]
  The same decomposition suggests v(x) <= v_0 + h*v_2(N).  It holds in every case measured -- and
  it is loose by a factor of 3 to 6, and v_2(N) is not bounded, so even a tight version would cap
  the depth at v_2(N) rather than at 2.  It cannot yield (Theta1).  The slack table is asserted
  below so the looseness is on record as a number, not an adjective.

THREE INDEPENDENT CONFIRMATIONS THAT THIS IS THE WALL.
  NS1003 section 74: on the OTHER route (the Frobenius identity) the convolution's minimal terms
    ALWAYS tie -- "the second layer is cancellation, not a leading term"; the two-lemma shape is
    withdrawn.  Same phenomenon, opposite direction.
  NS1003 section 29(e): no argument factoring through reduction mod 2 can prove section 99
    (4 fold-injective counterexamples at n = 16, 564 at n = 32).
  NS1003 section 75: both chains rest on (K1); THE_PROOF's descent covers only the
    coordinate-section lines.  Its terminal, (K1) at conductor 256 with |U| <= 128, is finite only
    in name: the fold-injective sets there are the ternary vectors of {0,+-1}^128, 3^128 = 2^203.

Runtime: about 4 minutes.  The prize is not proved, and nothing here is progress toward proving
it beyond mapping the obstruction exactly.
"""

from itertools import combinations
from math import comb
from collections import defaultdict


def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def mul(a, b, h):
    r = [0] * (2 * h - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[i + j] += ai * bj
    out = r[:h]
    for i in range(h, 2 * h - 1):
        out[i - h] -= r[i]
    return out


def val(a, h):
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


def _mono(s, h):
    m = [0] * h
    ss = s % (2 * h)
    sgn = 1
    if ss >= h:
        ss -= h
        sgn = -1
    m[ss] = sgn
    return m


def esym(exps, h):
    e = [[0] * h for _ in range(len(exps) + 1)]
    e[0][0] = 1
    for s in exps:
        mono = _mono(s, h)
        for j in range(len(exps), 0, -1):
            t = mul(e[j - 1], mono, h)
            e[j] = [e[j][i] + t[i] for i in range(h)]
    return e


def hsym(exps, mmax, h):
    H = [[0] * h for _ in range(mmax + 1)]
    H[0][0] = 1
    for s in exps:
        mono = _mono(s, h)
        new = [r[:] for r in H]
        for d in range(1, mmax + 1):
            t = mul(new[d - 1], mono, h)
            new[d] = [new[d][i] + t[i] for i in range(h)]
        H = new
    return H


def main():
    total_even = 0
    slack = defaultdict(list)          # v_2(N) -> observed excess v - v_0
    census = {}

    for h in (8, 16, 32):
        Hs = list(range(h))
        E = esym(Hs, h)
        A = [val(E[i], h) for i in range(h + 1)]
        n_even = n_even_deep = 0
        for w in (1, 2, 3):
            for W in combinations(range(h), w):
                Hm = hsym(list(W), h, h)
                phi = [val(Hm[m], h) for m in range(h + 1)]
                T = [s for s in Hs if s not in W]
                ET = esym(T, h)
                for j in range(1, len(T)):
                    cand = [A[i] + phi[j - i] for i in range(j + 1)
                            if A[i] is not None and phi[j - i] is not None]
                    if not cand:
                        continue
                    v0 = min(cand)
                    N = sum(1 for c in cand if c == v0)
                    a = val(ET[j], h)

                    # (E-fwd) [P]: depth >= 1 forces an even count
                    if a is not None and a >= h:
                        assert N % 2 == 0, ("E-fwd", h, W, j, N, a)

                    if N % 2 == 0:
                        n_even += 1
                        # (E-rev) [M]: every even-count record measured has depth >= 1
                        if a is not None and a >= h:
                            n_even_deep += 1
                        # dead end (b): the v_2(N) bound, and its slack
                        if a is not None:
                            assert a - v0 <= h * v2(N), ("v2(N) bound", h, W, j, N, v0, a)
                            slack[v2(N)].append((a - v0, h * v2(N)))
        census[h] = (n_even, n_even_deep)
        total_even += n_even
        print("  h=%2d : %d even-count records, %d of them depth >= 1 (%s)"
              % (h, n_even, n_even_deep,
                 "all" if n_even == n_even_deep else "NOT ALL -- (E-rev) would be refuted"))

    # (E-fwd) is asserted above; (E-rev) is measured
    assert all(a == b for a, b in census.values()), census
    assert total_even == 924, total_even          # matches section 4's count
    print("(E-fwd) [P] depth >= 1 => even count: asserted on every record, no exceptions")
    print("(E-rev) [M] every one of the %d even-count records has depth >= 1" % total_even)

    print("dead end (b) [M] -- the v_2(N) bound v <= v_0 + h*v_2(N) holds, and its slack:")
    for k in sorted(slack):
        obs = max(x for x, _ in slack[k])
        bound = max(b for _, b in slack[k])
        print("    v_2(N) = %d : %5d records, worst excess %3d against bound %3d  (loose %.1fx)"
              % (k, len(slack[k]), obs, bound, bound / obs if obs else float('inf')))

    print("PASS: the even half is (K1) -- depth >= 1 iff the count is even, so what remains is the")
    print("      whole keystone, not a residue. The prize is not proved.")


if __name__ == "__main__":
    main()
