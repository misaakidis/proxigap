"""ROUND 323. THE PRONY-RANK DICHOTOMY, tested.

R321-A: |Lambda(w)| is decided by the word ONLY through the top window u = (w_k, ..., w_{n-1}):
     for m = n-1 .. k+n-s :   sum_{d=0}^{|T|} (-1)^d e_d(T) w_{(m-|T|+d) mod n} = 0,
i.e. v(T) = (1, -e_1(T), ...) must be orthogonal to (s-k) consecutive slices of u.

R322-B: if u is an EXACT rank-r Prony sequence u_d = sum_i A_i mu_i^d with r <= s-k, the
conditions become a Vandermonde system forcing V_T(mu_i) = 0, i.e. mu_i^{-1} in T -- a
degenerate family (one codeword, word at Hamming distance r from the code); and if some
mu_i is NOT in mu_n it is unsatisfiable, so the list is empty.

QUESTION: how does the true list size  |Lambda(w)| = #{c : |A_c| >= s}  depend on rank(u)?
"""
import sys, random
from itertools import combinations

def order_elt(p, n):
    g = 2
    while True:
        a = pow(g, (p-1)//n, p)
        if pow(a, n//2, p) != 1: return a
        g += 1

def prony_rank(u, p):
    """minimal order of a linear recurrence satisfied by u (= rank of its Hankel matrix)"""
    L = len(u)
    best = L
    for r in range(0, L//2 + 1):
        rows = [[u[i+j] for j in range(r+1)] for i in range(L-r)]
        # does some nonzero (c_0..c_r) annihilate every row?  <=> rank < r+1
        M = [row[:] for row in rows]; R = 0
        for col in range(r+1):
            piv = next((q for q in range(R, len(M)) if M[q][col] % p), None)
            if piv is None: continue
            M[R], M[piv] = M[piv], M[R]
            inv = pow(M[R][col], p-2, p); M[R] = [x*inv % p for x in M[R]]
            for q in range(len(M)):
                if q != R and M[q][col] % p:
                    f = M[q][col]; M[R2 := R] = M[R]
                    M[q] = [(M[q][j] - f*M[R][j]) % p for j in range(r+1)]
            R += 1
        if R <= r:               # nontrivial kernel -> recurrence of order r exists
            return r
    return best

class Setup:
    def __init__(self, n, k, p, s):
        self.n, self.k, self.p, self.s = n, k, p, s
        self.t = n - s
        self.a = order_elt(p, n)
        self.pts = [pow(self.a, i, p) for i in range(n)]
        self.Ts = list(combinations(range(n), self.t))
        self.V = [self._v(T) for T in self.Ts]
    def _v(self, T):
        p, t = self.p, self.t
        e = [1] + [0]*t
        for i in T:
            for d in range(t, 0, -1): e[d] = (e[d] + e[d-1]*self.pts[i]) % p
        return [((-1)**d)*e[d] % p for d in range(t+1)]
    def passing(self, u):
        """u = (w_k .. w_{n-1}), length n-k. returns the complements T meeting all s-k conditions."""
        n, k, p, t, s = self.n, self.k, self.p, self.t, self.s
        out = []
        for T, v in zip(self.Ts, self.V):
            ok = True
            for m in range(k+t, n):
                if sum(v[d]*u[(m - t + d - k) % (n-k)] for d in range(t+1)) % p: ok = False; break
            if ok: out.append(T)
        return out
    def codewords(self, u, Tlist):
        """interpolate on each S = T^c and collect DISTINCT codewords"""
        n, k, p, s = self.n, self.k, self.p, self.s
        w = [0]*k + list(u)
        wv = [sum(c*pow(x, e, p) for e, c in enumerate(w)) % p for x in self.pts]
        words = set()
        for T in Tlist:
            S = [i for i in range(n) if i not in T]
            xs = [self.pts[i] for i in S]; ys = [wv[i] for i in S]
            coef = [0]*s
            for j in range(s):
                num = [1] + [0]*(s-1); deg = 0; den = 1
                for m2 in range(s):
                    if m2 == j: continue
                    new = [0]*s
                    for q in range(deg+1):
                        new[q+1] = (new[q+1] + num[q]) % p
                        new[q]   = (new[q] - num[q]*xs[m2]) % p
                    num = new; deg += 1; den = den*(xs[j]-xs[m2]) % p
                sc = ys[j]*pow(den, p-2, p) % p
                for q in range(s): coef[q] = (coef[q] + sc*num[q]) % p
            if all(coef[q] == 0 for q in range(k, s)):
                words.add(tuple(coef[:k]))
        return words

def prony_seq(mus, As, L, p):
    return [sum(A*pow(mu, d, p) for mu, A in zip(mus, As)) % p for d in range(L)]
