"""Semantic visual hull experiment with synthetic isolated component masks."""
from pathlib import Path
import sys,json,time,os
import numpy as np,trimesh
from scipy.ndimage import distance_transform_edt,map_coordinates,gaussian_filter
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from PIL import Image,ImageDraw
P=Path(__file__).resolve().parent;O=P/'results';O.mkdir(exist_ok=True)
sys.path.insert(0,str(Path(os.environ.get('GVRE_R5',P.parent/'GVRE_R5'))))
from r5 import base,stretch,render,iou,r,R4
TRAIN=[0,90,45,135,22.5,67.5,112.5,157.5];HOLD=[11.25,56.25,101.25,146.25]
PARTS=['head','arm0','arm1']
def one(name,g):
 s=trimesh.Scene();s.add_geometry(g,geom_name=name,node_name=name);return s
def reconstruct(prior,masks,step=.025):
 lo=prior.bounds[0]-[.12,.12,.5];hi=prior.bounds[1]+[.12,.12,.5]
 axes=[np.arange(a,b+step,step,dtype=np.float32) for a,b in zip(lo,hi)]
 x,y,z=np.meshgrid(*axes,indexing='ij',sparse=True);shape=tuple(map(len,axes));field=np.full(shape,100.,np.float32)
 for angle,m in masks.items():
  t=np.deg2rad(angle);u=199.5+100*(np.cos(t)*x-np.sin(t)*z);v=199.5-100*y
  sd=distance_transform_edt(m)-distance_transform_edt(~m)
  coords=np.stack([np.broadcast_to(v,shape),np.broadcast_to(u,shape)])
  np.minimum(field,map_coordinates(sd.astype(np.float32),coords,order=1,mode='constant',cval=-100),out=field)
 field=gaussian_filter(field,.60)
 for axis in range(3):
  sl=[slice(None)]*3;sl[axis]=0;field[tuple(sl)]=-100;sl[axis]=-1;field[tuple(sl)]=-100
 v,f,_,_=marching_cubes(field,0,spacing=(step,)*3);g=trimesh.Trimesh(v+lo,f,process=True);g.fix_normals()
 ids=cKDTree(prior.vertices).query(g.vertices)[1];g.visual.vertex_colors=prior.visual.vertex_colors[ids];return g
def assess(name,g,target,refs):
 images=render(one(name,g),HOLD);scores=[iou(images[a][1],refs[a][1]) for a in HOLD]
 a=trimesh.sample.sample_surface(g,12000,seed=7)[0];b=trimesh.sample.sample_surface(target,12000,seed=8)[0]
 chamfer=(cKDTree(a).query(b)[0].mean()+cKDTree(b).query(a)[0].mean())/2
 return {'heldout_IoU':scores,'mean_IoU':float(np.mean(scores)),'depth_abs_error':float(abs(g.extents[2]-target.extents[2])),'sampled_surface_distance':float(chamfer),'triangles':len(g.faces),'watertight':bool(g.is_watertight)},images
def main():
 t=time.perf_counter();truth=stretch(1.24);actual,m=render(base,[0],True)[0];exact=np.array_equal(actual,np.array(Image.open(R4/'results/best.png').convert('RGB')));print('R4 reproduced',exact,flush=True)
 rows=[];candidate=base.copy();panels=[]
 for name in PARTS:
  prior=base.geometry[name];target=truth.geometry[name];refs=render(one(name,target),TRAIN+HOLD)
  a,ims=assess(name,prior,target,refs);rows.append({'part':name,'method':'R4 prior',**a});col=[('Synthetic target',refs),('R4 prior',ims)]
  for n in [2,8]:
   g=reconstruct(prior,{a:refs[a][1] for a in TRAIN[:n]});a,ims=assess(name,g,target,refs);rows.append({'part':name,'method':f'{n} views',**a});col.append((f'{n} views',ims));g.export(O/f'{name}_{n}views.glb')
   if n==8:candidate.geometry[name]=g
  panels.append((name,col));print(name,[(x['method'],round(x['mean_IoU'],4)) for x in rows if x['part']==name],flush=True)
  (O/'partial_metrics.json').write_text(json.dumps(rows,indent=2))
 candidate.export(O/'semantic_candidate.glb');re=trimesh.load(O/'semantic_candidate.glb',force='scene',process=False)
 angles=[0,45,90,180];imgs=render(candidate,angles,False);orig=render(base,angles,False);reimgs=render(re,[0],False);actualnew,newmask=render(candidate,[0],True)[0]
 oldscore=r.score(actual,m);newscore=r.score(actualnew,newmask)
 out=Image.new('RGB',(4*240,3*265+38),'#f2f4f6');d=ImageDraw.Draw(out);d.text((12,10),'R6 | Isolated semantic silhouettes | held-out 56.25 deg | synthetic benchmark',fill='#24333c')
 for i,(name,cols) in enumerate(panels):
  for j,(lab,ims) in enumerate(cols):
   y=38+i*265;d.text((j*240+8,y+3),name+' / '+lab,fill='#24333c');out.paste(Image.fromarray(ims[56.25][0]).resize((240,240)),(j*240,y+23))
 out.save(O/'semantic_comparison.png')
 out=Image.new('RGB',(1200,430),'white');d=ImageDraw.Draw(out)
 for i,(lab,im) in enumerate([('Turtle reference',r.T),('R4 champion',actual),('R6 experimental',actualnew)]):d.text((i*400+10,8),lab,fill='black');out.paste(Image.fromarray(im),(i*400,30))
 out.save(O/'front_comparison.png');Image.fromarray(actualnew).save(O/'candidate_front.png')
 out=Image.new('RGB',(4*300,2*325),'white');d=ImageDraw.Draw(out)
 for i,(label,bank) in enumerate([('R4',orig),('R6',imgs)]):
  for j,a in enumerate(angles):d.text((j*300+8,i*325+5),f'{label} | {a} deg',fill='black');out.paste(Image.fromarray(bank[a][0]).resize((300,300)),(j*300,i*325+25))
 out.save(O/'turnaround.png')
 report={'provenance':'Synthetic R4 geometry depth multiplied by 1.24; isolated component masks (oracle). Three of 21 parts reconstructed; others retained. Padded prior bounds, nearest procedural vertex colors. Held-out cameras excluded from fitting. No independent side reference.','baseline_exact':bool(exact),'rows':rows,'actual_front_R4':oldscore,'actual_front_R6':newscore,'candidate_meshes':len(candidate.geometry),'candidate_triangles':sum(len(g.faces) for g in candidate.geometry.values()),'candidate_watertight':all(g.is_watertight for g in candidate.geometry.values()),'roundtrip_exact':bool(np.array_equal(reimgs[0][0],imgs[0][0])),'decision':'R4 remains production champion; R6 oracle benchmark only.','elapsed_seconds':time.perf_counter()-t}
 (O/'metrics.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items() if k!='rows'}),flush=True)
if __name__=='__main__':main()
