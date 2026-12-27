// node render.js bolum1.html CIKTI [sn,sn...]  (saniye verilmezse 30 fps tüm kareler)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
(async()=>{const [h,out,k]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});const L='data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'../../marka/logo/koyu-zemin.png')).toString('base64');
const bs=await Promise.all([0,1,2,3].map(()=>chromium.launch()));let n=0,K;
await Promise.all(bs.map(async b=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e.message);process.exitCode=1});await p.goto(pathToFileURL(path.resolve(h)).href);await p.evaluate(u=>hazirla(u),L);const S=await p.evaluate(()=>SURE);K=K||(k?k.split(',').map(s=>Math.round(s*30)):Array.from({length:Math.round(S*30)},(_,i)=>i));
while(n<K.length){const f=K[n++];await p.evaluate(t=>ciz(t),f/30);await p.screenshot({path:path.join(out,String(f).padStart(5,'0')+'.jpg'),type:'jpeg',quality:94})}await b.close()}))})();
