"""
Try the w-dim Halasz bound on the +-1-cube residual P_d.

Signed model: eps_a in {+-1} iid over a in mu_s, columns v_a=(a,...,a^w) in F_p^w.
Characteristic function of  Sigma_a eps_a v_a  is  C(xi) = prod_a cos(2pi xi.v_a/p).
  rho_+- = max_z Pr[Sigma eps_a v_a = z]  <=  (1/p^w) Sum_xi prod_a |cos(2pi xi.v_a/p)| = S/p^w.
Annealed rho = 1/p^w.  => Halasz DISSOLVES the wall iff S = O(poly(s)).

Also computed exactly (via IFFT of C(xi)):
  q(z) = Pr[Sigma eps_a v_a = z],  rho_+- = max q,  q(0) = (+-1 codeword count)/2^s.
Resonant/generic split of S: does the wall live only on poly-many resonant xi,
with generic xi contributing exp(-c s)?
"""
import numpy as np, math

def primitive_root(p):
    fac={}; n=p-1; d=2
    while d*d<=n:
        while n%d==0: fac[d]=1; n//=d
        d+=1
    if n>1: fac[n]=1
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g

def subgroup(p,s):
    g=primitive_root(p); h=pow(g,(p-1)//s,p)
    G=[pow(h,i,p) for i in range(s)]
    assert len(set(G))==s
    return G

def halasz_w2(p, s, resonance=False):
    """w=2: build p x p arrays absprod=prod|cos|, cosprod=prod cos over a in mu_s."""
    G=subgroup(p,s)
    xi1=np.arange(p).reshape(p,1); xi2=np.arange(p).reshape(1,p)
    absprod=np.ones((p,p)); cosprod=np.ones((p,p))
    two_pi_over_p=2*math.pi/p
    for a in G:
        a2=(a*a)%p
        val=(xi1*a + xi2*a2) % p            # p x p, xi.v_a mod p
        cs=np.cos(two_pi_over_p*val)
        absprod*=np.abs(cs); cosprod*=cs
    S=absprod.sum()                          # Halasz L1 sum
    q=np.fft.ifft2(cosprod).real             # q(z)=Pr[sum=z]
    rho=q.max()
    ann=1.0/p**2
    out=dict(S=S, S_over_ann=S, rho=rho, rho_over_ann=rho*p**2,
             q0=q[0,0], pm1_count=(2.0**s)*q[0,0], pm1_ann=(2.0**s)/p**2)
    if resonance:
        A=absprod.copy(); A[0,0]=0.0
        sqrtstuff=math.sqrt(0.5**0)  # placeholder
        # generic scale ~ exp(-c s); use per-xi typical value threshold sweep
        levels=[0.5, 0.1, 1e-2, 1e-3, 1e-4]
        res=[]
        for L in levels:
            mask=A>=L
            res.append((L, int(mask.sum()), float(A[mask].sum())))
        out['res']=res
        out['gen_sum']=float(A[A<1e-4].sum())  # generic tail
        out['max_offDC']=float(A.max())
    return out

def report_sequence():
    seq=[(37,6),(163,18),(577,24),(1153,36)]   # boundary-ish, s growing, 3|s
    print("w=2 Halasz L1 sum S (dissolves iff S stays poly as s grows):")
    print(f"{'p':>5} {'s':>3} {'s/sqrtp':>7} {'S':>10} {'rho*p^2':>8} {'pm1_cnt':>12} {'pm1_ann':>12} {'cnt/ann':>8}")
    for p,s in seq:
        o=halasz_w2(p,s)
        print(f"{p:>5} {s:>3} {s/math.sqrt(p):>7.2f} {o['S']:>10.2f} {o['rho_over_ann']:>8.2f} "
              f"{o['pm1_count']:>12.1f} {o['pm1_ann']:>12.1f} {o['pm1_count']/o['pm1_ann']:>8.2f}")

def report_resonance(p,s):
    print(f"\nResonance split, p={p} s={s} (w=2):")
    o=halasz_w2(p,s,resonance=True)
    print(f"  S = {o['S']:.3f}  (annealed rho*p^2 target O(poly));  rho*p^2 = {o['rho_over_ann']:.3f}")
    print(f"  max |prod|cos|| over xi!=0 = {o['max_offDC']:.4f}")
    print(f"  {'level>=':>8} {'#xi':>7} {'sum':>10}")
    for L,n,ssum in o['res']:
        print(f"  {L:>8} {n:>7} {ssum:>10.4f}")
    print(f"  generic tail (|prod|<1e-4) sum = {o['gen_sum']:.3e}  over {p*p} freqs")

if __name__=="__main__":
    report_sequence()
    report_resonance(163,18)
    report_resonance(577,24)
