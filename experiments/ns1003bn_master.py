"""NS1003 §100 — THE MASTER EQUATION.  ζ = ζ_{2h}, p_t = ζ^{C(t,2)}[h;t]_ζ (the q-binomial theorem), and for a layer j′ the polynomial
    Λ_{j′}(x) = Σ_{t≤j′} (−1)^t p_t x^{j′+1−t}        (the truncated q-binomial theorem, reversed; Λ = Λ_{h/2−1} = x^{h/2} L(−1/x)).
For a wall set W_0 ⊂ [0,h) (|W_0| ≥ 1), a flip set F_0 ⊂ [0,h)∖W_0 (the section T = ([0,h)∖W_0) with the signs of F_0 flipped) and
Δ_W[f] the Newton divided difference of f at the nodes {ζ^w : w ∈ W}:
    (Ω)   e_{j′}(T) = (−1)^{j′} Σ_{F ⊂ F_0} 2^{|F|} ζ^{ΣF} · Δ_{W_0 ∪ F}[ x^{|W_0|−2} Λ_{j′} ]
    (Ω_8) e_{j′}(T) ≡ (−1)^{j′} { Δ_{W_0}[·] + 2 Σ_{s∈F_0} ζ^s Δ_{W_0∪{s}}[·] + 4 Σ_{s<s′} ζ^{s+s′} Δ_{W_0∪{s,s′}}[·] }  (mod 8), same bracket.
Checked exactly: (Ω) for W_0 = {0,16}, {0}, {0,16,40}, {0,5,16,37} with |F_0| ≤ 5 and j′ ∈ {h/2−1, h/2−3, h/4+1} at h = 32, 64;
(Ω_8) coefficientwise and on the band for random sections with |F_0| = h/2 − 2 at h = 64 and |F_0| = 40 at h = 128.  Runs in ≈ 1 min."""
import sys, os, time, random
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def unit(h): return [1] + [0] * (h - 1)
def cmul(A, B, h):
    C = [0] * h
    for i, a in enumerate(A):
        if a == 0: continue
        for k, b in enumerate(B):
            if b == 0: continue
            s = i + k
            if s >= h: C[s - h] -= a * b
            else: C[s] += a * b
    return C
def cshift(A, s, h):
    out = [0] * h
    for c, x in enumerate(A):
        cc = c + s; sg = 1
        while cc >= h: cc -= h; sg = -sg
        while cc < 0: cc += h; sg = -sg
        out[cc] += sg * x
    return out
def add(A, B): return [a + b for a, b in zip(A, B)]
def sub(A, B): return [a - b for a, b in zip(A, B)]
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def inv_one_minus(m, h):          # 1/(1 − ζ^m) = (Σ_{i<o/2} ζ^{im})/2, o = order of ζ^m (a power of two ≥ 2)
    m %= 2 * h; assert m
    g = 1
    while (m * g) % (2 * h): g += 1
    o = g; S = [0] * h
    for i in range(o // 2): S = add(S, cshift(unit(h), (i * m) % (2 * h), h))
    return S                       # to be halved after multiplying
def div_node_diff(y, b, a, h):    # y / (ζ^b − ζ^a) = ζ^{−b} · y / (1 − ζ^{a−b})
    z = cmul(y, inv_one_minus(a - b, h), h); z = cshift(z, (-b) % (2 * h), h)
    assert all(c % 2 == 0 for c in z), "non-integral divided difference"
    return [c // 2 for c in z]
def Lambda_vals(P, jp, h, nodes, shift):      # values of x^{shift}·Λ_{j′}(x) at x = ζ^w
    out = []
    for w in nodes:
        v = [0] * h
        for t in range(jp + 1):
            term = cshift(P[t], (w * (jp + 1 - t + shift)) % (2 * h), h)
            v = add(v, term) if t % 2 == 0 else sub(v, term)
        out.append(v)
    return out
def divdiff(vals, nodes, h):      # Newton table
    tab = list(vals); n = len(nodes)
    for level in range(1, n):
        tab = [div_node_diff(sub(tab[i + 1], tab[i]), nodes[i + level], nodes[i], h) for i in range(n - level)]
    return tab[0]
def rhs_omega(P, jp, h, W0, F0, maxF=None):
    r0 = len(W0); tot = [0] * h; Fs = [[]]
    kmax = len(F0) if maxF is None else min(maxF, len(F0))
    from itertools import combinations
    for k in range(kmax + 1):
        for F in combinations(F0, k):
            nodes = list(W0) + list(F)
            dd = divdiff(Lambda_vals(P, jp, h, nodes, r0 - 2), nodes, h)
            term = cshift(dd, sum(F) % (2 * h), h); term = [(2 ** k) * c for c in term]
            tot = add(tot, term)
    return tot if jp % 2 == 0 else [-c for c in tot]
def record_of_section(h, jp, W0, F0):
    T = [s + (h if s in F0 else 0) for s in range(h) if s not in W0]
    return layers_packed_all(T, h, jp)[jp]
random.seed(11); ok = True
for h in (32, 64):
    P = layers_packed_all(list(range(h)), h, h // 2)
    for W0 in ([0, 16], [0], [0, 16, 40 % h], [0, 5, 16, 37 % h]):
        W0 = sorted(set(W0))
        for jp in (h // 2 - 1, h // 2 - 3, h // 4 + 1):
            for trial in range(2):
                F0 = sorted(random.sample([s for s in range(h) if s not in W0], random.randint(0, 5)))
                lhs = record_of_section(h, jp, W0, F0); rhs = rhs_omega(P, jp, h, W0, F0)
                ok = ok and lhs == rhs
    print(f"(Ω) exact at h={h}: wall sets of size 1, 2, 3, 4, layers h/2−1, h/2−3, h/4+1, |F_0| ≤ 5: {ok}  [{time.time()-t0:.0f}s]", flush=True)
check(ok, "master equation exact")
ok8 = True
for h, nF in ((64, 30), (128, 40)):
    P = layers_packed_all(list(range(h)), h, h // 2); jp = h // 2 - 1; W0 = [0, 16]; q = h // 4
    for trial in range(2):
        F0 = sorted(random.sample([s for s in range(h) if s not in W0], nF))
        lhs = record_of_section(h, jp, W0, F0); rhs = rhs_omega(P, jp, h, W0, F0, maxF=2)
        diff = sub(lhs, rhs); ok8 = ok8 and all(c % 8 == 0 for c in diff)
        bl = [lhs[q * m] % 8 for m in range(4)]; br = [rhs[q * m] % 8 for m in range(4)]; ok8 = ok8 and bl == br
        print(f"(Ω_8) h={h}, |F_0|={nF}: e_j(T) ≡ RHS mod 8 coefficientwise: {all(c % 8 == 0 for c in diff)}; band mod 8 = {bl} = {br}; v_8-style ground digit of the band ≠ 0: {any(b for b in bl)}  [{time.time()-t0:.0f}s]", flush=True)
check(ok8, "master equation mod 8")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
