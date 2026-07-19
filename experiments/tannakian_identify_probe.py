#!/usr/bin/env python3
"""Tannakian I3 probe: are non-paired C3_J spectra distinct / near-orthogonal?

If G_J ≃ G_J' geometrically then C3_J ≡ C3_J' as functions on Z/(p-1).
Non-paired classes should instead show:
  relative l2 gap ~ 1,  cosine ~ (p-1)^{-1/2}.

See notes/tannakian_assembly_identify.md §5.
"""
from __future__ import annotations

import itertools
import numpy as np


def gauss_table(p: int) -> np.ndarray:
    """g(ω^{-e}) for e = 0..p-2, ω primitive, ψ(x)=exp(2πi x/p)."""
    n = p - 1
    # brute: find primitive root
    def is_prim(g):
        for q in range(2, n + 1):
            if n % q == 0 and pow(g, n // q, p) == 1:
                return False
        return True

    prim = next(g for g in range(2, p) if is_prim(g))
    # χ_e(prim^k) = exp(-2πi e k / n); g(χ_e) = Σ_x χ_e(x) ψ(x)
    # x = 0: χ trivial only; for e≠0, χ(0)=0
    out = np.zeros(n, dtype=np.complex128)
    psi = np.exp(2j * np.pi * np.arange(p) / p)
    for e in range(n):
        s = 0j
        # x = prim^k for k=0..n-1 covers F_p^x
        pk = 1
        for k in range(n):
            # χ_e(pk) = exp(-2πi e k / n)
            s += np.exp(-2j * np.pi * e * k / n) * psi[pk]
            pk = (pk * prim) % p
        out[e] = s
    # e=0: g(trivial) = -1 for standard (sum over F_p^x of ψ = -1)
    out[0] = -1.0
    return out


def M_spectrum(p: int, d: int, j: int, gtab: np.ndarray) -> np.ndarray:
    n = p - 1
    e_rho = n // d
    out = np.zeros(n, dtype=np.complex128)
    for k in range(n):
        e1 = (j * e_rho + 2 * k) % n  # ρ^j χ_k^2
        e2 = (-k) % n                 # χ̄_k
        out[k] = gtab[e1] * gtab[e2]
    return out


def c3(Ms: list[np.ndarray]) -> np.ndarray:
    # FFT convolution of three spectra
    hats = [np.fft.fft(m) for m in Ms]
    prod = hats[0] * hats[1] * hats[2]
    return np.fft.ifft(prod)


def run(p: int, d: int, jmax: int = 4) -> None:
    assert (p - 1) % d == 0
    gtab = gauss_table(p)
    jset = list(range(min(d, jmax)))
    Ms = {j: M_spectrum(p, d, j, gtab) for j in jset}
    tuples = list(itertools.product(jset, repeat=3))
    n = p - 1
    target_cos = n ** -0.5

    gaps, cosines, paired_cos = [], [], []
    for J, Jp in itertools.product(tuples, repeat=2):
        if sum(J) % d != sum(Jp) % d:
            continue
        c = c3([Ms[j] for j in J])
        cp = c3([Ms[j] for j in Jp])
        nrm = np.linalg.norm(c)
        nrmp = np.linalg.norm(cp)
        if nrm < 1e-8 or nrmp < 1e-8:
            continue
        cos = abs(np.vdot(c, cp)) / (nrm * nrmp)
        gap = np.linalg.norm(c - cp) / nrm
        if sorted(J) == sorted(Jp):
            paired_cos.append(cos)
        else:
            gaps.append(gap)
            cosines.append(cos)

    print(f"p={p} d={d}  n={n}  target_cos={target_cos:.4f}")
    print(f"  paired:   mean cos={np.mean(paired_cos):.4f}  (expect ~1)")
    print(f"  nonpair:  mean gap={np.mean(gaps):.4f}  min gap={np.min(gaps):.4f}  (expect ~1)")
    print(f"  nonpair:  mean cos={np.mean(cosines):.4f}  max cos={np.max(cosines):.4f}  "
          f"median cos={np.median(cosines):.4f}")
    print(f"  nonpair:  mean cos / n^{-1/2} = {np.mean(cosines)/target_cos:.3f}")


if __name__ == "__main__":
    for p, d in ((61, 4), (61, 5), (73, 8), (101, 10)):
        if (p - 1) % d == 0:
            run(p, d)
