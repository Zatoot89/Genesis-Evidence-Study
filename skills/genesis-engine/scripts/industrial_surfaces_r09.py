"""Analytic sectional solids and subtractive cavities. Coordinates in metres."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from skimage.measure import marching_cubes
import trimesh as tm
class SectionSolid:
 def __init__(self, stations, exponent=3.5):
  self.s=np.asarray(stations,float);self.p=exponent
  if self.s.ndim!=2 or self.s.shape[1]!=4 or np.any(np.diff(self.s[:,0])<=0) or np.any(self.s[:,1]<=0) or np.any(self.s[:,3]<=self.s[:,2]) or exponent<1:raise ValueError('invalid sections')
  self.f=PchipInterpolator(self.s[:,0],self.s[:,1:],axis=0)
 def __call__(self,x,y,z):
  a,b=self.s[[0,-1],0];w,lo,hi=np.moveaxis(self.f(np.clip(x,a,b)),-1,0);r=(hi-lo)/2;mid=(hi+lo)/2
  return np.maximum(((abs(y/w)**self.p+abs((z-mid)/r)**self.p)**(1/self.p)-1)*np.minimum(w,r),np.maximum(a-x,x-b))
def wheel_void(x,y,z,axle,center_z,radius,inner_y):
 return np.maximum(np.hypot(x-axle,z-center_z)-radius,inner_y-abs(y))
def subtract(base,cutters):
 def field(x,y,z):
  f=base(x,y,z)
  for c in cutters:f=np.maximum(f,-c(x,y,z))
  return f
 return field
def mesh_field(field,bounds,step=.025):
 bounds=np.asarray(bounds,float)
 if bounds.shape!=(2,3) or np.any(bounds[1]<=bounds[0]) or step<=0:raise ValueError('invalid bounds')
 axes=[np.linspace(a,b,int(np.ceil((b-a)/step))+1) for a,b in zip(*bounds)];sp=[a[1]-a[0] for a in axes];x,y,z=np.meshgrid(*axes,indexing='ij',sparse=True);v=np.asarray(field(x,y,z),np.float32)
 if not np.isfinite(v).all() or min(v[0].min(),v[-1].min(),v[:,0].min(),v[:,-1].min(),v[:,:,0].min(),v[:,:,-1].min())<=0:raise ValueError('surface crosses grid boundary')
 p,f,_,_=marching_cubes(v,0,spacing=sp,allow_degenerate=False);m=tm.Trimesh(p+bounds[0],f,process=False);m.fix_normals();return m
