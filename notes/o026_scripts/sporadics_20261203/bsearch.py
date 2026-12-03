# Solve B: s2 s3 (u3-u2) + s3 s1 (u1-u3) + s1 s2 (u2-u1) = w V for mixed fibres in mu_L (labels zeta_{2L}^{2c}),
# records k_i = zeta u_i, x_k x_k' = -w u_i u_j.  u1 = 1 by even rotation.  Reports genuine solutions (9 distinct labels)
# and degenerate (B independent of s3) cases.
import numpy as np, sys, itertools
L=int(sys.argv[1]); n=2*L
zeta=np.exp(2j*np.pi/n); w=zeta**2
lab=lambda c: zeta**(2*c)       # even labels, c mod L
cs=np.arange(L); A=lab(cs)
sols=[]; degen=0; near=0
for b2 in range(1,L):
    for b3 in range(1,L):
        if b3==b2: continue
        u1,u2,u3=1,lab(b2),lab(b3); V=(u1-u2)*(u2-u3)*(u3-u1)
        a1=A[:,None]; a2=A[None,:]
        s1=a1-w*u2*u3/a1; s2=a2-w*u1*u3/a2
        num=w*V-s1*s2*(u2-u1); den=s2*(u3-u2)+s1*(u1-u3)
        dz=np.abs(den)<1e-9
        if dz.any():
            bad=dz&(np.abs(num)<1e-9)
            degen+=int(bad.sum())
            if bad.any(): sols.append(("degenerate",b2,b3,np.argwhere(bad)[:3].tolist()))
        s3=np.where(dz,0,num/np.where(dz,1,den))
        # roots of a^2 - s3 a - w u1 u2
        disc=np.sqrt(s3*s3+4*w*u1*u2)
        for rt in ((s3+disc)/2,(s3-disc)/2):
            ang=np.angle(rt)*n/(2*np.pi)
            ok=(~dz)&(np.abs(np.abs(rt)-1)<1e-7)&(np.abs(ang-np.round(ang))<1e-6)&(np.round(ang).astype(int)%2==0)
            for i,j in np.argwhere(ok):
                c3=int(np.round(ang[i,j]))//2%L
                # the nine labels in exponent units mod n
                xs=[0+2*0]  # placeholder
                e=lambda v: int(np.round(np.angle(v)*n/(2*np.pi)))%n
                x1,x2,x3=2*i,2*j,2*c3
                x1p=e(-w*u2*u3/lab(i)); x2p=e(-w*u1*u3/lab(j)); x3p=e(-w*u1*u2/lab(c3))
                k1,k2,k3=1,(2*b2+1)%n,(2*b3+1)%n
                labels=[x1,x1p,x2,x2p,x3,x3p,k1,k2,k3]
                near+=1
                if len(set(labels))==9: sols.append(("GENUINE",labels))
print(f"L={L}: degenerate (B free of s3) {degen}, root-of-unity hits {near}, genuine (9 distinct labels): {sum(1 for s in sols if s[0]=='GENUINE')}")
print(sols[:5])
