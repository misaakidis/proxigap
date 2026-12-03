import numpy as np, itertools, sys
from collections import Counter
exec(open('cubicsym.py').read().split("for n in (16,32,64):")[0])
def mob3(zs,ws):
    # Mobius sending z_i -> w_i via cross-ratio; return 2x2 matrix
    z1,z2,z3=zs; w1,w2,w3=ws
    A=np.array([[z2-z3, -z1*(z2-z3)],[z2-z1, -z3*(z2-z1)]])   # z -> CR(z;z1,z2,z3)
    B=np.array([[w2-w3, -w1*(w2-w3)],[w2-w1, -w3*(w2-w1)]])
    return np.linalg.inv(B)@A
def ap(M,z): return (M[0,0]*z+M[0,1])/(M[1,0]*z+M[1,1])
for n in (16,32):
    Z=lambda e: np.exp(2j*np.pi*e/n); C=Counter(); bad=0
    for cfg in lines(n):
        anti=[sorted(T) for T in cfg if any(((x+n//2)%n) in T for x in T)]; free=[sorted(T) for T in cfg if sorted(T) not in anti][0]
        (a,c),(b,d)=[([x for x in T if (x+n//2)%n in T][0],[x for x in T if (x+n//2)%n not in T][0]) for T in anti]
        A,B=Z(2*a),Z(2*b); ys=[Z(e) for e in free]; zs=[y*y for y in ys]
        M=mob3([A,B,zs[0]],[Z(d),Z(c),ys[0]])
        ok=all(abs(ap(M,zs[i])-ys[i])<1e-9 for i in (1,2))
        bad+= not ok
        Mn=M/np.sqrt(np.linalg.det(M)+0j); tr=Mn[0,0]+Mn[1,1]
        t2=(tr*tr).real
        kind='parabolic' if abs(t2-4)<1e-9 else ('elliptic' if 0<=t2<4 else ('hyperbolic' if t2>4 else 'loxodromic'))
        if kind=='elliptic':
            ang=np.arccos(np.clip(tr.real/2,-1,1))*2; order=2*np.pi/ang if ang>1e-9 else 0
            kind+=f" rot {ang/np.pi:.4f}pi"
        C[kind]+=1
    print(f"n={n}: M(z2)=y2 and M(z3)=y3 fail for {bad} configurations; Mobius types {dict(C)}")
