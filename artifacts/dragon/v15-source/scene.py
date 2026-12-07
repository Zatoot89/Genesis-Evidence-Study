from pathlib import Path
import numpy as np, vtk, subprocess, json, hashlib, sys
from scipy.spatial.transform import Rotation
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
from PIL import Image,ImageDraw,ImageFont
from monitor import Asset,deform
from motion import ease5,blend,trajectory,airborne_bank
from wing_motion import apply_rays,scene_controls
from physical import MembraneSolver, LandingResponse
P=Path(__file__).parent; A=Asset(P/'dragon_v14.glb');v,w,j,f,_=A.geometry();norm=[];col=[];morphs={};off=0
for ni,n in enumerate(A.g['nodes']):
 if 'mesh' not in n:continue
 p=A.g['meshes'][n['mesh']]['primitives'][0];a=p['attributes'];nn=A.acc(a['NORMAL']);norm.append(nn);col.append(A.acc(a['COLOR_0'])[:,:3]);cnt=len(nn)
 if 'targets' in p:morphs[ni]=(slice(off,off+cnt),A.acc(p['targets'][0]['POSITION']))
 off+=cnt
norm=np.concatenate(norm);col=np.concatenate(col)
layout=[(s,k,27+4*i+k,wi,np.array(A.g["nodes"][A.g["skins"][0]["joints"][wi]]["translation"])) for i,(s,wi) in enumerate([(-1,14),(1,22)]) for k in range(4)]
clips={n:A.animation(n) for n in ['Idle','Takeoff','Fly','Landing','Walk_Travel','Fire_Breath_Pose']}
fireclip=next(a for a in A.g['animations'] if a['name']=='Fire_Breath_Pose');controls={c['target']['node']:A.acc(fireclip['samplers'][c['sampler']]['output']).ravel() for c in fireclip['channels'] if c['target']['path']=='weights'}
def smooth(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def sample(n,t):
 ts,ms,_=clips[n];i=int(np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2));q=float(np.clip((t-ts[i])/(ts[i+1]-ts[i]),0,1));m=blend(ms[i],ms[i+1],q);return m,i,q
