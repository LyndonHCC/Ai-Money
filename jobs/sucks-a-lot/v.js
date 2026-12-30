import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const V=(x,y,z)=>new T.Vector3(x,y,z),C=c=>new T.Color(c),PI=Math.PI;let R=7;const rnd=()=>(R=(R*16807)%2147483647)/2147483647;
const W=1080,H=1920,rn=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});rn.setSize(W,H);rn.setPixelRatio(1);
rn.shadowMap.enabled=true;rn.shadowMap.type=T.PCFSoftShadowMap;rn.toneMapping=T.ACESFilmicToneMapping;document.body.appendChild(rn.domElement);
const env=new T.PMREMGenerator(rn).fromScene(new RoomEnvironment(),.04).texture;
// ---------- yarn
let bobs=[];const bob=(p,n,s,c)=>bobs.push([p,n,s,c]);
const sph=new T.SphereGeometry(1,8,6),ym=new T.MeshStandardMaterial({roughness:1,envMapIntensity:.35});
const _M=new T.Matrix4(),_q=new T.Quaternion(),_z=V(0,0,1),cc={};const col3=c=>cc[c]||(cc[c]=C(c));
function put(m){bobs.forEach(([p,n,s,c],i)=>{_q.setFromUnitVectors(_z,n.clone().normalize());const k=.94+rnd()*.12;_M.compose(p,_q,V(s*1.12*k,s*k,s*.85));m.setMatrixAt(i,_M);m.setColorAt(i,col3(c).clone().multiplyScalar(.88+rnd()*.24))});
  m.count=bobs.length;m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true;bobs=[]}
function flush(g){const m=new T.InstancedMesh(sph,ym,bobs.length);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;put(m);g.add(m);return m}
function ball(c,r,b,col,sc=V(1,1,1)){const rows=Math.round(PI*r/(b*1.45));for(let i=0;i<=rows;i++){const a=PI*i/rows,rr=Math.sin(a)*r,n=Math.max(1,Math.round(2*PI*rr/(b*1.6)));
  for(let j=0;j<n;j++){const t=2*PI*(j+(i%2)/2)/n,d=V(Math.sin(a)*Math.cos(t),Math.cos(a),Math.sin(a)*Math.sin(t));bob(d.clone().multiplyScalar(r).multiply(sc).add(c),d.clone().divide(sc),b,typeof col=='function'?col(d):col)}}}
function tube(pts,rf,b,col,N){const cv=new T.CatmullRomCurve3(pts),n=N||Math.round(cv.getLength()/(b*1.4)),F=cv.computeFrenetFrames(n,false);
  for(let i=0;i<=n;i++){const t=i/n,p=cv.getPointAt(t),r=rf(t),k=Math.max(3,Math.round(2*PI*r/(b*1.6)));for(let j=0;j<k;j++){const a=2*PI*(j+(i%2)/2)/k,d=F.normals[i].clone().multiplyScalar(Math.cos(a)).addScaledVector(F.binormals[i],Math.sin(a));bob(p.clone().addScaledVector(d,r),d,b,col(t,d,i))}}}
const mesh=(g,geo,mat,p,rot,s)=>{const m=new T.Mesh(geo,mat);if(p)m.position.copy(p);if(rot)m.rotation.set(...rot);if(s)m.scale.copy(s);m.castShadow=m.receiveShadow=true;g.add(m);return m};
const mat=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.95,...o});
const grp=(p,x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);p&&p.add(g);return g};
function eye(g,p,n,s,{angry=0,side=1}={}){const o=grp(g);o.position.copy(p);o.quaternion.setFromUnitVectors(_z,n.clone().normalize());
  mesh(o,new T.SphereGeometry(1,20,14),mat('#f4efe6'),V(0,0,0),null,V(s,s*1.1,s*.25));mesh(o,new T.SphereGeometry(1,20,14),mat('#17110e',{roughness:.5}),V(-side*s*.12,-s*.05,s*.14),null,V(s*.62,s*.72,s*.2));
  mesh(o,new T.SphereGeometry(1,10,8),mat('#fff'),V(-side*s*.12+s*.2,s*.25,s*.32),null,V(s*.16,s*.16,s*.06));
  if(angry)mesh(o,new T.CapsuleGeometry(s*.17,s*1.9,4,10),mat('#1d1a1a'),V(0,s*.85,s*.25),[0,0,PI/2+side*.42]);return o}
