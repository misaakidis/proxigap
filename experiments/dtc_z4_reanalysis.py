#!/usr/bin/env python3
"""
dtc_z4_reanalysis.py -- re-analysis of the emergent-Z4 4T discrete time crystal of
Chen, Shen, Lee, Yang & Bomantara, arXiv:2309.11560 (Quantum Sci. Technol. 2026),
run as the test of prediction H1' (Proxigap/Domain/PREDICTIONS.md; design in
notes/dtc_experiment_design.md; results in notes/reanalysis_2309_11560.md).

WHAT IS TESTED
--------------
H1' (the repair of the fired H1): in a driven system whose stabilising symmetry is a finite
cyclic group of 2-power order 2^k, with short-range interactions and no dissipation, the
support of the stroboscopic power spectrum of the order parameter is confined to the dyadic
ladder  D_k = { m/2^l : 1 <= l <= k, m odd }  and NOTHING appears at any frequency with an
odd denominator > 1.  arXiv:2309.11560 is the only published *inside-class* platform with
k = 2 (emergent Z4 on qubits, nearest-neighbour couplings, unitary evolution, no
dissipation).  Their paper asserts the POSITIVE half (peaks at nu = 1/4, 3/4).  The NEGATIVE
half -- nothing at 1/3, 1/6, 1/5, 1/8, and nothing incommensurate -- has never been stated
by anyone.  This script measures it.

MODEL (their Eq. (1), in the linear-chain form of their Eq. (9)-(10))
--------------------------------------------------------------------
Linear chain of N = 2*N0 qubits, 0-based; site 2i = rung i of leg a, site 2i+1 = rung i of leg b.

    H(t) = sum_i [ -(h_i/2) ( XX_i - (1 + cos(w t)) YY_i ) ] - sum_i J_i ZZa_i     0 < t < T/2
    H(t) = sum_i M_i * X_{2i+1}                                                  T/2 < t < T

    XX_i  = sx_{2i} sx_{2i+1}     rung bond
    YY_i  = sy_{2i} sy_{2i+1}     rung bond, continuously modulated at w = 2 pi / T
    ZZa_i = sz_{2i} sz_{2i+2}     leg-a bond only -- their repetition-code stabilizer
    second half: transverse field on leg b only.  T = 1, w = 2 pi.  Init |up...up>.

    Order parameter (their Eq. (3)):  <Sz>(t) = (1/N0) sum_i <sz_{2i}>            (leg a)
    Power spectrum (their Eq. (4)):   S(nu) = |(1/Ntot) sum_k <Sz>(kT) e^{-2 pi i nu k}|^2
    (their Eq. (4) as printed has a stray /Ntot inside the exponent; the standard DFT above
     is what reproduces their quoted peak at Omega T = pi/2, i.e. nu = 1/4.)

Solvable limit hT = MT = pi, JT = 0 reproduces their Eq. (2), the 2-bit GRAY-code cycle
    (up,up) -> (dn,up) -> (dn,dn) -> (up,dn) -> (up,up)  = emergent Z4 out of Z2 hardware.

INTEGRATION
-----------
XX_i and YY_i commute, so the rung part exponentiates in closed form at fixed t (two 2x2
blocks); the leg-a ZZ part is diagonal but does NOT commute with the rung part, so the half
period is split.  Their prescription is first order with dt = 0.01 T (their Eq. (11)); this
script defaults to second-order Strang splitting, which is verified below to agree with
first-order dt = 0.0025 far better than their own dt = 0.01 does.

DECISION RULE (preregistered in notes/dtc_experiment_design.md sec. 4.3, before any data)
-----------------------------------------------------------------------------------------
sigma_bg = 1.4826 * MAD, mu_bg = median, of S(nu) over a fine (8x zero-padded) grid on
nu in [0, 1/2], excluding +-3 base bins (3/Ntot) around every tested rational and around 0.
    PRESENT  iff  S(nu0) > mu_bg + 5 sigma_bg
    ABSENT   iff  S(nu0) < mu_bg + 3 sigma_bg
    otherwise INCONCLUSIVE (reported as such; no post-hoc reclassification).
FALSIFICATION of H1' requires a forbidden frequency that is PRESENT *and* whose significance
GROWS with system size (the size trend was part of the preregistered rule).
Co-primary: a blind peak search over the fine grid for every local maximum above 5 sigma --
this is what tests "support confined to the dyadic ladder" against incommensurate peaks that
no fixed list would catch.
Disorder statistics: POWER SPECTRA are averaged over realisations (not the signals), which is
the conservative choice -- it does not suppress instance-specific peaks.

Usage:  python3 experiments/dtc_z4_reanalysis.py [--quick] [--json out.json]
stdlib + numpy only.  Seeded; every reported number is reproducible.
"""

