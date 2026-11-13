#!/usr/bin/env python3
"""Audit for section 31 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

A sound calculus for the zeros of Fourier minors of 2-power order,
M_N(T,B) = det(zeta^(t b)), t in T, b in B, zeta of order N = 2^m.

Rules (each proved in the note, each valid in every field of odd
characteristic containing zeta, in particular at every split prime):

  (H) Hall.  There is no transversal bijection T -> B (see 7 below).  A
      necessary condition for one, at each level r, is a 0/1 matrix whose
      row sums are the class sizes of T modulo 2^(m-r) and whose column
      sums are the class sizes of B modulo 2^r (Gale-Ryser); hall_fail
      tests that weaker, level-by-level condition.
  (R) Reduction.  After translating 0 into T and B, divide out the common
      powers of 2: the minor equals a minor at conductor N / 2^(alpha+beta).
  (S) Symmetry.  Some (u,a,c) has uT+a = T and u^(-1)B+c = B, and the sign
      of the two permutations differs from zeta^(s a c + u c sum(T) +
      a u^(-1) sum(B)).
  (E) Expansion.  In one butterfly stage, on the row side or on the column
      side, every term has a factor already certified to be zero.
  (O) Orbit cancellation.  In one butterfly stage the remaining terms,
      grouped by the symmetry classes of their two factors, cancel inside
      every group.

Claims asserted here (exact integer arithmetic in Z[zeta], no tolerances):

  1. Soundness and completeness in range: for every pair (T,B), both
     containing 0, at N=8 sizes 2,3,4 and N=16 sizes 2,3,4, the minor is
     zero if and only if it is certified.  Zero counts 5, 45, 149 and
     17, 945, 18977.
  2. The zeros with a live routing (32 at N=8 size 4; 1152 at N=16 size 4)
     are all symmetry zeros after rule (R); none needs rule (E).
  3. Worked symmetry zero: N=8, T=(0,1,2,5), B=(0,1,3,4), (u,a,c)=(3,2,0).
  4. Rule (H) is strictly stronger than the class-size condition: N=16,
     T=B=(0,4,8,1,5,9,2) passes the class-size condition at every level,
     fails Gale-Ryser at level 2, and the minor is zero.
  5. Rule (E) is needed from size 5: N=16, T=(0,1,2,4,10), and every B
     containing 0: all zeros are certified; some need (E).

  6. The one-stage expansion identity behind (E) and (O), on 400 random
     minors.
  7. Transversal expansion (the Lindstrom-Gessel-Viennot form): the minor
     equals the sum of sign(pi) zeta^(sum t pi(t)) over the bijections
     pi: T -> B with (t-t')(pi t - pi t') nonzero modulo N for all pairs.
     Checked on every pair of the censuses in 1 and on 600 random minors up
     to N=32; the number of such bijections is even, is invariant under
     independent affine maps of rows and columns, and in the censuses of 1
     it is zero exactly when (H) holds; every other zero there has 16.
  8. Gale-Ryser at every level is not sufficient for a transversal: N=16,
     T=(0,1,2,4,9), B=(0,1,2,8,10).

Longer scratch runs, by experiments/binary_carry_kernel_symmetry_census.c
(zero test modulo four split primes of about 31 bits, which is exact
because their product exceeds the norm bound s^(sN/4)), followed by this
file with --dump:  see the totals quoted in the note.

Runtime: about three minutes.  Usage:
    python3 experiments/binary_carry_kernel_symmetry_audit.py
    python3 experiments/binary_carry_kernel_symmetry_audit.py --dump N FILE
"""
import sys
from functools import lru_cache
from itertools import combinations, permutations


def sgn(seq):
    inv = sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq))
              if seq[i] > seq[j])
    return -1 if inv & 1 else 1


def v2(x):
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def class_size_ok(N, T, B):
    """First-level condition of section 25."""
    m = N.bit_length() - 1
    for r in range(m + 1):
        R, C = 1 << (m - r), 1 << r
        rs, cs = {}, {}
        for t in T:
            rs[t % R] = rs.get(t % R, 0) + 1
        for b in B:
            cs[b % C] = cs.get(b % C, 0) + 1
        if max(rs.values()) > len(cs) or max(cs.values()) > len(rs):
            return False
    return True


