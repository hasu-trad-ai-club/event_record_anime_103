from common import *
def unit(name):
 if (prod/(name+'.take.json')).exists():return read(prod/(name+'.take.json'))['shots']
 return [dict(c=z['id'],start=z['start'],n=z['length'],link=z['continuityFromPrev']) for z in read(prod/'plans'/(name+'.timeline.json'))['segments']]
def windows(name,handles=False):
 for s in unit(name):
  c=s['c'];loc=s['start']
  if handles:yield c,loc,loc+s['n']
  else:
   a=loc+seq[c]['trim']+s.get('head',0);b=a+span(c);yield c,a,b
def path(name,hi=True):return root/'rushes'/(name+('_hi' if hi else '')+'.mp4')
def mark(q,k):
 x=q.copy();cv.rectangle(x,(0,0),(len(k)*8+10,19),(46,38,41),-1)
 cv.putText(x,k,(5,14),0,.43,(255,252,247),1,cv.LINE_AA)
 return x
def save(q,cols,dest):
 while len(q)%cols:q.append(np.zeros_like(q[0]))
 assert cv.imwrite(str(dest),np.vstack([np.hstack(q[i:i+cols])for i in range(0,len(q),cols)]),[cv.IMWRITE_JPEG_QUALITY,94])
def board(name,hi=True,w=320,n=8,cols=4,handles=False):
 imgs=[];points={}
 for c,a,b in windows(name,handles):
  ix=np.linspace(a,b-1,n).round().astype(int)
  if handles and n>=8:ix=np.array([a,a+3,a+7,*ix[3:-2],b-5,b-1])
  points.update({i:f'{c} {i-a}' for i in ix})
 for i,x in frames(path(name,hi)):
  if i in points:imgs.append(mark(cv.resize(x,(w,round(w*9/16)),interpolation=cv.INTER_AREA),points[i]))
 assert len(imgs)==len(points)
 out=rev/(name+('_all' if handles else '')+('' if hi else '_lo')+'.jpg')
 save(imgs,cols,out);print(out.name,flush=True)
if __name__=='__main__':
 for arg in sys.argv[1:]:
  if arg.startswith('-'):continue
  board(arg,'-lo' not in sys.argv,256 if '-small' in sys.argv else 320,4 if '-small'in sys.argv else 8,handles='-all'in sys.argv)
