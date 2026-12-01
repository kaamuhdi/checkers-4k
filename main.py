import json,os,sys
from urllib.request import Request,urlopen
from urllib.error import HTTPError
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
G=35000
W=100000
D=[];S=[];A=[];K=[]
for s in range(32):
 r,f=s//4,(s%4)*2+(s//4)%2;d=[];t=[]
 for a in(1,-1):
  for b in(1,-1):
   x,y=r+a,f+b
   if 0<=x<8 and 0<=y<8 and(x+y)%2==0:
    m=x*4+y//2;t.append((m,a));x+=a;y+=b
    if 0<=x<8 and 0<=y<8 and(x+y)%2==0:d.append((m,x*4+y//2,a))
 D.append(d);S.append(t);A.append(100+[10,0,4,8,14,22,34,50][r]+(4 if f in(3,4)else 0));K.append(8-(abs(2*r-7)+abs(2*f-7))//2)
P=(9,0,0,1,1);R=(0,1,0,-1,0)
V=([0]*32,A,[200+k for k in K],[-x for x in A[::-1]],[-(200+K[i])for i in range(32)])
T={};N=0;L=[[0,0]for _ in range(64)];H=[[0]*32 for _ in range(32)]
class X(Exception):pass
def J(b,t,s,q,h,o,r):
 for m,l,a in D[s]:
  if r and a!=r:continue
  if b[m] and P[b[m]]!=t and not b[l]:
   c=b[m];b[m]=0;b[s]=0;b[l]=q
   if(q==1 and l>27)or(q==3 and l<4):o.append(h+(l,))
   else:
    n=len(o);J(b,t,l,q,h+(l,),o,r)
    if len(o)==n:o.append(h+(l,))
   b[l]=0;b[m]=c;b[s]=q
def g(b,t):
 c=[];q=[]
 for s in range(32):
  p=b[s]
  if P[p]==t:
   J(b,t,s,p,(s,),c,R[p])
   for x,a in S[s]:
    if not b[x] and(not R[p] or a==R[p]):q.append((s,x))
 return c if c else q
def Z(b,p):
 u=[];s=p[0];q=b[s];b[s]=0;u.append((s,q))
 for a,c in zip(p,p[1:]):
  if abs(a//4-c//4)==2:
   x,y=a//4,c//4;v=(a%4)*2+x%2;w=(c%4)*2+y%2;z=((x+y)//2)*4+((v+w)//2)//2;u.append((z,b[z]));b[z]=0
 e=p[-1]
 if(q==1 and e>27)or(q==3 and e<4):q+=1
 u.append((e,0));b[e]=q;return u
def u(b,u):
 for s,v in reversed(u):b[s]=v
def E(b,t):
 s=sum(V[p][i]for i,p in enumerate(b)if p);return(s if t==0 else -s)+4
def O(b,t,m,l,z):
 k=7 if t==0 else 0
 m.sort(key=lambda m:(W if m==z else 0)+(10000+100*len(m) if abs(m[0]//4-m[1]//4)==2 else 0)+(5000 if m in L[l]else 0)+H[m[0]][m[-1]]+(200 if m[-1]//4==k else 0),reverse=True)
def Q(b,t,a,e,l):
 global N;N+=1
 if N>G:raise X
 m=g(b,t)
 if not m:return l-W
 if abs(m[0][0]//4-m[0][1]//4)!=2:return E(b,t)
 if len(m)>1:m.sort(key=lambda m:-len(m))
 for m in m:
  x=Z(b,m)
  try:s=-Q(b,1-t,-e,-a,l+1)
  finally:u(b,x)
  if s>=e:return e
  if s>a:a=s
 return a
def F(b,t,d,a,e,l):
 global N;N+=1
 if N>G:raise X
 if d<=0:return Q(b,t,a,e,l)
 if len(T)>3e5:T.clear()
 k=(bytes(b),t);y=T.get(k);z=y[3]if y else None
 if y and y[0]>=d:
  if y[2]==0:return y[1]
  if y[2]==1 and y[1]>a:a=y[1]
  elif y[2]==2 and y[1]<e:e=y[1]
  if a>=e:return y[1]
 m=g(b,t)
 if not m:return l-W
 if len(m)>1:O(b,t,m,l,z)
 a0=a;B=m[0]
 for i,m in enumerate(m):
  c=abs(m[0]//4-m[1]//4)==2;x=Z(b,m)
  try:
   if i==0:s=-F(b,1-t,d-1,-e,-a,l+1)
   else:
    r=d-2 if(not c and i>=3 and d>=3)else d-1;s=-F(b,1-t,r,-a-1,-a,l+1)
    if s>a and r<d-1:s=-F(b,1-t,d-1,-a-1,-a,l+1)
    if a<s<e:s=-F(b,1-t,d-1,-e,-a,l+1)
  finally:u(b,x)
  if s>=e:
   if not c:
    if L[l][0]!=m:L[l][1]=L[l][0];L[l][0]=m
    H[m[0]][m[-1]]+=d*d
   T[k]=(d,e,1,m);return e
  if s>a:a=s;B=m
 T[k]=(d,a,0 if a>a0 else 2,B);return a
def Y(b,t):
 global N;w=g(b,t)
 if len(w)==1:return w[0]
 if len(w)>1:O(b,t,w,0,None)
 B=w[0];N=0
 for d in range(1,15):
  try:
   a=-W-1;v=B
   for m in w:
    x=Z(b,m)
    try:s=-F(b,1-t,d-1,-W-1,-a,1)
    finally:u(b,x)
    if s>a:a=s;v=m
   B=v;w.remove(B);w.insert(0,B)
  except X:break
 return B
def p(h,d):
 q=Request(U+h,data=json.dumps(d).encode())
 try:
  with urlopen(q)as r:return json.load(r)
 except HTTPError as x:return{"error":x.code,"body":x.read().decode(errors="replace")}
def n(i):return "abcdefgh"[(i%4)*2+(i//4)%2]+str(i//4+1)
def y(x):
 z={".":0,"b":1,"B":2,"w":3,"W":4};b=bytearray(32)
 for i,c in enumerate(x.split()[0]):b[i]=z[c]
 return b
def m():
 while True:
  h=p("/game",{})
  if h.get("status")=="done":break
  if"error"in h:sys.exit(h)
  while h.get("status")=="your_move":
   j=h["game"];L2=h["legal_moves"];b=y(h["position"]);t=0 if h["colour"]=="black" else 1;v="".join(n(i)for i in Y(b,t))
   if v not in L2:v=L2[0]
   h=p("/move",{"game":j,"move":v})
   if"error"in h:
    h=p("/move",{"game":j,"move":L2[0]})
    if"error"in h:sys.exit(h)
if __name__=="__main__":m()
