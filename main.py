import os,json as j,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
D=((1,-1),(1,1),(-1,-1),(-1,1));T=[-1]*128;S=[-1]*128
for q in range(32):
 r=q>>2;i=q*4;f=(q&3)*2+r%2
 for dr,df in D:
  b=f+df;a=r+dr
  if 0<=b<8 and 0<=a<8:S[i]=a*4+b//2
  e=b+df;c=a+dr
  if 0<=e<8 and 0<=c<8:T[i]=c*4+e//2
  i+=1
Y=bytes([0,9,5,9,1,1,1,0,2,6,6,3,5,8,8,4,7,11,11,8,12,15,15,11,16,17,17,17,1,1,1,0])
Z=bytes([0,1,1,1,17,17,17,16,11,15,15,12,8,11,11,7,4,8,8,5,3,6,6,2,0,1,1,1,9,5,9,0])
G2=bytes([0,6,9,3,6,12,9,3,6,12,15,9,12,18,15,9,9,15,18,12,9,15,12,6,3,9,12,6,3,9,6,0])
def e(B,W,K,s):
 c=b=a=0
 for m,T,g in((W,Z,-1),(B,Y,1)):
  while m:
   x=m&-m;m^=x;q=x.bit_length()-1;c+=1
   if K>>q&1:b+=(G2[q]-6)*g;a+=260*g
   else:b+=(T[q]-1)*g;a+=100*g
 z=b+a+a*(24-c)//96
 return -z if s else z
def L(B,W,K,d,v):return (len(v)-len(G(B,W,K,1-d)))*4+e(B,W,K,d)
def J(q,s,k,o,t,a,z,l,d,v):
 y=0
 for i in range(z,l+1):
  n=T[q*4+i]
  if n<0 or o>>n&1:continue
  if not t>>S[q*4+i]&1:continue
  p=a|1<<S[q*4+i];y=1
  if (n>=28 if d==0 else n<4) and not k:v.append((s,n,p))
  else:J(n,s,k,o^1<<S[q*4+i],t^1<<S[q*4+i],p,z,l,d,v)
 if a and not y:v.append((s,q,a))
def G(B,W,K,d):
 O=B|W;v=[];P=[];U=B if d==0 else W;H=W if d==0 else B
 while U:
  x=U&-U;U^=x;q=x.bit_length()-1;P.append(q)
 for q in P:
  k=K>>q&1;z,l=(0,3)if k else((2,3)if d!=0 else(0,1));J(q,q,k,O^1<<q,H,0,z,l,d,v)
 if v:return v
 for q in P:
  k=K>>q&1;z,l=(0,3)if k else((2,3)if d!=0 else(0,1))
  for i in range(z,l+1):
   n=S[q*4+i]
   if n>=0 and not O>>n&1:v.append((q,n,0))
 return v
def M(B,W,K,d,m):
 f,t,c=m
 if d==0:W&=~c;B=B^1<<f|1<<t
 else:B&=~c;W=W^1<<f|1<<t
 k=K>>f&1;K&=~c
 if k:K=K^1<<f|1<<t
 elif (t<4 if d!=0 else t>=28):K|=1<<t
 return B,W,K
H={};C={};D={};N=[0]
class X(Exception):pass
def R(B,W,K,d,p,a,b,y,q):
 N[0]+=1
 if 12000<=N[0]:raise X
 if 40<=q:return 0
 v=G(B,W,K,d)
 if not v:return y-100000
 c=0!=v[0][2]
 if not c and p<=0:return L(B,W,K,d,v)
 if not c and p<=1:
  z=L(B,W,K,d,v)
  if a>=z+120:return z
 k=(B,W,K,d,q);g=D.get(k);t=None
 if g:
  if g[0]>=p:
   s=(-y if g[2]>99900 else y if g[2]<-99900 else 0)+g[2]
   if 0==g[1]:return s
   if 1==g[1] and b<=s:return s
   if 2==g[1] and a>=s:return s
  t=g[3]
 v.sort(key=lambda m:-((1000000 if m==t else 0)+(m[2].bit_count()*100+10000 if m[2] else 0)+(500 if m[1]>=28 or m[1]<4 else 0)+H.get(m,0)+C.get((y,m),0)))
 r=a;o=a;n=v[0];w=-100001
 for i,m in enumerate(v):
  B2,W2,K2=M(B,W,K,d,m);q2=q+1 if m[2]==0 else 0
  if not m[2] and i>=3 and p>=3 and not(m[1]>=28 or m[1]<4):
   s=-R(B2,W2,K2,1-d,p-2,-r-1,-r,y+1,q2)
   if r<s:s=-R(B2,W2,K2,1-d,p-1,-b,-r,y+1,q2)
  else:s=-R(B2,W2,K2,1-d,p-1,-b,-r,y+1,q2)
  if w<s:w=s;n=m
  if r<s:r=s
  if b<=r:
   if not m[2]:C[(y,m)]=1000;H[m]=p*p+H.get(m,0)
   break
 f=1 if b<=w else 2 if o>=w else 0
 s=(y if w>99900 else -y if w<-99900 else 0)+w
 if 300000<=len(D):D.clear()
 D[k]=(p,f,s,n)
 return w
def P(p,body):
 r=u.Request(E+p,data=j.dumps(body).encode())
 with u.urlopen(r) as z:return j.load(z)
def Q(sq):return (ord(sq[0])-97)//2+(ord(sq[1])-49)*4
def c(position,legal):
 B=W=K=0;t=position.split()
 for i,h in enumerate(t[0]):
  if h in 'Bb':B|=1<<i
  if h in 'Ww':W|=1<<i
  if h.isupper():K|=1<<i
 L={};q=int(t[2]);d=t[1]!='b'
 for x in legal:
  a=0;s=[Q(x[i:i+2]) for i in range(0,len(x),2)]
  for g,f in zip(s[1:],s):
   if 2==abs((g>>2)-(f>>2)):
    r2,r1=g>>2,f>>2;h2=(g&3)*2+r2%2;h1=(f&3)*2+r1%2;a|=1<<((r1+r2)//2*4+((h1+h2)//2)//2)
  L[(s[0],s[-1],a)]=x
 v=G(B,W,K,d)
 if not v:return legal[0]
 if 1==len(v):return L.get(v[0],legal[0])
 N[0]=0;b=v[0];S2={m:0 for m in v}
 for p in range(1,13):
  a=-100001;O=sorted(v,key=lambda m:-S2.get(m,0));z=O[0]
  try:
   for m in O:
    B2,W2,K2=M(B,W,K,d,m);s=-R(B2,W2,K2,1-d,p-1,-100001,-a,1,0 if m[2] else q+1);S2[m]=s
    if a<s:a=s;z=m
    if 99900<=a:break
  except X:break
  b=z
  if 99900<=a:break
 return L.get(b,legal[0])
while True:
 g=P("/game",{})
 if 'done'==g['status']:break
 while 'your_move'==g['status']:g=P('/move',{'move':c(g['position'],g['legal_moves']),'game':g['game']})
