import time
r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
g = 7
for logN in (4, 8, 12, 16, 20):
    N = 1 << logN; t0 = time.time()
    w = pow(g, (r - 1) // N, r)
    # S1 = sum_{z != 1} 1/((1-z)(1-z^-1)),  S2 = sum_{z != 1} 1/(1-z)^2   (batch inversion)
    zs = []; z = 1
    for _ in range(N):
        zs.append(z); z = z * w % r
    terms1 = [((1 - x) * (1 - pow(x, N - 1, r))) % r for x in zs[1:]] if N <= 1 << 12 else None
    # Montgomery batch inverse
    def batch_inv(a):
        pref = [1] * (len(a) + 1)
        for i, x in enumerate(a): pref[i + 1] = pref[i] * x % r
        inv = pow(pref[-1], r - 2, r); out = [0] * len(a)
        for i in range(len(a) - 1, -1, -1):
            out[i] = inv * pref[i] % r; inv = inv * a[i] % r
        return out
    zinv = [zs[(N - i) % N] for i in range(N)]
    d1 = [((1 - zs[i]) * (1 - zinv[i])) % r for i in range(1, N)]
    d2 = [((1 - zs[i]) ** 2) % r for i in range(1, N)]
    S1 = sum(batch_inv(d1)) % r; S2 = sum(batch_inv(d2)) % r
    inv12 = pow(12, r - 2, r)
    E1 = (N * N - 1) * inv12 % r; E2 = (-(N - 1) * (N - 5)) * inv12 % r
    print(f"N=2^{logN}: sum 1/((1-z)(1-1/z)) == (N^2-1)/12 in F_r: {S1 == E1};  sum 1/(1-z)^2 == -(N-1)(N-5)/12: {S2 == E2}  ({time.time()-t0:.1f}s)", flush=True)
