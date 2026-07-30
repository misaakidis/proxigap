"""R77 (task #131) -- ATTACK THE THRESHOLD GAP.

R75 measured that place-2 forcing (band-killers pushed to ord_{(X+1)}(c_fold mod 2) = phi(n))
saturates at p = 2^13.6 where the window note's theorem needs 2^80.  The pre-registered
hypothesis: the controlling variable is v_2(p-1), not log p.

THE DISCRIMINATOR, run first as directed: n = 32, primes 97..769 with v_2(p-1) in {5,...,8}
at overlapping magnitudes, so forcing can be regressed against v_2 at fixed size AND against
log p at fixed v_2.

Stdlib only; exhaustive fibre enumeration; exact F_2 arithmetic.
"""
import itertools, collections, math, statistics as st

def ord_xplus1(g, h):
    v = [x % 2 for x in g]
    if not any(v):
        return h
    o = 0
    while o < h:
        if sum(v) % 2 == 1:
            return o
        d = len(v) - 1
        while d >= 0 and v[d] == 0:
            d -= 1
        w = [0] * h
        carry = 0
        for i in range(d, 0, -1):
            carry = (carry + v[i]) % 2
            w[i - 1] = carry
        v = w
        o += 1
    return o

def fold(c, n):
    h = n // 2
    return [c[y] + c[y + h] for y in range(h)]

def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k

