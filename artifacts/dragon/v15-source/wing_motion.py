"""Reusable ray motion for flat world-space deformation matrices.
Pass explicit wrist indices, ray indices, pivots, side signs and radians phase.
"""
import numpy as np
from scipy.spatial.transform import Rotation
from motion import ease5

def apply_rays(m, layout, fold_deg=0., flex_deg=0., phase=0.):
 out=m.copy()
 for side,rank,idx,wrist,pivot in layout:
  factor=(4-rank)/4
  rot=Rotation.from_euler('zx',[-side*fold_deg*factor,-side*flex_deg*factor*np.sin(phase-rank*.32)],degrees=True).as_matrix()
  local=np.eye(4);local[:3,:3]=rot;local[:3,3]=pivot-rot@pivot
  out[idx]=m[wrist]@local
 return out

def scene_controls(t):
 # Fold while idle; open smoothly during anticipation; flex during flight;
 # fold after landing without changing old body/jaw paths.
 fold=24*(1-ease5(t/1.2)) if t<1.2 else (24*ease5((t-12.2)/.8) if t>=12.2 else 0.)
 flex=10*ease5((t-3.2)/.55)*(1-ease5((t-9.65)/.55)) if 3.2<=t<=10.2 else 0.
 return float(fold),float(flex),2*np.pi*(t-3.2)/1.4
