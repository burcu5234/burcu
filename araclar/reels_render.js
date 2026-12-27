// Kullanım: node araclar/reels_render.js KLASOR/bolum1.html [saniye,saniye...]
// Saniye verilirse yalnızca o kareleri kaydeder; verilmezse 30 fps sessiz MP4 üretir.
const {chromium}=require('playwright'),fs=require('fs'),os=require('os'),path=require('path'),{pathToFileURL}=require('url'),{execFileSync}=require('child_process');
(async()=>{const g=path.resolve(process.argv[2]),sn=process.argv[3]&&process.argv[3].split(',').map(Number),out=path.join(path.dirname(g),'cikti');fs.mkdirSync(out,{recursive:true});
const logo='data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'../marka/logo/koyu-zemin.png')).toString('base64'),tmp=fs.mkdtempSync(path.join(process.env.TMPDIR||os.tmpdir(),'reels-'));
const b=await chromium.launch(),W=sn?1:Math.min(4,os.cpus().length);let sure;
const is=async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e.message);process.exitCode=1});await p.goto(pathToFileURL(g).href);await p.evaluate(u=>hazirla(u),logo);sure=await p.evaluate(()=>SURE);
const K=sn?sn.map(s=>s*30):Array.from({length:sure*30},(_,i)=>i);for(let i=w;i<K.length;i+=W){const d=await p.evaluate(t=>{ciz(t);return document.querySelector('canvas').toDataURL('image/jpeg',.95)},K[i]/30);fs.writeFileSync(sn?path.join(out,`kare-${sn[i]}.jpg`):path.join(tmp,String(i).padStart(5,'0')+'.jpg'),Buffer.from(d.split(',')[1],'base64'))}};
await Promise.all(Array.from({length:W},(_,w)=>is(w)));await b.close();
if(!sn){const m=path.join(out,path.basename(g,'.html')+'.mp4');execFileSync('ffmpeg',['-y','-loglevel','error','-framerate','30','-i',path.join(tmp,'%05d.jpg'),'-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',m]);console.log(sure+' sn → '+m)}fs.rmSync(tmp,{recursive:true,force:true})})();
