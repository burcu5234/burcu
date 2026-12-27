// node yazi.js yazi1.html iz.json CIKTI_KLASORU [kare,kare]: saydam yazı katmanı üretir
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
(async()=>{const [h,iz,out,k]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});const Z=JSON.parse(fs.readFileSync(iz)),L='data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'../../../marka/logo/acik-zemin.png')).toString('base64');
const b=await chromium.launch(),K=k?k.split(',').map(Number):Z.map((_,i)=>i),W=3;
await Promise.all(Array.from({length:W},async(_,w)=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e.message);process.exitCode=1});await p.goto(pathToFileURL(path.resolve(h)).href);await p.evaluate(([l,z])=>hazirla(l,z),[L,Z]);
for(let i=w;i<K.length;i+=W){const d=await p.evaluate(t=>{ciz(t);return document.querySelector('canvas').toDataURL('image/png')},K[i]/24);fs.writeFileSync(path.join(out,String(K[i]).padStart(5,'0')+'.png'),Buffer.from(d.split(',')[1],'base64'))}}));await b.close()})();
