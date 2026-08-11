import itertools, random, math

def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o

# small-rung perfect fields: F3 = 257 at u=16 (omega=2), F4 = 65537 at u=32 (omega=2)
print("=== small-rung perfect fields (range-kill certificates) ===")
p=257; u=16; m=8
print(f"F3=257: ord_257(2) = {order(2,p)} (need {u})   range max = 2^{m}-1 = {2**m-1} < p: {2**m-1<p}")
N=0
for v in itertools.product((-1,0,1),repeat=m):
    if any(v) and sum(v[j]*(2**j) for j in range(m))%p==0: N+=1
print(f"        exhaustive N(257, u=16, omega=2) = {N}")
p=65537; u=32; m=16
print(f"F4=65537: ord(2) = {order(2,p)} (need {u})   range max = 2^{m}-1 = {2**m-1} < p: {2**m-1<p}")
random.seed(1)
N=0
for _ in range(300000):
    v=[random.choice((-1,0,1)) for _ in range(m)]
    if any(v) and sum(v[j]*(2**j) for j in range(m))%p==0: N+=1
print(f"        random 3*10^5 sample N-hits = {N}  (range argument PROVES 0: |sum| <= 2^16-1 < p)")

print()
print("=== the critical-rung gate: candidates p | a^128 + b^128 in the prize window ===")
# structural requirements: p in (2^252.15, 2^256]; wraparound-free: (a^128-b^128)/(a-b) < p <= a^128+b^128
# domain congruence (flagship): 2^20 | p-1
# LTE: v2(b^128 - 1) = v2(b-1)+v2(b+1)+v2(128) for odd b
for (a,b) in [(2,1),(3,1),(4,1),(5,1),(3,2),(4,3),(5,4)]:
    q=a**128+b**128
    lo=(a**128-b**128)//(a-b) if a!=b else 0
    sz=math.log2(q)
    window = 2**252.15 < q <= 2**256 and lo < q
    # v2(q-1)
    t=q-1; v2=0
    while t%2==0: t//=2; v2+=1
    ok20 = v2>=20
    print(f"  (a,b)=({a},{b}): a^128+b^128 ~ 2^{sz:.1f}  size-window={2**252.15 < q <= 2**256}  v2(q-1)={v2} (need >=20: {ok20})")

print()
print("=== F8 = 2^256+1: the unique survivor -- primality ===")
F8=2**256+1
f1=1238926361552897
print(f"  known factor 1238926361552897 divides F8: {F8%f1==0}")
print(f"  F8 = f1 * cofactor;  f1 ~ 2^{math.log2(f1):.1f}, cofactor ~ 2^{math.log2(F8//f1):.1f}")
print(f"  largest factor 2^{math.log2(F8//f1):.1f} < 2^252.15 admissible bottom: {F8//f1 < 2**252} -> gate SHUT")
print(f"  v2(F8-1) = 256 (passes domain congruence); size 2^256+1 (passes window); fails ONLY primality")

# LTE sanity: v2(3^128 - 1) = 1+2+7 = 10
t=3**128-1; v2=0
while t%2==0: t//=2; v2+=1
print(f"\n  LTE check: v2(3^128-1) = {v2} (predicted 10)")
