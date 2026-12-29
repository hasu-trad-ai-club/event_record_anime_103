"""Offline online-edit replay. No ComfyUI, model or networking is required for this step."""
from cut import *
import argparse
def inspect():
 info=read(prod/'Asa_R02.json')
 assert int(info['frames'])==sum(span(c)for c in seq)==1614
 offset=0
 for row in info['shots']:
  c=row['c'];unit,src,i,n,mode=setting(c)
  m=read(prod/'plans'/(unit+'.refs.json'))
  for file,digest in m.items():assert sha(inputdir/file)==digest,file
  assert (row['name'],row['first'],row['frames'],row['mode'],row['frame'])==(unit,i,n,mode,offset)
  assert sha(src)==row['take'] and sha(work/'lighting'/f'{c}.npy')==row['illumination']
  assert sha(work/'world'/f'{c}.mp4')==row['guide']
  for j in range(n):assert (work/'mattes'/c/f"{j+seq[c]['trim']:03d}.png").exists()
  offset+=n
 assert offset==1614
 print('Verified 24 shots, 1614 frames and all selected shot inputs.',flush=True)
def main():
 os.chdir(root);out.mkdir(exist_ok=True)
 p=argparse.ArgumentParser(description='Asa 02 / CPU color and sound conform')
 p.add_argument('mode',choices=['verify','render','preview'])
 p.add_argument('--start',choices=list(seq),default='C13')
 p.add_argument('--end',choices=list(seq),default='D18')
 q=p.parse_args()
 if q.mode=='verify':
  for row in (root/'SHA256SUMS.txt').read_text('utf8').splitlines():
   digest,path=row.split('  ',1)
   assert sha(root/path)==digest,path
  inspect()
 elif q.mode=='render':assemble('A01','E24','Asa_Replay',True,True)
 else:
  assert list(seq).index(q.start)<=list(seq).index(q.end)
  assemble(q.start,q.end,'Preview_'+q.start+'_'+q.end,False,False)
if __name__=='__main__':main()
