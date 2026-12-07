/* Offline Canvas2D renderer for rigid-node, triangle-list GLB 2.0 assets. */
(function () {
  "use strict";
  const types = {5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array};
  const widths = {SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT4:16};
  function parse(buffer) {
    const dv = new DataView(buffer);
    if (dv.getUint32(0,true)!==0x46546c67 || dv.getUint32(4,true)!==2) throw Error("Expected a binary glTF 2.0 file");
    const jsonSize=dv.getUint32(12,true), bin=28+jsonSize;
    const g=JSON.parse(new TextDecoder().decode(new Uint8Array(buffer,20,jsonSize)));
    if (g.skins?.length || g.nodes.some(n=>n.matrix)) throw Error("This viewer supports rigid TRS node hierarchies.");
    function read(i) {
      const a=g.accessors[i], b=g.bufferViews[a.bufferView], C=types[a.componentType], width=widths[a.type];
      if (!C || !width || a.sparse || (b.byteStride && b.byteStride!==width*C.BYTES_PER_ELEMENT)) throw Error("Unsupported accessor layout");
      return new C(buffer,bin+(b.byteOffset||0)+(a.byteOffset||0),a.count*width);
    }
    const srgb=v=>Math.round(255*(v<=.0031308?12.92*v:1.055*v**(1/2.4)-.055));
    const meshes=g.meshes.map(m=>m.primitives.map(p=>{
      if (p.mode!==undefined && p.mode!==4) throw Error("Triangle primitives required");
      const color=g.materials?.[p.material]?.pbrMetallicRoughness?.baseColorFactor||[.8,.8,.8,1];
      const pos=read(p.attributes.POSITION), idx=p.indices===undefined?null:read(p.indices);
      // Weld shared corners once so each position is transformed once per draw.
      const points=[], ids=new Map(), faces=[];
      for (let i=0;i<(idx?idx.length:pos.length/3);i++) {
        const j=(idx?idx[i]:i)*3, key=pos[j]+','+pos[j+1]+','+pos[j+2];
        if (!ids.has(key)) { ids.set(key,points.length); points.push([pos[j],pos[j+1],pos[j+2]]); }
        faces.push(ids.get(key));
      }
      return {points,faces,color:color.slice(0,3).map(srgb)};
    }));
    const clips={};
    for(const a of g.animations||[]) {
      const tracks=a.channels.map(c=>{
        const s=a.samplers[c.sampler];
        if (!['LINEAR','STEP'].includes(s.interpolation||'LINEAR')) throw Error("Unsupported animation interpolation");
        return {node:c.target.node,path:c.target.path,t:read(s.input),v:read(s.output),step:s.interpolation==='STEP'};
      });
      clips[a.name]={tracks,duration:Math.max(...tracks.map(t=>t.t[t.t.length-1]))};
    }
    return {g,meshes,clips};
  }
  const identity=[1,0,0,0, 0,1,0,0, 0,0,1,0];
  function trs(t,q,s) {
    const [x,y,z,w]=q,[a,b,c]=s;
    return [(1-2*y*y-2*z*z)*a,(2*x*y-2*z*w)*b,(2*x*z+2*y*w)*c,t[0],
      (2*x*y+2*z*w)*a,(1-2*x*x-2*z*z)*b,(2*y*z-2*x*w)*c,t[1],
      (2*x*z-2*y*w)*a,(2*y*z+2*x*w)*b,(1-2*x*x-2*y*y)*c,t[2]];
  }
  function compose(a,b) {
    const r=[];
    for(let i=0;i<12;i++){const k=i&~3,j=i%4;r[i]=a[k]*b[j]+a[k+1]*b[j+4]+a[k+2]*b[j+8]+(j===3?a[k+3]:0);}
    return r;
  }
  function draw(ctx,asset,options={}) {
    const {x=0,y=0,scale=100,time=0,yaw=0,pitch=.12,clip='Walk',skeleton=false,collider=false}=options;
    const {g,meshes,clips}=asset, anim=clips[clip], pose=g.nodes.map(n=>({...n}));
    if(anim) for(const track of anim.tracks){
      const {t,v,path}=track, sec=((time%anim.duration)+anim.duration)%anim.duration;
      let j=1;while(j<t.length-1 && t[j]<sec)j++;
      const w=path==='rotation'?4:3, f=track.step?0:(sec-t[j-1])/(t[j]-t[j-1]||1);
      const row=Array.from({length:w},(_,k)=>v[(j-1)*w+k]*(1-f)+v[j*w+k]*f);
      pose[track.node][path]=w===4?row.map(k=>k/(Math.hypot(...row)||1)):row;
    }
    const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);
    function project(a,b,c){
      const h=sy*a+cy*c;
      return [x+scale*(cy*a-sy*c),y-scale*(cp*b-sp*h),sp*b+cp*h];
    }
    const faces=[],bones=[], bounds=[Infinity,Infinity,Infinity,-Infinity,-Infinity,-Infinity];
    function visit(id,parent,origin){
      const n=pose[id], m=compose(parent,trs(n.translation||[0,0,0],n.rotation||[0,0,0,1],n.scale||[1,1,1]));
      const p=project(m[3],m[7],m[11]);
      if(n.mesh===undefined && origin)bones.push([origin,p]);
      if(n.mesh!==undefined) for(const mesh of meshes[n.mesh]){
        const pts=mesh.points.map(([a,b,c])=>{
          const X=m[0]*a+m[1]*b+m[2]*c+m[3],Y=m[4]*a+m[5]*b+m[6]*c+m[7],Z=m[8]*a+m[9]*b+m[10]*c+m[11];
          if(collider){bounds[0]=Math.min(bounds[0],X);bounds[1]=Math.min(bounds[1],Y);bounds[2]=Math.min(bounds[2],Z);bounds[3]=Math.max(bounds[3],X);bounds[4]=Math.max(bounds[4],Y);bounds[5]=Math.max(bounds[5],Z);}
          return project(X,Y,Z);
        });
        for(let i=0;i<mesh.faces.length;i+=3){
          const a=pts[mesh.faces[i]],b=pts[mesh.faces[i+1]],c=pts[mesh.faces[i+2]];
          const ux=(b[0]-a[0])/scale,uy=(a[1]-b[1])/scale,uz=b[2]-a[2],vx=(c[0]-a[0])/scale,vy=(a[1]-c[1])/scale,vz=c[2]-a[2];
          const nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;
          if(nz<=0)continue;
          const light=.73+.32*Math.max(0,(-.38*nx+.72*ny+.57*nz)/(Math.hypot(nx,ny,nz)||1));
          faces.push([a,b,c,(a[2]+b[2]+c[2])/3,'rgb('+mesh.color.map(k=>Math.round(k*light)).join(',')+')']);
        }
      }
      for(const child of n.children||[])visit(child,m,p);
    }
    for(const id of g.scenes[g.scene||0].nodes)visit(id,identity,null);
    ctx.save();ctx.lineWidth=.45;ctx.lineJoin='round';
    faces.sort((a,b)=>a[3]-b[3]);
    for(const [a,b,c,,color] of faces){
      ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fillStyle=ctx.strokeStyle=color;ctx.fill();ctx.stroke();
    }
    function line(a,b){ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.stroke();}
    if(collider && Number.isFinite(bounds[0])){
      ctx.strokeStyle='#4b8ee9';ctx.lineWidth=1.5;
      const box=Array.from({length:8},(_,i)=>project(bounds[(i&1)?3:0],bounds[(i&2)?4:1],bounds[(i&4)?5:2]));
      for(let i=0;i<8;i++) for(const mask of [1,2,4]) if(!(i&mask))line(box[i],box[i|mask]);
    }
    if(skeleton){ctx.strokeStyle='#74ffe0';ctx.fillStyle='#285552';ctx.lineWidth=2;for(const [a,b] of bones){line(a,b);ctx.beginPath();ctx.arc(b[0],b[1],3,0,2*Math.PI);ctx.fill();ctx.stroke();}}
    ctx.restore();
    return {faces:faces.length,bones:bones.length,bounds};
  }
  function embedded(name){const bytes=Uint8Array.from(atob(window.GENESIS_MODELS[name]),c=>c.charCodeAt(0));return parse(bytes.buffer);}
  window.GenesisModel={parse,draw,embedded};
})();
