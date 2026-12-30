// node r.js id fps|list(t,t,..) outdir
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const[,,id,m,out]=process.argv;fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const mk=async()=>{const p=await b.newPage();p.on('pageerror',e=>console.log(e.message));p.on('console',c=>c.type()=='error'&&console.log(c.text()));await p.goto('file://'+__dirname+'/i.html');return p};
const p0=await mk();let ts;if(m.includes(','))ts=m.split(',').map(Number);else{const d=await p0.evaluate(i=>dur(i),id);ts=Array.from({length:Math.round(d*m)},(_,i)=>i/m)}
let n=0;const st=Date.now();const w=async p=>{while(n<ts.length){const i=n++;const f=`${out}/${String(i).padStart(4,'0')}.jpg`;if(fs.existsSync(f))continue;const d=await p.evaluate(([a,t])=>frame(a,t),[id,ts[i]]);fs.writeFileSync(f,Buffer.from(d.split(',')[1],'base64'))}};
await Promise.all([w(p0),...await Promise.all(Array.from({length:+process.env.N||1},async()=>w(await mk())))]);console.log(id,ts.length,'frames',(Date.now()-st)/1000,'s');await b.close()})()
