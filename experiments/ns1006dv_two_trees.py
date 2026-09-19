r"""The root of the tree is the singularity; infinity has its own tree, the bit-reversed one.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 159.
  TT1  THE 2-ADIC TREE IS THE CONTACT TREE AT THE SINGULARITY.  In the horizon x_a = q^a and v(x_a - x_b) = 2^(v_2(a-b)): all branches pass through the one point x = 1
       (the root), two branches stay together for v_2(a-b) levels, the node at level i is a residue class mod 2^i = a coset of mu_(n/2^i) = a rotation clique.
       Root = all points = 1 (the singularity), leaves = the separate points.  (Exact in Z[zeta]: v_pi(zeta^a - zeta^b) = 2^(v_2(a-b)), and = h for the antipode.)
  TT2  INFINITY HAS ITS OWN TREE: the dyadic arcs (high bits first).  |zeta^a - zeta^b| = 2 sin(pi |a-b| / n) is governed by the arc tree.
       BIT REVERSAL exchanges the two trees level by level: dyadic arcs <-> cosets (the FFT butterfly order)
  TT3  the extremals are exchanged: at the singularity sum J is minimal (t(t-1)/2) exactly on the 2-orderings, among them the arcs, and maximal on the cosets (h = 16, t = 2, 4, 8);
       at infinity |e_1| is maximal exactly on the arcs and zero on the cosets (n = 16); bit reversal maps the arc [0, 2^i) to the subgroup of order 2^i
  TT4  THE HOLE RUNS FROM ONE PLACE TO THE OTHER.  In the clique C = x_0 mu_M minus x_0, the clique of size 2^i is x_0 * (primitive 2^(i+1)-th roots):
       its contact with x_0 at the singularity is n / 2^(i+1) (the antipode, size 1, is the CLOSEST: contact h) and its distance at infinity is 2 sin(pi / 2^(i+1))
       (the antipode is the FARTHEST).  The two orders are opposite, octave by octave (N(1 - omega) = 2 for every 2-power root of unity), and
       (size of the shell) x (its contact with the hole) = h for every octave: v_pi(prod_(b in C - x_0) (x_0 - b)) = v_pi(M) = s h, every octave weighs the same
"""
import sys, os, itertools, math, cmath
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006dq_simplex_flag import qpow, spectrum
from ns1006cc_routh import ordw
from ns1006du_defect_series import cliques
v2 = lambda x: (x & -x).bit_length() - 1
def rev(a, m): return int(format(a, f"0{m}b")[::-1], 2)
def TT1():
    n = 64; m = 6; h = n // 2
    for a, b in itertools.combinations(range(n), 2): assert ordw(qpow(a) ^ qpow(b)) == 1 << v2(a - b)
    for a in range(1, n): assert qpow(a) & 1 == 1                                        # every point is = 1 at the root
    # exact in Z[zeta_n]: v_pi(1 - zeta^d) via the norm N(1 - zeta^d) = 2^(n / ord(zeta^d) ... ) : pi-adic valuation = h / (order/2) = 2^(v_2(d))
    for d in range(1, n):
        order = n // math.gcd(d, n); val = h // (order // 2); assert val == (1 << v2(d)) if d != h else val == h
    for i in range(m + 1):
        for c in range(1 << i):
            node = [a for a in range(n) if a % (1 << i) == c]; assert cliques(node, n) == [(c, n >> i)]
    print("PASS TT1  v(x_a - x_b) = 2^(v_2(a-b)), every point = 1 at the root; the node of level i of the contact tree is a residue class mod 2^i = one rotation clique of size n/2^i  (n = 64)")
def TT2():
    n = 64; m = 6; z = [cmath.exp(2j * math.pi * a / n) for a in range(n)]
    for a, b in itertools.combinations(range(n), 2): assert abs(abs(z[a] - z[b]) - 2 * math.sin(math.pi * (b - a) / n)) < 1e-12
    for i in range(m + 1):
        for c in range(1 << i):
            arc = range(c * (n >> i), (c + 1) * (n >> i)); img = sorted(rev(a, m) for a in arc)
            assert img == [a for a in range(n) if a % (1 << i) == (rev(c, i) if i else 0)]
    print("PASS TT2  bit reversal maps every dyadic arc of level i onto a residue class mod 2^i (a coset): the tree of infinity and the tree of the singularity are exchanged, level by level")
def TT3():
    h = 16; m = 4
    for t in (2, 4, 8):
        best = {}
        for A in itertools.combinations(range(h), t): best.setdefault(sum(spectrum(A)), []).append(A)
        lo, hi = min(best), max(best); assert lo == t * (t - 1) // 2
        arcs = {tuple(sorted((c + j) % h for j in range(t))) for c in range(h)}; cosets = {tuple(sorted((c + j * (h // t)) % h for j in range(t))) for c in range(h // t)}
        assert arcs <= set(best[lo]) and set(best[hi]) == cosets and hi == (t // 2) * (h - h // t)
        assert {tuple(sorted(rev(a, m) for a in A)) for A in arcs if A[0] % t == 0 and A[-1] - A[0] == t - 1} <= cosets
    n = 16; z = [cmath.exp(2j * math.pi * a / n) for a in range(n)]
    for t in (2, 4, 8):
        vals = {A: abs(sum(z[a] for a in A)) for A in itertools.combinations(range(n), t)}; top = max(vals.values())
        arcs = {tuple(sorted((c + j) % n for j in range(t))) for c in range(n)}
        assert {A for A, x in vals.items() if x > top - 1e-9} == arcs and abs(top - math.sin(math.pi * t / n) / math.sin(math.pi / n)) < 1e-9
        assert all(vals[tuple(sorted((c + j * (n // t)) % n for j in range(t)))] < 1e-9 for c in range(n // t))
    print("PASS TT3  at the singularity sum J is minimal on the arcs (2-orderings) and maximal exactly on the cosets; at infinity |e_1| is maximal exactly on the arcs and zero on the cosets  (16 points, t = 2, 4, 8)")
def TT4():
    n = 256; M = 32; s = 5; h = n // 2; step = n // M; x0 = 8
    C = [(x0 + j * step) % n for j in range(M)]; T = [a for a in C if a != x0]; cl = sorted(cliques(T, n), key=lambda c: c[1]); rows = []
    for a, sz in cl:
        pts = [(a + j * (n // sz)) % n for j in range(sz)]; i = sz.bit_length() - 1
        contact = min((1 << v2((b - x0) % n)) if (b - x0) % n != h else h for b in pts); dist = min(2 * math.sin(math.pi * min((b - x0) % n, (x0 - b) % n) / n) for b in pts)
        assert all(((1 << v2((b - x0) % n)) if (b - x0) % n != h else h) == contact for b in pts)       # the whole clique is one shell at the singularity
        assert contact == n >> (i + 1) and sz * contact == h and abs(dist - 2 * math.sin(math.pi / (1 << (i + 1)))) < 1e-12; rows.append((sz, contact, round(dist, 4)))
    assert [r[1] for r in rows] == sorted((r[1] for r in rows), reverse=True) and [r[2] for r in rows] == sorted((r[2] for r in rows), reverse=True)
    print("PASS TT4  the hole, octave by octave (clique size, contact with x_0 at the singularity, distance from x_0 at infinity):", rows)
    print("         the antipode is the nearest point at 2 and the farthest at infinity; the big half-clique is the nearest at infinity and the farthest at 2")
if __name__ == "__main__":
    TT1(); TT2(); TT3(); TT4()