def hall_fail(N, T, B):
    """Gale-Ryser infeasible at some level; returns the level, else None."""
    m = N.bit_length() - 1
    for r in range(m + 1):
        R, C = 1 << (m - r), 1 << r
        rs, cs = {}, {}
        for t in T:
            rs[t % R] = rs.get(t % R, 0) + 1
        for b in B:
            cs[b % C] = cs.get(b % C, 0) + 1
        if max(rs.values()) > len(cs):
            return r
        acc = 0
        for k, c in enumerate(sorted(cs.values(), reverse=True), start=1):
            acc += c
            if acc > sum(min(x, k) for x in rs.values()):
                return r
    return None


def symmetry_witness(N, T, B):
    """Rule (S): a triple (u,a,c) with a determinant-character mismatch."""
    s, d = len(T), N // 2
    sT, sB, ST, SB = sum(T), sum(B), set(T), set(B)
    for u in range(1, N, 2):
        ui = pow(u, -1, N)
        stab_b = None
        for a in range(N):
            img = [(u * t + a) % N for t in T]
            if set(img) != ST:
                continue
            e_t = sgn(img)
            if stab_b is None:
                stab_b = []
                for c in range(N):
                    img2 = [(ui * b + c) % N for b in B]
                    if set(img2) == SB:
                        stab_b.append((c, sgn(img2)))
            for c, e_b in stab_b:
                ph = (a * c * s + u * c * sT + a * ui * sB) % N
                if (e_t * e_b == 1 and ph != 0) or (e_t * e_b == -1 and ph != d):
                    return (u, a, c)
    return None


USED = {"E": 0}


@lru_cache(maxsize=None)
def cert(N, T, B):
    """Rule name certifying M_N(T,B)=0, or None.  T, B tuples modulo N."""
    s = len(T)
    if s == 0:
        return None
    if len(set(T)) < s or len(set(B)) < s:
        return "H"
    if s == 1:
        return None
    T = tuple(sorted((t - T[0]) % N for t in T))
    B = tuple(sorted((b - B[0]) % N for b in B))
    return _cert(N, T, B)


@lru_cache(maxsize=None)
def _cert(N, T, B):
    m = N.bit_length() - 1
    if not transversals(N, T, B, first_only=True):
        return "H"
    al = min(v2(t) for t in T if t)
    be = min(v2(b) for b in B if b)
    if al + be >= m:
        return "H"
    if al + be > 0:
        Nc = N >> (al + be)
        return cert(Nc, tuple(sorted((t >> al) % Nc for t in T)),
                    tuple(sorted((b >> be) % Nc for b in B)))
    if symmetry_witness(N, T, B) is not None:
        return "S"
    if _expand(N, T, B) or _expand(N, B, T):
        return "E"
    if _orbit_cancel(N, T, B) or _orbit_cancel(N, B, T):
        return "O"
    return None


@lru_cache(maxsize=None)
def canon(N, T, B):
    """Canonical representative of the class of (T,B) under rule (R), the
    kernel symmetries (u,a,c) and transposition.  Minors in one class differ
    by a sign times a power of zeta."""
    T = tuple(sorted((t - T[0]) % N for t in T))
    B = tuple(sorted((b - B[0]) % N for b in B))
    if len(T) >= 2:
        al = min(v2(t) for t in T if t)
        be = min(v2(b) for b in B if b)
        if al + be > 0:
            Nc = N >> (al + be)
            return canon(Nc, tuple(sorted((t >> al) % Nc for t in T)),
                         tuple(sorted((b >> be) % Nc for b in B)))
    best = None
    for X, Y in ((T, B), (B, T)):
        for u in range(1, N, 2) if N > 1 else (0,):
            ui = pow(u, -1, N) if N > 1 else 0
            xs = [(u * x) % N for x in X]
            ys = [(ui * y) % N for y in Y]
            for a in xs:
                x2 = tuple(sorted((x - a) % N for x in xs))
                if best is not None and x2 > best[1]:
                    continue
                for c in ys:
                    cand = (N, x2, tuple(sorted((y - c) % N for y in ys)))
                    if best is None or cand < best:
                        best = cand
    return best


