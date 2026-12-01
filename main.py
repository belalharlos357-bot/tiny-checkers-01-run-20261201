import os,json,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
R=[(i//4,2*(i%4)+(i//4&1)) for i in range(32)]
Q={x:i for i,x in enumerate(R)}
Y=[[] for _ in range(32)];J=[[] for _ in range(32)]
for i,(r,c) in enumerate(R):
 for dr,dc in ((-1,-1),(-1,1),(1,-1),(1,1)):
  if (r+dr,c+dc) in Q:Y[i].append(Q[r+dr,c+dc])
  if (r+2*dr,c+2*dc) in Q:J[i].append((Q[r+dr,c+dc],Q[r+2*dr,c+2*dc],dr))
NM=[chr(97+c)+str(r+1) for r,c in R]
def F(p):return ((p>0)-(p<0))*(abs(p)==1)
def c(b,s,sd,pa,out):
 p=b[s];fw=F(p);an=False
 for ov,ld,dr in J[s]:
  if fw and dr!=fw:continue
  if b[ov] and (b[ov]>0)!=(sd>0) and not b[ld]:
   an=True;q=b[ov];b[ov]=0;b[s]=0;b[ld]=p;pa.append(ld);r=R[ld][0]
   if p*p==1 and r==(7 if p>0 else 0):out.append(tuple(pa))
   else:c(b,ld,sd,pa,out)
   pa.pop();b[ld]=0;b[ov]=q;b[s]=p
 if not an and len(pa)>1:out.append(tuple(pa))
def M(x,y):return Q[(R[x][0]+R[y][0])//2,(R[x][1]+R[y][1])//2]
def g(b,sd):
 cp=[];st=[]
 for s in range(32):
  p=b[s]
  if p and (p>0)==(sd>0):
   c(b,s,sd,[s],cp)
   fw=F(p)
   for t in Y[s]:
    if fw and R[t][0]-R[s][0]!=fw:continue
    if not b[t]:st.append((s,t))
 return (cp,1) if cp else (st,0)
def a(b,m):
 p=b[m[0]];b[m[0]]=0;cs=[]
 for x,y in zip(m,m[1:]):
  if abs(R[x][0]-R[y][0])==2:
   d=M(x,y)
   if b[d]:cs.append((d,b[d]));b[d]=0
 r=R[m[-1]][0];cr=p*p==1 and r==(7 if p>0 else 0)
 b[m[-1]]=(2 if p==1 else -2) if cr else p
 return m,p,cs
def w(b,un):
 m,p,cs=un;b[m[-1]]=0
 for d,q in cs:b[d]=q
 b[m[0]]=p
def e(b,sd):
 s=n=0
 for i,p in enumerate(b):
  if p:n+=1
  r,t=R[i]
  if p==1:s+=100+6*r+(8 if r==0 else 0)
  elif p==-1:s-=100+6*(7-r)+(8 if r==7 else 0)
  elif p:s+=(300+4-abs(t-3.5)-abs(r-3.5))*(1 if p>0 else -1)
 s+=s*(24-n)//32
 return s*sd
N=0;B=3500;A=False
D={}
K=[[0,0]for _ in[0]*200]
H=[[0]*32 for _ in[0]*32]
def v(m,b):
 return abs(b[M(m[0],m[1])])*10 if len(m)>2 or abs(R[m[0]][0]-R[m[1]][0])==2 else 0
def o(ms,b,pl,tm):
 ms.sort(key=lambda m:H[m[0]][m[-1]]+999999*(m==tm)+9000*(K[pl][0]==m)+8000*(K[pl][1]==m)+v(m,b),reverse=True)
def s(b,sd,al,be,pl):
 global N,A
 N+=1
 if N>B:A=True;return 0
 x=e(b,sd)
 if x>=be:return be
 if x>al:al=x
 ms,cp=g(b,sd)
 if not ms:return -100000+pl
 if not cp:return al
 o(ms,b,pl,None)
 for m in ms:
  un=a(b,m);x=-s(b,-sd,-be,-al,pl+1);w(b,un)
  if A:return 0
  if x>al:al=x
  if al>=be:return be
 return al
def f(b,sd,d,al,be,pl):
 global N,A
 N+=1
 if N>B:A=True;return 0
 if d<=0:return s(b,sd,al,be,pl)
 key=(tuple(b),sd);z=D.get(key);tm=None
 if z and z[0]>=d:
  tm=z[3]
  if z[2]==0 or (z[2]==1 and z[1]>=be) or (z[2]==2 and z[1]<=al):return z[1]
 ms,cp=g(b,sd)
 if not ms:return -100000+pl
 o(ms,b,pl,tm)
 bs=-1e9;bm=None;fl=2
 for i,m in enumerate(ms):
  un=a(b,m)
  if i==0:x=-f(b,-sd,d-1,-be,-al,pl+1)
  else:
   x=-f(b,-sd,d-1,-al-1,-al,pl+1)
   if not A and al<x<be:x=-f(b,-sd,d-1,-be,-al,pl+1)
  w(b,un)
  if A:return 0
  if x>bs:bs=x;bm=m
  if x>al:al=x;fl=0
  if al>=be:
   fl=1
   if not cp:
    if K[pl][0]!=m:K[pl][1]=K[pl][0];K[pl][0]=m
    H[m[0]][m[-1]]+=d*d
   break
 D[key]=(d,bs,fl,bm)
 return bs
def t(b,sd,q):
 global N,B,A
 ms,cp=g(b,sd)
 if len(ms)==1:return ms[0]
 B=25000-12500*(q<20)
 N=0;best=ms[0];d=1
 if len(D)>1e5:D.clear()
 while d<41:
  A=False
  ms.sort(key=lambda m:m!=best)
  al=bs=-1e9;bm=None
  for m in ms:
   un=a(b,m);x=-f(b,-sd,d-1,-1e9,-al,1);w(b,un)
   if A:break
   if x>bs:bs=x;bm=m
   if x>al:al=x
  if A or not bm:break
  best=bm;d+=1
 return best
def p(P,o):
 with u.urlopen(U+P,json.dumps(o).encode(),timeout=9) as x:return json.load(x)
def P(z):
 a,sd,q=z.split();b=[0]*32
 for i in range(32):b[i]=(0,1,2,-1,-2)["bBwW".find(a[i])+1]
 return b,1 if sd=='b' else -1,int(q)
while 1:
 try:G=p('/game',{})
 except:break
 if G.get('status')=='done':break
 while G.get('status')=='your_move':
  b,sd,q=P(G['position'])
  try:m=t(b,sd,q)
  except:m=None
  mv=''.join(NM[i] for i in m) if m else None
  lm=G.get('legal_moves')or[]
  if mv not in lm:mv=lm[0] if lm else ''
  try:G=p('/move',{'game':G['game'],'move':mv})
  except:
   try:G=p('/move',{'game':G['game'],'move':lm[0]})
   except:break
