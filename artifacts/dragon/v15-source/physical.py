"""V15: quasi-static membrane constraint projection and damped landing response.
Units are model units; no claims of calibrated animal biomechanics.
"""
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
import re
from monitor import deform
from motion import ease5

class MembraneSolver:
 def __init__(self,asset,v,f):
  panels={}; veins=[]; offset=0
  for n in asset.g['nodes']:
   if 'mesh' not in n:continue
   p=asset.g['meshes'][n['mesh']]['primitives'][0]; vv=asset.acc(p['attributes']['POSITION']); count=len(vv); name=n['name']; match=re.fullmatch(r'membrane(-?1)_(\d)',name)
   if match:panels[tuple(map(int,match.groups()))]=(offset,count,p)
   match=re.fullmatch(r'vein(-?1)_(\d)_\d+',name)
   if match:veins.append((tuple(map(int,match.groups())),offset,count))
   offset+=count
  self.ids=np.concatenate([np.arange(o,o+c) for o,c,p in panels.values()]); self.rest=v[self.ids].astype(float); self.pin=np.zeros(len(self.ids),bool); self.edges=[]; maps={}; k=0
  for key,(o,c,p) in panels.items():
   assert c==43*25
   # Anchored along the two ray boundaries and root; trailing edge can relax.
   pin=np.zeros((43,25),bool);pin[:,0]=pin[:,-1]=True;pin[0,:]=True
   self.pin[k:k+c]=pin.ravel();ff=asset.acc(p['indices']).reshape(-1,3).astype(int)
   e=np.unique(np.sort(np.concatenate([ff[:,[0,1]],ff[:,[1,2]],ff[:,[2,0]]]),axis=1),axis=0);self.edges.append(e+k);maps[key]=(k,c);k+=c
  e=np.concatenate(self.edges);r=np.linalg.norm(self.rest[e[:,0]]-self.rest[e[:,1]],axis=1);self.edges=e[r>1e-4];self.length=r[r>1e-4];self.free=(~self.pin).astype(float);a,b=self.edges.T;self.den=self.free[a]+self.free[b];self.degree=np.maximum(1,np.bincount(self.edges.ravel(),minlength=len(self.ids)));self.transfers=[]
  for key,o,c in veins:
   k,n=maps[key];ds,ii=cKDTree(self.rest[k:k+n]).query(v[o:o+c],k=4);q=1/np.maximum(ds,1e-5)**2;q/=q.sum(1,keepdims=True);self.transfers.append((slice(o,o+c),ii+k,q))
 def strain(self,pts):
  a,b=self.edges.T;return np.abs(np.linalg.norm(pts[self.ids[a]]-pts[self.ids[b]],axis=1)/self.length-1)
 def correct(self,pts,iterations=32,stiffness=.85,tether=.035,max_shift=.16):
  src=pts[self.ids].copy();x=src.copy();a,b=self.edges.T
  for _ in range(iterations):
   d=x[b]-x[a];l=np.linalg.norm(d,axis=1);corr=d*((l-self.length)/np.maximum(l,1e-9)/np.maximum(self.den,1))[:,None];corr[self.den==0]=0
   delta=np.stack([np.bincount(a,weights=corr[:,k]*self.free[a],minlength=len(x))-np.bincount(b,weights=corr[:,k]*self.free[b],minlength=len(x)) for k in range(3)],axis=1)
   x+=stiffness*delta/self.degree[:,None];x+=tether*(src-x)*self.free[:,None];d=x-src;l=np.linalg.norm(d,axis=1);x=src+d*np.minimum(1,max_shift/np.maximum(l,1e-9))[:,None];x[self.pin]=src[self.pin]
  out=pts.copy();delta=x-src;out[self.ids]=x
  for sl,ii,q in self.transfers:out[sl]+=np.sum(delta[ii]*q[:,:,None],axis=1)
  return out

def align(a,b):
 a=a/max(np.linalg.norm(a),1e-12);b=b/max(np.linalg.norm(b),1e-12);cross=np.cross(a,b);n=np.linalg.norm(cross);d=np.clip(a@b,-1,1)
 if n<1e-10:
  if d>0:return np.eye(3)
  cross=np.cross(a,np.eye(3)[np.argmin(abs(a))]);return Rotation.from_rotvec(np.pi*cross/np.linalg.norm(cross)).as_matrix()
 return Rotation.from_rotvec(cross/n*np.arctan2(n,d)).as_matrix()

class LandingResponse:
 def __init__(self,asset):
  self.piv=np.array([asset.g['nodes'][n]['translation'] for n in asset.g['skins'][0]['joints']]);self.legs=[(7,8,9),(10,11,12),(15,16,17),(18,19,20)]
 def compression(self,t,duration=.8,omega=13.,speed=2.6):
  # Critically damped unit-mass impulse response, smoothly gated to zero.
  if not 0<t<duration:return 0.
  return speed*t*np.exp(-omega*t)*(1-ease5(t/duration))
 def apply(self,M,t,**kwargs):
  c=self.compression(t,**kwargs)
  if c==0:return M.copy()
  out=M.copy();p=np.einsum('nij,nj->ni',M[:,:3,:3],self.piv)+M[:,:3,3];out[:,:3,3]-=[0,0,c]
  for u,l,f in self.legs:
   A=p[u]-[0,0,c];B=p[l];C=p[f];a=np.linalg.norm(B-p[u]);b=np.linalg.norm(C-B);axis=C-A;d=np.linalg.norm(axis);unit=axis/max(d,1e-10);d_safe=np.clip(d,abs(a-b)+1e-7,a+b-1e-7);along=(a*a-b*b+d_safe*d_safe)/(2*d_safe);height=np.sqrt(max(0,a*a-along*along));normal=B-p[u];normal-=unit*(normal@unit)
   if np.linalg.norm(normal)<1e-9:normal=np.cross(unit,[0,1,0])
   mid=A+along*unit+height*normal/max(np.linalg.norm(normal),1e-10)
   for idx,old,new,start in [(u,B-p[u],mid-A,A),(l,C-B,C-mid,mid)]:
    R=align(old,new)@M[idx,:3,:3];out[idx,:3,:3]=R;out[idx,:3,3]=start-R@self.piv[idx]
   out[f]=M[f] # exact planted foot transformation
  return out
