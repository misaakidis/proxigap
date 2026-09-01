"""
F001b -- THE DEGREE REGISTER, exact.

F001 ran the rank law over C and hit the conditioning wrinkle QUANTUM_ALGOS
already fenced (clustered frequencies -> the SVD tail sinks below tolerance).
Redone over F_p with mu_{2^v} < F_p^* -- which is the campaign's own field,
not a workaround.  Exact Gaussian elimination, no tolerance anywhere.

  p = 257    for v <= 8    (257 = 2^8 + 1)
  p = 12289  for v <= 12   (12289 = 3*2^12 + 1)
"""
import random

random.seed(20260901)


def primitive_root_of_unity(p, order):
    for g in range(2, p):
        c = pow(g, (p - 1) // order, p)
        if pow(c, order // 2, p) != 1:
            return c
    raise RuntimeError


def rank_mod_p(M, p):
    M = [row[:] for row in M]
    rows, cols = len(M), len(M[0])
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] % p), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [(x * inv) % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(cols)]
        r += 1
        if r == rows:
            break
    return r


def codeword_eval(v, deg, p, w):
    n = 1 << v
    c = [random.randrange(1, p) for _ in range(deg + 1)]
    return [sum(c[i] * pow(w, (i * j) % n, p) for i in range(deg + 1)) % p
            for j in range(n)]


def rank_at_cut(amp, v, k, p):
    L = 1 << k
    M = [[amp[a * L + b] for b in range(L)] for a in range(1 << (v - k))]
    return rank_mod_p(M, p)


def leadrun(d):
    b = bin(d)[2:]
    return len(b) - len(b.lstrip('1'))


def nonstab_levels(d):
    """levels of the fold tower at which {0..deg} is NOT a subcube"""
    n = 0
    while d > 0:
        if (d & (d + 1)) != 0:          # d is not all-ones
            n += 1
        d >>= 1
    return n


if __name__ == "__main__":
    print("=" * 74)
    print("Q1(exact)  rank(cut k) == min(deg+1, 2^k, 2^{v-k}) over F_p ?")
    for v, p in ((6, 257), (8, 257), (10, 12289)):
        n = 1 << v
        w = primitive_root_of_unity(p, n)
        degs = list(range(n)) if v <= 8 else list(range(0, n, 11))
        viol, bad = 0, []
        for deg in degs:
            amp = codeword_eval(v, deg, p, w)
            for k in range(1, v):
                r = rank_at_cut(amp, v, k, p)
                pred = min(deg + 1, 1 << k, 1 << (v - k))
                if r != pred:
                    viol += 1
                    bad.append((deg, k, r, pred))
        print(f"   v={v:2d} p={p:6d}  degrees={len(degs):5d}"
              f"  cuts={len(degs)*(v-1):6d}  violations={viol}")
        for b in bad[:6]:
            print("        deg=%d k=%d got=%d pred=%d" % b)

    print()
    print("Q4(law)  non-stabilizer levels of the fold tower")
    print("         claim:  == bitlen(deg) - leadrun(deg)   [ 0 iff deg all-ones ]")
    viol = 0
    for deg in range(1, 1 << 14):
        pred = len(bin(deg)[2:]) - leadrun(deg)
        if nonstab_levels(deg) != pred:
            viol += 1
    print(f"         degrees 1..2^14-1 tested: violations = {viol}")

    print()
    print("         the prize's degree and its neighbours:")
    for deg in (126, 127, 128, 129, 191, 255):
        print(f"           deg={deg:3d} ({bin(deg)[2:]:>8s})"
              f"  non-stabilizer levels={nonstab_levels(deg)}"
              f"  dimension-roundings={bin(deg)[2:].count('0')}"
              f"  rate={(deg+1)/256:.4f}")

    print()
    print("Q2(exact) saturation threshold: largest deg with an informative cut")
    for v in (6, 8, 10, 12, 14, 16):
        li = max(d for d in range(1 << v)
                 if any(min(d + 1, 1 << k, 1 << (v - k)) < min(1 << k, 1 << (v - k))
                        for k in range(1, v)))
        print(f"   v={v:2d}  last informative deg={li:6d}"
              f"  = 2^floor(v/2)-2 ? {li == (1 << (v // 2)) - 2}"
              f"   rate={(li+1)/(1<<v):.6f}  = 2^-{v - (v//2)}")
