import itertools, time, sys
from perline_lib import setup
def scan(n, k, bits=30):
    p, D = setup(n, bits)
    res = {}
    for m in range(k + 2, n):
        h = m - k
        pairs = [(a, b) for a in range(k, n) for b in range(k, n) if a != b]
        G = {pr: set() for pr in pairs}
        for A in itertools.combinations(range(n), m):
            xs = [D[i] for i in A]
            # moments M[r] = sum_a a^r / z'(a) for r = 0 .. n-1+h-1
            R = n + h
            M = [0] * R
            for a in xs:
                z = 1
                for b in xs:
                    if b != a: z = z * (a - b) % p
                c = pow(z, p - 2, p); pw = 1
                for r in range(R):
                    M[r] = (M[r] + c * pw) % p; pw = pw * a % p
            for (a, b) in pairs:
                s1 = M[a:a + h]; s2 = M[b:b + h]
                j = next((r for r in range(h) if s2[r]), None)
                if j is None: continue
                gam = (-s1[j]) * pow(s2[j], p - 2, p) % p
                if all((s1[r] + gam * s2[r]) % p == 0 for r in range(h)):
                    G[(a, b)].add(gam)
        best = max(G.items(), key=lambda kv: len(kv[1]))
        top = sorted(((len(v), pr) for pr, v in G.items()), reverse=True)[:4]
        res[m] = (len(best[1]), best[0], top)
        print(f"n={n} k={k} m={m} h={h} delta={1-m/n:.4f}: max bad gamma over monomial pencils {len(best[1])} at {best[0]}; top {top}", flush=True)
    return res
t0 = time.time()
scan(16, 8); scan(16, 4); scan(16, 2)
print("time %.0fs" % (time.time() - t0), flush=True)
