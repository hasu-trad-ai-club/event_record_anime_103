"""Native 24 fps online. One frame in / one frame out. Per-shot HEVC-free lossless intermediates."""
from common import *
import screen, morning, chroma, bounce, exposure
import re,math,time
cv.setNumThreads(1)
cache=work/'conform';cache.mkdir(exist_ok=True)
out=root/'delivery'
cards=prod/'edit';cards.mkdir(exist_ok=True)
base_ass=previous/'production/SpringBus_FIX_24.ass'
base_srt=previous/'delivery/Review_01/SpringBus_24_Review01_Clean.zh-Hans.srt'
def default():
 sel={}
 for n in read(prod/'wave.json'):
  p=prod/'plans'/(n+'.timeline.json')
  for c in ([z['id']for z in read(p)['segments']] if p.exists() else [n[:3]]):
   sel[c]=dict(unit=n,offset=0)
 assert set(sel)==set(seq)
 return {c:sel[c] for c in seq}
def selection():
 return read(prod/'selection.json') if (prod/'selection.json').exists() else default()
def setting(c):
 a=selection()[c];name=a['unit'];n=span(c)
 take=read(prod/(name+'.take.json'))
 row=next(j for j in take['shots'] if j['c']==c)
 begin=row['start']+row.get('head',0)+seq[c]['trim']+a.get('offset',0)
 assert row['start']<=begin and begin+n<=row['start']+row['n'],(c,name)
 src=screen.path(name,a.get('pass',2)==2)
 info=next(r for r in take['takes'] if r['source']==src.name)
 assert sha(src)==info['sha256'],src
 return name,src,begin,n,a.get('photography','tone')
def choose(c,name,offset=0,two=True):
 s=selection();assert c in [i['c']for i in screen.unit(name)]
 s[c]=dict(unit=name,offset=offset,**{'pass':int(two)+1})
 write(prod/'selection.json',s)
def comp(c):
 name,src,begin,n,mode=setting(c)
 start=seq[c]['trim'];plate=work/'world'/(c+'.mp4')
 lighting=read(prod/'light'/f'{c}.json')
 assert sha(work/'lighting'/f'{c}.npy')==lighting['sha256']
 swatches=chroma.chart(c,name,src,begin,n)
 tag=dict(c=c,name=name,first=begin,frames=n,guide=sha(plate),take=sha(src),mode=mode,photography=sha(work/'morning.py'),conform=sha(work/'cut.py'),bounce=sha(work/'bounce.py'),illumination=lighting['sha256'],palette=swatches)
 assert tag['guide']==read(prod/'grove'/f'{c}.json')['plate']
 tag.update(midtones=exposure.estimate(swatches),response=sha(work/'exposure.py'))
 version=hashlib.sha256(json.dumps(tag,sort_keys=True).encode()).hexdigest()[:10]
 dst=cache/f'{c}_{version}.mkv';mark=dst.with_suffix('.json')
 if dst.exists() and mark.exists() and read(mark)['tag']==tag and read(mark)['sha256']==sha(dst):return dst
 tmp=dst.with_suffix('.tmp.mkv');tic=time.monotonic()
 w=1536;h=864
 stream=sp.Popen(ff('-f','rawvideo','-s',f'{w}x{h}','-pix_fmt','bgr24','-r',24,'-i','-','-an','-c:v','libx264rgb','-crf',0,'-threads',2,'-preset','ultrafast','-g','24','-pix_fmt','bgr24',tmp),stdin=sp.PIPE)
 try:
  for ix,((i,x),(k,p)) in enumerate(zip(frames(src,begin,begin+n),frames(plate,start,start+n),strict=True)):
   assert k-start==i-begin==ix
   frame=morning.render(x,c,k,p,mode,w,swatch=swatches,lights=True)
   stream.stdin.write(exposure.windowed(frame,tag['midtones']).tobytes())
  assert ix+1==n
 finally:
  stream.stdin.close();assert stream.wait()==0
 tmp.replace(dst);write(mark,dict(tag=tag,sha256=sha(dst),mib=round(dst.stat().st_size/1048576)))
 print('comp',c,name,n,round(time.monotonic()-tic,1),flush=True)
 return dst
def sec(t):
 h,m,q=t.replace(',','.').split(':');return int(h)*3600+int(m)*60+float(q)
