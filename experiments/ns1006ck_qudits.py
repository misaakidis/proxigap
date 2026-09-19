r"""Replace the pair of words by a register of qudits.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 122.
n qudits of dimension p sit on the polygon; a Pauli error X^a Z^b (a, b in F_p^n) has the syndrome pair (u, w) = (H a, H b): ONE quantum error is ONE line.
The transversal Clifford shear (a, b) -> (a + gamma b, b) sends the X-syndrome to u + gamma w; the p + 1 points of the line are the p + 1 mutually unbiased bases of a qudit.
  M1  linearity: syndrome(a + gamma b) = u + gamma w for every gamma (the line is the orbit of the error under the shears)
  M2  the uncertainty identity of a Pauli error: with w_s = |supp a u supp b| (symplectic weight), sum over the p + 1 bases of (w_s - wt(a + gamma b)) = w_s exactly:
      every position is invisible in exactly one basis
  M3  correlated agreement = symplectic weight <= t.  An error of symplectic weight t + 1 is misread as a weight-t error in exactly t + 1 of the p + 1 bases
      (gamma = -a_x / b_x, the basis in which position x is invisible), and one of weight t + 2 in none          [(n, k, p) = (16, 8, 97), a = 3, exact search]
  (remark, not a test) qubits proper, p = 2: a line has three points u, w, u + w = the Z-, X-, Y-components of the error: P^1(F_2) is the set of the three Pauli axes
"""
import sys, random, itertools
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
def main():
    n, k, p, a_ = 16, 8, 97, 3; N = n - k; D = Dom(n, p, k, a_); t = D.t; pts = D.pts; rng = random.Random(12)
    syn = lambda e: [sum(e[x] * pow(pts[x], i, p) for x in range(n)) % p for i in range(N)]
    # M1, M2
    for _ in range(200):
        wS = rng.randrange(1, n + 1); R = rng.sample(range(n), wS)
        a = [0] * n; b = [0] * n
        for x in R:
            a[x], b[x] = rng.choice([(rng.randrange(1, p), 0), (0, rng.randrange(1, p)), (rng.randrange(1, p), rng.randrange(1, p))])
        u, w = syn(a), syn(b); deficit = wS - sum(1 for x in range(n) if b[x])                     # the basis gamma = infinity sees b
        for g in range(p):
            s = [(a[x] + g * b[x]) % p for x in range(n)]
            assert syn(s) == [(u[i] + g * w[i]) % p for i in range(N)], "M1"
            deficit += wS - sum(1 for x in range(n) if s[x])
        assert deficit == wS, "M2"
    print(f"PASS M1/M2  200 random Pauli errors on 16 qudits of dimension 97: the line is the shear orbit, and the weight deficits over the 98 bases sum to the symplectic weight")
    # M3
    for extra, want in ((1, None), (2, 0)):
        for _ in range(30):
            R = rng.sample(range(n), t + extra); a = [0] * n; b = [0] * n
            while True:
                for x in R: a[x] = rng.randrange(1, p); b[x] = rng.randrange(1, p)
                ratios = {(-a[x] * pow(b[x], p - 2, p)) % p for x in R}
                if len(ratios) == len(R): break
            g, idx, ca = D.cert(syn(a), syn(b), detail=True); inside = [(int(gg), D.Ts[i]) for gg, i in zip(g.tolist(), idx) if set(D.Ts[i]) <= set(R)]
            assert ca == 0
            if extra == 1:
                assert {gg for gg, T in inside} == ratios and len(inside) == t + 1
                assert all(gg == (-a[x] * pow(b[x], p - 2, p)) % p for gg, T in inside for x in set(R) - set(T))
            else: assert len(inside) == 0
    print(f"PASS M3  t = {t}: symplectic weight t+1 -> misread as weight t in exactly t+1 bases, gamma = -a_x/b_x with x the invisible position (30 errors); weight t+2 -> in none (30 errors)")
if __name__ == "__main__":
    main()