def prim_root(n, p):
    for g in range(2, p):
        if pow(g, n, p) == 1 and pow(g, n // 2, p) != 1:
            return g
    return None

def forcing(n, q, t, p):
    """mean ord and saturation fraction over ALL same-fibre differences."""
    h = n // 2
    g = prim_root(n, p)
    pw = [[pow(g, (r * i) % n, p) for i in range(n)] for r in range(q + 1)]
    fib = collections.defaultdict(list)
    for M in itertools.combinations(range(n), t):
        fib[tuple(sum(pw[r][i] for i in M) % p for r in range(1, q + 1))].append(M)
    ords = []
    for mem in fib.values():
        if len(mem) < 2:
            continue
        for A, B in itertools.combinations(mem, 2):
            c = [0] * n
            for a in A:
                c[a] += 1
            for b in B:
                c[b] -= 1
            ords.append(ord_xplus1(fold(c, n), h))
    if not ords:
        return None
    return len(ords), st.mean(ords), sum(1 for o in ords if o == h) / len(ords)

n = 32
PRIMES = [97, 193, 257, 353, 449, 577, 641, 673, 769]
print("=" * 78)
print("THE DISCRIMINATOR (run first, as directed): n = 32, admissible primes 97..769")
print("=" * 78)
print("  admissibility p = 1 mod n forces v_2(p-1) >= log2 n = 5; the sample spans v_2 = 5..8")
print("  at overlapping magnitudes, so the two candidate variables can be separated.")
print()
for q, t in ((2, 4), (3, 4)):
    print("  --- cell n=32 q=%d t=%d ---" % (q, t))
    print("     p     p-1 = 2^a * odd   v_2(p-1)  log2 p   #killers  mean ord  saturated")
    rows = []
    for p in PRIMES:
        a = v2(p - 1)
        r = forcing(n, q, t, p)
        if r is None:
            print("    %4d   2^%d * %-5d        %d      %6.3f     (no same-fibre pairs)"
                  % (p, a, (p - 1) >> a, a, math.log2(p)))
            continue
        k, m, sat = r
        rows.append((p, a, math.log2(p), k, m, sat))
        print("    %4d   2^%d * %-5d        %d      %6.3f   %7d   %7.4f    %6.1f%%"
              % (p, a, (p - 1) >> a, a, math.log2(p), k, m, 100 * sat))
    print()
    if len(rows) >= 4:
        print("     SEPARATION 1 -- fixed v_2, varying magnitude:")
        byv = collections.defaultdict(list)
        for p, a, lg, k, m, s in rows:
            byv[a].append((p, lg, m, s))
        for a in sorted(byv):
            if len(byv[a]) > 1:
                print("       v_2 = %d : %s" % (a, "  ".join(
                    "p=%d (log2 %.2f) ord %.3f sat %.0f%%" % (p, lg, m, 100 * s)
                    for p, lg, m, s in byv[a])))
        print("     SEPARATION 2 -- similar magnitude, varying v_2:")
        for lo, hi in ((250, 360), (440, 660), (660, 790)):
            grp = [r for r in rows if lo <= r[0] <= hi]
            if len(grp) > 1:
                print("       p in [%d,%d] : %s" % (lo, hi, "  ".join(
                    "p=%d (v_2 %d) ord %.3f sat %.0f%%" % (p, a, m, 100 * s)
                    for p, a, lg, k, m, s in grp)))
        print()

# ---------------- sharpened discriminator at n = 16 (many more admissible primes)

def is_prime(x):
    if x < 2: return False
    for d in range(2, int(x ** .5) + 1):
        if x % d == 0: return False
    return True

print()
print("=" * 78)
print("SHARPENED DISCRIMINATOR: n = 16, all admissible primes < 1200 (v_2(p-1) >= 4)")
print("=" * 78)
P16 = [p for p in range(17, 1200) if is_prime(p) and (p - 1) % 16 == 0]
for q, t in ((2, 4), (3, 4), (3, 6)):
    rows = []
    for p in P16:
        r = forcing(16, q, t, p)
        if r:
            rows.append((p, v2(p - 1), math.log2(p), r[0], r[1], r[2]))
    if len(rows) < 6:
        continue
    print("  --- n=16 q=%d t=%d : %d primes ---" % (q, t, len(rows)))
    print("     p    v_2  log2 p  #kill   mean ord   sat%")
    for p, a, lg, k, m, s in rows:
        print("   %5d   %d   %6.3f  %6d   %7.4f   %5.1f" % (p, a, lg, k, m, 100 * s))
    def corr(xs, ys):
        mx, my = st.mean(xs), st.mean(ys)
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
        dy = math.sqrt(sum((y - my) ** 2 for y in ys))
        return num / dx / dy if dx and dy else float('nan')
    lg = [r[2] for r in rows]; vv = [float(r[1]) for r in rows]
    sat = [r[5] for r in rows]; mo = [r[4] for r in rows]
    print("     corr(sat, log2 p) = %+.4f   corr(sat, v_2(p-1)) = %+.4f"
          % (corr(lg, sat), corr(vv, sat)))
    print("     corr(ord, log2 p) = %+.4f   corr(ord, v_2(p-1)) = %+.4f"
          % (corr(lg, mo), corr(vv, mo)))
    # partial: within v_2 = 4 only (the largest homogeneous class)
    g4 = [r for r in rows if r[1] == 4]
    if len(g4) >= 4:
        print("     within v_2 = 4 alone (%d primes): corr(sat, log2 p) = %+.4f"
              % (len(g4), corr([r[2] for r in g4], [r[5] for r in g4])))
    print()

print()
print("=" * 78)
print("SCALING OF THE MEASURED THRESHOLD, and the honest price of the gap")
print("=" * 78)
print("  fixed cell shape (q = 3, t = 4), threshold = smallest admissible p with 100%% saturation")
res = {}
for nn in (16, 32, 64):
    ps = [p for p in range(nn + 1, 3000) if is_prime(p) and (p - 1) % nn == 0]
    thr = None
    for p in ps:
        r = forcing(nn, 3, 4, p)
        if r and r[2] == 1.0:
            thr = p
            break
    res[nn] = thr
    # the note's flat rung-0 provable threshold: log2 p > n(1 + 0.5 log2 k)/ceil(q/2), k <= 2t
    prov = nn * (1 + 0.5 * math.log2(2 * 4)) / math.ceil(3 / 2)
    print("   n=%3d : measured threshold p = %s (log2 = %.3f) | provable %.1f | ratio %.2f"
          % (nn, thr, math.log2(thr) if thr else float('nan'), prov,
             prov / math.log2(thr) if thr else float('nan')))
print()
print("  measured log2 p threshold grows ~ +1 per doubling of n (i.e. p ~ c*n), while the")
print("  provable threshold grows ~ x2 per doubling (it is proportional to n at fixed q).")
print("  So the RATIO grows linearly in n / log2 n, and at the prize the provable value is")
print("  5629.1 (R68.5, flat rung-0) while a p ~ c*n extrapolation would put the measured")
print("  threshold near log2 p ~ 23 -- an extrapolation across 15 doublings, stated as such.")
