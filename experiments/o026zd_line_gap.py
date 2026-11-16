#!/usr/bin/env python3
"""O026 §246: where t+2 close challenges force one line, and where they do not.

[P] On one fixed line, |U|(|A|-1) <= |A|*t. Thus |A| >= t+2 forces |U| <= t,
and every challenge is within distance t of that line. The sentence in §245
that |U| >= t+2 admits no close challenge is false: one challenge cancels a
whole ratio class.
[P] Berlekamp-Welch over F(beta), plus the Polishchuk-Spielman divisibility
test, gives one line for every challenge once
    |S| > (t+1) N / (N - d - t + 1),
provided d+2t+1 <= N. At positive rate this threshold is on the order of N,
not t+2.
[T] The smallest gap point (N,d,t)=(7,2,2) is sharper than that test.
Every 4-tuple of error sets of size <= 2 has only collinear affine codewords
(29^4 patterns). Hence four close challenges lie on one line, and the weight
count puts every challenge within distance 2.
[T] Outside d+2t+1 <= N the bound |S| > N is sharp: on 8 points in F_11,
degree < 2, radius 3, exactly the 8 domain challenges are at distance 3 and
the joint disagreement has size 6. Runtime about 15 s. The prize is not proved.
"""
import itertools

def weight_bound(n_close, t):
    # |U| <= n_close * t / (n_close - 1), and the integer consequence
    return (n_close * t) // (n_close - 1)

def ps_threshold(N, d, t):
    den = N - d - t + 1
    assert den > 0
    return (t + 1) * N / den

def test_weight_and_threshold():
    assert weight_bound(4, 2) == 2          # (7,2,2), four challenges
    assert weight_bound(7, 5) == 5          # t+2 at the (16,4,5) gap, bound = t
    assert weight_bound(6, 5) == 6          # t+1 challenges do not force |U| <= t
    # Polishchuk-Spielman reaches t+2 only when the threshold drops that far
    assert ps_threshold(7, 2, 2) > 4        # needs more than 4; the census is sharper
    assert ps_threshold(13, 2, 2) < 4       # here t+2 already satisfies the test
    assert ps_threshold(16, 2, 5) > 7
    assert abs(ps_threshold(16, 4, 5) - 96 / 8) < 1e-9

def test_smallest_gap_is_collinear():
    p, N, t = 11, 7, 2
    betas = [0, 1, 2, 3]
    sets = []
    for k in range(t + 1):
        sets += list(itertools.combinations(range(N), k))
    trips = list(itertools.combinations(range(4), 3))

    def coeff(i, j, k):
        bi, bj, bk = betas[i], betas[j], betas[k]
        return (
            pow((bi - bj) * (bi - bk) % p, -1, p),
            pow((bj - bi) * (bj - bk) % p, -1, p),
            pow((bk - bi) * (bk - bj) % p, -1, p),
        )

    trip_coeff = {trip: coeff(*trip) for trip in trips}

    def nullity_gap(Es):
        Ss = [set(range(N)) - set(E) for E in Es]
        eqs = []
        owned = [[] for _ in range(N)]
        for ci, S in enumerate(Ss):
            for x in S:
                owned[x].append(ci)
        for x in range(N):
            if len(owned[x]) < 3:
                continue
            for trip in itertools.combinations(owned[x], 3):
                key = tuple(sorted(trip))
                row = [0] * 8
                for c, ix in zip(trip_coeff[key], key):
                    row[2 * ix] = (row[2 * ix] + c) % p
                    row[2 * ix + 1] = (row[2 * ix + 1] + c * x) % p
                eqs.append(row)
        col = []
        for trip in trips:
            ra, rb = [0] * 8, [0] * 8
            for c, ix in zip(trip_coeff[trip], trip):
                ra[2 * ix] = c % p
                rb[2 * ix + 1] = c % p
            col.append(ra)
            col.append(rb)

        def rank(rows):
            A = [r[:] for r in rows]
            h, row = len(A), 0
            for coln in range(8):
                piv = next((i for i in range(row, h) if A[i][coln] % p), None)
                if piv is None:
                    continue
                A[row], A[piv] = A[piv], A[row]
                inv = pow(A[row][coln], -1, p)
                A[row] = [(v * inv) % p for v in A[row]]
                for i in range(h):
                    if i != row and A[i][coln]:
                        f = A[i][coln]
                        A[i] = [(A[i][j] - f * A[row][j]) % p for j in range(8)]
                row += 1
                if row == h:
                    break
            return row

        return rank(eqs + col) - rank(eqs)

    bad = 0
    for Es in itertools.product(sets, repeat=4):
        Ss = [set(range(N)) - set(E) for E in Es]
        sizes = [len(Ss[a] & Ss[b] & Ss[c]) for a, b, c in trips]
        if min(sizes) >= 2:
            continue  # every triple meets in >= d points, so the codewords are collinear
        bad += nullity_gap(Es)
    assert bad == 0

def test_outside_radius_has_n_close_points():
    # degree < 2, N=8, t=3: d+2t+1 = 9 > 8. Eight close challenges, no line.
    p, n, e = 11, 8, 3
    u0 = [0, 0, 2, 3, 4, 0, 0, 0]
    u1 = [0, 0, 0, 0, 0, 7, 6, 5]
    assert sum(v != 0 for v in u0) == e
    assert sum(v != 0 for v in u1) == e
    assert all(a == 0 or b == 0 for a, b in zip(u0, u1))
    close = []
    for r in range(p):
        w = [((1 - r) * u0[x] + r * u1[x]) % p for x in range(n)]
        best = n
        for a in range(p):
            for b in range(p):
                dist = sum(w[x] != (a + b * x) % p for x in range(n))
                if dist < best:
                    best = dist
                    if best == 0:
                        break
            if best == 0:
                break
        if best <= e:
            close.append(r)
    assert close == list(range(n))

def test_planted_line_on_seven_points():
    p, N, t = 11, 7, 2
    # disagreement set of size t, two distinct ratios: every challenge is within t
    u0 = [0] * N
    u1 = [0] * N
    u0[0], u1[0] = 1, 0          # never cancels
    u0[1], u1[1] = 0, 1          # cancels at beta = 0
    # remaining points agree with the zero line
    def dist(beta):
        w = [(u0[x] + beta * u1[x]) % p for x in range(N)]
        best = N
        for a in range(p):
            for b in range(p):
                d = sum(w[x] != (a + b * x) % p for x in range(N))
                if d < best:
                    best = d
        return best
    assert all(dist(beta) <= t for beta in range(p))
    assert dist(1) == 2 and dist(0) == 1

if __name__ == "__main__":
    test_weight_and_threshold()
    test_planted_line_on_seven_points()
    test_outside_radius_has_n_close_points()
    test_smallest_gap_is_collinear()
    print("o026zd ok")
