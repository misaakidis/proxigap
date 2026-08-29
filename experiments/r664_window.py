#!/usr/bin/env python3
"""R664: THE PRECISION WINDOW -- the anchor law derived from the valuation ledger.

Reduction (R663, proved): for <3>-invariant T, e3(T)=0  <=>
    (*)  e2(T) + 1 + f^2 == 0  (mod w^{h-v(f)}),   f = e1(T),
since Ann(f) = Ann(w^{v(f)}) = (w^{h-v(f)}).

This script verifies every ingredient of the analytic derivation:
 (A) e2(coset c+nZ) = x^{2c} w^{h-2n} (q=0 mod 4) / x^{2c+n} w^{h-2n} (q=2 mod 4)
 (B) orbit data: e1(A_j) = x^{2^j} w^{h-6*2^j};  e2(A_j) = x^{2^{j+1}} w^{h-12*2^j}
     for j<=k-5, = x^{h/2+2^{k-3}} w^{h/4} at j=k-4 (the twist), and = x^{h/2},
     a UNIT, at j=k-3;  e2(s) = 1, a UNIT  -- the anchors are exactly the
     orbits whose Frobenius carry is a unit
 (C) the Frobenius collapse: f^2 = lambda + Sigma_J x^{h/4} w^{h/2} for EVERY
     orbit union (everything else squares below the socle)
 (D) the assembly identity: e2(union) = sum of orbit e2's + pairwise e1 products
     (certifies the depth catalogue is complete -- nothing is missed)
 (E) the window criterion (*) itself, against direct e3
 (F) the derived case conditions <=> e3 = 0.

The case reading (in the note): digit 0 gives the anchor parity
Theta + lambda = 0; windows are 3h/4 (anchor at level k-3) or h/2 (core /
fixed-point-pair anchor); inside the window the only visible terms are the
e2's of the next one or two levels, forcing their unanimity; everything
shallower falls below the window and is free.  Two cancellations close it:
1 + x^{h/4} = w^{h/4} (Lucas -- the anchor's carry matches its own square to
exactly the window edge), and pair-sums x^c + x^{c+h/2} = x^c w^{h/2} (why
full shells are invisible).  The digit-h/2 reading kills the triple anchor.
"""
import random

def polmul(a,b,h):
    r=0
    while a:
        lb=a&-a; s=lb.bit_length()-1
        r^=((b<<s)|(b>>(h-s)))&((1<<h)-1) if s else b
        a^=lb
    return r
def wpow(k,h):
    m=1
    for _ in range(k): m=polmul(m,0b11,h)
    return m
def xpow(c,h): return 1<<(c%h)
def e123(els,h):
    e1=e2=e3=0;M=(1<<h)-1
    for u in els:
        e3^=((e2<<u)|(e2>>(h-u)))&M if u else e2
        e2^=((e1<<u)|(e1>>(h-u)))&M if u else e1
        e1^=1<<u
    return e1,e2,e3
def orb(base,h):
    o=[];x=base%h
    while x not in o: o.append(x);x=(3*x)%h
    return sorted(o)
def val(m,h):
    if m==0: return h
    v=0
    while True:
        if bin(m).count('1')%2==1: return v
        bits=[(m>>i)&1 for i in range(h)];acc=0;g=0
        for i in range(h-1,-1,-1):
            acc^=bits[i]
            if i>0 and acc: g|=1<<(i-1)
        assert polmul(0b11,g,h)==m
        m=g;v+=1

for h in (32,64,128):
    k=h.bit_length()-1; J=k-3
    # (A)
    for i in range(1,k+1):
        n=2**i; q=h//n
        for c in range(min(n,8)):
            C=[(c+t*n)%h for t in range(q)]
            _,e2,_=e123(C,h)
            pred=0 if q==1 else polmul(xpow(2*c+(0 if q%4==0 else n),h),wpow(h-2*n,h),h)
            assert e2==pred,(h,n,c)
    # (B)
    for j in range(0,J+1):
        for base in (2**j,5*2**j):
            O=orb(base,h); e1,e2,_=e123(O,h)
            assert e1==polmul(xpow(base,h),wpow(h-6*2**j,h),h)
            if j<=k-5: pred=polmul(xpow(2*base,h),wpow(h-12*2**j,h),h)
            elif j==k-4: pred=polmul(xpow(h//2+2*base,h),wpow(h//4,h),h)
            else: pred=xpow(4*base,h)
            assert e2==pred,(h,j,base)
    _,e2s,_=e123([h//4,3*h//4],h); assert e2s==1
    # Lucas cancellation used at the anchor-S window edge
    assert xpow(0,h)^xpow(h//4,h)==wpow(h//4,h)
    # (C)-(F)
    orbs=[('z',[0]),('g',[h//2]),('s',[h//4,3*h//4])]
    for j in range(J,-1,-1):
        orbs.append((f'A{j}',orb(2**j,h)));orbs.append((f'B{j}',orb(5*2**j,h)))
    K=len(orbs)
    E1={};E2={}
    for lab,o in orbs:
        if lab=='z':E1[lab],E2[lab]=1,0
        elif lab=='g':E1[lab],E2[lab]=xpow(h//2,h),0
        elif lab=='s':E1[lab],E2[lab]=polmul(xpow(h//4,h),wpow(h//2,h),h),1
        else:
            j=int(lab[1:]);base=(2**j if lab[0]=='A' else 5*2**j)
            E1[lab]=polmul(xpow(base,h),wpow(h-6*2**j,h),h)
            if j<=k-5:E2[lab]=polmul(xpow(2*base,h),wpow(h-12*2**j,h),h)
            elif j==k-4:E2[lab]=polmul(xpow(h//2+2*base,h),wpow(h//4,h),h)
            else:E2[lab]=xpow(4*base,h)
    random.seed(11)
    trials=range(1<<K) if h==32 else [random.getrandbits(K) for _ in range(600)]
    xw=polmul(xpow(h//4,h),wpow(h//2,h),h)
    for r in trials:
        sel=[orbs[i][0] for i in range(K) if (r>>i)&1]
        els=sorted(sum((orbs[i][1] for i in range(K) if (r>>i)&1),[]))
        e1,e2,e3=e123(els,h)
        b=lambda n:1 if n in sel else 0
        lam=b('z')^b('g'); SJ=b(f'A{J}')^b(f'B{J}')
        f2=polmul(e1,e1,h)
        assert f2==(lam*1)^(SJ*xw),(h,r,'C')          # Frobenius collapse
        asm=0
        for L in sel: asm^=E2[L]
        for a in range(len(sel)):
            for c in range(a+1,len(sel)): asm^=polmul(E1[sel[a]],E1[sel[c]],h)
        assert asm==e2,(h,r,'D')                       # assembly identity
        if e1==0:
            assert e3==0; continue
        v=val(e1,h)
        assert (e3==0)==(polmul(e2^1^f2,wpow(v,h),h)==0),(h,r,'E')  # window
        mu=b('z')&b('g'); S=b('s')
        anch=(S and not mu and not SJ)or(mu and not S and not SJ)or(SJ and not S and not mu)
        una=all(not(b(f'A{j}')^b(f'B{j}')) for j in ([J,J-1] if not SJ else [J-1,J-2]) if j>=0)
        assert ((lam==0)and anch and una and len(els)>=3)==((e3==0)and len(els)>=3),(h,r,'F')
    print(f"h={h}: (A)-(F) all verified ({'exhaustive' if h==32 else '600 random unions'})")
print("ALL ASSERTS PASSED")
