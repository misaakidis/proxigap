"""Verify the kappa=3 KMS/tau-sheaf identities (session 2026-07-23).

(1) Gauss-collapse:  A_c(t) := Sum_j T_j(t) conj(T_{j-c}(t))
                            =  d * Sum_{r in mu_s\{1}} rho^{-c}(r-1) T_c(lambda(r) t)  + d(p-1)[c=0]
    with lambda(r) = (r+1)/(r-1).
(2) Fixed-shift complete sum I(tau, lvec) = Sum_{t!=0} prod_i T_{tau_i}(l_i t): |I| <= C p^2 (generic + D1).
(3) Fourier re-collapse: Sum_{tau in ker Sigma} prod_i A_{tau_i}(t) = d^5 Sum_m |W_m(t)|^6  (pointwise).
"""
import cmath, math, random

def run(p, d):
    s = (p - 1) // d
    assert (p - 1) % d == 0
    # find generator of F_p^*
    def is_gen(g):
        seen = set(); x = 1
        for _ in range(p - 1):
            x = x * g % p; seen.add(x)
        return len(seen) == p - 1
    g = 2
    while not is_gen(g): g += 1
    # discrete log table
    dlog = {}; x = 1
    for k in range(p - 1):
        dlog[x] = k; x = x * g % p
    e = lambda z: cmath.exp(2j * math.pi * z)
    psi = lambda a: e((a % p) / p)
    def rho(a, j=1):  # rho^j(a), rho of exact order d
        return e(j * dlog[a % p] / d)
    mus = sorted(a for a in range(1, p) if dlog[a] % d == 0)  # mu_s = ker rho
    assert len(mus) == s
    inv = lambda a: pow(a, p - 2, p)

    # T_j(t) for all j, t
    T = [[sum(rho(a, j) * psi(a + t * a * a % p) for a in range(1, p)) for t in range(p)] for j in range(d)]

    # (1) collapse identity
    err1 = 0.0
    for c in range(d):
        for t in range(p):
            lhs = sum(T[j][t] * T[(j - c) % d][t].conjugate() for j in range(d))
            rhs = d * sum(rho(inv(r - 1), -c % d if c else 0) * (rho(r - 1, -c)) ** 0 * rho(r - 1, (-c) % d) * 0 for r in [])  # placeholder
            rhs = d * sum(rho(r - 1, -c) * T[c][(r + 1) * inv(r - 1) % p * t % p] for r in mus if r != 1)
            if c == 0: rhs += d * (p - 1)
            err1 = max(err1, abs(lhs - rhs) / max(1.0, abs(lhs)))
    print(f"p={p} d={d} s={s}: (1) collapse identity max rel err = {err1:.2e}")

    # (2) fixed-shift complete sums
    lam = lambda r: (r + 1) * inv(r - 1) % p
    def I(tau, rs):
        ls = [lam(r) for r in rs]
        return sum(T[tau[0]][ls[0] * t % p] * T[tau[1]][ls[1] * t % p] * T[tau[2]][ls[2] * t % p]
                   for t in range(1, p))
    random.seed(7)
    gen_max = 0.0
    for _ in range(300):
        t1, t2 = random.randrange(1, d), random.randrange(1, d)
        t3 = (-t1 - t2) % d
        if t3 == 0: continue
        rs = [random.choice([r for r in mus if r != 1]) for _ in range(3)]
        gen_max = max(gen_max, abs(I((t1, t2, t3), rs)) / p**2)
    print(f"           (2a) generic stratum: max |I|/p^2 over 300 samples = {gen_max:.3f}")
    d1_max = 0.0
    for _ in range(100):
        c = random.randrange(1, d)
        r1 = random.choice([r for r in mus if r != 1 and inv(r) != 1])
        r3 = random.choice([r for r in mus if r != 1])
        d1_max = max(d1_max, abs(I((c, (-c) % d, 0), (r1, inv(r1), r3))) / p**2)
    print(f"           (2b) D1 (conjugation) locus: max |I|/p^2 over 100 samples = {d1_max:.3f}")

    # (3) Fourier re-collapse, pointwise in t
    W = [[sum(psi(a + t * a * a % p) for a in range(1, p) if dlog[a] % d == (-m) % d and True) for t in range(p)] for m in range(d)]
    # note: rho(a)=e(dlog/d) => rho(a)=e(-m/d) <=> dlog[a] = -m mod d
    A = [[sum(T[j][t] * T[(j - c) % d][t].conjugate() for j in range(d)) for t in range(p)] for c in range(d)]
    err3 = 0.0
    for t in range(0, p, max(1, p // 13)):
        lhs = sum(A[t1][t] * A[t2][t] * A[(-t1 - t2) % d][t] for t1 in range(d) for t2 in range(d))
        rhs = d**5 * sum(abs(W[m][t]) ** 6 for m in range(d))
        err3 = max(err3, abs(lhs - rhs) / max(1.0, abs(lhs)))
    print(f"           (3) tau-Fourier re-collapse to d^5 Sum_m |W_m|^6: max rel err = {err3:.2e}")

for (p, d) in [(61, 6), (97, 8)]:
    run(p, d)
