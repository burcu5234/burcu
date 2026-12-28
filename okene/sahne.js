const W=1080,H=1920,cv=document.getElementById('c'),C=cv.getContext('2d');
const mk=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const A=mk(),a=A.getContext('2d'),Lc=mk(270,480),L=Lc.getContext('2d');
const cl=(x,l=0,h=1)=>Math.max(l,Math.min(h,x)),mix=(p,q,k)=>p+(q-p)*k,pr=(t,p,q)=>cl((t-p)/(q-p)),ez=x=>x*x*(3-2*x),eo=x=>1-(1-x)**3,ei=x=>x*x*x;
const R=n=>{const x=Math.sin(n*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const nz=(x,s=0)=>{const i=Math.floor(x),f=ez(x-i);return mix(R(i+s*57),R(i+1+s*57),f)*2-1};
const TAU=Math.PI*2,S=Math.sin,K=Math.cos;
const lg=(g,x0,y0,x1,y1,...st)=>{const q=g.createLinearGradient(x0,y0,x1,y1);st.forEach(([o,c])=>q.addColorStop(o,c));return q};
function glow(g,x,y,r,col,al=1){if(al<=0||r<=0)return;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=al;const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,`rgba(${col},1)`);q.addColorStop(.25,`rgba(${col},.45)`);q.addColorStop(.6,`rgba(${col},.1)`);q.addColorStop(1,`rgba(${col},0)`);g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
const FEN='255,176,84',SOG='96,150,170';
const poly=(g,p,f)=>{g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();if(f){g.fillStyle=f;g.fill()}};
const cap=(g,x0,y0,x1,y1,w0,w1,f)=>{const an=Math.atan2(y1-y0,x1-x0),n=an+Math.PI/2;g.beginPath();g.arc(x0,y0,w0/2,n,n+Math.PI);g.arc(x1,y1,w1/2,n+Math.PI,n+TAU);g.closePath();g.fillStyle=f;g.fill()};
// ışık haritası: sahne * ışık
function isik(amb,fn){L.globalCompositeOperation='source-over';L.setTransform(1,0,0,1,0,0);L.fillStyle=amb;L.fillRect(0,0,270,480);L.setTransform(.25,0,0,.25,0,0);fn(L);a.save();a.setTransform(1,0,0,1,0,0);a.globalCompositeOperation='multiply';a.imageSmoothingQuality='high';a.drawImage(Lc,0,0,W,H);a.restore()}
function kar(g,t,n,vy,al=.5,seed=0,col='190,214,216'){for(let i=0;i<n;i++){const z=.4+R(i+seed)*1.6,x=((R(i*3+seed)*W+S(t*.5+i)*26*z)%W+W)%W,y=((R(i*7+seed)*H+t*vy*z)%H+H)%H;g.fillStyle=`rgba(${col},${al*(.25+.75*R(i*5))*Math.min(1,z)})`;g.beginPath();g.arc(x,y,1.3*z+.5,0,TAU);g.fill()}}
function kabar(g,x,y,r,al){g.strokeStyle=`rgba(200,228,230,${al})`;g.lineWidth=Math.max(1.5,r*.12);g.beginPath();g.arc(x,y,r,0,TAU);g.stroke();g.beginPath();g.arc(x-r*.3,y-r*.3,r*.45,3.4,4.6);g.stroke()}
function kabarlar(g,t,x,y,n,sp,al,yay=90){for(let i=0;i<n;i++){const p=((t*sp+R(i))%1),d=p*(500+500*R(i*3));kabar(g,x+(R(i*5)-.5)*yay*(1+p*2)+S(t*3+i*2)*14,y-d,4+R(i*9)*13*(.5+p),al*(1-p))}}
// el: bilek (0,0), parmaklar yukarı
function el(g,x,y,sc,rot,o){const{ac=1,ten='#7a4c35',kenar='#e8a765',kol=null,buk=0,ters=1,kolU=900}=o;g.save();g.translate(x,y);g.rotate(rot);g.scale(sc*ters,sc);
 const F=[[-47,-108,100,-.26],[-16,-120,122,-.08],[17,-118,114,.09],[46,-104,88,.28]];
 const ciz=(col,e,dx)=>{g.save();g.translate(dx,0);cap(g,0,-10,8,kolU,88+e,150+e,col);
  g.beginPath();g.moveTo(-46-e/2,10);g.bezierCurveTo(-62-e/2,-30,-70-e/2,-80,-60-e/2,-116);g.quadraticCurveTo(0,-146-e/2,60+e/2,-110);g.bezierCurveTo(68+e/2,-60,56+e/2,-20,46+e/2,10);g.closePath();g.fillStyle=col;g.fill();
  for(const[fx,fy,l,an]of F){const q=an*ac,b=q+buk*(an<0?.7:.5)+ (1-ac)*.1,x1=fx+S(q)*l*.52,y1=fy-K(q)*l*.52,x2=x1+S(b)*l*.55*(1-buk*.45),y2=y1-K(b)*l*.55*(1-buk*.45);cap(g,fx,fy+10,x1,y1,35+e,31+e,col);cap(g,x1,y1,x2,y2,31+e,24+e,col)}
  const q=-.95*ac-.15;cap(g,-44,-30,-44+S(q)*72,-34-K(q)*72,44+e,34+e,col);cap(g,-44+S(q)*72,-34-K(q)*72,-44+S(q)*72+S(q+.45)*52,-34-K(q)*72-K(q+.45)*52,33+e,24+e,col);g.restore()};
 ciz(kenar,7,-3);ciz(ten,0,2);
 // eklem ve avuç çizgileri
 g.strokeStyle='rgba(30,12,8,.45)';g.lineWidth=4;g.lineCap='round';g.beginPath();g.moveTo(-40,-92);g.quadraticCurveTo(0,-70,46,-88);g.moveTo(-30,-20);g.quadraticCurveTo(-14,-60,-44,-84);g.stroke();
 for(const[fx,fy,l,an]of F){const q=an*ac,x1=fx+S(q)*l*.52,y1=fy-K(q)*l*.52;g.beginPath();g.moveTo(x1-10,y1);g.lineTo(x1+10,y1+2);g.stroke()}
 if(kol){cap(g,1,46,8,kolU,112,170,kol);g.fillStyle='rgba(255,150,60,.9)';g.fillRect(-57,40,116,20)}
 g.restore()}
// figür: eklemli siluet
function figur(g,x,y,s,rot,p,col,kenar){g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);
 const J=(x,y,an,l)=>[x+S(an)*l,y+K(an)*l];
 const ciz=(c,e)=>{const uz=(sx,sy,a1,a2,l1,l2,w1,w2,w3,ayak)=>{const[k,q]=J(sx,sy,a1,l1),[u,v]=J(k,q,a2,l2);cap(g,sx,sy,k,q,w1+e,w2+e,c);cap(g,k,q,u,v,w2+e,w3+e,c);if(ayak)cap(g,u,v,u+16*ayak,v+5,w3+e,12+e,c);else cap(g,u,v,u+S(a2)*9,v+K(a2)*9,14+e,11+e,c)};
  uz(-13,52,p[4],p[5],54,54,30,22,15,p[8]??-1);uz(13,52,p[6],p[7],54,54,30,22,15,p[8]??1);
  g.beginPath();g.moveTo(-30-e/2,-46);g.quadraticCurveTo(0,-62-e/2,30+e/2,-46);g.lineTo(23+e/2,58+e/2);g.lineTo(-23-e/2,58+e/2);g.closePath();g.fillStyle=c;g.fill();
  uz(-29,-38,p[0],p[1],44,42,21,17,12);uz(29,-38,p[2],p[3],44,42,21,17,12);
  cap(g,0,-52,0,-70,20+e,20+e,c);g.beginPath();g.ellipse(0,-88,18+e/2,22+e/2,0,0,TAU);g.fill()};
 if(kenar)ciz(kenar,4);ciz(col,0);g.restore()}
// römorkör (merkez su hattı)
function gemi(g,s,isikli,kesit){g.save();g.scale(s,s);
 poly(g,[[-330,-70],[-318,40],[-250,112],[240,112],[330,30],[368,-120],[250,-86],[120,-66]],'#1c3340');poly(g,[[-322,10],[-318,40],[-250,112],[240,112],[330,30],[340,-10]],'#6d2f28');
 g.fillStyle='#33525d';g.fillRect(-330,-82,430,14);
 if(!kesit){poly(g,[[-60,-70],[-60,-170],[190,-170],[205,-78]],'#c9c3ae');poly(g,[[0,-170],[14,-262],[170,-262],[184,-170]],'#a9a894');g.fillStyle='#7c3a2c';g.fillRect(-46,-250,40,84);g.fillStyle='#22323a';g.fillRect(-46,-262,40,18);
  g.strokeStyle='#8d9688';g.lineWidth=7;g.beginPath();g.moveTo(90,-262);g.lineTo(90,-372);g.moveTo(58,-330);g.lineTo(122,-330);g.moveTo(-280,-80);g.lineTo(-280,-150);g.lineTo(-200,-80);g.stroke();
  for(let i=0;i<4;i++){g.fillStyle=isikli>0?`rgba(255,190,100,${isikli})`:'#0c171d';g.fillRect(24+i*38,-240,28,34)}
  for(let i=0;i<5;i++){g.fillStyle=isikli>0?`rgba(255,180,90,${isikli})`:'#0c171d';g.beginPath();g.arc(-30+i*48,-124,12,0,TAU);g.fill()}}
 g.strokeStyle='rgba(10,20,26,.6)';g.lineWidth=3;for(let i=0;i<9;i++){g.beginPath();g.moveTo(-290+i*66,-60);g.lineTo(-280+i*62,104);g.stroke()}
 for(let i=0;i<6;i++){g.beginPath();g.arc(-260+i*100,-28,17,0,TAU);g.strokeStyle='#0a1217';g.lineWidth=11;g.stroke()}
 g.fillStyle='#8a7a50';g.beginPath();g.ellipse(-262,120,10,40,0,0,TAU);g.fill();g.restore()}
const dalga=(x,t,i)=>S(x*.0042+t*(1.0+i*.13)+i*1.9)*(46-i*2)+S(x*.0105-t*1.5+i*3.1)*17+S(x*.024+t*2.2+i)*6;

// ---- SAHNELER ----
const z=[0,m(6.95),m(14.05),m(18.52),m(21.85),m(27.82),m(34.25),m(39.8),m(45.24)+.8,m(50.8),m(54.0),m(57.17)+.35,SURE];
function s1(t){ // dalgıç gözü koridor
 const ileri=t*.62,cx=540+S(t*.7)*34,cy=820+S(t*.93)*28,rol=S(t*.5)*.05+.09;a.fillStyle='#0b1a22';a.fillRect(0,0,W,H);
 a.save();a.translate(cx,cy);a.rotate(rol);
 const X=430,Y=640,N=11;for(let i=N;i>=0;i--){const zf=i+1-(ileri%1)+.02,id=i+Math.floor(ileri),p0=1/Math.max(.28,zf),p1=1/(zf+1),q=(x,y,k)=>[x*k,y*k];const v=.55+.45*R(id);
  poly(a,[q(-X,-Y,p0),q(-X,Y,p0),q(-X,Y,p1),q(-X,-Y,p1)],`rgb(${70*v+30},${104*v+30},${108*v+30})`);poly(a,[q(X,-Y,p0),q(X,Y,p0),q(X,Y,p1),q(X,-Y,p1)],`rgb(${64*v+28},${96*v+30},${102*v+28})`);
  poly(a,[q(-X,-Y,p0),q(X,-Y,p0),q(X,-Y,p1),q(-X,-Y,p1)],id%2?'#43565a':'#4c6064');poly(a,[q(-X,Y,p0),q(X,Y,p0),q(X,Y,p1),q(-X,Y,p1)],id%2?'#5a5c50':'#64665a');
  const pm=1/(zf+.22),pn=1/(zf+.78);if(id%3==1)poly(a,[q(-X,-Y*.62,pm),q(-X,Y*.86,pm),q(-X,Y*.86,pn),q(-X,-Y*.62,pn)],'#0a1318');if(id%3==2)poly(a,[q(X,-Y*.62,pm),q(X,Y*.86,pm),q(X,Y*.86,pn),q(X,-Y*.62,pn)],'#101d23');
  a.lineWidth=22*p0;a.strokeStyle='#8a5a3a';for(const py of[-.84,-.74]){a.beginPath();a.moveTo(...q(X*.97,Y*py,p0));a.lineTo(...q(X*.97,Y*py,p1));a.stroke()}
  a.lineWidth=30*p0;a.strokeStyle='#263840';a.strokeRect(-X*p0,-Y*p0,2*X*p0,2*Y*p0);
  a.fillStyle='#9fb0a8';for(let r=0;r<7;r++)for(const s of[-1,1]){a.beginPath();a.arc(s*X*.985*p0,(-Y+Y*2*(r+.5)/7)*p0,5*p0,0,TAU);a.fill()}
  if(id%2){a.fillStyle='#d8d2b8';poly(a,[q(-70,Y*.985,pm),q(70,Y*.985,pm),q(70,Y*.985,pn),q(-70,Y*.985,pn)],'#cfc9ae')}
  if(R(id*3)>.35){const ox=(R(id*7)-.5)*560*p0,oy=((R(id*11)-.5)*700+S(t+id)*20)*p0;a.save();a.translate(ox,oy);a.rotate(t*.3+id);const u=p0*(20+R(id)*26);a.fillStyle=['#b9ae92','#87533c','#6f8c8c'][id%3];if(id%3==0)a.fillRect(-u,-u*.7,2*u,1.4*u);else if(id%3==1){a.beginPath();a.ellipse(0,0,u,u*.55,0,0,TAU);a.fill()}else{a.fillRect(-u*.35,-u,u*.7,u*2)}a.restore()}}
 a.restore();
 const fx=cx+S(t*1.1)*70,fy=cy+K(t*.8)*60,h=eo(pr(t,5.15,6.15));
 isik('#1a3340',g=>{glow(g,fx,fy,1150,FEN,1);glow(g,fx,fy,620,'255,214,150',.85);if(h)glow(g,600,1120,620,'255,190,110',h*.8)});
 kar(a,t,130,22,.75,3,'255,220,170');
 if(h>0){const j=nz(t*7)*8;el(a,640+j-h*30,2080-h*830+S(t*3)*10,2.05,-.16+S(t*2)*.03,{ac:mix(.35,1.15,h),ten:lg(a,0,-250,0,700,[0,'#a5683f'],[.35,'#6e412b'],[1,'#120b0b']),kenar:lg(a,0,-250,0,600,[0,'#ffd08a'],[.5,'#a4683a'],[1,'#120b0b'])})}
 kabarlar(a,t,130,1500,9,.45,.5,160)}
function s2(t,u,d){const g=a,kc=ez(pr(t,m(11.6),m(13.75))),fl=Math.max(0,1-Math.abs(t-m(12.75))*7)+.6*Math.max(0,1-Math.abs(t-m(13.02))*9);g.save();g.translate(540,960);g.rotate(S(t*1.1)*.035+kc*.05);g.scale(1.14+u*.12,1.14+u*.12);g.translate(-540,-960);
 g.fillStyle=lg(g,0,-200,0,1300,[0,'#04080f'],[.55,'#112a3a'],[1,'#3b6471']);g.fillRect(-200,-200,1500,2400);glow(g,800,820,760,'120,170,180',.34);
 for(let i=0;i<9;i++){const x=((R(i)*1700+t*(30+20*R(i*2)))%1800)-300,y=120+R(i*3)*520;g.fillStyle=`rgba(5,12,20,${.28+.2*R(i)})`;for(let j=0;j<5;j++){g.beginPath();g.ellipse(x+j*90-180,y+S(j*2+i)*26,150,58+20*R(j+i),0,0,TAU);g.fill()}}
 if(fl>0){g.fillStyle=`rgba(190,220,230,${fl*.4})`;g.fillRect(-200,-200,1500,2400)}
 const katman=(i,y,c0,c1)=>{g.beginPath();g.moveTo(-200,2300);for(let x=-200;x<=1300;x+=14)g.lineTo(x,y+dalga(x,t,i)-(i>=2?kc*(1-kc)*4*150*Math.exp(-(((x-440)/330)**2)):0));g.lineTo(1300,2300);g.closePath();g.fillStyle=lg(g,0,y-70,0,y+420,[0,c0],[1,c1]);g.fill();g.strokeStyle='rgba(190,220,222,.22)';g.lineWidth=4;g.stroke()};
 katman(0,1010,'#2c5260','#12303e');katman(1,1070,'#21454f','#0e2632');
 const bx=520,by=1105+dalga(520,t,2)*.8;g.save();g.translate(bx,by+kc*46);g.rotate(S(t*1.7)*.09-kc*2.95);glow(g,80,-220,340,FEN,.5*(1-kc));gemi(g,1.02,1-pr(kc,.35,.6));g.restore();
 katman(2,1150,'#1b3b47','#0a1c27');
 for(let i=0;i<70*kc;i++){const p=(R(i)+t*.9)%1,an=-Math.PI*R(i*3),r=p*430;g.fillStyle=`rgba(205,228,228,${(1-p)*.6*S(Math.PI*cl(kc*1.0))})`;g.beginPath();g.arc(bx+K(an)*r,1130+S(an)*r+p*p*300,3+7*R(i*5),0,TAU);g.fill()}
 katman(3,1290,'#12303c','#050e16');katman(4,1470,'#0b212c','#03080d');g.restore();
 g.strokeStyle='rgba(180,210,215,.2)';g.lineWidth=2.5;g.beginPath();for(let i=0;i<120;i++){const x=(R(i)*1400-t*260*(1+R(i*3)))%1400,y=(R(i*7)*2100+t*2300*(.8+.4*R(i)))%2100-100;const X=(x+1400)%1400-100;g.moveTo(X,y);g.lineTo(X-9,y+70)}g.stroke()}
function s3(t,u,d){const g=a;g.fillStyle='#071018';g.fillRect(0,0,W,H);const r=u*5.2+S(u*9)*.35;g.save();g.translate(540+nz(t*9)*16,860+nz(t*8,2)*16);g.rotate(r);
 g.fillStyle='#2d4a54';g.fillRect(-560,-560,1120,1120);g.strokeStyle='#1c323b';g.lineWidth=6;for(let i=-5;i<=5;i++){g.beginPath();g.moveTo(i*110,-560);g.lineTo(i*110,560);g.moveTo(-560,i*110);g.lineTo(560,i*110);g.stroke()}
 g.fillStyle='#4a3b31';g.fillRect(-560,470,1120,90);g.fillStyle='#1a2d36';g.fillRect(-560,-560,1120,60);
 g.fillStyle='#0d1a21';g.fillRect(170,-120,220,590);g.strokeStyle='#5f7f86';g.lineWidth=14;g.strokeRect(170,-120,220,590);g.fillStyle='#5f7f86';g.beginPath();g.arc(-240,-150,112,0,TAU);g.fill();g.fillStyle='#0a1c26';g.beginPath();g.arc(-240,-150,84,0,TAU);g.fill();
 g.fillStyle='#74828040';g.fillRect(-500,200,300,24);g.fillStyle='#647672';g.fillRect(-500,230,300,240);
 g.restore();
 const la=r*.6+S(t*6)*.5,lx=540+S(la)*250,ly=560+K(la)*170;
 for(let i=0;i<13;i++){const an=t*(1.6+R(i))*(i%2?1:-1)+i,rr=180+R(i*3)*330;g.save();g.translate(540+K(an)*rr,860+S(an)*rr*1.1);g.rotate(an*2.3);g.fillStyle=['#cbbf9f','#8c5a3e','#7e989a','#b9b4a0'][i%4];if(i%4==0){g.beginPath();g.arc(0,0,34,0,Math.PI);g.fill()}else if(i%4==1)g.fillRect(-13,-36,26,72);else if(i%4==2){g.beginPath();g.ellipse(0,0,42,14,0,0,TAU);g.fill();g.fillRect(36,-6,60,12)}else g.fillRect(-26,-20,52,40);g.restore()}
 const f=t*5;figur(g,540+S(u*8)*190,880+K(u*6.5)*170,3.1,-r*1.25+.4,[-1.9+S(f)*.5,-2.5+S(f+1)*.5,1.7+S(f+2)*.5,2.6+S(f)*.4,-.55+S(f+1)*.4,-1.1+S(f+2)*.5,.75+S(f)*.4,.1+S(f+3)*.6],'#0c141a','#d8955a');
 const fl=t<z[2]+3.1?(nz(t*17)>-.35?1:.12):Math.max(0,1-(t-z[2]-3.1)*4);isik('#2a4655',q=>{glow(q,lx,ly,1150,FEN,.95*fl);glow(q,lx,ly,480,'255,220,160',.7*fl)});glow(g,lx,ly,120,'255,214,150',fl);
 kar(g,t*8,60,60,.5,9);const w=eo(pr(u,.35,1));g.fillStyle='rgba(20,56,70,.62)';g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=20)g.lineTo(x,mix(2000,980,w)+S(x*.008+t*5)*46+S(x*.02-t*7)*16);g.lineTo(W,H);g.fill()}
