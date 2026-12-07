"""Estimate paw travel near ground on the bundled Walk clip at its exported keyframes."""
import argparse
import json
import struct
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation

def measure(path, speed):
    raw = path.read_bytes()
    size = struct.unpack_from('<I', raw, 12)[0]
    doc = json.loads(raw[20:20+size])
    def read(index):
        acc = doc['accessors'][index]
        view = doc['bufferViews'][acc['bufferView']]
        if acc['componentType'] != 5126 or view.get('byteStride'):
            raise ValueError('Expected tightly packed floats')
        width = {'VEC3':3, 'VEC4':4, 'SCALAR':1}[acc['type']]
        return np.frombuffer(raw, dtype='<f4', offset=28+size+view.get('byteOffset',0)+acc.get('byteOffset',0),
                             count=acc['count']*width).reshape(-1,width)
    clip = next(a for a in doc['animations'] if a['name']=='Walk')
    nodes = doc['nodes']
    paths = {}
    clock = None
    for ch in clip['channels']:
        sampler = clip['samplers'][ch['sampler']]
        times = read(sampler['input']).ravel()
        if clock is not None and not np.array_equal(times, clock):
            raise ValueError('Expected shared key times')
        clock = times
        paths[ch['target']['node'],ch['target']['path']] = read(sampler['output'])
    paws = {i:[] for i,n in enumerate(nodes) if n['name']=='Paw'}
    for k,t in enumerate(clock):
        def visit(i,parent):
            n = nodes[i]
            def value(field,default):
                track = paths.get((i,field))
                return n.get(field,default) if track is None else track[k]
            local = np.eye(4)
            local[:3,:3] = Rotation.from_quat(value('rotation',[0,0,0,1])).as_matrix() @ np.diag(value('scale',[1,1,1]))
            local[:3,3] = value('translation',[0,0,0])
            world = parent @ local
            if i in paws:
                point = world @ [.036,-.079,0,1]
                paws[i].append([point[0]+speed*t,point[1]])
            for child in n.get('children',[]):
                visit(child,world)
        for root in doc['scenes'][doc['scene']]['nodes']:
            visit(root,np.eye(4))
    if len(paws)!=4:
        raise ValueError('Expected four named paw nodes')
    rows=[]
    for i,xy in paws.items():
        x,y=np.array(xy).T
        near=y<=min(y)+.02
        pairs=near[:-1]&near[1:]
        rows.append(dict(node=i, estimated_stance_intervals=int(pairs.sum()),
                         cumulative_abs_horizontal_travel_m=float(abs(np.diff(x))[pairs].sum())))
    return dict(clip='Walk',speed_m_s=speed,cycle_s=float(clock[-1]-clock[0]),paws=rows,
                scope='Estimated stance within 2 cm of each foot minimum; sample at keyframes. Speed is a scenario input.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('asset',type=Path);p.add_argument('--speed',required=True,type=float)
    a=p.parse_args();print(json.dumps(measure(a.asset,a.speed),indent=2))
