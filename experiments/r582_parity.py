# N(h,s) = #{a<b<c in [0,h) : a+b+c = s}  -- computed by DP, not enumeration
def N(h,s):
    # count 3-subsets of {0..h-1} with given sum
    # dp[j][t] = number of j-subsets of processed elements with sum t
    dp=[[0]*(s+1) for _ in range(4)]
    dp[0][0]=1
    for v in range(h):
        for j in range(3,0,-1):
            for t in range(s,v-1,-1):
                if dp[j-1][t-v]: dp[j][t]+=dp[j-1][t-v]
    return dp[3][s]
print(" h      N_h      N_2h    sum   odd?")
for k in range(2,14):
    h=2**k
    a=N(h,h); b=N(h,2*h) if 2*h<=3*h-6 else 0
    print("%5d %8d %9d %8d   %s"%(h,a,b,a+b,(a+b)%2==1))
print("\n non-powers of two, for contrast:")
for h in [5,6,7,9,10,12,20]:
    a=N(h,h); b=N(h,2*h) if 2*h<=3*h-6 else 0
    print("  h=%2d : N_h+N_2h = %d   odd? %s"%(h,a+b,(a+b)%2==1))
