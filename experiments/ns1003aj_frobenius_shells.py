#!/usr/bin/env python3
"""
NS1003 section 66 -- Frobenius closure over F_{p^f}: section 65's shell closure in its finite-field form (the T3
delineation of FLAGSHIP_PROOF_LEDGER.md, made exact on the fold tower), machine-checked.

mu_n in F_{p^f}^x, n = 2^m, f = ord_n(p).  For f0 : Z/n -> F_p (prime-field-valued; every 0/1 function is) with
fhat(i) = sum_t f0(t) zeta^{it} in F_{p^f}:
  (Frobenius closure)  fhat(i) = 0  ==>  fhat(p i) = 0,        [phi(fhat(i)) = sum f0(t)^p zeta^{p i t} = fhat(p i)]
so the zero set is a union of <p>-orbits in Z/n.  Put  e(p) = min{ e <= m : 1 + 2^e Z/n  is contained in  <p> }
(= v_2(p-1) for p = 1 mod 4, = v_2(p+1) + 1 for p = 3 mod 4, capped at m; e = 1 is the characteristic-0 case, where
<p> is replaced by all odd multipliers).  Then
  (shell theorem)  a window of a consecutive nonzero frequencies on which fhat vanishes closes every shell
                   {i : v_2(i) = s} with 2^{s+e} <= a; hence f0 has period n / 2^{s0+1}, s0 = floor(log2 a) - e(p),
                   whenever s0 >= 0.  For the top window [1, a], a = 2^k, shell k - e + 1 does NOT close in general
                   (sharp): the inverse DFT of the indicator of the complement of the <p>-closure of [1, a] is an
                   F_p-valued function whose zero set is exactly that closure.
  e(p) = m  <=>  p = 1, -1 or n/2 - 1 (mod n)  -- in particular for every NTT-friendly (p = 1 mod n) and every
  circle-friendly (p = -1 mod n) prime -- and then no shell closes at any rung a < n: accidental pierced sets exist.

Checks (validation only; the proofs are two lines each in the note):
  (a) closure, exhaustively over all 2^16 0/1 functions at n = 16 for p = 3, 5, 7, 13 (extension fields) and
      p = 17 (prime field), and on 3000 random 0/1 functions at n = 32 for p = 5 (F_{5^8}) and p = 97 (prime field);
  (b) the shell theorem for the longest vanishing run of every function (the strongest window claim);
  (c) sharpness: the inverse-DFT construction, for every top window a = 2^k, at every prime;
  (d) accidental pierced 0/1 functions exist where e(p) = m (p = 17, n = 16; p = 97, n = 32) at rungs where
      characteristic 0 forces periodicity, and none exist below the closed shells where e(p) < m.
"""
import random, sys

# ---------------------------------------------------------------- F_{p^f} as F_p[x]/(irreducible monic of degree f)
def poly_mod(a, mod, p):
    a = a[:]
    d = len(mod) - 1
    for i in range(len(a) - 1, d - 1, -1):
        c = a[i] % p
        if c:
            for j in range(d + 1):
                a[i - d + j] = (a[i - d + j] - c * mod[j]) % p
    return [x % p for x in a[:d]] + [0] * max(0, d - len(a))

