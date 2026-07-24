#!/usr/bin/env python3
r"""Automata formulas for syndrome gas — transfer matrices and Coh tests.

Weighted automaton on Γ=μ_N (or μ_n): each letter a updates coefficient
vector e ∈ ℂ^{m+1} by the Pascal / transfer rule

    e'_j = e_j + ω_a e_{j−1},     ω_a = ψ(u a + v a²),

i.e. left-multiplication by the bidiagonal matrix T(ω):

    T(ω)_{j,j} = 1,   T(ω)_{j, j−1} = ω  (0-based; j=0..m).

After reading all of Γ, e_j = B(u,v; j) = [t^j] ∏_a (1 + t ω_a).
Fibre dual sum A(u,v) = Σ_j B(j) B(m−j) for the mult-2 / even-n axis case
(Γ=μ_{n/2}, ω_a=ψ(v a)).

Coherence statistics (to test vs L_max / condensation):

    Coh₁(v)   = |π₁|/N = |Σ_a ω_a|/N
    Coh_T(v)  = ‖∏ T(ω_a)‖_{op} / ‖∏ T(1)‖_{op}     (op = 2-norm)
    Coh_★(v)  = |A(v)| / Σ_j √(c_j c_{m−j})           (Cauchy sharpness)
    Coh_K(v)  = max_j |B(j)|/√c_j                       (= K_v profile)

Also: DP fibre automaton on μ_n with state (j, s1, s2) — O(n m p²).
"""
from __future__ import annotations

import math
import sys

import numpy as np


def prim_root(p: int) -> int:
    fac, nn, q = [], p - 1, 2
    while q * q <= nn:
        if nn % q == 0:
            fac.append(q)
            while nn % q == 0:
                nn //= q
        q += 1
    if nn > 1:
        fac.append(nn)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def mu(p: int, n: int) -> list[int]:
    g = prim_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return out


def T_matrix(omega: complex, m: int) -> np.ndarray:
    """(m+1)×(m+1) Pascal transfer for factor (1 + t ω)."""
    T = np.eye(m + 1, dtype=np.complex128)
    for j in range(1, m + 1):
        T[j, j - 1] = omega
    return T


def apply_T(e: np.ndarray, omega: complex) -> np.ndarray:
    """In-place Pascal step: e'_j = e_j + ω e_{j-1} (new array)."""
    out = e.copy()
    out[1:] += omega * e[:-1]
    return out


def automaton_B(omegas: list[complex], m: int) -> np.ndarray:
    """Run WFA: return e[0..m] = B(j)."""
    e = np.zeros(m + 1, dtype=np.complex128)
    e[0] = 1.0
    for w in omegas:
        e = apply_T(e, w)
    return e


def op_norm(M: np.ndarray) -> float:
    # spectral norm via SVD
    return float(np.linalg.svd(M, compute_uv=False)[0])


def axis_coh(p: int, n: int, m: int) -> dict:
    """Even n: Γ=μ_{n/2}, A(0,v) via automaton; Coh stats on each coset."""
    assert n % 2 == 0
    N = n // 2
    Gamma = mu(p, N)
    C = math.comb(n, m)
    g = prim_root(p)
    ncos = (p - 1) // N
    null = sum(math.sqrt(math.comb(N, j) * math.comb(N, m - j)) for j in range(m + 1))
    # ∏ T(1) op-norm reference (all ω=1)
    Pref = np.eye(m + 1, dtype=np.complex128)
    for _ in Gamma:
        Pref = T_matrix(1.0 + 0j, m) @ Pref
    ref_op = op_norm(Pref)

    rows = []
    best = None
    for jr in range(ncos):
        c = pow(g, jr, p)
        omegas = [np.exp(2j * np.pi * ((c * s) % p) / p) for s in Gamma]
        e = automaton_B(omegas, m)
        # A = Σ e_j e_{m-j}
        A = sum(e[j] * e[m - j] for j in range(m + 1))
        pi1 = sum(omegas)
        # transfer product op-norm
        P = np.eye(m + 1, dtype=np.complex128)
        for w in omegas:
            P = T_matrix(w, m) @ P
        coh_T = op_norm(P) / ref_op if ref_op > 0 else float("nan")
        coh1 = abs(pi1) / N
        coh_star = abs(A) / null if null else 0.0
        Ks = [
            abs(e[j]) / math.sqrt(math.comb(N, j)) if math.comb(N, j) else 0.0
            for j in range(m + 1)
        ]
        coh_K = max(Ks)
        L = abs(A) / math.sqrt(C * p)
        row = dict(
            c=c, L=L, Coh1=coh1, CohT=coh_T, CohStar=coh_star, CohK=coh_K,
            A=A, pi1=pi1,
        )
        rows.append(row)
        if best is None or L > best["L"]:
            best = row
    return dict(N=N, null=null, ref_op=ref_op, best=best, rows=rows)


