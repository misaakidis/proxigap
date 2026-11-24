"""Jacobi phase equidistribution and coset character sums over mu_M.

T1: for primes p = 1 mod M (several), chi a character of order M, Jacobi sums J(chi^a, chi^b) = sum_x chi^a(x) chi^b(1 - x) for
    a, b, a + b != 0 mod M; theta = arg(J / sqrt p).  |J| = sqrt p is checked; equidistribution is tested by the moments
    |E e^{ik theta}| (k = 1..4) against the random-sample size 1/sqrt(#samples).
T2: S(c, x) = sum_{t in mu_M} chi(x - c t) for chi of order p - 1 (a generator character), over random c, x with x not in c mu_M.
    Random-walk prediction for independent phases: E|S|^2/M = 1, E|S|^4/M^2 = 2 - 1/M (complex Gaussian limit 2), uniform arg.
    Control: the same sum over a random M-subset of F_p^* in place of the coset.
usage: python3 jacobi.py M nprimes pmin samples seed
"""
import sys, cmath, math, random
M, NPR, PMIN, SAMP, SEED = map(int, sys.argv[1:6])
rng = random.Random(SEED)


def isprime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def primroot(p):
    fac = []; m = p - 1; d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // f, p) != 1 for f in fac))


primes = []; q = PMIN + (1 - PMIN) % M
while len(primes) < NPR:
    if isprime(q):
        primes.append(q)
    q += M
print(f"M={M}: primes {primes[0]}..{primes[-1]} ({len(primes)})", flush=True)

# T1
mom = [0j] * 5; cnt = 0; maxdev = 0.0
for p in primes:
    g = primroot(p); ind = [0] * p; x = 1
    for k in range(p - 1):
        ind[x] = k; x = x * g % p
    zM = [cmath.exp(2j * math.pi * j / M) for j in range(M)]
    for a in range(1, M):
        for b in range(1, M):
            if (a + b) % M == 0:
                continue
            J = 0j
            for x in range(2, p):
                J += zM[(a * ind[x] + b * ind[(1 - x) % p]) % M]
            maxdev = max(maxdev, abs(abs(J) / math.sqrt(p) - 1))
            th = cmath.phase(J)
            for k in range(1, 5):
                mom[k] += cmath.exp(1j * k * th)
            cnt += 1
print(f"  T1 Jacobi sums of order {M}: {cnt} sums, max | |J|/sqrt p - 1 | = {maxdev:.2e}; |E e^(ik theta)| for k=1..4: "
      f"{[round(abs(mom[k]) / cnt, 4) for k in range(1, 5)]} (random-sample size {1 / math.sqrt(cnt):.4f})", flush=True)

# T2
for p in primes[:3]:
    g = primroot(p); ind = [0] * p; x = 1
    for k in range(p - 1):
        ind[x] = k; x = x * g % p
    w = pow(g, (p - 1) // M, p); muM = [pow(w, t, p) for t in range(M)]
    tw = 2 * math.pi / (p - 1)
    res = {}
    for label in ('coset', 'random set'):
        m2 = m4 = 0.0; am = [0j] * 5; n = 0
        while n < SAMP:
            c = rng.randrange(1, p); x0 = rng.randrange(1, p)
            pts = [c * t % p for t in muM] if label == 'coset' else rng.sample(range(1, p), M)
            if x0 in pts:
                continue
            S = sum(cmath.exp(1j * tw * ind[(x0 - h) % p]) for h in pts)
            r2 = abs(S) ** 2 / M; m2 += r2; m4 += r2 * r2
            for k in range(1, 5):
                am[k] += cmath.exp(1j * k * cmath.phase(S))
            n += 1
        res[label] = (m2 / n, m4 / n, [round(abs(am[k]) / n, 3) for k in range(1, 5)])
    print(f"  T2 p={p}: coset sums E|S|^2/M = {res['coset'][0]:.3f}, E|S|^4/M^2 = {res['coset'][1]:.3f}, |E e^(ik arg)| "
          f"{res['coset'][2]} | random-set control {res['random set'][0]:.3f}, {res['random set'][1]:.3f}, "
          f"{res['random set'][2]} | prediction 1, {2 - 1 / M:.3f}, ~{1 / math.sqrt(SAMP):.3f}", flush=True)
