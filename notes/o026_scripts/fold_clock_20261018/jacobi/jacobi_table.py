"""Complete table of Jacobi sums of 2-power order N | p-1 over F_p, as elements of Z[zeta_N] (basis zeta^0..zeta^{N/2-1}),
each up to a root of unity, certified by J*conj(J) = p.  Row J(chi, chi^i), i = 1..N-2, at every level 2,4,...,N_max;
every J(chi^a, chi^b) is a Galois conjugate of a row entry or lives one level down.

Method (level N from level N/2).  sigma: zeta -> -zeta (chi -> chi psi, psi quadratic).  Hasse-Davenport duplication
g(chi) g(chi psi) = chibar(4) g(chi^2) g(psi) gives, with J = J(chi, chi^i),
   sigma(J) * J = K_i,   K_i = chibar(4)^{i+1} p J(chi^2, chi^{2i}) / J(chi^{i+1}, chi^{i+1})   (i odd)
                         K_i = chi(4)^i       J(chi^2, chi^{2i}) * J(chi^i, chi^i)              (i even),
all of order N/2.  Then J is fixed by the involution tau(x) = (K_i/p) sigma(conj x), whose fixed lattice in Z[zeta_N] has rank N/4;
inside it J generates the sublattice J * O_{K'} (K' = fixed field of sigma conj), the Stickelberger congruences cut it out,
and LLL finds J as the unique vector of coefficient norm p (AM-GM: norm p forces |J|^2 = p in every embedding).
Degenerate sums: J(chi^a, 1) = -1, J(chi^a, chi^{-a}) = -chi^a(-1).
"""
import sys, os, time, random, json
from flint import fmpz_mat
from jacobi_tower import ring_mul, conj, zeta_pow, sigma, stick_support, exp_of, primitive_root, direct_jacobi

def galois(a, u, phi):                 # zeta^m -> zeta^{um}
    N = 2*phi; r = [0]*phi
    for m, c in enumerate(a):
        if c:
            e = (u*m) % N
            if e < phi: r[e] += c
            else: r[e-phi] -= c
    return r

def embed(a, phi_small, phi):          # Z[zeta_{N'}] -> Z[zeta_N], zeta_{N'} = zeta_N^{phi/phi_small}
    k = phi // phi_small; r = [0]*phi
    for m, c in enumerate(a): r[m*k] += c
    return r