def fibre_dp(p: int, n: int, m: int) -> dict:
    """DP automaton on μ_n: state (j,s1,s2). Returns F, N̄/pois, dens."""
    H = mu(p, n)
    H2 = [(a * a) % p for a in H]
    # dp[j] as dense p×p — use two layers
    cur = np.zeros((p, p), dtype=np.float64)
    cur[0, 0] = 1.0
    for idx, a in enumerate(H):
        a2 = H2[idx]
        # only need up to m takes; track weight via separate layers
        # Use list of layers 0..m
        pass
    # layers[j][s1,s2]
    layers = [np.zeros((p, p), dtype=np.float64) for _ in range(m + 1)]
    layers[0][0, 0] = 1.0
    for idx, a in enumerate(H):
        a2 = H2[idx]
        new = [ly.copy() for ly in layers]
        for j in range(m):
            # add element a: shift
            shifted = np.roll(np.roll(layers[j], a, axis=0), a2, axis=1)
            new[j + 1] += shifted
        layers = new
    hist = layers[m]
    flat = hist.ravel().copy()
    flat[0] = 0
    x = np.delete(flat, 0)
    lam = float(x.mean())
    F = float(x.var()) / lam
    dens = lam / (2 * math.log(p))
    Nz = p * p - 1
    Nbar = float(x.max())
    pois = lam + math.sqrt(2 * lam * math.log(Nz))
    return dict(dens=dens, F=F, Nbar=Nbar, pois=pois, Nbar_pois=Nbar / pois, lam=lam)


def plane_A_max(p: int, n: int, m: int, sample: int | None = None) -> dict:
    """Full dual: A(u,v)=[t^m]∏_{a∈μ_n}(1+t ψ(ua+va²)). Return max |A|/√(Cp)."""
    H = mu(p, n)
    H2 = [(a * a) % p for a in H]
    C = math.comb(n, m)
    norm = math.sqrt(C * p * p)  # Plancherel for 2D DFT of hist
    # Null Cauchy for single B_m: √c_m
    null_Bm = math.sqrt(math.comb(n, m))
    best = dict(L=0.0, u=0, v=0, Coh1=0.0, CohK=0.0, CohT=0.0)
    # reference ∏T(1)
    Pref = np.eye(m + 1, dtype=np.complex128)
    for _ in H:
        Pref = T_matrix(1.0 + 0j, m) @ Pref
    ref_op = op_norm(Pref)

    pairs: list[tuple[int, int]]
    if sample is None:
        pairs = [(u, v) for u in range(p) for v in range(p) if not (u == 0 and v == 0)]
    else:
        rng = np.random.default_rng(0)
        pairs = []
        while len(pairs) < sample:
            u, v = int(rng.integers(0, p)), int(rng.integers(0, p))
            if u or v:
                pairs.append((u, v))

    for u, v in pairs:
        omegas = [
            np.exp(2j * np.pi * ((u * a + v * a2) % p) / p)
            for a, a2 in zip(H, H2)
        ]
        e = automaton_B(omegas, m)
        A = e[m]  # [t^m] product — dual of fibre count
        L = abs(A) / norm
        if L <= best["L"]:
            continue
        pi1 = sum(omegas)
        P = np.eye(m + 1, dtype=np.complex128)
        for w in omegas:
            P = T_matrix(w, m) @ P
        Ks = [
            abs(e[j]) / math.sqrt(math.comb(n, j)) if math.comb(n, j) else 0.0
            for j in range(m + 1)
        ]
        best = dict(
            L=L,
            u=u,
            v=v,
            Coh1=abs(pi1) / n,
            CohK=max(Ks),
            CohT=op_norm(P) / ref_op if ref_op else float("nan"),
            CohBm=abs(A) / null_Bm,
        )
    return best


