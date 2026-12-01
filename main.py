import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 try:
  with u.urlopen(E+p,json.dumps(b).encode())as r:return json.load(r)
 except:pass
S=[-1]*128;J=S[:]
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b;z=x*4+y//2
  if 0<=x<8 and 0<=y<8:S[s*4+d]=z
  x+=a;y+=b;z=x*4+y//2
  if 0<=x<8 and 0<=y<8:J[s*4+d]=z
A=[0,0,2,4,7,11,16,0];BR=[0,8,4,8]+[0]*28
PM=[];PK=[]
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 PM.append(A[r]+3*(2<=r<=5 and 2<=f<=5)-(f%7==0)+BR[s])
 PK.append(3*(min(f,7-f)+min(r,7-r))-6)
V=200;ND=12000;D=[(0,1),(2,3),(0,3)]
TT={};NN=[0];LM=[0];AB=[0];HT=[0]*2048;K1=[0]*256
def G(B,W,Kk,s):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;cr=(15,15<<28)[s==0]
 mv=[];cp=[]
 def jp(q,k,a,z,oc,th,t,st):
  n=0
  for d in range(a,z+1):
   l=J[q*4+d]
   if l<0 or oc>>l&1:continue
   md=S[q*4+d]
   if not th>>md&1:continue
   n=1;t2=t|1<<md
   if not k and cr>>l&1:mv.append(st|l<<5|1024);cp.append(t2)
   else:jp(l,k,a,z,oc&~(1<<md),th&~(1<<md),t2,st)
  if not n and t:mv.append(st|q<<5);cp.append(t)
 x=us
 while x:
  b=x&-x;q=b.bit_length()-1;x^=b;k=Kk>>q&1;a,z=D[2 if k else s]
  jp(q,k,a,z,oc&~(1<<q),th,0,q)
 if mv:return mv,cp
 x=us
 while x:
  b=x&-x;q=b.bit_length()-1;x^=b;k=Kk>>q&1;a,z=D[2 if k else s]
  for d in range(a,z+1):
   t=S[q*4+d]
   if t>=0 and not oc>>t&1:mv.append(q|t<<5|(1024 if not k and cr>>t&1 else 0));cp.append(0)
 return mv,cp
def EV(B,W,Kk,s):
 m=p=n=0
 for b,g in((B,1),(W,-1)):
  while b:
   x=b&-b;q=x.bit_length()-1;b^=x;n+=1;k=Kk>>q&1;z=31-q if g<0 else q
   m+=g*(V if k else 100);p+=g*(PK[z] if k else PM[z])
 t=m+p+m*(24-n)//96
 return t if s==0 else -t
def MK(B,W,Kk,s,m,c):
 fr=m&31;to=m>>5&31;wk=Kk>>fr&1
 if s==0:B=B^1<<fr|1<<to;W&=~c
 else:W=W^1<<fr|1<<to;B&=~c
 Kk&=~c
 if wk:Kk^=1<<fr|1<<to
 elif m&1024:Kk|=1<<to
 return B,W,Kk
def SR(B,W,Kk,s,d,a,b,pl,q,gp):
 NN[0]+=1
 if LM[0] and NN[0]>=LM[0]:AB[0]=1;return 0
 if q>=40:return 0
 mv,cp=G(B,W,Kk,s)
 if not mv:return pl-100000
 if gp>=400:return 0
 if d<=0 and not cp[0]:return EV(B,W,Kk,s)
 if d<0:d=0
 key=(B,W,Kk,s,q);e=TT.get(key);tm,tc=e if e else(-1,0)
 n=len(mv);ks=[0]*n
 for i in range(n):
  m=mv[i];c=cp[i]
  if m==tm and c==tc:ks[i]=6000000
  elif c:ks[i]=5000000+c.bit_count()*4+(c&Kk).bit_count()*2+(m>>10)
  elif m&1024:ks[i]=4000000
  elif m==K1[pl]:ks[i]=3000000
  else:ks[i]=HT[s*1024+(m&1023)]
 O=sorted(range(n),key=ks.__getitem__,reverse=True);be=-100001;bm=mv[O[0]];bc=cp[O[0]]
 for i in O:
  m=mv[i];c=cp[i]
  sc=-SR(*MK(B,W,Kk,s,m,c),s^1,d-1,-b,-a,pl+1,0 if c else q+1,gp+1)
  if AB[0]:return 0
  if sc>be:be=sc;bm=m;bc=c
  if sc>a:a=sc
  if a>=b:
   if not c and not m&1024:
    K1[pl]=m;HT[s*1024+(m&1023)]+=d*d+1
   break
 if len(TT)>250000:TT.clear()
 TT[key]=(bm,bc)
 return be
def RT(B,W,Kk,s,q,gp):
 mv,cp=G(B,W,Kk,s);n=len(mv)
 if n==1:return mv[0],cp[0]
 O=[[0,mv[i],cp[i]]for i in range(n)];be=mv[0];bc=cp[0];NN[0]=0
 for d in range(64):
  LM[0]=0 if d==0 else ND;AB[0]=0;al=-100001
  for r in O:
   r[0]=-SR(*MK(B,W,Kk,s,r[1],r[2]),s^1,d,-100001,-al,1,0 if r[2] else q+1,gp+1)
   if AB[0]:break
   if r[0]>al:al=r[0]
  if AB[0]:break
  O.sort(reverse=True);be,bc=O[0][1],O[0][2]
  if O[0][0]>99872:break
 return be,bc
def PT(lm,fr,to,cp):
 for v in lm:
  p=[(int(v[i+1])-1)*4+(ord(v[i])-97)//2 for i in range(0,len(v),2)]
  if p[0]==fr and p[-1]==to:
   if not cp:return v
   c=0
   for a,b in zip(p,p[1:]):
    c|=1<<S[a*4+{7:0,9:1,-9:2,-7:3}[b-a]]
   if c==cp:return v
 return lm[0]
while True:
 g=P("/game",{})
 if not g or g["status"]=="done":break
 while g["status"]=="your_move":
  po=g["position"];B=W=Kk=0
  for i,ch in enumerate(po[:32]):
   if ch in"bB":B|=1<<i
   elif ch in"wW":W|=1<<i
   if ch.isupper():Kk|=1<<i
  s=po[33]!="b"
  m,c=RT(B,W,Kk,s,int(po[35:]),g["plies"]);n=g["game"]
  mv=PT(g["legal_moves"],m&31,m>>5&31,c)
  g=P("/move",{"game":n,"move":mv})or P("/move",{"game":n,"move":g["legal_moves"][0]})