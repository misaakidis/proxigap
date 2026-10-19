"""Jacobi sums of 2-power order over F_p as elements of Z[zeta_N], N | p-1, via Stickelberger + LLL,
certified by J * conj(J) = p in the ring; Gross-Koblitz / binomial first digit checked at a small prime.

Conventions.  g = generator of F_p^x, ind = log_g.  chi(x) = zeta_N^{ind(x)}  (chi = omega_T^{(p-1)/N}).
J(a,b) = sum_{x != 0,1} chi^a(x) chi^b(1-x) in Z[zeta_N], basis 1..zeta^{phi-1}, zeta^phi = -1, phi = N/2.
Prime above p: P_t = (p, zeta - w^t), w = g^{(p-1)/N}, t in (Z/N)^x.  J(a,b) mod P_t = sum x^{ta(p-1)/N}(1-x)^{tb(p-1)/N} mod p,
which is 0 unless <ta/N> + <tb/N> >= 1 (Stickelberger), and then equals  -(-1)^A C(B, p-1-A)  with A = <ta/N>(p-1), B = <tb/N>(p-1).
Gross-Koblitz (f = 1): with chi^a = omega_T^{-a'}, a' = (p-1) - <a/N>(p-1) etc., for a'+b' < p-1:
   J = -Gamma_p(a'/(p-1)) Gamma_p(b'/(p-1)) / Gamma_p((a'+b')/(p-1))   in Z_p, embedding zeta -> Teichmueller(w).
"""
import sys, random
from math import gcd
from flint import fmpz_mat, fmpz

def ring_mul(a, b, phi):
    r = [0]*(2*phi)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: r[i+j] += x*y
    return [r[i] - r[i+phi] for i in range(phi)]

def conj(a, phi):                      # zeta -> zeta^{-1} = -zeta^{phi-1}
    N = 2*phi; r = [0]*phi
    for i, x in enumerate(a):
        e = (-i) % N
        if e < phi: r[e] += x
        else: r[e-phi] -= x
    return r

def zeta_pow(e, phi):
    N = 2*phi; e %= N; r = [0]*phi
    if e < phi: r[e] = 1
    else: r[e-phi] = -1
    return r

def primitive_root(p):
    fac = []; m = p-1; q = 2
    while q*q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0: m //= q
        q += 1
    if m > 1: fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in fac): return g

def stick_support(a, b, N):
    """t in (Z/N)^x with <ta/N> + <tb/N> < 1  (J(a,b) lies in P_t exactly there, for chi = omega_T^{(p-1)/N})."""
    return [t for t in range(1, N, 2) if (t*a % N) + (t*b % N) < N]

def ideal_basis(p, w, N, S):
    """Z-basis of I = {f in Z[zeta]: f(w^t) = 0 mod p for t in S}: rows p*zeta^i (i<|S|) and zeta^i P_S(zeta) (i<phi-|S|)."""
    phi = N//2
    P = [1]
    for t in S:                        # P_S(x) = prod (x - w^t) mod p
        wt = pow(w, t, p)
        Q = [0]*(len(P)+1)
        for i, c in enumerate(P):
            Q[i+1] = (Q[i+1] + c) % p
            Q[i] = (Q[i] - c*wt) % p
        P = Q
    d = len(S); rows = []
    for i in range(d):
        row = [0]*phi; row[i] = p; rows.append(row)
    for i in range(phi-d):
        row = [0]*phi
        for j, c in enumerate(P):
            c = c if c <= p//2 else c-p
            row[i+j] += c
        rows.append(row)
    return rows

def find_generator(p, w, N, S, tries=3):
    phi = N//2
    B = fmpz_mat(ideal_basis(p, w, N, S))
    for k in range(tries):
        R = B.lll()
        for i in range(phi):
            v = [int(R[i, j]) for j in range(phi)]
            if sum(x*x for x in v) == p:
                return v
        # reshuffle and retry
        rows = [[int(R[i, j]) for j in range(phi)] for i in range(phi)]
        random.shuffle(rows); B = fmpz_mat(rows)
    return None

