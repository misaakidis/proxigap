"""[T] Section 256: binary compatibility and graph alignment.
Stdlib only; runtime about one second. The prize is not proved.
For A=diag(g,g^-1), tr([A,B])-2=-(g-g^-1)^2 B12 B21.
Among individually compatible SL2 matrices, incompatible pairs are exactly
opposite triangular orientations. The elementary identities are classical;
the proposed application to RS witness transport is unproved.
"""
from random import Random
from itertools import product

def mul(A,B,p):
    a,b,c,d=A;e,f,g,h=B
    return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)
def inv(A,p):
    a,b,c,d=A;assert (a*d-b*c)%p==1
    return (d,-b%p,-c%p,a)
def commtrace(A,B,p):
    C=mul(mul(mul(A,B,p),inv(A,p),p),inv(B,p),p)
    return (C[0]+C[3])%p

def sl2(p):
    for a,b,c in product(range(p),repeat=3):
        if a:yield (a,b,c,(1+b*c)*pow(a,-1,p)%p)
        elif b*c%p==p-1:
            for d in range(p):yield (a,b,c,d)

def orient(B):
    b,c=B[1],B[2]
    assert b*c==0
    return 'upper' if b else ('lower' if c else 'diagonal')

for p,g in [(5,2),(17,2)]:
    A=(g,0,0,pow(g,-1,p));factor=(g-pow(g,-1,p))**2%p
    assert factor
    good=[];total=0
    for B in sl2(p):
        total+=1
        value=commtrace(A,B,p)
        assert (value-2)%p==-factor*B[1]*B[2]%p
        if value==2:good.append(B)
    assert total==p*(p*p-1)
    assert len(good)==(2*p-1)*(p-1)
    incompatible=0
    for B,C in product(good,repeat=2):
        opposite={orient(B),orient(C)}=={'upper','lower'}
        fail=commtrace(A,mul(B,C,p),p)!=2
        assert fail==opposite
        incompatible+=fail
    assert incompatible==2*(p-1)**4
    print('p,SL2 matrices,compatible matrices,ordered incompatible pairs:',p,total,len(good),incompatible,flush=True)

# The mismatch inequality counts the actual matrix products, not just labels.
rng=Random(28);p=97;g=8;A=(g,0,0,pow(g,-1,p))
for trial in range(100):
    family=[];up=lo=diag=0
    for _ in range(20):
        a=rng.randrange(1,p);b=rng.randrange(1,p);kind=rng.randrange(3)
        B=(a,b if kind==0 else 0,b if kind==1 else 0,pow(a,-1,p))
        family.append(B)
        up+=kind==0;lo+=kind==1;diag+=kind==2
    mismatch=sum(commtrace(A,mul(family[i],family[j],p),p)!=2 for i in range(20) for j in range(i+1,20))
    assert mismatch==up*lo
    distance=min(up,lo);active=up+lo
    assert distance*distance<=mismatch
    assert not active or distance*active<=2*mismatch
print('100 exact mismatch inequalities passed',flush=True)

# Root-of-unity gain cycles cannot produce odd-prime rank accidents.
for p,g in [(97,8),(193,64),(257,249),(65537,64)]:
    assert pow(g,16,p)==1 and pow(g,8,p)==p-1
    for a,b,c in product(range(16),repeat=3):
        det=(1-pow(g,a+b+c,p))%p
        assert (det==0)==((a+b+c)%16==0)
    for exponent in range(1,16):
        eta=pow(g,exponent,p);order=next(d for d in [2,4,8,16] if pow(eta,d,p)==1)
        coeff=1;j=1
        while j<order//2:
            coeff=coeff*(1+pow(eta,j,p))%p;j*=2
        assert (1-eta)*coeff%p==2
print('4 x 4096 dyadic gain-cycle determinants and all dyadic unit identities passed')
print('No RS-to-rank-two transport construction or prize inequality is asserted.')

# Sharp graph inequality on an eight-cycle: four upper, four lower.
p=97;g=8;A=(g,0,0,pow(g,-1,p))
family=[(1,1,0,1)]*4+[(1,0,1,1)]*4
edges=[(i,(i+1)%8) for i in range(8)]
mismatch=sum(commtrace(A,mul(family[i],family[j],p),p)!=2 for i,j in edges)
from fractions import Fraction
expansion=min(Fraction(sum(((mask>>i)&1)!=((mask>>j)&1) for i,j in edges),mask.bit_count()) for mask in range(1,1<<8) if mask.bit_count()<=4)
assert expansion==Fraction(1,2) and mismatch==2
assert min(4,4)==mismatch/expansion
# A diagonal vertex is neutral; connectivity before deleting neutrals is insufficient.
family=[(1,1,0,1),(1,0,0,1),(1,0,1,1)]
assert all(commtrace(A,mul(family[i],family[j],p),p)==2 for i,j in [(0,1),(1,2)])
assert any(B[1] for B in family) and any(B[2] for B in family)
print('Sharp eight-cycle bound passed; neutral-vertex connectivity shortcut refuted')

# Encode the FRI mixed product without dropping it.
for _ in range(100):
    y=rng.randrange(1,p);b=rng.randrange(p);c=rng.randrange(p)
    U=(1,b,0,1);L=(1,0,y*c%p,1);P=mul(U,L,p)
    assert P==((1+y*b*c)%p,b,y*c%p,1)
    assert (commtrace(A,P,p)-2)%p==-(g-pow(g,-1,p))**2*y*b*c%p
# A modular cancellation in this model becomes a common invariant line.
for p,g in [(97,8),(193,64)]:
    A=(g,0,0,pow(g,-1,p));U=(1,1,0,1);L=(1,0,97%p,1)
    assert (commtrace(A,mul(U,L,p),p)==2)==(p==97)
    assert (L[2]==0)==(p==97)
print('100 exact FRI carry encodings and the modular-alignment example passed')

# The projective involution gives the particularly simple coefficient 4.
p=17;i=4;assert i*i%p==p-1
J=(i,0,0,-i%p)
for B in sl2(p):
    assert (commtrace(J,B,p)-2)%p==4*B[1]*B[2]%p
print('All 4896 involution tests tr([J,B])-2=4 B12 B21 passed')
