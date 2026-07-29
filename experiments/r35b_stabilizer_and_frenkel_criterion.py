from math import log2, lgamma, log
L2=log(2)
n,q,D,B = 2**20, 4096, 8192, 128
def lc(a,b): return (lgamma(a+1)-lgamma(b+1)-lgamma(a-b+1))/L2
print("=== STABILIZER ===")
print(f"B*D = {B*D} = n ? {B*D==n}   -> [X^B, Z^D] = zeta^(BD) = zeta^n = 1  ABELIAN, exactly")
print(f"ord(X^B) = n/B = {n//B} = D ;  ord(Z^D) = n/D = {n//D} = B ;  |S| = B*D = n = 2^{log2(n):.0f}")
print(f"phase-free Pauli group on one n-dim qudit: n^2 = 2^{2*log2(n):.0f}")
print("|S| = n = sqrt(n^2)  -> S is LAGRANGIAN (maximal isotropic) -> N(S) = S")
print("   => k = 0, code dimension n^0 = 1: a stabilizer STATE, [[1,0]]_n")
print("   => the number of LOGICAL OPERATORS is EXACTLY ZERO")
ceil_ = lc(B-1, 64)
print(f"\nTHE ARITHMETIC KILL:")
print(f"  quantity to bound (anchored ceiling) = 2^{ceil_:.3f}")
print(f"  entire phase-free Pauli group        = 2^{2*log2(n):.0f}")
print(f"  the group is {ceil_-2*log2(n):.2f} bits TOO SMALL to host the answer")
print(f"\n  our error group (signed indicators {{-1,0,1}}^mu_n): 3^{n} , log2 = {n*log2(3):.0f}")
print(f"  Pauli error group: log2 = {2*log2(n):.0f}   -> ratio of logs {n*log2(3)/(2*log2(n)):.0f}x")

print("\n=== FRENKEL: R13's A<1 vs measured sporadic_frac ===")
cells = [
 ("v5_q1_t2",  97, 2224,    0.892),
 ("v5_q1_t2", 193, 1118,    0.776),
 ("v5_q2_t4",  97, 7.825e4, 0.9993),
 ("v5_q2_t4", 193, 1.977e4, 0.9971),
 ("v5_q3_t4",  97, 806.7,   0.929),
 ("v5_q3_t4", 193, 102.4,   0.533),
 ("v5_q4_t8",  97, 8.738e4, 0.99986),
 ("v5_q4_t8", 193, 5575,    0.9974),
 ("v5_q5_t8",  97, 900.8,   0.9906),
 ("v5_q5_t8", 193, 28.89,   0.889),
 ("v5_q7_t8",  97, 0.0957,  0.0),
 ("v5_q7_t8", 193, 0.00078, 0.0),
 ("v5_q8_t16",  0, 7.7e-08, 0.0),
 ("v5_q15_t16", 0, 3.1e-26, 0.0),
 ("v6_q1_t2", 193, 1.975e4, 0.950),
 ("v6_q1_t2", 257, 1.483e4, 0.934),
 ("v6_q2_t4", 193, 8.318e6, 0.99997),
 ("v6_q2_t4", 257, 4.691e6, 0.99995),
 ("v7_q1_t2", 257, 2.491e5, 0.984),
 ("v7_q1_t2", 641, 9.986e4, 0.960),
]
ok=0; bad=[]
for name,p,A,fr in cells:
    pred = (A < 1)          # R13: A < 1  =>  no sporadic pairs
    obs  = (fr == 0.0)
    good = (pred == obs)
    ok += good
    if not good: bad.append((name,p,A,fr))
print(f"  cells checked: {len(cells)}   agreements: {ok}   disagreements: {len(bad)}  {bad}")
zeros=[A for _,_,A,fr in cells if fr==0.0]; nz=[A for _,_,A,fr in cells if fr>0]
print(f"  max A among sporadic_frac = 0 cells : {max(zeros):.4g}")
print(f"  min A among sporadic_frac > 0 cells : {min(nz):.4g}")
print(f"  -> the threshold A = 1 is bracketed by a factor {min(nz)/max(zeros):.1f} "
      f"= {log2(min(nz)/max(zeros)):.1f} bits, with NO cell inside")
print("\n  q = t-1 as the location?  FALSIFIED:")
print("    v5_q7_t8 : q=7=t-1, A=0.0957  -> frac 0.0   (collapse)")
print("    v6_q3_t4 : q=3=t-1, A=4.31e4  -> frac ~0.99 (NO collapse)")
print("    same q = t-1, opposite outcome; A<1 separates them, q=t-1 does not")
