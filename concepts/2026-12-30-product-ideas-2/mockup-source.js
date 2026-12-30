import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const V=(x,y,z)=>new T.Vector3(x,y,z), C=c=>new T.Color(c);
let R=7;const rnd=()=>(R=(R*16807)%2147483647)/2147483647;
const W=900,H=1125;
const rn=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});rn.setSize(W,H);rn.setPixelRatio(1);
rn.shadowMap.enabled=true;rn.shadowMap.type=T.PCFSoftShadowMap;rn.toneMapping=T.ACESFilmicToneMapping;rn.toneMappingExposure=1.0;
document.body.appendChild(rn.domElement);
const pm=new T.PMREMGenerator(rn);const env=pm.fromScene(new RoomEnvironment(),.04).texture;
let bobs;
const bob=(p,n,s,c)=>bobs.push([p,n,s,C(c)]);
function flush(g){ // yarn stitches: squashed ellipsoids facing outward
  const geo=new T.SphereGeometry(1,10,8),m=new T.InstancedMesh(geo,new T.MeshStandardMaterial({roughness:1,envMapIntensity:.35}),bobs.length);
  const M=new T.Matrix4(),q=new T.Quaternion(),z=V(0,0,1);
  bobs.forEach(([p,n,s,c],i)=>{q.setFromUnitVectors(z,n.clone().normalize());const k=.94+rnd()*.12;
    M.compose(p,q,V(s*1.12*k,s*.98*k,s*.85));m.setMatrixAt(i,M);m.setColorAt(i,c.clone().multiplyScalar(.9+rnd()*.2))});
  m.castShadow=m.receiveShadow=true;g.add(m)}
function ball(c,r,b,col,sc=V(1,1,1)){ // crochet rounds
  const rows=Math.round(Math.PI*r/(b*1.45));
  for(let i=0;i<=rows;i++){const a=Math.PI*i/rows,rr=Math.sin(a)*r,n=Math.max(1,Math.round(2*Math.PI*rr/(b*1.6)));
    for(let j=0;j<n;j++){const t=2*Math.PI*(j+(i%2)/2)/n,d=V(Math.sin(a)*Math.cos(t),Math.cos(a),Math.sin(a)*Math.sin(t));
      bob(d.clone().multiplyScalar(r).multiply(sc).add(c),d.clone().divide(sc),b,typeof col=='function'?col(d):col)}}}
function tube(pts,rf,b,col,up){ // rounds along a curve
  const cv=new T.CatmullRomCurve3(pts),L=cv.getLength(),n=Math.round(L/(b*1.4)),F=cv.computeFrenetFrames(n,false);
  for(let i=0;i<=n;i++){const t=i/n,p=cv.getPointAt(t),r=rf(t),k=Math.max(3,Math.round(2*Math.PI*r/(b*1.6)));
    for(let j=0;j<k;j++){const a=2*Math.PI*(j+(i%2)/2)/k,d=F.normals[i].clone().multiplyScalar(Math.cos(a)).addScaledVector(F.binormals[i],Math.sin(a));
      bob(p.clone().addScaledVector(d,r),d,b,col(t,d,i))}}
  return cv}
const mesh=(g,geo,mat,p,rot,s)=>{const m=new T.Mesh(geo,mat);if(p)m.position.copy(p);if(rot)m.rotation.set(...rot);if(s)m.scale.copy(s);m.castShadow=m.receiveShadow=true;g.add(m);return m};
const mat=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.95,...o});
function eye(g,p,n,s,{angry=0,side=1,iris='#17110e'}={}){ // flat embroidered eye
  const o=new T.Group();o.position.copy(p);o.quaternion.setFromUnitVectors(V(0,0,1),n.clone().normalize());g.add(o);
  mesh(o,new T.SphereGeometry(1,24,16),mat('#f4efe6'),V(0,0,0),null,V(s,s*1.1,s*.25));
  mesh(o,new T.SphereGeometry(1,24,16),mat(iris,{roughness:.6}),V(-side*s*.12,-s*.05,s*.14),null,V(s*.62,s*.72,s*.2));
  mesh(o,new T.SphereGeometry(1,12,8),mat('#ffffff'),V(-side*s*.12+s*.2,s*.25,s*.32),null,V(s*.16,s*.16,s*.06));
  if(angry)mesh(o,new T.CapsuleGeometry(s*.17,s*1.9,4,10),mat('#1d1a1a'),V(0,s*.85,s*.25),[0,0,Math.PI/2+side*.42])}
// eight arms on the bed: up & out, then curl at the tip
function arms(n,L,r0,b,col,o={}){for(let i=0;i<n;i++){const a=2*Math.PI*(i+.5)/n+(o.off||0)+(rnd()-.5)*.12;if(o.skip&&o.skip(a))continue;
  const d=V(Math.cos(a),0,Math.sin(a)),s=V(-d.z,0,d.x).multiplyScalar(i%2?1:-1),l=L*(.94+rnd()*.12);
  const at=(k,y,w)=>d.clone().multiplyScalar(k*l).add(V(0,y,0)).addScaledVector(s,w*l);
  tube([at(.12,.62,0),at(.42,.36,0),at(.7,.2,.0),at(.92,.2,.04),at(1.06,.24,.14),at(1.04,.36,.27),at(.92,.46,.25)],t=>r0*(1-.5*t),b,(t,d2,k)=>col(t,d2,k,i))}}
