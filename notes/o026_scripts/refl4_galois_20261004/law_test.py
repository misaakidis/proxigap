import sys, itertools
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from psi import ring, esym
sys.argv = ['x', '64', '7']; import census64
n = 64; mul, add, mono, scal, tau, val = ring(n); ZERO = [0] * n
def vtrace(ks):           # v(Tr r), v(2(n1-1)), v(N(Q1)) at the horizon
    n1 = len(ks); m = (n1 - 1) // 2
    ys = [add(mono(k), mono(-k)) for k in ks]; e = esym(ys, mul, add, n); a = ZERO; b = ZERO
    for j in range(m + 1):
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = add(mul(e[1], a), b); Q2 = add(mul(e[3], a), mul(e[2], b)); tQ1 = tau(Q1); tQ2 = tau(Q2)
    N = mul(Q1, tQ1); T = add(mul(Q2, tQ1), mul(tQ2, Q1))
    c = 2 * (n1 - 1); vc = 64 * ((c & -c).bit_length() - 1)
    return val(T) - val(N), vc, val(N), val(add(T, scal(N, c))) - 64 - val(N)   # v(Tr r), v(2(n1-1)), v(N), v(Psi) = v(G'') - v(N)
def test(label, ks_even, ks_odd=None):
    for tag, ks in (("even", ks_even), ("odd", ks_odd)):
        if ks is None: continue
        census64.n1 = len(ks)
        w0, h2, h3, h4, steep, best = census64.analyse(list(ks))[1]
        vt, vc, vN, vpsi = vtrace(ks)
        print(f"{label:38s} {tag:4s}: v(Tr r)={vt:4d} vs v(2(n1-1))={vc:3d}  tie:{vt >= vc!s:5s} | w0={w0:3d} h2={h2:3d} Steep={steep!s:5s} | v(N(Q1))={vN:3d} v(Psi)={vpsi}")
sq_even = [1, 17, 33, 49]; sq_odd = [1, 17, 33, -15]
print("--- seven pairs: square + couple B + lone on the axis (25 for even, 9 for odd) ---")
for B in ([5, 37], [13, 45], [21, 53], [29, 61], [9, 41]):
    test(f"B={B} lone on axis", sq_even + B + [25], sq_odd + B + [9])
print("--- seven pairs: lone off the axis (control) ---")
test("B=[5,37] lone 13", sq_even + [5, 37, 13], sq_odd + [5, 37, 13])
test("B=[21,53] lone 29", sq_even + [21, 53, 29], sq_odd + [21, 53, 29])
print("--- five pairs: the decorated point alone (constant is 8, tie needs three digits) ---")
test("square + lone on axis", sq_even + [25], sq_odd + [9])
test("square + lone off axis", sq_even + [13], sq_odd + [21])
print("--- nine pairs: square + two couples + lone (constant 16: four digits) ---")
test("square+[5,37]+[13,45]+axis", sq_even + [5, 37, 13, 45, 25], sq_odd + [5, 37, 13, 45, 9])
print("--- eleven pairs: square + three couples + lone (constant 20: one digit again) ---")
test("square+[5,37]+[13,45]+[21,53]+axis", sq_even + [5, 37, 13, 45, 21, 53, 25], sq_odd + [5, 37, 13, 45, 21, 53, 9])
test("square+[5,37]+[13,45]+[29,61]+axis", sq_even + [5, 37, 13, 45, 29, 61, 25], sq_odd + [5, 37, 13, 45, 29, 61, 9])
test("square+[5,37]+[21,53]+[29,61]+axis", sq_even + [5, 37, 21, 53, 29, 61, 25], sq_odd + [5, 37, 21, 53, 29, 61, 9])
test("eleven, lone off axis (control)", sq_even + [5, 37, 13, 45, 21, 53, 29], sq_odd + [5, 37, 13, 45, 21, 53, 29])
