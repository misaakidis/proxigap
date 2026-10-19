"""Forbidden move 9: fold the same prime past its own splitting horizon.  p = 97 has v_2(p-1) = 5: split at conductor 32 (the model),
residue degree 2 at conductor 64 (p = 33 mod 64, Frobenius t -> 33 t on Z/64, i.e. t -> t + 32 on odd t).  Conductor-64 model:
H = mu_64 in F_{p^2}, hole sets of size 30, minor e_3 e_2 - e_4 e_1.  Three strata sampled separately:
 (a) orbits with a Frobenius-fixed member  -> predicted accident rate 1/p  (minor in the subring Z[zeta_32] up to a unit),
 (b) near-exact: antipodal union of 14 pairs + 2 singles (minor = (zeta^a+zeta^b) * subring element) -> 1/p,
 (c) generic  -> 1/p^2.
Also the same at conductor 32 for the same p (split): generic rate 1/p, as a control."""
import random, sys
p = 97; n = next(n for n in range(2, p) if pow(n, (p-1)//2, p) == p-1)   # F_{p^2} = F_p[s]/(s^2 - n)
def mul(x, y): return ((x[0]*y[0] + x[1]*y[1]*n) % p, (x[0]*y[1] + x[1]*y[0]) % p)
def add(x, y): return ((x[0]+y[0]) % p, (x[1]+y[1]) % p)
def pw(x, e):
    r = (1, 0)
    while e:
        if e & 1: r = mul(r, x)
        x = mul(x, x); e >>= 1
    return r
q = p*p
for a in range(1, p):
    w = pw((a, 1), (q-1)//64)
    if pw(w, 32) == (p-1, 0): break
H = [pw(w, j) for j in range(64)]
def minor(T):
    e = [(1, 0), (0, 0), (0, 0), (0, 0), (0, 0)]
    for t in T:
        x = H[t]
        for j in range(4, 0, -1): e[j] = add(e[j], mul(e[j-1], x))
    return add(mul(e[3], e[2]), (lambda m: ((-m[0]) % p, (-m[1]) % p))(mul(e[4], e[1])))
random.seed(3); S = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
# (a) Frobenius-fixed: orbits of t -> 33t on Z/64: {t, t+32} for odd t (16 pairs), singletons for even t (32); size 30 = 2a + b
def fixed_T():
    while True:
        a = random.randint(0, 15); b = 30 - 2*a
        if 0 <= b <= 32: break
    odd = random.sample([t for t in range(1, 64, 2) if t < 32], a); even = random.sample(range(0, 64, 2), b)
    return [t for o in odd for t in (o, o+32)] + even
def near_exact_T():
    pairs = random.sample(range(32), 14); used = set(t for pr in pairs for t in (pr, pr+32))
    free = [t for t in range(64) if t not in used and (t+32) % 64 not in used]
    while True:
        a, b = random.sample(free, 2)
        if (a - b) % 2 == 1 and (a + 32) % 64 != b: return [t for pr in pairs for t in (pr, pr+32)] + [a, b]
def generic_T():
    while True:
        T = random.sample(range(64), 30)
        pairs = sum(1 for t in T if t < 32 and t+32 in T)
        if pairs <= 10: return T
res = {}
for name, gen, rate in (("fixed-orbit", fixed_T, 1/p), ("near-exact", near_exact_T, 1/p), ("generic", generic_T, 1/p**2)):
    acc = 0
    for _ in range(S):
        if minor(gen()) == (0, 0): acc += 1
    res[name] = (acc, S*rate)
    print("conductor 64, p = 97 (degree 2): %-11s accidents %5d  predicted %8.1f" % (name, acc, S*rate), flush=True)
# control: conductor 32 at the same prime (split), generic hole sets of size 14 in mu_32 = H^2
H32 = [H[2*j] for j in range(32)]
def minor32(T):
    e = [(1, 0), (0, 0), (0, 0), (0, 0), (0, 0)]
    for t in T:
        x = H32[t]
        for j in range(4, 0, -1): e[j] = add(e[j], mul(e[j-1], x))
    return add(mul(e[3], e[2]), (lambda m: ((-m[0]) % p, (-m[1]) % p))(mul(e[4], e[1])))
acc = 0
for _ in range(S):
    T = random.sample(range(32), 14)
    if all((t+16) % 32 in T for t in T): continue
    if minor32(T) == (0, 0): acc += 1
print("conductor 32, p = 97 (split, control): generic accidents %d  predicted %.1f" % (acc, S/p))
