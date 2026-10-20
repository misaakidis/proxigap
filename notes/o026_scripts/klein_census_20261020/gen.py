"""Input for enum.c: n D A q1 g1 q2 g2 K, orbits, su1 sw1 su2 sw2 (the harness's line_for(n, n/2) reduced at each prime with
order_n_elt(n, q), exactly as o026gb's Line class).  Usage: python3 gen.py n outfile"""
import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'experiments'))
import o026gb_mixed_stratum as G, ns1011_squeezed_window as W
n = int(sys.argv[1]); N = n // 2; A = 3; D = n - N
def is_prime(m):
    if m < 2 or m % 2 == 0: return m == 2
    d = m - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1): continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1: break
        else: return False
    return True
q1 = G.QBIG; q2 = (1 << 61) - ((1 << 61) % n) + 1
while q2 == q1 or not is_prime(q2): q2 += n
assert q1 % n == 1 and q2 % n == 1 and q1 < 2**61 and q2 < 2**62
orbs = G.orbits(n); line = G.line_for(n, N)
out = ["%d %d %d %d %d %d %d %d" % (n, D, A, q1, W.order_n_elt(n, q1), q2, W.order_n_elt(n, q2), len(orbs))]
out += [" ".join(map(str, O)) for O in orbs]
for q in (q1, q2):
    su, sw = W.reduce_line(line, W.order_n_elt(n, q), q); out.append(" ".join(map(str, su))); out.append(" ".join(map(str, sw)))
open(sys.argv[2], "w").write("\n".join(out) + "\n"); print("q1 =", q1, "q2 =", q2)
