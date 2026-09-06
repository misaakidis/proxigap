"""O026 §102 — TIV improved by the geometry: the error has two sources (shadow and signs), the extremal frequency is the
shadow's subset-sum frequency, every rung is covered, and for h > sqrt(p) the constants are explicit (Gauss, Weil).

(a) CONVEXITY [P]: |1 + 2 e^{i phi} cos theta|^2 = 1 + 4c^2 + 4c cos phi (c = cos theta) is convex in c, so its maximum on
    [-1,1] is at c = ±1: |G(a,b,c)| <= prod_s sqrt(5 + 4|cos(2 pi b x_s^2/p)|), a bound depending on the SHADOW frequency b
    only.  Measured: the argmax over all nonzero frequencies is a pure-shadow frequency (0,b,0) at p = 17 and p = 97.
(b) ALL RUNGS [P]: e_j = 0 is a graph over (p_1..p_{j-1}); the class-product formula with phase f(x) = sum_k a_k x^k gives
    #{T : e_j(T) = 0} = p^{-j} sum_k G(k) conj(S_j^(k)) exactly; asserted by enumeration at p = 17, h = 8 for j = 3, 4
    (the trivially silent sets of size < j are included in the count).  The worst frequency at rung 4 is a pure fourth-power
    frequency: it sees only the second fold mu_{2h/4}.
(c) EXPLICIT BOUNDS [P]: via characters of index m, |sum_{x in mu_h} psi(bx)| <= sqrt(p) + 1/m (Gauss sums) and
    |sum_{x in H} psi(ax + cx^3)| <= 3 sqrt(p) + 1/m' (Weil, twisted cubic sums), asserted at p = 97, 257.  Hence, for
    h > sqrt(p) + 1:  max_{k != 0} |G| <= 3^h exp(-(h - sqrt(p) - 1)/18)  and the relative error of the silent count is
    <= p^2 exp(-(h - sqrt(p) - 1)/18): TIV at rung 3 with EXPLICIT constants whenever h >= sqrt(p) + 1 + 36 ln p + 18 ln 2.
    Deployed fields: BabyBear (p = 2^31 - 2^27 + 1, 2-adicity 27) is covered for h >= 2^16; Goldilocks (p = 2^64 - 2^32 + 1,
    h <= 2^31 < sqrt(p) = 2^32) is not, and needs the p^{1/3}..p^{1/2} subgroup literature or Bourgain.
"""
import numpy as np, itertools, math

