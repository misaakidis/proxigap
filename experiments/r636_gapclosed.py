# R636 -- closing R635's gap: v(Phi(P)) is never 0, 1, 3 or 5.
#
#  L1  PARITY SPLIT.  On the habitat one full parity class of Z/h lies in S; its indicator has
#      v = h-2.  The other part has v = 2^t >= 4.  So v(f_e)+v(f_o) >= h, i.e. f_e f_o = 0.
#  L2  e2 IS A SQUARE.  The odd-exponent part of e2 is exactly f_e f_o, hence 0; so e2 (and
#      eta := e2+1) lie in F2[2Z/h] = the squares, i.e. eta_1 = eta_3 = eta_5 = 0.
#  L3  DIGITS.  With v(f) = 2^t (R635), f_0..f_3 = 0, f_4 = [t=2], f_5 = [t=2]*u_1 (u = f/w^{2^t});
#      and eta_2 = u_1 (from the unit equation mod w^4).  Then mod w^6:
#         d2 = p1 + eta2 p0
#         d3 = p1 (1 + eta2)
#         d4 = p2 + p3 + eta2 p2 + eta4 p0 + [t=2] p0
#         d5 = eta2 p3 + eta4 p1 + [t=2] u_1 p0
#  C   If d2 = d3 = 0 then d5 = 0 (two cases on u_1); and d3 = 1 is impossible. Also d0 = d1 = 0
#      since all three terms of Phi have v >= 2.  Hence v(Phi(P)) in {2,4} or >= 6.
from itertools import combinations
from collections import Counter

def mulR(a,b,h):
    o=[0]*h
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b):
                if v: o[(i+j)%h]^=1
    return o
def sigR(a,c,h):
    o=[0]*h
    for i,u in enumerate(a):
        if u: o[(c*i)%h]^=1
    return o
def toW(a,h):
    c=a[:]; out=[]
    for _ in range(h):
        out.append(sum(c)%2)
        b=[0]*h
        for i in range(h-2,-1,-1): b[i]=c[i+1]^b[i+1]
        c=b
    return out
def valw(a,h):
    for i,t in enumerate(toW(a,h)):
        if t: return i
    return h
def fromW(dig,h):
    r=[0]*h; cur=[0]*h; cur[0]=1; ww=[0]*h; ww[0]=1; ww[1%h]=1
    for k in range(len(dig)):
        if dig[k]: r=[x^y for x,y in zip(r,cur)]
        cur=mulR(cur,ww,h)
    return r
def habitat(h):
    out=[]; k=h.bit_length()-1
    for a in range(1,k):
        size=h>>a
        if size<4: continue
        for beta in range(1<<a):
            B=[beta+(i<<a) for i in range(size)]
            for hb in (0,1):
                H=[x for x in B if ((x>>a)&1)==hb]
                for P in combinations(H,2):
                    out.append((a,beta,P,tuple(sorted(set(range(h))-(set(B)-set(P))))))
    return out

for h in (16,32,64):
    n=0; L1=L2=L3=C=0; profile=Counter()
    for a,beta,P,S in habitat(h):
        S=list(S); n+=1
        p,pp=P; t=((pp-p)&-(pp-p)).bit_length()-1
        f=[0]*h; e2=[0]*h
        for s in S: f[s]^=1
        for u,v in combinations(S,2): e2[(u+v)%h]^=1
        fe=[0]*h; fo=[0]*h
        for s in S: (fe if s%2==0 else fo)[s]^=1
        # L1: one full parity class (v = h-2), the other has v = 2^t; product vanishes
        L1 += (min(valw(fe,h),valw(fo,h))==(1<<t) and max(valw(fe,h),valw(fo,h))==h-2
               and not any(mulR(fe,fo,h)))
        # L2: e2 (hence eta) is a square: no odd-exponent terms, no odd w-digits
        eta=[u^v for u,v in zip(e2,[1]+[0]*(h-1))]
        We=toW(eta,h)
        L2 += (all(e2[r]==0 for r in range(1,h,2)) and all(We[i]==0 for i in range(1,h,2)))
        # L3: the digit formulas
        Wf=toW(f,h)
        u1 = Wf[(1<<t)+1] if (1<<t)+1 < h else 0          # digit 1 of u = f/w^{2^t}
        ok3=True
        if not (valw(f,h)==(1<<t) and all(Wf[i]==0 for i in range(1<<t))
                and We[2]==u1 and We[3]==0 and We[5]==0
                and (Wf[4]==(1 if t==2 else 0)) and (Wf[5]==((1 if t==2 else 0)&u1))):
            ok3=False
        for mask in range(64):
            pd=[(mask>>i)&1 for i in range(6)]
            got=toW(mulR([0]*0 or fromW(pd,h),[1]+[0]*(h-1),h),h)  # P itself
            Q=fromW(pd,h)
            Phi=[x^y^z for x,y,z in zip(sigR(Q,3,h), mulR(e2,Q,h), mulR(f,mulR(Q,Q,h),h))]
            W=toW(Phi,h)
            p0,p1,p2,p3=pd[0],pd[1],pd[2],pd[3]
            eta2,eta4=We[2],We[4]; T=1 if t==2 else 0
            pred=[0,0,
                  (p1 ^ (eta2&p0)),
                  (p1 & (1^eta2)),
                  (p2 ^ p3 ^ (eta2&p2) ^ (eta4&p0) ^ (T&p0)),
                  ((eta2&p3) ^ (eta4&p1) ^ (T&u1&p0))]
            if W[:6]!=pred: ok3=False
            v=valw(Phi,h)
            if v<6: profile[v]+=1
            if v in (0,1,3,5): C+=1
        L3+=ok3
    print(f"h={h:3d}: n={n};  L1 (parity split, f_e f_o = 0): {L1}/{n};"
          f"  L2 (e2 and eta are squares): {L2}/{n};  L3 (digit formulas exact): {L3}/{n}")
    print(f"      v(Phi(P)) over all 64 P mod w^6: {dict(sorted(profile.items()))};"
          f"  odd-or-shallow violations: {C}")
