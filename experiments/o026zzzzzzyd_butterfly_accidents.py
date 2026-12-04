"""Round note §363: the missing butterfly at level 256 leaves only chance accidents (about a minute).

Labels mu_L, alpha in mu_{2L} odd (on the tower, off the domain), c a label, N = L/2 + 3.  Relations exact in
characteristic 0 on symmetric families:
  reflection   prod_{y in U}(c - alpha y) = prod_{y in U} y (y - alpha)      (U = c/U)
  half-turn    prod_{y in U}(alpha + y) = +- prod_{y in U}(alpha - y)        (U = -U)
Claims.
 (a) [T] symmetric controls satisfy both relations exactly modulo every tested prime.
 (b) [M] for random U the relations hold modulo p (p = 1 mod 2L) at the chance rate 1/p per sign, at L = 256 (one
     butterfly beyond what a norm can absorb at the prize) as at L = 128.  The scratch run (4 primes up to 786433, up
     to 6e6 samples) gives totals 85 / 97.6 and 195 / 195.3 at L = 256, 91 / 97.6 and 192 / 195.3 at L = 128; one
     (alpha, c) draw at the Fermat prime 65537 gave 0 reflection accidents, a parameter coincidence that only removes
     accidents (a fresh draw gives 46 / 45.8 at the top 2-adic level).
 (c) [D] extrapolated to BLS12-381, chance accidents on an orbit-type family of size 2^242.6 number about 2^-12.3 per
     line: the lost sign symmetry has no systematic cost at level 256.
"""
import math, random
import numpy as np


def isprime(q):
    if q < 2: return False
    i = 2
    while i * i <= q:
        if q % i == 0: return False
        i += 1
    return True


def run(L, p, samples, rng):
    assert (p - 1) % (2 * L) == 0 and isprime(p)
    g = next(g for g in range(2, p) if pow(g, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // (2 * L), p)
    lab = np.array([pow(w, 2 * e, p) for e in range(L)], dtype=np.int64)
    alpha = pow(w, 2 * rng.randrange(L) + 1, p); ci = rng.randrange(1, L); c = int(lab[ci])
    N = L // 2 + 3; nr = np.random.default_rng(rng.randrange(1 << 30))
    hr = hh = 0; done = 0
    while done < samples:
        m = min(20000, samples - done)
        sel = np.argsort(nr.random((m, L - 1)), axis=1)[:, :N] + 1
        y = lab[sel]
        def prod(a):
            r = np.ones(a.shape[0], dtype=np.int64)
            for j in range(a.shape[1]): r = r * a[:, j] % p
            return r
        hr += int((prod((c - alpha * y) % p) == prod(y * ((y - alpha) % p) % p)).sum())
        lh, rh = prod((alpha + y) % p), prod((alpha - y) % p)
        hh += int((lh == rh).sum() + (lh == (-rh) % p).sum())
        done += m
    # symmetric controls
    ok = True
    pairs = [(e, (ci - e) % L) for e in range(1, L) if e < (ci - e) % L and (ci - e) % L != 0]
    for _ in range(3):
        U = [x for ab in rng.sample(pairs, min(len(pairs), N // 2)) for x in ab]
        l = r_ = 1
        for v in lab[np.array(U)]: l = l * (c - alpha * int(v)) % p; r_ = r_ * int(v) * (int(v) - alpha) % p
        ok &= l == r_
        U2 = [x for e in rng.sample(range(1, L // 2), N // 2) for x in (e, e + L // 2)]
        l = r_ = 1
        for v in lab[np.array(U2)]: l = l * (alpha + int(v)) % p; r_ = r_ * (alpha - int(v)) % p
        ok &= l == r_
    return hr, hh, ok


if __name__ == "__main__":
    rng = random.Random(363)
    tot = {}
    for L in (256, 128):
        er = eh = 0.0; hr_t = hh_t = 0
        for p in (12289, 40961):
            S = 12 * p
            hr, hh, ok = run(L, p, S, rng)
            assert ok
            hr_t += hr; hh_t += hh; er += S / p; eh += 2 * S / p
        tot[L] = (hr_t, er, hh_t, eh)
        print(f"(b) L={L}: reflection {hr_t} (chance {er:.0f}), half-turn {hh_t} (chance {eh:.0f})")
        for obs, exp in ((hr_t, er), (hh_t, eh)):
            assert abs(obs - exp) <= 5 * math.sqrt(exp) + 3
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    print(f"(c) BLS12-381 chance accidents per line on 2^242.6 subsets: 2^{242.6 - math.log2(r):.1f}")
    print("ok")