def direct_jacobi(p, g, N, a, b):
    phi = N//2; ind = [0]*p; x = 1
    for i in range(p-1): ind[x] = i; x = x*g % p
    J = [0]*phi
    for x in range(2, p):
        e = (a*ind[x] + b*ind[(1-x) % p]) % N
        if e < phi: J[e] += 1
        else: J[e-phi] -= 1
    return J

def evaluate(J, p, wt):                # J(zeta -> wt) mod p
    return sum(c*pow(wt, i, p) for i, c in enumerate(J)) % p

def gamma_p_mod_p(x_num, x_den, p):   # Gamma_p(x) mod p, x = num/den in Z_p; Gamma_p(n) = (-1)^n (n-1)! for n>=1 restricted
    n = x_num * pow(x_den, -1, p) % p   # n = x mod p, in [0, p-1]
    if n == 0: return 1                 # Gamma_p(0)=1
    f = 1
    for j in range(1, n): f = f*j % p
    return (-1)**n * f % p

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'calibrate':
        p = 7681; g = primitive_root(p); print("p", p, "g", g)
        for N in (4, 8, 16, 32, 64, 128, 256):
            phi = N//2; w = pow(g, (p-1)//N, p)
            for (a, b) in [(1, 1), (1, 2), (1, N-3)]:
                if (a+b) % N == 0: continue
                J = direct_jacobi(p, g, N, a, b)
                JJ = ring_mul(J, conj(J, phi), phi); assert JJ == [p]+[0]*(phi-1), (N, a, b)
                S = stick_support(a, b, N)
                zero = [t for t in range(1, N, 2) if evaluate(J, p, pow(w, t, p)) == 0]
                assert zero == S, (N, a, b, zero, S)
                # first digit at t not in S
                for t in range(1, N, 2):
                    if t in S: continue
                    A = (t*a % N)*(p-1)//N; Bq = (t*b % N)*(p-1)//N
                    from math import comb
                    pred = (-(-1)**A * comb(Bq, p-1-A)) % p
                    assert evaluate(J, p, pow(w, t, p)) == pred, (N, a, b, t)
                # Stickelberger + LLL recovers J up to a root of unity
                v = find_generator(p, w, N, S)
                assert v is not None, (N, a, b)
                ok = any(ring_mul(v, zeta_pow(e, phi), phi) == J or ring_mul(v, zeta_pow(e, phi), phi) == [-c for c in J] for e in range(N))
                assert ok, (N, a, b)
            print(" N", N, "direct = Stickelberger support = binomial digit = LLL generator (up to root of unity): ok")
        # Gross-Koblitz check mod p for N = 256, (a,b) = (1,1): chi = omega_T^{(p-1)/N}; chi^a = omega_T^{-a'}, a' = p-1 - a(p-1)/N
        N = 256; w = pow(g, (p-1)//N, p); J = direct_jacobi(p, g, N, 1, 1)
        a1 = (p-1) - (p-1)//N; b1 = a1
        # a'+b' >= p-1 here, so use the conjugate t where the sum is < p-1: for chi^{ta}, a' = p-1 - <t/N>(p-1); need a'+b' < p-1 i.e. <t/N> > 1/2
        for t in (255, 129, 131):
            at = (p-1) - (t % N)*(p-1)//N; bt = at
            if at + bt >= p-1: continue
            lhs = evaluate(J, p, pow(w, t, p))
            G = lambda num: gamma_p_mod_p(num, p-1, p)
            rhs = (-G(at)*G(bt)*pow(G(at+bt), -1, p)) % p
            print(" Gross-Koblitz first digit, N=256, J(chi,chi) at P_%d: direct %d, -Gamma Gamma/Gamma %d" % (t, lhs, rhs))
    elif mode == 'bls':
        r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
        random.seed(1)
        # primitive 256th root: x^{(r-1)/256} of exact order 256
        while True:
            x = random.randrange(2, r); w0 = pow(x, (r-1)//256, r)
            if pow(w0, 128, r) != 1: break
        print("r bits", r.bit_length(), "w0 = x^((r-1)/256) with x =", x)
        import time
        for N in [int(s) for s in sys.argv[2:]] or (4, 8, 16, 32, 64, 128, 256):
            phi = N//2; w = pow(w0, 256//N, r)
            t0 = time.time()
            S = stick_support(1, 1, N)
            v = find_generator(r, w, N, S)
            dt = time.time()-t0
            if v is None:
                print("N", N, "dim", phi, ": LLL did not find a vector of norm r  (%.1fs)" % dt); continue
            JJ = ring_mul(v, conj(v, phi), phi); assert JJ == [r]+[0]*(phi-1)
            print("N", N, "dim", phi, ": J(chi,chi) found and certified J*conj(J) = r  (%.1fs)" % dt)
            print("   coefficients (zeta^0..):", v[:8], "..." if phi > 8 else "")
            with open("jacobi_r_N%d.txt" % N, "w") as f:
                f.write("# J(chi,chi), chi of order %d on F_r, r = BLS12-381 scalar, basis zeta^0..zeta^%d, zeta^%d=-1, up to a root of unity; P = (r, zeta - w), w = %d\n" % (N, phi-1, phi, w))
                f.write(" ".join(map(str, v)) + "\n")

# ---------------------------------------------------------------- halving by sigma(J) = c * conj(J)
def sigma(a, phi):                     # zeta -> -zeta
    return [(-1)**m * x for m, x in enumerate(a)]

def exp_of(x, p, w, N):                # e with x^{(p-1)/N} = w^e
    y = pow(x, (p-1)//N, p); z = 1
    for e in range(N):
        if z == y: return e
        z = z*w % p
    raise ValueError

def tau_on_basis(cbar_e, phi):
    """tau(x) = zeta^{c_e} * sigma(conj(x)) as a signed permutation of the monomials: returns (pi, sign)."""
    N = 2*phi; pi = [0]*phi; sg = [0]*phi
    for m in range(phi):
        e = (cbar_e - m) % N; s = (-1)**m          # conj: zeta^m -> zeta^{-m}; sigma(zeta^{-m}) = (-1)^m zeta^{-m}
        if e >= phi: e -= phi; s = -s
        pi[m] = e; sg[m] = s
    return pi, sg

def eigenlattice(pi, sg, eps, phi):
    rows = []
    for m in range(phi):
        if pi[m] == m:
            if sg[m] == eps:
                v = [0]*phi; v[m] = 1; rows.append(v)
        elif m < pi[m]:
            v = [0]*phi; v[m] = 1; v[pi[m]] = eps*sg[m]; rows.append(v)
    return rows

def halved_generator(p, w, N, S, cbar_e, eps):
    phi = N//2
    pi, sg = tau_on_basis(cbar_e, phi)
    Bv = eigenlattice(pi, sg, eps, phi); k = len(Bv)
    # congruences: for t in S, sum_i y_i Bv_i(w^t) = 0 mod p
    M = [[sum(c*pow(pow(w, t, p), m, p) for m, c in enumerate(b)) % p for b in Bv] for t in S]
    # kernel of M mod p (columns = y)
    A = [row[:] for row in M]; piv = []; rrow = 0
    for col in range(k):
        pr = next((i for i in range(rrow, len(A)) if A[i][col]), None)
        if pr is None: continue
        A[rrow], A[pr] = A[pr], A[rrow]
        inv = pow(A[rrow][col], -1, p); A[rrow] = [x*inv % p for x in A[rrow]]
        for i in range(len(A)):
            if i != rrow and A[i][col]:
                f = A[i][col]; A[i] = [(x - f*y) % p for x, y in zip(A[i], A[rrow])]
        piv.append(col); rrow += 1
        if rrow == len(A): break
    free = [c for c in range(k) if c not in piv]
    gens = []
    for fc in free:
        y = [0]*k; y[fc] = 1
        for i, pc in enumerate(piv): y[pc] = (-A[i][fc]) % p
        gens.append(y)
    for i in range(k):
        y = [0]*k; y[i] = p; gens.append(y)
    H = fmpz_mat(gens).hnf()
    rows = [[int(H[i, j]) for j in range(k)] for i in range(H.nrows()) if any(int(H[i, j]) for j in range(k))]
    R = fmpz_mat(rows).lll()
    for i in range(R.nrows()):
        y = [int(R[i, j]) for j in range(k)]
        x = [0]*phi
        for yi, b in zip(y, Bv):
            for m, c in enumerate(b): x[m] += yi*c
        if sum(v*v for v in x) == p:
            return x, k, rrow
    return None, k, rrow

if __name__ == '__main__' and sys.argv[1] == 'halve':
    if sys.argv[2] == 'calibrate':
        for p in (7681, 12289):
            g = primitive_root(p); N = 256; phi = 128; w = pow(g, (p-1)//N, p)
            J = direct_jacobi(p, g, N, 1, 1)
            prod = ring_mul(J, sigma(J, phi), phi)               # = c * p
            cs = [e for e in range(N) if prod == [p*v for v in zeta_pow(e, phi)]]
            e2 = exp_of(2, p, w, N); e16 = 4*e2 % N
            print("p", p, ": J*sigma(J) = p*zeta^%s ; ind(16) = %d, -ind(16) = %d (mod 256)" % (cs, e16, (-e16) % N))
            c_e = cs[0]; cbar_e = c_e        # tau(x) = c * sigma(conj x) fixes J (sigma(conj J) = conj(c conj J) = cbar J)
            tJ = ring_mul(zeta_pow(c_e, phi), sigma(conj(J, phi), phi), phi)
            eps = 1 if tJ == J else (-1 if tJ == [-v for v in J] else None)
            print("   tau(J) = eps*J with eps =", eps)
            S = stick_support(1, 1, N)
            x, k, rk = halved_generator(p, w, N, S, cbar_e, eps)
            print("   eigenlattice rank", k, "independent congruences", rk, "->", "found, certified" if x and ring_mul(x, conj(x, phi), phi) == [p]+[0]*(phi-1) else "not found")
            if x:
                ok = any(ring_mul(x, zeta_pow(e, phi), phi) in (J, [-v for v in J]) for e in range(N))
                print("   equals the direct J(chi,chi) up to a root of unity:", ok)
    else:
        import time
        r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
        random.seed(1)
        while True:
            x0 = random.randrange(2, r); w0 = pow(x0, (r-1)//256, r)
            if pow(w0, 128, r) != 1: break
        N = 256; phi = 128; w = w0
        e2 = exp_of(2, r, w, N); e16 = 4*e2 % N
        print("r: ind(2) mod 256 =", e2, " ind(16) mod 256 =", e16)
        S = stick_support(1, 1, N)
        for c_e in (e16, (-e16) % N):            # both conventions; the certificate decides
            for eps in (1, -1):
                t0 = time.time()
                x, k, rk = halved_generator(r, w, N, S, c_e, eps)
                print("c = zeta^%d eps %+d: rank %d, congruences %d: %s (%.1fs)" % (c_e, eps, k, rk, "FOUND" if x else "none", time.time()-t0))
                if x:
                    assert ring_mul(x, conj(x, phi), phi) == [r]+[0]*(phi-1)
                    print("   certified J*conj(J) = r; coefficients:", x[:6], "...")
                    with open("jacobi_r_N256.txt", "w") as f:
                        f.write("# J(chi,chi), chi of order 256 on F_r (BLS12-381 scalar), basis zeta^0..zeta^127, zeta^128=-1, up to a root of unity; P = (r, zeta - w), w = %d; chi(x) = zeta^e where x^((r-1)/256) = w^e\n" % w)
                        f.write(" ".join(map(str, x)) + "\n")
                    raise SystemExit