function s4(t,u,d){const g=a,dm=30*ez(pr(u,.02,.86)),ka=1-dm/34;g.fillStyle=lg(g,0,0,0,H,[0,`rgb(${8+30*ka},${22+72*ka},${32+82*ka})`],[1,`rgb(4,${8+22*ka},${14+30*ka})`]);g.fillRect(0,0,W,H);
 g.save();g.globalCompositeOperation='lighter';for(let i=0;i<5;i++){const x=200+i*170+S(t*.6+i)*40;g.fillStyle=lg(g,0,0,0,1200,[0,`rgba(130,180,185,${.13*ka})`],[1,'rgba(130,180,185,0)']);g.beginPath();g.moveTo(x-20,0);g.lineTo(x+50,0);g.lineTo(x+190+i*30,1250);g.lineTo(x-130+i*30,1250);g.fill()}g.restore();
 const dip=1500+(30-dm)*62;g.fillStyle='#0b1a20';g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=30)g.lineTo(x,dip-60+nz(x*.008)*34);g.lineTo(W,H);g.fill();
 kabarlar(g,t,470,880,26,.7,.6,460);g.save();g.translate(425,960+S(t)*8);g.rotate(Math.PI+.16*(1-u)+S(t*.8)*.02);gemi(g,1.12,0);g.restore();
 g.save();g.globalCompositeOperation='multiply';g.fillStyle=lg(g,0,300,0,1500,[0,'#fff'],[.35,`rgb(${150+80*ka},${180+60*ka},${190+60*ka})`],[1,'rgb(60,84,98)']);g.fillRect(0,0,W,H);g.restore();
 kar(g,t,90,-170,.5,4);
 // derinlik cetveli
 g.font='500 30px P';g.textAlign='right';for(let i=0;i<=30;i++){const y=860+(i-dm)*92;if(y<260||y>1330)continue;const al=Math.min(1,(y-260)/160,(1330-y)/160)*.75;g.fillStyle=`rgba(230,222,200,${al})`;g.fillRect(i%5?948:916,y-2,i%5?32:64,4);}
 g.fillStyle='#ffb354';g.fillRect(890,857,90,7);g.font='700 78px P';g.fillText(Math.round(dm)+' m',978,832)}
