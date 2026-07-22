# Writing bits in 1-D and doing FFT by reading/writing across dimensions on a DVD

*2026-07-22, orchestrator. Concrete method. The FFT lifts 1-D -> k-D; the cross-dimensional
step is the TRANSPOSE (a read/write pattern). This is the classic out-of-core FFT. Tags per
admissibility.*

## The setup
- Bits/values live in DIMENSION 1: the DVD track is a spiral = a 1-D sequence of N values,
  written contiguously (RS-protected bytes => exact, not analog — good for NTT).
- The FFT wants a HIGHER-dimensional view. Cooley-Tukey: factor N = N1 * N2 (or N =
  N1*N2*...*Nk). REINTERPRET the 1-D sequence as an N1 x N2 array (free — just addressing).

## The algorithm (Bailey's four-step / six-step FFT, 1989 — built FOR out-of-core/disk data)
For N = N1 * N2:
1. Read the 1-D data as an N1 x N2 matrix.
2. FFT along one axis: N1 FFTs of length N2 (contiguous reads).
3. Multiply by twiddle factors exp(-2 pi i j k / N).
4. TRANSPOSE the matrix (N1 x N2 -> N2 x N1). <-- THE CROSS-DIMENSIONAL STEP.
5. FFT along the other axis: N2 FFTs of length N1.
(Recurse: N = 2^k fully factored -> a k-D hypercube; k-1 transposes; the transposes are the
BIT-REVERSAL / hypercube re-addressing — ties to roots_of_two_family.md.)

## What "reading and writing across dimensions" IS
The TRANSPOSE. Reading dimension 1 (the track) is contiguous; the transpose writes it back
in the OTHER dimension's order = STRIDED/scattered read + contiguous write (the "corner
turn"). Doing the FFT on a DVD = alternating contiguous-axis FFTs (cheap I/O) with
transposes (expensive I/O). The bit-reversal permutation is the same kind of reshuffle.

## On a DVD specifically [honest]
- The DVD is MEMORY, not the compute engine: the butterflies + twiddle multiplies happen in
  the CPU; the DVD stores the (huge) array and you SHUFFLE it. The disc does not "do" the
  FFT; it holds the dimensions you transpose between.
- I/O-BOUND: optical seek is slow, so the TRANSPOSES dominate (as in all out-of-core FFTs).
  The FFT cost on a DVD is the cross-dimensional read/write, not the arithmetic.
- EXACTNESS preserved: DVD stores RS-protected exact bytes, so an exact NTT over F_p is fine
  (unlike analog optics). This is the read/write, DIGITAL path — it can do the exact NTT the
  machine needs, just slowly.
- REWRITE: transposes rewrite data => need DVD-RW (rewritable) or ping-pong two discs (read
  disc A, write transposed to disc B, swap). DVD-R (write-once) can't transpose in place.

## The dimension answer, in one line
Write the N values along the 1-D track; to FFT, view them as a k-D array (Cooley-Tukey,
N=prod Ni) and alternate contiguous-axis FFTs with TRANSPOSES; the transpose is the
cross-dimensional read/write (contiguous read, strided write = the corner turn / bit-
reversal). The DVD is the external memory of a classic out-of-core FFT (Bailey four-step);
the CPU computes, the disc holds and reshuffles the dimensions, and RS-protected bytes keep
it EXACT so it serves the machine's NTT (slowly, I/O-bound on the transposes).

## Connection to the machine
This is how the NTT organ would run if its data lived on the DVD archive
(dvd_player_and_zkevm.md): compute in the CPU, store/transpose on the RS-coded disc, keep
exactness via the disc's RS layer. Slow but exact. The DVD contributes MEMORY + the physical
RS layer; the arithmetic (the actual crystal operation) stays in silicon.