DURATION=16.6
def state(t):
 ft=None;x,z=trajectory(t)
 if t<1.2:
  idle,_,_=sample('Idle',0);prep,_,_=sample('Takeoff',.22)
  m=blend(idle,prep,.42*np.sin(np.pi*t/1.2)**2);label='01 / ANTICIPATION'
 elif t<3.2:
  m,_,_=sample('Takeoff',t-1.2);label='02 / TAKEOFF'
 elif t<10.2:
  m,_,_=sample('Fly',(t-3.2)%1.4);label='03 / POWERED FLIGHT'
  bank=Rotation.from_rotvec([airborne_bank(t),0,0]).as_matrix();pivot=np.array([0,0,1.65]);m[:,:3,:3]=bank@m[:,:3,:3];m[:,:3,3]=(m[:,:3,3]-pivot)@bank.T+pivot
  if 5.6<=t<=8.6:
   ft=t-5.6;fm,_,_=sample('Fire_Breath_Pose',ft);m[23:27]=(m[2]@np.linalg.inv(fm[2]))@fm[23:27];label='04 / FIRE BREATH'
 elif t<12.2:
  m,_,_=sample('Landing',t-10.2);label='05 / LANDING'
 else:
  tt=t-12.2;m,_,_=sample('Walk_Travel',tt%2);x-=.80003017*int(tt//2);label='06 / THE ADVANCE'
  if tt<.6:
   im,_,_=sample('Idle',0);m=blend(im,m,ease5(tt/.6))
 m=apply_rays(m,layout,*scene_controls(t));m[:,:3,3]+=[x,0,z];return m,label,ft

baseline_state=state
solver=MembraneSolver(A,v,f); landing=LandingResponse(A)
def state(t):
 m,label,ft=baseline_state(t)
 return landing.apply(m,t-12.2),label,ft

ren=vtk.vtkRenderer();ren.SetBackground(.21,.25,.31);ren.SetBackground2(.69,.45,.29);ren.GradientBackgroundOn();ren.AutomaticLightCreationOff();win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(ren);W,H=480,270;win.SetSize(W,H);win.SetMultiSamples(0)
def poly(verts,faces,colors=None):
 p=vtk.vtkPolyData();pts=vtk.vtkPoints();pts.SetData(numpy_to_vtk(np.asarray(verts,dtype='f4'),deep=True));p.SetPoints(pts);ca=vtk.vtkCellArray();ca.SetCells(len(faces),numpy_to_vtkIdTypeArray(np.c_[np.full(len(faces),3),faces].astype(np.int64).ravel(),deep=True));p.SetPolys(ca)
 if colors is not None:p.GetPointData().SetScalars(numpy_to_vtk(np.asarray(colors),deep=True))
 return p,pts
def actor_for(p,color=None,flat=False):
 mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(p);mapper.SetColorModeToDirectScalars();a=vtk.vtkActor();a.SetMapper(mapper);pr=a.GetProperty();pr.SetAmbient(.30);pr.SetDiffuse(.75);pr.SetSpecular(.09);pr.SetInterpolationToFlat() if flat else pr.SetInterpolationToPhong()
 if color:pr.SetColor(*color)
 ren.AddActor(a);return a
pd,pts=poly(v,f,col);pd.GetPointData().SetNormals(numpy_to_vtk(norm,deep=True));dragon=actor_for(pd);dragon.GetProperty().SetAmbient(.40);dragon.GetProperty().SetSpecular(.25);dragon.GetProperty().SetSpecularPower(25)
for pos,color,intensity in [((-20,-9,14),(1,.76,.55),1.1),((5,8,9),(.55,.72,1),.70),((0,-8,5),(.90,.91,1),.55)]:
 l=vtk.vtkLight();l.SetLightTypeToSceneLight();l.SetPosition(*pos);l.SetFocalPoint(0,0,1);l.SetColor(*color);l.SetIntensity(intensity);ren.AddLight(l)
rng=np.random.default_rng(73)
xx=np.linspace(-90,65,156);yy=np.linspace(-40,65,106);X,Y=np.meshgrid(xx,yy);edge=np.clip((np.abs(Y)-4)/14,0,1);Z=-.04+edge*(.65*np.sin(X*.26)*np.cos(Y*.32)+.5*np.cos(X*.15+Y*.52)+.32*rng.normal(size=X.shape));Z+=np.maximum(Y-12,0)*.045
verts=np.c_[X.ravel(),Y.ravel(),Z.ravel()];a=np.arange((len(yy)-1)*len(xx)).reshape(len(yy)-1,len(xx))[:,:-1].ravel();faces=np.r_[np.c_[a,a+1,a+len(xx)],np.c_[a+1,a+len(xx)+1,a+len(xx)]];shade=(.65+.14*np.sin(X*.8)*np.sin(Y*.9)+.12*rng.random(X.shape)).ravel();colors=np.clip(shade[:,None]*[111,99,86],0,255).astype('u1');ground,_=poly(verts,faces,colors);actor_for(ground,flat=True)
for layer,ybase,hue in [(0,31,(.22,.24,.29)),(1,49,(.34,.29,.30)),(2,66,(.43,.33,.31))]:
 for i in range(14):
  cx=-75+i*10+rng.uniform(-4,4);cy=ybase+rng.uniform(-3,3);r=rng.uniform(5,12);h=rng.uniform(6,17)+layer*2;N=8;ang=np.arange(N)*2*np.pi/N;rad=r*rng.uniform(.7,1.2,N);base=np.c_[cx+rad*np.cos(ang),cy+rad*np.sin(ang),np.zeros(N)-.1];vv=np.r_[base,[[cx+rng.uniform(-2,2),cy+rng.uniform(-2,2),h]]];ff=np.array([[k,(k+1)%N,N] for k in range(N)]);p,_=poly(vv,ff);actor_for(p,tuple(np.array(hue)*rng.uniform(.8,1.15)),True)
for i in range(65):
 x=rng.uniform(-65,35);y=rng.choice([-1,1])*rng.uniform(5.5,23);s=rng.uniform(.2,1.3);src=vtk.vtkPlatonicSolidSource();src.SetSolidTypeToIcosahedron();src.Update();act=actor_for(src.GetOutput(),(.25,.22,.19),True);act.SetPosition(x,y,s*.23);act.SetScale(s,rng.uniform(.65,1.4)*s,s*rng.uniform(.45,1.3));act.SetOrientation(*rng.uniform(0,180,3))
def cube(x,y,z,sx,sy,sz,color):
 src=vtk.vtkCubeSource();src.SetCenter(x,y,z);src.SetXLength(sx);src.SetYLength(sy);src.SetZLength(sz);src.Update();return actor_for(src.GetOutput(),color,True)
for cx in [-43,-18,10]:
 for dx,h in [(-4,5),(4,6.5)]:
  cube(cx+dx,18,h/2,2.8,3,h,(.33,.29,.25))
  for bx in [-1,1]:
   for by in [-1,1]:cube(cx+dx+bx*.92,18+by*1,h+.35,.75,.8,.7,(.33,.29,.25))
 cube(cx,18,1.65,6,1.3,3.3,(.30,.26,.23))
 for k in range(5):cube(cx-2.5+k*1.2,18,3.6,.68,1.3,.6,(.30,.26,.23))
shadows=[]
for k in range(7):
 src=vtk.vtkDiskSource();src.SetInnerRadius(0);src.SetOuterRadius(1);src.SetCircumferentialResolution(32);src.Update();a=actor_for(src.GetOutput(),(.055,.045,.04));a.GetProperty().LightingOff();a.GetProperty().SetOpacity(.06);shadows.append(a)
particles=vtk.vtkPolyData();pp=vtk.vtkPoints();particles.SetPoints(pp);glyph=vtk.vtkGlyph3DMapper();glyph.SetInputData(particles);sph=vtk.vtkSphereSource();sph.SetThetaResolution(7);sph.SetPhiResolution(5);glyph.SetSourceConnection(sph.GetOutputPort());glyph.SetScaleArray('radius');glyph.SetScaleModeToScaleByMagnitude();glyph.SetScaleFactor(2);glyph.SetScalarModeToUsePointFieldData();glyph.SelectColorArray('rgb');glyph.SetColorModeToDirectScalars();pa=vtk.vtkActor();pa.SetMapper(glyph);pa.GetProperty().LightingOff();pa.GetProperty().SetOpacity(.84);ren.AddActor(pa)
firelight=vtk.vtkLight();firelight.SetLightTypeToSceneLight();firelight.SetPositional(True);firelight.SetConeAngle(180);firelight.SetColor(1,.36,.08);firelight.SetAttenuationValues(1,.25,.35);ren.AddLight(firelight)
birth=rng.uniform(6.45,7.72,3000);vel=rng.uniform(4,8,len(birth));life=rng.uniform(.35,.85,len(birth));kind=rng.choice([0,1,2],len(birth),p=[.81,.12,.07]);life[kind==1]*=1.5;spread=rng.normal(size=(len(birth),2));orig=[];directions=[]
for b in birth:
 m,_,_=state(b);orig.append(m[2,:3,:3]@np.array([-3.30,0,3.15])+m[2,:3,3]);directions.append(m[2,:3,:3])
orig=np.array(orig);directions=np.array(directions);cam=ren.GetActiveCamera();cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.ReadFrontBufferOff();font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12);big=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
def render(t):
 M,label,ft=state(t);p=solver.correct(deform(v,w,j,M));nn=np.zeros_like(norm,dtype=float)
 if ft is not None:
  _,fi,fq=sample('Fire_Breath_Pose',ft)
  for k,(sl,d) in morphs.items():
   if k not in controls:continue
   val=(1-fq)*controls[k][fi]+fq*controls[k][fi+1]
   for h in range(4):p[sl]+=w[sl,h,None]*np.einsum('nij,nj->ni',M[j[sl,h],:3,:3],d)*val
 for h in range(4):nn+=w[:,h,None]*np.einsum('nij,nj->ni',M[j[:,h],:3,:3],norm)
 nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9);pts.SetData(numpy_to_vtk(p.astype('f4'),deep=True));pd.GetPointData().SetNormals(numpy_to_vtk(nn.astype('f4'),deep=True));pd.Modified();center=M[0,:3,:3]@np.array([0,0,1.65])+M[0,:3,3];alt=max(0,float(p[:,2].min()))
 for k,a in enumerate(shadows):a.SetPosition(center[0]+.65,0,-.025+k*.0005);a.GetProperty().SetOpacity(.06/(1+alt*.45));a.SetScale(2.4+k*.30+alt*.15,.85+k*.19+alt*.15,1)
 age=t-birth;sel=(age>=0)&(age<life);ag=age[sel];frac=ag/life[sel];kk=kind[sel];local=np.c_[-vel[sel]*ag,spread[sel,0]*ag*.46+np.sin(19*ag+spread[sel,1])*ag*.18,spread[sel,1]*ag*.34-.8*ag+1.4*ag**2+np.where(kk==1,1.5*ag**2,0)];xyz=orig[sel]+np.einsum('nij,nj->ni',directions[sel],local);pp.SetData(numpy_to_vtk(xyz.astype('f4'),deep=True));rgb=np.c_[255-40*frac,240-195*frac,130-120*frac];rgb[kk==1]=np.c_[95-35*frac[kk==1],77-22*frac[kk==1],66-12*frac[kk==1]];rgb[kk==2]=[255,218,110];ca=numpy_to_vtk(np.clip(rgb,0,255).astype('u1'),deep=True);ca.SetName('rgb');ra=numpy_to_vtk(np.where(kk==1,.06+.14*frac,np.where(kk==2,.016,.045+.12*frac)).astype('f4'),deep=True);ra.SetName('radius');particles.GetPointData().AddArray(ca);particles.GetPointData().AddArray(ra);particles.Modified();pa.SetVisibility(bool(len(ag)));mouth=M[2,:3,:3]@np.array([-3.3,0,3.15])+M[2,:3,3];firelight.SetPosition(*(mouth+[-.5,0,0]));firelight.SetFocalPoint(*center);firelight.SetIntensity(min(2.4,len(ag)/270))
 yaw=-.28-.22*np.sin(t*.25);target=np.array([center[0]+.65,0,center[2]+.5]);scale=3.85+.55*smooth((t-1.2)/2)-.55*smooth((t-10.2)/2);fc=smooth((t-5.6)/.6)*(1-smooth((t-8.3)/.7));target[0]-=2*fc;scale+=1.0*fc;cam.SetFocalPoint(*target);cam.SetPosition(*(target+np.array([12*np.sin(yaw),-12*np.cos(yaw),1.75])));cam.SetParallelScale(scale);ren.ResetCameraClippingRange();win.Render();cap.Modified();cap.Update();im=cap.GetOutput();arr=vtk_to_numpy(im.GetPointData().GetScalars()).reshape(H,W,-1)[::-1];img=Image.fromarray(arr.copy()).convert('RGB');d=ImageDraw.Draw(img);d.rectangle((0,0,W,33),fill=(17,19,24));d.rectangle((0,H-35,W,H),fill=(17,19,24));d.text((16,7),'GENESIS  /  DRAGON V15',font=big,fill=(235,217,188));d.text((W-17,10),'ACTUAL 3D MODEL',font=font,fill=(170,172,178),anchor='ra');d.text((16,H-27),label,font=font,fill=(232,194,140));d.text((W-16,H-27),f'{t:05.2f} s',font=font,fill=(190,194,200),anchor='ra');d.rectangle((0,H-3,int(W*t/DURATION),H),fill=(207,132,61));return img,{'time':round(t,3),'stage':label,'min_z':float(p[:,2].min()),'fire_particles':int(len(ag)),'finite':bool(np.isfinite(p).all())}