def poly_mulmod(a, b, mod, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: r[i + j] = (r[i + j] + x * y) % p
    return poly_mod(r, mod, p)

def poly_powmod(a, e, mod, p):
    r = [1] + [0] * (len(mod) - 2); a = a[:]
    while e:
        if e & 1: r = poly_mulmod(r, a, mod, p)
        a = poly_mulmod(a, a, mod, p); e >>= 1
    return r

def poly_gcd(a, b, p):
    def strip(v):
        while v and v[-1] % p == 0: v = v[:-1]
        return [x % p for x in v]
    a, b = strip(a), strip(b)
    while b:
        inv = pow(b[-1], p - 2, p)
        while len(a) >= len(b):
            c = (a[-1] * inv) % p; sh = len(a) - len(b)
            a = [(a[i] - c * b[i - sh]) % p if i >= sh else a[i] for i in range(len(a))]
            a = strip(a)
            if not a: break
        a, b = b, a
    return a

def irreducible(p, f):
    """A monic irreducible of degree f over F_p: x^{p^f} = x mod P and gcd(x^{p^{f/l}} - x, P) = 1 for primes l | f."""
    primes = [l for l in range(2, f + 1) if f % l == 0 and all(l % q for q in range(2, l))]
    rng = random.Random(1)
    while True:
        P = [rng.randrange(p) for _ in range(f)] + [1]
        if P[0] == 0: continue
        x = [0, 1] + [0] * (f - 2) if f > 1 else [0]
        if f == 1: return P
        xp = poly_powmod(x, p ** f, P, p)
        if xp != x: continue
        ok = True
        for l in primes:
            y = poly_powmod(x, p ** (f // l), P, p)
            diff = [(y[i] - x[i]) % p for i in range(f)]
            g = poly_gcd(diff, P, p)
            if len(g) > 1: ok = False; break
        if ok: return P

def ord_mod(p, n):
    k, x = 1, p % n
    while x != 1: x = (x * p) % n; k += 1
    return k

def root_of_unity(p, f, P, n):
    """zeta of exact order n in F_{p^f}, as a coefficient list of length f."""
    rng = random.Random(2); q = p ** f
    while True:
        g = [rng.randrange(p) for _ in range(f)]
        if not any(g): continue
        z = poly_powmod(g, (q - 1) // n, P, p)
        if any(poly_powmod(z, n // 2, P, p)[i] != (1 if i == 0 else 0) for i in range(f)):
            return z

def e_of_p(p, n):
    m = n.bit_length() - 1
    H = {1}
    x = p % n
    while x not in H: H.add(x); x = (x * p) % n
    for e in range(1, m + 1):
        if all(((1 + (2 ** e) * k) % n) in H for k in range(n // 2 ** e)): return e, H
    return m, H

# ---------------------------------------------------------------- DFT of 0/1 functions over F_{p^f}
def setup(p, n):
    f = ord_mod(p, n); P = irreducible(p, f); z = root_of_unity(p, f, P, n)
    Z = [[1] + [0] * (f - 1)]
    for k in range(1, n): Z.append(poly_mulmod(Z[-1], z, P, p))
    return f, P, Z

def dft_zero_set(bits, n, p, f, Z):
    zeros = set()
    for i in range(n):
        acc = [0] * f
        for t in range(n):
            if bits >> t & 1:
                w = Z[(i * t) % n]
                for c in range(f): acc[c] += w[c]
        if all(x % p == 0 for x in acc): zeros.add(i)
    return zeros

def closure(S, H, n):
    return {(i * h) % n for i in S for h in H}

def v2(x): return (x & -x).bit_length() - 1

def longest_run(zeros, n):
    """(start, length) of the longest run of consecutive zero frequencies inside [1, n-1]."""
    best = (0, 0); i = 1
    while i < n:
        if i in zeros:
            j = i
            while j < n and j in zeros: j += 1
            if j - i > best[1]: best = (i, j - i)
            i = j
        else: i += 1
    return best

def has_period(bits, n, per):
    return all(((bits >> t) & 1) == ((bits >> ((t + per) % n)) & 1) for t in range(n))

# ---------------------------------------------------------------- the checks
def run(p, n, exhaustive, rng, samples=3000):
    m = n.bit_length() - 1
    f, P, Z = setup(p, n); e, H = e_of_p(p, n)
    print(f"p = {p}, n = {n}: f = ord_n(p) = {f}, <p> = {sorted(H)}, e(p) = {e}", flush=True)
    funcs = range(1, 2 ** n) if exhaustive else [rng.randrange(1, 2 ** n) for _ in range(samples)]
    closure_viol = period_viol = 0
    top_pierced = {}       # a=2^k -> [count with [1,a] zero, count not periodic at the char-0 period, count with shell k-e+1 open]
    count = 0
    if exhaustive:
        # Gray-code enumeration: maintain fhat(i) for all i as f-component accumulators
        acc = [[0] * f for _ in range(n)]; bits = 0
        for g in range(1, 2 ** n):
            t = v2(g); bits ^= 1 << t; sign = 1 if bits >> t & 1 else -1
            for i in range(n):
                w = Z[(i * t) % n]; a_i = acc[i]
                for c in range(f): a_i[c] = (a_i[c] + sign * w[c]) % p
            zeros = {i for i in range(n) if not any(acc[i])}
            count += 1
            closure_viol += (closure(zeros, H, n) != zeros)
            start, L = longest_run(zeros, n)
            if L:
                s0 = L.bit_length() - 1 - e
                if s0 >= 0 and not has_period(bits, n, n >> (s0 + 1)): period_viol += 1
            k = 0
            while 2 ** k < n // 2 and all(i in zeros for i in range(1, 2 ** k + 1)):
                a = 2 ** k; rec = top_pierced.setdefault(a, [0, 0, 0]); rec[0] += 1
                if not has_period(bits, n, n >> (k + 1)): rec[1] += 1
                s1 = k - e + 1
                if 0 <= s1 <= m - 1 and any(i not in zeros for i in range(n) if i and v2(i) == s1): rec[2] += 1
                k += 1
    else:
        for bits in funcs:
            zeros = dft_zero_set(bits, n, p, f, Z); count += 1
            closure_viol += (closure(zeros, H, n) != zeros)
            start, L = longest_run(zeros, n)
            if L:
                s0 = L.bit_length() - 1 - e
                if s0 >= 0 and not has_period(bits, n, n >> (s0 + 1)): period_viol += 1
            k = 0
            while 2 ** k < n // 2 and all(i in zeros for i in range(1, 2 ** k + 1)):
                a = 2 ** k; rec = top_pierced.setdefault(a, [0, 0, 0]); rec[0] += 1
                if not has_period(bits, n, n >> (k + 1)): rec[1] += 1
                k += 1
    print(f"  {count} functions: closure violations {closure_viol}, shell-theorem violations {period_viol}")
    for a in sorted(top_pierced):
        tot, acc_, open_ = top_pierced[a]
        k = a.bit_length() - 1
        print(f"  top window [1,{a}]: {tot} pierced 0/1 functions; {acc_} not periodic at the char-0 period n/{2 ** (k + 1)}"
              f"{'' if not exhaustive else f'; shell {k - e + 1} open in {open_}'}")
    assert closure_viol == 0 and period_viol == 0
    # (c) sharpness by the inverse DFT of the complement indicator, top windows
    inv_n = pow(n, p - 2, p)
    for k in range(0, m - 1):
        a = 2 ** k; Zc = closure(set(range(1, a + 1)), H, n)
        vals = []
        for t in range(n):
            acc = [0] * f
            for i in range(n):
                if i not in Zc:
                    w = Z[(-i * t) % n]
                    for c in range(f): acc[c] += w[c]
            vals.append([(x * inv_n) % p for x in acc])
        assert all(all(v[c] == 0 for c in range(1, f)) for v in vals), "inverse DFT not F_p-valued"
        # its zero set, by direct DFT of an F_p-valued function
        zeros = set()
        for i in range(n):
            acc = [0] * f
            for t in range(n):
                if vals[t][0]:
                    w = Z[(i * t) % n]
                    for c in range(f): acc[c] += vals[t][0] * w[c]
            if all(x % p == 0 for x in acc): zeros.add(i)
        assert zeros == Zc, (k, sorted(zeros), sorted(Zc))
        closed = [s for s in range(m) if all(i in Zc for i in range(n) if i and v2(i) == s)]
        print(f"  sharpness a = {a}: F_p-valued function with zero set exactly the <p>-closure ({len(Zc)} frequencies); "
              f"closed shells {closed}, predicted {[s for s in range(m) if 2 ** (s + e) <= a]}")
        assert set(closed) >= {s for s in range(m) if 2 ** (s + e) <= a}
        if p % 4 == 1 or True:
            s1 = k - e + 1
            if 0 <= s1 < m: assert s1 not in closed, "top-window shell k-e+1 closed: sharpness fails"
    return e, top_pierced

if __name__ == "__main__":
    rng = random.Random(7)
    res = {}
    for p in (3, 5, 7, 13, 17):
        res[p] = run(p, 16, True, rng)
    e17, tp17 = res[17]
    assert e17 == 4 and 17 % 16 == 1
    assert any(v[1] > 0 for a, v in tp17.items() if a <= 4), "no accidental pierced sets at the prime field"
    for p in (5, 13):
        e, tp = res[p]
        assert e == 2
    for p in (5, 97):
        res[(p, 32)] = run(p, 32, False, rng, samples=3000)
    e97, tp97 = res[(97, 32)]
    assert e97 == 5 and any(v[1] > 0 for a, v in tp97.items() if a <= 2), "no accidental pierced sets at n = 32, p = 97"
    print("PASS: Frobenius closure, the shell theorem 2^{s+e(p)} <= a, sharpness by inverse DFT, accidental pierced "
          "sets exactly where e(p) = m (p = 1 mod n)")
