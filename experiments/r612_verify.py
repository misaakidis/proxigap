# Verify every intermediate formula of the mod-8 theorem proof.
from itertools import combinations
from math import comb

def bit2(x): return (x >> 2) & 1

for h in (8, 16, 32, 64):
    H = h//2
    # (b)-stratum even class: f(w) = #{pairs p<q in evens : p+q+w in [h,2h)} mod 2  ==  bit2(w)?
    evens = list(range(0, h, 2)); odds = list(range(1, h, 2))
    ok_f = all(sum(1 for p,q in combinations(evens,2) if h <= p+q+w < 2*h) % 2 == bit2(w) for w in odds)
    # (b)-stratum odd class: f'(w) = bit1(w) XOR bit2(w)?
    ok_fp = all(sum(1 for p,q in combinations(odds,2) if h <= p+q+w < 2*h) % 2 == (((w>>1)&1) ^ bit2(w)) for w in evens)
    # constants: W_a (even triples) = 1;  W_a' (odd triples) = 0;  W_c even class = 1 for all valid (u,v)? W_c' = 0?
    Wa  = sum(1 for T in combinations(evens,3) if h <= sum(T) < 2*h) % 2
    Wap = sum(1 for T in combinations(odds,3)  if h <= sum(T) < 2*h) % 2
    ok_c  = all(sum(1 for p in evens if h <= p+u+v < 2*h) % 2 == 1 for u,v in combinations(odds,2) if (u-v)%4==0)
    ok_cp = all(sum(1 for p in odds  if h <= p+u+v < 2*h) % 2 == 0 for u,v in combinations(evens,2) if (u-v)%4==0)
    # the final formula: K = bit2(u)+bit2(v) mod 2, both classes
    def K(S):
        return sum(sum(T)//h for T in combinations(S,3)) % 2
    ok_K = True
    for parity in (0,1):
        P = evens if parity==0 else odds
        others = odds if parity==0 else evens
        for u,v in combinations(others,2):
            if (u-v)%4: continue
            if K(P+[u,v]) != (bit2(u)+bit2(v))%2: ok_K = False
    # C(m,3)/2 even
    m = H+2; ok_N = (comb(m,3)//2) % 2 == 0
    print(f"h={h}: f=bit2 {ok_f}; f'=b1^b2 {ok_fp}; Wa={Wa}(want 1) Wa'={Wap}(want 0); Wc=1:{ok_c} Wc'=0:{ok_cp}; K=bit2(u)+bit2(v): {ok_K}; C(m,3)/2 even: {ok_N}")
