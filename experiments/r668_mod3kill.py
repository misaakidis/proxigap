#!/usr/bin/env python3
"""R668: THE MOD-3 KILL, FAMILY-WISE -- the merge of the odd-tower (B172) and the
classification (R663-R667) programs begins; branch A dies at p=3 in four lines.

THEOREM [P]: let U be any ternary configuration whose support is
(a full parity class of Z/h) union (two points of the other parity), any gap,
any sign word, h = 2^kappa >= 8.  Then e_3(U) != 0 (mod 3).

PROOF (four lines):
 (1) Parity split in F3[x]/(x^h+1): the even part of e_3(U) is e_2(A)*e_1(P)
     (|P| = 2 so e_3(P) = 0; all other terms are odd).
 (2) UNIT LEMMA: e_1(P) = x^p(s1 + s2 x^d) is a unit: 3 is coprime to 2h so the
     ring is ETALE (product of fields, components = evaluations at primitive
     2h-th roots zeta), and s1 + s2 zeta^d = 0 needs zeta^d = +-1, impossible
     for 0 < d < h.  So e_3(U) = 0 forces e_2(A) = 0.
 (3) p_2(A) = sum_t delta_t^2 x^{2t} = sum_t x^{2t} = 0: the wrap x^h = -1
     cancels t against t + h/2.  Newton at 3 (2 invertible): e_2 = 2(e_1^2-p_2)
     = 2 e_1(A)^2.
 (4) Etale ring has no nilpotents: e_2(A) = 0 <=> e_1(A) = 0 <=> every sign
     is 0 mod 3 -- impossible for a ternary vector.  QED.

This covers, at EVERY conductor: R661's coset-and-Gaussian-pair family, the whole
of branch A (v2(gap) >= 2 members of the census: the (16,1,1), (16,2), half-run,
deep-point classes), and more (the proof needs no gap condition at all).

MECHANISM: at p = 2 the ring is maximally non-etale (one nilpotent chain --
where the collisions live); at p = 3 the SAME ring is etale, so squaring
detects vanishing exactly, and a ternary vector's mass -- a 2-power, hence a
UNIT mod 3 -- cannot hide.  "The tower is protected by its own prime" (B172's
slogan), now a theorem on the first family block.

MODEL-REDUCTION LEMMA [P, verified]: if supp(U) is contained in (h/M)Z/h for a
fixed 2-power M, then e_3(U) lies in the image of the (injective, etale) map
F3[y]/(y^M+1) -> F3[x]/(x^h+1), y -> x^{h/M}; the kill at the model ring is the
kill at every conductor.  (Used for deep-indexed families; verified h=32,64,
M=8,16.)

Corrections owned: an interim derivation asserted p_2 = 2/(z^2-1) -- the wrap
signs were dropped; correct value 0 (step (3)), caught on re-derivation; the
interim square-root hunt computed with the wrong constant (conclusions unused).

Scope: this is the chain-sufficient restriction of B172 (kill on classified
supports); B172 as stated (all circular sheets) needs completeness as bridge.
Remaining families for the mod-3 face: the invariant stratum (p_2 != 0 there)
and branch C; measured killed at h=32 up to mass 22 (R649), cap-26 sweep in
flight.
"""
from itertools import combinations, product
import random

def ring_e123(pts_signs,h):
    e1=[0]*h; e2=[0]*h; e3=[0]*h
    def addmono(vec,exp,coef):
        q,r=divmod(exp,h)
        vec[r]=(vec[r]+(coef if q%2==0 else -coef))%3
    for (s,d) in pts_signs:
        ne3=e3[:]; ne2=e2[:]
        for i,v in enumerate(e2):
            if v: addmono(ne3,i+s,v*d)
        for i,v in enumerate(e1):
            if v: addmono(ne2,i+s,v*d)
        addmono(e1,s,d)
        e2,e3=ne2,ne3
    return e1,e2,e3
Z=lambda v: all(c==0 for c in v)

# model-reduction lemma
def e3_only(ps,h):
    return ring_e123(ps,h)[2]
for h in (32,64):
    for M in (8,16):
        step=h//M
        random.seed(h+M)
        for _ in range(80):
            pos=random.sample([step*t for t in range(M)],random.randint(3,min(12,M)))
            ps=[(p,random.choice([1,-1])) for p in pos]
            assert Z(e3_only(ps,h))==Z(e3_only([(p//step,s) for p,s in ps],M))
print("model-reduction lemma: verified h=32,64, M=8,16")

# the four steps + the theorem
for h in (8,16,32):
    random.seed(h)
    for _ in range(40):
        base=[(t,random.choice([1,-1])) for t in range(1,h,2)]
        e1,e2,_=ring_e123(base,h)
        p2=[0]*h
        for (t,d) in base:
            q,r=divmod(2*t,h); p2[r]=(p2[r]+(1 if q%2==0 else -1))%3
        assert Z(p2)                              # step (3)
        sq=[0]*h
        for i,a in enumerate(e1):
            if a:
                for j,b in enumerate(e1):
                    if b:
                        q,r=divmod(i+j,h); sq[r]=(sq[r]+(a*b if q%2==0 else -a*b))%3
        assert e2==[(2*v)%3 for v in sq]          # Newton at 3
        assert not Z(e1)                          # basis => nonzero
    cnt=0
    for p_,q_ in combinations(range(0,h,2),2):
        m=h//2+2
        words = product([1,-1],repeat=m) if m<=14 else [tuple(random.choice([1,-1]) for _ in range(m)) for _ in range(1500)]
        for w in words:
            pts=[(t,w[i]) for i,t in enumerate(range(1,h,2))]+[(p_,w[-2]),(q_,w[-1])]
            assert not Z(ring_e123(pts,h)[2]),(h,p_,q_)
            cnt+=1
    print(f"h={h}: branch-A mod-3 kill: {cnt} (pair,word) cases, zero survivors")
print("ALL ASSERTS PASSED")
