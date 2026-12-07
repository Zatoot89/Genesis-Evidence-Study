"""Independent GLB keyframe/skin reader and regression monitor. Z-up local rig."""
from pathlib import Path
import numpy as np, json,struct,hashlib
from scipy.spatial.transform import Rotation
P=Path(__file__).parent
class Asset:
 def __init__(self,path):
  b=Path(path).read_bytes();magic,ver,size=struct.unpack_from('<III',b);assert (magic,ver,size)==(0x46546c67,2,len(b));n=struct.unpack_from('<I',b,12)[0];self.g=json.loads(b[20:20+n]);self.b=b[28+n:];self.path=path
 def acc(self,i):
  a=self.g['accessors'][i];v=self.g['bufferViews'][a['bufferView']];d={'SCALAR':1,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']];dt={5125:'<u4',5123:'<u2',5121:'u1',5126:'<f4'}[a['componentType']];return np.frombuffer(self.b,dt,a['count']*d,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,d)
 def animation(self,name):
  a=next(x for x in self.g['animations'] if x['name']==name);ch={};times=None
  for c in a['channels']:
   s=a['samplers'][c['sampler']];times=self.acc(s['input']).ravel();ch[c['target']['node'],c['target']['path']]=self.acc(s['output'])
  js=self.g['skins'][0]['joints'];m=np.repeat(np.eye(4)[None,None],len(times)*len(js),axis=0).reshape(len(times),len(js),4,4)
  for k,j in enumerate(js):
   m[:,k,:3,:3]=Rotation.from_quat(ch[j,'rotation']).as_matrix();m[:,k,:3,3]=ch[j,'translation']
  ib=self.acc(self.g['skins'][0]['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1);return times,m@ib,m[:,:,:3,3]
 def geometry(self):
  v=[];w=[];j=[];f=[];offset=0;h=hashlib.sha256()
  for n in self.g['nodes']:
   if 'mesh' not in n:continue
   p=self.g['meshes'][n['mesh']]['primitives'][0];a=p['attributes'];vv=self.acc(a['POSITION']);ff=self.acc(p['indices']).reshape(-1,3);ww=self.acc(a['WEIGHTS_0']);jj=self.acc(a['JOINTS_0']);v.append(vv);w.append(ww);j.append(jj);f.append(ff+offset);offset+=len(vv)
   for x in (vv,ff,self.acc(a['COLOR_0']),ww,jj):h.update(x.tobytes())
  return tuple(map(np.concatenate,(v,w,j,f)))+(h.hexdigest(),)
# Sparse linear blend skinning, mathematically equivalent to the original loop.
from scipy.sparse import csr_matrix
_skin_cache={}
def deform(v,w,j,M):
 key=(id(v),id(w),id(j),len(M))
 if key not in _skin_cache:
  vh=np.c_[v,np.ones(len(v))];data=(w[:,:,None]*vh[:,None,:]).reshape(-1);cols=(j.astype(np.int64)[:,:,None]*4+np.arange(4)).reshape(-1);rows=np.repeat(np.arange(len(v)),16);_skin_cache[key]=(v,w,j,csr_matrix((data,(rows,cols)),shape=(len(v),len(M)*4)))
 return _skin_cache[key][3]@M[:,:3,:].transpose(0,2,1).reshape(-1,3)

def measure(asset):
 v,w,j,f,h=asset.geometry();rng=np.random.default_rng(12);e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);e=e[rng.choice(len(e),min(24000,len(e)),replace=False)];rest=np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1);e=e[rest>1e-4];rest=rest[rest>1e-4];names=[asset.g['nodes'][k]['name'] for k in asset.g['skins'][0]['joints']];report={};poses={}
 for an in asset.g['animations']:
  name=an['name'];t,m,p=asset.animation(name);poses[name]=m;rat=[];low=[];wing=[]
  for k in range(0,len(t),3):
   d=deform(v,w,j,m[k]);low.append(d[:,2].min());rat.append(np.abs(np.linalg.norm(d[e[:,0]]-d[e[:,1]],axis=1)/rest-1));wing.append(abs(p[k,names.index('L_WingWrist'),1]-p[k,names.index('R_WingWrist'),1]))
  loop=name not in ('Takeoff','Landing');report[name]={'duration_s':float(t[-1]),'keyframes':len(t),'loop':loop,'loop_transform_error':float(abs(m[-1]-m[0]).max()) if loop else None,'minimum_mesh_z':float(min(low)),'maximum_ground_penetration':float(max(0,-min(low))),'sampled_edge_strain_p95':float(np.quantile(np.concatenate(rat),.95)),'minimum_wrist_span':float(min(wing)),'finite':bool(np.isfinite(m).all()),'sampled_frames':len(low)}
  if name in ('Walk','Run'):
   offsets= { 'L_Hind_Foot':0,'L_Fore_Foot':.25,'R_Hind_Foot':.50,'R_Fore_Foot':.75} if name=='Walk' else {'L_Hind_Foot':0,'R_Fore_Foot':.04,'R_Hind_Foot':.50,'L_Fore_Foot':.54};duty,stride=(.65,.52) if name=='Walk' else (.48,.58);err=[];vertical=[]
   for n,o in offsets.items():
    u=(t/t[-1]+o)%1;sel=u<duty;foot=p[:,names.index(n),:];target=-stride/2+stride*u[sel]/duty;actual=foot[sel,0]-asset.g['nodes'][asset.g['skins'][0]['joints'][names.index(n)]]['translation'][0];err.extend(abs(actual-target));vertical.extend(abs(foot[sel,2]-asset.g['nodes'][asset.g['skins'][0]['joints'][names.index(n)]]['translation'][2]))
   report[name]['stance_pivot_horizontal_error_max']=float(max(err));report[name]['stance_pivot_vertical_error_max']=float(max(vertical))
 return report,poses,h,{'vertices':len(v),'triangles':len(f),'weight_normalization_error':float(abs(w.sum(axis=1)-1).max()),'joint_indices_valid':bool(j.max()<len(names))}
if __name__=='__main__':
 import sys
 baseline=Asset(sys.argv[1] if len(sys.argv)>1 else P/'baseline_v5.glb');current=Asset(P/'dragon_v6_animated.glb');old,op,oh,om=measure(baseline);new,np_,nh,nm=measure(current);links=[('Idle',0,'Takeoff',0),('Takeoff',-1,'Fly',0),('Fly',0,'Landing',0),('Landing',-1,'Idle',0)];trans={f'{a}->{b}':float(abs(np_[a][i]-np_[b][j]).max()) for a,i,b,j in links};gates={'geometry_and_skin_identical':oh==nh,'legacy_clip_transforms_preserved':all(np.max(abs(op[c]-np_[c]))<1e-6 for c in old),'loop_continuity':all(x['loop_transform_error']<1e-6 for x in new.values() if x['loop']),'transition_endpoint_match':all(x<1e-6 for x in trans.values()),'finite':all(x['finite'] for x in new.values()),'ground_penetration_under_0_04':all(x['maximum_ground_penetration']<.04 for x in new.values()),'weights_valid':nm['joint_indices_valid'] and nm['weight_normalization_error']<1e-6};out={'baseline':old,'candidate':new,'mesh':nm,'geometry_skin_sha256':nh,'transitions':trans,'gates':gates,'notes':['Edge strain sampled on 24000 randomly selected triangle edges, 21 exported keyframes per clip; not a collision test.','Stance pivot error is IK target tracking, not a full mesh contact or world-space foot sliding measurement.','Units are authored model units, not calibrated physical meters.','Takeoff/landing match poses, not necessarily velocities; not aerodynamics.']};(P/'monitor.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
