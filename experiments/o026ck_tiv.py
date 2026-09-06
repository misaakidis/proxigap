"""O026 §101 — TIV at rung 3 is an exponential-sum theorem over the subgroup.

Setting: p > 3 prime, 2h | p - 1, H = mu_{2h} in F_p^x, classes {x, -x} with representatives x_s (s = 1..h). A pair-free T
chooses, per class, nothing, x_s or -x_s. Power sums p_k(T) = sum x^k are additive, and e3(T) = 0 in F_p iff
Phi(p1,p2,p3) := p1^3 - 3 p1 p2 + 2 p3 = 0, a graph surface S: p3 = (3 p1 p2 - p1^3)/2 with p^2 points.

(a) PRODUCT FORMULA [P]: G(a,b,c) := sum_{T pair-free} psi(a p1 + b p2 + c p3) = prod_s (1 + 2 psi(b x_s^2) cos(2 pi (a x_s + c x_s^3)/p)).
(b) EXACT COUNT [P]: #{T : e3(T) = 0} = p^{-3} sum_{a,b,c} G(a,b,c) conj(S^(a,b,c)), S^ = p^2 [a=b=0] for c = 0 and |S^| = p for c != 0.
    Hence #silent = 3^h/p + E,  |E| <= p * max_{(a,b,c) != 0} |G(a,b,c)|.
(c) FACTOR INEQUALITIES [P]: for b != 0, |G| <= 3^h exp(-(2/9) sum_s (1 - |cos(2 pi b x_s^2/p)|)) and
    sum_s (1 - |cos|) >= (h - Re sum_{x in mu_h} psi(2 b x))/4  (1 - |c| >= (1 - c^2)/2);  for b = 0, (a,c) != 0,
    |G| <= 3^h exp(-(1/3) sum_s (1 - cos(2 pi (a x_s + c x_s^3)/p))) and sum_s (1 - cos) = h - (1/2) Re sum_{x in H} psi(a x + c x^3).
    With Bourgain-Glibichuk-Konyagin (|sum_{x in mu_h} psi(2bx)| < h p^{-delta}) and Bourgain's Mordell estimate
    (|sum_{x in H} psi(ax + cx^3)| < 2h p^{-delta}, both for h > p^eps) this gives |G| <= 3^h e^{-h/36} for p^{-delta} <= 1/2.
(d) FIXED SIZE [P]: with weights y^{|T|}, |y| = r, the same factor bound holds with phase shifted by arg y; the circle integral
    extracts #{|T| = n, silent} = C(h,n) 2^n / p + E_n, |E_n| <= p (1+2r)^h e^{-c_r h} r^{-n}.
Asserted: (a),(b),(d) exactly at p = 17 (h = 8, full enumeration); (a) at p = 97 (h = 16) against enumeration for n = 4, 5;
(c) at every nonzero frequency for p = 17, 97; the measured error ratio E/(3^h/p) and max |G|/3^h at p = 17, 97, 257.
"""
import numpy as np, itertools, math, cmath, sys

