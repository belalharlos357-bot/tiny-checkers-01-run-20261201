import json,os,urllib.request as u
M=100000;A=(0,0,2,4,7,11,16,0);N=3500;D=12
S=[-1]*128;J=S[:]
for q in range(32):
 r,f=q//4,(q&3)*2+((q//4)&1)
 for d,(a,c) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  v,w=r+a,f+c
  if 0<=v<8 and 0<=w<8:S[q*4+d]=v*4+(w>>1)
  v,w=r+2*a,f+2*c
  if 0<=v<8 and 0<=w<8:J[q*4+d]=v*4+(w>>1)
V={p:[0]*32 for p in(1,2,-1,-2)}
for q in range(32):
 r=q//4;f=(q&3)*2+(r&1);m=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0);k=3*(min(f,7-f)+min(r,7-r))-6
 V[1][q]=100+m;V[2][q]=300+k;V[-1][31-q]=-(100+m);V[-2][31-q]=-(300+k)
b=[0]*32;nd=0;lm=0;ab=False;tt={};kl=[[0,0] for _ in range(64)];hi=[0]*2048
def jp(q,pc,sd,pa,cp,cv,ds,o):
 aj=False;mn=pc*pc==1
 for d in ds:
  l=J[q*4+d]
  if l<0 or b[l]:continue
  md=S[q*4+d];m=b[md]
  if not m or (m>0)==(sd>0):continue
  aj=True;r=l//4;cr=mn and r==7*(sd>0);b[md]=0;nv=cv+(300 if m==2 or m==-2 else 100)
  if cr:o.append((pa+(l,),cp|(1<<md),True,nv))
  else:jp(l,pc,sd,pa+(l,),cp|(1<<md),nv,ds,o)
  b[md]=m
 if not aj and cp:o.append((pa,cp,False,cv))
def gn(sd):
 o=[];cq=[]
 for q in range(32):
  p=b[q]
  if not p or (p>0)!=(sd>0):continue
  ds=(0,1,2,3) if p*p==4 else((0,1) if sd>0 else(2,3))
  for d in ds:
   l=J[q*4+d]
   if l>=0 and not b[l]:
    m=b[S[q*4+d]]
    if m and (m>0)!=(sd>0):cq.append((q,p,ds));break
  else:
   for d in ds:
    t=S[q*4+d]
    if t>=0 and not b[t]:
     r=t//4;cr=p*p==1 and r==7*(sd>0);o.append(((q,t),0,cr,0))
 if cq:
  o=[]
  for q,p,ds in cq:b[q]=0;jp(q,p,sd,(q,),0,0,ds,o);b[q]=p
 return o
def ev(sd):
 ps=0
 for q in range(32):
  p=b[q]
  if p:ps+=V[p][q]
 return ps if sd>0 else-ps
def dm(mv,sd):
 pa,cp,cr,_=mv;fr,to=pa[0],pa[-1];pc=b[fr];m=cp;tk=[]
 while m:
  bit=m&-m;q=bit.bit_length()-1;v=b[q];tk.append((q,v));b[q]=0;m^=bit
 b[fr]=0;pl=(2 if sd>0 else-2) if cr else pc;b[to]=pl
 return(mv,tk,pc)
def ub(u):
 mv,tk,pc=u;fr,to=mv[0][0],mv[0][-1];b[to]=0;b[fr]=pc
 for q,v in tk:b[q]=v
def se(sd,dep,al,be,ply,qu):
 global nd,ab
 nd+=1
 if nd>=lm:ab=True;return 0
 if qu>=40:return 0
 mvs=gn(sd)
 if not mvs:return-M+ply
 cp=mvs[0][1]!=0
 if dep<=0 and not cp:return ev(sd)
 key=(hash(tuple(b)),sd,qu);tm=None;e=tt.get(key)
 if e and e[0]>=dep:
  s,fl,mv=e[1],e[2],e[3];sc=s-ply if s>M-1000 else(s+ply if s<-M+1000 else s)
  if fl==1 or(fl==2 and sc>=be)or(fl==3 and sc<=al):return sc
  tm=mv
 k=kl[ply];hf=0 if sd>0 else 1024
 mvs.sort(key=lambda mv:(1<<30) if mv==tm else((1<<28)+mv[3]+(200 if mv[2] else 0)) if mv[1] else((1<<27) if mv[2] else(1<<26) if mv==k[0] or mv==k[1] else hi[hf+mv[0][0]*32+mv[0][-1]]),reverse=True)
 best=-M-1;bm=mvs[0];a0=al
 for i,mv in enumerate(mvs):
  u=dm(mv,sd);nq=0 if mv[1] else qu+1
  if i==0:sc=-se(-sd,dep-1,-be,-al,ply+1,nq)
  else:
   sc=-se(-sd,dep-1,-al-1,-al,ply+1,nq)
   if not ab and al<sc<be:sc=-se(-sd,dep-1,-be,-al,ply+1,nq)
  ub(u)
  if ab:return 0
  if sc>best:best=sc;bm=mv
  if sc>al:al=sc
  if al>=be:
   if not mv[1] and not mv[2]:
    k=kl[ply]
    if k[0]!=mv:k[1]=k[0];k[0]=mv
    hi[(0 if sd>0 else 1024)+mv[0][0]*32+mv[0][-1]]+=dep*dep+1
   break
 st=best+ply if best>M-1000 else(best-ply if best<-M+1000 else best)
 fl=3 if best<=a0 else(2 if best>=be else 1)
 tt[key]=(dep,st,fl,bm)
 return best
def rt(sd,qu):
 global nd,lm,ab
 mvs=gn(sd)
 if len(mvs)==1:return mvs[0]
 bud=N//2 if qu>=20 else N;bm=mvs[0]
 for d in range(1,D+1):
  nd=0;lm=bud if d>1 else 10**9;ab=False;al=-M-1;scd=[]
  for mv in mvs:
   u=dm(mv,sd);nq=0 if mv[1] else qu+1;sc=-se(-sd,d-1,-M-1,-al,1,nq);ub(u)
   if ab:break
   scd.append((sc,mv))
   if sc>al:al=sc
  if ab:break
  scd.sort(key=lambda x:-x[0]);bm=scd[0][1];mvs=[mv for _,mv in scd]
 return bm
def po(pa,bo):
 return json.load(u.urlopen(os.environ["MAKEFUN_ENV_URL"]+pa,json.dumps(bo).encode()))
def main():
 global b
 while True:
  g=po("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   ps=g["position"].split();b=[(0,1,2,-1,-2)[".bBwW".index(c)] for c in ps[0]]
   mv=rt(1 if ps[1]=="b" else-1,int(ps[2]))
   g=po("/move",{"game":g["game"],"move":"".join("abcdefgh"[(s&3)*2+((s//4)&1)]+str(s//4+1) for s in mv[0])})
main()
