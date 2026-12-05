import json,os,http.client as c,urllib.parse as u
V=u.urlparse(os.environ["MAKEFUN_ENV_URL"])
H=c.HTTPConnection(V.hostname,V.port)
def P(p,b):
 H.request("POST",p,json.dumps(b))
 return json.loads(H.getresponse().read())
R=(1,1,-1,-1);F=(-1,1,-1,1);T=[-1]*128;J=[-1]*128
for q in range(32):
 r=q//4;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+R[d];b=f+F[d]
  if 0<=a<8 and 0<=b<8:
   s=a*4+(b>>1);T[q*4+d]=s
   a+=R[d];b+=F[d]
   if 0<=a<8 and 0<=b<8:J[q*4+d]=a*4+(b>>1)
A=bytes.fromhex("000905090202020103070704070a0a060a0e0e0b1013130f1516161601010100")
B=bytes.fromhex("00060903060c0903060c0f090c120f09090f120c090f0c0603090c0603090600")
S=[0]*6;D=[];TT={};KL=[0]*512;HI=[0]*2048;ND=0;LM=0;AB=0;C=0
def O(t):
 p=t.split();b=w=k=0
 for i,h in enumerate(p[0]):
  if h!='.':
   m=1<<i
   if h in 'bB':b|=m
   else:w|=m
   if h.isupper():k|=m
 S[0],S[1],S[2]=b,w,k;S[3]=p[1]>'b';S[4]=int(p[2])
def M(t):
 p=[(ord(t[i+1])-49)*4+((ord(t[i])-97)>>1) for i in range(0,len(t),2)]
 z=0
 for a,b in zip(p,p[1:]):
  if abs(b-a)>6:
   for d in range(4):
    if J[a*4+d]==b:z|=1<<T[a*4+d]
 return p[0],p[-1],z
def W(q,s,k,a,b,o,e,n,t):
 z=0
 for d in range(a,b+1):
  l=J[q*4+d];m=T[q*4+d]
  if l<0 or o>>l&1 or not e>>m&1:continue
  z=1;v=n|1<<m
  if not k and C>>l&1:t.append((s|l<<5,v))
  else:W(l,s,k,a,b,o&~(1<<m),e&~(1<<m),v,t)
 if not z and n:t.append((s|q<<5,n))
def L(k):return(0,3)if k else(0,1)if S[3]==0 else(2,3)
def G(x):
 global C
 u=S[S[3]];e=S[1-S[3]];o=S[0]|S[1];t=[];C=(0xF0000000,15)[S[3]]
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  k=S[2]>>q&1;a,b=L(k)
  W(q,q,k,a,b,o&~l,e,0,t)
 if t:return t
 if x==1:return t
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  k=S[2]>>q&1;a,b=L(k)
  for d in range(a,b+1):
   v=T[q*4+d]
   if v>=0 and not o>>v&1:
    if x==2:return [1]
    t.append((q|v<<5,0))
 return t
def K(v,c):
 f=v&31;t=v>>5&31;D.append(S[:]);u=S[3]
 S[u]^=1<<f|1<<t;S[1-u]&=~c
 g=S[2]>>f&1;S[2]&=~c
 if g:S[2]^=1<<f|1<<t
 elif (0xF0000000,15)[S[3]]>>t&1:S[2]|=1<<t
 S[4]=0 if c else S[4]+1;S[3]^=1;S[5]+=1
def Z():S[:]=D.pop()
def E():
 m=p=0
 for x in (0,1):
  n=S[x]
  while n:
   l=n&-n;q=l.bit_length()-1;n^=l
   k=S[2]>>q&1;v=130 if k else 100
   w=(B if k else A)[q if x==0 else 31-q]-(6 if k else 1)
   m+=(v,-v)[x];p+=(w,-w)[x]
 s=m+p+int(m*(24-(S[0]|S[1]).bit_count())/96)
 return s if S[3]==0 else -s
def Y(s,p):return s+[p,0,-p][(s>99872)-(s<-99872)+1]
def N(d,a,e,p):
 global ND,AB
 ND+=1
 if LM and ND>=LM:AB=1;return 0
 if S[4]>=40:return 0
 z=max(d,0);y=(S[0],S[1],S[2],S[3],S[4]);t=TT.get(y);V=-1;X=0
 if t:
  s,g,f,V,X=t
  if g>=z:
   s=Y(s,p)
   if f==1 or f==2 and s>=e or f==3 and s<=a:return s
 if d<=0:
  v=G(2)
  if not v:return -100000+p
  if v==[1]:
   if S[5]>=400:return 0
   return E()
  if S[5]>=400:return 0
 else:
  v=G(0)
  if not v:return -100000+p
  if S[5]>=400:return 0
 o=[]
 for w,c in v:
  if w==V and c==X:s=1000000
  elif c:s=10000+100*c.bit_count()
  elif C>>(w>>5&31)&1:s=5000
  elif w==KL[p*2]:s=4000
  elif w==KL[p*2+1]:s=3000
  else:s=min(HI[S[3]*1024+(w&1023)],2000)
  o.append((-s,w,c))
 o.sort();a0=a;be=-100001;bm=o[0][1];bc=o[0][2]
 for _,w,c in o:
  K(w,c);s=-N(d-1,-e,-a,p+1);Z()
  if AB:return 0
  if s>be:be=s;bm=w;bc=c
  if s>a:a=s
  if a>=e:
   if not c:
    if KL[p*2]!=w:KL[p*2+1]=KL[p*2];KL[p*2]=w
    HI[S[3]*1024+(w&1023)]+=d*d+1
   break
 s=Y(be,-p)
 TT[y]=(s,z,1+(be>=e)+(be<=a0)*2,bm,bc)
 return be
def R(o,n):
 global ND,AB,LM
 ND=0;AB=0
 if len(TT)>400000:TT.clear()
 o=sorted(o)
 if len(o)==1:return o[0]
 for d in range(1,65):
  LM=0 if d==1 else n;AB=0;a=-100001;s=[]
  for w,c,t in o:
   K(w,c);x=-N(d-1,-100001,-a,1);Z()
   if AB:break
   s.append((x,w,c,t))
   if x>a:a=x
  if AB:break
  s.sort(key=lambda x:-x[0]);o=[x[1:] for x in s]
 return o[0]
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  O(g["position"]);S[5]=g["plies"];o=[]
  for t in g["legal_moves"]:
   f,e,c=M(t)
   o.append((f|e<<5,c,t))
  n=(S[0]|S[1]).bit_count()
  m=R(o,(20000,28000,20000)[(n>=10)+(n>=18)]) if len(o)>1 else o[0]
  g=P("/move",{"game":g["game"],"move":m[2]})