// ---------- the product, same build as the approved mockup
const rd='#d23a2e',gy='#8f979c',lg='#c9ced1',dk='#2d3134';
function makeToy(){const g=new T.Group(),b=grp(g);
  ball(V(0,1.3,0),1.02,.082,d=>d.y>.52?'#e9ecec':d.y>.38?dk:rd,V(1.05,.95,1.05));
  for(const s of[-1,1]){eye(b,V(s*.37,1.4,1.06),V(s*.33,.1,1),.23,{angry:1,side:s});ball(V(s*1.12,.95,0),.36,.07,d=>Math.abs(d.x)>.88?gy:dk,V(.45,1,1))}
  mesh(b,new T.CapsuleGeometry(.13,.55,6,14),mat(dk),V(0,.9,.98),[.1,0,PI/2],V(1,1,.5));for(let i=-2;i<=2;i++)mesh(b,new T.ConeGeometry(.06,.13,4),mat('#f6f2ea'),V(i*.15,.94,1.06),[PI,0,0]);
  tube([V(-.35,2.18,-.1),V(-.2,2.46,-.1),V(0,2.46,-.1),V(.1,2.2,-.1)],()=>.07,.05,()=>dk);flush(b);
  const am=new T.InstancedMesh(sph,ym,9000);am.castShadow=am.receiveShadow=true;am.frustumCulled=false;g.add(am);
  // h: 0 resting on floor .. 1 hanging along dir (toy-local pull direction)
  g.pose=(h=0,dir=V(0,-1,0),wob=0,ph=0)=>{const sv=R;R=99;for(let i=0;i<8;i++){const a=2*PI*(i+.5)/8+.2,d=V(Math.cos(a),0,Math.sin(a)),s=V(-d.z,0,d.x).multiplyScalar(i%2?1:-1),l=2;
     const w=Math.sin(ph+i*1.7)*wob;const rest=(k,y,q)=>d.clone().multiplyScalar(k*l).add(V(0,y,0)).addScaledVector(s,q*l);
     const hang=k=>d.clone().multiplyScalar(.72+.25*Math.sin(k*2.4)).add(V(0,.55,0)).addScaledVector(dir,k*2.1).addScaledVector(s,w*k*k*1.3);
     const Q=[[.12,.62,0,0],[.42,.36,0,.2],[.7,.2,0,.4],[.92,.2,.04,.6],[1.06,.24,.14,.76],[1.04,.36,.27,.9],[.92,.46,.25,1]].map(([k,y,q,u])=>rest(k,y+Math.abs(w)*u*.4,q+w*u*.3).lerp(hang(u),h*Math.min(1,.25+u*1.6)));
     tube(Q,t=>.23*(1-.5*t),.074,(t,_,j)=>t>.9?dk:j%2?gy:lg,27)}
   const hs=wob*Math.sin(ph)*.5;const X=(p,k)=>p.add(dir.clone().multiplyScalar(h*k*.9)).add(V(hs*k,0,0));
   tube([V(.25,2.15,-.1),X(V(.45,2.75,-.1),.3),X(V(1.1,3.05,0),.6),X(V(1.62,2.7,.2),.9),X(V(1.72,2.15,.4),1)],()=>.17,.08,(t,_,j)=>j%2?gy:lg,28);
   for(let i=0;i<9;i++)ball(X(V(1.36+i*.09,1.98,.45),1),.17,.072,i%8==0?dk:rd,V(.6,.75,1.15));
   put(am);R=sv};g.pose();g.scale.setScalar(.5);return g}
