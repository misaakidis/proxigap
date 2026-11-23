"""Exhaustive D = 4, e = 2 line census on 8-point domains: mu_8, an ecFFT coset domain, and random domains, same p."""
import subprocess, sys, random
L = sys.argv[1]
ec = {}
for line in open(sys.argv[2]):
    p, rest = line.split(' ', 1); xs = rest.split(':')[1].split()
    ec[int(p)] = xs
for p, xs in ec.items():
    out = {}
    if (p - 1) % 8 == 0:
        g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // 8, p), 4, p) != 1)
        w = pow(g, (p - 1) // 8, p)
        out['mu_8'] = [str(pow(w, i, p)) for i in range(8)]
    out['ecFFT'] = xs
    rng = random.Random(p)
    for t in range(2):
        out[f'random{t}'] = [str(v) for v in rng.sample(range(1, p), 8)]
    for name, dom in out.items():
        r = subprocess.run([L, str(p), '4', '2'] + dom, capture_output=True, text=True).stdout.strip()
        mx = r.split('max=')[1].split()[0] if 'max=' in r else r
        print(f"p={p} {name:8s} max={mx}   {r.split('hist:')[1] if 'hist:' in r else ''}", flush=True)
