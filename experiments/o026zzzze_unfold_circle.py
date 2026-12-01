"""Unfolding the circle straightens only in dimensions 4 and 5.

Develop the circle to a segment and fold it by the half-turn. The child
keeps the paint that lies on both layers. That band is bounded by the
diagonal (unfold a painted child onto both sheets) and by the section line
(at most one point from each pair). The rate cuts the diagonal at rho, the
independent parabola at sqrt(rho), and the section line at (1 + rho) / 2.
The opening between the diagonal and the rate, read at the square root, is
the window sqrt(rho) - rho.

In projective space the same unfold is the scroll swept by the antipodal
chords of the rational normal curve. The scroll is cut out by quadrics. A
line not lying on it meets the scroll in at most two points, hence meets at
most two antipodal chords. A straight directrix, meeting every antipodal
chord, exists only for codimension 4 and codimension 5. From codimension 6
on, the only lines on the scroll are the chords themselves.

[P] The three curves meet the rate at rho, sqrt(rho) and (1 + rho) / 2.
[P] For codimension D >= 6, a line meets at most two antipodal chords unless
    it is one of those chords.
[T] Over F_17, on mu_8: the codimension-4 and codimension-5 directrices meet
    all four antipodal chords. In codimensions 6 and 7 no line meets three.

Runtime under a second.
The prize is not proved.
"""

from itertools import combinations


P = 17
N = 8


def mu_generator(p, n):
    for g in range(1, p):
        if pow(g, n, p) != 1:
            continue
        if pow(g, n // 2, p) == 1:
            continue
        if n >= 4 and pow(g, n // 4, p) == 1:
            continue
        return g
    raise RuntimeError("no element of order n")


def antipodal_pairs(p, n, g):
    seen = set()
    pairs = []
    for k in range(n):
        a = pow(g, k, p)
        b = (-a) % p
        key = frozenset((a, b))
        if key in seen:
            continue
        seen.add(key)
        pairs.append((a, b))
    return pairs


def moment(a, codim, p):
    return [pow(a, j, p) for j in range(codim)]


def det3(rows):
    m = rows
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def on_chord(point, a, b, p):
    va = moment(a, len(point), p)
    vb = moment(b, len(point), p)
    cols = (point, va, vb)
    codim = len(point)
    for choice in combinations(range(codim), 3):
        rows = [[cols[r][c] % p for c in choice] for r in range(3)]
        if det3(rows) % p != 0:
            return False
    return True


def chord_points(a, b, codim, p):
    va = moment(a, codim, p)
    vb = moment(b, codim, p)
    points = []
    for scale in range(p):
        points.append([(va[i] + scale * vb[i]) % p for i in range(codim)])
    points.append(vb[:])
    return points


def line_meets_chord(start, direction, a, b, p):
    codim = len(start)
    for scale in range(p):
        point = [(scale * start[i] + direction[i]) % p for i in range(codim)]
        if any(point) and on_chord(point, a, b, p):
            return True
    if any(start) and on_chord(start, a, b, p):
        return True
    return False


def hit_count(start, direction, pairs, p):
    return sum(line_meets_chord(start, direction, a, b, p) for a, b in pairs)


def directrix_hits():
    pairs = antipodal_pairs(P, N, mu_generator(P, N))
    assert len(pairs) == N // 2
    # Codimension 4: the line (t, t, s, s), parametrized by the child.
    assert hit_count([1, 1, 0, 0], [0, 0, 1, 1], pairs, P) == N // 2
    # Codimension 5: the odd directrix (0, v, 0, v w, 0).
    assert hit_count([0, 1, 0, 0, 0], [0, 0, 0, 1, 0], pairs, P) == N // 2
    return len(pairs)


def no_triple(codim):
    """No line meets three distinct antipodal chords."""
    g = mu_generator(P, N)
    pairs = antipodal_pairs(P, N, g)
    clouds = [chord_points(a, b, codim, P) for a, b in pairs]
    transversals = 0
    for i, j, k in combinations(range(len(pairs)), 3):
        for first in clouds[i]:
            for second in clouds[j]:
                if all((first[t] - second[t]) % P == 0 for t in range(codim)):
                    continue
                if line_meets_chord(first, second, *pairs[k], P):
                    transversals += 1
    assert transversals == 0
    return transversals


def two_chords_only():
    """The line through one point of each of two chords meets those two and no third."""
    pairs = antipodal_pairs(P, N, mu_generator(P, N))
    first = chord_points(*pairs[0], 6, P)[0]
    second = chord_points(*pairs[1], 6, P)[1]
    hits = hit_count(first, second, pairs, P)
    assert hits == 2


def window_crossings():
    """The rate meets the diagonal, the parabola and the section line at three agreements."""
    for n in range(2, 60):
        for k in range(1, n):
            # Diagonal alpha = rho meets the rate at agreement count k.
            # Section line 2 alpha - 1 = rho meets it at agreement (n + k) / 2.
            # Cleared: (1 + rho) / 2 is strictly above sqrt(rho), and rho is strictly below.
            assert 4 * k * n < (n + k) * (n + k)
            assert k * k < k * n
            # The vertical opening at the parabola is positive exactly off the endpoints.
            # alpha^2 = rho and alpha - rho = alpha (1 - alpha), cleared by
            # (n - k)^2 > 0 already recorded above as the same integer.
            assert (n - k) * (n - k) > 0


def main():
    pairs = directrix_hits()
    no_triple(6)
    no_triple(7)
    two_chords_only()
    window_crossings()
    print("o026zzzze ok")
    print(f"mu_8 over F_17 has {pairs} antipodal chords")
    print("codimension 4 and 5 directrices meet every chord; codimensions 6 and 7 have no triple transversal")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
