#!/usr/bin/env python3
"""Re-verification of the lattice-reduction package for L(p, omega) = {v in Z^K : sum_i v_i omega^i = 0 mod p},
the degree-one prime ideal (p, zeta - omega) of Z[zeta_N] in the power basis (K = N/2, zeta^K = -1).

usage: python3 verify.py PREFIX [--enum] [--force] [--radius2 R2]
   PREFIX = r256 (conductor 256, p = BLS12-381 scalar r) or c128 (conductor 128, p = r).
Files read: PREFIX_params.json, PREFIX_basis.txt (one row per line), PREFIX_vectors.txt (best vectors found).

(i)   every basis row lies in L, and |det(basis)| == p (exact Bareiss), so the rows generate L (index p in Z^K).
(ii)  --enum: full UNPRUNED fplll enumeration of all v with ||v||^2 <= R2 (default: PREFIX_params radius2),
      membership of every output vector checked, ternary vectors flagged. The Gaussian-heuristic node count is
      printed first; above 2^40 nodes the enumeration is refused unless --force (r256 needs about 2^114 nodes:
      infeasible, so for r256 nothing is certified). For c128 at R2 = 64 it runs in well under a second.
(iii) prints the shortest vectors found, with membership check, norm, weight, max |coefficient|.
Pure Python except (ii), which needs fpylll.
"""
import sys, json, math


def member(v, p, w):
    return sum(int(c) * pow(w, i, p) for i, c in enumerate(v)) % p == 0


def bareiss_det(M):
    M = [list(r) for r in M]
    n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]; sign = -sign; break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def gh_nodes_log2(r_sq, R2):
    n = len(r_sq); tot = 0.0; lsum = 0.0
    for k in range(1, n + 1):
        lsum += 0.5 * math.log(r_sq[n - k])
        lv = (k / 2) * math.log(math.pi) - math.lgamma(k / 2 + 1) + (k / 2) * math.log(R2)
        tot += math.exp(lv - lsum) / 2
    return math.log2(tot)


def describe(v):
    return (sum(x * x for x in v), sum(1 for x in v if x), max(abs(x) for x in v))


def main():
    pre = sys.argv[1]
    par = json.load(open(pre + '_params.json'))
    p, N, w = int(par['p']), int(par['N']), int(par['omega'])
    K = N // 2
    assert pow(w, K, p) == p - 1, 'omega is not a primitive N-th root of unity'
    B = [[int(x) for x in l.split()] for l in open(pre + '_basis.txt') if l.strip()]
    assert len(B) == K and all(len(r) == K for r in B)
    print(f'[{pre}] N={N} K={K} p={p} ({p.bit_length()} bits) omega={w}')
    ok = all(member(r, p, w) for r in B)
    d = bareiss_det(B)
    print(f'(i)  all {K} rows in L: {ok};  |det| = {abs(d)};  |det| == p: {abs(d) == p}')
    assert ok and abs(d) == p
    R2 = float(sys.argv[sys.argv.index('--radius2') + 1]) if '--radius2' in sys.argv else float(par['radius2'])
    if '--enum' in sys.argv:
        from fpylll import IntegerMatrix, GSO, Enumeration, EnumerationError
        A = IntegerMatrix.from_matrix(B); M = GSO.Mat(A); M.update_gso()
        r = [M.get_r(i, i) for i in range(K)]
        lc = gh_nodes_log2(r, R2)
        print(f'(ii) full enumeration at radius^2 {R2}: Gaussian-heuristic node estimate 2^{lc:.2f}')
        if lc > 40 and '--force' not in sys.argv:
            print('     refused: infeasible (pass --force to try anyway). NOTHING CERTIFIED by enumeration.')
        else:
            E = Enumeration(M, nr_solutions=10**6)
            try:
                sols = E.enumerate(0, K, R2 + 0.5, 0)
            except EnumerationError:
                sols = []
            vs = []
            for _, c in sols:
                c = [int(round(x)) for x in c]
                vs.append([sum(c[i] * B[i][j] for i in range(K)) for j in range(K)])
            assert all(member(v, p, w) for v in vs)
            nt = sum(1 for v in vs if max(abs(x) for x in v) <= 1)
            print(f'     COMPLETE (unpruned) enumeration: {len(vs)} vectors (up to sign) with ||v||^2 <= {R2}, '
                  f'all members of L; ternary among them: {nt}; nodes {E.get_nodes()}')
            for v in sorted(vs, key=lambda v: describe(v))[:10]:
                print('     ', describe(v), ' '.join(map(str, v)))
    try:
        V = [[int(x) for x in l.split()] for l in open(pre + '_vectors.txt') if l.strip() and not l.startswith('#')]
    except FileNotFoundError:
        V = []
    print(f'(iii) shortest vectors found by reduction ({len(V)} listed):')
    for v in sorted(V, key=describe)[:10]:
        n2, wt, mx = describe(v)
        print(f'     norm2={n2} weight={wt} maxabs={mx} ternary={mx <= 1} member={member(v, p, w)}')


if __name__ == '__main__':
    main()