const P={
 cow(g){const f='#b4622d',cr='#ecd3ab',hf='#3a2a22';
  arms(8,2.0,.25,.066,(t,d)=>t>.9?hf:d.y<-.05?cr:f);
  const c=V(0,1.35,0);ball(c,1.0,.082,f,V(1.02,.95,.98));
  ball(V(0,1.02,.86),.47,.07,cr,V(1.2,.78,.75));
  for(const s of[-1,1]){mesh(g,new T.SphereGeometry(.075,16,12),mat('#7d4a3a'),V(s*.2,1.1,1.25),null,V(1,.8,.5));
   eye(g,V(s*.46,1.5,.84),V(s*.4,.1,1),.15,{side:s});
   tube([V(s*.62,2.02,.05),V(s*1.1,2.2,.05),V(s*1.5,2.45,.1),V(s*1.62,2.85,.12)],t=>.15*(1-.62*t),.055,t=>t>.82?'#6b4a35':'#f1e3c6');
   ball(V(s*1.12,1.72,.1),.3,.065,(d)=>d.z>.45?'#e6b79a':f,V(1.35,.62,.45))}
  mesh(g,new T.TorusGeometry(.14,.022,8,24,Math.PI),mat('#7d4a3a'),V(0,.93,1.24),[0,0,Math.PI]);
  for(let i=0;i<74;i++){const x=(rnd()-.5)*1.3,z0=.05+rnd()*.35,l=.62+rnd()*.34,k=1-Math.abs(x)*.32;
   const cv=new T.CatmullRomCurve3([V(x*.45,2.3+rnd()*.08,z0),V(x*.75,2.2,z0+.45),V(x*.95+(rnd()-.5)*.08,1.92,.86*k+rnd()*.12),V(x+(rnd()-.5)*.14,2.02-l*.82,1.08*k+rnd()*.1)]);
   mesh(g,new T.TubeGeometry(cv,14,.036,6),mat(C(['#c9763a','#b4622d','#d58a4c'][i%3])))}
 },
 dach(g){const k='#29211f',tn='#b8703a';
  arms(8,2.0,.25,.066,(t,d)=>t>.84||d.y<-.05?tn:k);
  ball(V(0,1.4,-.08),.92,.08,k,V(1,.98,.98));
  tube([V(0,1.32,.55),V(0,1.2,1.0),V(0,1.1,1.42)],t=>.47-.2*t,.072,(t,d)=>d.y>.5&&t<.86?k:tn);ball(V(0,1.1,1.42),.26,.068,tn);
  mesh(g,new T.SphereGeometry(.14,20,14),mat('#0f0c0c',{roughness:.45}),V(0,1.24,1.68),null,V(1.15,.85,.7));
  for(const s of[-1,1]){eye(g,V(s*.4,1.68,.74),V(s*.3,.2,1),.135,{side:s});
   ball(V(s*.36,1.97,.62),.1,.052,tn,V(1.2,.8,.6));
   tube([V(s*.7,1.95,0),V(s*1.06,1.72,.1),V(s*1.14,1.2,.2),V(s*1.08,.8,.28)],t=>.13+.17*Math.sin(Math.PI*Math.min(1,t*.8+.12)),.072,()=>k)}
  // festive-free: a plain red knit bandana
  tube(Array.from({length:14},(_,i)=>{const a=Math.PI*(i/13);return V(Math.cos(a)*.93,.72,Math.sin(a)*.93-.02)}),()=>.1,.06,(t,d,i)=>i%6==0?'#f3e9da':'#c2322f');
 },
 vac(g){const rd='#d23a2e',gy='#8f979c',dk='#2d3134';
  arms(8,2.0,.23,.066,(t,d,i)=>t>.9?dk:i%2?gy:'#c9ced1',{off:.2});
  const c=V(0,1.3,0);
  ball(c,1.02,.082,d=>d.y>.52?'#e9ecec':d.y>.38?dk:rd,V(1.05,.95,1.05));
  for(const s of[-1,1]){eye(g,V(s*.37,1.4,1.06),V(s*.33,.1,1),.23,{angry:1,side:s});
   ball(V(s*1.12,.95,0),.36,.07,d=>Math.abs(d.x)>.88?gy:dk,V(.45,1,1))}
  // mouth: suction slot with felt teeth
  mesh(g,new T.CapsuleGeometry(.13,.55,6,14),mat(dk),V(0,.9,.98),[0.1,0,Math.PI/2],V(1,1,.5));
  for(let i=-2;i<=2;i++)mesh(g,new T.ConeGeometry(.06,.13,4),mat('#f6f2ea'),V(i*.15,.94,1.06),[Math.PI,0,0]);
  // big hose with nozzle rearing up
  tube([V(.25,2.15,-.1),V(.45,2.75,-.1),V(1.1,3.05,0),V(1.62,2.7,.2),V(1.72,2.15,.4)],()=>.17,.07,(t,d,i)=>i%2?gy:'#c9ced1');
  for(let i=0;i<9;i++)ball(V(1.36+i*.09,1.98,.45),.17,.062,i%8==0?dk:rd,V(.6,.75,1.15));
  tube([V(-.35,2.18,-.1),V(-.2,2.46,-.1),V(.0,2.46,-.1),V(.1,2.2,-.1)],()=>.07,.05,()=>dk);
 },
 book(g){cup(g,bookTex(),{rim:'#c59a44',lid:'#223a2e',handle:'#7a4524',metal:'#c59a44'});
  // topper: mini hardback, slightly open pages
  const t=new T.Group();t.position.set(.18,5.0,0);t.rotation.set(0,-.35,-.12);g.add(t);
  const cl=mat('#7c1f2b',{roughness:.8}),gold=mat('#c9a04a',{metalness:.9,roughness:.35});
  mesh(t,new RoundedBoxGeometry(.8,1.08,.05,3,.02),cl,V(0,0,.15));mesh(t,new RoundedBoxGeometry(.8,1.08,.05,3,.02),cl,V(0,0,-.15));
  mesh(t,new T.CylinderGeometry(.175,.175,1.08,20,1,false,Math.PI,Math.PI),cl,V(-.4,0,0));
  mesh(t,new T.BoxGeometry(.74,1.0,.25),mat('#efe3c8'),V(-.01,0,0));
  mesh(t,new T.TorusGeometry(.2,.014,8,40),gold,V(.02,.12,.182));mesh(t,new T.OctahedronGeometry(.1),gold,V(.02,.12,.18),null,V(1,1.3,.2));
  for(const y of[.42,-.42])mesh(t,new T.BoxGeometry(.6,.016,.01),gold,V(.02,y,.18));
  mesh(t,new T.BoxGeometry(.07,.42,.012),mat('#c59a44'),V(.2,-.66,0),[0,0,.08]);
 },
 ball(g){cup(g,ballTex(),{rim:'#b98a55',lid:'#5a3219',handle:'#8a4f27',metal:'#c7a36a',stitch:1});
  const t=new T.Group();t.position.set(.18,4.95,0);t.rotation.set(-.1,-.25,-.1);g.add(t);const lt=mat('#9a5427',{roughness:.7}),ds=mat('#5c2f14',{roughness:.8});
  t.scale.setScalar(.95);
  mesh(t,new T.SphereGeometry(.5,32,24),lt,V(0,-.05,0),null,V(1.05,.92,.42));
  [[-.2,.3,.22],[.02,.36,.02],[.23,.33,-.16],[.41,.2,-.36]].forEach(([x,y,r])=>mesh(t,new T.CapsuleGeometry(.135,.3,8,16),lt,V(x,y,.0),[0,0,r],V(1,1,1.05)));
  mesh(t,new T.CapsuleGeometry(.14,.36,8,16),lt,V(-.56,.13,.04),[0,0,.35]);
  const lace=(p,q)=>mesh(t,new T.TubeGeometry(new T.LineCurve3(p,q),1,.022,6),ds);
  mesh(t,new RoundedBoxGeometry(.3,.4,.07,3,.03),ds,V(-.4,.32,.02),[0,0,.25]);
  for(let i=0;i<4;i++){lace(V(-.58+i*.02,.18+i*.1,.09),V(-.24+i*.01,.22+i*.11,.09));lace(V(-.53+i*.08,.12,.095),V(-.6+i*.09,.52,.095))}
  for(const[p,q]of[[V(-.2,.52,.14),V(.02,.58,.14)],[V(.02,.58,.14),V(.26,.52,.14)],[V(.26,.52,.14),V(.5,.36,.14)]])lace(p,q);
  mesh(t,new T.TorusGeometry(.4,.018,8,40,Math.PI*.8),ds,V(0,-.05,.15),[0,0,Math.PI*1.1]);
  const b=mesh(t,new T.SphereGeometry(.25,32,24),mat('#f5f0e4'),V(.02,.1,.24));
  for(const s of[-1,1])for(let i=0;i<9;i++){const a=-.95+i*.24;mesh(t,new T.CapsuleGeometry(.009,.045,3,6),mat('#c02626'),V(.02+s*(.25-.13*Math.cos(a)),.1+.21*Math.sin(a),.24+Math.sqrt(Math.max(0,.0625-(.25-.13*Math.cos(a))**2-(.21*Math.sin(a))**2))),[0,0,Math.PI/2+s*.35])}
 },
 pasta(g){const nd='#efcf86',mt='#7d4526',sc='#c5301f';
  // a pile of noodle arms, many and thin
  arms(8,2.05,.17,.055,(t,d,i)=>nd);
  arms(8,1.6,.15,.055,()=>'#e8c274',{off:.39});
  ball(V(0,1.38,0),.98,.082,mt,V(1.03,.95,1));
  for(let i=0;i<46;i++){const a=rnd()*6.28,e=.15+rnd()*1.3,q=V(Math.sin(e)*Math.cos(a),Math.cos(e),Math.sin(e)*Math.sin(a));if(q.z>.55||q.y>.15)continue;ball(q.multiplyScalar(.99).add(V(0,1.38,0)),.07,.04,'#5f3119')}
  // marinara cap with drips
  tube(Array.from({length:33},(_,i)=>{const a=i/32*Math.PI*2,dr=.18*Math.sin(a*5);return V(Math.cos(a)*(.84+dr*.5),1.98-dr-.06,Math.sin(a)*(.82+dr*.5))}),()=>.11,.06,()=>sc);
  ball(V(0,1.86,0),.74,.075,sc,V(1.08,.78,1.05));
  for(let i=0;i<40;i++){const a=rnd()*6.28,k=Math.sqrt(rnd())*.66,x=Math.cos(a)*k,z=Math.sin(a)*k;mesh(g,new T.CapsuleGeometry(.026,.09,3,6),mat('#f7edcf'),V(x,1.93+.6*Math.sqrt(Math.max(.02,1-k*k/.62)),z),[rnd()*3,rnd()*3,1.4])}
  for(const r of[-.6,.35,1.35]){const o=new T.Group();o.position.set(.02,2.52,0);o.rotation.set(0,r*2,.35);g.add(o);mesh(o,new T.SphereGeometry(1,20,14),mat('#3f8a3a'),V(.26,0,0),null,V(.32,.05,.17))}
  for(const s of[-1,1]){eye(g,V(s*.34,1.42,.98),V(s*.3,.1,1),.17,{side:s});ball(V(s*.62,1.14,.76),.1,.05,'#c9684e',V(1,.7,.5))}
  mesh(g,new T.TorusGeometry(.15,.028,8,24,Math.PI),mat('#2a1510'),V(0,1.2,1.02),[-.1,0,Math.PI]);
 },
 mail(g){const nv='#2f5f9e',sk='#e3a981',lt='#8fb6de';
  arms(8,2.0,.25,.066,(t,d)=>t>.86?'#3a3f47':d.y<-.05?lt:nv);
  ball(V(0,1.42,0),.98,.082,d=>d.y<-.42?lt:sk,V(1,.96,.98));
  // cap: crown, band, peak, envelope badge
  ball(V(0,2.02,-.04),.84,.075,d=>d.y<.12?'#1f3f6b':nv,V(1.1,.62,1.08));
  for(let k=0;k<4;k++)tube(Array.from({length:12},(_,i)=>{const a=.35+(Math.PI-.7)*i/11;return V(Math.cos(a)*(.92+k*.1),1.9-k*.045,Math.sin(a)*(.88+k*.12))}),()=>.055,.052,()=>'#1b2430');
  mesh(g,new RoundedBoxGeometry(.4,.27,.07,3,.02),mat('#fbf6ea'),V(0,2.2,.86),[-.35,0,0]);
  for(const s of[-1,1])mesh(g,new T.CapsuleGeometry(.012,.2,3,6),mat('#c2322f'),V(s*.09,2.245,.89),[-.35,0,s*1.02]);
  for(const s of[-1,1]){eye(g,V(s*.33,1.5,.92),V(s*.3,.1,1),.165,{side:s});ball(V(s*.98,1.45,.02),.17,.055,sk,V(.55,1,.7));
   tube([V(0,1.17,1.03),V(s*.2,1.2,1.02),V(s*.4,1.12,.95),V(s*.52,1.2,.86)],t=>.09*(1-.5*t),.045,()=>'#6b3f22')}
  ball(V(0,1.32,1.02),.13,.05,'#d6936a');mesh(g,new T.SphereGeometry(1,16,12),mat('#7a2c25'),V(0,1.0,.93),null,V(.12,.09,.06));
  // letters held in the front arms
  [[-1.05,.62,1.55,.5,'#fbf6ea'],[1.05,.62,1.55,-.5,'#f6e7b8'],[-1.85,.6,.7,1.0,'#f3d3d0']].forEach(([x,y,z,r,c])=>{const o=new T.Group();o.position.set(x,y,z);o.rotation.set(-.5,r*.5,r*.3);g.add(o);
   mesh(o,new RoundedBoxGeometry(.72,.48,.08,3,.03),mat(c));for(const s of[-1,1])mesh(o,new T.CapsuleGeometry(.013,.36,3,6),mat('#8a7a66'),V(s*.16,.09,.045),[0,0,s*1.05]);ball(V(0,.0,.05),.055,.03,'#c2322f')});
 },
 goose(g){const wh='#f3f0e8',or='#ee8a22';
  arms(8,2.0,.23,.066,(t,d)=>d.y<-.05||t>.88?'#d97716':or);
  ball(V(0,1.12,-.1),1.0,.082,wh,V(1.02,.82,1.08));
  tube([V(0,1.5,.25),V(0,2.1,.5),V(0,2.75,.42),V(0,3.2,.42)],t=>.4-.14*t,.075,()=>wh);
  ball(V(0,3.32,.5),.44,.07,wh,V(1,.92,1.08));
  tube([V(0,3.27,.85),V(0,3.2,1.12),V(0,3.14,1.38)],t=>.2-.08*t,.055,()=>or);ball(V(0,3.14,1.38),.12,.05,or,V(1.2,.7,1));
  for(const s of[-1,1]){eye(g,V(s*.33,3.44,.88),V(s*.75,.12,1),.135,{side:s,angry:1});
   ball(V(s*.98,1.25,-.15),.62,.075,'#e6e2d8',V(.3,.68,1.15));}
  tube([V(0,1.35,-1.05),V(0,1.6,-1.35),V(0,1.85,-1.45)],t=>.3-.2*t,.07,()=>wh);
  // blue bow
  for(const s of[-1,1]){ball(V(s*.3,2.2,.95),.23,.055,'#3d7fc1',V(1.25,.8,.45));tube([V(s*.06,2.12,.98),V(s*.2,1.85,1.08),V(s*.28,1.62,1.16)],()=>.07,.05,()=>'#3d7fc1')}
  ball(V(0,2.2,1.0),.12,.05,'#2f689f');
 },
 nurse(g){cup(g,scrubTex(),{rim:'#c9ced1',lid:'#0f5963',handle:'#2a3338',metal:'#d3d8da',thr:'#7fd0cf'});
  const sc=mat('#1b7f88',{roughness:1}),pr=(y)=>y>1.55?.98+(y-1.55)*.0572:.9;
  // real sewn pocket following the cup, with pens and a badge
  const pk=new T.CylinderGeometry(pr(2.35)+.05,pr(1.72)+.04,.68,40,1,true,-.62,.72);mesh(g,pk,new T.MeshStandardMaterial({color:'#1b7f88',roughness:1,side:T.DoubleSide}),V(0,2.02,0));
  mesh(g,new T.TorusGeometry(pr(2.35)+.055,.022,8,40,.72),mat('#0f5963'),V(0,2.36,0),[Math.PI/2,0,Math.PI/2-.1]);
  [[-.42,'#c2322f'],[-.3,'#22282c'],[-.18,'#f3f0e8']].forEach(([a,c])=>{const r=pr(2.4)+.03;mesh(g,new T.CapsuleGeometry(.036,.5,6,12),mat(c,{roughness:.4}),V(Math.sin(a)*r,2.38,Math.cos(a)*r),[-.03,a,0])});
  {const a=.38,r=pr(2.5)+.03,o=new T.Group();o.position.set(Math.sin(a)*r,2.3,Math.cos(a)*r);o.rotation.y=a;g.add(o);
   mesh(o,new T.CylinderGeometry(.1,.1,.05,24),mat('#e9ecec'),V(0,.42,0),[Math.PI/2,0,0]);mesh(o,new T.BoxGeometry(.03,.2,.01),mat('#22282c'),V(0,.28,.01));
   mesh(o,new RoundedBoxGeometry(.34,.44,.03,3,.02),mat('#fbfbf8',{roughness:.4}),V(0,0,.01));mesh(o,new T.BoxGeometry(.34,.1,.012),mat('#c2322f'),V(0,.17,.025));
   for(let i=0;i<3;i++)mesh(o,new T.BoxGeometry(.22-.05*i,.022,.01),mat('#8b969b'),V(0,.05-i*.07,.027));mesh(o,new T.SphereGeometry(.01),mat('#fff'))}
  // stethoscope draped around the neck of the cup
  const tb=mat('#20272b',{roughness:.5}),rg=(a,y,e=.05)=>V(Math.sin(a)*(pr(y)+e),y,Math.cos(a)*(pr(y)+e));
  mesh(g,new T.TubeGeometry(new T.CatmullRomCurve3([rg(-1.25,3.2,.07),rg(-.85,3.0),rg(-.35,2.88),rg(.02,2.86),rg(.12,2.7),rg(.05,2.62)]),50,.045,10),tb);
  mesh(g,new T.TubeGeometry(new T.CatmullRomCurve3([rg(1.05,3.2,.07),rg(.7,3.02),rg(.3,2.88),rg(.02,2.86)]),40,.045,10),tb);
  const hs=rg(.05,2.56,.07);mesh(g,new T.CylinderGeometry(.15,.15,.07,32),mat('#d3d8da',{metalness:1,roughness:.25}),hs,[Math.PI/2,0,0]);mesh(g,new T.CylinderGeometry(.11,.11,.08,32),mat('#f4f4f0'),hs,[Math.PI/2,0,0]);
  // topper: scrub cap heart
  const t=new T.Group();t.position.set(.18,4.95,0);t.rotation.set(0,-.25,-.1);g.add(t);const sh=new T.Shape();sh.moveTo(0,-.42);sh.bezierCurveTo(-.62,.0,-.5,.5,-.2,.46);sh.bezierCurveTo(-.06,.44,0,.32,0,.26);sh.bezierCurveTo(0,.32,.06,.44,.2,.46);sh.bezierCurveTo(.5,.5,.62,0,0,-.42);
  mesh(t,new T.ExtrudeGeometry(sh,{depth:.2,bevelEnabled:true,bevelSize:.06,bevelThickness:.06,bevelSegments:5}),mat('#c9352f',{roughness:.45}),V(0,0,-.1));
  const ek=new T.CatmullRomCurve3([[-.3,.06],[-.14,.06],[-.08,.2],[0,-.14],[.07,.12],[.12,.06],[.3,.06]].map(p=>V(p[0],p[1],.175)),false,'catmullrom',.05);mesh(t,new T.TubeGeometry(ek,80,.02,8),mat('#ffffff'));
 },
 mahj(g){cup(g,mjTex(),{rim:'#d7b160',lid:'#1c6a4c',handle:'#1f7a57',metal:'#d7b160',thr:'#d7b160'});
  const t=new T.Group();t.position.set(.18,5.0,0);t.rotation.set(0,-.35,-.1);g.add(t);
  mesh(t,new RoundedBoxGeometry(.78,1.04,.26,5,.07),mat('#f7f0dd',{roughness:.25}),V(0,0,.07));mesh(t,new RoundedBoxGeometry(.78,1.04,.2,5,.07),mat('#1f7a57',{roughness:.25}),V(0,0,-.13));
  const pl=new T.PlaneGeometry(.62,.88);const m=mesh(t,pl,new T.MeshStandardMaterial({map:cvs(310,440,(x,w,h)=>{x.fillStyle='#f7f0dd';x.fillRect(0,0,w,h);flower(x,w/2,h/2,1.5)}),roughness:.3}),V(0,0,.202));m.castShadow=false;
  const ts=mat('#c2322f');mesh(t,new T.CylinderGeometry(.02,.02,.24,8),ts,V(.32,-.6,0));mesh(t,new T.SphereGeometry(.055,12,10),mat('#d7b160'),V(.32,-.72,0));mesh(t,new T.CylinderGeometry(.03,.08,.32,14),ts,V(.32,-.9,0));
 }};
