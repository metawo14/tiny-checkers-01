import os,json,urllib.request as u
E=os.environ.get('MAKEFUN_ENV_URL','')
def F(i):return 2*(i%4)+((i//4)&1)
def R(i):return i//4
def sq(f,r):return r*4+f//2 if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
NB=[[] for _ in range(32)]
JP=[[] for _ in range(32)]
for i in range(32):
 f,r=F(i),R(i)
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  k=sq(f+a,r+b)
  if k>=0:NB[i].append((k,b))
  m=sq(f+a,r+b);l=sq(f+2*a,r+2*b)
  if m>=0 and l>=0:JP[i].append((m,l,b))
def cap(b,i,s,t,o):
 p=b[i];c=0
 for m,l,d in JP[i]:
  if b[l]==0 and b[m] and (b[m]>0)!=(s==0) and (abs(p)==2 or (d>0)==(s==0)):
   c=1;n=b[:];n[m]=0;n[i]=0;n[l]=p
   if abs(p)==1 and (R(l)==7 if s==0 else R(l)==0):
    n[l]=2 if s==0 else -2;o.append(t+[l])
   else:cap(n,l,s,t+[l],o)
 if not c and len(t)>1:o.append(t)
def gen(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and (p>0)==(s==0):cap(b,i,s,[i],o)
 if o:return o
 for i,p in enumerate(b):
  if p and (p>0)==(s==0):
   for k,d in NB[i]:
    if b[k]==0 and (abs(p)==2 or (d>0)==(s==0)):o.append([i,k])
 return o
def ap(b,m,s):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(R(z)-R(a))==2:n[sq((F(a)+F(z))//2,(R(a)+R(z))//2)]=0
 n[m[-1]]=p
 if abs(p)==1 and (R(m[-1])==7 if s==0 else R(m[-1])==0):n[m[-1]]=2 if s==0 else -2
 return n
P=[0]*32
for i in range(32):
 f,r=F(i),R(i);P[i]=r*7+(4 if f in(3,4)else 0)+(6 if r==0 else 0)
K=[4 if F(i) in(3,4)else 0 for i in range(32)]
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+P[i]
  elif p==2:t+=300+K[i]
  elif p==-1:t-=100+P[31-i]
  elif p==-2:t-=300+K[i]
 return t
B=30000;N=[0];T={};HI={};KL=[[] for _ in range(64)]
class X(Exception):pass
def cv(b,m):
 v=0
 for y,z in zip(m,m[1:]):
  if abs(R(z)-R(y))==2:v+=abs(b[sq((F(y)+F(z))//2,(R(y)+R(z))//2)])
 return v
def cp(m):return any(abs(z-y)==7 or abs(z-y)==9 for y,z in zip(m,m[1:]))
def qs(b,s,a,e):
 N[0]+=1
 if N[0]>B:raise X
 ms=gen(b,s)
 if not ms:return -100000
 cp2=ms if cp(ms[0]) else []
 if not cp2:
  v=ev(b) if s==0 else -ev(b)
  return v if v<e else e
 v=-10**9
 for m in cp2:
  x=-qs(ap(b,m,s),s^1,-e,-a)
  if x>v:v=x
  if v>a:a=v
  if a>=e:break
 return v
def ab(b,s,d,a,e,y):
 N[0]+=1
 if N[0]>B:raise X
 if d==0:return qs(b,s,a,e)
 k=(tuple(b),s,d)
 if k in T:return T[k]
 ms=gen(b,s)
 if not ms:return -100000
 if cp(ms[0]):ms.sort(key=lambda m:-cv(b,m))
 else:ms.sort(key=lambda m:-(5000 if m in KL[y] else HI.get(m[0]*32+m[1],0)))
 be=-10**9;cut=0;a0=a
 for m in ms:
  v=-ab(ap(b,m,s),s^1,d-1,-e,-a,y+1)
  if v>be:be=v
  if be>a:a=be
  if a>=e:
   if not cp(m):
    KL[y]=[m]+KL[y][:1]
    h=m[0]*32+m[1];HI[h]=HI.get(h,0)+d*d
   cut=1;break
 if not cut and be>a0:T[k]=be
 return be
def sr(b,s,ms):
 if len(ms)==1:return ms[0]
 ms.sort(key=lambda m:-cv(b,m))
 if len(T)>300000:T.clear()
 N[0]=0;best=ms[0]
 try:
  for d in range(1,50):
   a=-10**9;bm=best
   for m in ms:
    v=-ab(ap(b,m,s),s^1,d-1,-10**9,-a,1)
    if v>a:a=v;bm=m
   best=bm
 except X:pass
 return best
def po(p,d):
 q=u.Request(E+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
 return json.load(u.urlopen(q))
def nm(i):return chr(97+F(i))+str(R(i)+1)
def mt(m):return ''.join(map(nm,m))
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
def pb(s):return [M[c] for c in s.split()[0]]
while 1:
 g=po('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  b=pb(g['position']);s=0 if g['position'].split()[1]=='b' else 1
  L=set(g['legal_moves']);ms=[m for m in gen(b,s) if mt(m) in L]
  if not ms:r=g['legal_moves'][0]
  else:
   r=mt(sr(b,s,ms))
   if r not in L:r=g['legal_moves'][0]
  g=po('/move',{'game':g['game'],'move':r})
