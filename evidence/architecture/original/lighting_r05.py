"""R05 deterministic illumination sampling and GGX BRDF (linear RGB)."""
import numpy as np
from numba import njit,prange

def unit(x): return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-12)
def frame(n):
    a=np.zeros_like(n); a[:,2]=1; a[np.abs(n[:,2])>.95]=[1,0,0]
    t=unit(np.cross(a,n)); return t,np.cross(n,t)
def cosine_direction(n,i,count):
    u=(i+.5)/count; phi=2*np.pi*((i*.61803398875)%1); t,b=frame(n)
    return unit(np.sqrt(u)*(np.cos(phi)*t+np.sin(phi)*b)+np.sqrt(1-u)*n)
def sun_direction(s,i,count,radius=.018):
    t,b=frame(s[None]); r=np.sqrt((i+.5)/count)*np.tan(radius); phi=i*2.399963229728653
    return unit(s+r*(np.cos(phi)*t[0]+np.sin(phi)*b[0]))
def ggx(n,v,l,base,metal,rough):
    h=unit(v+l); nl=np.maximum(np.sum(n*l,axis=-1),0); nv=np.maximum(np.sum(n*v,axis=-1),1e-5)
    nh=np.maximum(np.sum(n*h,axis=-1),0); vh=np.clip(np.sum(v*h,axis=-1),0,1)
    a2=np.maximum(rough,.045)**4; D=a2/(np.pi*np.maximum((nh*nh*(a2-1)+1)**2,1e-12))
    vis=.5/np.maximum(nl*np.sqrt(nv*nv*(1-a2)+a2)+nv*np.sqrt(nl*nl*(1-a2)+a2),1e-7)
    f0=.04*(1-metal[:,None])+base*metal[:,None]; F=f0+(1-f0)*(1-vh[:,None])**5
    return ((1-F)*(1-metal[:,None])*base/np.pi+F*(D*vis)[:,None])*nl[:,None]

@njit(cache=True,parallel=True)
def trace_fast(orig,dirs,v,f,n,m,bb,nodes,order,ignore=-999):
    count=len(orig); dist=np.full(count,1e9); norm=np.zeros((count,3)); mat=np.full(count,-1,np.int16)
    for i in prange(count):
        ox,oy,oz=orig[i]; dx,dy,dz=dirs[i]
        ix=1/dx if abs(dx)>1e-12 else (1e12 if dx>=0 else -1e12)
        iy=1/dy if abs(dy)>1e-12 else (1e12 if dy>=0 else -1e12)
        iz=1/dz if abs(dz)>1e-12 else (1e12 if dz>=0 else -1e12)
        stack=np.empty(128,np.int32); size=1; stack[0]=0; best=1e9
        while size:
            size-=1; j=stack[size]; x0=(bb[j,0]-ox)*ix; x1=(bb[j,3]-ox)*ix; y0=(bb[j,1]-oy)*iy; y1=(bb[j,4]-oy)*iy; z0=(bb[j,2]-oz)*iz; z1=(bb[j,5]-oz)*iz
            if min(best,max(x0,x1),max(y0,y1),max(z0,z1))<max(0.,min(x0,x1),min(y0,y1),min(z0,z1)): continue
            if nodes[j,3]==0:
                stack[size]=nodes[j,0]; stack[size+1]=nodes[j,1]; size+=2; continue
            for k in range(nodes[j,2],nodes[j,2]+nodes[j,3]):
                fi=order[k]; ia,ib,ic=f[fi]
                if m[ia]==ignore: continue
                ax,ay,az=v[ia]; e1x=v[ib,0]-ax; e1y=v[ib,1]-ay; e1z=v[ib,2]-az; e2x=v[ic,0]-ax; e2y=v[ic,1]-ay; e2z=v[ic,2]-az
                px=dy*e2z-dz*e2y; py=dz*e2x-dx*e2z; pz=dx*e2y-dy*e2x; det=e1x*px+e1y*py+e1z*pz
                if abs(det)<1e-12: continue
                sx=ox-ax; sy=oy-ay; sz=oz-az; u=(sx*px+sy*py+sz*pz)/det
                if u<0 or u>1: continue
                qx=sy*e1z-sz*e1y; qy=sz*e1x-sx*e1z; qz=sx*e1y-sy*e1x; w=(dx*qx+dy*qy+dz*qz)/det
                if w<0 or u+w>1: continue
                t=(e2x*qx+e2y*qy+e2z*qz)/det
                if t>1e-5 and t<best:
                    best=t; dist[i]=t; mat[i]=m[ia]
                    for a in range(3):norm[i,a]=n[ia,a]*(1-u-w)+n[ib,a]*u+n[ic,a]*w
    return dist,norm,mat