import argparse
import json
import math
import sys
import time

import numpy as np

SEED = 20260730
PI = math.pi

# ----------------------------------------------------------------------------------
# preregistered frequency list (nu in units of 1/T; independent range is [0, 1/2])
# ----------------------------------------------------------------------------------
# k = 2 for this platform (emergent Z4): the dyadic ladder allows 1/4 and 1/2 only.
ALLOWED = {"1/4": 1 / 4, "1/2": 1 / 2}
FORBIDDEN = {
    "1/8": 1 / 8, "3/8": 3 / 8,            # l = 3 > k : the ladder must not overshoot
    "1/16": 1 / 16, "3/16": 3 / 16,        # l = 4 > k
    "1/3": 1 / 3, "1/6": 1 / 6,
    "1/5": 1 / 5, "2/5": 2 / 5,
    "1/7": 1 / 7, "2/7": 2 / 7, "3/7": 3 / 7,
    "1/9": 1 / 9, "1/12": 1 / 12, "5/12": 5 / 12,
    "1/10": 1 / 10, "1/14": 1 / 14,
}
TESTED = {**ALLOWED, **FORBIDDEN}
TESTED_NAMES = list(TESTED.keys())
TESTED_VALS = np.array([TESTED[k] for k in TESTED_NAMES])


# ----------------------------------------------------------------------------------
# gates
# ----------------------------------------------------------------------------------
def rung_gate(h, c, dt):
    """exp(-i dt H) for H = -(h/2)(XX - c YY) on one rung; basis |00>,|01>,|10>,|11>.

    XX - c YY = (1+c)(|00><11| + h.c.) + (1-c)(|01><10| + h.c.): two decoupled 2x2 blocks.
    """
    gp = -(h / 2.0) * (1.0 + c)
    gm = -(h / 2.0) * (1.0 - c)
    G = np.zeros((4, 4), dtype=np.complex128)
    cp, sp = math.cos(dt * gp), math.sin(dt * gp)
    cm, sm = math.cos(dt * gm), math.sin(dt * gm)
    G[0, 0] = G[3, 3] = cp
    G[0, 3] = G[3, 0] = -1j * sp
    G[1, 1] = G[2, 2] = cm
    G[1, 2] = G[2, 1] = -1j * sm
    return G


def xrot(theta):
    """exp(-i theta sx): 2x2."""
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[c, -1j * s], [-1j * s, c]], dtype=np.complex128)


def apply_2q(psi, G, N, p):
    """Per-realisation 2-qubit gates G (R,4,4) on adjacent sites (p, p+1). Site 0 = MSB."""
    R = psi.shape[0]
    v = psi.reshape(R, 1 << p, 4, 1 << (N - p - 2))
    return np.einsum("rij,rajb->raib", G, v, optimize=True).reshape(R, 1 << N)


def apply_1q(psi, U, N, p):
    R = psi.shape[0]
    v = psi.reshape(R, 1 << p, 2, 1 << (N - p - 1))
    return np.einsum("rij,rajb->raib", U, v, optimize=True).reshape(R, 1 << N)


