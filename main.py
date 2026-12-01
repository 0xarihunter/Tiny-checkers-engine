import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F=lambda s:chr(97+((s%4)*2+(s//4)%2))+str(s//4+1)
ST=[[] for _ in range(32)]
JM=[[] for _ in range(32)]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8 and b%2==a%2:
   t=a*4+b//2;ST[s].append((t,dr))
   c,d=r+2*dr,f+2*df
   if 0<=c<8 and 0<=d<8:JM[s].append((t,c*4+d//2,dr))
PM=[0]*32;PK=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;v=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 PM[s]=v;PK[s]=3*(min(f,7-f)+min(r,7-r))-6
BUD=10000;NN=0;TT={};KL=[None]*64
class A(Exception):pass
def jp(s,k,ds,oc,th,cap,pa,out,sd):
 an=False
 for md,ld,dr in JM[s]:
  if dr not in ds or not th>>md&1 or oc>>ld&1:continue
  an=True;c=cap|1<<md
  if not k and(ld>27 if sd==0 else ld<4):out.append((pa+(ld,),c))
  else:jp(ld,k,ds,oc&~(1<<md)&~(1<<s),th&~(1<<md),c,pa+(ld,),out,sd)
 if not an and cap:out.append((pa,cap))
def gen(bm,bk,wm,wk,sd):
 us=(bm|bk) if sd==0 else(wm|wk);uk=bk if sd==0 else wk
 th=(wm|wk) if sd==0 else(bm|bk);oc=bm|bk|wm|wk;out=[]
 m=us
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;k=uk>>s&1
  ds=(1,-1) if k else((1,) if sd==0 else(-1,))
  jp(s,k,ds,oc&~b,th,0,(s,),out,sd)
 if out:return out
 m=us
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;k=uk>>s&1
  ds=(1,-1) if k else((1,) if sd==0 else(-1,))
  for t,dr in ST[s]:
   if dr in ds and not oc>>t&1:out.append(((s,t),0))
 return out
def ap(bm,bk,wm,wk,sd,pa,cap):
 f=pa[0];t=pa[-1];bf=1<<f
 if sd==0:
  k=bk>>f&1;bm&=~bf;bk&=~bf
  if k or t>27:bk|=1<<t
  else:bm|=1<<t
  wm&=~cap;wk&=~cap
 else:
  k=wk>>f&1;wm&=~bf;wk&=~bf
  if k or t<4:wk|=1<<t
  else:wm|=1<<t
  bm&=~cap;bk&=~cap
 return bm,bk,wm,wk
def ev(bm,bk,wm,wk):
 n=(bm|bk|wm|wk).bit_count();kv=150+(24-n)*4;s=0;mt=0
 for mk,sg,tb,v0 in((bm,1,PM,100),(bk,1,PK,0),(wm,-1,PM,100),(wk,-1,PK,0)):
  m=mk;v=v0 or kv
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b;s+=sg*(v+tb[q if sg>0 else 31-q]);mt+=sg*v
 return s+mt*(24-n)//96
def sr(bm,bk,wm,wk,sd,d,a,b,pl):
 global NN;NN+=1
 if NN>BUD:raise A
 mv=gen(bm,bk,wm,wk,sd)
 if not mv:return-100000+pl
 key=(bm,bk,wm,wk,sd);e=TT.get(key)
 if e and e[0]>=d:return e[1]
 if d<=0:
  cp=[x for x in mv if x[1]]
  if not cp:return ev(bm,bk,wm,wk) if sd==0 else-ev(bm,bk,wm,wk)
  mv=cp
 if mv[0][1]:mv.sort(key=lambda x:-x[1].bit_count())
 k=KL[pl&63]
 if k in mv:mv.remove(k);mv.insert(0,k)
 if e and e[2] in mv:mv.remove(e[2]);mv.insert(0,e[2])
 o=a;best=-1000000;bmv=None
 for pa,cap in mv:
  nb,nk,nw,nkw=ap(bm,bk,wm,wk,sd,pa,cap)
  v=-sr(nb,nk,nw,nkw,1-sd,d-1,-b,-a,pl+1)
  if v>best:best=v;bmv=(pa,cap)
  if best>a:a=best
  if a>=b:KL[pl&63]=(pa,cap);break
 if a<b and best>o:TT[key]=(d,best,bmv)
 return best
def choose(pos,legal):
 bm=bk=wm=wk=0;p=pos.split()
 for i,ch in enumerate(p[0]):
  if ch=='b':bm|=1<<i
  elif ch=='B':bk|=1<<i
  elif ch=='w':wm|=1<<i
  elif ch=='W':wk|=1<<i
 sd=0 if p[1]=='b' else 1
 mv=gen(bm,bk,wm,wk,sd)
 if not mv:return legal[0]
 if len(mv)==1:return''.join(F(x) for x in mv[0][0])
 best=mv[0]
 for d in range(1,15):
  global NN;NN=0
  try:
   res=[]
   for pa,cap in mv:
    nb,nk,nw,nkw=ap(bm,bk,wm,wk,sd,pa,cap)
    res.append((-sr(nb,nk,nw,nkw,1-sd,d-1,-1000000,1000000,1),(pa,cap)))
   res.sort(key=lambda x:-x[0]);best=res[0][1];mv=[x[1] for x in res]
  except A:break
 s=''.join(F(x) for x in best[0])
 return s if s in legal else legal[0]
def post(p,bo):
 r=urllib.request.Request(U+p,data=json.dumps(bo).encode())
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(e)
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
  print(g['game'],g['outcome'],file=sys.stderr)
 print(g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
