"""Photograph the window light as part of one space. All timings use the uncut master.
No image-space camera move, warp, face replacement, character retouch or interpolated frame.
"""
from common import *
from functools import lru_cache
import screen,survey,bounce
cv.setNumThreads(1)
def s(a,b,x):
 v=np.clip((x-a)/(b-a),0.,1.)
 return v*v*(3.-2.*v)
def blur(x,v):return cv.GaussianBlur(x,(0,0),v)
@lru_cache(12)
def port(c,j):return cv.resize(survey.opening(c,j),(768,432))
def window(x,c,j):
 z=cv.resize(x,(768,432),interpolation=cv.INTER_AREA)
 b,g,r=cv.split(z.astype('f'))
 ap=port(c,j if c=='D18' else 0)
 ids=cv.imread(str(work/'mattes'/c/('%03d.png'%j)),0)
 # Guide geometry is a prior. Search on both sides of the metal frame for the actual cel edge.
 openarea=cv.dilate(ap,np.ones((25,25),'u1'))>0
 green=(g>r+5)&(g>b-8)&(g>70)
 sky=(b>r+11)&(g>r+8)&(g>136)&(b>148)
 strong=(green|sky)&openarea
 actor=ids>151
 solid=(r>g+4)|((b>g+14)&(g<155))|((g<72)&(r<72))
 # Isolated turquoise hair clips, irises, ribbons do not belong to the forest.
 sparse=cv.morphologyEx(strong.astype('uint8'),cv.MORPH_OPEN,np.ones((5,5),'u1'))
 n,ll,st,ct=cv.connectedComponentsWithStats(sparse)
 valid=(st[:,4]>560)
 valid[0]=False
 keep=valid[ll]
 near=cv.dilate(keep.astype('u1'),np.ones((19,19),'u1')).astype(bool)
 inter=(g>=r-4)&(g>=b-12)&(g>106)
 fill=(inter & ((ids==92)|(cv.boxFilter(keep.astype('f'),-1,(17,17))>.44)))|(sky|green)
 sel=(near & fill & ~solid)
 sel|=keep&strong
 sel=cv.morphologyEx(sel.astype('uint8'),cv.MORPH_CLOSE,np.ones((3,3),'u1')).astype('f')
 sel*=1.-.94*actor*(cv.boxFilter(sel,-1,(19,19))<.55)
 return blur(sel,.97)
def full(x,scale):
 return cv.resize(x,scale,interpolation=cv.INTER_LINEAR)
def gradefilm(px):
 a=np.arange(256,dtype='f')[:,None]/255
 # One neutral toe for all cuts. The cool bounce fades away at the highlights.
 base=a+.015*(1-a)+.026*np.sin(a*np.pi)
 lifts=np.asarray([[.027,.019,.011]],dtype='f')
 curves=np.clip((base+np.sin(np.pi*a)*lifts+np.asarray([[.010,.003,0]],dtype='f')*(1.-a))*255+.5,0,255).astype('u1')
 return cv.LUT(px,curves.reshape(256,1,3))
def render(raw,c,j,plate,mode='tone',w=1536,returnmask=False,swatch=None,lights=False):
 h=w*9//16;size=(w,h)
 mask=window(raw,c,j) if c!='B11' else np.zeros((432,768),'f')
 cast=gradefilm(raw)
 if w!=raw.shape[1]:cast=cv.resize(cast,size,interpolation=cv.INTER_LANCZOS4)
 fg=cast.astype('f')
 if swatch is not None:
  fg+=bounce.balance(raw if raw.shape[1]==w else cv.resize(raw,size,interpolation=cv.INTER_AREA),c,j,swatch,lights)
 if mode in {'world','tone','key'} and np.max(mask)>.01:
  view=full(plate,(768,432)).astype('f')
  inc=full(raw,(768,432)).astype('f')
  low=cv.resize(inc,(192,108),interpolation=cv.INTER_AREA)
  sky=cv.resize(view,(192,108),interpolation=cv.INTER_AREA)
  win=cv.resize(mask,(192,108),interpolation=cv.INTER_AREA)
  p=blur(win,9.)
  ambient=blur(sky,7.)
  lm=blur(low*win[...,None],9.)/np.maximum(.1,p[...,None])
  # Iris and wardrobe have separate protection at the full resolution.
  b,g,r=cv.split(fg)
  protect=s(0.,10.,r-g)*.98
  protect=np.maximum(protect,s(3.,18.,b-g)*(1.-s(123.,188.,g)))
  glass=full(mask,size)*(1.-protect)
  if mode=='tone':
   fit=np.clip(blur(ambient-lm,7.),-17.,50.)*s(.05,.56,p)[...,None]
   # A broad low-frequency light wash cannot transplant tree branches, fringe
   # holes in moving trunks or paint over details of the sailor collar.
   wide=blur(win,3.)
   near=full(blur(win,1.3),size)
   glass=full(s(.03,.82,wide),size)*(.74+.26*near)
   glass*=1.-.86*s(6.,33.,r-g)
   target=fg+full(fit,size)*.47
   target=target*.923+np.array([231,247,234],dtype='f')*.077
  elif mode=='key':
   target=full(view,size)*.956+13
  else:
   # Rephotograph the world, retain only fine texture, never two sets of branches.
   filigree=np.clip(inc-blur(inc,1.),-11.,11.)
   target=full(view*.971+filigree*.42+10.,size)
  fg+=glass[...,None]*(target-fg)
 # Sky bounce and modest diffusion. Both follow the current window, not a horizontal gradient.
 area=full(mask,(w//12,h//12));z=full(fg,(w//12,h//12))
 outside=cv.cvtColor(z,cv.COLOR_BGR2GRAY)/255
 beam=blur(s(.47,.93,outside)*area,5.25)
 diffusion=blur(s(.80,1.,outside),1.6)
 film=full(beam*.062+diffusion*.023,size)
 fg+=film[...,None]*(np.asarray([255,253,246],dtype='f')-fg)
 # Mild edge recovery after 4:2:0 decode.
 yy=cv.cvtColor(fg,cv.COLOR_BGR2GRAY)
 recover=np.clip(yy-blur(yy,.85),-13,12)*.176
 color=np.clip(fg+recover[...,None]+.5,0,255).astype('u1')
 return (color,mask) if returnmask else color
def test(name,c,u):
 a=next(a for k,a,b in screen.windows(name) if k==c)
 j=seq[c]['trim']+u
 x=next(frames(screen.path(name),a+u,a+u+1))[1]
 pl=next(frames(work/'world'/(c+'.mp4'),j,j+1))[1]
 out=[screen.mark(cv.resize(x,(560,315),interpolation=cv.INTER_AREA),'Raw')]
 for mode in ('tone','world'):
  y,mask=render(x,c,j,pl,mode,returnmask=True)
  out.append(screen.mark(cv.resize(y,(560,315),interpolation=cv.INTER_AREA),mode))
 out.append(screen.mark(cv.resize(np.repeat((mask*255).astype('u1')[...,None],3,axis=2),(560,315)),'Window'))
 screen.save(out,2,rev/f'{c}_test.jpg')
if __name__=='__main__':
 test('C15_cel','C15',11);test('D18_cel','D18',44)