class Table:
    """rows[N][i] = J_N(chi_N, chi_N^i) as an element of Z[zeta_N] (length N/2); chi_N = chi_Nmax^{Nmax/N}, so ind_N(x) = ind_Nmax(x) mod N."""
    def __init__(self, p, w0, Nmax):
        self.p, self.Nmax = p, Nmax
        self.w = {N: pow(w0, Nmax//N, p) for N in self._levels()}
        self.rows = {}
        self.ind_m1 = exp_of(p-1, p, w0, Nmax)
        self.e4 = exp_of(4, p, w0, Nmax)
    def _levels(self):
        N = 2; L = []
        while N <= self.Nmax: L.append(N); N *= 2
        return L
    def J(self, N, a, b):
        phi = N//2; a %= N; b %= N
        if a == 0 or b == 0: return [-1] + [0]*(phi-1)
        if (a+b) % N == 0: return [-c for c in zeta_pow(a*self.ind_m1, phi)]
        if a % 2 == 0 and b % 2 == 0: return embed(self.J(N//2, a//2, b//2), phi//2, phi)
        if a % 2 == 1: u, i = a, b*pow(a, -1, N) % N
        else: u, i = b, a*pow(b, -1, N) % N
        return galois(self.rows[N][i], u, phi)
    def build(self, log=None):
        self.rows[2] = {}
        for N in self._levels()[1:]:
            self.rows[N] = {}; t0 = time.time(); phi = N//2
            for i in range(1, N-1):
                j = N-1-i
                if j in self.rows[N]:
                    self.rows[N][i] = ring_mul(zeta_pow(self.ind_m1, phi), self.rows[N][j], phi); continue
                self.rows[N][i] = self._row_entry(N, i)
                if log: print("  N", N, "i", i, "done %.1fs" % (time.time()-t0), file=log, flush=True)
    def _row_entry(self, N, i):
        return self._solve(N, i, self._K(N, i))
    def _K(self, N, i):
        p, phi = self.p, N//2
        A = embed(self.J(N//2, 1, i), phi//2, phi)              # J(chi^2, chi^{2i})
        if i % 2 == 1:
            B = embed(self.J(N//2, (i+1)//2, (i+1)//2), phi//2, phi)   # J(chi^{i+1}, chi^{i+1})
            Bc = conj(B, phi); nB = ring_mul(B, Bc, phi)[0]
            K = ring_mul(ring_mul(zeta_pow(-(i+1)*self.e4, phi), A, phi), Bc, phi)
            K = [c * (p // nB) for c in K]
        else:
            B = embed(self.J(N//2, i//2, i//2), phi//2, phi)           # J(chi^i, chi^i)
            K = ring_mul(ring_mul(zeta_pow(i*self.e4, phi), A, phi), B, phi)
        return K
    def _solve(self, N, i, K):
        p, phi = self.p, N//2
        # fixed lattice of tau(x) = (K/p) sigma(conj x):  p x - K sigma(conj x) = 0, integer kernel via LLL on [BIG*A | I]
        cols = []
        for m in range(phi):
            e = [0]*phi; e[m] = 1
            img = ring_mul(K, sigma(conj(e, phi), phi), phi)
            cols.append([p*e[j] - img[j] for j in range(phi)])
        BIG = 1 << (p.bit_length() + 2*phi + 64)
        M = fmpz_mat([[BIG*cols[m][j] for j in range(phi)] + [1 if t == m else 0 for t in range(phi)] for m in range(phi)])
        R = M.lll()
        Bv = [[int(R[t, phi+j]) for j in range(phi)] for t in range(phi) if all(int(R[t, j]) == 0 for j in range(phi))]
        kdim = len(Bv)
        S = stick_support(1, i, N); w = self.w[N]
        Mc = [[sum(c*pow(w, t*m, p) for m, c in enumerate(b)) % p for b in Bv] for t in S]
        A_ = [row[:] for row in Mc]; piv = []; rr = 0
        for col in range(kdim):
            pr = next((q for q in range(rr, len(A_)) if A_[q][col]), None)
            if pr is None: continue
            A_[rr], A_[pr] = A_[pr], A_[rr]
            inv = pow(A_[rr][col], -1, p); A_[rr] = [x*inv % p for x in A_[rr]]
            for q in range(len(A_)):
                if q != rr and A_[q][col]:
                    f = A_[q][col]; A_[q] = [(x - f*y) % p for x, y in zip(A_[q], A_[rr])]
            piv.append(col); rr += 1
            if rr == len(A_): break
        gens = []
        for fc in [c for c in range(kdim) if c not in piv]:
            y = [0]*kdim; y[fc] = 1
            for q, pc in enumerate(piv): y[pc] = (-A_[q][fc]) % p
            gens.append(y)
        for q in range(kdim):
            y = [0]*kdim; y[q] = p; gens.append(y)
        H = fmpz_mat(gens).hnf()
        rows = [[int(H[q, j]) for j in range(kdim)] for q in range(H.nrows()) if any(int(H[q, j]) for j in range(kdim))]
        # The lattice is now J*O_{K'}: orthogonal basis J (norm p) and v_i (norm 2p).  Reduce in x-coordinates (the
        # coefficient norm is the canonical norm / phi; y-coordinates over Bv carry the wrong quadratic form).
        from fpylll import IntegerMatrix, LLL, BKZ, GSO
        from fpylll.algorithms.bkz2 import BKZReduction
        def to_x(y):
            x = [0]*phi
            for yi, b in zip(y, Bv):
                if yi:
                    for m, c in enumerate(b): x[m] += yi*c
            return x
        cur = [to_x(y) for y in rows]
        blocks = [2, 10, 20, 30, 40, 50, 60]
        for attempt in range(30):
            Am = IntegerMatrix.from_matrix(cur)
            bs = blocks[min(attempt, len(blocks)-1)]
            if bs > 2 and Am.nrows > bs:
                LLL.reduction(Am)
                M_ = GSO.Mat(Am, float_type="ld" if p.bit_length() < 60 else "mpfr"); M_.update_gso()
                BKZReduction(M_)(BKZ.Param(block_size=bs, flags=BKZ.AUTO_ABORT, max_loops=8))
            else:
                LLL.reduction(Am)
            cur = [[Am[q, j] for j in range(phi)] for q in range(Am.nrows) if any(Am[q, j] for j in range(phi))]
            byn = {}
            for x in cur: byn.setdefault(sum(v*v for v in x), []).append(x)
            if os.environ.get("JDEBUG"): print("   attempt", attempt, "rows", len(cur), "norms/p", sorted(round(n/p, 2) for n in byn)[:6], file=sys.stderr)
            if p in byn:
                x = byn[p][0]; assert ring_mul(x, conj(x, phi), phi) == [p]+[0]*(phi-1); return x
            for b in byn.get(3*p, []):
                for v in byn.get(2*p, []):
                    for sgn in (1, -1):
                        x = [u + sgn*t for u, t in zip(b, v)]
                        if sum(c*c for c in x) == p:
                            assert ring_mul(x, conj(x, phi), phi) == [p]+[0]*(phi-1); return x
            V = byn.get(2*p, [])
            if V and len(cur) > 1:
                G = [[sum(a*b for a, b in zip(xq, xv)) for xv in V] for xq in cur]
                BIG = 1 << (2*p.bit_length() + 2*len(cur) + 64)
                M = fmpz_mat([[BIG*G[q][t] for t in range(len(V))] + [1 if u == q else 0 for u in range(len(cur))] for q in range(len(cur))])
                Rk = M.lll()
                ker = [[int(Rk[q, len(V)+u]) for u in range(len(cur))] for q in range(Rk.nrows()) if all(int(Rk[q, t]) == 0 for t in range(len(V)))]
                cur = [[sum(kq[u]*cur[u][j] for u in range(len(cur))) for j in range(phi)] for kq in ker]
        raise RuntimeError("no generator found at N=%d i=%d (fixed lattice rank %d, congruences %d)" % (N, i, kdim, rr))

if __name__ == '__main__':
    if sys.argv[1] == 'validate':
        p = int(sys.argv[2]); Nmax = 256; g = primitive_root(p); w0 = pow(g, (p-1)//Nmax, p)
        T = Table(p, w0, Nmax); t0 = time.time(); T.build(); print("built in %.1fs" % (time.time()-t0))
        phi = Nmax//2; bad = 0; tot = 0
        random.seed(3)
        pairs = [(a, b) for a in range(1, Nmax) for b in range(1, Nmax) if (a+b) % Nmax]
        for (a, b) in random.sample(pairs, 120) + [(1, 1), (1, 2), (2, 1), (3, 5), (64, 64), (128, 1), (1, 128), (2, 2)]:
            Jd = direct_jacobi(p, g, Nmax, a, b); Jt = T.J(Nmax, a, b); tot += 1
            Jt = embed(Jt, len(Jt), phi) if len(Jt) != phi else Jt
            ok = any(ring_mul(Jt, zeta_pow(e, phi), phi) == Jd for e in range(Nmax))
            if not ok: bad += 1; print("MISMATCH", a, b)
        print("p", p, ": %d/%d table entries equal the direct Jacobi sum up to a root of unity" % (tot-bad, tot))
    elif sys.argv[1] == 'bls':
        r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
        random.seed(1)
        while True:
            x0 = random.randrange(2, r); w0 = pow(x0, (r-1)//256, r)
            if pow(w0, 128, r) != 1: break
        T = Table(r, w0, 256)
        with open("jacobi_table_r.log", "w") as log:
            print("w0 =", w0, file=log, flush=True); t0 = time.time(); T.build(log); print("total %.1fs" % (time.time()-t0), file=log)
        json.dump({"r": r, "w0": w0, "Nmax": 256, "convention": "chi_N = chi^(256/N), chi(x) = zeta_256^e with x^((r-1)/256) = w0^e; P_N = (r, zeta_N - w0^(256/N)); rows[N][i] = J(chi_N, chi_N^i) in Z[zeta_N], basis zeta_N^0..zeta_N^(N/2-1), zeta_N^(N/2) = -1, up to a root of unity; J(chi_N^a, chi_N^b) = Galois image sigma_a of rows[N][b/a] (a odd), or one level down (a, b even)",
                   "rows": {str(N): {str(i): v for i, v in T.rows[N].items()} for N in T.rows}}, open("jacobi_table_r.json", "w"))