// ---------- the dog (faces +x)
const fur='#d99a55',cr='#f6e6c9',ear='#9a5a2c';
function makeDog(){const g=new T.Group(),b=grp(g,0,1.15,0),D={g,b};
  tube([V(-1.0,.05,0),V(-.55,.1,0),V(0,.08,0),V(.55,.12,0),V(.95,.2,0)],t=>.5+.1*Math.sin(t*PI)+.05*t,.082,(t,d)=>d.y<-.55?cr:fur);ball(V(-1.0,.05,0),.5,.082,fur,V(.7,1,1));ball(V(.98,.2,0),.56,.082,d=>d.x>.35&&d.y<.45?cr:fur,V(.7,1,1));flush(b);
  D.legs=[[.78,.3],[.78,-.3],[-.85,.3],[-.85,-.3]].map(([x,z])=>{const l=grp(b,x,-.15,z);tube([V(0,.05,0),V(.02,-.4,0),V(0,-.82,0)],t=>.23-.05*t,.075,t=>t>.66?cr:fur);ball(V(.08,-.86,0),.2,.072,cr,V(1.3,.72,1.05));flush(l);return l});
  D.tail=grp(b,-1.25,.3,0);tube([V(0,0,0),V(-.3,.22,0),V(-.5,.62,0),V(-.42,.95,0)],t=>.15*(1-.45*t),.065,t=>t>.7?cr:fur);flush(D.tail);
  const h=D.head=grp(b,1.0,.62,0);tube([V(-.2,-.45,0),V(.02,0,0),V(.2,.3,0)],()=>.36,.08,(t,d)=>d.x>.5?cr:fur);
  ball(V(.3,.5,0),.62,.078,d=>d.x>.35&&Math.abs(d.z)<.2&&d.y>0?cr:fur,V(1,.94,.98));tube([V(.65,.38,0),V(.95,.32,0),V(1.2,.32,0)],t=>.32-.08*t,.07,()=>cr);ball(V(1.2,.32,0),.24,.066,cr);flush(h);
  mesh(h,new T.SphereGeometry(.135,18,12),mat('#1a1212',{roughness:.35}),V(1.42,.42,0),null,V(.7,.85,1.15));
  D.jaw=grp(h,.8,.2,0);ball(V(.2,-.05,0),.2,.06,cr,V(1.5,.5,1));flush(D.jaw);mesh(D.jaw,new T.SphereGeometry(1,14,10),mat('#e0757b'),V(.34,.02,0),null,V(.24,.05,.12));
  D.ears=[-1,1].map(s=>{const e=grp(h,.2,.92,s*.42);tube([V(0,0,0),V(.02,-.08,s*.26),V(.05,-.42,s*.36),V(.08,-.78,s*.3)],t=>.1+.13*Math.sin(PI*Math.min(1,t*.85+.1)),.07,()=>ear);flush(e);e.s=s;return e});
  D.open=grp(h);D.shut=grp(h);D.brow=[];
  for(const s of[-1,1]){eye(D.open,V(.85,.675,s*.355),V(1,.12,s*.62),.155,{side:-s});const o=grp(D.shut,.92,.64,s*.375);o.quaternion.setFromUnitVectors(_z,V(1,.1,s*.62).normalize());mesh(o,new T.TorusGeometry(.12,.03,6,16,PI),mat('#2a1a12'),V(0,.04,0),[0,0,PI]);
   const w=grp(h,.76,.9,s*.3);w.quaternion.setFromUnitVectors(_z,V(1,.4,s*.6).normalize());const c=mesh(w,new T.CapsuleGeometry(.04,.17,4,8),mat(ear),V(0,0,.05),[0,0,PI/2]);c.s=s;D.brow.push(c)}
  // red bandana
  tube(Array.from({length:16},(_,i)=>{const a=2*PI*i/15;return V(.05+Math.sin(a)*.2,-.18+Math.sin(a)*-.12+Math.cos(a)*0,Math.cos(a)*.5).add(V(Math.sin(a)*.3,0,0))}),()=>.085,.055,(t,d,i)=>i%5==0?'#f3e9da':'#2f7f86');flush(h);
  D.set=({x=0,z=0,y=0,ry=0,step=0,amp=0,pitch=0,crouch=0,hx=0,hy=0,hz=0,ears=0,tail=0,shut=0,jaw=0,brow=0,lie=0,shake=0}={})=>{
   g.position.set(x,y,z);g.rotation.y=ry;const L=[1,-1,-1,1];b.position.y=1.15-crouch*.42-lie*.62+Math.abs(Math.sin(step))*amp*.12;b.rotation.set(shake*.12,0,pitch);
   D.legs.forEach((l,i)=>{const f=i<2;l.rotation.set(0,0,L[i]*Math.sin(step)*amp*.75-pitch*.8+(f?1:-1)*(crouch*.55+lie*1.42));l.position.y=-.15+crouch*.06-lie*.12;l.scale.y=1-crouch*.32});
   D.head.rotation.set(hx,hy,hz,'YZX');D.ears.forEach(e=>{e.rotation.x=-e.s*(ears+shake*e.s*.8);e.rotation.z=-Math.abs(ears)*.25});D.tail.rotation.set(Math.sin(tail)*.75,0,crouch*.9-lie*.7);D.tail.rotation.x*=1;
   D.open.visible=!shut;D.shut.visible=!!shut;D.jaw.rotation.z=-jaw*.45;D.brow.forEach(c=>{c.rotation.z=PI/2+c.s*brow*.5;c.position.y=0})};D.set();return D}