function flower(x,cx,cy,k){x.save();x.translate(cx,cy);x.scale(k,k);x.strokeStyle='#1f7a57';x.lineWidth=6;x.beginPath();x.moveTo(0,20);x.quadraticCurveTo(-6,70,4,112);x.stroke();x.fillStyle='#1f7a57';for(const s of[-1,1]){x.beginPath();x.ellipse(s*24,72,26,10,s*-.6,0,7);x.fill()}
 for(let i=0;i<5;i++){x.save();x.rotate(i*Math.PI*.4);x.fillStyle='#c9352f';x.beginPath();x.ellipse(0,-42,25,36,0,0,7);x.fill();x.fillStyle='#e8776a';x.beginPath();x.ellipse(0,-36,11,20,0,0,7);x.fill();x.restore()}x.fillStyle='#d7b160';x.beginPath();x.arc(0,0,17,0,7);x.fill();x.restore()}
function scrubTex(){return cvs(2048,1024,(x,w,h)=>{x.fillStyle='#22939c';x.fillRect(0,0,w,h);for(let i=0;i<w;i+=4){x.fillStyle=`rgba(0,0,0,${rnd()*.07})`;x.fillRect(i,0,2,h)}for(let i=0;i<h;i+=4){x.fillStyle=`rgba(255,255,255,${rnd()*.06})`;x.fillRect(0,i,w,2)}
  for(let k=0;k<4;k++){const c=k*512+256;x.fillStyle='#f0d3bd';x.beginPath();x.moveTo(c-105,0);x.lineTo(c,215);x.lineTo(c+105,0);x.fill();x.strokeStyle='#17717a';x.lineWidth=34;x.beginPath();x.moveTo(c-122,-10);x.lineTo(c,232);x.lineTo(c+122,-10);x.stroke();x.strokeStyle='#7fd0cf';x.lineWidth=3;x.setLineDash([12,8]);for(const o of[-12,12]){x.beginPath();x.moveTo(c-122+o,-10);x.lineTo(c+o*.2,232+o*1.6);x.lineTo(c+122-o,-10);x.stroke()}x.beginPath();x.moveTo(0,h-70);x.lineTo(w,h-70);x.stroke();x.setLineDash([])}})}