if __name__=='__main__':
 if '--test' in sys.argv:
  for t in [0,2.7,4.3,7.2,11.3,14.0]:render(t)[0].save(P/f'test_{t}.png')
 else:
  fps=6;n=round(DURATION*fps);proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(P/'dragon_cinematic.mp4')],stdin=subprocess.PIPE);log=[];stills=[]
  for i in range(n):
   img,r=render(i/fps);proc.stdin.write(img.tobytes());log.append(r)
   if i%24==0:print(i,'/',n,flush=True)
   if i in [round(t*fps) for t in [0,2.7,4.3,7.2,11.3,14.0]]:stills.append(img.copy())
  proc.stdin.close();assert proc.wait()==0
  sheet=Image.new('RGB',(W*2,H*3));
  for k,im in enumerate(stills):sheet.paste(im,(k%2*W,k//2*H))
  sheet.save(P/'storyboard.png');(P/'scene_render_validation.json').write_text(json.dumps({'source_glb_sha256':hashlib.sha256((P/'dragon_v14.glb').read_bytes()).hexdigest(),'frames':n,'fps':fps,'all_finite':all(x['finite'] for x in log),'peak_fire_particles':max(x['fire_particles'] for x in log),'minimum_mesh_z':min(x['min_z'] for x in log),'timeline':log,'limitations':['Kinematic choreography, not simulated flight.','Fire is separate procedural 3D particles.','No continuous collision validation.']},indent=2))
