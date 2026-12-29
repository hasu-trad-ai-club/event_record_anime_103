"""Camera-independent material balance and low-frequency light from the actual 3D stage.
No face detector or lip landmark feeds the color pipeline."""
from common import *
from functools import lru_cache
def ramp(a,b,x):
 t=np.clip((x-a)/(b-a),0.,1.)
 return t*t*(3.-2.*t)
def rgb(b,g,r):return np.asarray((b,g,r),'f')
def bgr(z):return z[:,:,None]
@lru_cache(maxsize=2)
def data(c):
 return np.load(work/'lighting'/f'{c}.npy',mmap_mode='r')
def illumination(c,j):
 # Slight temporal and broad optical diffusion on this light pass alone.
 layers=data(c);v=np.clip(np.arange(j-2,j+3),0,len(layers)-1)
 a=layers[v].astype('f')
 img=(a[0]+a[4]+2.*(a[1]+a[3])+3.*a[2])*(1./(9*255.))
 return cv.GaussianBlur(img,(0,0),4.5)
def balance(x,c,j,swatch,lights=False):
 # One global set of exposure and material targets; statistics are frozen for the entire cut.
 w,h=x.shape[1],x.shape[0];sz=(512,288)
 y=cv.resize(x,sz,interpolation=cv.INTER_AREA)
 b,g,r=cv.split(y.astype('f'))
 h0,s,v=cv.split(cv.cvtColor(y,cv.COLOR_BGR2HSV).astype('f'))
 ids=cv.resize(cv.imread(str(work/'mattes'/c/('%03d.png'%j)),0),(256,144),interpolation=cv.INTER_NEAREST)
 def scope(t):return cv.resize(cv.GaussianBlur(t.astype('f'),(0,0),5.2),sz)
 actor=scope(ids>150);room=scope(ids==0);bench=scope(ids==41)
 def corr(k,t,gain,low,high):
  base=np.array(swatch.get(k,t),dtype='f');target=np.array(t,dtype='f')
  return np.clip(gain*(target-base),low,high)
 # Seat bounces skylight into the underside of the faces and the cool uniform shadows.
 blue=ramp(10,28,b-r)*ramp(6,27,b-g)*ramp(26,64,b)*(1-ramp(134,196,g))
 iron=(1-ramp(18,56,s))*ramp(28,80,v)*(1-ramp(154,217,v))
 eff=blue*(.16+.84*bench)
 delta=bgr(eff)*corr('seat',(124,83,74),.57,-9.,27.)
 delta+=bgr(iron*(.16+.84*room))*corr('wall',(147,149,151),.42,-6.,21.)
 # Skin-tone turns and hair stay in the same palette even when the model grades a reverse angle darker.
 skin=ramp(11,30,r-b)*ramp(133,189,r)*(1-ramp(67,108,s))*(1-ramp(14,28,h0))*(1-ramp(237,255,r)*.65)
 k=scope(ids==255);a=scope(ids==181)
 dk=corr('kface',(185,201,234),.52,-3.,15.)
 ds=corr('sface',(182,201,232),.54,-3.,17.)
 delta+=bgr(skin)*(bgr(k)*dk+bgr(a)*ds+bgr((1.-actor)*.28)*(dk+ds)*.5)
 orange=ramp(45,87,s)*(1.-ramp(125,174,s))*ramp(136,182,v)*(1.-ramp(11,20,h0))
 delta+=bgr(orange*k)*corr('coral',(119,141,218),.39,-4.,12.)
 wine=ramp(52,85,s)*ramp(31,58,r)*(1.-ramp(137,175,r))*ramp(16,37,r-g)*np.maximum(1.-ramp(2,7,h0),ramp(151,171,h0))
 delta+=bgr(wine*actor)*corr('wine',(51,42,89),.39,-5.,10.)
 # Leaf chroma is independent of bark and sky. Squeeze acid yellows toward the same mint/sage mix.
 leaf=ramp(5,20,g-r)*ramp(90,137,g)*(1.-ramp(2,20,b-g))*(1.-actor)
 delta[:,:,0]+=leaf*np.clip((g-b-22.)*.49,-6,19)
 delta[:,:,2]+=leaf*np.clip((g-r-37.)*.37,-7,10)
 if lights:
  sun,sky,occlusion=cv.split(cv.resize(illumination(c,j),sz))
  delta+=bgr(sun-.16)*rgb(7.2,8.8,9.3)+bgr(sky-.42)*rgb(7.2,5.8,4.0)-bgr(occlusion)*rgb(2.,2.8,3.)
 delta*=bgr(ramp(15,56,v)*(1-ramp(210,248,v)*.66))
 return cv.resize(cv.GaussianBlur(delta,(0,0),1.32),(w,h))
