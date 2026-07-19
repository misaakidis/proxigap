"""A0(5) analogue for (i,k): is the family {F_j} pairwise distinct up to twist?

`a0_distinctness_theorem.md` proves it at (i,k) = (1,2) via

    D_chi(j,j') = sum_{t!=0} T_j(t) conj(T_{j'}(t)) conj(chi(t)),

an isomorphism forcing |D_chi| = p(p-1) ~ p^2, killed by |D_chi| <= 2 p^{3/2}.
Its Step A reduces the scan to two candidate chi using det F_j -- which I do NOT
know for general (i,k).  So instead of assuming the candidates, scan ALL of them:

reindexing t = g^m turns chi-twisting into a DFT over Z/(p-1), so ONE FFT gives
D_chi for every multiplicative character at once, in O(p log p).  That is a
strictly stronger check than the two-candidate version, and needs no determinant.

READ-OFF.  j = j' is the control: D_1 = sum|T_j|^2 ~ p^2, the "isomorphic" value.
For j != j', distinctness predicts max_chi |D_chi| = O(p^{3/2}).  So the
diagnostic is  max_chi |D_chi| / p^{3/2}  -- O(1) means distinct, ~sqrt(p) means
NOT distinct.  (1,2) is carried as calibration: it is a theorem there.
"""

import numpy as np
from experiments.layer1_rank_k4_fft import proot, pow_arr, is_prime


def traces_all_j(p, d, i, k):
    """T_j(t) for every t and every j = 1..d-1, via the binning FFT."""
    g = proot(p)
    log = np.zeros(p, dtype=np.int64)
    x = 1
    for e in range(p - 1):
        log[x] = e
        x = x * g % p
    a = np.arange(1, p, dtype=np.int64)
    ai, ak = pow_arr(a, i, p), pow_arr(a, k, p)
    base = np.exp(2j * np.pi * ai / p)
    out = {}
    for j in range(1, d):
        rho = np.exp(2j * np.pi * ((j * log[a]) % d) / d)
        w = np.zeros(p, dtype=complex)
        np.add.at(w, ak, rho * base)
        out[j] = np.fft.fft(w)
    return out, log, g


def max_twist(p, Tj, Tj2, log, g):
    """max over ALL multiplicative characters chi of |sum_{t!=0} Tj conj(Tj2) conj(chi(t))|."""
    t = np.arange(1, p, dtype=np.int64)
    f = Tj[t] * np.conj(Tj2[t])
    F = np.zeros(p - 1, dtype=complex)
    F[log[t]] = f                      # reindex by discrete log
    return np.abs(np.fft.fft(F)).max()


if __name__ == "__main__":
    D = 4
    print("diagnostic: max_chi |D_chi| / p^{3/2}.   O(1) => distinct;  ~sqrt(p) => NOT")
    print("j = j' is the control: it must come out ~sqrt(p) (the isomorphic value p^2).\n")
    print(f"{'(i,k)':>8}{'p':>9}{'sqrt(p)':>9}{'j=j* (control)':>16}{'max over j!=j*':>16}")
    for (i, k) in [(1, 2), (1, 3), (2, 3), (1, 4)]:
        for p in (4093, 16381, 65537):
            assert is_prime(p) and p % D == 1
            T, log, g = traces_all_j(p, D, i, k)
            p32 = p ** 1.5
            ctrl = max(max_twist(p, T[j], T[j], log, g) for j in range(1, D)) / p32
            off = [max_twist(p, T[j], T[j2], log, g) / p32
                   for j in range(1, D) for j2 in range(1, D) if j != j2]
            tag = f"({i},{k})" + ("  CALIB" if (i, k) == (1, 2) else "")
            print(f"{tag:>8}{p:>9}{np.sqrt(p):>9.1f}{ctrl:>16.2f}{max(off):>16.2f}", flush=True)
        print()
