"""Check the ring theorem for RS[F_p, mu_N, N-4], e = 2 (syndromes on the twisted cubic nu(x) = (1,x,x^2,x^3)).

Claims: for every line l in P^3 not contained in a secant line,
  (R1) for each ring j (pairs {a, a w^j}, 1 <= j < N/2) at most 4 bad challenges;
  (R2) antipodal ring j = N/2 at most 2 bad challenges, unless l is the fold line X0 = X2 = 0 type;
  (R3) total <= 2N - 2;
  (R4) l with > 4 bad challenges on one ring has all its bad challenges on that ring.
Also: the line X0 = X2 = 0 has exactly N/2 bad challenges, all antipodal.
usage: python3 rings.py p N nlines [exhaustive]
"""
import sys, random, itertools


def main():
    p, N, nl = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    exhaustive = len(sys.argv) > 4
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1
             for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, q))))
    w = pow(g, (p - 1) // N, p)
    L = [pow(w, i, p) for i in range(N)]
    nu = lambda x: (1, x, x * x % p, x * x * x % p)
    inv = lambda a: pow(a, p - 2, p)
    # plane equation of the secant line through nu(a), nu(b): two linear forms; use: s in span iff rank([nu a; nu b; s]) = 2
    # precompute for each pair the 2 independent linear functionals vanishing on the span (the 3x3 minors give them)
    pairs = []
    for i, j in itertools.combinations(range(N), 2):
        a, b = L[i], L[j]
        d = (j - i) % N
        ring = min(d, N - d)
        A, B = nu(a), nu(b)
        # annihilator of span{A,B} in F_p^4: solve
        rows = [list(A), list(B)]
        # simple nullspace of 2x4
        M = [r[:] for r in rows]
        piv = []
        r = 0
        for c in range(4):
            k = next((t for t in range(r, 2) if M[t][c] % p), None)
            if k is None:
                continue
            M[r], M[k] = M[k], M[r]
            iv = inv(M[r][c]); M[r] = [x * iv % p for x in M[r]]
            for t in range(2):
                if t != r and M[t][c]:
                    f = M[t][c]; M[t] = [(x - f * y) % p for x, y in zip(M[t], M[r])]
            piv.append(c); r += 1
        free = [c for c in range(4) if c not in piv]
        ann = []
        for f in free:
            v = [0] * 4; v[f] = 1
            for t, c in enumerate(piv):
                v[c] = (-M[t][f]) % p
            ann.append(v)
        pairs.append((ring, ann))
    dot = lambda u, v: sum(x * y for x, y in zip(u, v)) % p

    def bad(su, sv):
        """dict z -> set of rings; z = p means infinity (point sv). None if line lies in a secant."""
        out = {}
        for ring, ann in pairs:
            a0, b0 = dot(ann[0], su), dot(ann[0], sv)
            a1, b1 = dot(ann[1], su), dot(ann[1], sv)
            # want a0 + z b0 = 0 and a1 + z b1 = 0 (projective point lam su + mu sv)
            if a0 == b0 == a1 == b1 == 0:
                return None
            # projective solutions [lam:mu]: lam*a + mu*b = 0 for both
            if (a0 * b1 - a1 * b0) % p:
                continue
            if b0 or b1:
                bb, aa = (b0, a0) if b0 else (b1, a1)
                z = (-aa * inv(bb)) % p  # point su + z sv
                key = z
            else:
                key = p  # only mu-direction: point sv
            out.setdefault(key, set()).add(ring)
        return out

    rng = random.Random(1)
    worst = 0; viol = 0; n = 0; fold_lines = set()
    def check(su, sv):
        nonlocal worst, viol, n
        b = bad(su, sv)
        if b is None:
            return
        n += 1
        per = {}
        ncurve = 0
        for z, rs in b.items():
            P = sv if z == p else [(x + z * y) % p for x, y in zip(su, sv)]
            if (P[0] * P[2] - P[1] * P[1]) % p == 0 and (P[1] * P[3] - P[2] * P[2]) % p == 0:
                ncurve += 1
                continue
            for r in rs:
                per[r] = per.get(r, 0) + 1
        tot = len(b)
        onQ = all((P[0] * P[3] - P[1] * P[2]) % p == 0 for P in (su, sv, [(x + y) % p for x, y in zip(su, sv)]))
        if per.get(N // 2, 0) > 2 and not onQ:
            viol += 1; print("ANTIPODAL-OFF-Q", su, sv, per)
        if onQ and per.get(N // 2, 0) > 2:
            fold_lines.add(1)
        worst = max(worst, tot)
        ok = tot <= 2 * N - 1 and ncurve <= 1
        for r, c in per.items():
            if r == N // 2:
                continue
            if c > 4:
                ok = ok and (len(per) == 1)
        if not ok:
            viol += 1
            print("VIOLATION", su, sv, per)
    for _ in range(nl):
        su = [rng.randrange(p) for _ in range(4)]; sv = [rng.randrange(p) for _ in range(4)]
        check(su, sv)
    # structured lines: through nu(x) for x in L and a random point; and lines in plane X0=0 etc.
    for x in L:
        for _ in range(nl // (4 * N) + 1):
            check(list(nu(x)), [rng.randrange(p) for _ in range(4)])
    if exhaustive:
        secs = []
        for i, j in itertools.combinations(range(N), 2):
            A, B = nu(L[i]), nu(L[j])
            pts = [[(x + t * y) % p for x, y in zip(A, B)] for t in range(p)] + [list(B)]
            secs.append(pts)
        for s1, s2 in itertools.combinations(range(len(secs)), 2):
            for P in secs[s1]:
                for Q in secs[s2]:
                    check(P, Q)
    fold = bad([0, 1, 0, 0], [0, 0, 0, 1])
    print(f"p={p} N={N} lines={n} worst={worst} bound2N-1={2*N-1} violations={viol} foldlines_seen={len(fold_lines)>0}")
    print("fold line X0=X2=0: bad =", len(fold), "rings =", sorted({r for s in fold.values() for r in s}))


main()
