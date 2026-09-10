"""NS1003 §109 — THE COMPLEMENT IDENTITY.  Over ℤ/2h, ∏_{s<2h}(1 + ζ^s X) = 1 − X^{2h}, hence for every T ⊂ ℤ/2h and every j < 2h:
    e_j(T) = (−1)^j · h_j(ζ^s : s ∈ T^c),   T^c = ℤ/2h ∖ T   (exact).
For a section T = ([0,h)∖W_0 ∖ F) ∪ (F + h), the complement is W_0 ∪ F ∪ ([h,2h) ∖ (F+h)): the walls, the flipped points, and the antipodal
half with the flips' antipodes removed — the crystal.  Checked exactly for random sections of two-, three- and four-wall sets at h = 32, 64, all j ≤ h/2."""
import sys, os, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def unit(h): return [1] + [0] * (h - 1)
def cshift(A, s, h):
    out = [0] * h
    for c, x in enumerate(A):
        cc = c + s; sg = 1
        while cc >= h: cc -= h; sg = -sg
        while cc < 0: cc += h; sg = -sg
        out[cc] += sg * x
    return out
def add(A, B): return [a + b for a, b in zip(A, B)]
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def hseries(S, h, rmax):     # h_r(ζ^s : s ∈ S), r ≤ rmax, exact in Z[ζ]
    ser = [unit(h)] + [[0] * h for _ in range(rmax)]
    for s in S:
        for r in range(1, rmax + 1): ser[r] = add(ser[r], cshift(ser[r - 1], s % (2 * h), h))
    return ser
random.seed(9); ok = True
for h in (32, 64):
    for W0 in ([0, 16], [0, 5, 17], [0, 3, 8, 21]):
        V = [v for v in range(h) if v not in W0]
        for trial in range(3):
            F = sorted(random.sample(V, random.randint(0, len(V))))
            T = [s + (h if s in F else 0) for s in V]
            Tc = sorted(set(range(2 * h)) - set(T))
            L = layers_packed_all(T, h, h // 2); H = hseries(Tc, h, h // 2)
            for j in range(0, h // 2 + 1):
                ok = ok and L[j] == (H[j] if j % 2 == 0 else [-x for x in H[j]])
        print(f"h={h} W0={W0}: e_j(T) = (−1)^j h_j(ζ^(T^c)) for 3 random sections, j ≤ h/2: {ok}  [{time.time()-t0:.0f}s]", flush=True)
check(ok, "complement identity")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