def _mono_det(N, rows):
    """Exact determinant of a matrix of monomials coef * zeta_N^exp, given
    as pairs (coef, exp); returned as an integer vector of length N/2."""
    n = len(rows)
    d = N // 2
    v = [0] * d
    for p in permutations(range(n)):
        coef, e = sgn(p), 0
        for i in range(n):
            x = rows[i][p[i]]
            coef *= x[0]
            e += x[1]
        if coef:
            e %= N
            if e >= d:
                v[e - d] -= coef
            else:
                v[e] += coef
    return v


def _mul(x, y):
    d = len(x)
    z = [0] * d
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                if b:
                    k = i + j
                    if k >= d:
                        z[k - d] -= a * b
                    else:
                        z[k] += a * b
    return z


def _orbit_cancel(N, T, B, total=False):
    """Rule (O): in one butterfly stage the live terms, grouped by the
    classes of their two factors, cancel inside every group."""
    d = N // 2
    cl = {}
    for t in T:
        cl.setdefault(t % d, []).append(t)
    pairs = [c for c in cl if len(cl[c]) == 2]
    singles = [c for c in cl if len(cl[c]) == 1]
    ev = [b for b in B if b % 2 == 0]
    od = [b for b in B if b % 2 == 1]
    b_e = tuple(b // 2 for b in ev)
    b_o = tuple((b - 1) // 2 for b in od)
    k = len(ev) - len(pairs)
    if k < 0 or k > len(singles):
        return ([0] * d, len(pairs)) if total else False
    groups = {}
    for X in combinations(singles, k):
        u_e = tuple(sorted(pairs + list(X)))
        u_o = tuple(sorted(pairs + [c for c in singles if c not in X]))
        if not total and (cert(d, u_e, b_e) is not None
                          or cert(d, u_o, b_o) is not None):
            continue
        # even block: pair rows r_tau + r_(tau+d), chosen single rows
        rows_e = [[(2, c * b) for b in ev] for c in pairs]
        rows_e += [[(1, cl[c][0] * b) for b in ev] for c in X]
        rows_o = [[(2, c * b) for b in od] for c in pairs]
        rows_o += [[(1, cl[c][0] * b) for b in od]
                   for c in singles if c not in X]
        # sign of the row arrangement (pairs+, X | pairs-, rest) is the same
        # for every X up to the shuffle of singles between the two blocks
        order = list(X) + [c for c in singles if c not in X]
        sh = sgn([singles.index(c) for c in order])
        term = _mul(_mono_det(N, rows_e), _mono_det(N, rows_o))
        key = None if total else (canon(d, u_e, b_e), canon(d, u_o, b_o))
        acc = groups.setdefault(key, [0] * d)
        for i in range(d):
            acc[i] += sh * term[i]
    if total:
        return groups.get(None, [0] * d), len(pairs)
    return bool(groups) and all(not any(v) for v in groups.values())


def _expand(N, T, B):
    """One butterfly stage: rows by class modulo N/2, columns by parity."""
    d = N // 2
    cl = {}
    for t in T:
        cl[t % d] = cl.get(t % d, 0) + 1
    pairs = [c for c in cl if cl[c] == 2]
    singles = [c for c in cl if cl[c] == 1]
    b_e = tuple(sorted(b // 2 for b in B if b % 2 == 0))
    b_o = tuple(sorted((b - 1) // 2 for b in B if b % 2 == 1))
    k = len(b_e) - len(pairs)
    if k < 0 or k > len(singles):
        return True
    for X in combinations(singles, k):
        u_e = tuple(sorted(pairs + list(X)))
        u_o = tuple(sorted(pairs + [c for c in singles if c not in X]))
        if cert(d, u_e, b_e) is None and cert(d, u_o, b_o) is None:
            return False
    return True


def minor(N, T, B):
    """Exact minor as an integer vector in the basis 1, zeta, ..., zeta^(d-1)."""
    d, s = N // 2, len(T)
    v = [0] * d
    for p in permutations(range(s)):
        e = sum(T[i] * B[p[i]] for i in range(s)) % N
        if e >= d:
            v[e - d] -= sgn(p)
        else:
            v[e] += sgn(p)
    return v


def is_zero(N, T, B):
    return not any(minor(N, T, B))


def transversals(N, T, B, first_only=False):
    """Bijections pi: T -> B, as tuples of column positions, such that
    (t - t') (pi t - pi t') is nonzero modulo N for every pair of rows:
    no two points of the graph lie in a common dyadic box of N points."""
    s = len(T)
    out, cur, used = [], [], [False] * s

    def rec(i):
        if i == s:
            out.append(tuple(cur))
            return first_only
        for j in range(s):
            if used[j]:
                continue
            if all(((T[i] - T[i2]) * (B[j] - B[cur[i2]])) % N
                   for i2 in range(i)):
                used[j] = True
                cur.append(j)
                if rec(i + 1):
                    return True
                cur.pop()
                used[j] = False
        return False

    rec(0)
    return out


def transversal_sum(N, T, B):
    """Sum over transversal bijections of sign * zeta^(sum t pi(t))."""
    d = N // 2
    v = [0] * d
    P = transversals(N, T, B)
    for p in P:
        e = sum(T[i] * B[p[i]] for i in range(len(T))) % N
        if e >= d:
            v[e - d] -= sgn(p)
        else:
            v[e] += sgn(p)
    return v, len(P)


def census(N, s):
    subs = [(0,) + c for c in combinations(range(1, N), s - 1)]
    zeros = by = 0
    rules = {"H": 0, "S": 0, "E": 0, "O": 0}
    live = live_s = 0
    for T in subs:
        for B in subs:
            c = cert(N, T, B)
            mv = minor(N, T, B)
            z = not any(mv)
            assert (c is not None) == z, (N, T, B, c, z)
            tv, npi = transversal_sum(N, T, B)
            assert tv == mv, (N, T, B)
            assert npi % 2 == 0
            assert (npi == 0) == (hall_fail(N, T, B) is not None), (N, T, B)
            if z and npi:
                assert npi == 16, (N, T, B, npi)
            if z:
                zeros += 1
                rules[c] += 1
                if c != "H":
                    live += 1
                    live_s += c == "S"
    return zeros, rules, live, live_s


def main():
    # 1, 2: soundness and completeness on the full small censuses
    expected = {(8, 2): 5, (8, 3): 45, (8, 4): 149,
                (16, 2): 17, (16, 3): 945, (16, 4): 18977}
    expected_live = {(8, 4): 32, (16, 4): 1152}
    for (N, s), z in expected.items():
        zeros, rules, live, live_s = census(N, s)
        assert zeros == z, (N, s, zeros)
        assert rules["E"] == 0
        assert live == live_s == expected_live.get((N, s), 0), (N, s, live)
        print(f"N={N} size={s}: {zeros} zeros, all certified; "
              f"{rules['H']} with no transversal bijection (= rule H), "
              f"{live} with 16 transversals each, all by rule (S)")

    # 3: the worked symmetry zero
    T, B = (0, 1, 2, 5), (0, 1, 3, 4)
    assert is_zero(8, T, B) and hall_fail(8, T, B) is None
    assert [(3 * t + 2) % 8 for t in T] == [2, 5, 0, 1]      # even permutation
    assert [(3 * b) % 8 for b in B] == [0, 3, 1, 4]          # one transposition
    assert symmetry_witness(8, T, B) is not None
    print("worked zero N=8 T=(0,1,2,5) B=(0,1,3,4): sign +1 on rows, "
          "-1 on columns, phase 1")

    # 4: Gale-Ryser beyond the class-size condition
    T = tuple(sorted((0, 4, 8, 1, 5, 9, 2)))
    assert class_size_ok(16, T, T)
    assert hall_fail(16, T, T) == 2
    assert is_zero(16, T, T)
    print("N=16 T=B=(0,1,2,4,5,8,9): class sizes pass, Gale-Ryser fails "
          "at level 2, minor is zero")

    # 5: rule (E) is needed from size 5
    T = (0, 1, 2, 4, 10)
    zeros = need_e = 0
    for c in combinations(range(1, 16), 4):
        B = (0,) + c
        z = is_zero(16, T, B)
        r = cert(16, T, B)
        assert (r is not None) == z, (T, B, r, z)
        zeros += z
        need_e += r == "E"
    assert need_e > 0
    assert cert(16, T, (0, 1, 3, 4, 8)) == "E"
    print(f"N=16 T=(0,1,2,4,10): {zeros} zeros over all B, all certified, "
          f"{need_e} need the expansion rule")
    # 6: the one-stage expansion identity behind rules (E) and (O)
    import random
    rng = random.Random(31)
    checked = 0
    for _ in range(400):
        N = rng.choice((8, 16))
        s = rng.randint(2, 5)
        T = tuple(sorted(rng.sample(range(N), s)))
        B = tuple(sorted(rng.sample(range(N), s)))
        tot, npairs = _orbit_cancel(N, T, B, total=True)
        mv = [(2 ** npairs) * x for x in minor(N, T, B)]
        assert tot == mv or tot == [-x for x in mv], (N, T, B)
        checked += 1
    print(f"expansion identity: {checked} random minors, sum of signed "
          f"terms = +-2^(pairs) * minor")
    # 7: the transversal expansion, its parity and its tree invariance
    checked = 0
    for _ in range(600):
        N = rng.choice((4, 8, 16, 32))
        s = rng.randint(2, min(5, N))
        T = tuple(sorted(rng.sample(range(N), s)))
        B = tuple(sorted(rng.sample(range(N), s)))
        tv, npi = transversal_sum(N, T, B)
        assert tv == minor(N, T, B), (N, T, B)
        assert npi % 2 == 0
        u, v = rng.randrange(1, N, 2), rng.randrange(1, N, 2)
        a, c = rng.randrange(N), rng.randrange(N)
        T2 = tuple(sorted((u * t + a) % N for t in T))
        B2 = tuple(sorted((v * b + c) % N for b in B))
        assert len(transversals(N, T2, B2)) == npi
        checked += 1
    print(f"transversal expansion: {checked} random minors equal the signed "
          f"sum over transversal bijections; the count is even and is "
          f"unchanged by independent affine maps of rows and columns")

    # 8: a tree zero that passes Gale-Ryser at every level
    T, B = (0, 1, 2, 4, 9), (0, 1, 2, 8, 10)
    assert hall_fail(16, T, B) is None and class_size_ok(16, T, B)
    assert not transversals(16, T, B, first_only=True)
    assert is_zero(16, T, B)
    print("N=16 T=(0,1,2,4,9) B=(0,1,2,8,10): Gale-Ryser passes at every "
          "level, no transversal bijection exists, minor is zero")
    print("PASS")


def certify_dump(N, path):
    """Certify the zeros listed by the C census (Hall-feasible zeros only)."""
    tot = 0
    rules = {"H": 0, "S": 0, "E": 0, "O": 0, None: 0}
    shown = 0
    for line in open(path):
        w = list(map(int, line.split()))
        s = (len(w) - 1) // 2
        T, B = tuple(w[:s]), tuple(w[s:2 * s])
        r = cert(N, T, B)
        rules[r] += 1
        tot += 1
        if r is None and shown < 10:
            shown += 1
            print("  uncertified", T, B)
    print(f"{path}: {tot} Hall-feasible zeros; by (S) {rules['S']}, "
          f"by (E) {rules['E']}, by (O) {rules['O']}, "
          f"uncertified {rules[None]}")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--dump":
        certify_dump(int(sys.argv[2]), sys.argv[3])
    else:
        main()
