"""Configuration-specific counterexamples: for a hole set T at the conductor-32 model, the primes at which T is an accident are
exactly the prime ideals dividing D(T) = s_(2,2,1)(T).  Factor N(D(T)), keep the split primes p = 1 mod 32 (degree one), find the
conjugate ideal (the t with D_T(omega^t) = 0 mod p) and verify by evaluation.  Statistics over random T: number of accidental split
primes per configuration (Mertens: sum over the norm's range of 16/p), the record configuration, explicit spectra for a few T."""
import random, subprocess, sys, math
sys.path.insert(0, '.')
from ideal_mass_c32 import mul, sub, esym, norm
sys.path.insert(0, 'jacobi'); from jacobi_tower import primitive_root
from collections import Counter
random.seed(8); S = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
def spectrum(T):
    E = esym(T); D = sub(mul(E[3], E[2]), mul(E[4], E[1])); n = abs(norm(D))
    if n == 0: return None, []
    fs = sorted(set(int(f) for f in subprocess.run(['factor', str(n)], capture_output=True, text=True).stdout.split(':')[1].split()))
    out = []
    for p in fs:
        if p % 32 != 1: continue
        g = primitive_root(p); w = pow(g, (p-1)//32, p)
        ts = [t for t in range(1, 32, 2) if sum(c*pow(w, t*m, p) for m, c in enumerate(D)) % p == 0]
        out.append((p, ts))
    return n, out
dist = Counter(); record = (0, None, None); examples = []
for _ in range(S):
    T = sorted(random.sample(range(32), 14))
    if all((t+16) % 32 in T for t in T): continue
    n, sp = spectrum(T); k = len(sp); dist[k] += 1
    if k > record[0]: record = (k, T, sp)
    if len(examples) < 3 and k >= 2: examples.append((T, n.bit_length(), sp))
print("accidental split primes per configuration (%d samples):" % S, dict(sorted(dist.items())))
mean = sum(k*v for k, v in dist.items())/sum(dist.values())
print("mean %.3f ; Mertens prediction for a 45-bit norm: sum_{97<=p<2^45, p=1 mod 32} 16/p ~ %.2f" % (mean, (1/1)*math.log(math.log(2**45)/math.log(97))))
for T, bits, sp in examples: print("  T =", T, "norm bits", bits, "accidental at (p, conjugate ideals t):", sp)
print("record: %d accidental split primes, T = %s, spectrum %s" % record)
