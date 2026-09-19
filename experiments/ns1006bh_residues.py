r"""The residue picture of a bad gamma, and how it moves when the window slides.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 68.
Fourier framing: a syndrome sequence is S_j = sum_x c_x x^j, generating function sum_x c_x / (1 - xY): a pole at each tone, RESIDUE = amplitude of the tone = error value (Forney).
If u, w are written on a common set R of N tones (always possible: N tones are a basis), then u + gamma w lies in W_T (T in R) iff the combined residue u_x + gamma w_x vanishes on R \ T:
      gamma = - u_x / w_x  on the dropped tones:   a bad gamma is a value taken a times by the residue ratio   (destructive interference of the two amplitudes at a tones at once).
  S1  two-term line Y^i0 (1 + gamma Y^M), n = 16, M = a = 2, R = pi^{-1}(S+), |S+| = 4: the ratio -u_x/w_x is constant on each fibre and equals e_l(S)/e_{l-1}(S), S = S+ minus the fibre   (mod p, exact)
  S2  sliding the window (l = 1..s):  gamma_l = e_l/e_{l-1} = ((s-l+1)/l) * (centre of gravity of S with weights e_{l-1}(S \ y));   gamma_{s+1-l} = 1/conj(gamma_l)  (inversion J);
      prod_l gamma_l = e_s(S), a root of unity (the winding = sum of the exponents);  |gamma_l| crosses 1 at mid-band.   (floating point, mu_32, |S| = 7)"""
import sys, itertools, cmath, math, random
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import nullspace
p = 1179649; n = 16; N = 8; M = 2
def solve(A, b):
    """unique solution of A x = b mod p (A square, invertible)"""
    m = len(A); R = [list(A[i]) + [b[i]] for i in range(m)]
    for c in range(m):
        pr = next(i for i in range(c, m) if R[i][c] % p); R[c], R[pr] = R[pr], R[c]; iv = pow(R[c][c], -1, p); R[c] = [x * iv % p for x in R[c]]
        for i in range(m):
            if i != c and R[i][c]: f = R[i][c]; R[i] = [(x - f * y) % p for x, y in zip(R[i], R[c])]
    return [R[i][m] for i in range(m)]
def es(vals, mod=None):
    E = [1]
    for x in vals:
        E = [(E[j] if j < len(E) else 0) + (x * E[j - 1] if j else 0) for j in range(len(E) + 1)]
        if mod: E = [v % mod for v in E]
    return E
if __name__ == "__main__":
    g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and pow(x, (p - 1) // 3, p) != 1); om = pow(g, (p - 1) // n, p); w8 = pow(om, M, p)
    ok = tot = 0
    for Sp in itertools.combinations(range(8), 4):
        R = sorted(x for y in Sp for x in (y, y + 8)) ; R = [x for x in range(n) if (x % 8) in Sp]
        V = [[pow(om, x * j, p) for x in R] for j in range(N)]                                     # S_j = sum_x c_x x^j, j = 0..N-1
        for i0 in range(N - M):
            eu = [0] * N; ew = [0] * N; eu[i0] = 1; ew[i0 + M] = 1; cu = solve(V, eu); cw = solve(V, ew)
            for y in Sp:
                xs = [i for i, x in enumerate(R) if x % 8 == y]
                if any(cw[i] == 0 for i in xs): continue
                ratios = {(-cu[i] * pow(cw[i], -1, p)) % p for i in xs}; S = [z for z in Sp if z != y]; E = es([pow(w8, z, p) for z in S], p); l = (6 - i0 + (6 - i0) % 2) // 2
                tot += 1; ok += len(ratios) == 1 and E[l - 1] != 0 and (ratios.pop() - E[l] * pow(E[l - 1], -1, p)) % p == 0
    print(f"S1  PASS {ok}/{tot}: on every fibre the residue ratio -u_x/w_x is constant and equals e_l(S)/e_(l-1)(S)")
    rng = random.Random(4); nh = 32; s = 7
    for trial in range(3):
        A = sorted(rng.sample(range(nh), s)); S = [cmath.exp(2j * math.pi * a / nh) for a in A]; E = es(S); gam = [E[l] / E[l - 1] for l in range(1, s + 1)]
        for l in range(1, s + 1):
            wts = [es(S[:i] + S[i + 1:])[l - 1] for i in range(s)]; cog = sum(y * wt for y, wt in zip(S, wts)) / sum(wts)
            assert abs(gam[l - 1] - (s - l + 1) / l * cog) < 1e-9 and abs(gam[s - l] - 1 / gam[l - 1].conjugate()) < 1e-9
        prod = 1
        for x in gam: prod *= x
        assert abs(prod - E[s]) < 1e-9
        print(f"S2  S = {A}: |gamma_l|, l = 1..{s}: " + "  ".join(f"{abs(x):.3f}" for x in gam) + f";   product = e_s = zeta^{sum(A) % nh} (winding);  arguments/2pi: " + " ".join(f"{cmath.phase(x) / (2 * math.pi) % 1:.3f}" for x in gam))
