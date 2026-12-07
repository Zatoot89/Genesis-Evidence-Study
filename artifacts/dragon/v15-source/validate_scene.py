import scene,numpy as np,json
from monitor import deform
r=[]
for t in np.unique(np.r_[np.linspace(0,16.6,45),np.linspace(12.2,13,21)]):
 m,_,_=scene.state(t);p=scene.solver.correct(deform(scene.v,scene.w,scene.j,m));r.append((float(t),float(p[:,2].min()),bool(np.isfinite(p).all())))
p=scene.P/'validation.json';v=json.loads(p.read_text());v['scene']={'samples':len(r),'min_z':min(x[1] for x in r),'all_finite':all(x[2] for x in r)};v['checks']['scene_finite']=v['scene']['all_finite'];v['checks']['scene_sampled_floor_clearance']=v['scene']['min_z']>-.04;p.write_text(json.dumps(v,indent=2))
