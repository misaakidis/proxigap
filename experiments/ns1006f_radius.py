import sys, collections
sys.path.insert(0,'experiments')
from ns1006c_orthocentre import multiple_points, altitude_labelling
def v2(k,n):  # valuation of 1-zeta^k in units v(1-zeta)=1 ; k mod n
    k%=n
    return float('inf') if k==0 else (k&-k)
for n in (16,32,64):
    chords,z,mp=multiple_points(n); h=n//2
    hist=collections.Counter()
    for key,s in mp.items():
        ch=[chords[i] for i in s]
        diam=[c for c in ch if (c[1]-c[0])%n==h]
        if not diam:
            hist[('altitude',0)]+=1; continue
        # mirror point: P = rho*u, u = axis vertex zeta^a0; rho = cos D / cos(S - S_axis)
        a0=diam[0][0]; (a,b)=[q for q in ch if q!=diam[0]][0]
        # 2cos D = xi^d+xi^-d ~ 1 - zeta^{d+n/2}... with d=a-b (units pi/n => zeta exponent (a-b)+n/2)
        vD=v2((a-b)+h,n)
        # 2cos(S-S_axis): angle (a+b)/2 - a0 in units 2pi/n => xi exponent (a+b-2a0); 1+xi^{2k} ~ 1 - zeta^{k+n/2}, k=a+b-2a0
        vS=v2((a+b-2*a0)+h,n)
        hist[('mirror',vD-vS)]+=1
    print(n,sorted(hist.items(),key=lambda t:(t[0][0],t[0][1])))
