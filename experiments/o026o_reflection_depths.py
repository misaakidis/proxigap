"""O026o -- HOW DEEP EACH REFLECTION HOLDS ALONE (measurement, biased deep pairs).
The odd-odd system of O026 §19 is the conjunction (C) + (Ro) + (Re).  Question: is any ONE of the
three equations bounded below the phase level h/2 on its own?  Answer: NO.  Sampling odd halves
through their sub-halves (an even sub-half with e1-depth >= 2, the §18 bias), 300 x 300 pairs per
conductor:
    H=32 (h=16; phase needs m>=16, i.e. (Ro),(Re) to >=8 w'-digits):  (Ro) alone reaches 15, (Re) alone 16,
                                                                        (C) alone m-part 25; joint m max 13
    H=64 (h=32; phase needs m>=32, i.e. (Ro),(Re) to >=16 w'-digits): (Ro) alone reaches 18, (Re) alone 24,
                                                                        (C) alone m-part 27; joint m max 10
So a proof of the even-split law must use the conjunction: each records-vs-products equation passes the
phase level on its own at both conductors, and (C) passes it at 32 (27 of 32 at 64).
Run: python3 experiments/o026o_reflection_depths.py     (~2 min)"""
import sys, random; sys.path.insert(0,'/home/user/proxigap/experiments'); sys.path.insert(0,'.')
from o026b_spine_defect import ek, depth, add, wmul
from o026i_harmonics import harmonics, pf
from collections import Counter
random.seed(61)
def dep(z): return next((j for j in range(len(z)) if z[j]), len(z))
def sample_odd(H, deepbias):
    h=H//2
    while True:
        A1=pf(h,random.choice([0.2,0.4,0.6])); A2=pf(h,random.choice([0.2,0.4,0.6]))
        if (len(A1)+len(A2))%2==0: continue
        if deepbias:
            even=A2 if len(A1)%2 else A1
            if not even or depth(ek(even,1,h),h)<2: continue
        A=sorted([2*x for x in A1]+[2*x+1 for x in A2])
        if len(A)>=3: return A
EXPECT={32:(15,16,25,13), 64:(18,24,27,10)}
for H in (32,64):
    h=H//2; yp=[1,1]+[0]*(h-2); wp=[0,1]+[0]*(h-2)
    As=[harmonics(sample_odd(H,True),H) for _ in range(300)]; Bs=[harmonics(sample_odd(H,True),H) for _ in range(300)]
    dRo=Counter(); dRe=Counter(); dC=Counter(); joint=Counter()
    for hA in As:
        for hB in Bs:
            ro=dep(add(hB['E2p'], add(hA['N'], hA['go'])))
            re=dep(add(add(hA['E2p'],hB['E2p']), add(hA['ge'], add(hA['N'], wmul(yp,hB['N'],h)))))
            ce=dep(add(hA['ge'], add(hB['ge'], wmul(wp,hB['go'],h)))); co=dep(add(hA['go'], add(hB['ge'],hB['go'])))
            dRo[ro]+=1; dRe[re]+=1; dC[min(2*ce,2*co+1)]+=1
            joint[min(2*ce,2*co+1,2*ro+1,2*re)]+=1
    print(f"H={H} (h={h}, phase level h/2={h//2}): 90k deep pairs")
    print("   (Ro) depth  ->", dict(sorted(dRo.items())), " max", max(dRo))
    print("   (Re) depth  ->", dict(sorted(dRe.items())), " max", max(dRe))
    print("   (C)  m-part ->", dict(sorted(dC.items())), " max", max(dC))
    print("   joint m     ->", dict(sorted(joint.items())), " max", max(joint), " (phase needs >=", H//2, ")")
    got=(max(dRo),max(dRe),max(dC),max(joint))
    assert got==EXPECT[H], (H,got)
    # (Ro),(Re) are w'-digit depths at conductor h: phase needs >= h/2 of them; (C) is scored as an m-part: phase needs >= h.
    assert max(joint) < h and max(dRo) >= h//2 and max(dRe) >= h//2
print("all assertions passed")
