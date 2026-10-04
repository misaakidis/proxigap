import sys, itertools
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from psi import ring, esym
n = 64; mul, add, mono, scal, tau, val = ring(n); ONE = [1] + [0] * (n - 1)
def Q(ks):
    n1 = len(ks); m = (n1 - 1) // 2
    ys = [add(mono(k), mono(-k)) for k in ks]; e = esym(ys, mul, add, n)
    a = [0] * n; b = [0] * n
    for j in range(m + 1):
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    return add(mul(e[1], a), b), add(mul(e[3], a), mul(e[2], b)), e
fold = [1, 17, 33, 49, 5, 37, 9]
def lift(bits): return [k + 64 * b for k, b in zip(fold, bits)]
def vdiff(Q1a, Q2a, Q1b, Q2b, s=1):   # v(Q2a/Q1a + s Q2b/Q1b)
    num = add(mul(Q2a, Q1b), mul(Q2b, Q1a), s); return val(num) - val(Q1a) - val(Q1b)
B = {}
for bits in itertools.product((0, 1), repeat=4):
    ks = lift(bits + (0, 0, 0)); Q1, Q2, e = Q(ks); B[bits] = (Q1, Q2, tau(Q1), tau(Q2))
print("v(r) =", val(B[(0,0,0,0)][1]) - val(B[(0,0,0,0)][0]), " v(Q1) =", val(B[(0,0,0,0)][0]), " v(Q2) =", val(B[(0,0,0,0)][1]))
print("bits(1,17,33,49) P | v(r + tau r)  v(r - tau r) | v(r - r')  v(r + r')  for r' = one flip (first bit)  | v(r - r'') for r'' = parity-preserving double flip (bits 0,1)")
for bits, (Q1, Q2, tQ1, tQ2) in sorted(B.items()):
    P = sum(bits) % 2
    b1 = (1 - bits[0],) + bits[1:]; b2 = (1 - bits[0], 1 - bits[1]) + bits[2:]
    Q1p, Q2p, _, _ = B[b1]; Q1q, Q2q, _, _ = B[b2]
    print("".join(map(str, bits)), "          ", P, "|", f"{vdiff(Q1, Q2, tQ1, tQ2, 1):5d} {vdiff(Q1, Q2, tQ1, tQ2, -1):5d}  | {vdiff(Q1, Q2, Q1p, Q2p, -1):5d} {vdiff(Q1, Q2, Q1p, Q2p, 1):5d}  | {vdiff(Q1, Q2, Q1q, Q2q, -1):5d}")
