"""The Fermi-gas audit: filling fraction and the entropy ledger for C(127,64).

Last round identified H(S) = sum_{a in S} a as a FREE FERMION Hamiltonian on the
comb: one-body terms, 0/1 occupancy, fixed particle number.  This computes the
two exact consequences.

(1) FILLING.  The prize's extremal family uses 129 of the 256 coset labels, so
    nu = 129/256 = 1/2 + 1/256 exactly, and nu = 1 - delta* since delta* =
    520192/2^20 = 1/2 - 1/256.  Half filling is maximum entropy, and the label
    gas is within 0.8% of it -- which is why the 4.83-bit margin is thin.

(2) ENTROPY LEDGER.  Uniform mixture over the extremal family: one mode at
    occupancy 1, its partner at 0, the 254 free modes at 64/127.  Mean-field
    entropy, minus one half for the pairing correlation, minus Stirling for
    fixing the particle number, reproduces log2 C(127,64) exactly.

NOTE: there is no Fermi sea.  Fermi level / surface / sea all presuppose an ORDER
on single-particle energies, and F_p has none.  The statistical half of the
analogy transfers; the spectral half does not.
"""
from math import lgamma, log2
L2 = 0.6931471805599453
def lg2C(n, k): return (lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1)) / L2
def H(x): return -x*log2(x) - (1-x)*log2(1-x)

nu = 129/256
print("(1) FILLING")
print(f"    nu = 129/256           = {nu:.8f}")
print(f"    1/2 + 1/256            = {0.5 + 1/256:.8f}   exactly equal: {nu == 0.5 + 1/256}")
print(f"    delta* = 520192/2^20   = {520192/2**20:.8f} = 1/2 - 1/256")
print(f"    so nu = 1 - delta*, and 1/256 = 1/log2|F|")
print(f"    C(256,129)/C(256,128)  = {2**(lg2C(256,129)-lg2C(256,128)):.4f}  "
      f"(within 0.8% of maximum entropy)")
print()
print("(2) ENTROPY LEDGER for the extremal family")
mf = 254 * H(64/127)
print(f"    mean-field, 254 free modes at occupancy 64/127 : {mf:>7.2f} bits")
print(f"    after pairing (both-or-neither halves freedom)  : {127:>7.2f} bits")
print(f"    after fixing 64 full pairs: log2 C(127,64)      : {lg2C(127,64):>7.2f} bits")
print(f"    number-fixing cost {127 - lg2C(127,64):.2f}  vs Stirling "
      f"0.5*log2(pi*127/2) = {0.5*log2(3.141592653589793*127/2):.2f}")
print()
print("(3) THE MARGIN, in structural-recovery terms")
ann = lg2C(256,129) - 256          # annealed: C(256,129)/p with p ~ 2^256
print(f"    annealed count         = 2^{ann:.2f}")
print(f"    pairing recovers       = {lg2C(127,64) - ann:.2f} bits above annealed")
print(f"    prize tolerates        = {128 - ann:.2f} bits")
print(f"    MARGIN                 = {128 - lg2C(127,64):.2f} bits")
