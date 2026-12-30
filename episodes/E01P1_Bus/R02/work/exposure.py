"""One shared midtone response, anchored to the same material colors across setups."""
from common import *
def luma(bgr):
 return float(np.dot(np.array(bgr),[.0722,.7152,.2126]))
goals=dict(seat=[122,74,69],wall=[162,166,171],kface=[190,208,242],sface=[182,199,229],coral=[131,154,226],wine=[53,43,88],leaf=[166,195,155],indigo=[102,65,68])
weights=dict(seat=.8,wall=.55,kface=1.25,sface=1.25,coral=1.,wine=.8,leaf=.4,indigo=.9)
def estimate(swatch):
 rows=[(luma(t)-luma(swatch[k]),weights[k])for k,t in goals.items() if k in swatch]
 if len(rows)<3:return 0.
 # Winsorised robust estimate relative to the design sheet, held across the cut.
 v,w=map(np.asarray,zip(*rows))
 v=np.clip(v,-40,44)
 mid=np.median(v)
 mix=np.average(np.clip(v,mid-12,mid+12),weights=w)
 return round(float(np.clip(mix*.67,-5,18)),2)
def windowed(img,delta):
 x=np.arange(256,dtype='f')/255.
 y=x*255+delta*(np.maximum(0.,np.sin(x*np.pi))**.95)
 values=np.clip(y+.5,0,255).astype('u1')
 return cv.LUT(img,values)
