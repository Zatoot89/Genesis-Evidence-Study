"""P11 architectural assemblies with explicit lifetimes, in metres."""
import numpy as np

def extend(g,B,batch):
    box,loft,ell=g.box,g.loft,g.ell
    def wall(n,x,y,w,d,z,h,k='sand5'):
        box(n,(x,y,z+h/2),(w,d,h),k);box(n+'_cap',(x,y,z+h+.075),(w+.15,d+.15,.15),'edge' if k!='mud' else 'mudlight')
    def terrace(n,x,y,z,w,d):
        box(n,(x,y,z+.1),(w,d,.2),'stone')
        for s in [-1,1]:
            box(n+'_rim',(x+s*(w/2-.12),y,z+.38),(.24,d,.36),'edge');box(n+'_rim',(x,y+s*(d/2-.12),z+.38),(w-.48,.24,.36),'edge')
    def reed():
        for s in [-1,1]:
            x=s*3.1
            for y in np.arange(0,7.5,.24):g.tube('reed_fence',(x,y,.03),(x,y,.76+.07*np.sin(y*4)),.038,'reed',6)
            for z in [.28,.62]:g.tube('fence_rail',(x,0,z),(x,7.25,z),.055,'bark')
            g.tube('porch_post',(s*2.2,.85,.03),(s*2.2,.85,2.05),.11,'bark')
        for x in np.linspace(-2.35,2.35,32):g.tube('porch_reed',(x,.7,2.08),(x,2.12,2.68),.075,'reed',6)
        g.tube('porch_header',(-2.4,.82,2.03),(2.4,.82,2.03),.12,'bark')
    batch(1,reed,2)
    def adobe():
        for s in [-1,1]:
            wall('adobe_yard',s*4.2,2,.42,8.2,0,1.05,'mud');wall('adobe_yard',s*2.95,-2,2.9,.42,0,1.05,'mud');box('adobe_gate_pier',(s*1.43,-2,1),(.58,.65,2),'mudlight')
            for y in [-.75,1.55]:g.tube('shade_post',(s*1.63,y,.03),(s*1.63,y,2.85),.09,'bark')
        for x in np.linspace(-1.85,1.85,32):g.stroke('woven_canopy',[(x,y,2.90+.34*np.sin(np.pi*(y+.95)/2.7)) for y in np.linspace(-.95,1.75,8)],'reed',.065)
        for y in [-.75,1.55]:g.tube('shade_beam',(-1.85,y,2.91),(1.85,y,2.91),.095,'bark')
    batch(2,adobe,3)
    def stone():
        box('entry_paving',(0,.32,.13),(6.1,3.7,.26),'pave')
        for j in range(3):box('entry_step',(0,-1.8+j*.32,.065+j*.065),(3.5,1.05,.13+j*.13),'sand6')
        for s in [-1,1]:
            wall('sanctuary_court_wall',s*4.2,3.7,.48,7.8,0,.95)
            x=s*1.6;box('jamb_base',(x,1.14,.46),(.92,.65,.52),'edge');loft('door_jamb',x,1.14,[(.72,.34,.25),(4.66,.25,.20)],'sand6',flat=True);box('jamb_cap',(x,1.14,4.74),(.88,.6,.23),'edge')
            for j in range(4):g.glyph(x,.95+j*.77,lambda z:.89,.34,j,'blue')
        box('portal_crown',(0,1.12,5),(4.18,.64,.36),'edge');box('portal_lapis',(0,.77,5.02),(3.9,.06,.15),'blue')
        terrace('sanctuary_terrace',0,4.5,6.93,5.9,4.9)
    batch(3,stone,7)
    def portico():
        terrace('portico_terrace',0,-.7,7.01,8,1.9)
        for s in [-1,1]:
            box('portico_side_return',(s*3.78,-.7,2.7),(.44,1.8,4.4),'sand6')
            for j in range(4):g.glyph(s*3.78,1+j*.87,lambda z:-1.64,.36,j,'dark')
        for j in range(11):box('portico_inlay',((j-5)*.55,-1.91,6.02),(.25,.05,.18),['blue','red','gold'][j%3])
    batch(4,portico,5)
    def gate(big):
        h,w,d,xx=(9,5,2.6,4.1) if big else (6.6,3.8,2,3.35);y=-4.9
        for s in [-1,1]:
            x=s*xx
            def front(z):return y-d*(.5-.1*(z-.32)/h)-.11
            z1,z2=1.55,h-1;mid=(z1+z2)/2;scale=(z2-z1)/4.7;bw=.83*scale
            for a in [-1,1]:g.stroke('pylon_panel_border',[(x+a*bw,front(z1),z1),(x+a*bw,front(z2),z2)],'gold',.045)
            for z in [z1,z2]:g.stroke('pylon_panel_border',[(x-bw,front(z),z),(x+bw,front(z),z)],'gold',.045)
            def poly(n,pts,k):
                v=[(x+s*a*scale,front(mid+b*scale)-.06,mid+b*scale) for a,b in pts];g.surface(n,v,[(0,i,i+1) for i in range(1,len(v)-1)],k)
            poly('relief_kilt',[(-.4,-.4),(.32,-.4),(.65,-1.1),(-.55,-1.1)],'blue');poly('relief_torso',[(-.4,-.4),(.32,-.4),(.39,.62),(-.31,.62)],'red');poly('relief_crown',[(-.32,.95),(.35,.95),(.24,1.65),(-.40,1.79)],'blue');poly('relief_face',[(-.21,.55),(.33,.55),(.49,.85),(.25,1.03),(-.23,1.03)],'gold')
            for a in [-.24,.26]:g.stroke('relief_leg',[(x+s*a*scale,front(mid-1.05*scale)-.075,mid-1.05*scale),(x+s*(a+.12)*scale,front(mid-1.93*scale)-.075,mid-1.93*scale)],'gold',.1*scale)
            g.stroke('relief_arm',[(x+s*.3*scale,front(mid+.45*scale)-.08,mid+.45*scale),(x+s*.64*scale,front(mid+.05*scale)-.08,mid+.05*scale),(x+s*.78*scale,front(mid+.48*scale)-.08,mid+.48*scale)],'gold',.09*scale)
            terrace('pylon_terrace',x,y,.32+h+.79,w*.71,d*.71)
        box('gate_gold_trim',(0,y-d*.43-.11,h-.65),(xx*2-w*.75,.06,.15),'gold')
    batch(5,lambda:gate(False),8);batch(8,lambda:gate(True))
    def garden():
        for s in [-1,1]:
            x=s*7.7;wall('court_garden_wall',x,-8.7,.35,6.3,.32,.66)
            for y in [-11,-6.4]:box('court_corner_pier',(x,y,.93),(.7,.7,1.22),'sand6');loft('court_corner_cap',x,y,[(1.54,.4,.4),(1.76,.28,.28)],'gold',flat=True)
            box('garden_planter',(s*7.1,-9,.45),(.8,2.6,.34),'edge');box('garden_soil',(s*7.1,-9,.64),(.65,2.45,.08),'earth')
            for y in np.linspace(-10,-8,6):ell('garden_shrub',(s*7.1,y,.8),(.27,.27,.28),'leaf2',1)
    batch(6,garden)
    def hall():
        for s in [-1,1]:
            for y in [1.1,4.3,7.5,10]:box('outer_pilaster',(s*9.73,y,1.8),(.32,.68,2.72),'sand6');box('pilaster_cap',(s*9.73,y,3.22),(.49,.91,.28),'edge')
            terrace('hall_terrace',s*7,4.3,7.09,2,9.6);wall('rear_screen',s*6.2,10.75,5.1,.65,.44,2.7)
    batch(7,hall)
    def royal():
        for s in [-1,1]:
            x=s*4.1;y=-4.9;g.tube('royal_flagstaff',(x,y,10.25),(x,y,12.25),.052,'gold');v=[(x+s*u*1.3,y+.14*np.sin(2*np.pi*u),z-.13*u) for z in [11.72,12.14] for u in np.linspace(0,1,12)];f=[t for j in range(11) for t in [(j,j+1,j+12),(j+1,j+13,j+12)]];g.surface('royal_flag',v,f,'cloth')
    batch(8,royal)
    def avenue():
        for s in [-1,1]:
            for y in [-11.6,-9.45,-7.3]:
                x=s*2.8;box('avenue_marker',(x,y,.49),(.39,.39,.29),'edge');loft('avenue_marker_top',x,y,[(.64,.18,.18),(.92,.085,.085)],'gold',flat=True)
            wall('avenue_retaining',s*5.2,-12.05,3.5,.42,.03,.53)
        for y in np.arange(-11.4,-5.8,.7):
            for s in [-1,1]:box('processional_inlay',(s*1.7,y,.38),(.1,.55,.028),'blue')
    batch(9,avenue)
    def solar():
        terrace('upper_roof_terrace',0,4.5,9.16,5.3,4.7);loft('solar_lantern',0,4.5,[(9.36,1.65,1.34),(10.75,1.42,1.12)],'sand6',flat=True);g.cornice('solar_lantern_cornice',0,4.5,10.75,2.84,2.24);ell('solar_roof_disk',(0,3.18,10.32),(.37,.075,.37),'gold',2)
        for s in [-1,1]:
            for j in range(7):g.stroke('solar_roof_wings',[(s*(.4+j*.11),3.18,10.44),(s*(.52+j*.11),3.18,10.15+j*.02)],'blue',.034)
            x=s*6.5;y=9.45;box('rear_chapel',(x,y,2.27),(2.7,2.25,3.65),'sand5');g.cornice('rear_chapel_cornice',x,y,4.10,2.7,2.25)
    batch(10,solar)
