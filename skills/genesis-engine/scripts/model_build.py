"""Build two original rigid-jointed glTF quadrupeds using Python's standard library."""
import base64
import json
import math
from pathlib import Path
import struct

OUT = Path(__file__).resolve().parents[1] / 'assets/model'
TAU = math.tau


def build(species):
    lion = species == 'lion'
    data = bytearray()
    g = dict(asset=dict(version='2.0', generator='Genesis original procedural quadrupeds'),
             scene=0, scenes=[dict(nodes=[0])], nodes=[], meshes=[], materials=[],
             accessors=[], bufferViews=[], animations=[])
    coat = '#bd864d' if lion else '#bd572a'
    light = '#e3bb83' if lion else '#f6dcb8'
    dark = '#543723' if lion else '#392d2b'
    def accessor(values, typ, width, component=5126):
        while len(data) % 4:
            data.append(0)
        start = len(data)
        flat = [x for row in values for x in row]
        data.extend(struct.pack('<'+('f' if component == 5126 else 'H')*len(flat), *flat))
        view = len(g['bufferViews'])
        g['bufferViews'].append(dict(buffer=0,byteOffset=start,byteLength=len(data)-start))
        entry = dict(bufferView=view,componentType=component,count=len(values),type=typ,
                     min=list(map(min,zip(*values))),max=list(map(max,zip(*values))))
        g['accessors'].append(entry)
        return len(g['accessors'])-1
    def node(name,parent=None,pos=(0,0,0)):
        n = len(g['nodes'])
        g['nodes'].append(dict(name=name,translation=list(pos)))
        if parent is not None:
            g['nodes'][parent].setdefault('children',[]).append(n)
        return n
    def material(color):
        for i,m in enumerate(g['materials']):
            if m['name']==color:
                return i
        rgb = [int(color[k:k+2],16)/255 for k in [1,3,5]]
        rgb = [((v+0.055)/1.055)**2.4 if v>.04045 else v/12.92 for v in rgb]
        g['materials'].append(dict(name=color,pbrMetallicRoughness=dict(baseColorFactor=rgb+[1],metallicFactor=0,roughnessFactor=.92)))
        return len(g['materials'])-1
    def hull(parent,name,rings,color,axis='x',sides=10):
        # Each elliptical cross section specifies axial position, two center offsets and radii.
        points=[]
        for a,b,c,r,s in rings:
            for j in range(sides):
                u,v = b+max(.002,r)*math.cos(TAU*j/sides), c+max(.002,s)*math.sin(TAU*j/sides)
                points.append((a,u,v) if axis=='x' else (v,a,u))
        faces=[]
        for i in range(len(rings)-1):
            for j in range(sides):
                a=i*sides+j; b=i*sides+(j+1)%sides
                faces.extend([(a,b,b+sides),(a,b+sides,a+sides)])
        for j in range(1,sides-1):
            faces.extend([(0,j+1,j),((len(rings)-1)*sides,(len(rings)-1)*sides+j,(len(rings)-1)*sides+j+1)])
        positions=[]; normals=[]
        for f in faces:
            p,q,r=[points[k] for k in f]
            u=[y-x for x,y in zip(p,q)]; v=[y-x for x,y in zip(p,r)]
            cross=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
            mag=math.hypot(*cross) or 1
            positions.extend((p,q,r)); normals.extend([tuple(x/mag for x in cross)]*3)
        n=node(name,parent)
        g['nodes'][n]['mesh']=len(g['meshes'])
        g['meshes'].append(dict(name=name,primitives=[dict(attributes=dict(POSITION=accessor(positions,'VEC3',3),NORMAL=accessor(normals,'VEC3',3)),material=material(color))]))
    def oval(parent,name,center,size,color,sides=9):
        x,y,z=center; a,b,c=size
        hull(parent,name,[(x+a*t,y,z,b*math.sqrt(1-t*t),c*math.sqrt(1-t*t)) for t in [-1,-.72,-.2,.48,.82,1]],color,sides=sides)
    root=node('Root'); body=node('Spine',root,(0,.88,0))
    if not lion: g['nodes'][root]['scale']=[.77,.75,.74]
    hull(body,'Barrel',[(-1,.08,0,.12,.13),(-.83,.09,0,.34,.28),(-.56,.09,0,.36,.32),(-.05,.09,0,.28,.25),(.38,.12,0,.38,.32),(.68,.17,0,.36,.31),(.85,.22,0,.21,.22)],coat)
    neck=node('Neck',body,(.58,.23,0))
    oval(neck,'Ruff',(.15,.13,0),(.44,.48,.34) if lion else (.34,.32,.26),'#92572d' if lion else light)
    head=node('Head',neck,(.35,.37,0))
    if lion:
        oval(head,'Mane',(0,.015,0),(.37,.42,.36),'#87512f')
        for j in range(12):
            a=j*TAU/12
            y,z=.28*math.cos(a),.29*math.sin(a)
            hull(head,'Mane lock '+str(j),[(-.43,y-.12,z,.018,.015),(-.23,y,z,.12,.11),(.05,y+.035,z,.12,.11),(.16,y+.015,z,.05,.04)],['#a56937','#8c542e','#b07942'][j%3],sides=6)
    oval(head,'Cranium',(.18,.04,0),(.29,.26,.235),coat)
    for sign in [-1,1]:
        z=.166*sign
        if lion:
            oval(head,'Round ear',(.07,.269,z),(.08,.108,.068),coat)
            oval(head,'Ear inset',(.117,.278,z),(.048,.069,.05),dark)
        else:
            hull(head,'Pointed ear',[(.20,z,.06,.095,.11),(.32,z*1.1,.055,.07,.08),(.52,z*1.24,.01,.006,.006)],coat,'y')
        oval(head,'Brow',(.36,.125,z),(.085,.055,.058),coat)
        oval(head,'Eye',(.393,.093,z*1.08),(.041,.034,.031),'#312b23')
        oval(head,'Eye glint',(.417,.101,z*1.15),(.012,.013,.011),'#ebbc71',6)
        oval(head,'Whisker pad',(.43,-.035,z*.48),(.135 if lion else .18,.091,.106),light)
    oval(head,'Jaw',(.405,-.115,0),(.14,.06,.108),light)
    oval(head,'Nose',(.531 if lion else .594,.004,0),(.055,.054,.088),dark)
    legs=[]
    for front in [False,True]:
        for sign in [-1,1]:
            x=.52 if front else -.68
            z=sign*.207
            upper=node(('Fore' if front else 'Hind')+(' L' if sign==1 else ' R'),body,(x,.10,z))
            knee_x=-.055 if front else .14
            lower=node('Forearm' if front else 'Hock',upper,(knee_x,-.48,0))
            paw=node('Paw',lower,(-knee_x,-.423,0))
            hull(upper,'Shoulder' if front else 'Haunch',[(-.5,0,knee_x,.084,.087),(-.31,0,knee_x,.12,.14),(-.07,0,0,.145,.19),(.15,0,0,.11,.145),(.24,0,0,.035,.045)],coat,'y')
            hull(lower,'Shank',[(-.43,0,-knee_x,.062,.064),(-.26,0,-knee_x-.045,.065,.077),(-.10,0,-.025,.079,.087),(.045,0,0,.084,.088)],coat if lion else dark,'y')
            oval(paw,'Foot',(.036,-.013,0),(.133,.066,.087),light if lion else dark)
            legs.append((upper,lower,paw,front,sign))
    tail=node('Tail base',body,(-.87,.14,0))
    hull(tail,'Tail',[(-.52,-.25,0,.087 if not lion else .053,.065),(-.23,-.11,0,.13 if not lion else .062,.095 if not lion else .06),(0,0,0,.09,.08)],coat)
    tip=node('Tail end',tail,(-.48,-.24,0))
    hull(tip,'Tail plume',[(-.57,.04,0,.014,.012),(-.42,-.008,0,.117 if not lion else .092,.08),(-.25,-.035,0,.145 if not lion else .06,.11 if not lion else .048),(0,0,0,.089 if not lion else .054,.065)],dark if lion else light)
    def animate(name,period):
        times=[i*period/24 for i in range(25)]
        time_id=accessor([(t,) for t in times],'SCALAR',1)
        channels=[]; samplers=[]
        def track(n,path,fn):
            rows=[fn(i*TAU/24) for i in range(25)]
            samplers.append(dict(input=time_id,output=accessor(rows,'VEC4' if path=='rotation' else 'VEC3',len(rows[0])),interpolation='LINEAR'))
            channels.append(dict(sampler=len(samplers)-1,target=dict(node=n,path=path)))
        def rot(n,axis,fn):
            def value(t):
                angle=fn(t)/2; q=[0,0,0,math.cos(angle)]; q[axis]=math.sin(angle); return q
            track(n,'rotation',value)
        walk=name=='Walk'
        track(body,'translation',lambda t:(0,.88+((-.18+.012*math.cos(2*t)) if walk and lion else .018*math.cos(2*t) if walk else .009*math.sin(t)),0))
        rot(head,2,lambda t:.033*math.sin(t*(2 if walk else 1)))
        rot(tail,1,lambda t:.18*math.sin(t)); rot(tip,1,lambda t:.23*math.sin(t-.8))
        if walk:
            for upper,lower,paw,front,sign in legs:
                phase=(math.pi if sign<0 else 0)+(2.3 if front else 0)
                def upper_angle(t): return .31*math.sin(t+phase)
                def lower_angle(t): return -.44*max(0,math.cos(t+phase))
                if lion:
                    knee_x = -.055 if front else .14
                    length_a = math.hypot(knee_x, .48)
                    length_b = math.hypot(knee_x, .423)
                    rest_a = math.atan2(knee_x, .48)
                    rest_b = math.atan2(-knee_x, .423)
                    stance = .625
                    stride = period * stance
                    def solve(t):
                        cycle = ((t + phase) / TAU) % 1
                        if cycle < stance:
                            x = stride / 2 - period * cycle
                            lift = 0
                        else:
                            u = (cycle - stance) / (1 - stance)
                            x = stride * (u*u*(3-2*u) - .5)
                            lift = .16 * math.sin(math.pi*u)**2
                        down = .80 + .012*math.cos(2*t) - .079 - lift
                        cosine = (x*x + down*down - length_a**2 - length_b**2)/(2*length_a*length_b)
                        bend = math.acos(max(-1,min(1,cosine))) * (1 if front else -1)
                        angle = math.atan2(x,down) - math.atan2(length_b*math.sin(bend),length_a+length_b*math.cos(bend))
                        return angle-rest_a, bend+rest_a-rest_b
                    def upper_angle(t): return solve(t)[0]
                    def lower_angle(t): return solve(t)[1]
                rot(upper,2,upper_angle); rot(lower,2,lower_angle)
                rot(paw,2,lambda t:-upper_angle(t)-lower_angle(t))
        g['animations'].append(dict(name=name,channels=channels,samplers=samplers))
    animate('Walk',1.12); animate('Idle',3.2)
    g['buffers']=[dict(byteLength=len(data))]
    j=json.dumps(g,separators=(',',':')).encode(); j+=b' '*(-len(j)%4)
    data+=b'\0'*(-len(data)%4)
    return struct.pack('<4sII',b'glTF',2,28+len(j)+len(data))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(data),b'BIN\0')+data

if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    embedded={}
    for species in ['lion','fox']:
        blob=build(species); (OUT/(species+'.glb')).write_bytes(blob)
        embedded[species]=base64.b64encode(blob).decode()
    (OUT/'models.js').write_text('window.GENESIS_MODELS='+json.dumps(embedded,separators=(',',':'))+';\n')
