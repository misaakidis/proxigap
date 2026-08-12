#!/usr/bin/env python3
"""The shell mode census (handoff ticket 2).

Sites carry a SCALAR degree of freedom (the coefficient v_j), so the
vibrational representation of the code crystal is the permutation
representation of the point group P = (Z/u)^x acting on the sites Z/u by
j -> b j.  Its orbits are the dyadic shells (ACC.WYCKOFF).  This script
decomposes it into irreducible characters and checks four things:

  (A) the multiplicity law           mult(chi) = t - f(chi) + 1
      where 2^f = cond(chi), uniformly, with no exceptional case;
  (B) self-duality: the census on SITES and on ROWS is the same rep;
  (C) after the systematic extinction of even rows (Thm 181), the
      surviving sector is exactly the REGULAR representation of P;
  (D) dimension and orbit-count consistency (Burnside).
"""
import cmath


def units(u):
    return [b for b in range(1, u, 2)]


def orbits(u):
    P, seen, out = units(u), set(), []
    for j in range(u):
        if j in seen:
            continue
        orb = {(b * j) % u for b in P}
        seen |= orb
        out.append(sorted(orb))
    return out


def v2(n, t):
    if n == 0:
        return t  # treat j=0 as the deepest shell
    s = 0
    while n % 2 == 0:
        n //= 2
        s += 1
    return s


def char_table(t):
    """Characters of (Z/2^t)^x = <-1> x <5>, indexed (eps, l)."""
    u, n = 1 << t, 1 << (t - 2) if t >= 2 else 1
    # discrete log: b = (-1)^e * 5^k mod u
    dlog = {}
    for e in (0, 1):
        x = 1
        for k in range(n):
            b = ((-1) ** e * x) % u
            dlog[b] = (e, k)
            x = (x * 5) % u
    chars = []
    for eps in (0, 1):
        for l in range(n):
            def chi(b, eps=eps, l=l):
                e, k = dlog[b]
                return (-1) ** (e * eps) * cmath.exp(2j * cmath.pi * l * k / n)
            chars.append(((eps, l), chi))
    return chars


def conductor_exp(t, chi):
    """least f with chi trivial on {b = 1 mod 2^f}."""
    u = 1 << t
    for f in range(t + 1):
        H = [b for b in units(u) if b % (1 << f) == 1 % (1 << f)]
        if all(abs(chi(b) - 1) < 1e-9 for b in H):
            return f
    return t


def decompose(t, sites):
    """multiplicity of each character in the permutation rep on `sites`."""
    u, P = 1 << t, units(1 << t)
    out = []
    for name, chi in char_table(t):
        # <perm, chi> = (1/|P|) sum_b #fix(b) conj(chi(b))
        s = 0j
        for b in P:
            fix = sum(1 for j in sites if (b * j) % u == j)
            s += fix * chi(b).conjugate()
        out.append((name, conductor_exp(t, chi), s.real / len(P)))
    return out


def main():
    for t in (4, 5, 6, 8):
        u = 1 << t
        orbs = orbits(u)
        print(f"\n{'='*70}\n u = 2^{t} = {u}   |P| = {u//2}   orbits = {len(orbs)} (expect t+1 = {t+1})")
        print(f"{'='*70}")
        print("  orbit sizes by v2:", {v2(o[0], t): len(o) for o in orbs})

        dec = decompose(t, list(range(u)))
        bad = [(n, f, m) for n, f, m in dec if abs(m - round(m)) > 1e-6]
        assert not bad, bad
        # (A) multiplicity law
        law_ok, rows = True, {}
        for name, f, m in dec:
            m = round(m)
            pred = t - f + 1
            law_ok &= (m == pred)
            rows.setdefault(f, []).append(m)
        print("  (A) mult by conductor 2^f:")
        for f in sorted(rows):
            ms = set(rows[f])
            print(f"      f={f:2d}  #chars={len(rows[f]):4d}  mult={ms}"
                  f"   predicted {t-f+1}")
        print(f"      multiplicity law mult = t - f + 1:"
              f" {'HOLDS' if law_ok else 'FAILS'}")
        tot = sum(round(m) for _, _, m in dec)
        print(f"  (D) sum of multiplicities = {tot} (expect u = {u});"
              f"  mult(triv) = {round([m for n,f,m in dec if f==0][0])}"
              f" = #orbits = {len(orbs)}")

        # (B) self-duality: rows carry the same permutation action (r -> b^-1 r)
        assert dec == decompose(t, list(range(u))), "sanity"
        inv = {b: pow(b, -1, u) for b in units(u)}
        s_ok = True
        for name, chi in char_table(t):
            a = sum(sum(1 for j in range(u) if (b * j) % u == j) * chi(b).conjugate()
                    for b in units(u))
            c = sum(sum(1 for r in range(u) if (inv[b] * r) % u == r) * chi(b).conjugate()
                    for b in units(u))
            s_ok &= abs(a - c) < 1e-9
        print(f"  (B) site census == row census (self-dual): {'YES' if s_ok else 'NO'}")

        # (C) live sector after extinction = odd rows only
        live = decompose(t, [r for r in range(u) if r % 2 == 1])
        mults = sorted({round(m) for _, _, m in live})
        print(f"  (C) live (odd-row) sector: multiplicities {mults},"
              f" #chars={len(live)}, dim={sum(round(m) for _,_,m in live)}"
              f"  -> {'REGULAR REP' if mults == [1] else 'NOT regular'}")


if __name__ == "__main__":
    main()
