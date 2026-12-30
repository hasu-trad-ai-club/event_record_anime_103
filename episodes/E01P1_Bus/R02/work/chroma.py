"""Frozen per-cut statistics of stage materials. All color constraints shared between cuts."""
from common import *
import screen
LOOK=prod/'color'
sz=(384,216)
def regions(x,m):
 b,g,r=cv.split(x)
 h,s,v=cv.split(cv.cvtColor(x,cv.COLOR_BGR2HSV))
 a=(m==255)|(m==181)
 f=(r>185)&(g>118)&(r>b)&(r>g)&(s<82)&(h<16)&(s>15)
 return dict(
  leaf=(m==92)&(g>r)&(g>110)&(h>33)&(h<99)&(s>18),
  seat=(m==41)&(b>51)&(h>101)&(h<=133)&(s>46)&(v<200),
  wall=(m==0)&(v>=56)&(v<223)&(s<47),
  coral=(m==255)&(h<15)&(s>71)&(s<=145)&(v>155),
  wine=a&(r>54)&(r<154)&((h>160)|(h<5))&(s>83),
  indigo=(m==181)&(b>43)&(h>102)&(h<138)&(v<144)&(s>58),
  kface=(m==255)&f,sface=(m==181)&f)
def chart(c,name,src,offset,n):
 digest=sha(src)
 dst=LOOK/f'{c}__{name}_{offset}.json'
 if dst.exists():
  d=read(dst)
  if d['take']==digest and d['n']==n and d['code']==sha(Path(__file__)):return d['palette']
 hist={};cnt=0
 for i,x in frames(src,offset,offset+n):
  if (i-offset)%7!=2:continue
  j=i-offset+seq[c]['trim']
  colors=cv.resize(x,sz,interpolation=cv.INTER_AREA)
  matt=cv.resize(cv.imread(str(work/'mattes'/c/('%03d.png'%j)),0),sz,interpolation=cv.INTER_NEAREST)
  for k,t in regions(colors,matt).items():
   if np.count_nonzero(t)<40:continue
   bins=hist.setdefault(k,np.zeros((3,256),'i8'))
   for ix,z in enumerate(cv.split(colors)):bins[ix]+=np.bincount(z[t],minlength=256)
  cnt+=1
 measurements={}
 for k,h in hist.items():
  samples=int(h[0].sum())
  if samples<max(cnt*85,390):continue
  mids=[np.searchsorted(z.cumsum(),samples*.5) for z in h]
  measurements[k]=list(map(int,mids))
 write(dst,dict(take=digest,n=n,code=sha(Path(__file__)),palette=measurements))
 return measurements
def samples(names):
 for u in names:
  for c,a,b in screen.windows(u):
   q=chart(c,u,screen.path(u),a,b-a)
   print(c,' '.join(k+','.join(map(str,y)) for k,y in q.items()),flush=True)
if __name__=='__main__':samples(sys.argv[1:])
