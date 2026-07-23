#!/usr/bin/env python3
"""Compute-certify hybrid, step 1: certify an analog matmul's QUANTIZED claim.

Backs notes/compute_certify_step1.md. The split the corpus demands (analog != exact;
certify != compute):

  ANALOG HALF (simulated): C_tilde = A @ B + noise   -- fast, approximate, uncertified.
  DISCRETE CLAIM: with s-bit fixed-point quantization q(x) = round(2^s x),
     Ahat = q(A), Bhat = q(B)  (integer matrices),  claimed  Chat = Ahat @ Bhat  (exact).
  CERTIFICATE (Freivalds over F_p, p = 2^31 - 1 Mersenne):
     pick r uniform in F_p^n, accept iff  Chat r = Ahat (Bhat r)  (mod p).

LEMMA (elementary; proof in the note): if all entries of the integer difference
D = Chat - Ahat Bhat satisfy |D_ij| < p, then integer equality and mod-p equality
coincide entrywise, and a single random r over F_p catches D != 0 with probability
>= 1 - 1/p.  Entry bound here: |D_ij| <= 2 n 2^{2s} < p for n, s below.

TOLERANCE CLAUSE (measured, not proved): |C_tilde - Chat/2^{2s}|_max <= eps is a
MEASUREMENT comparing the analog output to the certified discrete product; the
certificate never touches the analog process. Stated to keep the fence visible.
"""

import time

import numpy as np

P = (1 << 31) - 1          # Mersenne prime 2^31 - 1
S = 8                      # fixed-point bits
N = 384                    # matrix size (bounds: 2*N*2^(2S) ~ 5e7 << P)
RNG = np.random.default_rng(680)


def quantize(x):
    return np.rint(x * (1 << S)).astype(np.int64)


def freivalds_accept(Ahat, Bhat, Chat, r):
    """One Freivalds pass over F_p; every dot product fits in int64.

    Bhat@r and Ahat@Br: entries <= 2^S, r/Br < p => |sum| <= N 2^S p ~ 2^49.
    (Chat mod p)@r would overflow (~p^2 N), so r is split into 16-bit limbs:
    Cm@r0 and Cm@r1 stay <= N p 2^16 ~ 2^56.
    """
    Br = (Bhat @ r) % P
    ABr = (Ahat @ Br) % P
    Cm = Chat % P
    r0, r1 = r & 0xFFFF, r >> 16
    Cr = ((Cm @ r0) % P + ((Cm @ r1) % P) * (1 << 16)) % P
    return bool(np.all((Cr - ABr) % P == 0))


def main():
    # bounds discipline: every dot product stays below 2^63
    assert N * (1 << S) * P < (1 << 62), "Ahat @ (Bhat r mod p) fits int64"
    assert 2 * N * (1 << (2 * S)) < P, "integer difference entries < p"

    A = RNG.uniform(-1, 1, (N, N))
    B = RNG.uniform(-1, 1, (N, N))
    C_analog = A @ B + RNG.normal(0, 1e-3, (N, N))     # the analog half (simulated)

    Ahat, Bhat = quantize(A), quantize(B)
    t0 = time.perf_counter()
    Chat = Ahat @ Bhat                                  # honest prover's exact claim
    t_prove = time.perf_counter() - t0

    r = RNG.integers(0, P, N, dtype=np.int64)
    t0 = time.perf_counter()
    ok = freivalds_accept(Ahat, Bhat, Chat, r)
    t_verify = time.perf_counter() - t0
    assert ok, "honest claim must be accepted"

    # soundness, measured: plant a single-entry error, fresh r each trial
    trials, caught = 300, 0
    for _ in range(trials):
        Cbad = Chat.copy()
        i, j = RNG.integers(0, N, 2)
        Cbad[i, j] += int(RNG.integers(1, 1000))
        rr = RNG.integers(0, P, N, dtype=np.int64)
        caught += not freivalds_accept(Ahat, Bhat, Cbad, rr)
    assert caught == trials, "every planted error must be caught (1/p misses expected 0)"

    # tolerance clause: analog output vs certified discrete product (a MEASUREMENT)
    eps = float(np.max(np.abs(C_analog - Chat / float(1 << (2 * S)))))

    t0 = time.perf_counter()
    _ = Ahat @ Bhat                                     # verifier-recomputes baseline
    t_recompute = time.perf_counter() - t0

    print(f"[C] n={N}, s={S} bits, p=2^31-1; honest claim ACCEPTED (1 Freivalds pass)")
    print(f"[C] planted single-entry errors caught: {caught}/{trials} "
          f"(per-pass soundness error <= 1/p ~ {1/P:.1e})")
    print(f"[C] tolerance clause (measured, uncertified): |analog - certified|_max = "
          f"{eps:.3e}")
    print(f"[C] times: prove(exact matmul) {t_prove*1e3:.1f} ms; verify {t_verify*1e3:.1f} ms; "
          f"recompute-baseline {t_recompute*1e3:.1f} ms; verify/recompute = "
          f"{t_verify/t_recompute:.3f}")
    print("[C] certified: the DISCRETE equation Chat = Ahat Bhat over Z. "
          "NOT certified: anything about the analog process (fence intact).")


if __name__ == "__main__":
    main()
