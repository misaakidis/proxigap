from math import lgamma, log
def lb(n,k): return (lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1))/log(2)
N, A = 2**20, 126.857
for rho, astar in ((2,8193),(4,8193),(8,8193),(16,4097)):
    D = N - N//rho
    # dimension count (m -> inf): forms exist with d/m <= 2^A iff C(N,e) * P(Beta(a,e) < 2^-A) < 1; P <= C(D-1,a) 2^{-aA}
    a = 1
    while lb(N, D-a) + lb(D-1, a) >= a*A: a += 1
    a0 = 1
    while lb(N, D-a0) >= a0*A: a0 += 1            # without the C(D-1,a) normal-direction factor
    print(f"rate 1/{rho}: D={D} a_dc={a} (a_dc/a*={a/astar:.4f}); union term only: {a0}; "
          f"log2 C(N,e) at a*: {lb(N,D-astar):.0f}, log2 C(D-1,a*): {lb(D-1,astar):.0f}")
