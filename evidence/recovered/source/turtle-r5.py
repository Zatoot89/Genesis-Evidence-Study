"""Synthetic multi-view reconstruction benchmark using the recovered Genesis renderer."""
from pathlib import Path
import sys,os,json,time,math,hashlib
import numpy as np,trimesh
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt,map_coordinates,gaussian_filter
from skimage.measure import marching_cubes
P=Path(__file__).resolve().parent; O=P/'results';O.mkdir(exist_ok=True)
B=Path(os.environ.get('GVRE_R3',P.parent/'GVRE_R3'));R4=Path(os.environ.get('GVRE_R4',P.parent/'GVRE_R4'))
sys.path.insert(0,str(B/'GVRE_R2'))
import build_r2 as r,calibrate as c
L=json.loads((B/'results/metrics.json').read_text())['lighting'];base=trimesh.load(R4/'results/character_r4.glb',force='scene',process=False)
def render(s,angles,bg=False):
 st=c.Studio(s)
 try:return {a:st.frame(L,math.radians(a),bg=bg) for a in angles}
 finally:st.close()
def iou(a,b):return float((a&b).sum()/max((a|b).sum(),1))
def stretch(k):
 s=base.copy()
 for g in s.geometry.values():g.vertices[:,2]*=k
 return s
def hull(masks,step=.035):
 lo=np.array([-1.8,-1.65,-1.8]);hi=np.array([1.8,1.75,1.8]);axes=[np.arange(a,b+step/2,step,dtype=np.float32) for a,b in zip(lo,hi)];x,y,z=np.meshgrid(*axes,indexing='ij',sparse=True);shape=tuple(map(len,axes));field=np.full(shape,100.,np.float32)
 for angle,m in masks.items():
  t=np.deg2rad(angle);u=199.5+100*(np.cos(t)*x-np.sin(t)*z);v=199.5-100*y;sd=distance_transform_edt(m)-distance_transform_edt(~m);coords=np.stack([np.broadcast_to(v,shape),np.broadcast_to(u,shape)])
  np.minimum(field,map_coordinates(sd.astype(np.float32),coords,order=1,mode='constant',cval=-100),out=field)
 field=gaussian_filter(field,.65)
 for axis in range(3):
  sl=[slice(None)]*3;sl[axis]=0;field[tuple(sl)]=-100;sl[axis]=-1;field[tuple(sl)]=-100
 v,f,_,_=marching_cubes(field,0,spacing=(step,)*3);g=trimesh.Trimesh(v+lo,f,process=True);g.fix_normals();g.visual.vertex_colors=np.tile([189,188,175,255],(len(g.vertices),1));return g,int((field>0).sum())*step**3
def sheet(cols,angles,path):
 w=260;h=285;out=Image.new('RGB',(w*len(cols),h*len(angles)+30),'#f1f3f5');d=ImageDraw.Draw(out);d.text((10,8),'SYNTHETIC MULTI-VIEW BENCHMARK | actual 3D renders',fill='#23333b')
 for j,(label,ims) in enumerate(cols):
  for i,a in enumerate(angles):
   y=30+i*h;out.paste(Image.fromarray(ims[a][0]).resize((w,w),Image.Resampling.LANCZOS),(j*w,y+22));d.text((j*w+8,y+3),f'{label} | {a:g} deg',fill='#23333b')
 out.save(O/path)
def main():
 start=time.perf_counter();real,mask=render(base,[0],True)[0];exact=np.array_equal(real,np.array(Image.open(R4/'results/best.png').convert('RGB')));Image.fromarray(real).save(O/'r4_reproduced.png');print('baseline exact',exact,flush=True)
 train=[0,90,45,135,22.5,67.5,112.5,157.5];hold=[11.25,56.25,101.25,146.25];angles=[0,90]+hold;truth_scale=1.24;truth=stretch(truth_scale);ref=render(truth,train+hold)
 for a,(im,m) in ref.items():Image.fromarray(m.astype('uint8')*255).save(O/f'mask_{a:g}.png')
 rows=[];panels={}
 for n in [1,2,4,8]:
  g,vol=hull({a:ref[a][1] for a in train[:n]});s=trimesh.Scene(g);s.export(O/f'hull_{n}view.glb');im=render(s,angles);d={'views':n,'training_angles':train[:n],'heldout_IoU':{str(a):iou(im[a][1],ref[a][1]) for a in hold},'front_IoU':iou(im[0][1],ref[0][1]),'side_IoU':iou(im[90][1],ref[90][1]),'depth':float(g.extents[2]),'volume_grid_estimate':vol,'triangles':len(g.faces),'watertight':bool(g.is_watertight)};d['heldout_mean_IoU']=float(np.mean(list(d['heldout_IoU'].values())));rows.append(d);panels[n]=im;print('hull',n,d['heldout_mean_IoU'],flush=True)
 sheet([('Synthetic target',ref)]+[(f'{n} view hull',panels[n]) for n in [1,2,4,8]],[0,90,56.25],'hull_comparison.png')
 bank=[]
 for k in [.65,.8,1.,1.1,1.2,1.3,1.4,1.5,1.22,1.26]:
  im=render(stretch(k),[90]);bank.append({'scale':k,'side_IoU':iou(im[90][1],ref[90][1])})
 best=max(bank,key=lambda v:v['side_IoU']);fit=stretch(best['scale']);fit.export(O/'depth_fit_synthetic.glb');bef=render(base,angles);aft=render(fit,angles);stat=lambda im:float(np.mean([iou(im[a][1],ref[a][1]) for a in hold]));re=render(trimesh.load(O/'depth_fit_synthetic.glb',force='scene',process=False),[0,90]);ft={'truth_scale':truth_scale,'estimated_scale':best['scale'],'relative_scale_error':abs(best['scale']-truth_scale)/truth_scale,'baseline_heldout_IoU':stat(bef),'fitted_heldout_IoU':stat(aft),'baseline_depth':float(base.extents[2]),'target_depth':float(truth.extents[2]),'fit_depth':float(fit.extents[2]),'reimport_exact':all(np.array_equal(re[a][0],aft[a][0]) for a in [0,90]),'bank':bank}
 sheet([('Synthetic target',ref),('R4 unchanged',bef),('Fitted depth',aft)],[0,90,56.25],'depth_fit_comparison.png');actualfit,actualmask=render(fit,[0],True)[0]
 result={'baseline_reproduced_exact':bool(exact),'actual_reference_R4':r.score(real,mask),'actual_reference_synthetic_fit':r.score(actualfit,actualmask),'visual_hull':rows,'parametric_depth_recovery':ft,'provenance':{'target':'R4 geometry scaled in depth by 1.24; all additional views synthetic','original_reference':'historical R4 Turtle target, front only','source_GLb_sha256':hashlib.sha256((R4/'results/character_r4.glb').read_bytes()).hexdigest()},'decision':'Preserve R4 as production model. R5 is a reconstruction experiment, not independent validation.','elapsed_seconds':time.perf_counter()-start};(O/'metrics.json').write_text(json.dumps(result,indent=2));print('DONE',ft,flush=True)
if __name__=='__main__':main()