// ---------- the real vacuum (hard plastic)
function makeVac(){const g=new T.Group(),pl=(c,o)=>new T.MeshPhysicalMaterial({color:c,roughness:.28,clearcoat:.8,...o});
  mesh(g,new RoundedBoxGeometry(1.5,.62,2.5,5,.16),pl('#24282b'),V(-.3,.42,0));mesh(g,new RoundedBoxGeometry(1.1,.3,2.2,4,.12),pl('#c22d24'),V(-.2,.78,0));mesh(g,new RoundedBoxGeometry(.12,.2,2.3,3,.05),pl('#e9ecec'),V(-1.06,.32,0));
  for(const s of[-1,1]){const l=mesh(g,new T.SphereGeometry(.17,18,12),new T.MeshStandardMaterial({color:'#fff6d0',emissive:'#ffd97a',emissiveIntensity:2.2}),V(-1.02,.56,s*.72),null,V(.45,.8,1.25));l.castShadow=false;mesh(g,new T.CylinderGeometry(.34,.34,.2,28),pl('#15181a'),V(.45,.34,s*1.22),[PI/2,0,0]);
   mesh(g,new T.CapsuleGeometry(.05,.5,4,8),pl('#15181a'),V(-1.0,.86,s*.7),[s*.42+PI/2,0,0])}
  const u=grp(g,.35,.7,0);u.rotation.z=-.34;g.u=u;mesh(u,new T.CylinderGeometry(.68,.68,.8,36),pl('#c22d24'),V(0,.6,0));mesh(u,new T.CylinderGeometry(.66,.66,1.35,36),pl('#a9c4cc',{transparent:true,opacity:.45,roughness:.08}),V(0,1.7,0));mesh(u,new T.CylinderGeometry(.3,.3,1.3,24),pl('#4c5357'),V(0,1.7,0));mesh(u,new T.SphereGeometry(.5,20,14),mat('#8d8478'),V(0,1.2,0),null,V(1.15,.5,1.15));mesh(u,new T.CylinderGeometry(.7,.7,.14,36),pl('#24282b'),V(0,2.4,0));mesh(u,new T.CylinderGeometry(.5,.62,.5,36),pl('#24282b'),V(0,2.72,0));mesh(u,new T.CylinderGeometry(.09,.09,5,14),pl('#9aa2a6',{metalness:.7}),V(0,5,0));
  const hs=new T.CatmullRomCurve3([V(.55,.6,.3),V(1.2,1.2,.5),V(1.15,2.6,.5),V(.3,3.4,.3),V(.05,3.9,.1)]);mesh(u,new T.TubeGeometry(hs,60,.13,12),pl('#6f777b'));for(let i=0;i<=40;i++){const p=hs.getPointAt(i/40),t=hs.getTangentAt(i/40),r=mesh(u,new T.TorusGeometry(.135,.03,6,14),pl('#4c5357'),p);r.quaternion.setFromUnitVectors(_z,t)}
  return g}