function mjTex(){return cvs(2048,1024,(x,w,h)=>{x.fillStyle='#f5eedb';x.fillRect(0,0,w,h);x.fillStyle='#1f7a57';x.fillRect(0,h*.56,w,h*.44);x.fillStyle='#d7b160';x.fillRect(0,h*.555,w,10);
  for(let k=0;k<16;k++){const X=k*128;x.fillStyle='rgba(255,255,255,.07)';x.fillRect(X+8,h*.58,18,h);x.fillStyle='rgba(0,0,0,.12)';x.fillRect(X+118,h*.58,10,h);x.fillStyle='rgba(0,0,0,.16)';for(const y of[.68,.84])x.fillRect(X,h*(y+(k%2)*.05),128,7)}
  for(let k=0;k<8;k++){const c=k*256+128,y=h*.29;x.fillStyle='rgba(80,60,30,.25)';x.beginPath();x.roundRect(c-100,y-206,212,424,26);x.fill();x.fillStyle='#fbf6e8';x.beginPath();x.roundRect(c-104,y-212,208,420,26);x.fill();x.strokeStyle='#cdbf9c';x.lineWidth=3;x.stroke();
   if(k%4==0)flower(x,c,y-26,1.35);
   else if(k%4==1){for(const[i,j]of[[-1,-1],[1,-1],[-1,0],[1,0],[-1,1],[1,1]]){const X=c+i*46,Y=y+j*118;[['#1f7a57',42],['#fbf6e8',32],[j?'#2b5fa8':'#c9352f',25],['#fbf6e8',9]].forEach(([q,r])=>{x.fillStyle=q;x.beginPath();x.arc(X,Y,r,0,7);x.fill()})}}
   else if(k%4==2){for(let i=0;i<6;i++){const X=c+(i%3-1)*58,Y=y+(i<3?-92:92);x.fillStyle=i%3==1?'#c9352f':'#1f7a57';x.beginPath();x.roundRect(X-14,Y-74,28,148,13);x.fill();x.fillStyle='#fbf6e8';x.fillRect(X-14,Y-4,28,7)}}
   else{x.strokeStyle='#2b5fa8';x.lineWidth=16;x.strokeRect(c-62,y-160,124,310);x.lineWidth=5;x.strokeRect(c-42,y-138,84,266)}}})}