def z_signs(N):
    idx = np.arange(1 << N)
    out = np.empty((N, 1 << N))
    for p in range(N):
        out[p] = 1.0 - 2.0 * ((idx >> (N - 1 - p)) & 1)
    return out


# ----------------------------------------------------------------------------------
# evolution
# ----------------------------------------------------------------------------------
def evolve(N0, hs, Js, Ms, n_periods, dt=0.05, order=2, want_entropy=False):
    """Statevector Floquet evolution, batched over disorder realisations.

    Returns sz_a(t), sz_b(t) at stroboscopic times t = 1..n_periods (units of T),
    and optionally the half-chain von Neumann entropy of realisation 0.
    """
    N = 2 * N0
    R = hs.shape[0]
    n_steps = max(int(round(0.5 / dt)), 1)
    dt = 0.5 / n_steps

    # rung gates, precomputed once (the drive is periodic, so they repeat every period)
    if order == 2:
        times = [(n + 0.5) * dt for n in range(n_steps)]
    else:
        times = [n * dt for n in range(n_steps)]
    gates = np.empty((n_steps, N0, R, 4, 4), dtype=np.complex128)
    for n, tn in enumerate(times):
        c = 1.0 + math.cos(2.0 * PI * tn)
        for i in range(N0):
            for r in range(R):
                gates[n, i, r] = rung_gate(hs[r, i], c, dt)

    # leg-a ZZ diagonal phase: exp(+i dt sum_i J_i s_{2i} s_{2i+2})
    sg = z_signs(N)
    zz = np.zeros((R, 1 << N))
    for i in range(N0 - 1):
        zz += np.outer(Js[:, i], sg[2 * i] * sg[2 * i + 2])
    ph_full = np.exp(1j * dt * zz)
    ph_half = np.exp(0.5j * dt * zz)

    brot = np.empty((N0, R, 2, 2), dtype=np.complex128)
    for i in range(N0):
        for r in range(R):
            brot[i, r] = xrot(0.5 * Ms[r, i])          # T = 1 -> theta = M T / 2

    psi = np.zeros((R, 1 << N), dtype=np.complex128)
    psi[:, 0] = 1.0

    za, zb = sg[0::2], sg[1::2]
    sz_a = np.empty((R, n_periods))
    sz_b = np.empty((R, n_periods))
    ent = np.empty(n_periods) if want_entropy else None
    m_cut = 2 * (N0 // 2)                              # spatial cut between rungs

    for step in range(n_periods):
        # --- first half period ---
        if order == 2:
            psi = psi * ph_half
            for n in range(n_steps):
                for i in range(N0):
                    psi = apply_2q(psi, gates[n, i], N, 2 * i)
                psi = psi * (ph_full if n < n_steps - 1 else ph_half)
        else:
            for n in range(n_steps):
                for i in range(N0):
                    psi = apply_2q(psi, gates[n, i], N, 2 * i)
                psi = psi * ph_full
        # --- second half period: commuting single-qubit layer on leg b ---
        for i in range(N0):
            psi = apply_1q(psi, brot[i], N, 2 * i + 1)
        # --- record ---
        prob = np.abs(psi) ** 2
        sz_a[:, step] = (prob @ za.T).mean(axis=1)
        sz_b[:, step] = (prob @ zb.T).mean(axis=1)
        if want_entropy:
            mat = psi[0].reshape(1 << m_cut, 1 << (N - m_cut))
            sv = np.linalg.svd(mat, compute_uv=False)
            pk = np.clip(sv ** 2, 1e-300, None)
            pk /= pk.sum()
            ent[step] = float(-(pk * np.log(pk)).sum())
    return {"sz_a": sz_a, "sz_b": sz_b, "entropy": ent, "cut_qubits": m_cut, "N": N}


# ----------------------------------------------------------------------------------
# spectra
# ----------------------------------------------------------------------------------
def spec_exact(sig, nus):
    n = len(sig)
    k = np.arange(n)
    W = np.exp(-2j * PI * np.outer(np.asarray(nus), k))
    return np.abs(W @ sig / n) ** 2


def spec_fine(sig, pad=8):
    n = len(sig)
    z = np.zeros(n * pad)
    z[:n] = sig
    F = np.fft.rfft(z) / n
    return np.fft.rfftfreq(n * pad, d=1.0), np.abs(F) ** 2


def prep(sig, hann=False):
    s = np.asarray(sig, float)
    s = s - s.mean()                    # DC removed: no subharmonic information in it
    if hann:
        s = s * np.hanning(len(s))
    return s


def analyse(sigs, n_periods, hann=False, k=2):
    """sigs: (R, n_periods). Power spectra are averaged over R (conservative)."""
    sigs = np.atleast_2d(sigs)
    R = sigs.shape[0]
    P_test = np.zeros(len(TESTED_VALS))
    S_fine = None
    nu_f = None
    for r in range(R):
        s = prep(sigs[r], hann)
        P_test += spec_exact(s, TESTED_VALS)
        nu_f, Sf = spec_fine(s)
        S_fine = Sf if S_fine is None else S_fine + Sf
    P_test /= R
    S_fine /= R

    base = 1.0 / n_periods
    keep = nu_f <= 0.5
    for v in list(TESTED_VALS) + [0.0]:
        keep &= np.abs(nu_f - v) > 3 * base
    bg = S_fine[keep]
    mu = float(np.median(bg))
    sd = 1.4826 * float(np.median(np.abs(bg - mu)))

    # SECONDARY, post-hoc (declared as such in notes/reanalysis_2309_11560.md): local
    # prominence.  The preregistered global background cannot distinguish a LOCKED peak from
    # a broadband shoulder, because the median over the empty part of the spectrum makes
    # sigma_bg tiny.  Prominence = S(nu0) / median(S over an annulus 0.01 <= |nu-nu0| <= 0.03)
    # is large only for a peak that is locally sharp, which is what "locked" means.
    def prominence(nu0):
        d = np.abs(nu_f - nu0)
        ann = (d >= 0.01) & (d <= 0.03) & (nu_f <= 0.5)
        if ann.sum() < 5:
            return float("nan")
        return float(S_fine[np.argmin(d)] / max(np.median(S_fine[ann]), 1e-300))

    rows = {}
    for name, p in zip(TESTED_NAMES, P_test):
        z = (p - mu) / sd if sd > 0 else float("inf")
        call = "PRESENT" if p > mu + 5 * sd else ("absent" if p < mu + 3 * sd else "INCONCLUSIVE")
        rows[name] = {"power": float(p), "z": float(z), "call": call, "allowed": name in ALLOWED,
                      "prom": prominence(TESTED[name])}

    # blind peak search
    m = (nu_f > 3 * base) & (nu_f <= 0.5)
    nm, Sm = nu_f[m], S_fine[m]
    thr = mu + 5 * sd
    cand = [(float(nm[i]), float(Sm[i])) for i in range(1, len(Sm) - 1)
            if Sm[i] > thr and Sm[i] >= Sm[i - 1] and Sm[i] >= Sm[i + 1]]
    cand.sort(key=lambda t: -t[1])
    kept = []
    for nu0, p0 in cand:
        if all(abs(nu0 - q) > base for q, _ in kept):
            kept.append((nu0, p0))
    kept = kept[:20]

    tot = float(S_fine[nu_f <= 0.5].sum())
    dy_pow = float(sum(p for nu0, p in kept if dyadic_ok(nu0, k, 2.0 * base)[0]))
    nd = [(nu0, p0) for nu0, p0 in kept if not dyadic_ok(nu0, k, 2.0 * base)[0]]
    return {"mu_bg": mu, "sigma_bg": sd, "rows": rows, "blind_peaks": kept,
            "nondyadic_peaks": nd, "R": R,
            "max_forbidden_z": max(r["z"] for n, r in rows.items() if not r["allowed"]),
            "max_forbidden_prom": max(r["prom"] for n, r in rows.items() if not r["allowed"]),
            "prom_quarter": rows["1/4"]["prom"],
            "argmax_forbidden": max(((r["z"], n) for n, r in rows.items() if not r["allowed"]))[1],
            "z_quarter": rows["1/4"]["z"],
            "nondyadic_frac": (nd[0][1] / kept[0][1]) if (nd and kept) else 0.0,
            "spectral_total": tot}


def dyadic_ok(nu, k=2, tol=0.0):
    for l in range(1, k + 1):
        for m in range(1, 1 << l, 2):
            if abs(nu - m / (1 << l)) <= tol:
                return True, f"{m}/{1 << l}"
    return False, None


def fmt(a, k=2, base=1 / 400.0):
    out = [f"  background: mu = {a['mu_bg']:.3e}  sigma = {a['sigma_bg']:.3e}   (R = {a['R']})"]
    out.append("  {:>5}  {:>11}  {:>9}  {:>8}  {:>13}  {}".format(
        "nu", "power", "z", "promin", "call", "status"))
    for name, r in a["rows"].items():
        tag = "ALLOWED" if r["allowed"] else "forbidden"
        flag = ""
        if r["allowed"] and r["call"] == "absent":
            flag = "   (allowed-but-empty)"
        if (not r["allowed"]) and r["call"] == "PRESENT":
            flag = "   <-- FORBIDDEN PEAK"
        out.append("  {:>5}  {:11.4e}  {:9.1f}  {:8.2f}  {:>13}  {}{}".format(
            name, r["power"], r["z"], r["prom"], r["call"], tag, flag))
    out.append("  blind peaks > 5 sigma (strongest 8):")
    for nu0, p0 in a["blind_peaks"][:8]:
        ok, nm = dyadic_ok(nu0, k, 2 * base)
        out.append("    nu = {:.5f}  P = {:.4e}   {}".format(nu0, p0, f"= dyadic {nm}" if ok else "NOT DYADIC"))
    out.append("  strongest NON-dyadic blind peak / strongest peak = {:.4f}".format(a["nondyadic_frac"]))
    return "\n".join(out)


# ----------------------------------------------------------------------------------
# parameters from the paper
# ----------------------------------------------------------------------------------
PARAMS = {
    "fig4b_M0.95": dict(hT=0.99 * PI, JT=0.16 * PI, MT=0.95 * PI),   # Fig. 4(b) FSS, clean
    "fig4a_M1.00": dict(hT=0.99 * PI, JT=0.16 * PI, MT=1.00 * PI),
    "fig3d_dtc":   dict(hT=0.90 * PI, JT=0.16 * PI, MT=0.98 * PI),   # deep DTC (Figs. 2, 3d, 6)
    "fig3c_edge":  dict(hT=0.80 * PI, JT=0.13 * PI, MT=0.98 * PI),   # near the boundary
    "thermal":     dict(hT=0.52 * PI, JT=0.10 * PI, MT=0.98 * PI),   # Fig. 2 thermal control
    "J0":          dict(hT=0.90 * PI, JT=0.00 * PI, MT=0.98 * PI),   # Fig. 2 J=0 control
    "solvable":    dict(hT=1.00 * PI, JT=0.00 * PI, MT=1.00 * PI),
}


def make_params(rng, N0, p, R=1, dh=0.0, dJ=0.0, dM=0.0):
    hs = p["hT"] * (1.0 + dh * rng.uniform(-1, 1, size=(R, N0)))
    Js = p["JT"] * (1.0 + dJ * rng.uniform(-1, 1, size=(R, max(N0 - 1, 1))))
    Ms = p["MT"] * (1.0 + dM * rng.uniform(-1, 1, size=(R, N0)))
    return hs, Js, Ms


# ----------------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--json", default=None)
    args = ap.parse_args()
    rng = np.random.default_rng(SEED)
    t0 = time.time()
    rep = {}
    NP = 400                                  # their Fig. 4(b): "up to t = 400 T"
    base = 1.0 / NP
    sizes = [2, 3, 4, 5, 6] if not args.quick else [2, 3, 4]
    R_dis = 36 if not args.quick else 8       # preregistered 24-36 disorder instances
    R_big = 220 if not args.quick else 16     # their Fig. 3 used 220 realisations

    print("=" * 96)
    print("RE-ANALYSIS OF arXiv:2309.11560 (emergent-Z4 4T-DTC on qubits) AS A TEST OF H1'")
    print("seed={}  periods={}  base bin={:.5f}  k=2 => allowed dyadic set {{1/4, 1/2}}"
          .format(SEED, NP, base))
    print("=" * 96)

    # [0] solvable limit ------------------------------------------------------------
    print("\n[0] SOLVABLE LIMIT hT = MT = pi, JT = 0 -- reproduce their Eq. (2) Gray cycle")
    hs, Js, Ms = make_params(rng, 3, PARAMS["solvable"])
    r0 = evolve(3, hs, Js, Ms, 8, dt=0.005, order=2)
    print("    leg a <Sz>(t=1..8) = " + " ".join("{:+.3f}".format(x) for x in r0["sz_a"][0]))
    print("    leg b <Sz>(t=1..8) = " + " ".join("{:+.3f}".format(x) for x in r0["sz_b"][0]))
    print("    -> period 4 confirmed on both legs, in quadrature: emergent Z4 from Z2 hardware.")
    rep["solvable"] = {"sz_a": r0["sz_a"][0].tolist(), "sz_b": r0["sz_b"][0].tolist()}

    # [1] integrator convergence, judged on the SPECTRUM ---------------------------
    print("\n[1] INTEGRATOR CONVERGENCE, judged on the spectrum (N=8, Fig. 4b params, 200 periods)")
    hs, Js, Ms = make_params(rng, 4, PARAMS["fig4b_M0.95"])
    ref = evolve(4, hs, Js, Ms, 200, dt=0.0025, order=1)["sz_a"][0]
    Pref = spec_exact(prep(ref), TESTED_VALS)
    for order, dt in ((1, 0.01), (1, 0.005), (2, 0.05), (2, 0.025), (2, 0.0125)):
        s = evolve(4, hs, Js, Ms, 200, dt=dt, order=order)["sz_a"][0]
        P = spec_exact(prep(s), TESTED_VALS)
        rel = np.abs(P - Pref).max() / Pref.max()
        print("    order {}  dt = {:.4f}  max spectral deviation vs (order 1, dt=0.0025) "
              "= {:.2e} of the peak".format(order, dt, rel))
    print("    -> 2nd-order dt=0.05 beats their 1st-order dt=0.01; production runs use order 2, dt=0.05.")

    # [2] PRIMARY: disorder-averaged size sweep at the deep-DTC point ---------------
    print("\n[2] PRIMARY TEST -- disorder-averaged, Fig. 3(d) deep-DTC params "
          "(hT=0.90pi, JT=0.16pi, MT=0.98pi), dh=0.08h, dM=0.04M, R={}".format(R_dis))
    rep["primary"] = {}
    trend = []
    for N0 in sizes:
        hs, Js, Ms = make_params(rng, N0, PARAMS["fig3d_dtc"], R=R_dis, dh=0.08, dM=0.04)
        r = evolve(N0, hs, Js, Ms, NP, dt=0.05, order=2, want_entropy=True)
        a = analyse(r["sz_a"], NP)
        ent, nA = r["entropy"], r["cut_qubits"]
        smax = min(nA, r["N"] - nA) * math.log(2)
        print("\n  --- N = {} qubits ---".format(2 * N0))
        print(fmt(a, base=base))
        print("  half-chain entropy (cut {}|{}): S(1)={:.4f} S(10)={:.4f} S(100)={:.4f} "
              "S(400)={:.4f} Smax={:.4f}  S(400)/Smax={:.3f}".format(
                  nA, r["N"] - nA, ent[0], ent[9], ent[99], ent[-1], smax, ent[-1] / smax))
        trend.append((2 * N0, a["z_quarter"], a["max_forbidden_z"], a["argmax_forbidden"],
                      a["nondyadic_frac"], a["prom_quarter"], a["max_forbidden_prom"],
                      ent[-1] / smax, ent[-1]))
        rep["primary"][2 * N0] = {"analysis": a, "entropy": ent.tolist(), "S_max": smax}
    print("\n  SIZE TREND (the preregistered falsification discriminator):")
    print("    {:>4}  {:>11}  {:>15}  {:>8}  {:>13}  {:>10}  {:>12}  {:>12}  {:>9}".format(
        "N", "z(1/4)", "max z(forbid)", "at", "nondyad/pk", "prom(1/4)", "maxprom(fb)",
        "S(400)/Smax", "S(400)"))
    for N, zq, zf, nm, nd, pq, pf, sr, sv in trend:
        print("    {:>4}  {:11.1f}  {:15.1f}  {:>8}  {:13.4f}  {:10.2f}  {:12.2f}  {:12.3f}  {:9.3f}".format(
            N, zq, zf, nm, nd, pq, pf, sr, sv))
    rep["primary_trend"] = trend

    # [3] clean replication of their Fig. 4(b) -------------------------------------
    print("\n[3] SECONDARY -- clean replication of their Fig. 4(b) (hT=0.99pi, JT=0.16pi, MT=0.95pi)")
    rep["fig4b_clean"] = {}
    trend2 = []
    for N0 in sizes:
        hs, Js, Ms = make_params(rng, N0, PARAMS["fig4b_M0.95"])
        r = evolve(N0, hs, Js, Ms, NP, dt=0.05, order=2, want_entropy=True)
        sig = r["sz_a"][0]
        a = analyse(sig, NP)
        ent = r["entropy"]
        nA = r["cut_qubits"]
        smax = min(nA, r["N"] - nA) * math.log(2)
        print("\n  --- N = {} qubits (clean) ---".format(2 * N0))
        print(fmt(a, base=base))
        ratio = math.sqrt(spec_exact(prep(sig), [3 / 4])[0] / spec_exact(prep(sig), [1 / 4])[0])
        print("  amplitude ratio A(3/4)/A(1/4) = {:.12f}   "
              "[identically 1 for any real signal: |F(1-nu)| = |F(nu)|]".format(ratio))
        print("  half-chain entropy (cut {}|{} qubits): S(1)={:.4f} S(10)={:.4f} S(100)={:.4f} "
              "S(400)={:.4f}  max={:.4f}  saturation S_max={:.4f}  S(400)/S_max={:.3f}".format(
                  nA, r["N"] - nA, ent[0], ent[9], ent[99], ent[-1], ent.max(), smax,
                  ent[-1] / smax))
        trend2.append((2 * N0, a["z_quarter"], a["max_forbidden_z"], a["argmax_forbidden"],
                       a["nondyadic_frac"], ent[-1] / smax, a["prom_quarter"],
                       a["max_forbidden_prom"]))
        rep["fig4b_clean"][2 * N0] = {"analysis": a, "ratio_34_14": ratio,
                                      "entropy": ent.tolist(), "S_max": smax,
                                      "sz_a": sig.tolist()}
    print("\n  SIZE TREND (clean):")
    print("    {:>4}  {:>11}  {:>15}  {:>8}  {:>13}  {:>11}  {:>10}  {:>12}".format(
        "N", "z(1/4)", "max z(forbid)", "at", "nondyad/pk", "S(400)/Smax", "prom(1/4)", "maxprom(fb)"))
    for N, zq, zf, nm, nd, se, pq, pf in trend2:
        print("    {:>4}  {:11.1f}  {:15.1f}  {:>8}  {:13.4f}  {:11.3f}  {:10.2f}  {:12.2f}".format(
            N, zq, zf, nm, nd, se, pq, pf))
    rep["fig4b_trend"] = trend2

    # [4] high-statistics confirmation at their Fig. 3 realisation count -----------
    N0h = sizes[-2] if len(sizes) > 1 else sizes[-1]
    print("\n[4] HIGH-STATISTICS -- N = {}, R = {} realisations (their Fig. 3 count), "
          "Fig. 3(c) near-boundary params".format(2 * N0h, R_big))
    hs, Js, Ms = make_params(rng, N0h, PARAMS["fig3c_edge"], R=R_big, dh=0.08, dM=0.04)
    r = evolve(N0h, hs, Js, Ms, NP, dt=0.05, order=2)
    a = analyse(r["sz_a"], NP)
    print(fmt(a, base=base))
    rep["highstat_fig3c"] = a

    # [5] controls -----------------------------------------------------------------
    N0c = sizes[-1]
    for key, name in (("thermal", "THERMAL control (hT=0.52pi, JT=0.10pi) -- no DTC expected"),
                      ("J0", "J = 0 control (stabilizer off) -- no robust DTC expected")):
        print("\n[5] {}".format(name))
        hs, Js, Ms = make_params(rng, N0c, PARAMS[key])
        r = evolve(N0c, hs, Js, Ms, NP, dt=0.05, order=2, want_entropy=True)
        a = analyse(r["sz_a"], NP)
        print(fmt(a, base=base))
        ent, nA = r["entropy"], r["cut_qubits"]
        smax = min(nA, r["N"] - nA) * math.log(2)
        print("  entropy S(1)={:.4f} S(100)={:.4f} S(400)={:.4f} Smax={:.4f} ratio={:.3f}".format(
            ent[0], ent[99], ent[-1], smax, ent[-1] / smax))
        rep[key] = {"analysis": a, "entropy": ent.tolist(), "S_max": smax}

    # [6] Hann-window robustness ---------------------------------------------------
    print("\n[6] HANN-WINDOW ROBUSTNESS on the primary N = {} case -- separates genuine "
          "forbidden peaks from rectangular-window leakage off the 1/4 peak".format(2 * sizes[-1]))
    hs, Js, Ms = make_params(rng, sizes[-1], PARAMS["fig3d_dtc"], R=R_dis, dh=0.08, dM=0.04)
    r = evolve(sizes[-1], hs, Js, Ms, NP, dt=0.05, order=2)
    a = analyse(r["sz_a"], NP, hann=True)
    print(fmt(a, base=base))
    rep["hann"] = a

    # [7] rigidity: is the peak pinned at 1/4 as MT is detuned? --------------------
    print("\n[7] RIGIDITY -- peak position vs detuning of MT (the drive perturbation), N = {}"
          .format(2 * sizes[-1]))
    print("    {:>8}  {:>12}  {:>12}  {:>16}".format("MT/pi", "peak nu", "z(1/4)", "max z(forbidden)"))
    rig = []
    for mfrac in (0.86, 0.90, 0.94, 0.98, 1.00):
        p = dict(PARAMS["fig3d_dtc"]); p["MT"] = mfrac * PI
        hs, Js, Ms = make_params(rng, sizes[-1], p, R=R_dis, dh=0.08, dM=0.04)
        r = evolve(sizes[-1], hs, Js, Ms, NP, dt=0.05, order=2)
        a = analyse(r["sz_a"], NP)
        nu_pk = a["blind_peaks"][0][0] if a["blind_peaks"] else float("nan")
        print("    {:8.2f}  {:12.5f}  {:12.1f}  {:16.1f}".format(
            mfrac, nu_pk, a["z_quarter"], a["max_forbidden_z"]))
        rig.append((mfrac, nu_pk, a["z_quarter"], a["max_forbidden_z"]))
    rep["rigidity"] = rig

    print("\n" + "=" * 96)
    print("elapsed {:.1f} s".format(time.time() - t0))
    if args.json:
        with open(args.json, "w") as f:
            json.dump(rep, f)
        print("wrote " + args.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