function hucre(g,t,su,hav){ // hava cebi odası, 0..700 x 0..820, su yüksekliği su
 g.fillStyle=lg(g,0,0,0,820,[0,'#5b5746'],[1,'#33504f']);g.fillRect(0,0,700,820);g.strokeStyle='#2a3d40';g.lineWidth=5;for(let i=1;i<6;i++){g.beginPath();g.moveTo(i*117,0);g.lineTo(i*117,820);g.stroke()}
 g.fillStyle='#29424a';g.fillRect(430,0,180,60);g.fillRect(450,60,16,190);g.fillRect(575,60,16,190);g.fillStyle='#3a565c';g.fillRect(420,240,200,18);
 g.strokeStyle='#8a5a3a';g.lineWidth=16;g.beginPath();g.moveTo(0,48);g.lineTo(420,48);g.stroke()}
function s5(t,u,d){const g=a,kz=ez(pr(t,z[4]+.1,m(24.6))),s=mix(1,3.2,kz),px=mix(520,404,kz),py=mix(980,960,kz);g.fillStyle=lg(g,0,0,0,H,[0,'#0b2531'],[1,'#040a10']);g.fillRect(0,0,W,H);
 g.save();g.translate(540,900);g.scale(s,s);g.translate(-px,-py);
 g.fillStyle='#0d1c22';g.beginPath();g.moveTo(-400,2400);for(let x=-400;x<=1500;x+=30)g.lineTo(x,1196+nz(x*.008)*26);g.lineTo(1500,2400);g.fill();
 g.save();g.translate(540,1080);g.rotate(Math.PI+.04);gemi(g,1.25,0,true);g.restore();
 // kesit odalar (ters gemi, gövde yukarıda)
 const od=[[200,985,120,92],[326,985,110,92],[442,985,150,92],[598,985,120,92],[724,985,110,92],[330,1083,120,84],[456,1083,130,84],[592,1083,110,84]];
 od.forEach(([x,y,w,h],i)=>{g.fillStyle='#0a1d27';g.fillRect(x-4,y-4,w+8,h+8);g.fillStyle=lg(g,0,y,0,y+h,[0,'#1b4654'],[1,'#0e2a36']);g.fillRect(x,y,w,h);g.fillStyle='rgba(120,160,160,.25)';if(i%2)g.fillRect(x+w*.55,y+2,w*.3,h*.24);else g.fillRect(x+w*.2,y+h*.4,18,7)});
 const cx=312,cy=918,cw=122,ch=143;/* cep odası */g.save();g.fillStyle='#0a1318';g.fillRect(cx-6,cy-6,cw+12,ch+12);g.translate(cx,cy);g.scale(cw/700,ch/820);g.beginPath();g.rect(0,0,700,820);g.clip();hucre(g,t);
 const su=470;figur(g,250,455,2.35,.03,[-.25,.35,.3,-.5,-.3,-.1,.25,.1],'#17110f','#c98a55');
 g.fillStyle='rgba(16,66,84,.78)';g.beginPath();g.moveTo(0,820);for(let x=0;x<=700;x+=20)g.lineTo(x,su+S(x*.02+t*2)*6);g.lineTo(700,820);g.fill();g.strokeStyle='rgba(190,225,225,.8)';g.lineWidth=5;g.beginPath();for(let x=0;x<=700;x+=20)g.lineTo(x,su+S(x*.02+t*2)*6);g.stroke();
 g.restore();
 const o=eo(pr(t,m(24.4),m(25.6)));if(o>0){const y0=cy+3,y1=cy+ch*470/820,x=cx+cw+14;g.strokeStyle='#ffb354';g.fillStyle='#ffb354';g.lineWidth=2.4;g.beginPath();g.moveTo(x,y1);g.lineTo(x,mix(y1,y0,o));g.moveTo(x-6,y1);g.lineTo(x+6,y1);g.moveTo(x-6,mix(y1,y0,o));g.lineTo(x+6,mix(y1,y0,o));g.stroke();g.globalAlpha=pr(o,.6,1);g.font='700 17px P';g.textAlign='left';g.fillText('≈ 1,2 m',x+9,(y0+y1)/2+6);g.globalAlpha=1}
 g.restore();
 const gx=540+(373-px)*s,gy=900+(958-py)*s;isik('#6d8c99',q=>{glow(q,gx,gy,mix(300,880,kz),FEN,.9);glow(q,540,300,900,SOG,.3*(1-kz))});kar(g,t,80,14,.45,6)}