def newton_cycle_dfa(p: int, n: int, v: int) -> dict:
    """Cycle DFA on C_μ: π_k = Σ_{s∈μ_N} ψ(k v s), N=n/2. States = cosets mod μ."""
    assert n % 2 == 0
    N = n // 2
    Gamma = mu(p, N)
    mu_ord = (p - 1) // N  # |F_p^*/μ_N|
    # Walk k=1..N: state = coset of (k v) in F_p^*/μ_N ≅ C_{μ_ord}
    # Represent coset by discrete log / N
    g = prim_root(p)
    # dlog table
    dlog = [-1] * p
    x = 1
    for i in range(p - 1):
        dlog[x] = i
        x = x * g % p

    def coset(x: int) -> int:
        if x % p == 0:
            return -1
        return dlog[x % p] % mu_ord

    pis = []
    states = []
    for k in range(1, N + 1):
        kv = (k * v) % p
        states.append(coset(kv))
        om = sum(np.exp(2j * np.pi * ((kv * s) % p) / p) for s in Gamma)
        pis.append(om)
    # period of state walk
    period = mu_ord
    for per in range(1, mu_ord + 1):
        if mu_ord % per == 0 and all(
            states[i] == states[i % per] for i in range(len(states)) if states[i] >= 0
        ):
            # weaker: check if states[i+per]==states[i] when defined
            ok = True
            for i in range(len(states) - per):
                if states[i] >= 0 and states[i + per] >= 0 and states[i] != states[i + per]:
                    ok = False
                    break
            if ok:
                period = per
                break
    return dict(
        mu=mu_ord,
        period=period,
        states=states,
        abs_pi=[abs(z) for z in pis],
        max_abs_pi=max(abs(z) for z in pis),
    )


def analyze_cell(p: int, n: int, m: int) -> None:
    print(f"\n=== ({n},{m},{p}) ===")
    fib = fibre_dp(p, n, m)
    print(
        f"  DP-fibre: dens={fib['dens']:.1f} F={fib['F']:.3f} "
        f"N̄/pois={fib['Nbar_pois']:.3f}"
    )
    # Full-plane automaton A=[t^m]∏(1+tω)
    # Full scan if p≤100 else sample
    sample = None if p <= 100 else min(2000, p * p - 1)
    pl = plane_A_max(p, n, m, sample=sample)
    tag = "full" if sample is None else f"sample={sample}"
    print(
        f"  plane[{tag}] max |A|/√(Cp²)={pl['L']:.3f} at (u,v)=({pl['u']},{pl['v']}) "
        f"Coh1={pl['Coh1']:.3f} CohT={pl['CohT']:.3f} CohK={pl['CohK']:.3f} "
        f"CohBm={pl['CohBm']:.3f}"
    )

    if n % 2:
        return
    ax = axis_coh(p, n, m)
    b = ax["best"]
    Lnull = ax["null"] / math.sqrt(math.comb(n, m) * p)
    Keff = math.sqrt(b["L"] / Lnull) if Lnull > 0 else float("nan")
    print(
        f"  axis worst c={b['c']}: L={b['L']:.3f} Lnull={Lnull:.3f} Keff={Keff:.3f}"
    )
    print(
        f"  axis Coh1={b['Coh1']:.3f} CohT={b['CohT']:.3f} "
        f"Coh★(=L/L∅)={b['CohStar']:.3f} CohK={b['CohK']:.3f}"
    )
    Ls = np.array([r["L"] for r in ax["rows"]])
    for name in ("Coh1", "CohT", "CohK"):
        xs = np.array([r[name] for r in ax["rows"]])
        if xs.std() > 1e-12 and Ls.std() > 1e-12:
            corr = float(np.corrcoef(xs, Ls)[0, 1])
        else:
            corr = float("nan")
        print(f"  corr({name}, L)_cosets = {corr:.3f}")

    # Newton cycle DFA at worst coset representative v=c
    dfa = newton_cycle_dfa(p, n, b["c"])
    print(
        f"  Newton-DFA C_{dfa['mu']}: period={dfa['period']} "
        f"max|π_k|={dfa['max_abs_pi']:.3f} "
        f"|π|_seq={[round(x, 2) for x in dfa['abs_pi'][: min(12, len(dfa['abs_pi']))]]}"
    )


def main(argv: list[str]) -> None:
    cells = [
        (32, 8, 97),   # ★
        (24, 7, 73),   # Exc_max F<1
        (24, 8, 73),
        (24, 12, 73),
        (32, 8, 193),
        (24, 12, 193), # FALSE
        (32, 8, 353),  # FALSE
    ]
    if len(argv) == 4:
        cells = [(int(argv[1]), int(argv[2]), int(argv[3]))]
    for n, m, p in cells:
        if (p - 1) % n:
            print(f"skip ({n},{m},{p})")
            continue
        analyze_cell(p, n, m)


if __name__ == "__main__":
    main(sys.argv)
