"""Periodic procedural sandstone PBR maps, generated entirely in Python."""
import numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image
from pathlib import Path

def generate(size=2048,seed=731):
 r=np.random.default_rng(seed); y,x=np.mgrid[:size,:size].astype(np.float32)/size
 def noise(n):return map_coordinates(r.normal(size=(n,n)).astype(np.float32),[y*n,x*n],order=3,mode='grid-wrap')
 n4,n16,n64,n256=[noise(n) for n in (4,16,64,256)];fine=r.normal(size=(size,size)).astype(np.float32)
 strata=np.sin(2*np.pi*(y*9+.10*n4+.045*n16));crack=np.exp(-((n16+.18*n64)/.075)**2)*np.clip((n4-.25)*1.2,0,1);pores=np.clip(-n256-1.15,0,1.8)/1.8
 height=np.clip(.53+.075*n16+.045*n64+.018*n256+.012*fine+.025*strata-.13*crack-.07*pores,0,1)
 tone=np.clip(.78+.09*np.tanh(n4*.65+n16*.28)+.045*n16+.04*n64+.018*n256+.013*fine+.025*strata-.13*crack-.08*pores,.35,1)
 base=tone[...,None]*np.array([1,.79,.56],np.float32)
 dx=(np.roll(height,-1,1)-np.roll(height,1,1))*3.1;dy=(np.roll(height,-1,0)-np.roll(height,1,0))*3.1
 normal=np.stack([-dx,dy,np.ones_like(dx)],-1);normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
 rough=np.clip(.80+.10*n16+.055*n64+.06*pores,.51,.98);packed=np.stack([np.ones_like(rough),rough,np.zeros_like(rough)],-1)
 def img(a):return Image.fromarray(np.uint8(np.clip(a,0,1)*255+.5))
 return {'baseColor':img(base),'normal':img(normal*.5+.5),'roughness':img(rough),'metallicRoughness':img(packed),'height':img(height)}
if __name__=='__main__':
 p=Path(__file__).parent/'textures';p.mkdir(exist_ok=True)
 for k,im in generate().items():im.save(p/(k+'.png'))