function bust(g,t,x,y,s,o){ // yandan/önden oturan adam, omuzdan yukarı
 const n=S(t*2.6)*5;g.save();g.translate(x,y);g.scale(s,s);const v=(c,e)=>{g.fillStyle=c;g.beginPath();g.moveTo(-190-e,330);g.bezierCurveTo(-196-e,120-n,-168-e,40-n-e,-60,10-n-e);g.lineTo(-42-e/2,-50);g.lineTo(46+e/2,-50);g.lineTo(62,10-n-e);g.bezierCurveTo(168+e,40-n-e,196+e,120-n,190+e,330);g.closePath();g.fill();
  g.beginPath();g.moveTo(-74-e,-160);g.bezierCurveTo(-80-e,-262-e,80+e,-262-e,76+e,-160);g.bezierCurveTo(76+e,-90,46+e,-34+e,4,-30+e);g.bezierCurveTo(-42-e,-34+e,-74-e,-90,-74-e,-160);g.fill();for(const q of[-1,1]){g.beginPath();g.ellipse(q*78,-142,13+e/2,25+e/2,0,0,TAU);g.fill()}};
 v(o.k,6);v(o.c,0);
 g.fillStyle='rgba(8,5,6,.55)';g.beginPath();g.moveTo(-76,-168);g.bezierCurveTo(-80,-262,80,-262,78,-168);g.quadraticCurveTo(54,-206,0,-206);g.quadraticCurveTo(-54,-206,-76,-168);g.fill();
 // sade yüz: göz çukuru, burun, ağız
 g.fillStyle='rgba(12,6,6,.5)';for(const q of[-1,1]){g.beginPath();g.ellipse(q*32,-146,21,11,0,0,TAU);g.fill();g.strokeStyle='rgba(10,5,5,.75)';g.lineWidth=6;g.lineCap='round';g.beginPath();g.moveTo(q*50,-168);g.quadraticCurveTo(q*30,-176,q*14,-165);g.stroke()}
 if(o.goz){g.fillStyle='rgba(240,225,200,.85)';for(const q of[-1,1]){g.beginPath();g.ellipse(q*32,-146,11,5.5*o.goz,0,0,TAU);g.fill()}g.fillStyle='#140a08';for(const q of[-1,1]){g.beginPath();g.arc(q*32+3,-146,5.2,0,TAU);g.fill()}}
 g.strokeStyle='rgba(20,8,6,.55)';g.lineWidth=5;g.beginPath();g.moveTo(-3,-140);g.lineTo(-12,-102);g.quadraticCurveTo(0,-94,14,-102);g.stroke();g.lineWidth=6;g.beginPath();g.moveTo(-22,-72);g.quadraticCurveTo(0,-68+n*.8,24,-72);g.stroke();g.restore()}
