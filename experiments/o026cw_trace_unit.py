"""O026 §113 — the modular residue identified: the trace of a unit of the Gauss-period field.

For p = 1 (mod 2L), H = mu_{2L} in F_p^x with class representatives x_i (i < L), and the class product G(lambda) = prod_i
(1 + 2 cos(2 pi lambda x_i / p)) of §101 (rung 1 = R537's residue):
(a) [P] G(lambda) = sigma_lambda(u0) with u0 := prod_i (1 + zeta^{x_i} + zeta^{-x_i}) in Z[zeta_p]^+, and
        u0 = zeta^{-sum x_i} · sigma_3(eta)/eta,   eta := prod_i (1 - zeta^{x_i}) a cyclotomic unit,
    so u0 is a unit (N(u0) = 1), the multiplicative 3-cocycle of eta — the analogue at the unramified place of §98's
    additive cocycle sigma_3(e1)/e1 = p2 - e2 at the ramified place.
(b) [P] u0 is H-invariant, hence lies in the Gauss-period field K = Q(zeta_p)^H of degree m = (p-1)/2L, and
        1 + #TIV = (3^L + Tr_{Q(zeta_p)/Q}(u0))/p = (3^L + 2L · Tr_{K/Q}(u0))/p.
    TIV-freeness  <=>  Tr_{K/Q}(u0) = (p - 3^L)/2L.
(c) [P] If ord_p(3) | 2L (3 in H), sigma_3 permutes the classes and u0 is ± a root of unity: the count is explicit,
    Tr(u0) in {-1, p-1, 1, 1-p}.  At the Fermat primes 17, 257 (H = F_p^x) Tr(u0) = 1 - p.
(d) [T] Checks: trace integrality; count identity against brute force (p = 17, 97, 65537) and the exact Fourier count (p = 257);
    the unit identity to 1e-12; N(u0) = 1 at L <= 16; H-invariance; TIV-freeness at p = 65537, L = 8: Tr = p - 3^8 = 58976.
The identification is exact and circular as a computation (expanding u0 recovers the count); its content is that the
residue is the arithmetic of one unit of the period field, not a random variable.
"""
import numpy as np, itertools, random
random.seed(3)
def order_elem(N, p):
    while True:
        a = random.randrange(2, p); g = pow(a, (p-1)//N, p)
        if pow(g, N//2, p) != 1: return g
def run(p, L, brute=True, fourier_check=None):
    N = 2*L; g = order_elem(N, p); xs = [pow(g, i, p) for i in range(L)]; z = np.exp(2j*np.pi/p)
    lam = np.arange(1, p); Gl = np.prod(1 + 2*np.cos((np.outer(lam, xs) % p)*(2*np.pi/p)), axis=1)
    tr = Gl.sum(); assert abs(tr - round(tr)) < 1e-6*max(1, abs(tr)); tr = round(tr)
    count = (3**L + tr)/p; assert abs(count - round(count)) < 1e-9*max(1, count); count = round(count)
    # unit identity and H-invariance on sampled lambda
    for l in [int(x) for x in random.sample(list(lam), min(40, len(lam)))]:
        eta = np.prod([1 - z**((l*x) % p) for x in xs]); eta3 = np.prod([1 - z**((3*l*x) % p) for x in xs])
        assert abs(z**((-l*sum(xs)) % p)*eta3/eta - Gl[l-1]) < 1e-9*max(1, abs(Gl[l-1]))
    H = [pow(g, i, p) for i in range(N)]
    for h in random.sample(H, min(5, len(H))):
        for l in random.sample(list(lam), min(5, len(lam))): assert abs(Gl[(l*h) % p - 1] - Gl[l-1]) < 1e-9*max(1, abs(Gl[l-1]))
    if L <= 16: assert abs(np.sum(np.log(np.abs(Gl)))) < 1e-7*p          # N(u0) = ±1: sum of log|conjugates| = 0
    if brute:
        cnt = sum(1 for v in itertools.product((-1, 0, 1), repeat=L) if sum(a*b for a, b in zip(v, xs)) % p == 0)
        assert cnt == count
    ord3 = next(k for k in range(1, p) if pow(3, k, p) == 1)
    return tr, count, ord3
tr, c, o = run(17, 8); assert tr == 1 - 17 and o % 16 == 0
print(f"(c) p=17  L=8:   Tr(u0) = {tr} = 1 − p (3 in H, ord_p(3)={o}); 1 + #TIV = {c} = (3^8 + Tr)/17 [T]")
tr, c, o = run(97, 16); print(f"(d) p=97  L=16:  Tr(u0) = {tr}; 1 + #TIV = {c} (brute force agrees); ord_p(3)={o} (3 not in H)")
tr, c, o = run(257, 128, brute=False); assert tr == 1 - 257
print(f"(c) p=257 L=128: Tr(u0) = {tr} = 1 − p (H = F_p^x); 1 + #TIV = (3^128 + Tr)/257 exactly [T]")
tr, c, o = run(65537, 8); assert c == 1 and tr == 65537 - 3**8
print(f"(b) p=65537 L=8: Tr(u0) = {tr} = p − 3^8: TIV-FREE ⟺ Tr_K(u0) = (p − 3^L)/2L = {tr//16}; ord_p(3) = {o} [T]")
print("(a) u0 = zeta^{-sum x} · sigma_3(eta)/eta, a unit of the Gauss-period field; N(u0) = 1; H-invariant [P, checked]")
print("OK")
