#!/usr/bin/env python3
"""
Newton-obstruction self-audit.  rs-mca retracted an all-bases rigidity theorem because
p_4(A)-p_4(B) = 4 e_1 Delta: a frequency they thought slab-fixed was only fixed at e_1=0.

Audit MY OWN identities for a hidden e_1=0 (centred / dilation-normalised) assumption.
Every test below uses DELIBERATELY NON-CENTRED, NON-NORMALISED inputs:
  - p_1(A) != 0  (uncentred),
  - multisets with arbitrary multiplicities,
  - a random dilation a -> lambda*a applied to check base-independence,
  - sections (half-window choices) picked ADVERSARIALLY (not the canonical 0..n/2-1).

A1  fold identity p_{2j}(M) = p_j(M^2) and odd = signed half-window moment: exact, uncentred
A2  the DESCENT: A,B share p_1..p_w  =>  A^2,B^2 share p_1..p_{floor(w/2)}, uncentred
A3  fold bijection M <-> (M^2,d) reconstructs M, for ANY section choice
A4  (R8) char-0 lift uniqueness: j=1 alone forces the half-window difference to 0,
    tested with uncentred lifts and adversarial sections
A5  the rs-mca defect reproduced in OUR coordinates, then shown harmless
"""
import itertools, random
import numpy as np

def mul2(x, y, p):
    (a, b), (c, d) = x, y
    return ((a*c - b*d) % p, (a*d + b*c) % p)

