import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
S=[[-1]*4 for _ in range(32)];J=[r[:] for r in S]
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d in range(4):
  a=1-d//2*2;e=d%2*2-1
  for k,T in((1,S),(2,J)):
   x=r+a*k;y=f+e*k
   if 0<=x<8 and 0<=y<8:T[q][d]=x*4+y//2
P=[0]*32;K=[0]*32
for q in range(32):
 r=q//4;f=q%4*2+r%2;P[q]=r*7+(8 if q<4 else 0)+(4 if f in(3,4) else 0);K[q]=6 if 2<=f<=5 and 2<=r<=5 else 0
N=0;LIM=20000;TT={}
KL=[[0,0] for _ in range(64)];HS=[0]*2048
class D(Exception):pass
MP=dict(zip(".bBwW",range(5)))
def ds(p,s):return range(4) if p==s+1 else range(s-1,s+1)
def jn(b,q,s,pa,cp,ou):
 p=b[q];f=0
 for d in ds(p,s):
  m=S[q][d];t=J[q][d]
  if t>=0 and b[m] and b[m]//3!=s//3 and b[t]==0:
   f=1;v=b[m];b[q]=0;b[m]=0;b[t]=p
   if p==s and t//4==7-7*(s==3):b[t]=s+1;ou.append((pa+(t,),cp+((m,v),)))
   else:jn(b,t,s,pa+(t,),cp+((m,v),),ou)
   b[t]=0;b[m]=v;b[q]=p
 if not f and cp:ou.append((pa,cp))
def gn(b,s):
 c=[];m=[]
 for q,p in enumerate(b):
  if s<=p<s+2:
   jn(b,q,s,(q,),(),c)
   for d in ds(p,s):
    t=S[q][d]
    if t>=0 and b[t]==0:m.append(((q,t),()))
 return c or m
def ev(b,s):
 t=0
 for q,p in enumerate(b):
  if p==1:t+=100+P[q]
  elif p==2:t+=175+K[q]
  elif p==3:t-=100+P[31-q]
  elif p==4:t-=175+K[31-q]
 return t*(2-s)
def do(b,m,s):
 pa,cp=m;p=b[pa[0]];b[pa[0]]=0
 for q,v in cp:b[q]=0
 b[pa[-1]]=s+1 if p==s and pa[-1]//4==7-7*(s==3) else p
 return p
def un(b,m,s,p):
 pa,cp=m;b[pa[-1]]=0;b[pa[0]]=p
 for q,v in cp:b[q]=v
def os(b,s,tm,pl,m):
 pa,cp=m;v=0
 if m==tm:v+=999999
 for _,c in cp:v+=200 if c%2==0 else 100
 if b[pa[0]]==s and pa[-1]//4==7-7*(s==3):v+=60
 k=pa[0]*32+pa[-1]
 if k in KL[pl]:v+=500
 return v+HS[(1024 if s==3 else 0)+k]
def ab(b,s,dep,a,be,pl,q):
 global N
 N+=1
 if N>LIM:raise D
 if q>=40:return 0
 ms=gn(b,s)
 if not ms:return -99999+pl
 cp=bool(ms[0][1])
 if dep<=0 and not cp:return ev(b,s)
 key=(bytes(b),s,q);e=TT.get(key);tm=None
 if e:
  tm=e[3];v=e[2]-(pl if e[2]>90000 else -pl if e[2]<-90000 else 0)
  if e[0]>=dep:
   if e[1]==0:return v
   if e[1]==1 and v>=be:return v
   if e[1]==2 and v<=a:return v
   if e[1]==1:a=max(a,v)
   elif e[1]==2:be=min(be,v)
   if a>=be:return v
 ms.sort(key=lambda m:os(b,s,tm,pl,m),reverse=True)
 bv=-999999;bm=ms[0];oa=a
 for m in ms:
  pa,cp=m;p=do(b,m,s);q2=0 if cp else q+1
  try:v=0 if q2>=40 else -ab(b,4-s,dep-1,-be,-a,pl+1,q2)
  finally:un(b,m,s,p)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:
   if not cp:
    k=pa[0]*32+pa[-1]
    if KL[pl][0]!=k:KL[pl][1]=KL[pl][0];KL[pl][0]=k
    HS[(1024 if s==3 else 0)+k]+=dep*dep
   break
 fl=1 if bv>=be else 2 if bv<=oa else 0
 if len(TT)>3e5:TT.clear()
 TT[key]=(dep,fl,bv+(pl if bv>90000 else -pl if bv<-90000 else 0),bm)
 return bv
def st(m):
 return "".join("%c%d"%(97+q%4*2+q//4%2,q//4+1) for q in m[0])
def rt(b,s,legal,q0):
 ms=gn(b,s)
 if len(ms)==1:return [st(ms[0])]
 od=sorted(ms,key=lambda m:os(b,s,None,0,m),reverse=True)
 for dep in range(1,20):
  try:
   sc=[];a=-999999
   for m in od:
    p=do(b,m,s);q2=0 if m[1] else q0+1
    try:v=0 if q2>=40 else -ab(b,4-s,dep-1,-999999,-a,1,q2)
    finally:un(b,m,s,p)
    sc.append((v,m))
    if v>a:a=v
   sc.sort(reverse=True);od=[m for _,m in sc]
   if sc[0][0]>90000:break
  except D:break
 o=[st(m) for m in od]
 return [t for t in o if t in legal]+[t for t in legal if t not in o]
def post(p,dy):
 try:
  with u.urlopen(u.Request(U+p,data=json.dumps(dy).encode())) as x:return json.load(x)
 except u.HTTPError:return{"status":"http"}
def main():
 global N,LIM
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   f=g["position"].split();b=[MP[c] for c in f[0]];s=1+(f[1]=="w")*2;q0=int(f[2])
   ms=gn(b,s)
   if len(ms)==1:cs=[st(ms[0])]
   else:N=0;LIM=30000 if sum(map(bool,b))<11 else 20000;cs=rt(b,s,g["legal_moves"],q0)
   g2={"status":"http"}
   for c in cs:
    g2=post("/move",{"game":g["game"],"move":c})
    if g2.get("status")!="http":break
   g=g2
  print("game",g.get("game"),g.get("outcome"),g.get("reason"))
 print("done",g["wins"],g["draws"],g["losses"])
main()
