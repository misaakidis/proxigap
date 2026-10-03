import sys
from shadow import build, horizon
def lp_to_poly(f):
    lo = min(f); deg = max(f) - lo
    P = [(0, 0)] * (deg + 1)
    for e, c in f.items(): P[e - lo] = c
    return P, lo
def gdiv(a, b):   # Gaussian integer division a/b exact? returns (q, exact)
    (x, y), (u, v) = a, b
    nb = u * u + v * v; re = x * u + y * v; im = y * u - x * v
    if re % nb or im % nb: return None, False
    return (re // nb, im // nb), True
def poly_div_exact(P, D):   # P, D lists of (re,im) low->high, D monic-ish (leading unit); exact division or None
    P = list(P); dD = len(D) - 1; q = [(0, 0)] * (len(P) - dD)
    lead = D[-1]
    for e in range(len(P) - dD - 1, -1, -1):
        c, ok = gdiv(P[e + dD], lead)
        if not ok: return None
        q[e] = c
        for j, d in enumerate(D):
            P[e + j] = (P[e + j][0] - c[0] * d[0] + c[1] * d[1], P[e + j][1] - c[0] * d[1] - c[1] * d[0])
    if any(c != (0, 0) for c in P): return None
    return q
ks = eval(sys.argv[1]); n0 = int(sys.argv[2])
Q1, Q2, G = build(ks)
G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
w0, ms = horizon(G2)
P, lo = lp_to_poly(G2)
total = 0; report = []
m = n0
while m >= 1:
    D = [(1, 0)] + [(0, 0)] * (m - 1) + [(1, 0)]          # t^m + 1
    e = 0
    while True:
        q = poly_div_exact(P, D)
        if q is None: break
        P = q; e += 1
    phi = m if m > 1 else 1     # phi(2m) = m for m a power of 2 (m>=1): phi(2)=1 ok
    total += phi * e; report.append((2 * m, e, phi * e))
    m //= 2
D = [(-1, 0), (1, 0)]                                       # t - 1
e = 0
while True:
    q = poly_div_exact(P, D)
    if q is None: break
    P = q; e += 1
total += e; report.append((1, e, e))
cof = {i: c for i, c in enumerate(P) if c != (0, 0)}
wc, msc = horizon(cof) if cof else (None, None)
print(f"ks={ks} horizon n0={n0}: w0(G'') = {w0}, m* = {ms:.0f}")
print("  orders of vanishing at zeta_{2m}: " + ", ".join(f"2m={a}: e={b} (contributes {c})" for a, b, c in report))
print(f"  sum phi(2m) e_m = {total}  ==  w0 ? {total == w0};   cofactor: w0 = {wc} (0 means no 2-adically small roots remain), m* = {msc}")
