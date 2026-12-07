"""Closed polygon solids and parametric assemblies. Z-up, metres; Shapely >=2.1."""
import numpy as np
import trimesh as tm
from shapely import constrained_delaunay_triangles
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
from architectural_surfaces_r01 import tapered_tube

def polygon_solid(outline,z,height,holes=()):
    if not np.isfinite([z,height]).all() or height<=0: raise ValueError('invalid height')
    p=orient(Polygon(outline,holes),sign=1.)
    if not p.is_valid or p.area<=0: raise ValueError('invalid polygon')
    vs=[];fs=[];idx={}
    def v(x,y,h):
        k=(float(x),float(y),float(h))
        if k not in idx:idx[k]=len(vs);vs.append(k)
        return idx[k]
    for t in constrained_delaunay_triangles(p).geoms:
        ring=list(orient(t,sign=1.).exterior.coords)[:-1]
        fs.extend([[v(x,y,z) for x,y in ring][::-1],[v(x,y,z+height) for x,y in ring]])
    for ring in (p.exterior,*p.interiors):
        cs=list(ring.coords)
        for (x,y),(X,Y) in zip(cs[:-1],cs[1:]):
            a,b,c,d=v(x,y,z),v(X,Y,z),v(X,Y,z+height),v(x,y,z+height);fs.extend([(a,b,c),(a,c,d)])
    m=tm.Trimesh(vs,fs,process=False)
    if not m.is_volume or not np.isclose(m.volume,p.area*height,rtol=1e-7,atol=1e-8):raise ValueError('invalid extrusion volume')
    return m

def cuboid(c,e):
    m=tm.creation.box(extents=e);m.apply_translation(c);return m

def rect(x,y,X,Y):return [(x,y),(X,y),(X,Y),(x,Y)]

def pool_components(bounds,deck,depth,wall=.22,steps=4):
    x,y,X,Y=bounds;outer=rect(*bounds);inner=rect(x+wall,y+wall,X-wall,Y-wall);bottom=deck-depth
    if min(X-x,Y-y)<=2*wall or min(depth,wall)<=0 or steps<1:raise ValueError('invalid basin')
    out=[('basin_wall',polygon_solid(outer,bottom,depth,[inner]),'pool_tile'),('basin_floor',polygon_solid(outer,bottom-wall,wall),'pool_tile')]
    run=min(.36,(X-x-2*wall)/(steps+1))
    for i in range(steps):out.append((f'entry_step_{i}',polygon_solid(rect(x+wall+i*run,y+wall,x+wall+(i+1)*run,Y-wall),bottom,depth*(steps-i)/(steps+1)),'pool_tile'))
    return out

def curved_stair(center,inner,outer,start,end,z0,z1,count,segments=8):
    if not 0<inner<outer or not 0<end-start<2*np.pi or z1<=z0 or count<3:raise ValueError('invalid stair')
    rise=(z1-z0)/count;thick=min(.11,rise*.8);da=(end-start)/count
    def xy(r,t):return np.c_[center[0]+r*np.cos(t),center[1]+r*np.sin(t)]
    out=[]
    for i in range(count):
        t=np.linspace(start+i*da,start+(i+1)*da,segments+1);z=z0+(i+1)*rise
        out.append((f'tread_{i:02}',polygon_solid(np.r_[xy(outer,t),xy(inner,t[::-1])],z-thick,thick),'wood'))
        for side,r in [('outer',outer-.07),('inner',inner+.07)]:
            q=xy(r,np.array([t.mean()]))[0];out.append((f'{side}_post_{i:02}',cuboid([*q,z+.47],[.036,.036,.94]),'bronze'))
    t=np.linspace(start,end,count*segments+1);z=z0+rise/2+(t-start)/(end-start)*(z1-z0)
    for side,r in [('outer',outer-.07),('inner',inner+.07)]:
        for label,offset,radius in [('stringer',-.18,.12),('handrail',.94,.038)]:
            m=tapered_tube(np.c_[xy(r,t),z+offset],np.full(len(t),radius),12);m.fix_normals();out.append((side+'_'+label,m,'bronze'))
    return out

def glazing(a,b,z0,z1,max_span=1.55,frame=.075,depth=.14,pane=.018):
    a,b=np.asarray(a,float),np.asarray(b,float);d=b-a;length=np.linalg.norm(d)
    if length<=frame*2 or z1-z0<=frame*3 or not 0<pane<depth or max_span<=frame:raise ValueError('invalid glazing')
    u=d/length;v=np.array([-u[1],u[0]]);m=np.eye(4);m[:2,0]=u;m[:2,1]=v;m[:2,3]=a
    xs=np.linspace(0,length,int(np.ceil(length/max_span))+1);zs=[z0,z1] if z1-z0<3.5 else [z0,z0+(z1-z0)*.55,z1];out=[]
    def part(n,x,z,w,h,dd,k):
        q=cuboid([x,0,z],[w,dd,h]);q.apply_transform(m);out.append((n,q,k))
    for i,x in enumerate(xs):part(f'mullion_{i}',x,(z0+z1)/2,frame,z1-z0,depth,'bronze')
    for j,z in enumerate(zs):part(f'transom_{j}',length/2,z,length-frame,frame,depth,'bronze')
    for i,(x,X) in enumerate(zip(xs[:-1],xs[1:])):
        for j,(z,Z) in enumerate(zip(zs[:-1],zs[1:])):part(f'pane_{i}_{j}',(x+X)/2,(z+Z)/2,X-x-frame,Z-z-frame,pane,'glass')
    return out
