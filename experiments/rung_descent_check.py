"""Independent re-audit kill-tests for heights_and_the_window.md par.8 (rung descent theorem
candidate). Re-audit item 9 of the fresh-agent checklist. Three parts:

(i)  Descent identity S_{2j'}(f) = 2*S_{j'}(fbar) mod p for symmetric {-1,0,1} f on Z/32,
     plus char-0-forced vanishing of odd syndromes (checked mod p).
(ii) n=16, w=4, m=4: enumerate ALL C(16,4)=1820 subsets of mu_16, group into E_4 fibres,
     check every same-fibre difference satisfies f_D(e+8) = f_D(e) (rung-0 symmetry) for
     p above the flat/top-level threshold 2^20 (we use ~2^24).  Controls at small p report
     how many violations exist below threshold (power check).
(iii) Full recursive conclusion: every fibre a single coset-exchange class (f_D constant on
     mu_{d0}-cosets = classes mod B in exponent coords).
     - n=16 w=4 m=8 at p ~ 2^30 (exact per-rung thresholds: L>24, L>20, L>8) and p ~ 2^52.
     - n=16 w=4 m=4 at p ~ 2^52: predicts ALL 1820 fibres singletons (m < d0 => block-free
       => injective).
     - n=16 w=2 m=8 at p ~ 2^52 (exact rung thresholds L>48, L>20; NB the uniform formula
       (4/gamma)(1+.5*log2 k) = 96 is conservative, exact rung max is 48): every fibre a
       coset-exchange class mod d0=4 (B=4); the z=0 fibre must be exactly the 6 condensates.
       This cell has NON-EMPTY multi-fibres in-phase, so the conclusion is tested with bite.
"""
import itertools
import random


def is_prime(nn):
    if nn < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if nn % q == 0:
            return nn == q
    d, s = nn - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, nn)
        if x in (1, nn - 1):
            continue
        for _ in range(s - 1):
            x = x * x % nn
            if x == nn - 1:
                break
        else:
            return False
    return True


def next_prime_1modn(n, lo):
    c = lo // n + 1
    while not is_prime(c * n + 1):
        c += 1
    return c * n + 1


def prev_prime_1modn(n, hi):
    c = (hi - 1) // n
    while not is_prime(c * n + 1):
        c -= 1
    return c * n + 1


