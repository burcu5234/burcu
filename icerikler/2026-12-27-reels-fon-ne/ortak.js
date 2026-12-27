// Bölüm 2 ve sonrası için ortak çizim araçları
var LG;const x=document.getElementById("c").getContext('2d');
const kl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),e=v=>{v=kl(v);return v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2},ar=(t,a,b)=>e((t-a)/(b-a)),l=(a,b,k)=>a+(b-a)*k;
const G='#C49C56',CX=540;
function nokta(px,py,r,f,al=1){if(r<=0||al<=0)return;x.globalAlpha=al;x.fillStyle=f;x.beginPath();x.arc(px,py,r,0,7);x.fill();x.globalAlpha=1}
function halka(px,py,r,k=1,al=1){x.globalAlpha=al*.09;x.fillStyle=G;x.beginPath();x.arc(px,py,r,0,7);if(k>=1)x.fill();x.globalAlpha=al;x.strokeStyle=G;x.lineWidth=5;x.beginPath();x.arc(px,py,r,-1.57,-1.57+6.284*k);x.stroke();x.globalAlpha=1}
function yaz(s,px,py,f,renk,al=1,h='left'){x.globalAlpha=al;x.font=f;x.fillStyle=renk;x.textAlign=h;x.fillText(s,px,py);x.globalAlpha=1}
// S: [baş, son, Poppins satırları, Playfair satırı]
function yazilar(t,S){S.forEach(([a,b,P1,em],i)=>{const g=i?ar(t,a,a+.45):1,o=i<S.length-1?1-ar(t,b-.3,b):1,al=g*o;if(al<=0||t<a||t>b+.01)return;const dy=(1-g)*26;
  P1.forEach((s,j)=>yaz(s,84,448+j*88+dy,'700 76px Poppins','#FAF3E9',al));const eg=i?ar(t,a+.8,a+1.3):ar(t,.9,1.5);yaz(em,84,448+P1.length*88+8+(1-eg)*20,'italic 500 80px "Playfair Display"','#D7B066',eg*o)})}
function ust(b){if(LG){const h=80,w=LG.width/LG.height*h;x.drawImage(LG,84,258,w,h)}yaz(b,996,312,'500 32px Poppins','#D7B066',1,'right')}
window.hazirla=async u=>{LG=new Image();LG.src=u;await LG.decode();for(const f of['700 76px Poppins','600 40px Poppins','500 32px Poppins','400 30px Poppins','italic 500 80px "Playfair Display"'])await document.fonts.load(f,'Aığşç?');await document.fonts.ready;ciz(0)};
