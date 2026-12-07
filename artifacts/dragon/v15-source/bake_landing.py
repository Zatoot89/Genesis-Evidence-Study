"""Bake damped landing settle as extra GLB clip; preserve original channels and buffers."""
from pathlib import Path
import copy,struct,json,numpy as np
from scipy.spatial.transform import Rotation
from monitor import Asset
from physical import LandingResponse
P=Path(__file__).parent; A=Asset(P/'dragon_v14.glb');g=copy.deepcopy(A.g);buf=bytearray(A.b[:g['buffers'][0]['byteLength']]);joints=g['skins'][0]['joints'];response=LandingResponse(A);_,m,_=A.animation('Idle');ts=np.linspace(0,.8,49,dtype='f4');M=np.array([response.apply(m[0],float(t)) for t in ts]);M[-1]=m[0];bind=np.linalg.inv(A.acc(g['skins'][0]['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1));world=M@bind

def add(a,typ):
 a=np.ascontiguousarray(a,dtype='<f4');buf.extend(b'\0'*((-len(buf))%4));o=len(buf);buf.extend(a.tobytes());vi=len(g['bufferViews']);g['bufferViews'].append({'buffer':0,'byteOffset':o,'byteLength':a.nbytes});ai=len(g['accessors']);d={'bufferView':vi,'componentType':5126,'count':len(a),'type':typ}
 if typ=='SCALAR':d.update(min=[float(a.min())],max=[float(a.max())])
 g['accessors'].append(d);return ai

t=add(ts,'SCALAR');anim={'name':'Landing_DampedSettle','samplers':[],'channels':[]}
for k,n in enumerate(joints):
 q=Rotation.from_matrix(world[:,k,:3,:3]).as_quat()
 for i in range(1,len(q)):
  if q[i]@q[i-1]<0:q[i]*=-1
 for path,arr,typ in [('translation',world[:,k,:3,3],'VEC3'),('rotation',q,'VEC4')]:
  ai=add(arr,typ);si=len(anim['samplers']);anim['samplers'].append({'input':t,'output':ai,'interpolation':'LINEAR'});anim['channels'].append({'sampler':si,'target':{'node':n,'path':path}})
g['animations'].append(anim);g['buffers'][0]['byteLength']=len(buf);jb=json.dumps(g,separators=(',',':')).encode();jb+=b' '*((-len(jb))%4);buf.extend(b'\0'*((-len(buf))%4));out=struct.pack('<III',0x46546c67,2,12+8+len(jb)+8+len(buf))+struct.pack('<II',len(jb),0x4e4f534a)+jb+struct.pack('<II',len(buf),0x004e4942)+buf;(P/'dragon_v15.glb').write_bytes(out)
B=Asset(P/'dragon_v15.glb');_,reload,_=B.animation(anim['name']);r=json.loads((P/'validation.json').read_text());r['export']={'clips':len(B.g['animations']),'new_clip':anim['name'],'keyframes':len(ts),'max_matrix_roundtrip_error':float(abs(reload-M).max())};r['checks'].update({'baked_landing_roundtrip':r['export']['max_matrix_roundtrip_error']<1e-5,'original_animation_json_identical':A.g['animations']==B.g['animations'][:-1],'original_binary_prefix_identical':B.b[:A.g['buffers'][0]['byteLength']]==A.b[:A.g['buffers'][0]['byteLength']],'geometry_and_weights_identical':A.geometry()[-1]==B.geometry()[-1]});(P/'validation.json').write_text(json.dumps(r,indent=2));print(r['export'],r['checks'])