const cvs=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;return t};
function room(s,{night=0}={}){R=11;const wood=cvs(1024,1024,(x,w,h)=>{for(let r=0;r<8;r++){let X=-rnd()*400;while(X<w){const L=300+rnd()*300;const v=rnd();x.fillStyle=`hsl(${26+v*5},${38+v*8}%,${43+v*10}%)`;x.fillRect(X,r*128,L-3,125);for(let i=0;i<14;i++){x.fillStyle=`rgba(60,30,10,${rnd()*.12})`;x.fillRect(X,r*128+rnd()*125,L-3,1+rnd()*2)}X+=L}}});wood.repeat.set(4,4);
  const f=mesh(s,new T.PlaneGeometry(50,50),mat('#fff',{map:wood,roughness:.6}),V(0,0,0),[-PI/2,0,0]);f.castShadow=false;
  mesh(s,new T.PlaneGeometry(60,24),mat('#6fa39b'),V(0,12,-6)).castShadow=false;mesh(s,new T.BoxGeometry(60,.7,.15),mat('#f3ece0'),V(0,.35,-5.9));
  // crochet rug
  for(let k=0;k<30;k++){const r=.15+k*.135,n=Math.max(1,Math.round(2*PI*r/.2)),c=k>27?'#d8694a':k%9>5?'#e9b44c':'#f1e6d2';for(let j=0;j<n;j++){const a=2*PI*(j+k%2/2)/n;bob(V(Math.cos(a)*r,.05,Math.sin(a)*r*.86),V(0,1,0),.105,c)}}const ru=grp(s,0,0,.2);flush(ru).castShadow=false;
  // couch
  const c=grp(s,-3.4,0,-3.4),cm=mat('#e0a03f'),c2=mat('#edb558');c.rotation.y=.12;mesh(c,new RoundedBoxGeometry(6,1.3,2.2,6,.3),cm,V(0,.95,0));mesh(c,new RoundedBoxGeometry(6,2.6,.8,6,.35),cm,V(0,2.2,-1));for(const q of[-1,1]){mesh(c,new RoundedBoxGeometry(.85,2.2,2.4,6,.38),cm,V(q*2.95,1.25,0));mesh(c,new RoundedBoxGeometry(2.45,.55,2,6,.24),c2,V(q*1.27,1.75,.12));mesh(c,new RoundedBoxGeometry(1.25,1.2,.45,5,.2),mat(q>0?'#d8694a':'#f1e6d2'),V(q*1.6,2.5,-.3),[-.25,q*-.25,q*.12])}
  for(const q of[-1,1])mesh(c,new T.CylinderGeometry(.12,.08,.4,12),mat('#5a3a22'),V(q*2.6,.18,.8));
  // plant, lamp, picture
  const p=grp(s,4.2,0,-4);mesh(p,new T.CylinderGeometry(.7,.52,1.2,28),mat('#c96a4a'),V(0,.6,0));for(let i=0;i<13;i++){const a=i*2.4,l=2+rnd()*1.7,cv=new T.CatmullRomCurve3([V(0,1.1,0),V(Math.cos(a)*.3,1.2+l*.6,Math.sin(a)*.3),V(Math.cos(a)*(.7+rnd()*.7),1.2+l,Math.sin(a)*.6)]);mesh(p,new T.TubeGeometry(cv,16,.04,6),mat('#3f6b3f'));const e=cv.getPointAt(.92);mesh(p,new T.SphereGeometry(1,14,10),mat(['#4d8a4f','#5f9c58','#3d7746'][i%3]),e,[a,a,.6],V(.42,.07,.75))}
  const fr=grp(s,1.4,5.6,-5.85);mesh(fr,new T.BoxGeometry(2.4,3,.14),mat('#5a3a22'));mesh(fr,new T.BoxGeometry(2.05,2.65,.02),mat('#f6eddc'),V(0,0,.08));mesh(fr,new T.CylinderGeometry(.62,.62,.02,40),mat('#d8694a'),V(0,.12,.1),[PI/2,0,0]);mesh(fr,new T.BoxGeometry(1.75,.55,.02),mat('#2f7f86'),V(0,-.85,.11));
  s.background=C('#6fa39b');s.environment=env;s.environmentIntensity=night?.2:.5;
  const k=new T.DirectionalLight(night?'#8fa8e8':'#ffe6c2',night?1.1:2.7);k.position.set(5,9,7);k.castShadow=true;k.shadow.mapSize.set(1536,1536);Object.assign(k.shadow.camera,{left:-8,right:8,top:9,bottom:-6,far:30});k.shadow.radius=5;k.shadow.bias=-.0006;k.shadow.normalBias=.03;s.add(k);
  const r=new T.DirectionalLight('#bfe0ff',night?.3:.7);r.position.set(-6,5,3);s.add(r);
  if(night){const l=new T.PointLight('#ffb765',60,16,1.8);l.position.set(-3.6,4.6,1.6);s.add(l)}
}
function sleeve(){const g=new T.Group();tube([V(0,.35,0),V(.05,1.6,0),V(.3,4,0),V(.6,7,0)],t=>.42+.1*t,.085,(t,d,i)=>i<4?'#f1e6d2':i%6<2?'#8a4a6a':'#a65c80');ball(V(0,0,0),.36,.08,'#e8b48c',V(1,1.15,.8));for(let i=0;i<4;i++)tube([V(-.24+i*.16,-.2,.12),V(-.24+i*.16,-.48,.2),V(-.22+i*.15,-.55,.02)],()=>.085,.06,()=>'#e8b48c');flush(g);return g}
function box(s){const g=grp(s),m=mat('#c79a63'),i=mat('#a97c4a');mesh(g,new T.BoxGeometry(2.6,.08,2.2),i,V(0,.04,0));for(const q of[-1,1]){mesh(g,new T.BoxGeometry(2.6,1.9,.08),m,V(0,.95,q*1.1));mesh(g,new T.BoxGeometry(.08,1.9,2.2),m,V(q*1.3,.95,0))}
  mesh(g,new T.BoxGeometry(.34,1.9,.02),mat('#e6d2a4'),V(0,.95,1.15));mesh(g,new T.BoxGeometry(.62,.42,.02),mat('#fbf6ea'),V(.8,1.35,1.15));for(let q=0;q<3;q++)mesh(g,new T.BoxGeometry(.42-.1*q,.035,.01),mat('#8b8378'),V(.76-.05*q,1.45-.1*q,1.165));
  g.fl=[[0,1.1,2.6,1.1,1],[0,-1.1,2.6,1.1,-1]].map(([x,z,w,d,q])=>{const f=grp(g,x,1.9,z);mesh(f,new T.BoxGeometry(w,.06,d),m,V(0,0,-q*d/2));f.q=q;return f});g.flap=a=>g.fl.forEach(f=>f.rotation.x=f.q*a);return g}
