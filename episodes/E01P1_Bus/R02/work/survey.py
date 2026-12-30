"""Screen-space measurements for dailies. Not a proxy for acting or likeness."""
from common import *
import screen
from functools import lru_cache
small=(640,360)
def yuv(x):
 return cv.resize(x,small,interpolation=cv.INTER_AREA)
@lru_cache(maxsize=18)
def opening(c,j):
 a=cv.imread(str(work/'aperture'/(c+'_%03d.png'%(j if c=='D18' else 0))),0)
 return cv.resize(a,small,interpolation=cv.INTER_AREA)
def matte(c,j):
 a=cv.imread(str(work/'mattes'/c/('%03d.png'%j)),0)
 return cv.resize(a,small,interpolation=cv.INTER_NEAREST)
def greens(x):
 B,G,R=cv.split(x.astype('int16'))
 return ((G>R+2)&(G>B-9)&(G>92)&(G-R>5))|((B>R+12)&(G>R+7)&(B>165)&(G>156))
def lightwin(x,c,j):
 d=(matte(c,j)==92)&greens(x)
 return cv.morphologyEx(d.astype('u1')*255,cv.MORPH_OPEN,np.ones((9,9),'u1'))
def observe(a,b,ma,mb):
 # Pyramidal LK tracks, round-trip gate. Source cadence is 24 fps here.
 roi=cv.erode(ma,np.ones((11,11),'u1'))
 if cv.countNonZero(roi)<1000:return []
 pa=cv.goodFeaturesToTrack(a,95,.003,13,mask=roi,blockSize=5)
 if pa is None:return []
 opts=dict(winSize=(23,23),maxLevel=3,criteria=(3,17,.015),minEigThreshold=1e-5)
 pb,in1,err=cv.calcOpticalFlowPyrLK(a,b,pa,None,**opts)
 pa2,in2,err2=cv.calcOpticalFlowPyrLK(b,a,pb,None,**opts)
 x,y=np.rint(pb[:,0,:]).astype(int).T
 ok=(in1[:,0]>0)&(in2[:,0]>0)&(np.linalg.norm(pa-pa2,axis=2)[:,0]<1.4)&(err[:,0]<19)
 ok&=(x>4)&(y>4)&(x<small[0]-5)&(y<small[1]-5)&(mb[np.clip(y,0,359),np.clip(x,0,639)]>0)
 dis=(pb-pa)[ok,0,:]
 if not len(dis):return []
 use=(np.abs(dis[:,0])>.68)&(np.abs(dis[:,0])<110)&(np.abs(dis[:,1])<np.abs(dis[:,0])*.75+3.)
 return np.round(dis[use,0],2).tolist()
def guardrail(x):
 hsv=cv.cvtColor(x,cv.COLOR_BGR2HSV)
 mask=cv.inRange(hsv,(4,112,115),(24,255,255));mask[:,:int(small[0]*.64)]=0
 mask=cv.morphologyEx(mask,cv.MORPH_CLOSE,np.ones((13,2),'u1'))
 mask=cv.morphologyEx(mask,cv.MORPH_OPEN,np.ones((31,2),'u1'))
 n,ll,st,ct=cv.connectedComponentsWithStats(mask)
 candidates=[]
 for i in range(1,n):
  a,b,w,h,area=st[i]
  if w>54 or h<.25*360 or h<4*w or w<3:continue
  candidates.append((int(h),float(ct[i][0])/640))
 if candidates:return round(max(candidates)[1],4)
def analyze(c,source,a,N=None):
 n=span(c) if N is None else N
 movement=[];poles=[];dx=[];prev=pm=None;green=[];p=[];diff=[]
 for i,x in frames(source,a,a+n):
  j=seq[c]['trim']+i-a
  d=yuv(x);mask=lightwin(d,c,j)
  y=cv.cvtColor(d,cv.COLOR_BGR2GRAY)
  if prev is not None:
   tracks=observe(prev,y,pm,mask)
   movement+=tracks
   dx.append(round(float(np.median(tracks)),2) if tracks else None)
   diff.append(round(float(np.mean(cv.absdiff(y,prev))),2))
  poles.append(guardrail(d))
  prev=y;pm=mask
  if np.count_nonzero(mask)>1400:
   b,g,r=cv.mean(d,mask)[:3]
   green.append([r,g,b])
  p.append([*cv.mean(d)[0:3][::-1],float(y.mean())])
 g=np.array(green)
 pos=[v for v in poles if v!=None]
 left=np.mean(np.array(movement)<0) if movement else None
 out=dict(c=c,n=n,path=Path(source).name,at=a,rgb_y=np.mean(p,axis=0).round(1).tolist(),win_RGB=None if not green else np.median(g,axis=0).round(1).tolist(),tracks=len(movement),left=round(float(left),3) if movement else None,dx_med=round(float(np.median(movement)),2) if movement else None,dx=dx,poles=poles,diff=diff,axial_swing=round(float(np.ptp(pos)),4) if len(pos)>n*.7 else None)
 return out
def go(name):
 for c,a,b in screen.windows(name):
  dest=prod/'survey'/(c+'__'+name+'.json')
  q=analyze(c,screen.path(name),a)
  write(dest,q);print(c,q['win_RGB'],'N',q['tracks'],q['dx_med'],q['left'],q['axial_swing'],flush=True)
if __name__=='__main__':
 for name in sys.argv[1:]:go(name)
