// Kinetik Reels motoru: her karede ciz(t) çağrılır, tüm hareket t'ye bağlıdır.
const kl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),cik=v=>1-Math.pow(1-kl(v),4),gir=v=>Math.pow(kl(v),3),yay=v=>{v=kl(v);const c=1.5;return 1+(c+1)*Math.pow(v-1,3)+c*Math.pow(v-1,2)},yum=v=>{v=kl(v);return v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2};
const ar=(t,a,d,f=cik)=>f((t-a)/d),l=(a,b,k)=>a+(b-a)*k,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
// el: giriş (g) ve çıkış (c) saniyesi; dx,dy,r,s = giriş başlangıcı, b = bulanıklık
function koy(el,t,g,c,o={}){const {dx=0,dy=60,r=0,r1=0,s=.96,b=22,gs=.5,cs=.28,ty=yay,cy=-50,x=0,y=0,olc=1}=o;
 if(t<g||t>c+cs){el.style.visibility='hidden';return 0}
 const k=ty((t-g)/gs),n=cik((t-g)/gs),q=gir((t-c)/cs),bl=(1-cik((t-g)/(gs*.8)))*b+q*18;
 el.style.visibility='visible';el.style.opacity=kl((t-g)/(gs*.35))*(1-q);el.style.filter=bl>.3?`blur(${bl.toFixed(1)}px)`:'none';
 el.style.transform=`translate(${x+l(dx,0,k)}px,${y+l(dy,0,k)+cy*q}px) rotate(${l(r,r1,k)}deg) scale(${l(s,1,k)*olc})`;return n*(1-q)}
let ALT=[];
function altKur(L){const kok=$('#alt');L.forEach(([a,b,m])=>{const d=document.createElement('div');d.className='alt';const W=m.split(' ').map(w=>{const i=document.createElement('span');i.textContent=w.replace(/\*/g,'');if(w.includes('*'))i.className='v';d.append(i,' ');return i});kok.append(d);ALT.push([a,b,d,W])})}
function altCiz(t){ALT.forEach(([a,b,d,W,Z])=>{const ac=t>=a&&t<b;d.style.visibility=ac?'visible':'hidden';if(!ac)return;const ad=Math.min(.2,(b-a)*.62/W.length);d.style.opacity=1-kl((t-b+.1)/.1);W.forEach((w,i)=>{const k=ar(t,Z?Z[i]-.05:a+i*ad,.26);w.style.opacity=k;w.style.filter=k<.98?`blur(${(1-k)*12}px)`:'none';w.style.transform=`translateY(${(1-k)*16}px)`})})}
const yazi=(s,t,a,d)=>s.slice(0,Math.round(kl((t-a)/d)*s.length));
// Sesle eşlenmiş altyazı: [[cümle, [kelime başlangıçları]], ...], son = son cümlenin bitişi
function altSes(L,son){altKur(L.map(([m,w],i)=>[w[0]-.04,i<L.length-1?L[i+1][1][0]-.05:son,m]));ALT.forEach((a,i)=>a[4]=L[i][1])}
// Video saniyesini sahne saniyesine çevirir; ilk çıpadan önce ikisi aynıdır
function harita(H,t){if(t<H[0][0])return t;let i=0;while(i<H.length-2&&t>=H[i+1][0])i++;const [a,b]=H[i],[c,d]=H[i+1];return b+(t-a)*(d-b)/(c-a)}