// ---------- timing helpers
const ez=x=>x<0?0:x>1?1:x*x*(3-2*x);const K=(t,...k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0]){const a=k[i-1],b=k[i];return a[1]+(b[1]-a[1])*ez((t-a[0])/(b[0]-a[0]))}return k.at(-1)[1]};
const LIN=(t,a,b,c,d)=>c+(d-c)*Math.min(1,Math.max(0,(t-a)/(b-a)));
let S,cam,dog,toy,vac,hand,bx,pouf,cur;
function init(id){R=7;S=new T.Scene();cam=new T.PerspectiveCamera(36,W/H,.1,80);room(S,{});dog=makeDog();S.add(dog.g);toy=makeToy();S.add(toy);vac=makeVac();S.add(vac);hand=sleeve();S.add(hand);bx=box(S);pouf=grp(S,0,0,.1);ball(V(0,1.0,0),1.55,.105,(d)=>Math.floor((Math.atan2(d.z,d.x)+PI)/(PI/6))%2?'#7d4a78':'#a65c80',V(1.12,.66,1));flush(pouf);cur=id}
const hide=()=>{for(const o of[dog.g,toy,vac,hand,bx,pouf])o.visible=false;S.attach(toy);toy.scale.setScalar(.5);toy.rotation.set(0,0,0);bx.rotation.set(0,0,0);cam.fov=36};
const look=(p,q,w=1,f=42)=>{cam.position.set(...p.map((v,i)=>q[i]+(v-q[i])*w));cam.lookAt(...q);cam.fov=f;cam.updateProjectionMatrix()};
const vacAt=(x,z,ry,t)=>{vac.visible=true;vac.position.set(x+Math.sin(t*61)*.03,Math.abs(Math.sin(t*47))*.04,z+Math.sin(t*53)*.03);vac.rotation.y=ry;vac.u.rotation.z=-.34+Math.sin(t*5)*.05};
const toyAt=(x,y,z,ry=0,h=0,w=0,p=0)=>{toy.visible=true;toy.position.set(x,y,z);toy.rotation.set(0,ry,0);toy.pose(h,V(0,-1,0),w,p)};
// toy in the mouth: carried by one arm side, hanging
const mouth=(h,wob,ph,ax=0)=>{toy.visible=true;dog.g.updateMatrixWorld(true);dog.head.add(toy);toy.position.set(1.5,-.95,0);toy.rotation.set(ax,PI/2,0);S.updateMatrixWorld(true);S.attach(toy);toy.pose(h,V(0,-1,0),wob,ph)};
const dg=o=>{dog.g.visible=true;dog.set(o)};
const F={
 revenge:{d:11.5,f(t){
  if(t<2.8){look([.2,2.2,10.6],[.1,2.0,0],1.12);const run=t>1.05;const x=K(t,[0,-.1],[1.0,-.1],[1.15,-.3],[2.2,-6.8]);
    vacAt(K(t,[.25,7.5],[1.1,3.0],[1.35,2.6],[2.8,-5]),.6,.12,t);
    dg({x,z:.4,ry:run?PI+.25:-1.05,step:run?t*24:0,amp:run?1.25:0,y:K(t,[.9,0],[1.02,.75],[1.16,0]),hy:run?0:K(t,[.35,-.2],[.6,.75]),ears:t>.55?.95:0,brow:t>.55?-1.4:0,jaw:t>.8?1:.15,tail:t<.4?t*14:0,crouch:t>.55&&!run?.3:0,pitch:run?.06:0})}
  else if(t<4.7){look([.6,2.2,9.6],[-.2,1.9,-.2],1.3);const u=t-2.8;dg({x:K(u,[0,-4.6],[.5,-4.6],[.9,-2.55]),z:-.9,ry:-.45,crouch:.5,hy:-.15,hz:K(u,[.9,0],[1.5,-.1]),brow:-1.3,ears:.3,step:u<.9&&u>.5?t*16:0,amp:.4});
    const y=K(u,[0,5.2],[.75,.12],[.85,0]);toyAt(1.35,y,1.0,-.35,y>.05?.75:0,.15,t*5);hand.visible=true;const hy=K(u,[0,6.7],[.75,1.62],[1.1,1.62],[1.65,8]);hand.position.set(1.33,hy,.95)}
  else if(t<7){look([.3,1.7,8.4],[-.05,1.5,.3],1.45);const u=t-4.7;const mv=u<1.35;dg({x:K(u,[0,-3.9],[1.35,-1.75],[1.75,-1.62]),z:.6,ry:-.12,crouch:.75,step:mv?t*8:0,amp:mv?.45:0,hz:K(u,[0,-.05],[1.4,-.1],[1.7,-.3],[2.0,-.12]),brow:.9,ears:-.12,tail:u>1.75?t*18:0,shut:0,x2:0});toyAt(1.35+K(u,[1.72,0],[1.8,.12]),0,.85,-.55,0,u>1.7?.12:0,t*20)}
  else if(t<9.1){const u=t-7;const j=Math.sin(t*50)*.05*(u>.45);look([.2+j,1.9,8.2],[.35,2.0+j,.4],1.4);const sh=u>.5&&u<1.8?1:0,a=Math.sin(u*21);
    dg({x:K(u,[0,-1.7],[.4,-.75]),z:.6,ry:-.6,y:K(u,[0,0],[.2,1.35],[.42,0]),pitch:K(u,[0,.35],[.2,.15],[.42,-.12],[.5,0]),crouch:u<.42?0:.25,hy:sh*a*.62,hx:sh*a*.45,hz:K(u,[0,.1],[.35,-.35],[.55,.15]),shut:sh,brow:1,ears:sh*a*1.3,shake:sh*a,tail:t*26,jaw:.2});
    if(u<.36)toyAt(1.45,0,.85,-.55,0,.3,t*20);else mouth(1,sh?1.5:.4,u*21,a*.5*sh)}
  else{look([K(t,[9.1,.9],[11.5,.5]),2.35,K(t,[9.1,8.4],[11.5,7.2])],[.3,1.2,.6],1.12);const br=Math.sin(t*2.6);dg({x:-.75,z:.35,ry:-.62,lie:1,hz:-.42+br*.025,hx:.24,shut:1,ears:.02,brow:0,tail:t>10.3&&t<10.9?t*16:0,y:br*.012});toyAt(1.0,0,1.35,-.15,0,.03,t*2)}}},
 box:{d:10.5,f(t){bx.visible=true;
  if(t<5.0){const zoom=K(t,[0,0],[4.6,1]);look([.5-.3*zoom,2.7-.3*zoom,10.4-2.2*zoom],[0,1.75+.2*zoom,0],1.06);const s1=t>.25&&t<.95,s2=t>1.6&&t<2.4,s3=t>4.3;const q=(s1||s2||s3)?1:0;
    bx.position.set(Math.sin(t*43)*.09*q,Math.abs(Math.sin(t*31))*.16*q,.3);bx.rotation.set(0,-.22+Math.sin(t*37)*.05*q,Math.sin(t*29)*.07*q);bx.flap(q?-.12-Math.abs(Math.sin(t*33))*.3:-.02);
    if(t>2.85){const y=K(t,[2.85,-.6],[3.2,1.42],[4.1,1.42],[4.35,-.6]);toyAt(-.2,y,.3,K(t,[3.35,-.1],[3.6,-.65],[3.8,-.65],[4.05,.55]),1,.1,t*6);toy.scale.setScalar(.44);bx.flap(K(t,[2.85,-.05],[3.1,-1.9],[4.15,-1.9],[4.4,-.3]))}}
  else if(t<8.2){const u=t-5;look([.15,2.75,K(u,[0,8.2],[.25,7.4],[3.2,6.7])],[0,2.75,0],1.12);bx.position.set(0,0,.3);bx.rotation.set(0,-.22,0);bx.flap(-2.5);const up=K(u,[0,-1.0],[.18,1.45],[.32,1.1]);
    const tl=K(u,[.7,0],[.95,.38],[1.5,.38],[1.75,-.38],[2.4,-.38],[2.6,0]);dg({x:0,z:-.75,y:up-.35,ry:-PI/2+.08,pitch:.5,hz:-.42,hx:tl,jaw:u>.15&&u<2.3?.85:.1,ears:K(u,[0,1.5],[.45,0]),shut:(u>1.18&&u<1.32)||(u>2.05&&u<2.2),brow:-.7});
    dog.g.updateMatrixWorld(true);dog.head.add(toy);toy.visible=true;toy.position.set(.12,.88,0);toy.rotation.set(0,PI/2,0);toy.scale.setScalar(.36);S.updateMatrixWorld(true);S.attach(toy);toy.pose(.55,V(0,-1,0),K(u,[0,1],[.6,.12]),t*14);
    confetti(u)}
  else{const u=t-8.2;look([.4,2.2,9.6],[.15,1.9,.3],1.3);bx.position.set(-2.1,0,-.9);bx.rotation.set(0,.5,0);bx.rotation.z=1.5;bx.position.y=1.3;bx.flap(-2.3);const st=u<1.55;
    dg({x:K(u,[0,-1.9],[1.55,-.6]),z:.7,ry:-.85,step:st?t*15:0,amp:st?.85:0,tail:t*24,hz:.22,hx:K(u,[1.6,0],[1.85,.25]),brow:-.4,ears:Math.sin(t*15)*.12*st,jaw:.15});mouth(1,.45,t*12)}}},
 rescue:{d:11.8,f(t){
  if(t<2.6){look([-.5,1.35,K(t,[0,8],[2.6,7])],[.35,1.5,.4],1.2);toyAt(-.35,0,1.0,.1,0,t>1.2?.05+.05*t:0,t*34);vacAt(K(t,[-.6,8],[2.5,2.7]),.75,.08,t)}
  else if(t<4.6){const u=t-2.6;look([.25,2.5,8.2],[0,2.35,-.5]);pouf.visible=true;
    const y=K(u,[0,-1.9],[.35,-.05],[.85,-.05],[.98,-1.25],[1.3,-1.25],[1.5,.2]);dg({x:Math.sin(t*70)*.03,z:-1.9,y,ry:-PI/2,pitch:.35,hz:-.3,hy:K(u,[.3,0],[.6,.4],[1.35,.4],[1.5,.25]),brow:u>1.5?1.1:-1.5,ears:K(u,[0,.4],[.9,.1],[1,1]),jaw:u<1.4?.5:0})}
  else if(t<7.8){const u=t-4.6;look([.1,2.1,9.4],[-.35,1.9,.4],1.38);const inn=u<1.1,tg=u>=1.1&&u<1.55;const x=K(u,[0,-6.2],[1.1,-1.55],[1.55,-1.75],[1.85,-1.95],[3.15,-7.0]);
    vacAt(K(u,[0,4.4],[1.1,2.15],[1.6,1.6],[3.2,-1.2]),.75,.08,t);
    dg({x,z:.75,ry:inn||tg?-.15:PI-.25,step:tg?0:t*24,amp:tg?0:1.2,crouch:tg?.5:0,hz:tg?-.5:inn?-.15:.12,brow:inn||tg?1.2:-1.2,ears:inn?.6:.8,shut:tg,shake:0,tail:0});
    if(u<1.3)toyAt(-.05,0,1.0,.1,0,.2,t*34);else if(tg){toyAt(-.05+K(u,[1.3,0],[1.55,-.35]),K(u,[1.3,0],[1.55,.4]),1.0,-.2,.6,.4,t*20)}else mouth(1,.9,t*17,.25)}
  else{const u=t-7.8;look([K(u,[0,1.2],[4,.7]),2.5,K(u,[0,8.6],[4,7.1])],[.2,1.25,.5],1.14);const br=Math.sin(t*2.6),nz=u>.5&&u<1.6?Math.sin(u*11)*.5+.5:0;
    dg({x:-.8,z:.35,ry:-.62,lie:1,hz:K(u,[0,.15],[.5,-.1],[1.9,-.1],[2.4,-.42])-nz*.2,hx:K(u,[1.9,0],[2.4,.24]),shut:u>2.3||(u>.9&&u<1.5),brow:-.5,ears:.02,tail:u<2.4?t*15:0,y:br*.012});toyAt(1.0,0,1.35,-.15,0,.02+nz*.05,t*8);
    }}}};
let conf;function confetti(u){if(!conf){conf=[];R=5;for(let i=0;i<46;i++){const m=mesh(S,new T.BoxGeometry(.16,.02,.1),mat(['#f3efe6','#e9b44c','#d8694a','#f3efe6'][i%4]));m.v=V((rnd()-.5)*5,4+rnd()*5,(rnd()-.5)*4);m.r=rnd()*9;conf.push(m)}}
  conf.forEach(m=>{m.visible=u<2.2;m.position.set(m.v.x*u*.8,Math.max(.03,1.9+m.v.y*u-4.6*u*u),.3+m.v.z*u*.7);m.rotation.set(m.r+u*7,m.r*2+u*5,m.r)})}
window.dur=id=>F[id].d;
window.frame=(id,t,q=.93)=>{if(cur!==id)init(id);hide();if(conf)conf.forEach(m=>m.visible=false);R=1234;F[id].f(t);rn.render(S,cam);return rn.domElement.toDataURL('image/jpeg',q)};
