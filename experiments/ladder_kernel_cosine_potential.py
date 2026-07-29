"""Why the ladder-kernel theta vector sharpens to a double spike, and how fast.

Follows on from `ladder_kernel_theta.py` (exact-arithmetic dim ker(a) = 2,
S-eigenvalues = +-sqrt(n)). This script works in floating point, at scale
(n up to 4096, well past exact-arithmetic's practical reach), to answer two
questions about the +sqrt(n) eigenvector "theta_plus":

  1. What shape does it converge to as v -> infinity (n = 2^v)?
  2. Why that shape -- derived from the exact recursion the kernel condition
     `a v = 0` imposes, not fitted after the fact.

Result (see notes/lit_sweep35_padic_oscillator_vacuum_and_domain_SL2_metaplectic.md
for the write-up): `a v = 0` is a discrete double-well ("quantum pendulum")
recursion whose continuum limit is v(theta) ~ exp(-kappa*(1 -+ cos theta)),
kappa = n/(2*pi), symmetric wells at theta = 0 and theta = pi (exactly the
antipodal pair {x, -x} of `Domain/Fold.lean`). The symmetric combination of
the two well-localized branches matches the exact computed eigenvector to
6 decimal digits at every scale tested. This is an own derivation + own
numerical experiment (not sourced from any p-adic QM paper); it is checked,
not sourced.
"""
import numpy as np


def build_ladder(n):
    """The repo's ladder operator a = (X - X^-1) + i(Z - Z^-1) on C[mu_n],
    reproduced in floating point from `ladder_kernel_theta.py`'s exact
    construction. Row j: +1 at j+1, -1 at j-1, diagonal i*(zeta^j - zeta^-j)."""
    zeta = np.exp(2j * np.pi / n)
    j = np.arange(n)
    A = np.zeros((n, n), dtype=complex)
    A[j, (j + 1) % n] += 1.0
    A[j, (j - 1) % n] += -1.0
    A[j, j] += 1j * (zeta**j - zeta ** (-j))
    return A


def null_space(A, tol_factor=1e6):
    U, S, Vh = np.linalg.svd(A)
    eps = np.finfo(float).eps
    tol = tol_factor * eps * max(A.shape) * S.max()
    mask = S < tol
    return Vh[mask].conj().T, S


def build_S(n):
    j = np.arange(n).reshape(-1, 1)
    k = np.arange(n).reshape(1, -1)
    zeta = np.exp(2j * np.pi / n)
    return zeta ** (j * k)


def theta_plus(n):
    """The +sqrt(n) S-eigenvector inside ker(a), unit-normalized, phase fixed
    via coordinate j=1 (matches `ladder_kernel_theta.py`'s own eigenvectors up
    to this phase convention)."""
    A = build_ladder(n)
    ker, _ = null_space(A)
    S = build_S(n)
    Sker = S @ ker
    M, *_ = np.linalg.lstsq(ker, Sker, rcond=None)
    w, V = np.linalg.eig(M)
    idx = np.argmin(np.abs(w - np.sqrt(n)))
    vec = ker @ V[:, idx]
    vec = vec / np.linalg.norm(vec)
    ref = vec[1]
    if abs(ref) > 1e-9:
        vec = vec * np.conj(ref) / abs(ref)
    return vec


def cosine_potential_envelope(n):
    """The two symmetric-well branches predicted by the continuum limit of
    `a v = 0`, and their sum -- the prediction to check against theta_plus."""
    kappa = n / (2 * np.pi)
    j = np.arange(n)
    theta = 2 * np.pi * j / n
    env0 = np.exp(-kappa * (1 - np.cos(theta)))   # well at theta = 0
    envpi = np.exp(-kappa * (1 + np.cos(theta)))  # well at theta = pi (antipode)
    env0 = env0 / np.linalg.norm(env0)
    envpi = envpi / np.linalg.norm(envpi)
    envsum = env0 + envpi
    envsum = envsum / np.linalg.norm(envsum)
    return envsum


def overlap(a, b):
    return abs(np.vdot(a, b)) / (np.linalg.norm(a) * np.linalg.norm(b))


if __name__ == "__main__":
    print(f"{'v':>3} {'n':>6} {'kappa=n/2pi':>12}  overlap(theta_plus, cosine-well prediction)")
    for v in range(4, 13):
        n = 2**v
        actual = np.abs(theta_plus(n))
        predicted = cosine_potential_envelope(n)
        ov = overlap(actual / np.linalg.norm(actual), predicted)
        print(f"{v:3d} {n:6d} {n/(2*np.pi):12.2f}  {ov:.6f}")
