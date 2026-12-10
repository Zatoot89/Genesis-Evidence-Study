"""P15: procedural LOD with original component identities and P14 timeline."""
from pathlib import Path
import hashlib,json,shutil,time,subprocess,argparse
import numpy as np,trimesh as tm
from PIL import Image,ImageDraw,ImageFont
from skimage.metrics import structural_similarity
import cinematic as c, construction as con, organic as org
b,e=c.b,c.e;R=Path(__file__).parent
MASTER=list(b.B);ARR={k:getattr(b,k) for k in ('V','F','N','I','VO','FO')};EI=e.I.copy();surface=org.surface
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def lod(mult):
 org.sphinx.cache_clear();org.king.cache_clear();org.surface=surface
 fn={'sphinx_continuous':org.sphinx,'statue_continuous':org.king};master={n:f() for n,f in fn.items()}
 org.sphinx.cache_clear();org.king.cache_clear();org.surface=lambda f,lo,hi,step:surface(f,lo,hi,step*mult)
 try:low={n:f() for n,f in fn.items()}
 finally:org.surface=surface;org.sphinx.cache_clear();org.king.cache_clear()
 stats={}
 for n,m in low.items():
  assert m.is_watertight and m.volume>0 and len(m.split())==1
  stats[n]=dict(triangles=len(m.faces),watertight=True,volume_error=abs(m.volume/master[n].volume-1),bounds_error=float(np.max(abs(m.bounds-master[n].bounds))))
 parts=[]
 for n,m,k,l,d in MASTER:
  if n in low:
   delta=m.bounds.mean(0)-master[n].bounds.mean(0);m=low[n].copy();m.apply_translation(delta)
  parts.append((n,m,k,l,d))
 return parts,stats
def install(parts):
 b.B[:]=parts;vv=[];ff=[];nn=[];ii=[];vo=[];fo=[];mi=[];off=0
 for j,(n,m,k,l,d) in enumerate(parts):
  f=m.faces[m.area_faces>1e-12];vv.append(m.vertices);ff.append(f+off);nn.append(m.vertex_normals);ii.append(np.full(len(m.vertices),b.KEY.index(k),np.int16));mi.append(np.full(len(m.vertices),e.index[e.label(n,k)],np.int16));vo.append(np.full(len(m.vertices),j));fo.append(np.full(len(f),j));off+=len(m.vertices)
 b.V,b.F,b.N,b.I,b.VO,b.FO=map(np.concatenate,(vv,ff,nn,ii,vo,fo));e.I=np.concatenate(mi)
def restore():
 b.B[:]=MASTER
 for k,v in ARR.items():setattr(b,k,v)
 e.I=EI
def compare(a,b):
 a=np.array(a);b=np.array(b);d=np.abs(a.astype(float)-b.astype(float));return dict(ssim=float(structural_similarity(a,b,channel_axis=2,data_range=255)),mae_8bit=float(d.mean()),pixels_over_12_pct=float(np.mean(np.max(d,axis=2)>12)*100))
def images(path):
 doc,buf=e.chunks(path.read_bytes());return {i['name']:hashlib.sha256(buf[doc['bufferViews'][i['bufferView']].get('byteOffset',0):doc['bufferViews'][i['bufferView']].get('byteOffset',0)+doc['bufferViews'][i['bufferView']]['byteLength']]).hexdigest() for i in doc['images']}
