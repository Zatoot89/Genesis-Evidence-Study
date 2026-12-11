"""Continuous implicit sculptures and parametric palms. Z up, front -Y."""
import numpy as np
import trimesh as tm
from skimage.measure import marching_cubes
from functools import lru_cache

def smooth(a,b,k):
 h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def ell(p,c,r):
 q=[p[i]-c[i] for i in range(3)];a=np.sqrt(sum((q[i]/r[i])**2 for i in range(3)));b=np.sqrt(sum((q[i]/r[i]**2)**2 for i in range(3)));return (a-1)*np.where(b>1e-7,a/np.maximum(b,1e-7),min(r))
def union(p,items,k=.055):
 f=ell(p,*items[0]);
 for item in items[1:]:f=smooth(f,ell(p,*item),k)
 return f

def face(p,x,y,z,s):
 q=tuple((p[i]-v)/s for i,v in enumerate((x,y,z)))
 parts=[((0,.035,.045),(.245,.225,.32)),((0,-.055,-.16),(.185,.18,.17)),((0,-.12,-.065),(.183,.11,.145)),((0,-.203,-.005),(.046,.095,.112)),((0,-.25,-.055),(.078,.055,.044)),((0,-.177,-.128),(.112,.055,.035)),((0,-.17,-.171),(.10,.05,.033))]
 for a in [-1,1]:parts.extend([((a*.135,-.105,-.01),(.115,.13,.13)),((a*.112,-.15,.095),(.112,.082,.048)),((a*.25,.025,.015),(.043,.075,.105))])
 f=union(q,parts,.033)
 for a in [-1,1]:
  f=np.maximum(f,-ell(q,(a*.107,-.199,.052),(.073,.046,.033)))
  f=smooth(f,ell(q,(a*.107,-.182,.05),(.057,.038,.021)),.01)
  f=np.maximum(f,-ell(q,(a*.035,-.282,-.071),(.018,.017,.013)))
 f=np.maximum(f,-ell(q,(0,-.219,-.148),(.10,.023,.009)))
 return f*s

def surface(fn,lo,hi,step):
 axes=[np.arange(a,b+step,step,dtype=np.float32) for a,b in zip(lo,hi)];p=np.meshgrid(*axes,indexing='ij',sparse=True);f=fn(p);v,faces,_,_=marching_cubes(f,0,spacing=(step,)*3,allow_degenerate=False);v+=np.array(lo);m=tm.Trimesh(v,faces,process=True);m.fix_normals();return m
@lru_cache(None)
def sphinx():
 def field(p):
  parts=[((0,.04,.98),(.44,.79,.37)),((0,-.42,1.11),(.38,.42,.42)),((0,.53,.99),(.43,.39,.36)),((0,-.48,1.45),(.25,.27,.35))]
  for a in [-1,1]:parts.extend([((a*.29,-.63,.86),(.16,.48,.19)),((a*.29,-1.04,.76),(.18,.27,.115)),((a*.30,.46,.79),(.22,.43,.17))])
  f=smooth(union(p,parts,.09),face(p,0,-.65,1.69,1),.08)
  for a in [-1,1]:
   for j in range(3):f=np.maximum(f,-ell(p,(a*.29+(j-1)*.069,-1.235,.802),(.012,.07,.07)))
  return f
 return surface(field,(-.7,-1.42,.50),(.7,1.05,2.12),.016)
@lru_cache(None)
def king():
 def field(p):
  parts=[((0,.08,2.68),(.49,.34,.70)),((0,.045,3.24),(.22,.21,.30)),((0,.10,2.13),(.43,.33,.26))]
  for a in [-1,1]:parts.extend([((a*.29,-.35,1.98),(.235,.51,.24)),((a*.29,-.70,1.51),(.19,.22,.47)),((a*.29,-.88,1.23),(.225,.34,.13)),((a*.43,.03,2.98),(.18,.22,.23)),((a*.49,-.01,2.65),(.135,.16,.34)),((a*.49,-.32,2.22),(.135,.39,.13)),((a*.49,-.58,2.09),(.14,.19,.10))])
  f=smooth(union(p,parts,.085),face(p,0,-.14,3.65,1.22),.065)
  for a in [-1,1]:
   for j in range(4):f=np.maximum(f,-ell(p,(a*.49+(j-1.5)*.045,-.72,2.11),(.009,.08,.045)))
  return f
 return surface(field,(-.78,-1.35,.96),(.78,.60,4.2),.018)