function cvs(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.wrapS=T.RepeatWrapping;return t}
const grain=(x,w,h,n,a)=>{for(let i=0;i<n;i++){x.fillStyle=`rgba(${rnd()>.5?'255,255,255':'0,0,0'},${a*rnd()})`;x.fillRect(rnd()*w,rnd()*h,1+rnd()*3,1+rnd()*3)}};
function bookTex(){return cvs(2048,1024,(x,w,h)=>{x.fillStyle='#24503d';x.fillRect(0,0,w,h);
  for(let i=0;i<w;i+=5){x.fillStyle=`rgba(0,0,0,${.05+rnd()*.09})`;x.fillRect(i,0,2,h)}for(let i=0;i<h;i+=5){x.fillStyle=`rgba(255,255,255,${.02+rnd()*.05})`;x.fillRect(0,i,w,2)}
  x.strokeStyle=x.fillStyle='#dcb55c';for(let k=0;k<4;k++){const X=k*512,m=26;x.lineWidth=7;x.strokeRect(X+m,60,512-2*m,h-120);x.lineWidth=2.5;x.strokeRect(X+m+16,76,512-2*m-32,h-152);
   const cx=X+256,cy=h/2;x.lineWidth=4;
   for(const[sx,sy]of[[1,1],[-1,1],[1,-1],[-1,-1]]){x.save();x.translate(cx-sx*190,cy-sy*410);x.scale(sx,sy);for(let i=0;i<4;i++){x.beginPath();x.arc(0,0,34+i*24,0,Math.PI/2);x.stroke()}x.beginPath();x.arc(26,26,8,0,7);x.fill();x.restore()}
   x.save();x.translate(cx,h*.3);x.scale(.86,.86);x.translate(-cx,-cy);
   x.beginPath();x.ellipse(cx,cy,150,205,0,0,7);x.stroke();x.beginPath();x.arc(cx,cy-60,62,.6,5.7);x.arc(cx+30,cy-60,48,5.4,.9,true);x.fill();
   x.beginPath();x.moveTo(cx,cy+70);x.quadraticCurveTo(cx-55,cy+36,cx-112,cy+58);x.lineTo(cx-112,cy+128);x.quadraticCurveTo(cx-55,cy+106,cx,cy+140);x.quadraticCurveTo(cx+55,cy+106,cx+112,cy+128);x.lineTo(cx+112,cy+58);x.quadraticCurveTo(cx+55,cy+36,cx,cy+70);x.lineTo(cx,cy+140);x.stroke();
   for(const[a,b,r]of[[60,-110,13],[88,-50,8],[40,-20,7],[-96,-120,8],[0,-255,14],[0,255,14]]){x.beginPath();for(let i=0;i<8;i++){const q=i*Math.PI/4,z=i%2?r*.32:r*1.5;x.lineTo(cx+a+Math.cos(q)*z,cy+b+Math.sin(q)*z)}x.fill()}x.restore();x.beginPath();x.ellipse(cx,h*.74,60,80,0,0,7);x.stroke();x.beginPath();for(let i=0;i<8;i++){const q=i*Math.PI/4,z=i%2?12:44;x.lineTo(cx+Math.cos(q)*z,h*.74+Math.sin(q)*z)}x.fill()}
  grain(x,w,h,14000,.09)})}
