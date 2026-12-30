"""One absolute timeline. No writes to the source, to the R04 library, or to review 01."""
from pathlib import Path
import os,sys,json,hashlib,subprocess as sp,shutil,psutil,wave
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']:os.environ[k]='1'
if os.name=='nt':psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
work=Path(__file__).resolve().parent
root=work.parent;prod=root/'production';rev=root/'review'
previous=root/'base';inputdir=root/'input';master=previous/'master_67s.wav'
import cv2 as cv,numpy as np,av
cv.setNumThreads(1)
def sha(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def write(p,data):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 a=p.with_suffix(p.suffix+'.part')
 a.write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n',encoding='utf8')
 a.replace(p)
def bind(path,dst):
 path,dst=Path(path),Path(dst)
 if not dst.exists():shutil.copyfile(path,dst)
 assert sha(path)==sha(dst),dst
 return dst
def slot(p):
 p=Path(p)
 if p.parent==inputdir:return p.name
 return bind(p,inputdir/('Asa_'+p.stem+'_'+sha(p)[:8]+p.suffix)).name
def frames(path,start=0,stop=None):
 with av.open(str(path)) as f:
  s=f.streams.video[0];s.codec_context.thread_count=2
  for i,p in enumerate(f.decode(s)):
   if stop is not None and i>=stop:break
   if i>=start:yield i,p.to_ndarray(format='bgr24',src_colorspace='ITU709')
def probe(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_entries','stream=codec_type,width,height,codec_name,nb_frames,avg_frame_rate,duration,sample_rate,channels',str(p)]))['streams']
def clip_audio(a,n,path):
 with wave.open(str(master)) as v:
  assert v.getframerate()==48000 and v.getnchannels()==2 and v.getsampwidth()==2
  v.setpos((a-762)*2000);buf=v.readframes(n*2000);assert len(buf)==n*8000
  if not path.exists():
   with wave.open(str(path),'wb') as w:w.setparams(v.getparams());w.writeframes(buf)
 with wave.open(str(path)) as w:
  assert w.getnframes()==n*2000 and w.readframes(n*2000)==buf
 return path

seq=read(prod/'sequence.json')
def span(c):return seq[c]['out']-seq[c]['in']
def ff(*args):return list(map(str,['ffmpeg','-nostdin','-v','error','-y','-threads','2','-filter_threads','1','-filter_complex_threads','1',*args]))
