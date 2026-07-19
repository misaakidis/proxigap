import numpy as np
from math import gcd
from experiments.layer1_rank_k4_fft import proot, pow_arr

# Verify, over ALL chi and several (i,k,p,j,j'):
#  (L1) |D_chi| = sqrt(p) * |B_chi|
#  (S)  B_chi = 0 unless  rho^{j-j'} * chi^k  is trivial on mu_e,  e = gcd(i,p-1)
#  (Bd) |B_chi| <= e*(i+k)*p          [what Weil would give]
def run(p, d, i, k, j, jp):
    g = proot(p); log = np.zeros(p, dtype=np.int64); x = 1
    for e_ in range(p - 1):
        log[x] = e_; x = x * g % p
    a = np.arange(1, p, dtype=np.int64)
    ai, ak = pow_arr(a, i, p), pow_arr(a, k, p)
    rho = lambda e_: np.exp(2j * np.pi * ((e_ * log[a]) % d) / d)
    def T(e_):
        w = np.zeros(p, dtype=complex); np.add.at(w, ak, rho(e_) * np.exp(2j * np.pi * ai / p))
        return np.fft.fft(w)
    Tj, Tjp = T(j), T(jp)
    A = rho(j) * np.exp(2j * np.pi * ai / p)
    Bv = np.conj(rho(jp)) * np.exp(-2j * np.pi * ai / p)
    diff = (ak[:, None] - ak[None, :]) % p
    outer = A[:, None] * Bv[None, :]
    e = gcd(i, p - 1)
    m = (j - jp) % d
    mu_e = [pow(g, (p - 1) // e * s, p) for s in range(e)]      # mu_e
    l1err, bmax, sel_viol = 0.0, 0.0, 0
    t = np.arange(1, p)
    for c in range(1, p - 1):   # chi nontrivial; c=0 is A0(2), separate
        cv = np.zeros(p, dtype=complex)
        cv[a] = np.exp(2j * np.pi * (c * log[a] % (p - 1)) / (p - 1))
        B = np.sum(outer * cv[diff])
        D = np.sum(Tj[t] * np.conj(Tjp[t]) * np.conj(cv[t]))
        l1err = max(l1err, abs(abs(D) - np.sqrt(p) * abs(B)))
        bmax = max(bmax, abs(B) / p)
        # selection rule: Lambda = rho^m * chi^k  trivial on mu_e ?
        lam = sum(np.exp(2j*np.pi*((m*log[z])%d)/d) * np.exp(2j*np.pi*(k*c*log[z] % (p-1))/(p-1))
                  for z in mu_e)
        triv = abs(lam.real - e) < 1e-6
        if not triv and abs(B) > 1e-6 * p:
            sel_viol += 1
    return l1err, bmax, e * (i + k), sel_viol

print(f"{'(i,k)':>7}{'p':>6}{'j,j*':>7}{'max|  |D|-sqrt(p)|B| |':>22}{'max|B|/p':>10}{'bound':>7}{'sel viol':>9}")
for (i, k) in [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (2, 5)]:
    for p in (401, 1009):
        if (p - 1) % 4: continue
        l1, bm, bd, sv = run(p, 4, i, k, 1, 2)
        print(f"({i},{k}){p:>6}{'1,2':>7}{l1:>22.2e}{bm:>10.2f}{bd:>7}{sv:>9}", flush=True)