def order_elem(N, p):
    for g in range(2, p):
        if pow(g, N, p) == 1 and all(pow(g, N//q, p) != 1 for q in range(2, N+1) if N % q == 0 and all(q % d for d in range(2, q))): return g

def newton_e(ps, j, p):
    e = [1] + [0]*j
    for jj in range(1, j+1):
        acc = sum((-1)**(i-1)*e[jj-i]*ps[i-1] for i in range(1, jj+1)); e[jj] = (acc*pow(jj, -1, p)) % p
    return e[j]

# (b) all rungs at p = 17, h = 8
p, h = 17, 8; g = order_elem(2*h, p); xs = np.array([pow(g, t, p) for t in range(h)])
J = 4; cnt = {j: 0 for j in range(1, J+1)}
for choice in itertools.product((0, 1, 2), repeat=h):
    T = [int(xs[s]) if c == 1 else int(p - xs[s]) for s, c in enumerate(choice) if c]
    ps = [sum(pow(x, k, p) for x in T) % p for k in range(1, J+1)]
    for j in range(1, J+1):
        if newton_e(ps, j, p) == 0: cnt[j] += 1
worst = {}
for j in (3, 4):
    grid = np.zeros((p,)*j)
    for u in itertools.product(range(p), repeat=j):
        if newton_e(list(u), j, p) == 0: grid[u] = 1
    Sh = np.fft.fftn(grid).reshape(-1)          # sum_u 1_S(u) e^{-2 pi i <k,u>/p}
    K = np.array(list(itertools.product(range(p), repeat=j)))
    G = np.ones(len(K), complex)
    for s in range(h):
        x = int(xs[s]); fx = (K@np.array([pow(x, i, p) for i in range(1, j+1)])) % p; fmx = (K@np.array([pow(p-x, i, p) for i in range(1, j+1)])) % p
        G *= 1 + np.exp(2j*np.pi*fx/p) + np.exp(2j*np.pi*fmx/p)
    count = np.sum(G*Sh)/p**j
    assert abs(count.real - cnt[j]) < 1e-6 and abs(count.imag) < 1e-6, (j, count, cnt[j])
    nz = ~(K == 0).all(1); i = np.abs(G[nz]).argmax(); worst[j] = (tuple(int(v) for v in K[nz][i]), float(np.abs(G[nz][i])/3**h))
    print(f"(b) rung {j}: enumeration {cnt[j]} = Fourier identity; trivial (size < j) {sum(math.comb(h, n)*2**n for n in range(j))}; worst frequency {worst[j][0]} with |G|/3^h = {worst[j][1]:.4f}")
assert worst[3][0][0] == 0 and worst[3][0][2] == 0                 # pure shadow at rung 3
assert worst[4][0][:3] == (0, 0, 0)                                  # pure fourth power at rung 4

# (a),(c) at p = 97, h = 16 and p = 257, h = 128
for p, h in ((97, 16), (257, 128)):
    g = order_elem(2*h, p); H = np.array([pow(g, t, p) for t in range(2*h)]); xs = H[:h]; x2 = (xs*xs) % p; x3 = (xs**3) % p
    mu_h = np.array(sorted(set(x2.tolist()))); assert len(mu_h) == h
    m = (p-1)//h; m2 = (p-1)//(2*h)
    gp = max(abs(np.exp(2j*np.pi*(b*mu_h % p)/p).sum()) for b in range(1, p))
    assert gp <= math.sqrt(p) + 1/m + 1e-9
    weil = 0.0
    for a in range(p):
        for c in range(p):
            if a == 0 and c == 0: continue
            weil = max(weil, abs(np.exp(2j*np.pi*((a*H + c*H**3) % p)/p).sum()))
    assert weil <= 3*math.sqrt(p) + 1/m2 + 1e-9
    # convexity bound and the argmax type (full frequency scan at p = 97 only)
    if p == 97:
        best = (0.0, None); conv_ok = True
        for a in range(p):
            for b in range(p):
                phi = 2*np.pi*(b*x2 % p)/p; cb = np.prod(np.sqrt(5 + 4*np.abs(np.cos(phi))))
                for c in range(p):
                    if (a, b, c) == (0, 0, 0): continue
                    G = abs(np.prod(1 + 2*np.exp(1j*phi)*np.cos(2*np.pi*((a*xs + c*x3) % p)/p)))
                    if b and G > cb*(1 + 1e-9): conv_ok = False
                    if G > best[0]: best = (G, (a, b, c))
        shadow = max(abs(np.prod(1 + 2*np.exp(2j*np.pi*(b*x2 % p)/p))) for b in range(1, p))
        assert conv_ok and best[1][0] == 0 and best[1][2] == 0 and abs(best[0] - shadow) < 1e-6*shadow
        print(f"(a) p=97: convexity bound holds at every frequency; argmax is the pure-shadow frequency {best[1]} (|G|/3^h = {best[0]/3**h:.3e})")
    thr = math.sqrt(p) + 1 + 36*math.log(p) + 18*math.log(2)
    print(f"(c) p={p} h={h}: Gauss-period max {gp:.2f} <= sqrt(p)+1/m = {math.sqrt(p)+1/m:.2f}; Weil max {weil:.2f} <= 3sqrt(p)+1/m' = {3*math.sqrt(p)+1/m2:.2f}; explicit relative-error bound p^2 e^(-(h-sqrt p-1)/18) = {p*p*math.exp(-(h-math.sqrt(p)-1)/18):.3e}; nontrivial for h >= {thr:.0f}")
for name, p, adic in (("BabyBear", 2**31 - 2**27 + 1, 27), ("Goldilocks", 2**64 - 2**32 + 1, 32)):
    thr = math.sqrt(p) + 1 + 36*math.log(p) + 18*math.log(2); hmax = 2**(adic-1)
    print(f"    {name}: threshold h >= {thr:.3e}, largest h = 2^{adic-1} = {hmax:.3e}: {'covered' if hmax >= thr else 'not covered (h < sqrt p)'}")
print("OK")