function ballTex(){return cvs(2048,1024,(x,w,h)=>{x.fillStyle='#efe7d6';x.fillRect(0,0,w,h);grain(x,w,h,30000,.07);
  for(const c of[256,1280]){for(const s of[-1,1]){const f=y=>c+s*(150+150*Math.pow((y-h/2)/(h/2),2));x.strokeStyle='rgba(90,70,50,.55)';x.lineWidth=4;x.beginPath();for(let y=0;y<=h;y+=8)x.lineTo(f(y),y);x.stroke();
    x.strokeStyle='#c4262a';x.lineWidth=11;x.lineCap='round';for(let y=18;y<h;y+=44){const X=f(y);x.beginPath();x.moveTo(X-32,y-14);x.lineTo(X,y+8);x.lineTo(X+32,y-14);x.stroke()}}}
 })}
function cup(g,tx,o){const metal=mat(o.metal,{metalness:1,roughness:.28,envMapIntensity:1.1});
  const pr=[[.0,0],[.70,0],[.74,.05],[.80,1.15],[.90,1.38],[.98,1.55],[1.08,3.3],[1.08,3.32]].map(p=>new T.Vector2(...p));
  const pr2=new T.CatmullRomCurve3(pr.slice(2,7).map(p=>V(p.x,p.y,0)),false,'catmullrom',.25).getPoints(60).map(p=>new T.Vector2(p.x,p.y));
  const lg=new T.LatheGeometry(pr2,96);{const P=lg.attributes.position,U=lg.attributes.uv,a=pr2[0].y,b=pr2.at(-1).y;for(let i=0;i<P.count;i++)U.setY(i,(P.getY(i)-a)/(b-a))}tx.repeat.set(1,1);tx.offset.x=o.stitch?.625:.62;
  const bump=tx;mesh(g,lg,mat('#ffffff',{map:tx,bumpMap:bump,bumpScale:1.2,roughness:.72,envMapIntensity:.5}));
  mesh(g,new T.CylinderGeometry(.745,.72,.16,96),metal,V(0,.06,0));mesh(g,new T.CylinderGeometry(1.1,1.095,.15,96),metal,V(0,3.36,0));
  mesh(g,new T.CylinderGeometry(1.0,1.04,.2,96),new T.MeshPhysicalMaterial({color:o.lid,roughness:.15,clearcoat:1}),V(0,3.52,0));
  mesh(g,new T.CylinderGeometry(.34,.38,.1,48),new T.MeshPhysicalMaterial({color:o.lid,roughness:.2,clearcoat:1}),V(.18,3.65,0));
  mesh(g,new T.CylinderGeometry(.075,.075,1.2,24),metal,V(.18,4.1,0));
  const hd=new T.CatmullRomCurve3([V(1.0,2.95,0),V(1.5,3.0,0),V(1.84,2.75,0),V(1.8,2.0,0),V(1.66,1.55,0),V(1.3,1.42,0),V(.93,1.62,0)]);
  const G=new T.Group();G.rotation.y=-.45;g.add(G);mesh(G,new T.TubeGeometry(hd,80,.135,20),mat(o.handle,{roughness:.6}));
  for(const[x,y]of[[1.1,2.96],[.98,1.57]])mesh(G,new T.CylinderGeometry(.18,.18,.16,32),metal,V(x,y,0),[0,0,Math.PI/2]);
  const st=mat(o.thr||(o.stitch?'#c4262a':'#dcb55c'));for(let i=6;i<75;i+=2){const p=hd.getPointAt(i/80),q=hd.getPointAt((i+1)/80);mesh(G,new T.TubeGeometry(new T.LineCurve3(p.clone().add(V(0,0,.137)),q.clone().add(V(0,0,.137))),1,.013,6),st)}}