def render(l,d):return c.render(l,w=960,h=740,shadow_size=1024,direction=d)
def timing():
 c.render(10,w=560,h=440,shadow_size=768);ts=[]
 for _ in range(3):
  t=time.perf_counter();c.render(10,w=560,h=440,shadow_size=768);ts.append(time.perf_counter()-t)
 return ts
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=R/'p15');p.add_argument('--animate',action='store_true');a=p.parse_args();O=a.out;O.mkdir(exist_ok=True,parents=True);t0=time.monotonic();report={'lods':{},'scope':'CPU renderer only, GPU performance untested'};views=[(-.56,.86,-.65),(.56,.86,-.65)];base={}
 for l in [9,10]:
  for j,d in enumerate(views):base[l,j]=render(l,d);base[l,j].save(O/f'master-{l:02}-view{j}.png')
 times={'master':timing()}
 for name,mult in [('lod1',2.25),('lod2',3.5)]:
  parts,sculpt=lod(mult);assert all(x[0]==y[0] and x[2:]==y[2:] for x,y in zip(MASTER,parts));assert all(x[1] is y[1] for x,y in zip(MASTER,parts) if x[0] not in ('sphinx_continuous','statue_continuous'));install(parts);folder=O/name;folder.mkdir(exist_ok=True);rec={'step_multiplier':mult,'sculptures':sculpt,'levels':[]}
  for l in range(1,11):
   path=folder/f'level-{l:02}.glb';old=R/'models'/path.name
   if l<=8:shutil.copy2(old,path)
   else:e.export(l,path)
   s=tm.load(path,force='scene');count=sum(len(m.faces) for m in s.geometry.values());assert count==int(((b.birth<=l)&(b.death>l))[b.FO].sum());assert all(np.isfinite(m.vertices).all() and np.all(m.area_faces>1e-12) for m in s.geometry.values());assert images(old)==images(path)
   doc,_=e.chunks(path.read_bytes());assert all('TEXCOORD_0' in p['attributes'] for mesh in doc['meshes'] for p in mesh['primitives'] if 'baseColorTexture' in doc['materials'][p['material']]['pbrMetallicRoughness'])
   q=dict(level=l,triangles=count,master_triangles=int(((b.birth<=l)&(b.death>l))[ARR['FO']].sum()),bytes=path.stat().st_size,master_bytes=old.stat().st_size,baseline_identical=sha(old)==sha(path),textures_identical=True);rec['levels'].append(q)
   if l>=9:
    for j,d in enumerate(views):im=render(l,d);im.save(O/f'{name}-{l:02}-view{j}.png');q[f'view{j}']=compare(base[l,j],im)
   v,f,n,i=con.geometry(l,1);bv,bf=b.state(l,1);assert np.array_equal(v,bv) and np.array_equal(f,bf);print(name,l,count,flush=True)
  times[name]=timing();rec['strategy_view_gate']=all(q[f'view{j}']['ssim']>=.98 and q[f'view{j}']['pixels_over_12_pct']<=1 for q in rec['levels'] if q['level']>=9 for j in range(2));report['lods'][name]=rec;restore();report['timings_seconds']=times;(O/'validation.json').write_text(json.dumps(report,indent=2))
 report['selection_rule']='SSIM >= .98 and <=1% pixels differ by >12/255 at both tested strategy cameras; no closeup acceptance.'
 if a.animate:
  parts,_=lod(2.25);install(parts);frames=O/'frames';frames.mkdir(exist_ok=True);idx=0
  for l in range(1,11):
   for t in np.linspace(0,1,12):con.caption(con.render(l,t),l,t).save(frames/f'{idx:04}.png');idx+=1
   for _ in range(4):shutil.copyfile(frames/f'{idx-1:04}.png',frames/f'{idx:04}.png');idx+=1
   print('animation',l,idx,flush=True)
  report['animation']=con.encode(frames,O/'optimized-construction.mp4');assert int(report['animation']['nb_frames'])==160
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(O/'optimized-construction.mp4'),'-vf','fps=8,scale=560:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse',str(O/'optimized-construction.gif')],check=True)
  gif=Image.open(O/'optimized-construction.gif');report['animation']['gif_frames']=gif.n_frames
  for i in range(gif.n_frames):gif.seek(i);gif.load()
  restore()
 report['elapsed_seconds']=time.monotonic()-t0;(O/'validation.json').write_text(json.dumps(report,indent=2));print('COMPLETE',report['elapsed_seconds'],flush=True)
if __name__=='__main__':main()
