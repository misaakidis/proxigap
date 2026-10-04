import sys, itertools
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from psi import ring, esym
n = 64; mul, add, mono, scal, tau, val = ring(n); ONE = [1] + [0] * (n - 1)
def quantities(ks):
    n1 = len(ks); m = (n1 - 1) // 2
    ys = [add(mono(k), mono(-k)) for k in ks]; e = esym(ys, mul, add, n)
    a = [0] * n; b = [0] * n
    for j in range(m + 1):
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = add(mul(e[1], a), b); Q2 = add(mul(e[3], a), mul(e[2], b)); tQ1 = tau(Q1); tQ2 = tau(Q2)
    s21 = add(mul(e[1], e[2]), e[3], -1)
    S1 = [0] * n; iS1 = [0] * n
    for k in ks: S1 = add(S1, mono(k)); iS1 = add(iS1, mono(-k))
    Lsig = add(mul(S1, iS1), ONE, -1)
    T1 = mul(Q2, tQ1); T2 = mul(tQ2, Q1); T3 = scal(mul(Q1, tQ1), 2 * (n1 - 1))
    G = add(add(T1, T2), T3)
    # C* = 6 + Q2/Q1 ; the two halves of the trace: Q2/Q1 + tau(Q2/Q1) = (T1 + T2)/(Q1 tQ1)
    out = {'e%d' % k: val(e[k]) for k in range(1, n1 + 1)}
    out.update(a=val(a), b=val(b), Q1=val(Q1), Q2=val(Q2), s21=val(s21), Lsig=val(Lsig), S1=val(S1),
               T1=val(T1), T2=val(T2), T3=val(T3), T1pT2=val(add(T1, T2)), G=val(G), Gpp=val(G) - n)
    # square-only and couple-only pieces
    return out
fold = [1, 17, 33, 49, 5, 37, 9]
rows = []
for bits in [(0,0,0,0,0,0,0), (1,1,0,0,0,0,0), (1,0,1,0,0,0,0), (0,0,0,0,1,0,0), (0,0,0,0,0,0,1), (1,1,1,1,0,0,0),
             (1,0,0,0,0,0,0), (0,0,0,1,0,0,0), (1,1,1,0,0,0,0), (1,0,0,0,1,0,0), (1,0,0,0,0,0,1), (0,0,1,0,0,1,1)]:
    ks = [k + 64 * b for k, b in zip(fold, bits)]
    q = quantities(ks); par = sum(bits[:4]) % 2
    rows.append((bits, par, q))
keys = ['e1','e2','e3','e4','e5','e6','e7','a','b','Q1','Q2','s21','Lsig','S1','T1','T2','T3','T1pT2','G','Gpp']
print("bits(1,17,33,49,5,37,9) par | " + " ".join(f"{k:>5s}" for k in keys))
for bits, par, q in rows:
    print("".join(map(str, bits)), "        ", par, " | " + " ".join(f"{q[k]:5d}" for k in keys))
