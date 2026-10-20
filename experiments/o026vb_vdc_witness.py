#!/usr/bin/env python3
"""
o026vb — the van der Corput set is a universal witness for rank drops of DFT submatrices on 2-power domains, and the existence of bad
error sets for monomial lines at every agreement margin (round note §193; theorem and checks by lane G).

Runtime: about 2 min (N = 16 every margin, N = 32 margins 2-4, random row sets; ranks modulo q = 7*2^20 + 1).  The scratch run
notes/o026_scripts/vdc_witness_20261020/vdc_log.txt also covers N = 32 at a = 5, 8 and an 8 % sample at N = 64 (a = 3, 5), 0 disagreements.

Definitions.  N = 2^K; S_n := bitrev_K([0, n)), the first n points of the van der Corput order.  A set is balanced at every 2-adic scale
if each residue class mod 2^i holds floor or ceil of (size)/2^i of its points, for every i (equivalently, recursively: the parity
classes split floor/ceil and each class is again balanced one level down).

Claims.
(1) [P] Universal witness.  For every field with mu_N in F and char F != 2, every row set R of Z/N and every n <= N:
        rank [zeta^{r e}]_{r in R, e in S_n} = n   iff   R contains an n-subset balanced at every 2-adic scale.
    Proof by induction on K: for n even S_n is the antipodal pairs over S'_{n/2}; replacing each pair by its sum and difference splits the
    matrix into the even-row and odd-row blocks over S'_{n/2} (the polyphase classes); for n odd the extra point's square is the next
    van der Corput point, and it raises the rank iff one child row set reaches full rank at ceil(n/2), which is the recursion of the
    balanced split.  S_t contains floor(t/d) cosets of mu_d plus a remainder inside one further coset for every d, so it is the
    Alexeev-Cahill-Mixon witness at every scale at once.
(2) [P] Corollary.  In characteristic 0 a monomial line x^{k+c1}, x^{k+c2} at any agreement margin a >= 2 has a bad error set (including
    correlated agreement) iff R = [0, t+a) minus {c1, c2} has no balanced t-subset, and then S_t and its rotations are bad.  The criterion is
    nested across scales: testing one 2-adic scale at a time is wrong (smallest counterexample N = 16, a = 3, t = 6, (c1, c2) = (2, 4)).
    Over F_p the direction "no balanced subset implies S_t bad" still holds; the converse holds only in characteristic 0.
(3) [P]+[T] Binomial lines (s_u = e_{c1} + alpha e_{c3}, s_w = e_{c2} + beta e_{c4}): if [0, D) minus {c1, c2, c3, c4} has a balanced t-subset there
    is no bad set (drop the two binomial rows, apply (1); needs a >= 4); the full criterion does not close: at N = 16 on 260 random lines per
    margin, a = 3: 50 lines with bad sets, 13 of them with a balanced leading-term set, 35 detected by S_t; a = 4: 26, 11, 14
    (scratch log notes/o026_scripts/vdc_witness_20261020/binomial_log.txt).

The prize is not proved.
"""
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'notes', 'o026_scripts', 'vdc_witness_20261020')
sys.path.insert(0, SRC)
from construct import feasible, rank_mod, root, Q  # noqa: E402


def bitrev(i, K):
    return int(format(i, '0%db' % K)[::-1], 2) if K else 0


def vdc(n, K):
    return [bitrev(i, K) for i in range(n)]


def full_rank(R, T, N, g):
    return rank_mod([[pow(g, (r * e) % N, Q) for e in T] for r in R]) == len(T)


def check(N, cases):
    K = N.bit_length() - 1
    g = root(N)
    dis = 0
    for R, n in cases:
        dis += full_rank(R, vdc(n, K), N, g) != feasible(R, n, N)
    return len(cases), dis


def monomial_cases(N, a):
    cases = []
    for t in range(1, N - a + 1):
        L = t + a
        for c1 in range(L):
            for c2 in range(c1 + 1, L):
                cases.append(([r for r in range(L) if r not in (c1, c2)], t))
    return cases


def main():
    random.seed(5)
    for N, alist in ((16, (2, 3, 4, 5, 6, 8)), (32, (2, 3, 4))):
        for a in alist:
            n, dis = check(N, monomial_cases(N, a))
            assert dis == 0, (N, a, dis)
            print("N=%d a=%d: %d monomial lines, universal-witness criterion exact" % (N, a, n))
        cases = []
        for _ in range(300):
            m = random.randrange(2, N + 1)
            R = random.sample(range(N), m)
            cases.append((R, random.randrange(1, m + 1)))
        n, dis = check(N, cases)
        assert dis == 0
        print("N=%d: %d random row sets, exact" % (N, n))
    # the smallest single-scale counterexample: every scale separately satisfiable, no balanced 6-subset, and S_6 is bad
    R = [r for r in range(9) if r not in (2, 4)]
    assert not feasible(R, 6, 16)
    assert not full_rank(R, vdc(6, 4), 16, root(16))
    assert sorted(vdc(6, 4)) == [0, 2, 4, 8, 10, 12]
    print("N=16 a=3 t=6 line (2,4): no balanced 6-subset, S_6 = {0,2,4,8,10,12} is bad")
    log = open(os.path.join(SRC, 'binomial_log.txt')).read()
    for a, vals in ((3, (260, 50, 13, 35)), (4, (260, 26, 11, 14))):
        m = re.search(r"N=16 a=%d binomial lines: \{'lines': (\d+), 'bad': (\d+), 'bad_but_mono_balanced': (\d+), 'mono_unbal_but_nobad': \d+, 'vdc_detects': (\d+)" % a, log)
        assert tuple(map(int, m.groups())) == vals, (a, m.groups())
    assert "'safe_violated': 0" in log
    print("binomial lines (scratch log): partial criterion only; the safe direction never violated")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
