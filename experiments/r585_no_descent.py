import itertools
# parity vector of e_j for a support S in Z/H : coordinate c = #{j-subsets with sum = c mod H} mod 2
def allzero(S,H,j):
    cnt=[0]*H
    for A in itertools.combinations(S,j): cnt[sum(A)%H]^=1
    return not any(cnt)
# split S (in Z/H) by address parity -> two supports in Z/(H/2)
def split(S,H):
    return tuple(sorted(s//2 for s in S if s%2==0)), tuple(sorted((s-1)//2 for s in S if s%2==1))

for H,m,j in [(8,6,3),(16,10,3),(16,8,4),(16,10,5),(16,12,6)]:
    bad=[S for S in itertools.combinations(range(H),m) if allzero(S,H,j)]
    if not bad: print("H=%2d (m,j)=(%d,%d): no failures"%(H,m,j)); continue
    desc=0
    for S in bad:
        A,B=split(S,H)
        a = len(A)>=j and allzero(A,H//2,j)
        b = len(B)>=j and allzero(B,H//2,j)
        if a or b: desc+=1
    print("H=%2d (m,j)=(%2d,%d): %3d failing supports | a half also fails: %3d (%.0f%%)"
          %(H,m,j,len(bad),desc,100*desc/len(bad)))
    A,B=split(bad[0],H)
    print("      example S=%s -> halves %s , %s  (sizes %d,%d)"%(list(bad[0]),list(A),list(B),len(A),len(B)))
