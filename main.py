import json,os,sys,urllib.request as u
L=os.environ.get("MAKEFUN_ENV_URL")
S,J=[[] for _ in range(32)],[[] for _ in range(32)]
for q in range(32):
 r,f=q>>2,(q&3)*2+(q>>2)%2
 for dr,df in[(1,-1),(1,1),(-1,-1),(-1,1)]:
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   S[q].append(r1*4+(f1>>1));r2,f2=r1+dr,f1+df
   if 0<=r2<8 and 0<=f2<8:J[q].append((r1*4+(f1>>1),r2*4+(f2>>1)))
   else:J[q].append(None)
  else:S[q].append(None);J[q].append(None)
def P(p,b):
 if not L:return None
 req=u.Request(L+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(req) as r:return json.load(r)
def G(b,us):
 js=[]
 def f_j(q,p,pt,cs):
  ay=0;ds=[0,1,2,3]if(p&3)==2 else([0,1]if(p>>2)==0 else[2,3])
  for d in ds:
   rs=J[q][d]
   if rs:
    m,to=rs
    if b[m]and(b[m]>>2)!=(p>>2)and not b[to]and m not in cs:
     ay=1
     if(p&3)==1 and((us==0 and to>=28)or(us==1 and to<4)):js.append((pt+[to],cs|{m},1))
     else:f_j(to,p,pt+[to],cs|{m})
  if not ay and cs:js.append((pt,cs,0))
 for i in range(32):
  if b[i]and(b[i]>>2)==us:f_j(i,b[i],[i],set())
 if js:return js
 ss=[]
 for i in range(32):
  p=b[i]
  if p and(p>>2)==us:
   ds=[0,1,2,3]if(p&3)==2 else([0,1]if(p>>2)==0 else[2,3])
   for d in ds:
    to=S[i][d]
    if to is not None and not b[to]:ss.append(([i,to],set(),(p&3)==1 and((us==0 and to>=28)or(us==1 and to<4))))
 return ss
def E(b,us):
 s=0;m1=m2=0
 for i in range(32):
  p=b[i]
  if not p:continue
  c,r,f=p>>2,i>>2,(i&3)*2+(i>>2)%2;v=100 if(p&3)==1 else 300
  if c==0:v+=[0,0,2,4,7,11,16,0][r];m1+=1
  else:v+=[0,0,2,4,7,11,16,0][7-r];m2+=1
  if(p&3)==2:d=min(f,7-f)+min(r,7-r);v+=3*d-6
  s+=v if c==0 else -v
 return (s*(m1+m2))//16 if us==0 else -(s*(m1+m2))//16
T,KLR,N,B={},{},0,20000
def Q(b,us,a,bt):
 global N;N+=1;v=E(b,us)
 if v>=bt:return v
 a=max(a,v);js=[m for m in G(b,us)if m[1]]
 for m,cs,cr in js:
  if N>=B:break
  nb=b[:]
  for i in range(len(m)-1):nb[m[i+1]],nb[m[i]]=nb[m[i]],0
  for c in cs:nb[c]=0
  if cr:nb[m[-1]]=(us<<2)|2
  s=-Q(nb,1-us,-bt,-a)
  a=max(a,s)
  if a>=bt:break
 return a
def K(b,us,d,a,bt,p):
 global N;N+=1;st=(tuple(b),us)
 if st in T:
  td,ts,tf,tm=T[st]
  if td>=d:
   if tf==0:return ts
   if tf==1 and ts<=a:return ts
   if tf==2 and ts>=bt:return ts
 if d<=0:return Q(b,us,a,bt)
 mvs=G(b,us)
 if not mvs:return-10000+p
 klrs=KLR.get(st,[])
 mvs.sort(key=lambda x:(x[0] in klrs,len(x[1]),x[2]),reverse=True)
 bs,bm,a0=-11000,None,a
 for m,cs,cr in mvs:
  if N>=B:break
  nb=b[:]
  for i in range(len(m)-1):nb[m[i+1]],nb[m[i]]=nb[m[i]],0
  for c in cs:nb[c]=0
  if cr:nb[m[-1]]=(us<<2)|2
  s=-K(nb,1-us,d-1,-bt,-a,p+1)
  if N>=B:break
  if s>bs:
   bs,bm=s,m
   if not cs and st not in KLR:KLR[st]=[m]
   elif not cs and m not in KLR[st]:KLR[st]=[m]+KLR[st][:1]
  a=max(a,s)
  if a>=bt:break
 if N<B:
  f=0 if bs>a0 and bs<bt else(1 if bs<=a0 else 2)
  T[st]=(d,bs,f,bm)
 return bs
def C(pos,lgl):
 global N,T,KLR;sqs,sd,_=pos.split();b=[".bB..wW".find(c)for c in sqs];us=0 if sd=="b" else 1;bm=None
 N=0;T={};KLR={}
 for d in range(1,20):
  if N>=B:break
  sc=K(b,us,d,-11000,11000,0);st=(tuple(b),us)
  if st in T and T[st][3]:bm=T[st][3]
  if N>=B or abs(sc)>9000:break
 if not bm:return lgl[0]
 r="".join("abcdefgh"[(q&3)*2+(q>>2)%2]+str((q>>2)+1)for q in bm)
 return r if r in lgl else lgl[0]
if __name__=="__main__":
 while 1:
  g=P("/game",{})
  if not g or g["status"]=="done":break
  while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