function s6(t,u,d){const g=a,k=pr(t,m(30.4),z[6]),zm=1.02+u*.1;g.save();g.translate(540,900);g.scale(zm,zm);g.translate(-540,-900);
 g.save();g.translate(-80,120);g.scale(1.78,1.6);hucre(g,t);g.restore();g.fillStyle='#0b1a22';g.fillRect(-100,-100,1300,230);g.fillStyle='#22363c';g.fillRect(-100,118,1300,16);
 const su=1130+S(t*1.3)*6-k*36;bust(g,t,470,900,1.62,{c:lg(g,-190,0,190,0,[0,'#2a1812'],[.45,'#643c29'],[1,'#a0623c']),k:'#e9a765',goz:nz(t*2.1)>-.75?1:.1});
 // sağ kol ve şişe
 const ic=ez(pr(t,m(28.9),m(29.6)))*(1-ez(pr(t,m(30.5),m(31.3)))),ex=mix(800,770,ic),ey=mix(1010,930,ic);cap(g,745,1010,850,1150,112,86,'#6b402b');cap(g,850,1150,ex,ey,80,58,'#87533a');
 g.save();g.translate(ex,ey-40);g.rotate(-.18-ic*.25);g.scale(1.25,1.25);g.fillStyle='rgba(150,190,180,.45)';g.beginPath();g.moveTo(-26,70);g.lineTo(-26,-40);g.quadraticCurveTo(-24,-72,-11,-92);g.lineTo(-11,-122);g.lineTo(11,-122);g.lineTo(11,-92);g.quadraticCurveTo(24,-72,26,-40);g.lineTo(26,70);g.closePath();g.fill();g.strokeStyle='rgba(235,225,200,.7)';g.lineWidth=3;g.stroke();g.fillStyle='#2d120b';g.fillRect(-23,30,46,38);g.fillStyle='#b9b09a';g.fillRect(-13,-134,26,14);g.restore();
 g.fillStyle='#8a553b';for(let i=0;i<4;i++)cap(g,ex-34,ey-40+i*23,ex+30,ey-46+i*23,24,20,i%2?'#7d4c34':'#8a563c');
 // su
 g.beginPath();g.moveTo(-100,2100);for(let x=-100;x<=1200;x+=16)g.lineTo(x,su+S(x*.011+t*1.8)*8+S(x*.03-t*2.4)*3);g.lineTo(1200,2100);g.closePath();g.fillStyle=lg(g,0,su,0,su+520,[0,'rgba(40,104,116,.8)'],[1,'rgba(4,14,22,.98)']);g.fill();g.strokeStyle='rgba(205,232,226,.75)';g.lineWidth=5;g.stroke();
 for(let i=0;i<16;i++){g.fillStyle=`rgba(230,200,150,${.08+.1*R(i)})`;g.beginPath();g.ellipse(200+R(i)*700+S(t+i)*20,su+30+R(i*3)*190,60+R(i)*80,3,0,0,TAU);g.fill()}
 g.restore();
 isik('#1c2f3a',q=>{glow(q,860,560,1050,FEN,mix(.95,.42,k));glow(q,760,900,560,'255,200,130',mix(.55,.2,k))});
 // nefes buğusu, giderek ağırlaşan hava
 for(let i=0;i<4;i++){const p=((t*.42+i*.25)%1);glow(g,500+p*190+i*12,810-p*150,60+p*230,'170,170,140',.2*S(p*Math.PI))}
 g.fillStyle=`rgba(96,84,40,${.3*k})`;g.fillRect(0,0,W,1130)}
