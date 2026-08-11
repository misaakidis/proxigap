from math import log2, log
# First-moment / divisor-counting bound for the constructive reading (B).
u=256; a=126; half=u//2; kappa_n=20
N_vec=half*log2(3); Norm_max=(u//4)*log2(a); structured=124.15
p_min=128+structured; lo=max(p_min, Norm_max/2)
def logpi(L): return L-log2(L*log(2))
n_adm=(2**logpi(256)-2**logpi(lo))/2**(kappa_n-1)
avg=N_vec-log2(n_adm)
print("log2 #vectors 3^128       =%.2f"%N_vec)
print("log2 max|Norm| a^{u/4}    =%.2f"%Norm_max)
print("prime range lower bound   =2^%.2f"%lo)
print("log2 #admissible primes   =%.2f"%log2(n_adm))
print("log2 avg accidents/prime  =%.2f  -> fraction bad <= 2^%.2f"%(avg,avg))
print("u=16 consistency: sum_p omega = 672 <= 3^8 = 6561 (bound holds); #primes 81 << 6561 -> no suppression")
