import itertools, time
r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
assert (r - 1) % (1 << 32) == 0
g = 7  # multiplicative generator of the BLS12-381 scalar field
def mu(N):
    w = pow(g, (r - 1) // N, r); assert pow(w, N // 2, r) == r - 1
    return [pow(w, i, r) for i in range(N)]
def neg(i, N): return (i + N // 2) % N
for N in (1 << 9, 1 << 11, 1 << 12):
    t0 = time.time(); X = mu(N); seen = {}; nontriv = 0
    for i in range(N):
        for j in range(i, N):
            s = (X[i] + X[j]) % r
            if s == 0:          # x + (-x): the antipodal zero, skip
                continue
            if s in seen:
                k, l = seen[s]
                if {k, l} != {i, j}: nontriv += 1
            else:
                seen[s] = (i, j)
    print(f"N=2^{N.bit_length()-1}: 2-sums x+y (x != -y) {len(seen)} distinct; nontrivial x+y=z+w collisions: {nontriv}  ({time.time()-t0:.1f}s)", flush=True)
for N in (1 << 7, 1 << 8):
    t0 = time.time(); X = mu(N); seen = {}; nontriv = 0
    for i, j, k in itertools.combinations_with_replacement(range(N), 3):
        # skip sums containing an antipodal pair (they reduce to a single element)
        if neg(i, N) in (j, k) or neg(j, N) == k: continue
        s = (X[i] + X[j] + X[k]) % r
        if s in seen and sorted(seen[s]) != sorted((i, j, k)): nontriv += 1
        else: seen.setdefault(s, (i, j, k))
    print(f"N=2^{N.bit_length()-1}: 3-sums without antipodal pairs {len(seen)}; nontrivial x+y+z=u+v+w collisions: {nontriv}  ({time.time()-t0:.1f}s)", flush=True)
