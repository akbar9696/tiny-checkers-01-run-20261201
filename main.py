import json as j,os,urllib.request as u
E=os.environ['MAKEFUN_ENV_URL']
S=[-1]*128;T=[-1]*128;D=((1,-1),(1,1),(-1,-1),(-1,1))
for q in range(32):
 r=q>>2;f=(q&3)*2+r%2;i=q*4
 for dr,df in D:
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:S[i]=a*4+b//2
  c=a+dr;e=b+df
  if 0<=c<8 and 0<=e<8:T[i]=c*4+e//2
  i+=1
Y=bytes([0,9,5,9,1,1,1,0,2,6,6,3,5,8,8,4,7,11,11,8,12,15,15,11,16,17,17,17,1,1,1,0])
Z=bytes([0,1,1,1,17,17,17,16,11,15,15,12,8,11,11,7,4,8,8,5,3,6,6,2,0,1,1,1,9,5,9,0])
G2=bytes([0,6,9,3,6,12,9,3,6,12,15,9,12,18,15,9,9,15,18,12,9,15,12,6,3,9,12,6,3,9,6,0])
def e(B,W,K,s):
 a=b=c=0
 for m,T,g in((B,Y,1),(W,Z,-1)):
  while m:
   x=m&-m;q=x.bit_length()-1;m^=x;c+=1
   if K>>q&1:a+=260*g;b+=(G2[q]-6)*g
   else:a+=100*g;b+=(T[q]-1)*g
 z=a+b+a*(24-c)//96
 return z if s==0 else -z
def L(B,W,K,d,v):return e(B,W,K,d)+(len(v)-len(G(B,W,K,1-d)))*4
def J(q,s,k,o,t,a,z,l,d,v):
 y=0
 for i in range(z,l+1):
  n=T[q*4+i]
  if n<0 or o>>n&1:continue
  if not t>>S[q*4+i]&1:continue
  y=1;p=a|1<<S[q*4+i]
  if not k and (n>=28 if d==0 else n<4):v.append((s,n,p))
  else:J(n,s,k,o^1<<S[q*4+i],t^1<<S[q*4+i],p,z,l,d,v)
 if not y and a:v.append((s,q,a))
def G(B,W,K,d):
 U=B if d==0 else W;H=W if d==0 else B;O=B|W;v=[];P=[]
 while U:
  x=U&-U;q=x.bit_length()-1;U^=x;P.append(q)
 for q in P:
  k=K>>q&1;z,l=(0,3)if k else((0,1)if d==0 else(2,3));J(q,q,k,O^1<<q,H,0,z,l,d,v)
 if v:return v
 for q in P:
  k=K>>q&1;z,l=(0,3)if k else((0,1)if d==0 else(2,3))
  for i in range(z,l+1):
   n=S[q*4+i]
   if n>=0 and not O>>n&1:v.append((q,n,0))
 return v
def M(B,W,K,d,m):
 f,t,c=m
 if d==0:B=B^1<<f|1<<t;W&=~c
 else:W=W^1<<f|1<<t;B&=~c
 K&=~c;k=K>>f&1
 if k:K=K^1<<f|1<<t
 elif (t>=28 if d==0 else t<4):K|=1<<t
 return B,W,K
N=[0];D={};C={};H={}
class X(Exception):pass
def R(B,W,K,d,p,a,b,y,q):
 N[0]+=1
 if N[0]>=12000:raise X
 if q>=40:return 0
 v=G(B,W,K,d)
 if not v:return -100000+y
 if y>=100:return L(B,W,K,d,v)
 c=v[0][2]!=0
 if p<=0 and not c:return L(B,W,K,d,v)
 if p<=1 and not c:
  z=L(B,W,K,d,v)
  if z+120<=a:return z
 k=(B,W,K,d,q);t=None;g=D.get(k)
 if g:
  if g[0]>=p:
   s=g[2]+(-y if g[2]>99900 else y if g[2]<-99900 else 0)
   if g[1]==0:return s
   if g[1]==1 and s>=b:return s
   if g[1]==2 and s<=a:return s
  t=g[3]
 v.sort(key=lambda m:-((1000000 if m==t else 0)+(10000+m[2].bit_count()*100 if m[2] else 0)+(500 if m[1]>=28 or m[1]<4 else 0)+C.get((y,m),0)+H.get(m,0)))
 w=-100001;n=v[0];o=a;r=a
 for i,m in enumerate(v):
  B2,W2,K2=M(B,W,K,d,m);q2=0 if m[2] else q+1
  if p>=3 and i>=3 and not m[2] and not(m[1]>=28 or m[1]<4):
   s=-R(B2,W2,K2,1-d,p-2,-r-1,-r,y+1,q2)
   if s>r:s=-R(B2,W2,K2,1-d,p-1,-b,-r,y+1,q2)
  else:s=-R(B2,W2,K2,1-d,p-1,-b,-r,y+1,q2)
  if s>w:w=s;n=m
  if s>r:r=s
  if r>=b:
   if not m[2]:C[(y,m)]=1000;H[m]=H.get(m,0)+p*p
   break
 f=1 if w>=b else 2 if w<=o else 0
 s=w+(y if w>99900 else -y if w<-99900 else 0)
 if len(D)>=300000:D.clear()
 D[k]=(p,f,s,n)
 return w
def P(p,body):
 r=u.Request(E+p,data=j.dumps(body).encode())
 with u.urlopen(r) as z:return j.load(z)
def Q(sq):return (ord(sq[1])-49)*4+(ord(sq[0])-97)//2
def c(position,legal):
 t=position.split();B=W=K=0
 for i,h in enumerate(t[0]):
  if h in 'bB':B|=1<<i
  if h in 'wW':W|=1<<i
  if h.isupper():K|=1<<i
 d=t[1]!='b';q=int(t[2]);L={}
 for x in legal:
  s=[Q(x[i:i+2]) for i in range(0,len(x),2)];a=0
  for f,g in zip(s,s[1:]):
   if abs((f>>2)-(g>>2))==2:
    r1,r2=f>>2,g>>2;h1=(f&3)*2+r1%2;h2=(g&3)*2+r2%2;a|=1<<((r1+r2)//2*4+((h1+h2)//2)//2)
  L[(s[0],s[-1],a)]=x
 v=G(B,W,K,d)
 if not v:return legal[0]
 if len(v)==1:return L.get(v[0],legal[0])
 S2={m:0 for m in v};b=v[0];N[0]=0
 for p in range(1,13):
  O=sorted(v,key=lambda m:-S2.get(m,0));a=-100001;z=O[0]
  try:
   for m in O:
    B2,W2,K2=M(B,W,K,d,m);s=-R(B2,W2,K2,1-d,p-1,-100001,-a,1,0 if m[2] else q+1);S2[m]=s
    if s>a:a=s;z=m
    if a>=99900:break
  except X:break
  b=z
  if a>=99900:break
 return L.get(b,legal[0])
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':g=P('/move',{'game':g['game'],'move':c(g['position'],g['legal_moves'])})
