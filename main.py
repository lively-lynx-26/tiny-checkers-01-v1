# aden-20261201
import json as J,os,urllib.request as U
V=os.environ["MAKEFUN_ENV_URL"]
EV=0x0f0f0f0f;OD=EV<<4;F0=0x01010101;F7=F0<<7;CN=0x66000;M=0xffffffff;Z=10**9
def a(x):return((x&EV)<<4|(x&OD&~F7)<<5)&M
def b(x):return((x&EV&~F0)<<3|(x&OD)<<4)&M
def c(x):return(x&EV)>>4|(x&OD&~F7)>>3
def d(x):return(x&EV&~F0)>>5|(x&OD)>>4
S=(a,b,c,d);I=(d,c,b,a)
def bt(x):
 while x:yield(x&-x).bit_length()-1;x&=x-1
def gen(B,K,W,Q,s):
 if s:om,ok,em,ek,fd,fr=W,Q,B,K,(2,3),0
 else:om,ok,em,ek,fd,fr=B,K,W,Q,(0,1),7
 def jp(p,mn,kg,en,ek,kgf,pth,cps):
  r=[]
  for z in fd if not kgf else range(4):
   o=S[z](1<<p)&(en|ek)
   for j in bt(o):
    l=S[z](1<<j)
    if l and l&(mn|kg|en|ek)==0:
     q=l.bit_length()-1;cr=not kgf and q>>2==fr
     nm,nk=(mn,kg^(1<<p)|l)if kgf else(mn^(1<<p)|l,kg)
     e2=en^((en>>j)&1)<<j
     k2=ek^((ek>>j)&1)<<j
     if cr:r.append((pth+(q,),cps|(1<<j),1,kgf))
     else:
      u=jp(q,nm,nk,e2,k2,kgf,pth+(q,),cps|(1<<j))
      r+=u if u else[(pth+(q,),cps|(1<<j),0,kgf)]
  return r
 cp=[]
 for p in bt(om|ok):cp+=jp(p,om,ok,em,ek,(ok>>p)&1,(p,),0)
 if cp:return cp
 mv=[];E=~(B|K|W|Q)&M
 for P,D,G in((om,fd,0),(ok,range(4),1)):
  for z in D:
   t=S[z](P)&E
   for q in bt(t):mv.append(((I[z](1<<q).bit_length()-1,q),0,0 if G else q>>2==fr,G))
 return mv
def ap(B,K,W,Q,s,m):
 p,c,cr,kg=m;A=[B,K,W,Q];o=2*s
 A[o+1 if kg else o]^=1<<p[0]
 A[o+1 if cr or kg else o]|=1<<p[-1]
 A[2-o]&=~c;A[3-o]&=~c
 return A
def ev(B,K,W,Q):
 v=100*(B.bit_count()-W.bit_count())+170*(K.bit_count()-Q.bit_count())
 x=15;z=0
 for r in range(8):
  z+=r*(B&x).bit_count()+(7-r)*(W&x).bit_count();x<<=4
 return v+6*z+6*((B&15).bit_count()+(W>>28).bit_count())+5*((K&CN).bit_count()-(Q&CN).bit_count())
T={};H={};N=[0];LM=[9000]
X=Exception
def k():
 N[0]+=1
 if N[0]>=LM[0]:raise X
def qs(B,K,W,Q,s,al,be,pl,nc):
 k()
 ms=gen(B,K,W,Q,s)
 if not ms:return-Z+pl
 v=ev(B,K,W,Q);v=-v if s else v;v+=8
 if v>=be:return be
 if v>al:al=v
 if pl>24 or not ms[0][1]:return al
 for m in ms:
  v=-qs(*ap(B,K,W,Q,s,m),1-s,-be,-al,pl+1,0 if m[1] else nc+1)
  if v>al:al=v
  if al>=be:return be
 return al
def sr(B,K,W,Q,s,d,al,be,pl,nc):
 k()
 if nc//40:return 0
 if d<=0:return qs(B,K,W,Q,s,al,be,pl,nc)
 y=(B,K,W,Q,s,nc if nc>27 else 0);e=T.get(y)
 if e and e[0]>=d:
  _,v,f,bm=e
  if f==0:return v
  if f==1 and v>=be:return v
  if f==2 and v<=al:return v
 ms=gen(B,K,W,Q,s)
 if not ms:return-Z+pl
 oa=al;bv=-Z;bs=ms[0]
 ms.sort(key=lambda m:(0 if e and m==e[3]else 1,-m[1].bit_count(),-H.get(m[0],0)))
 for i,m in enumerate(ms):
  n2=0 if m[1] else nc+1
  q=d-1-(i>2 and d>2 and m[1]==m[2]==0)
  if i:v=-sr(*ap(B,K,W,Q,s,m),1-s,q,-al-1,-al,pl+1,n2)
  else:v=-sr(*ap(B,K,W,Q,s,m),1-s,d-1,-be,-al,pl+1,n2)
  if al<v<be:v=-sr(*ap(B,K,W,Q,s,m),1-s,d-1,-be,-al,pl+1,n2)
  if v>bv:bv=v;bs=m
  if v>al:al=v
  if al>=be:
   H[m[0]]=H.get(m[0],0)+d*d;break
 f=1 if bv>=be else 2 if bv<=oa else 0
 if len(T)>2e5:T.clear()
 T[y]=(d,bv,f,bs)
 return bv
def rt(B,K,W,Q,s,nc):
 ms=gen(B,K,W,Q,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 best=ms[0];bd=1
 while bd<=12:
  N[0]=0
  try:
   ms.sort(key=lambda m:m!=best)
   bv=al=-Z
   for m in ms:
    v=-sr(*ap(B,K,W,Q,s,m),1-s,bd-1,-Z,-al,1,0 if m[1] else nc+1)
    if v>bv:bv=v;best=m
    if v>al:al=v
   bd+=1
  except X:break
 return best
def chs(pos,legal):
 t=pos.split();s=t[1]=='w';B=K=W=Q=0
 for i,c in enumerate(t[0]):
  if c=='b':B|=1<<i
  elif c=='B':K|=1<<i
  elif c=='w':W|=1<<i
  elif c=='W':Q|=1<<i
 if len(legal)==1:return legal[0]
 m=rt(B,K,W,Q,s,int(t[2]))
 if m is None:return legal[0]
 r=''.join('abcdefgh'[(p&3)*2+((p>>2)&1)]+str((p>>2)+1)for p in m[0])
 return r if r in legal else legal[0]
def post(p,b):
 q=U.Request(V+p,data=J.dumps(b).encode())
 try:
  with U.urlopen(q)as r:return J.load(r)
 except Exception:return None
while 1:
 g=post("/game",{})
 if not g or g["status"]=="done":break
 n=g["game"]
 while g["status"]=="your_move":
  h=post("/move",{"game":n,"move":chs(g["position"],g["legal_moves"])})
  if h is None:h=post("/move",{"game":n,"move":g["legal_moves"][0]})
  if h is None:break
  g=h