function s7(t,u,d){const g=a;g.fillStyle='#020509';g.fillRect(0,0,W,H);const s=t-z[6],k1=1-pr(t,z[6],m(37.3)),su=980,ld=t-m(39.03),i=eo(cl(ld/.9)),dly=1330-i*60;
 g.globalAlpha=.3+.6*k1;bust(g,t*.8,540,850,1.0,{c:'#0c1014',k:lg(g,-190,0,190,0,[0,'#1c2d35'],[1,'#7a5a3c']),goz:0});g.globalAlpha=1;
 g.beginPath();g.moveTo(-30,H+20);const f=x=>su+S(x*.012+t*1.1)*5+(ld>0?S(Math.abs(x-650)*.05-ld*9)*12*Math.exp(-Math.abs(x-650)*.005)*Math.min(1,ld*2):0);for(let x=-30;x<=W+30;x+=12)g.lineTo(x,f(x));g.lineTo(W+30,H+20);g.closePath();g.fillStyle=lg(g,0,su,0,H,[0,'#07151d'],[1,'#010305']);g.fill();g.strokeStyle=`rgba(160,190,195,${.16+.3*k1+.4*i})`;g.lineWidth=4;g.stroke();
 if(ld>-.02){glow(g,650,dly,120+560*i,FEN,.95*i);glow(g,650,dly,60+70*i,'255,236,200',i);g.save();g.globalCompositeOperation='lighter';g.strokeStyle=`rgba(255,190,100,${.5*i})`;for(let j=0;j<7;j++){g.lineWidth=3;g.beginPath();g.moveTo(650-(200-j*24),su+16+j*30);g.lineTo(650+(200-j*24)*(.7+.3*S(t*4+j)),su+16+j*30);g.stroke()}g.restore();glow(g,560,760,380,FEN,.22*i)}
 kar(g,t,30,6,.2,5)}
function s8(t,u,d){const g=a,T1=m(39.8),kac=m(41.95),T2=m(43.3),tut=m(44.45);g.fillStyle=lg(g,0,0,0,H,[0,'#0d2a35'],[1,'#030a10']);g.fillRect(0,0,W,H);
 const ik=t>=T2-.1,p1=pr(t,T1,kac+.9),lx=ik?mix(960,760,eo(pr(t,T2-.1,tut))):mix(1000,90,ez(p1)),ly=ik?mix(300,470,eo(pr(t,T2-.1,tut))):460-S(p1*3.1)*90,la=ik?eo(pr(t,T2-.1,T2+.5)):cl(1-pr(t,kac+.1,kac+1)*1)*.95;
 g.save();g.globalCompositeOperation='lighter';g.translate(lx,ly);g.rotate(ik?2.2:(p1<.5?1.9:2.5));g.fillStyle=lg(g,0,0,1100,0,[0,`rgba(255,180,90,${.45*la})`],[1,'rgba(255,180,90,0)']);g.beginPath();g.moveTo(0,-20);g.lineTo(1150,-330);g.lineTo(1150,330);g.lineTo(0,20);g.fill();g.restore();
 // dalgıç silueti
 g.save();g.globalAlpha=ik?0:la;g.translate(lx+(ik?120:150),ly-(ik?110:70));g.rotate(ik?-.5:1.35);g.scale(ik?1.5:.8,ik?1.5:.8);g.fillStyle='#0a161c';g.beginPath();g.roundRect(-52,-20,46,150,20);g.fill();figur(g,0,20,1.35,0,[-.6,-.9,.5,.2,-.15+S(t*4)*.2,.1,.2-S(t*4)*.2,.3],'#12262e','#7fa3a2');g.fillStyle='#2c4a50';g.fillRect(-20,-112,40,22);g.restore();
 glow(g,lx,ly,520,FEN,la);glow(g,lx,ly,130,'255,240,210',la);
 kar(g,t,110,10,.6,8,'255,214,160');
 const uz=eo(pr(t,T1+.35,kac)),ge=ez(pr(t,kac+.15,kac+.9)),u2=eo(pr(t,T2+.05,tut)),yk=uz*(1-ge*.45)+u2*.45*ge,sm=t>tut?Math.exp(-(t-tut)*5)*S((t-tut)*40)*12:0;
 const hx=mix(250,430,yk)+sm,hy=mix(1620,960,yk);
 const ten=lg(g,0,-240,0,800,[0,'#a7693f'],[.4,'#66402b'],[1,'#0d0a0b']),ken=lg(g,0,-240,0,650,[0,'#ffd394'],[.5,'#a3683b'],[1,'#0d0a0b']),rot=mix(.05,.42,yk);
 if(ik){const q=eo(pr(t,T2+.25,tut)),gx=mix(1180,508,q)+sm,gy=mix(120,770,q);
  // eldivenli kol yukarı sağdan
  const ko=lg(g,gx,gy,1150,-100,[0,'#35525a'],[1,'#0e1b22']);cap(g,gx+34,gy-60,gx+560,gy-860,160,220,'#c9985e');cap(g,gx+38,gy-58,gx+566,gy-858,152,214,ko);{const X=gx+34,Y=gy-60,dx=.549,dy=-.836,P=(l,w)=>[X+dx*l-dy*w,Y+dy*l+dx*w];poly(g,[P(110,-86),P(150,-88),P(150,88),P(110,86)],'#ff9a3c');poly(g,[P(178,-87),P(190,-88),P(190,88),P(178,87)],'#ffb66e')}cap(g,gx,gy+20,gx+40,gy-70,150,148,'#3f6068');
  el(g,hx,hy,1.5,rot,{ac:mix(1.1,.45,pr(q,.8,1)),ten,kenar:ken,buk:pr(q,.8,1)*.5});
  if(q>.8){const w=pr(q,.8,1);for(let i=0;i<4;i++){const bx=gx+78-i*10,by=gy-6+i*48;cap(g,bx,by,mix(bx,gx-78+i*4,w),by+34*w,56,46,'#e0a868');cap(g,bx+2,by+2,mix(bx,gx-74+i*4,w),by+34*w+2,48,39,i%2?'#40636b':'#4a7078')}
   cap(g,gx-40,gy-40,gx-104,gy+48,58,46,'#476b73')}
  if(t>tut)glow(g,480,820,700,'255,200,130',.35*Math.exp(-(t-tut)*1.2)+.14)
 }else el(g,hx,hy,1.5,rot+S(t*3)*.03,{ac:1.05+.15*S(t*5)-ge*.5,ten,kenar:ken});
 const kr=ik?0:pr(t,kac+.1,kac+1);g.fillStyle=`rgba(1,4,8,${kr*.72})`;g.fillRect(0,0,W,H);kabarlar(g,t,lx+60,ly,10,.6,.5*la,80)}
