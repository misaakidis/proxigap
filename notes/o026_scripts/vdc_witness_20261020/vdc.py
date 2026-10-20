#!/usr/bin/env python3
"""Lane G scratch: the van der Corput column set S_n = bitrev_K([0, n)) is a universal witness.
Theorem under test: for N = 2^K, any R in Z/N, n <= N:  rank [z^{r e}]_{r in R, e in S_n} = n  iff  R has an n-subset balanced at
every 2-adic scale.  Checked mod q = 7*2^20 + 1 on (A) every monomial line R = [0, t+a) minus {c1, c2}, (B) random R.  ~1-3 min."""
import sys, random
sys.path.insert(0, '/tmp/claude-1000/-home-marios-source-proxigap/f1c64680-d7d6-4288-96eb-8f34a12eac49/scratchpad/lanes/G/acm')
from construct import feasible, rank_mod, root, Q

def bitrev(i, K): return int(format(i, '0%db' % K)[::-1], 2) if K else 0
def vdc(n, K): return [bitrev(i, K) for i in range(n)]

def rankRT(R, T, N, g): return rank_mod([[pow(g, (r * e) % N, Q) for e in T] for r in R])

def check(N, cases):
    K = N.bit_length() - 1; g = root(N); agree = dis = 0; ex = []
    for R, n in cases:
        full = rankRT(R, vdc(n, K), N, g) == n
        if full == feasible(R, n, N): agree += 1
        else: dis += 1; ex.append((R, n))
    return agree, dis, ex[:3]

if __name__ == "__main__":
    random.seed(5)
    for N, alist in ((16, (2, 3, 4, 5, 6, 8)), (32, (2, 3, 4, 5, 8)), (64, (3, 5))):
        for a in alist:
            cases = []
            for t in range(1, N - a + 1):
                L = t + a
                for c1 in range(L):
                    for c2 in range(c1 + 1, L):
                        if N == 64 and random.random() > 0.08: continue
                        cases.append(([r for r in range(L) if r not in (c1, c2)], t))
            print("N=%d a=%d monomial lines: rank(S_t) full == balanced t-subset exists: %d agree, %d disagree %s" % ((N, a) + check(N, cases)), flush=True)
        cases = []
        for _ in range(400 if N < 64 else 150):
            m = random.randrange(2, N + 1); R = random.sample(range(N), m); n = random.randrange(1, m + 1); cases.append((R, n))
        print("N=%d random row sets: %d agree, %d disagree %s" % ((N,) + check(N, cases)), flush=True)
    print("done; the prize is not proved")