# ---------- multiplicative-domain setup (mu_n <= F_p^*) ----------
def setup(p, n):
    for a in range(2, p):
        g = pow(a, (p-1)//n, p)
        if pow(g, n//2, p) != 1:
            return g
    raise RuntimeError

def psum(mult, g, p, n, k):
    """power sum p_k of a MULTISET given as dict{exponent i: multiplicity}."""
    return sum(m * pow(g, (i*k) % n, p) for i, m in mult.items()) % p


def A1_fold_identity(n=16, trials=3000, seed=1):
    print("=== A1  fold identity, UNCENTRED multisets, exact ===")
    rng = random.Random(seed)
    h = n//2
    bad_even = bad_odd = uncentred = 0
    for _ in range(trials):
        # arbitrary multiset on mu_n: multiplicity 0..3 at each exponent
        M = {i: rng.randint(0, 3) for i in range(n) if rng.random() < 0.5}
        p = 97
        g = setup(p, n)
        if psum(M, g, p, n, 1) != 0:
            uncentred += 1
        # M^2: multiplicity c_y at exponent (2*i mod n) folded to Z/h
        M2 = {}
        for i, m in M.items():
            M2[(i % h)] = M2.get(i % h, 0) + m          # fold: exponent 2i in mu_{n/2}=<g^2>
        gh = pow(g, 2, p)
        for j in range(1, h//2 + 1):
            lhs = psum(M, g, p, n, 2*j)
            rhs = sum(c * pow(gh, (y*j) % h, p) for y, c in M2.items()) % p
            if lhs != rhs:
                bad_even += 1
        # odd: p_{2j-1}(M) = sum_y d_y g^{i_y(2j-1)}, d_y = mult(g^y)-mult(g^{y+h})
        d = {y: M.get(y, 0) - M.get(y+h, 0) for y in range(h)}
        for j in range(1, h//2 + 1):
            lhs = psum(M, g, p, n, 2*j-1)
            rhs = sum(dy * pow(g, (y*(2*j-1)) % n, p) for y, dy in d.items()) % p
            if lhs != rhs:
                bad_odd += 1
    print(f"  trials={trials}, of which uncentred (p_1!=0): {uncentred}")
    print(f"  even-sum identity failures: {bad_even};  odd-sum identity failures: {bad_odd}")
    print(f"  => VERDICT: identity holds with NO centring assumption" if bad_even==bad_odd==0
          else "  => DEFECT FOUND")


def A2_descent(n=16, trials=4000, seed=2):
    print("\n=== A2  the DESCENT is base-free: A,B share p_1..p_w => A^2,B^2 share p_1..p_{w/2} ===")
    rng = random.Random(seed); h = n//2
    p = 97; g = setup(p, n); gh = pow(g, 2, p)
    found = 0; violated = 0; uncentred_cases = 0
    # search for genuine collisions A,B (as SETS) sharing p_1..p_w with p_1 != 0
    for _ in range(trials):
        w = rng.choice([2, 3, 4])
        m = rng.randint(3, 6)
        A = tuple(sorted(rng.sample(range(n), m)))
        # find a B sharing syndromes by brute over a few candidates
        synA = tuple(psum({i:1 for i in A}, g, p, n, k) for k in range(1, w+1))
        for _ in range(30):
            B = tuple(sorted(rng.sample(range(n), m)))
            if B == A: continue
            synB = tuple(psum({i:1 for i in B}, g, p, n, k) for k in range(1, w+1))
            if synA == synB:
                found += 1
                if synA[0] != 0: uncentred_cases += 1
                # check A^2, B^2 share p_1..p_{floor(w/2)}
                A2 = {}; B2 = {}
                for i in A: A2[i%h] = A2.get(i%h,0)+1
                for i in B: B2[i%h] = B2.get(i%h,0)+1
                for j in range(1, w//2 + 1):
                    la = sum(c*pow(gh,(y*j)%h,p) for y,c in A2.items())%p
                    lb = sum(c*pow(gh,(y*j)%h,p) for y,c in B2.items())%p
                    if la != lb: violated += 1
                break
    print(f"  genuine collisions found: {found}, of which uncentred (p_1!=0): {uncentred_cases}")
    print(f"  descent violations: {violated}")
    print(f"  => VERDICT: descent holds including on uncentred collisions" if violated==0
          else "  => DEFECT FOUND")


def A3_bijection_any_section(n=16, trials=2000, seed=3):
    print("\n=== A3  fold bijection reconstructs M for ADVERSARIAL section choices ===")
    rng = random.Random(seed); h = n//2
    bad = 0
    for _ in range(trials):
        M = {i: rng.randint(0, 3) for i in range(n)}
        # adversarial section: for each fibre y, pick rep in {y, y+h} at random
        sec = {y: (y if rng.random() < 0.5 else y+h) for y in range(h)}
        # c_y (section-independent), d_y (section-dependent sign)
        c = {y: M.get(y,0)+M.get(y+h,0) for y in range(h)}
        d = {}
        for y in range(h):
            rep, anti = (sec[y], (y+h if sec[y]==y else y))
            d[y] = M.get(rep,0) - M.get(anti,0)
        # reconstruct
        ok = True
        for y in range(h):
            rep = sec[y]; anti = (y+h if sec[y]==y else y)
            mrep = (c[y]+d[y])//2; manti = (c[y]-d[y])//2
            if (c[y]+d[y])%2 or mrep != M.get(rep,0) or manti != M.get(anti,0):
                ok = False
        if not ok: bad += 1
    print(f"  reconstruction failures over random adversarial sections: {bad}/{trials}")
    print(f"  => VERDICT: bijection is section-independent (a labelling, not a base)" if bad==0
          else "  => DEFECT FOUND")


def A4_char0_lift(n=16, trials=200000, seed=4):
    print("\n=== A4  (R8) char-0 lift uniqueness: j=1 forces half-window diff = 0 ===")
    print("  Test: f integer on the half-window with f(zeta)=0 (Z[zeta_n]) => f=0,")
    print("  with f UNCENTRED (sum f_i != 0) and adversarial section signs.")
    rng = random.Random(seed); h = n//2
    counterexamples = 0; uncentred = 0
    for _ in range(trials):
        # f supported on {0..h-1}, entries in {-3..3}; this is (d-d')/2, arbitrary integers
        f = [rng.randint(-3, 3) for _ in range(h)]
        if not any(f): continue
        if sum(f) != 0: uncentred += 1
        # f(zeta)=0 in basis 1..zeta^{h-1} with zeta^h=-1 means the coeff vector (=f) is 0.
        # So f(zeta)=0 <=> f==0 identically; a NONZERO f can NEVER have f(zeta)=0. Verify by
        # checking f(zeta) mod several primes p=1(n): if all vanish, f would be a counterexample.
        vanishes_all = True
        for p in (97, 193, 257, 353):
            g = setup(p, n)
            val = sum(f[i]*pow(g, i, p) for i in range(h)) % p
            if val != 0:
                vanishes_all = False; break
        if vanishes_all:
            counterexamples += 1
    print(f"  nonzero half-window f tested: ~{trials}, uncentred among them: {uncentred}")
    print(f"  nonzero f with f(g)=0 mod all test primes (would be counterexamples): {counterexamples}")
    print(f"  => VERDICT: no counterexample; deg f < deg Phi_n = n/2 is the whole argument,")
    print(f"     independent of sum(f) (centring) and of section.  [confirmed]" if counterexamples==0
          else "  => DEFECT FOUND")


def A5_rsmca_defect_in_our_coords(n=16, seed=5):
    print("\n=== A5  reproduce the rs-mca defect in our coordinates, show it does NOT bite ===")
    print("  Their defect: p_4(A)-p_4(B) = 4 e_1 Delta, so p_4 not slab-fixed unless e_1=0.")
    print("  Newton: p_4 = e_1 p_3 - e_2 p_2 + e_3 p_1 - 4 e_4.  If A,B share p_1,p_2,p_3")
    print("  and |A|=|B| (so e_1,e_2,e_3 shared), then p_4(A)-p_4(B) = -4(e_4(A)-e_4(B)).")
    rng = random.Random(seed); p = 10007
    # integers (not roots of unity) to isolate the Newton point exactly
    ok = True; shown = 0
    for _ in range(20000):
        m = 5
        A = rng.sample(range(1, 200), m); B = rng.sample(range(1, 200), m)
        def pk(S,k): return sum(x**k for x in S)
        if pk(A,1)==pk(B,1) and pk(A,2)==pk(B,2) and pk(A,3)==pk(B,3):
            e4A = sum(np.prod(c) for c in itertools.combinations(A,4))
            e4B = sum(np.prod(c) for c in itertools.combinations(B,4))
            lhs = pk(A,4)-pk(B,4); rhs = -4*(e4A - e4B)
            if lhs != rhs: ok=False
            shown += 1
            if shown <= 2:
                print(f"    example: p_1={pk(A,1)} (NONzero), p_4 diff={lhs}, -4*(e4 diff)={rhs}, match={lhs==rhs}")
            if shown >= 40: break
    print(f"  Newton relation verified on {shown} uncentred triple-collisions: {'exact' if ok else 'FAIL'}")
    print("  KEY POINT: our fold NEVER claims p_4 is fixed by {p_1,p_2,p_3}. It claims")
    print("  p_4(M) = p_2(M^2) -- a DIFFERENT even datum, an IDENTITY in M, needing no")
    print("  slab and no e_1=0.  The rs-mca hole is a rigidity claim; ours is an identity.")


if __name__ == "__main__":
    A1_fold_identity(); A2_descent(); A3_bijection_any_section()
    A4_char0_lift(); A5_rsmca_defect_in_our_coords()