function s9(t,u,d){const g=a,s=t-z[8],yuk=ez(pr(u,0,.62));g.fillStyle=lg(g,0,0,0,H,[0,`rgb(${20+60*yuk},${54+70*yuk},${66+66*yuk})`],[.45,'#0e2c38'],[1,'#02060a']);g.fillRect(0,0,W,H);
 g.save();g.globalCompositeOperation='lighter';for(let i=0;i<6;i++){const x=150+i*150+S(t*.5+i)*50;g.fillStyle=lg(g,0,0,0,1100,[0,`rgba(150,200,200,${.17*yuk})`],[1,'rgba(150,200,200,0)']);g.beginPath();g.moveTo(x,0);g.lineTo(x+70,0);g.lineTo(x+200-i*20,1150);g.lineTo(x-120-i*20,1150);g.fill()}g.restore();
 const y=mix(1120,300,yuk),x=540+S(s*1.3)*20;kabarlar(g,t,x,y+40,18,.6,.55,90);
 g.strokeStyle='rgba(210,200,170,.35)';g.lineWidth=4;g.beginPath();g.moveTo(560,-10);g.quadraticCurveTo(570+S(t)*16,y/2,x+20,y-60);g.stroke();
 figur(g,x+36,y-10,1.15,.12,[-.7,-1.1,2.75,3.0,-.15+S(t*5)*.2,.05,.2-S(t*5)*.2,.2],'#0a1a22','#58808a');figur(g,x-34,y+24,1.15,-.1,[-.35,-.1,.8,1.5,-.1,-.05,.12,.1],'#17100e','#ffc27a');glow(g,x,y,430,FEN,.75);glow(g,x,y-6,80,'255,240,210',.9);
 // on bir ışık
 const T=m(48.4);for(let i=0;i<11;i++){const lx=170+(i%4)*235+(i>7?118:0)+R(i)*50,ly=960+Math.floor(i/4)*125+R(i*3)*40,on=eo(pr(s,.15+i*.05,.9+i*.05)),off=1-ez(pr(t,T+.15+i*.17,T+.75+i*.17)),al=on*off;glow(g,lx,ly+S(t+i)*5,120,'255,190,110',.75*al);glow(g,lx,ly+S(t+i)*5,20,'255,240,210',al)}
 kar(g,t,90,16,.4,2)}
function deniz(g,t,y,c0,c1,s0=0){for(let i=0;i<6;i++){const yy=y+i*i*13;g.beginPath();g.moveTo(-60,H+50);for(let x=-60;x<=1140;x+=16)g.lineTo(x,yy+S(x*(.012-i*.001)+t*(.9+i*.1)+i*2)*(3+i*2.2));g.lineTo(1140,H+50);g.closePath();g.fillStyle=lg(g,0,y,0,y+620,[0,c0],[1,c1]);g.globalAlpha=.55;g.fill();g.globalAlpha=1;g.strokeStyle='rgba(255,214,160,.2)';g.lineWidth=2.5;g.stroke()}}
function s10(t,u,d){const g=a,zm=1.06+u*.1;g.save();g.translate(540,900);g.scale(zm,zm);g.translate(-540,-900);
 g.fillStyle=lg(g,0,-100,0,900,[0,'#14303c'],[.6,'#49727a'],[1,'#d9a56a']);g.fillRect(-100,-200,1300,1300);glow(g,700,860,560,'255,190,110',.55);g.fillStyle='#ffe2b0';g.beginPath();g.arc(700,858,52,0,TAU);g.fill();
 for(let i=0;i<6;i++){g.fillStyle='rgba(20,46,58,.24)';g.beginPath();g.ellipse(100+i*190+t*6,360+R(i)*330,240,16+R(i*2)*14,0,0,TAU);g.fill()}
 deniz(g,t,880,'#4f7a80','#0d2a35');for(let i=0;i<14;i++){g.fillStyle=`rgba(255,214,150,${.5-i*.03})`;g.fillRect(700-(14+i*5+S(t*3+i)*12),900+i*19,28+i*10+S(t*3+i)*20,4)}
 g.fillStyle=lg(g,0,1230,0,1700,[0,'#3a3a35'],[1,'#0c1114']);g.beginPath();g.moveTo(-100,2100);for(let x=-100;x<=1200;x+=20)g.lineTo(x,1262+S(x*.006+1)*22+S(t*.9)*3);g.lineTo(1200,2100);g.fill();g.strokeStyle=`rgba(235,235,215,${.4+.2*S(t*1.3)})`;g.lineWidth=7;g.beginPath();for(let x=-100;x<=1200;x+=20)g.lineTo(x,1256+S(x*.006+1)*22+S(t*1.3+x*.004)*9);g.stroke();
 g.save();g.globalAlpha=.4;g.translate(430,1330);g.transform(1,0,-.5,.38,0,0);figur(g,0,160,2.4,Math.PI,[-.12,-.05,.12,.05,-.06,-.02,.06,.02],'#000');g.restore();
 figur(g,430,985+S(t*1.4)*2,2.4,0,[-.14,-.04,.14,.04,-.07,-.02,.07,.02],'#0b1318','#e0a060');g.restore()}
function s11(t,u,d){const g=a,zm=1.12+u*.06,ey=ez(pr(t,m(54.9),m(55.55))),at=t-m(56.35),oy=at>0?-190*at+560*at*at:0,fr=at>0?at*1.1:0;g.save();g.translate(540,900);g.scale(zm,zm);g.translate(-540,-900);
 g.fillStyle=lg(g,0,-100,0,820,[0,'#0f2934'],[.6,'#3d6871'],[1,'#c99a66']);g.fillRect(-100,-200,1300,1200);glow(g,350,790,560,'255,190,110',.5);deniz(g,t,820,'#457078','#071820');
 poly(g,[[430,1130],[1300,1130],[1300,1210],[430,1210]],'#2b2f2d');g.fillStyle='#4b4a42';g.fillRect(430,1122,900,16);for(let i=0;i<5;i++){g.fillStyle='#1a2122';g.fillRect(480+i*170,1205,40,600)}
 g.save();g.translate(640-(at>0?at*330:0),865+oy);g.rotate(-fr*.6);g.scale(2.35,2.35);
 figur(g,0,0,1,0,[-.3,.2,mix(.2,2.0,ey),mix(-.1,3.75,ey),-.08-fr*.3,-.02,.1+fr*.5,.02],'#0a1216','#e2a262');
 g.fillStyle='#e2a262';g.beginPath();g.roundRect(-25,-46,50,100,20);g.fill();g.fillStyle='#38565c';g.beginPath();g.roundRect(-22,-43,46,95,18);g.fill();g.fillStyle='#ff9a3c';g.fillRect(-22,-12,46,8);g.fillRect(-22,24,46,8);g.strokeStyle='#0a1216';g.lineWidth=6;g.beginPath();g.moveTo(6,-46);g.quadraticCurveTo(34,-70,17,-88);g.stroke();
 g.strokeStyle='#ff9a3c';g.lineWidth=6;g.beginPath();g.moveTo(-18,mix(-108,-90,ey));g.lineTo(19,mix(-108,-90,ey));g.stroke();
 poly(g,[[-20,158],[-2,158],[-6,176],[-40,176]],'#ff9a3c');poly(g,[[6,158],[22,158],[44,176],[8,176]],'#ff9a3c');g.restore();
 g.restore()}
