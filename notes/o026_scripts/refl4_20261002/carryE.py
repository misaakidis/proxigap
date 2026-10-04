# Verify: carry(G'') = x^M * carry(K) + Kbar * sum_{e_m odd} rho_m x^{M-m}  =>  h = min(w0 - m_odd, M + h_K) barring cancellation.
# E = product of exact cyclotomic factors (t-1)^{e_0} prod (t^m+1)^{e_m}, M = e_0 + sum m e_m, K = G''/E the cofactor.
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resid import integer_G, x_coeffs, v2
from resid2 import exact_mult

def divide(f, m):            # exact division of Laurent f by t^m + 1 (m>=1) or by t - 1 (m == 0)
    lo = min(f); P = [0] * (max(f) - lo + 1)
    for e, g in f.items(): P[e - lo] = g
    if m == 0:
        H = [0] * (len(P) - 1)
        for i in range(len(P) - 1, 0, -1):
            c = P[i]; H[i - 1] = c; P[i] -= c; P[i - 1] += c
    else:
        H = [0] * (len(P) - m)
        for i in range(len(P) - 1, m - 1, -1):
            c = P[i]; H[i - m] = c; P[i] -= c; P[i - m] -= c
    assert not any(P)
    return {i + lo: g for i, g in enumerate(H) if g}

def mult_tminus1(f):
    e = 0
    while sum(f.values()) == 0:
        f = divide(f, 0); e += 1
    return e, f

for ks in [[61, 53, 13, -39, -31, 5, -27], [33, -19, 21, 49, 57, 41, -3], [-43, 49, 57, 5, 9, 37, 41],
           [21, 53, 9, -47, -3, 13, -31], [17, -31, 57, -23, -55, -39, 5], [29, -55, -3, 41, 13, -59, 45],
           [45, 61, 29, 9, 33, -23, -63], [-11, -27, -3, -59, 13, -19, 25]]:
    n0 = 64
    f = integer_G(ks)
    c = x_coeffs(f)
    w0 = next(j for j in range(len(c)) if c[j] % 2)
    h = next(j for j in range(w0) if c[j] % 4)
    e0, K = mult_tminus1(dict(f))
    M = e0; es = {}; m_odd = None
    for m in (1, 2, 4, 8, 16, 32, 64):
        e = exact_mult(K, m)
        for _ in range(e): K = divide(K, m)
        es[m] = e; M += m * e
        if e % 2: m_odd = m
    if e0 % 2: m_odd = max(m_odd or 0, 0) if m_odd is None else m_odd   # t-1 has "m = 0"; finest odd rung is max over odd e
    ck = x_coeffs(K)
    wK = next(j for j in range(len(ck)) if ck[j] % 2)
    hK = next((j for j in range(wK) if ck[j] % 4), wK)
    # finest odd rung in the ordering 0 < 1 < 2 < ... (0 means t-1); formula uses the largest m with e_m odd
    odd_rungs = [m for m, e in es.items() if e % 2] + ([0] if e0 % 2 else [])
    mo = max(odd_rungs) if odd_rungs else None
    pred = min([w0 - mo] if mo is not None else [] + [M + hK]) if mo is not None else M + hK
    pred = min(w0 - mo, M + hK) if mo is not None else M + hK
    print(f"ks={ks} w0={w0} h={h} | e0={e0} e={es} M={M} w_K={wK} h_K={hK} m_odd={mo} | w0-m_odd={w0-mo if mo is not None else None} M+h_K={M+hK} -> predicted h={pred}  match={pred==h}")
