import sys
r=0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
p=int(sys.argv[1],0) if len(sys.argv)>1 else r
n=int(sys.argv[2]) if len(sys.argv)>2 else 256
def gen():
  for g in range(2,1000):
    x=pow(g,(p-1)//n,p)
    if pow(x,n//2,p)!=1: return x
z=gen(); assert pow(z,n,p)==1 and pow(z,n//2,p)!=1
R=pow(2,256,p); limbs=lambda x:[(x>>(64*i))&(2**64-1) for i in range(4)]
n0=(-pow(p,-1,2**64))%2**64
L=lambda x:"{"+",".join("0x%016xULL"%v for v in limbs(x))+"}"
print("#define N %d\n#define H %d"%(n,n//2)); print("static const u64 P[4]=%s; static const u64 N0=0x%016xULL; static const u64 ONE[4]=%s;"%(L(p),n0,L(R%p)))
print("static const u64 Z[%d][4]={" % n + ",".join(L(pow(z,k,p)*R%p) for k in range(n)) + "};")