def gen_order_n(n, p):
    for x in range(2, 10000):
        g = pow(x, (p - 1) // n, p)
        if pow(g, n // 2, p) != 1:
            return g
    raise RuntimeError("no generator found")


# ---------- (i) descent identity ----------

def test_descent_identity(trials=200, seed=680):
    rng = random.Random(seed)
    n = 32
    primes = [next_prime_1modn(n, 1 << b) for b in (10, 24, 48)]
    total = bad_even = bad_odd = 0
    for p in primes:
        g = gen_order_n(n, p)
        g2 = g * g % p
        for _ in range(trials):
            npairs = rng.randint(1, 16)
            pair_reps = rng.sample(range(16), npairs)
            f = [0] * 32
            fbar = [0] * 16
            for e in pair_reps:
                v = rng.choice((-1, 1))
                f[e] = f[e + 16] = v
                fbar[e] = v
            for jp in range(1, 17):
                S2 = sum(f[e] * pow(g, (2 * jp * e) % n, p) for e in range(32)) % p
                Sb = sum(fbar[e] * pow(g2, (jp * e) % 16, p) for e in range(16)) % p
                total += 1
                if S2 != (2 * Sb) % p:
                    bad_even += 1
            for j in range(1, 32, 2):
                So = sum(f[e] * pow(g, (j * e) % n, p) for e in range(32)) % p
                total += 1
                if So != 0:
                    bad_odd += 1
    return primes, total, bad_even, bad_odd


# ---------- (ii)/(iii) fibre census ----------

def fibre_census(n, w, m, p):
    g = gen_order_n(n, p)
    E = [pow(g, i, p) for i in range(n)]
    pw = [[pow(E[i], j, p) for i in range(n)] for j in range(w + 1)]
    fib = {}
    for M in itertools.combinations(range(n), m):
        z = tuple(sum(pw[j][i] for i in M) % p for j in range(1, w + 1))
        fib.setdefault(z, []).append(M)
    return fib


def check_cell(n, w, m, p):
    d0 = 1
    while d0 <= w:
        d0 *= 2
    Bn = n // d0
    fib = fibre_census(n, w, m, p)
    multi = {z: L for z, L in fib.items() if len(L) > 1}
    npairs = sym_viol = blk_viol = sym_not_blk = 0
    sizes = {}
    for L in fib.values():
        sizes[len(L)] = sizes.get(len(L), 0) + 1
    for z, L in multi.items():
        for A, Bset in itertools.combinations(L, 2):
            npairs += 1
            fD = [0] * n
            for e in A:
                fD[e] += 1
            for e in Bset:
                fD[e] -= 1
            sym = all(fD[e] == fD[(e + n // 2) % n] for e in range(n))
            blk = all(fD[e] == fD[(e + Bn) % n] for e in range(n))
            sym_viol += (not sym)
            blk_viol += (not blk)
            sym_not_blk += (sym and not blk)
    return dict(n=n, w=w, m=m, p=p, d0=d0, B=Bn, nfib=len(fib), sizes=sizes,
                nmulti=len(multi), npairs=npairs, sym_viol=sym_viol,
                blk_viol=blk_viol, sym_not_blk=sym_not_blk, fib=fib)


def fmt(r):
    return (f"n={r['n']} w={r['w']} m={r['m']} p={r['p']} (log2p={r['p'].bit_length()-1}): "
            f"fibres={r['nfib']} multi={r['nmulti']} pairs={r['npairs']} "
            f"SYM_VIOL={r['sym_viol']} BLK_VIOL={r['blk_viol']} "
            f"sym_not_blk={r['sym_not_blk']} sizes={r['sizes']}")


def main():
    print("== (i) descent identity, n=32, 200 random symmetric f per prime ==")
    primes, total, bad_even, bad_odd = test_descent_identity()
    print(f"primes={primes}")
    print(f"checks={total}  S_2j'(f)!=2*S_j'(fbar): {bad_even}   odd-syndrome!=0: {bad_odd}")

    n = 16
    print("\n== (ii) n=16 w=4 m=4: rung-0 symmetry above flat threshold 2^20 ==")
    p24 = next_prime_1modn(n, 1 << 24)
    controls = [17, 97, 113, 65537, prev_prime_1modn(n, 1 << 20)]
    for p in controls + [p24]:
        r = check_cell(16, 4, 4, p)
        tag = "IN-PHASE(flat)" if p > (1 << 20) else "control(below)"
        print(f"[{tag}] " + fmt(r))

    print("\n== (ii-b) n=16 w=4 m=8: rung-0 symmetry above 2^26 (k<=16 => flat thr 24) ==")
    p26 = next_prime_1modn(n, 1 << 26)
    for p in [17, 97, p26]:
        r = check_cell(16, 4, 8, p)
        tag = "IN-PHASE(flat)" if p > (1 << 24) else "control(below)"
        print(f"[{tag}] " + fmt(r))

    print("\n== (iii) full recursive conclusion (block-constant differences) ==")
    p30 = next_prime_1modn(n, 1 << 30)
    p52 = next_prime_1modn(n, 1 << 52)
    for (w, m, p, note) in [(4, 8, p30, "exact rung thr: 24/20/8"),
                            (4, 8, p52, "way above"),
                            (4, 4, p52, "predict all singleton"),
                            (2, 8, p52, "exact rung thr: 48/20; uniform formula says 96")]:
        r = check_cell(16, w, m, p)
        print(f"[{note}] " + fmt(r))
        if w == 2 and m == 8:
            g = gen_order_n(16, p)
            z0 = tuple(0 for _ in range(w))
            L = r['fib'].get(z0, [])
            cond = [tuple(sorted(set(range(j, 16, 4)) | set(range(k, 16, 4))))
                    for j in range(4) for k in range(j + 1, 4)]
            print(f"    z=0 fibre size={len(L)}; equals the 6 condensates: "
                  f"{sorted(L) == sorted(cond)}")
        if w == 4 and m == 8:
            z0 = tuple(0 for _ in range(w))
            L = r['fib'].get(z0, [])
            expect = [tuple(range(0, 16, 2)), tuple(range(1, 16, 2))]
            print(f"    z=0 fibre size={len(L)}; equals {{evens,odds}}: "
                  f"{sorted(L) == sorted(expect)}")

    print("\n== (iii-b) continuity: n=16 w=4 m=8 at p~2^26 (between flat and full) ==")
    r = check_cell(16, 4, 8, p26)
    print(fmt(r) + "   (sym_not_blk>0 is PERMITTED here)")


if __name__ == '__main__':
    main()
