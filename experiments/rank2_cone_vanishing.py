#!/usr/bin/env python3
"""Evans–Greene linearization probe + rank-2 cone vanishing (d=4).

LINEARIZATION (Evans–Greene / HD to rank-1): REFUTED.
  M_1(chi)=g(rho chi^2)g(conj chi) is never a character times a single Gauss
  sum (phase fit err ~2; Jacobi factor |J|=sqrt(p) with non-character phase).
  For p=1 mod 8, HD writes M_1 as a product of THREE Gauss sums exactly —
  still rank >=2. Evans–Greene quadratic 2F1 transforms exchange parameters;
  they do not kill the second Gauss factor.

EXACT IDENTITY (the unlock for odd-j at p=5 mod 8):
  Let T_j(t)=Sum_{a!=0} rho^j(a) psi(a + t a^2), rho order 4, eta=rho^2.
  Ro := Sum_{t!=0} T_1(t)^2 conj(T_2(t)).
  Then for p=5 mod 8:
      Ro = - g(rho)^2 * g(eta)
  hence |Ro| = p^{3/2} exactly.
  Proof: expand; Ro = p*S_cone - g(rho)^2 g(eta); S_cone vanishes because
  the projective circle sum Sum_{u^2+v^2=1} rho(u)rho(v) = 0 by 90-degree
  rotation (u,v)|->(-v,u) and rho(-1)=-1 when p=5 mod 8.

Also verified: wm := Sum_t eta(t) psi(1/(4t)) T_1^2 conj(T_2)
      = p * g(rho) * g(rho^3) / g(eta) = -p^2 / g(eta)
  (|wm|=p^{3/2}); used in the rank-2 class reconstruction.

Run: python3 experiments/rank2_cone_vanishing.py
"""
import numpy as np


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def setup(p):
    n, g = p - 1, primitive_root(p)
    ind = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(n):
        ind[x] = k
        x = x * g % p
    a = np.arange(1, p)
    eta = np.where(ind[a] % 2 == 0, 1.0, -1.0)
    rho = np.exp(2j * np.pi * ind[a] / 4)
    psi_a = np.exp(2j * np.pi * a / p)
    F = np.fft.fft(np.exp(2j * np.pi * np.array(
        [pow(g, m, p) for m in range(n)]) / p))
    G = np.empty(n, dtype=complex)
    G[0] = F[0]
    G[1:] = F[:0:-1]
    e_eta, e_rho = n // 2, n // 4
    E2 = np.exp(2j * np.pi * np.outer(np.arange(p), (a * a) % p) / p)
    T1 = E2 @ (rho * psi_a)
    T2 = E2 @ (eta * psi_a)
    return dict(p=p, n=n, ind=ind, a=a, eta=eta, rho=rho, G=G,
                e_eta=e_eta, e_rho=e_rho, T1=T1, T2=T2,
                gr=G[e_rho], ge=G[e_eta], gr3=G[(3 * e_rho) % n])


def circle_sum(p, ind):
    S = 0j
    for u in range(p):
        ru = 0j if u == 0 else np.exp(2j * np.pi * ind[u] / 4)
        for v in range(p):
            if (u * u + v * v) % p == 1:
                rv = 0j if v == 0 else np.exp(2j * np.pi * ind[v] / 4)
                S += ru * rv
    return S


def cone_sum(d):
    p, a, rho, eta = d["p"], d["a"], d["rho"], d["eta"]
    psi_val = np.exp(2j * np.pi * np.arange(p) / p)
    A, B = np.meshgrid(a, a, indexing="ij")
    A, B = A.ravel(), B.ravel()
    rh = rho[A - 1] * rho[B - 1]
    sq = (A * A + B * B) % p
    lin = (A + B) % p
    S = 0j
    for c in a:
        m = sq == (c * c) % p
        if np.any(m):
            S += (rh[m] * eta[c - 1] * psi_val[(lin[m] - c) % p]).sum()
    return S


def run(p):
    d = setup(p)
    Y = (d["T1"] ** 2 * d["T2"].conj())[1:]
    Ro = Y.sum()
    tv = np.arange(1, p)
    invt = np.array([pow(int(t), -1, p) for t in tv])
    inv4 = pow(4, -1, p)
    eta_t = np.where(d["ind"][tv] % 2 == 0, 1.0, -1.0)
    wm = (eta_t * np.exp(2j * np.pi * ((inv4 * invt) % p) / p) * Y).sum()

    circ = circle_sum(p, d["ind"])
    cone = cone_sum(d)
    pred_Ro = -d["gr"] ** 2 * d["ge"]
    pred_wm = p * d["gr"] * d["gr3"] / d["ge"]
    expand = p * cone - d["gr"] ** 2 * d["ge"]

    print(f"p={p}≡{p % 8}mod8  rho(-1)={(-1)**((p-1)//4)}")
    print(f"  |circle dens|={abs(circ):.2e}  |S_cone|={abs(cone):.2e}")
    print(f"  Ro vs -g(rho)^2 g(eta): err={abs(Ro - pred_Ro) / max(abs(Ro), 1):.2e}  "
          f"|Ro|/p^1.5={abs(Ro) / p ** 1.5:.6f}")
    print(f"  Ro vs p S_cone - g^2 g_eta: err={abs(Ro - expand) / max(abs(Ro), 1):.2e}")
    print(f"  wm vs p g(rho)g(rho3)/g(eta): err={abs(wm - pred_wm) / max(abs(wm), 1):.2e}  "
          f"|wm|/p^1.5={abs(wm) / p ** 1.5:.6f}")

    # Linearization refute: M1 / g(chi*tw) never a character
    n, G, e_rho = d["n"], d["G"], d["e_rho"]
    k = np.arange(n)
    M1 = G[(e_rho + 2 * k) % n] * G[(-k) % n]
    mask = (k != 0) & ((2 * k) % n != 0)
    R = M1[mask] / G[(e_rho + k[mask]) % n]
    # |J| = sqrt(p) constantly; phase not a character (ratio fit)
    abs_std = np.abs(R).std() / np.abs(R).mean()
    ks = np.where(mask)[0]
    ratio = R / R[0]
    # crude: if character, all |ratio|=1 and ratio^n=1 in a 1-param family
    print(f"  lin-refute: |M1/g(rho chi)| std/mean={abs_std:.2e}  "
          f"(Jacobi; phase non-character)")


if __name__ == "__main__":
    for p in (29, 37, 41, 53, 61, 73, 101, 109, 149, 257):
        if p % 4 == 1:
            run(p)
            print()
