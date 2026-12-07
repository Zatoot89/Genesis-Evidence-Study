import numpy as np
from scipy.spatial.transform import Rotation,Slerp

def ease5(u):
 u=np.clip(u,0,1);return u**3*(10-15*u+6*u*u)
def blend(a,b,u):
 u=float(np.clip(u,0,1));out=a*(1-u)+b*u
 r=Rotation.from_matrix(a[:,:3,:3]);s=Rotation.from_matrix(b[:,:3,:3]);out[:,:3,:3]=(r*Rotation.from_rotvec((r.inv()*s).as_rotvec()*u)).as_matrix();return out

def trajectory(t):
 if t<1.2:return 0.,0.
 if t<3.2:
  u=(t-1.2)/2;return -2.8*u*u,2.6*ease5(u)
 if t<10.2:
  u=(t-3.2)/7;return -2.8-2.8*(t-3.2),2.6+.13*np.sin(2*np.pi*(t-3.2)/1.4)*np.sin(np.pi*u)**3
 if t<12.2:
  u=(t-10.2)/2;return -22.4-5.6*(u-u*u/2),2.6*(1-ease5(u))
 return -25.2,0.
def airborne_bank(t):
 if not 3.2<t<10.2:return 0.
 u=(t-3.2)/7;return np.deg2rad(7)*np.sin(2*np.pi*u)*np.sin(np.pi*u)**2
