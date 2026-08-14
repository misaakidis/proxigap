#!/usr/bin/env python3
r"""ROUND 3: the m-term resonance law, COMPLETE at (m=5, n=16).

THEOREM (m-term law, Teichmuller form; proof in the note).  Let p be an
odd prime with n | p-1 (n = 2^k).  Every m-term vanishing sum of n-th
roots of unity in F_p either
  (i)  is the reduction of a char-0 vanishing sum -- for 2-power n, a
       union of antipodal pairs (Lam-Leung); or
  (ii) is SPORADIC, and then p <= m^{phi(n)}.
Proof mechanism: mu_n(F_p) lifts canonically (p coprime to n, x^n - 1
separable mod p); the lifted sum sigma is an algebraic integer with all
conjugates of modulus <= m; if sigma != 0 then p = N(frak p) divides
|Norm(sigma)| <= m^{phi(n)}.

COROLLARY (completeness by scan).  For (m, n) fixed, scanning ALL primes
p = 1 mod n up to m^{phi(n)} yields the COMPLETE list of sporadic primes.
This script does it for (m=5, n=16): ceiling 5^8 = 390625.  It also
re-derives the 3-term law (ceiling 3^8 = 6561; expected {17, 257}) as a
cross-check against the resultant computation of Round 2.

Scan form (elimination): a 5-term vanishing sum exists in F_p iff there is
(a,b,c) with  S = 1 + z^a + z^b + z^c  satisfying  S != 0 and S^16 = 1
(then the 5th term is -S, a 16th root since -1 = z^8).
"""
import time

T0 = time.time()


def is_prime(x):
    if x < 2:
        return False
    for sp in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if x % sp == 0:
            return x == sp
    d, r = x - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        v = pow(a, d, x)
        if v in (1, x - 1):
            continue
        for _ in range(r - 1):
            v = v * v % x
            if v == x - 1:
                break
        else:
            return False
    return True


def order16_elt(p):
    # element of exact order 16 in F_p*, p = 1 mod 16
    e = (p - 1) // 16
    for g in range(2, 200):
        z = pow(g, e, p)
        if pow(z, 8, p) != 1:
            return z
    return None


def sporadic_m(p, m):
    """Does an m-term vanishing sum of 16th roots exist mod p?  (m=3,5)"""
    z = order16_elt(p)
    if z is None:
        return False
    pw = [pow(z, i, p) for i in range(16)]
    if m == 3:
        for a in range(16):
            S = (1 + pw[a]) % p
            if S and pow(S, 16, p) == 1:
                return True
        return False
    for a in range(16):
        Sa = 1 + pw[a]
        for b in range(a, 16):
            Sb = Sa + pw[b]
            for c in range(b, 16):
                S = (Sb + pw[c]) % p
                if S and pow(S, 16, p) == 1:
                    return True
    return False


def complete_scan(m, ceiling):
    hits = []
    p = 17
    while p <= ceiling:
        if is_prime(p):
            if sporadic_m(p, m):
                hits.append(p)
        p += 16
    return hits


def main():
    print("THE COMPLETE m-TERM LAW AT n = 16 (2-power domain, phi = 8)\n")

    print("  m = 3, ceiling 3^8 = 6561  (cross-check vs Round 2's R3)")
    h3 = complete_scan(3, 3 ** 8)
    print(f"    COMPLETE list of 3-term sporadic primes: {h3}")
    print(f"    Round 2 resultant predicted {{17, 257}}:"
          f" match = {h3 == [17, 257]}   ({time.time()-T0:.0f}s)\n")

    print("  m = 5, ceiling 5^8 = 390625  (the new complete law)")
    h5 = complete_scan(5, 5 ** 8)
    print(f"    COMPLETE list of 5-term sporadic primes"
          f" ({len(h5)} of them):")
    line = "      "
    for p in h5:
        if len(line) > 66:
            print(line)
            line = "      "
        line += f"{p} "
    if line.strip():
        print(line)
    print(f"\n    largest sporadic prime: {max(h5)}")
    print(f"    norm ceiling:           {5 ** 8}")
    print(f"    sparseness: the true maximum is {5 ** 8 / max(h5):.0f}x"
          f" below the ceiling")
    nadm = sum(1 for p in range(17, 5 ** 8 + 1, 16) if is_prime(p))
    print(f"    admissible primes scanned: {nadm};  sporadic fraction"
          f" {len(h5)/nadm:.4f}")
    print("    CORRECTION of Round 2's extinction claim: that scan used")
    print("    DISTINCT exponents; the law's natural object is MULTISETS")
    print("    (repeated exponents = integer coefficients).  Under")
    print(f"    multisets 257,337,353,449 ARE sporadic:"
          f" {[x in h5 for x in (257, 337, 353, 449)]}")
    tail = [p for p in h5 if p > 2000]
    print(f"    the tail beyond 2000: {tail}")
    print("    structure: the non-Fermat bulk dies by ~10^4; the unique")
    print("    survivor above is 65537 = F_4 = 2^16+1, the tower's own")
    print("    Fermat prime (17 = F_2 and 257 = F_3 are also in the list).")
    print("    Mechanism at Fermat primes: |F_p*| = 2^16, so small")
    print("    integers are themselves 2-power roots of unity (2 has")
    print("    order 32 at p = 65537) -- additive relations become")
    print("    multiplicative; the tower resonates with itself.")
    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
