"""NS1003 §103 — WHERE THE RESIDUAL LANDS, AND THE PRIME.  Notation of §102: at a fold (d′,h) → (2d′,2h), x + σx = Σ_{m even} term_m with
term_m = 2ζ^{m/2} p_m e_{h−1−m}(V_{d′}); trunk = term_{h/2} (the central q-binomial), residual = Σ_{m ≠ h/2} term_m.  Checked exactly:
  (a) the residual's leading-order cancellation is collective, not pairwise: pairing (m, m + h/2) (phases differing by ζ_8) does NOT cancel
      at leading order for all m, and the residual's band digit exceeds the minimum pair-sum digit    ((4,64)→(8,128), (8,128)→(16,256));
      measured landings (band digits at the Tr level): trunk 11, 13; residual 13, 14; single terms from 10, 12;
  (b) size exclusion of a prime: for x = e_j(T) ≠ 0 at conductor 2h, |N(x)| ≤ C(|T|,j)^h, so a prime ℓ > C(h,⌊h/2⌋)^h cannot divide N(x),
      i.e. x ≢ 0 modulo every prime of ℤ[ζ_{2h}] above ℓ; for the named prime r = r_{BLS12-381} this holds at 2h ≤ 32 and fails from 2h = 64
      (log2 C(h,h/2)^h = 49.0, 218.4, 933.2 at h = 8, 16, 32 against log2 r = 254.857); exact: the largest |N(e_j(T))| over all 2^6·8 signed
      sections of every two-wall set at h = 8 is far below r.
Runs in ≈ 1 min."""
import sys, os, time, itertools
from math import comb, log2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003az_component import val
t0 = time.time(); fails = []
def check(c, m):
    if not c: fails.append(m); print("  FAIL:", m, flush=True)
def v2(x): return (x & -x).bit_length() - 1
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
def layers_packed_all(T, h, jmax):
    FB = h + 8; n = 2 * h; mask = (1 << (FB * n)) - 1; N = [0] * (jmax + 1); N[0] = 1
    for s in T:
        sh = FB * s; sh2 = FB * (n - s)
        for jj in range(min(jmax, len(T)), 0, -1): x = N[jj - 1]; N[jj] += ((x << sh) | (x >> sh2)) & mask
    f = (1 << FB) - 1; return [[((N[t] >> (FB * c)) & f) - ((N[t] >> (FB * (c + h))) & f) for c in range(h)] for t in range(jmax + 1)]
def band(x, h):
    q = h // 4; comp = [x[q * m] for m in range(4)]
    r = [sum(comp[m] * comb(m, i) for m in range(4)) for i in range(4)]
    return min((i + 4 * v2(r[i]) if r[i] else 10**6) for i in range(4))
def conj(A, a, h):
    out = [0] * h
    for c, x in enumerate(A):
        if x:
            cc = (a * c) % (2 * h); sg = 1
            if cc >= h: cc -= h; sg = -1
            out[cc] += sg * x
    return out
def norm(A, h):
    N = unit(h)
    for a in range(1, 2 * h, 2): N = cmul(N, conj(A, a, h), h)
    assert all(x == 0 for x in N[1:]); return N[0]
# (a)
oka = True
for dp, h in [(4, 64), (8, 128)]:
    Ph = layers_packed_all(list(range(h)), h, h); Lv = layers_packed_all([v for v in range(h) if v not in (0, dp)], h, h - 2)
    terms = {m: [2 * c for c in cmul(cshift(Ph[m], m // 2, h), Lv[h - 1 - m], h)] for m in range(2, h, 2)}
    resid = [0] * h
    for m in terms:
        if m != h // 2: resid = add(resid, terms[m])
    bt, br = band(terms[h // 2], h), band(resid, h); bmin = min(band(terms[m], h) for m in terms if m != h // 2)
    pairs = [(band(terms[m], h), band(terms[m + h // 2], h), band(add(terms[m], terms[m + h // 2]), h)) for m in range(2, h // 2, 2)]
    pairwise = all(p[2] > min(p[0], p[1]) for p in pairs); minpair = min(p[2] for p in pairs)
    oka = oka and (not pairwise) and br > minpair and br > bt and bmin < bt
    print(f"(a) ({dp},{h})→({2*dp},{2*h}): trunk {bt}, residual {br}, min single term {bmin}, pairwise (m,m+h/2) cancellation: {pairwise}, min pair-sum {minpair} < residual: {br > minpair}  [{time.time()-t0:.0f}s]", flush=True)
check(oka, "collective cancellation")
# (b)
r = 52435875175126190479447740508185965837690552500527637822603658699938581184513   # r_{BLS12-381}
okb = True; rows = []
for h in (8, 16, 32):
    b = h * log2(comb(h, h // 2)); rows.append((h, round(b, 1))); okb = okb and ((b < log2(r)) == (h <= 16))
print(f"(b) log2 C(h,h/2)^h = {rows} against log2 r = {log2(r):.3f}: the named prime is size-excluded at 2h ≤ 32 and not from 2h = 64: {okb}", flush=True)
h = 8; j = 3; best = 0
for d in range(1, 8):
    V = [v for v in range(h) if v not in (0, d)]
    for signs in itertools.product((0, 1), repeat=len(V)):
        T = [v + h * s for v, s in zip(V, signs)]; x = layers_packed_all(T, h, j)[j]
        if any(x): best = max(best, abs(norm(x, h)))
okb = okb and best < r and best <= comb(6, 3) ** 8
print(f"(b) h=8: max |N(e_3(T))| over all signed sections of all two-wall sets = 2^{log2(best):.1f} ≤ C(6,3)^8 = 2^{8*log2(comb(6,3)):.1f} < r: {best < r}  [{time.time()-t0:.0f}s]", flush=True)
check(okb, "size exclusion")
print("FAIL" if fails else "PASS", f"[{time.time()-t0:.0f}s]", flush=True)