def integrate(q,nn,geom,view,base,rough,metal,*,trace,sky,surface,sun,light,glass_id=-999,samples=12,refined=True):
    """Reusable direct + approximate diffuse bounce integrator.

    Callback contracts: trace(origins,directions,ignored_material_id) returns
    distances, interpolated normals, material IDs (-1 miss); sky(dirs) returns
    linear RGB radiance; surface(positions,normals,ids) returns linear albedo
    and metalness. Geometry in scene units (bias .006, AO radius 1.25 metres
    for this study). Unit normals/view vectors; samples positive. No full
    path transport or calibrated photometric units. Glass is ignored in shadows.
    """
    if not isinstance(samples,int) or samples<1: raise ValueError('samples must be a positive integer')
    light=np.asarray(light); origin=q+geom*.006; direct=np.zeros_like(base)
    for i in range(4):
        l=sun_direction(sun,i,4); ld=np.broadcast_to(l,q.shape); visible=np.zeros(len(q)); sel=(nn@l>0)&(geom@l>0)
        if sel.any():
            _,_,mi=trace(origin[sel],ld[sel],glass_id);visible[sel]=mi<0
        direct+=ggx(nn,view,ld,base,metal,rough)*(visible[:,None]*light)/4
    indirect=np.zeros_like(base); openness=np.zeros(len(q)); scale=1.65 if refined else 1.05
    for i in range(samples):
        d=cosine_direction(geom,i,samples); t,bn,mi=trace(origin,d,glass_id); hit=mi>=0; openness+=np.where(hit,1-np.exp(-t/1.25),1)/samples
        incoming=sky(d)*scale
        if hit.any():
            pos=origin[hit]+t[hit,None]*d[hit]; n2=unit(bn[hit]);n2*=np.where(np.sum(n2*d[hit],1)>0,-1,1)[:,None]; b2,m2=surface(pos,n2,mi[hit])
            cos=np.maximum(n2@sun,0); vis=np.zeros(len(pos)); sel=cos>0
            if sel.any():
                _,_,shadow=trace(pos[sel]+n2[sel]*.006,np.broadcast_to(sun,pos[sel].shape),glass_id);vis[sel]=shadow<0
            if refined:
                sky_fill=np.zeros_like(b2)
                for j in range(3):
                    sd=cosine_direction(n2,j,3); _,_,si=trace(pos+n2*.006,sd,glass_id);sky_fill+=np.where((si<0)[:,None],sky(sd)*scale,.12)/3
                incoming[hit]=b2*(1-m2[:,None])*((cos*vis)[:,None]*light/np.pi+sky_fill+.045)
            else: incoming[hit]=b2*(1-m2[:,None])*((cos*vis)[:,None]*light/np.pi+.075)
        indirect+=incoming/samples
    f0=.04*(1-metal[:,None])+base*metal[:,None];nv=np.clip(np.sum(nn*view,1),0,1);fres=f0+(1-f0)*(1-nv[:,None])**5
    refl=-view+2*np.sum(nn*view,1)[:,None]*nn;env=sky(refl)
    return direct+base*(1-metal[:,None])*(1-fres)*indirect+fres*env*(.15+.85*openness[:,None])*(1-.5*rough[:,None])