def hood(g,x,y,z,s,prefix):
 v=[];f=[];nt=44;nr=18
 for i,t in enumerate(np.linspace(0,1,nr)):
  r=.12+.25*np.sin(np.pi*(.11+.63*t));zz=z+s*(.32-.56*t)
  for a in np.linspace(-.18*np.pi,1.18*np.pi,nt):v.append((x+s*r*np.cos(a),y+s*(.08+.86*r*np.sin(a)),zz))
 for i in range(nr-1):
  for j in range(nt-1):a=i*nt+j;f.extend([(a,a+nt,a+1),(a+1,a+nt,a+nt+1)])
 g.surface(prefix+'_hood',v,f,'blue')
 # Curved panels with continuous striped surface, not disconnected beads.
 for a in [-1,1]:
  for j in range(18):
   v=[];f=[]
   for t in [j/18,(j+1)/18]:
    for u in np.linspace(-1,1,9):
     v.append((x+s*a*(.25+.095*t+u*(.075+.039*t)),y-s*(.14+.035*t+.048*(1-u*u)),z+s*(.13-.62*t)))
   for i in range(8):f.extend([(i,i+1,i+9),(i+1,i+10,i+9)])
   g.surface(prefix+'_lappet',v,f,'gold' if j%3==0 else 'blue')
 # curved forehead stripe follows the crown
 for j in range(2):
  v=[];f=[]
  for t in [0,1]:
   for a in np.linspace(-np.pi,0,32):
    v.append((x+s*.245*np.cos(a),y+s*(.035+.215*np.sin(a)),z+s*(.255+j*.04+t*.038)))
  for i in range(31):f.extend([(i,i+1,i+32),(i+1,i+33,i+32)])
  g.surface(prefix+'_browband',v,f,'blue' if j==0 else 'gold')
 g.ell(prefix+'_uraeus',(x,y-s*.18,z+s*.32),(s*.055,s*.06,s*.12),'gold',2)

def palm(g,x,y,h,seed):
 rng=np.random.default_rng(seed);a=rng.uniform(0,2*np.pi);d=np.array([np.cos(a),np.sin(a),0]);root=np.array([x,y,0.]);curve=lambda t:root+np.array([0,0,h*t])+d*(.62*t*t+.19*np.sin(np.pi*t));v=[];f=[];N=65;S=16
 for i,t in enumerate(np.linspace(0,1,N)):
  c=curve(t);r=(.205-.082*t+.055*np.exp(-t*15))*(1+.065*np.cos(i*np.pi/2))
  for j,a in enumerate(np.arange(S)*2*np.pi/S):v.append(c+[r*np.cos(a),r*np.sin(a),0])
 for i in range(N-1):
  for j in range(S):a=i*S+j;b=i*S+(j+1)%S;f.extend([(a,b,a+S),(b,b+S,a+S)])
 for j in range(1,S-1):f.extend([(0,j+1,j),((N-1)*S,(N-1)*S+j,(N-1)*S+j+1)])
 g.surface('palm_trunk',v,f,'bark');top=curve(1);g.ell('palm_crown',top,(.25,.25,.35),'bark',1)
 for i in range(18):
  a=i*2.39996+rng.uniform(-.09,.09);d=np.array([np.cos(a),np.sin(a),0]);side=np.array([-d[1],d[0],0]);L=rng.uniform(2.0,3.25);tier=i%3;rise=[.65,1.1,1.65][tier];drop=[1.15,.75,.1][tier];c=lambda t:top+d*L*t+np.array([0,0,rise*np.sin(np.pi*t*.85)-drop*t*t]);g.stroke('palm_rachis',[c(t) for t in np.linspace(0,1,13)],'leaf2',.022)
  for t in np.linspace(.10,.98,25):
   p=c(t);length=.68*np.sin(np.pi*t)**.7*rng.uniform(.88,1.1);width=.055*np.sin(np.pi*t)**.4
   for s in [-1,1]:
    tip=p+side*s*length+d*.34+[0,0,-.22-.13*t];mid=p*.48+tip*.52+[0,0,.075];g.surface('palm_leaflet',[p,mid-d*width,mid+[0,0,.034],mid+d*width,tip],[(0,1,2),(0,2,3),(1,4,2),(2,4,3)],'leaf' if (i+int(t*10))%3 else 'leaf2')
 for i in range(12):
  a=i*2.4;g.ell('palm_dates',top+np.array([.22*np.cos(a),.22*np.sin(a),-.24-.065*(i%3)]),(.07,.07,.10),'gold',1)

def extend(g,B,batch):
 old={'sphinx_body','sphinx_paw','sphinx_head','headdress','face','statue_torso','statue_head','royal_headdress','royal_face','statue_thigh','statue_shin','statue_foot','statue_arm','palm_trunk','palm_rachis','palm_leaflet'}
 B[:]=[r for r in B if r[0] not in old]
 def guardians():
  for s in [-1,1]:
   for y in [-11.1,-8.6]:
    x=s*3.4;m=sphinx().copy();m.apply_translation([x,y,0]);g.add('sphinx_continuous',m,'sand6');hood(g,x,y-.65,1.69,1,'sphinx')
    g.stroke('sphinx_tail',[(x+.25,y+.64,.94),(x+.43,y+.78,.86),(x+.53,y+.69,.75),(x+.51,y+.43,.72),(x+.38,y+.28,.72)],'sand6',.055)
   for j,y in enumerate([-10,-2,7.5]):palm(g,s*10.5,y,5.0+.22*j,100+j+10*(s+1))
 def kings():
  for s in [-1,1]:
   x=s*4.85;y=-7.;m=king().copy();m.apply_translation([x,y,0]);g.add('statue_continuous',m,'sand6');hood(g,x,y-.14,3.65,1.22,'statue')
   for j in range(4):g.stroke('statue_collar',[(x+(.33+j*.025)*np.cos(t),y-.22-.04*np.sin(t),3.06-j*.06-.16*np.sin(t)) for t in np.linspace(0,np.pi,24)],'gold' if j%2==0 else 'blue',.016)
   for j,y in enumerate([1.3,10.1]):palm(g,s*11,y,5.4,300+j+10*(s+1))
 batch(9,guardians);batch(10,kings)