def order_elem(N, p):
    for g in range(2, p):
        if pow(g, N, p) == 1 and all(pow(g, N//q, p) != 1 for q in range(2, N+1) if N % q == 0 and all(q % d for d in range(2, q))): return g

def setup(p, h):
    g = order_elem(2*h, p); xs = np.array([pow(g, t, p) for t in range(h)], dtype=np.int64)
    return xs

def Ghat_batch(xs, p, A, B, C, y=1.0):
    """G(a,b,c) for arrays A,B,C (shape (M,)); returns complex (M,)"""
    x2 = (xs*xs) % p; x3 = (xs**3) % p
    ph_b = np.exp(2j*np.pi*((B[:, None]*x2[None, :]) % p)/p)
    th = 2*np.pi*((A[:, None]*xs[None, :] + C[:, None]*x3[None, :]) % p)/p
    return np.prod(1 + 2*y*ph_b*np.cos(th), axis=1)

def Shat(p, A, B, C):
    out = np.zeros(len(A), complex)
    z = (C == 0); out[z & (A == 0) & (B == 0)] = p*p
    nz = ~z
    if nz.any():
        a, b, c = A[nz], B[nz], C[nz]
        inv3c = np.array([pow(int(3*cc), -1, p) for cc in c]); u0 = (-2*b*inv3c) % p
        inv2 = pow(2, -1, p)
        out[nz] = p*np.exp(2j*np.pi*((a*u0 - c*(u0**3 % p)*inv2) % p)/p)
    return out

def fourier_count(xs, p, y=1.0, chunk=200000):
    h = len(xs); total = 0; maxG = 0.0
    idx = np.arange(p**3)
    for st in range(0, p**3, chunk):
        I = idx[st:st+chunk]; A = I // (p*p); B = (I // p) % p; C = I % p
        G = Ghat_batch(xs, p, A, B, C, y); S = Shat(p, A, B, C)
        total += np.sum(G*np.conj(S))
        mask = ~((A == 0) & (B == 0) & (C == 0))
        if mask.any(): maxG = max(maxG, float(np.abs(G[mask]).max()))
    return total/p**3, maxG

# (a),(b),(d) at p = 17, h = 8: full enumeration
p, h = 17, 8; xs = setup(p, h)
cnt_all = 0; cnt_n = [0]*(h+1)
for choice in itertools.product((0, 1, 2), repeat=h):
    T = [int(xs[s]) if c == 1 else int(p - xs[s]) for s, c in enumerate(choice) if c]
    p1 = sum(T) % p; p2 = sum(x*x for x in T) % p; p3 = sum(x**3 for x in T) % p
    if (p1**3 - 3*p1*p2 + 2*p3) % p == 0: cnt_all += 1; cnt_n[len(T)] += 1
fc, maxG = fourier_count(xs, p)
assert abs(fc.real - cnt_all) < 1e-6 and abs(fc.imag) < 1e-6, (fc, cnt_all)
print(f"(b) p=17 h=8: enumeration {cnt_all} = Fourier count {fc.real:.6f}; main term 3^h/p = {3**h/p:.2f}; max|G|/3^h = {maxG/3**h:.4f}")
for n in (4, 5, 6):
    r = n/(2*(h-n)); K = 48; acc = 0
    for k in range(K):
        y = r*cmath.exp(2j*math.pi*k/K); acc += fourier_count(xs, p, y)[0]/y**n
    cn = (acc/K).real; assert abs(cn - cnt_n[n]) < 1e-4, (n, cn, cnt_n[n])
print("(d) p=17: fixed-size counts by the circle integral equal the enumeration for n = 4, 5, 6 [P, asserted]")

# (c) factor inequalities at every nonzero frequency, p = 17 and p = 97
for p, h in ((17, 8), (97, 16)):
    xs = setup(p, h); x2 = (xs*xs) % p; x3 = (xs**3) % p
    I = np.arange(1, p**3); A = I // (p*p); B = (I // p) % p; C = I % p
    G = np.abs(Ghat_batch(xs, p, A, B, C))
    phi = 2*np.pi*((B[:, None]*x2[None, :]) % p)/p; th = 2*np.pi*((A[:, None]*xs[None, :] + C[:, None]*x3[None, :]) % p)/p
    bound_b = 3**h*np.exp(-(2/9)*np.sum(1 - np.abs(np.cos(phi)), axis=1))
    bound_0 = 3**h*np.exp(-(1/3)*np.sum(1 - np.cos(th), axis=1))
    bound = np.where(B != 0, bound_b, bound_0)
    assert (G <= bound*(1 + 1e-9) + 1e-9).all()
    # the subgroup-sum identities behind the bounds
    sub = np.array([np.sum(1 - np.abs(np.cos(2*np.pi*((b*x2) % p)/p))) for b in range(1, p)])
    sums = np.array([(h - np.sum(np.cos(2*np.pi*((2*b*x2) % p)/p)))/4 for b in range(1, p)])
    assert (sub >= sums - 1e-9).all()
    print(f"(c) p={p} h={h}: factor inequalities hold at all {p**3-1} nonzero frequencies; min_b sum(1-|cos|)/h = {sub.min()/h:.3f}")

# (a) product formula against enumeration at p = 97, h = 16, fixed sizes n = 4, 5 (y-coefficient), three random frequencies
p, h = 97, 16; xs = setup(p, h); rng = np.random.default_rng(1)
for n in (4, 5):
    sets = [[int(xs[s]) if e == 0 else int(p - xs[s]) for s, e in zip(S, eps)] for S in itertools.combinations(range(h), n) for eps in itertools.product((0, 1), repeat=n)]
    P = np.array([[sum(T) % p, sum(x*x for x in T) % p, sum(x**3 for x in T) % p] for T in sets])
    for _ in range(3):
        a, b, c = (int(v) for v in rng.integers(0, p, 3))
        direct = np.sum(np.exp(2j*np.pi*((a*P[:, 0] + b*P[:, 1] + c*P[:, 2]) % p)/p))
        K = 40; acc = 0; r = 0.5
        for k in range(K):
            y = r*cmath.exp(2j*math.pi*k/K); acc += Ghat_batch(xs, p, np.array([a]), np.array([b]), np.array([c]), y)[0]/y**n
        assert abs(acc/K - direct) < 1e-6*max(1, abs(direct)), (n, a, b, c, acc/K, direct)
print("(a) p=97 h=16: product formula matches enumeration at fixed sizes n = 4, 5 [P, asserted]")

# error ratio at p = 97 (h = 16) and p = 257 (h = 128)
for p, h in ((97, 16), (257, 128)):
    xs = setup(p, h); fc, maxG = fourier_count(xs, p)
    main = 3**h/p; E = fc.real - main
    print(f"    p={p} h={h}: #silent (Fourier, exact) = main 3^h/p × (1 + {E/main:+.3e}); max|G|/3^h = {maxG/3**h:.3e}; bound p·max|G|/(3^h/p) = {p*p*maxG/3**h:.3e}; e^(-h/36) = {math.exp(-h/36):.3e}")
print("OK")