function s12(t,u,d){const g=a,s=t-z[11],k=eo(pr(s,0,1.9));g.fillStyle=lg(g,0,0,0,H,[0,'#3f7a83'],[.4,'#123742'],[1,'#02070c']);g.fillRect(0,0,W,H);
 g.save();g.globalCompositeOperation='lighter';for(let i=0;i<6;i++){const x=120+i*170;g.fillStyle=lg(g,0,0,0,1300,[0,'rgba(170,215,210,.2)'],[1,'rgba(170,215,210,0)']);g.beginPath();g.moveTo(x,0);g.lineTo(x+70,0);g.lineTo(x+170,1300);g.lineTo(x-160,1300);g.fill()}g.restore();
 const y=mix(120,860,k),e=1.35+k*.9;for(let i=0;i<60;i++){const p=cl(s*.9-R(i)*.35);if(p<=0||p>=1)continue;kabar(g,540+(R(i*3)-.5)*420*(1+p),mix(y,-60,p*(.4+R(i*5)*.7)),7+R(i*7)*24,.75*(1-p))}
 g.save();g.translate(540,y);g.scale(e,e);figur(g,0,0,1.35,.06*S(t*2),[-1.0,-.35,1.0,2.6-k*2.2,-.25+S(t*5)*.18,.1,.3-S(t*5)*.18,-.05],'#0a1a21','#7fb0b2');g.fillStyle='#ff9a3c';g.beginPath();g.roundRect(-24,-134,48,30,10);g.fill();g.fillStyle='#143038';g.beginPath();g.roundRect(-19,-129,38,20,7);g.fill();g.restore();
 const f=pr(s,.75,1.2),b=ei(pr(s,1.35,2.25));glow(g,540+62*e*.4,y-60*e*0-30,300+1500*b,FEN,f);glow(g,565,y-30,60+900*b,'255,240,210',f);kar(g,t,90,-20,.5,7)}
const SAHNE=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12];
// gren
const GR=[...Array(6)].map((_,k)=>{const c=mk(540,960),g=c.getContext('2d'),d=g.createImageData(540,960);let s=k*7919+13;for(let i=0;i<d.data.length;i+=4){s=(s*1103515245+12345)&0x7fffffff;const v=(s>>16)&255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0);return c});
const VG=(()=>{const c=mk(),g=c.getContext('2d'),q=g.createRadialGradient(540,900,500,540,940,1250);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,2,6,.82)');g.fillStyle=q;g.fillRect(0,0,W,H);g.fillStyle=lg(g,0,1230,0,1920,[0,'rgba(0,3,8,0)'],[.4,'rgba(0,3,8,.42)'],[1,'rgba(0,3,8,.7)']);g.fillRect(0,1230,W,700);return c})();
function altyazi(t){const o=OBEK.find(o=>t>=o.a-.04&&t<o.b);if(!o)return;const g=C;g.save();g.font='700 70px P';g.textBaseline='alphabetic';g.textAlign='left';const b=g.measureText(' ').width,w=o.k.map(k=>g.measureText(k.w).width);const sat=[[]];let L0=0;o.k.forEach((k,i)=>{if(L0+w[i]>900){sat.push([]);L0=0}sat.at(-1).push(i);L0+=w[i]+b});
 const p=eo(pr(t,o.a-.04,o.a+.16));g.globalAlpha=p;g.translate(0,(1-p)*16);const ak=o.k.reduce((s,k,i)=>t>=k.t-.03?i:s,0);sat.forEach((r,j)=>{const tw=r.reduce((s,i)=>s+w[i],0)+b*(r.length-1);let x=540-tw/2,y=1440+j*88;r.forEach(i=>{g.shadowColor='rgba(0,0,0,.85)';g.shadowBlur=22;g.shadowOffsetY=4;g.fillStyle=i==ak?'#ffb85c':'#f4ecd9';g.fillText(o.k[i].w,x,y);x+=w[i]+b})});g.restore()}
function render(t){let i=0;while(i<11&&t>=z[i+1])i++;const d=z[i+1]-z[i],u=(t-z[i])/d;a.setTransform(1,0,0,1,0,0);a.globalAlpha=1;a.globalCompositeOperation='source-over';a.shadowBlur=0;SAHNE[i](t,u,d);
 C.globalCompositeOperation='source-over';C.globalAlpha=1;C.drawImage(A,0,0);
 // yumuşak parlama
 C.save();C.globalCompositeOperation='screen';C.globalAlpha=.22;C.filter='blur(26px)';C.drawImage(A,0,0);C.restore();
 C.drawImage(VG,0,0);
 C.save();C.globalCompositeOperation='overlay';C.globalAlpha=.2;const f=Math.floor(t*12);C.drawImage(GR[f%6],0,0,W,H);C.restore();
 // geçiş: kısa karartma (bazı kesmeler)
 const kar_=(at,g0,g1)=>{const x=t<at?1-pr(at-t,0,g0):1-pr(t-at,0,g1);if(x>0){C.fillStyle=`rgba(0,2,5,${x})`;C.fillRect(0,0,W,H)}};
 kar_(z[1],.12,.3);kar_(z[3],.2,.25);kar_(z[6],.5,.5);kar_(z[8],.5,.5);kar_(z[9],.45,.5);
 if(t<4){C.globalAlpha=pr(t,.2,.6)*(1-pr(t,3.4,4))*.8;C.font='500 34px P';C.textAlign='left';C.fillStyle='#e9dfc8';C.fillText('Gerçek olay · çizim canlandırma',72,250);C.globalAlpha=1}
 if(!window.KAPAK)altyazi(t);
 const son=pr(t,SURE-.32,SURE-.05);if(son>0){C.fillStyle=`rgba(0,0,0,${son})`;C.fillRect(0,0,W,H)}}
window.hazir=Promise.all([document.fonts.load('700 70px P'),document.fonts.load('500 28px P')]);