const BG={cow:['#cfd9c4','#dfe6d6'],dach:['#e9c9a0','#f0dabd'],vac:['#a9cfe0','#c4dfeb'],book:['#c9ae93','#dcc8b3'],ball:['#8fb07a','#a7c293'],pasta:['#e8b7a2','#f0d2c4'],mail:['#f0c95c','#f4dc95'],goose:['#9fc9d8','#bfdde7'],nurse:['#e9a99b','#f0c6bb'],mahj:['#e5a9b8','#efc8d1']};
window.shot=id=>{R=7;bobs=[];const s=new T.Scene();s.environment=env;s.environmentIntensity=.45;s.background=C(BG[id][0]);
  const g=new T.Group();s.add(g);P[id](g);if(bobs.length)flush(g);const toy=!['book','ball','nurse','mahj'].includes(id);
  const f=new T.Mesh(new T.PlaneGeometry(80,80),mat(BG[id][1],{roughness:1,envMapIntensity:.6}));f.rotation.x=-Math.PI/2;f.position.y=toy?0:-.03;f.receiveShadow=true;s.add(f);s.fog=new T.Fog(BG[id][0],12,24);
  const k=new T.DirectionalLight('#fff3e0',2.9);k.position.set(-4,8,6);k.castShadow=true;k.shadow.mapSize.set(2048,2048);Object.assign(k.shadow.camera,{left:-5,right:5,top:6,bottom:-4});k.shadow.radius=6;k.shadow.bias=-.0006;k.shadow.normalBias=.02;s.add(k);
  const r=new T.DirectionalLight('#dfe9ff',.9);r.position.set(5,4,-4);s.add(r);
  const c=new T.PerspectiveCamera(30,W/H,.1,100);if(id=='goose'){c.position.set(4.2,5.2,12.2);c.lookAt(0,1.55,.1)}else if(toy){c.position.set(.9,5.4,12.2);c.lookAt(0,1.15,0);g.rotation.y=.18}else{c.position.set(.6,4.6,13.2);c.lookAt(.3,2.72,0)}
  rn.render(s,c);return rn.domElement.toDataURL('image/jpeg',.9)};
window.ready=1;