def clock(v,srt=False):
 F=1000 if srt else 100;t=round(max(0,v)*F)
 h,t=divmod(t,3600*F);m,t=divmod(t,60*F);z,frac=divmod(t,F)
 return (f'{h:02d}:{m:02d}:{z:02d},{frac:03d}' if srt else f'{h}:{m:02d}:{z:02d}.{frac:02d}')
def captions(path,a,b):
 if a==0 and b==67.25:
  bind(base_ass,path.with_suffix('.ass'));bind(base_srt,path.with_suffix('.srt'));return
 lines=[];text=[]
 for row in base_ass.read_text(encoding='utf-8-sig').splitlines():
  if not row.startswith('Dialogue:'):
   lines.append(row);continue
  x=row.split(',',9);p,q=max(sec(x[1]),a)-a,min(sec(x[2]),b)-a
  if q-p<.04:continue
  x[1],x[2]=clock(p),clock(q);lines.append(','.join(x))
  text.append(f'{len(text)+1}\n{clock(p,True)} --> {clock(q,True)}\n'+x[-1]+'\n')
 path.with_suffix('.ass').write_text('\n'.join(lines)+'\n',encoding='utf-8-sig')
 path.with_suffix('.srt').write_text('\n'.join(text),encoding='utf-8-sig')
def assemble(first,last,title,clean=True,full=False):
 keys=list(seq);ids=keys[keys.index(first):keys.index(last)+1]
 a,b=seq[first]['in'],seq[last]['out'];n=b-a
 assert n==sum(map(span,ids)) and all(seq[p]['out']==seq[q]['in']for p,q in zip(ids,ids[1:]))
 paths=[comp(c) for c in ids]
 rootfile=cards/title
 table=rootfile.with_suffix('.ffconcat')
 table.write_text('ffconcat version 1.0\n'+''.join("file '"+p.as_posix()+"'\nduration "+("%.9f"%(span(c)/24))+'\n' for p,c in zip(paths,ids)),encoding='utf8')
 wav=clip_audio(a,n,rootfile.with_suffix('.wav'))
 captions(rootfile,(a-762)/24,(b-762)/24)
 outputs={}
 for typ in (['Clean','ZH'] if clean else ['ZH']):
  W,H=(1920,1080) if full else (1280,720)
  scale='lanczos' if W>=1536 else 'spline'
  v=f'settb=expr=1/24000,setpts=N*1000,scale={W}:{H}:in_range=full:out_range=tv:out_color_matrix=bt709:flags={scale}+accurate_rnd+full_chroma_inp,format=yuv420p,setsar=1'
  if typ=='ZH':v+=',ass='+rootfile.name+'.ass'
  tmp=cards/(title+'_'+typ+'.tmp.mp4')
  video=out/(title+'_'+typ+'.mp4')
  args=ff('-f','concat','-safe',0,'-i',table,'-i',wav,'-map','0:v','-map','1:a','-vf',v,'-c:v','libx264','-crf',14 if full else 15,'-threads',3,'-preset','veryfast','-tune','animation','-g',48,'-bf',3,'-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-video_track_timescale','24000','-r','24','-c:a','aac','-b:a','256k','-ar',48000,'-movflags','+faststart','-map_metadata','-1',tmp)
  sp.run(args,cwd=cards,check=True)
  tracks=probe(tmp)
  video_j=next(s for s in tracks if s['codec_type']=='video')
  audio_j=next(s for s in tracks if s['codec_type']=='audio')
  assert int(video_j['nb_frames'])==n and video_j['avg_frame_rate']=='24/1',video_j
  assert abs(float(audio_j['duration'])-n/24)<.001 and int(audio_j['sample_rate'])==48000
  tmp.replace(video)
  if typ=='Clean':bind(rootfile.with_suffix('.srt'),video.with_suffix('.zh-Hans.srt'))
  outputs[typ]=dict(file=video.name,sha256=sha(video),streams=tracks)
  print(video.name,n,n/24,flush=True)
 write(prod/(title+'.json'),dict(absolute_start=a,absolute_end=b,frames=n,duration=n/24,fps=24,shots=[dict(**read(p.with_suffix('.json'))['tag'],frame=seq[c]['in']-a)for c,p in zip(ids,paths)],soundtrack=sha(wav),captions=sha(rootfile.with_suffix('.ass')),outputs=outputs))
if __name__=='__main__':
 os.chdir(root)
 if sys.argv[1]=='build':
  for c in sys.argv[2:]:comp(c)
 elif sys.argv[1]=='play':assemble(*sys.argv[2:5],clean='-paired' in sys.argv,full='-full'in sys.argv)
 else:print(selection())
