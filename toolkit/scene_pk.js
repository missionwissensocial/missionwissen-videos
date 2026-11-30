// ===================== INIT (einmalig) =====================
const cv=document.getElementById('cv'), X=cv.getContext('2d');
function mk(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c;}
const off=mk(1080,1920), O=off.getContext('2d');
function rnd(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
const L=(a,b,k)=>a+(b-a)*k; const sm=u=>{u=cl(u,0,1);return u*u*(3-2*u);}; const eio=u=>{u=cl(u,0,1);return u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;};
function rg(g,x,y,r,c0,c1){const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c0);q.addColorStop(1,c1);g.fillStyle=q;g.beginPath();g.arc(x,y,r,0,7);g.fill();}
const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
function blurInto(src,px){ const c=mk(src.width,src.height), g=c.getContext('2d'); g.filter=`blur(${px}px)`; g.drawImage(src,0,0); return c; }
function kf(arr,tt,logIdx){ const ks=arr.map(k=>({t:TS(k[0],k[1]),v:k.slice(2)})); if(tt<=ks[0].t) return ks[0].v;
 for(let i=0;i<ks.length-1;i++){ const a=ks[i],b=ks[i+1]; if(tt>=a.t&&tt<b.t){ const e=eio((tt-a.t)/Math.max(1e-6,b.t-a.t)); return a.v.map((x,j)=>j===logIdx?Math.exp(Math.log(x)+(Math.log(b.v[j])-Math.log(x))*e):x+(b.v[j]-x)*e); } }
 return ks[ks.length-1].v; }
function comp(fn,t,a,sc,ax,ay,blur,dx){
 if(a<=0.002) return; sc=sc??1; blur=blur||0; dx=dx||0;
 if(a>=0.999&&blur<0.05&&Math.abs(sc-1)<1e-4&&Math.abs(dx)<0.5){ X.save(); fn(X,t); X.restore(); return; }
 O.setTransform(1,0,0,1,0,0); O.globalAlpha=1; O.filter='none'; O.clearRect(0,0,1080,1920); O.save(); fn(O,t); O.restore();
 X.save(); X.globalAlpha=a; if(blur>0.05) X.filter=`blur(${blur.toFixed(2)}px)`;
 X.translate(ax+dx,ay); X.scale(sc,sc); X.translate(-ax,-ay); X.drawImage(off,0,0); X.restore(); }
const GRAINS=[0,1,2,3].map(k=>{ const c=mk(256,256), g=c.getContext('2d'); const im=g.createImageData(256,256); const r=rnd(100+k);
 for(let i=0;i<im.data.length;i+=4){ const v=r()*255; im.data[i]=im.data[i+1]=im.data[i+2]=v; im.data[i+3]=255; } g.putImageData(im,0,0); return X.createPattern(c,'repeat'); });
const VIG=(()=>{ const c=mk(1080,1920), g=c.getContext('2d'); const q=g.createRadialGradient(540,900,380,540,960,1250); q.addColorStop(0,'rgba(0,0,0,0)'); q.addColorStop(1,'rgba(0,0,0,.6)'); g.fillStyle=q; g.fillRect(0,0,1080,1920); return c; })();
const PUR='#7B3FE4', PURL='#B79BFF', TQ='#19C6B4', CYAN='#7FE3FF';

// ---------- Landschaft (vorgerendert) ----------
function ridge(g,W,y0,amp,seed,fill,H,f1){ const r=rnd(seed); const ph=[r()*6,r()*6,r()*6]; f1=f1||260; g.fillStyle=fill; g.beginPath(); g.moveTo(0,H);
 for(let x=0;x<=W;x+=10){ const y=y0-amp*(.55*Math.sin(x/f1+ph[0])+.3*Math.sin(x/(f1*.37)+ph[1])+.15*Math.sin(x/(f1*.16)+ph[2]))-r()*amp*.05; g.lineTo(x,y);} g.lineTo(W,H); g.closePath(); g.fill(); }
function trees(g,W,y0,n,seed,col,hmin,hmax){ const r=rnd(seed); g.fillStyle=col; for(let i=0;i<n;i++){ const x=r()*W, h=hmin+r()*(hmax-hmin), y=y0+r()*30; g.beginPath(); g.ellipse(x,y-h*.6,h*.45,h*.55,0,0,7); g.fill(); g.fillRect(x-2,y-h*.3,4,h*.4);} }
const JUNGLE=(()=>{ const W=2600,H=1920; const far=mk(W,H), mid=mk(W,H), near=mk(W,H);
 let g=far.getContext('2d'); ridge(g,W,820,190,3,'rgba(64,92,96,.95)',H,300); ridge(g,W,880,120,4,'rgba(52,84,78,.95)',H,220);
 g=mid.getContext('2d'); ridge(g,W,980,110,5,'#2C5A3E',H,200); trees(g,W,930,500,6,'#245034',30,70);
 g=near.getContext('2d'); ridge(g,W,1120,60,9,'#16301F',H,160); trees(g,W,1090,420,10,'#10271A',60,150);
 return {far:blurInto(far,4),mid:blurInto(mid,1.2),near}; })();
const MIST=(()=>{ const c=mk(2600,700), g=c.getContext('2d'); const r=rnd(31); for(let i=0;i<70;i++){ rg(g,r()*2600,200+r()*300,120+r()*220,'rgba(255,236,220,.22)','rgba(255,236,220,0)'); } return c; })();
const CLOUDS=(()=>{ const c=mk(2400,2400), g=c.getContext('2d'); const r=rnd(41); for(let i=0;i<120;i++){ const x=r()*2400,y=r()*2400; for(let k=0;k<6;k++) rg(g,x+(r()-.5)*160,y+(r()-.5)*70,50+r()*90,'rgba(255,255,255,.16)','rgba(255,255,255,0)'); } return blurInto(c,6); })();
function skyGrad(c,cols,y0,y1){ const q=c.createLinearGradient(0,y0||0,0,y1||1920); cols.forEach((col,i)=>q.addColorStop(i/(cols.length-1),col)); c.fillStyle=q; c.fillRect(-200,-200,1480,2320); }

// ---------- Schiff (Hauptdarsteller) ----------
const CCOL=['#B8573A','#3E6E8E','#C9A44A','#5E7F4E','#8A4F7D','#D0D3DA','#2F4F6F','#A33E3E'];
const CONT=(()=>{ const r=rnd(77); const a=[]; for(let row=0;row<4;row++) for(let i=0;i<18;i++) a.push([i,row,CCOL[(r()*CCOL.length)|0],r()<.12&&row===3]); return a; })();
function ship(c,x,y,s,o){ o=o||{}; c.save(); c.translate(x,y); c.scale(s,s);
 // Rumpf (Wasserlinie bei y=0), Länge 760
 c.fillStyle='#8E2D2D'; c.beginPath(); c.moveTo(-370,0); c.lineTo(360,0); c.lineTo(345,36); c.lineTo(-330,36); c.closePath(); c.fill();
 const hg=c.createLinearGradient(0,-80,0,0); hg.addColorStop(0,'#2A2F45'); hg.addColorStop(1,'#151827'); c.fillStyle=hg;
 c.beginPath(); c.moveTo(-380,-80); c.lineTo(330,-80); c.quadraticCurveTo(395,-78,400,-62); c.lineTo(372,0); c.lineTo(-370,0); c.lineTo(-392,-58); c.closePath(); c.fill();
 c.fillStyle=PUR; c.fillRect(-360,-50,700,9); if(o.rim){ c.strokeStyle=o.rim; c.lineWidth=3; c.beginPath(); c.moveTo(-380,-80); c.lineTo(330,-80); c.stroke(); }
 c.fillStyle='rgba(255,255,255,.85)'; c.font='700 22px JBM'; c.fillText('MISSION', -330, -16);
 // Container
 for(const [i,row,col,gap] of CONT){ if(gap) continue; const cx=-300+i*34, cy=-80-(row+1)*24; c.fillStyle=col; c.fillRect(cx,cy,32,22); c.fillStyle='rgba(0,0,0,.18)'; c.fillRect(cx,cy+18,32,4); c.fillStyle='rgba(255,255,255,.12)'; c.fillRect(cx,cy,32,3); }
 // Brücke (Heck links)
 c.fillStyle='#E9EBF0'; c.fillRect(-372,-210,58,130); c.fillStyle='#C9CDD6'; c.fillRect(-372,-210,58,10);
 c.fillStyle='#1A2033'; for(let k=0;k<4;k++) c.fillRect(-366,-196+k*28,46,9);
 c.fillStyle='#2A2F45'; c.fillRect(-352,-240,14,32);
 // Lichter
 if(o.lights){ c.fillStyle=`rgba(255,220,140,${o.lights})`; for(let k=0;k<4;k++){ c.fillRect(-366,-196+k*28,46,5); } rg(c,395,-70,16*o.lights,'rgba(255,90,90,.9)','rgba(255,90,90,0)'); rg(c,-340,-245,14*o.lights,'rgba(255,255,255,.9)','rgba(255,255,255,0)'); }
 c.restore(); }
function shipTop(c,x,y,s,ang,lit){ c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s); c.fillStyle=lit?`rgba(255,215,140,${lit})`:'#1A1E2E';
 c.beginPath(); c.moveTo(-40,-6); c.lineTo(32,-6); c.lineTo(42,0); c.lineTo(32,6); c.lineTo(-40,6); c.closePath(); c.fill(); if(!lit){ c.fillStyle='#B8573A'; c.fillRect(-28,-4,50,8);} c.restore(); }

// ---------- Wasser ----------
function waterBody(c,x0,x1,yTop,yBot,t,col0,col1,shine){ const g=c.createLinearGradient(0,yTop,0,yBot); g.addColorStop(0,col0); g.addColorStop(1,col1); c.fillStyle=g; c.fillRect(x0,yTop,x1-x0,yBot-yTop);
 if(shine){ c.strokeStyle=shine; c.lineWidth=2; for(let k=0;k<10;k++){ const yy=yTop+4+k*k*3; if(yy>yBot) break; c.beginPath(); for(let x=x0;x<=x1;x+=24){ const y=yy+2*Math.sin(x/40+t*2+k); if(x===x0) c.moveTo(x,y); else c.lineTo(x,y);} c.globalAlpha*=0.8; c.stroke(); } c.globalAlpha=1; } }

// ---------- Karte Panama (K2-Koordinaten) ----------
const PZ=new Path2D(GEO.pz), LK=new Path2D(GEO.lk), AM=new Path2D(GEO.am);
const LANDTEX=(()=>{ const c=mk(512,512), g=c.getContext('2d'); g.fillStyle='#24502F'; g.fillRect(0,0,512,512); const r=rnd(55);
 for(let i=0;i<1600;i++){ g.fillStyle=`rgba(${r()<.5?14:70},${r()<.5?40:100},${r()<.5?20:52},${.15+r()*.3})`; g.beginPath(); g.ellipse(r()*512,r()*512,2+r()*9,2+r()*7,r()*3,0,7); g.fill(); }
 return X.createPattern(blurInto(c,1.2),'repeat'); })();
function canalPath(c,frac){ const P=GEO.canal; const n=P.length-1; const m=frac*n; c.beginPath(); c.moveTo(P[0][0],P[0][1]); for(let i=1;i<=Math.floor(m);i++) c.lineTo(P[i][0],P[i][1]); const i=Math.floor(m); if(i<n){ const u=m-i; c.lineTo(L(P[i][0],P[i+1][0],u),L(P[i][1],P[i+1][1],u)); } }
function canalPt(u){ const P=GEO.canal; const n=P.length-1; const m=cl(u,0,1)*n; const i=Math.min(n-1,Math.floor(m)); const k=m-i; return [L(P[i][0],P[i+1][0],k),L(P[i][1],P[i+1][1],k), Math.atan2(P[i+1][1]-P[i][1],P[i+1][0]-P[i][0])]; }
// mode: 0 Tag, 1 Abend, 2 Nacht; lakeK: Seegröße 1 normal, <1 Dürre
function panamaMap(c,t,cam,mode,o){ o=o||{}; const [cx,cy,z]=cam;
 const sea0=['#0E3A5C','#123E5E','#081826'][mode], sea1=['#0A2A44','#0B2337','#040C14'][mode];
 skyGrad(c,[sea0,sea1]);
 c.save(); c.translate(540,960); c.scale(z,z); c.translate(-cx,-cy);
 // Meeres-Glitzern
 c.fillStyle=LANDTEX; c.save(); c.shadowColor='rgba(0,0,0,.5)'; c.shadowBlur=30/z; c.fill(PZ); c.restore();
 c.fill(PZ);
 if(mode===2){ c.fillStyle='rgba(2,6,14,.72)'; c.fill(PZ); } else if(mode===1){ c.fillStyle='rgba(60,30,60,.25)'; c.fill(PZ); }
 if(o.dry){ c.fillStyle=`rgba(190,150,80,${.35*o.dry})`; c.fill(PZ); }
 c.strokeStyle='rgba(255,255,255,.25)'; c.lineWidth=1.5/z; c.stroke(PZ);
 // See
 const lk=o.lake??1; c.fillStyle=mode===2?'#0B2A3A':'#2F8FB0'; c.fill(LK);
 if(lk<1){ c.save(); c.clip(LK); c.strokeStyle=mode===2?'#0C1A12':'#9C8455'; c.lineWidth=(1-lk)*26; c.stroke(LK); c.strokeStyle='rgba(120,95,50,.6)'; c.lineWidth=(1-lk)*14; c.stroke(LK); c.restore(); }
 // Kanal
 if(o.canal){ c.save(); c.lineCap='round'; c.lineJoin='round'; c.shadowColor=o.glowCol||CYAN; c.shadowBlur=18; c.strokeStyle=o.glowCol||CYAN; c.lineWidth=5/Math.sqrt(z)*1.6; canalPath(c,o.canal); c.stroke(); c.restore(); }
 if(o.ships){ for(const s of o.ships){ const p=canalPt(s); shipTop(c,p[0],p[1],0.55/Math.sqrt(z)*1.4,p[2],mode===2?1:0); if(mode===2) rg(c,p[0],p[1],10,'rgba(255,215,140,.7)','rgba(255,215,140,0)'); } }
 if(o.extra) o.extra(c,z);
 c.restore();
 // Wolken
 if(mode!==2&&!o.noClouds){ c.globalAlpha=o.cloudA??0.7; c.drawImage(CLOUDS,-700+t*6-(cx-540)*0.3,-300-(cy-400)*0.3); c.globalAlpha=1; }
}
function amMap(c,t,cam,o){ o=o||{}; const [cx,cy,z]=cam; skyGrad(c,['#0B2E4A','#061A2C']);
 c.save(); c.translate(540,960); c.scale(z,z); c.translate(-cx,-cy);
 c.fillStyle=LANDTEX; c.fill(AM); c.fillStyle='rgba(20,14,30,.25)'; c.fill(AM); c.strokeStyle='rgba(255,255,255,.3)'; c.lineWidth=1.2/z; c.stroke(AM);
 const dot=(p,col,r)=>{ rg(c,p[0],p[1],r*2.2/z,col,'rgba(0,0,0,0)'); c.fillStyle='#fff'; c.beginPath(); c.arc(p[0],p[1],r/z,0,7); c.fill(); };
 const route=(pts,frac,col,dash,w)=>{ const n=pts.length-1, m=frac*n; c.save(); c.strokeStyle=col; c.lineWidth=w/z; c.lineCap='round'; c.lineJoin='round'; if(dash) c.setLineDash([14/z,10/z]); c.shadowColor=col; c.shadowBlur=12; c.beginPath(); c.moveTo(pts[0][0],pts[0][1]);
  for(let i=1;i<=Math.floor(m);i++) c.lineTo(pts[i][0],pts[i][1]); const i=Math.floor(m); if(i<n){ const u=m-i; c.lineTo(L(pts[i][0],pts[i+1][0],u),L(pts[i][1],pts[i+1][1],u)); } c.stroke(); c.restore();
  if(frac>0&&frac<1){ const ii=Math.min(n-1,i), u=m-ii; const x=L(pts[ii][0],pts[ii+1][0],u), y=L(pts[ii][1],pts[ii+1][1],u); dot([x,y],col,7); } };
 if(o.horn) route(GEO.horn,o.horn,'#FF8A65',true,5);
 if(o.via) route(GEO.canalroute,o.via,CYAN,false,6);
 dot(GEO.am_ny,'rgba(255,255,255,.8)',6); dot(GEO.am_sf,'rgba(255,255,255,.8)',6);
 if(o.pa){ rg(c,GEO.am_pa[0],GEO.am_pa[1],60/z*o.pa,'rgba(127,227,255,.6)','rgba(127,227,255,0)'); }
 c.fillStyle='#fff'; c.font=`800 ${26/z}px JBM`; c.fillText('NEW YORK',GEO.am_ny[0]+14/z,GEO.am_ny[1]+8/z); c.textAlign='right'; c.fillText('SAN FRANCISCO',GEO.am_sf[0]-14/z,GEO.am_sf[1]+8/z); c.textAlign='left';
 c.restore();
 c.globalAlpha=0.45; c.drawImage(CLOUDS,-600+t*5,-400); c.globalAlpha=1; }

// ===================== SHOTS =====================
// A: Hook – Schiff in der Schleusenkammer, Golden Hour, Wasser steigt
function shotA(c,t){ const z=1.04+0.04*Math.min(t,6)/6;
 c.save(); c.translate(540,960); c.scale(z,z); c.translate(-540,-960);
 skyGrad(c,['#2A1640','#7A3A55','#E0794A','#F6B25E','#F2C27A'],0,1100);
 rg(c,760,880,520,'rgba(255,214,150,.75)','rgba(255,170,90,0)'); rg(c,760,880,110,'rgba(255,250,225,1)','rgba(255,232,170,0)');
 c.drawImage(JUNGLE.far,-600-t*4,-80); c.globalAlpha=.6; c.drawImage(MIST,-500-t*10,600); c.globalAlpha=1; c.drawImage(JUNGLE.mid,-500-t*7,40);
 // Kammer
 const lvl=L(1360,1180,eio(t/7)); const bob=4*Math.sin(t*1.3);
 c.fillStyle='#5C5F68'; c.fillRect(-100,1100,1280,900);
 waterBody(c,-100,1180,lvl,1500,t,'#4E7E8C','#1F3A44','rgba(255,220,170,.35)');
 ship(c,600,lvl+12+bob,1.32,{rim:'rgba(255,200,120,.9)',lights:.6});
 // Turbulenz (aufsteigendes Wasser)
 const r=rnd(3); for(let i=0;i<60;i++){ const x=r()*1080, ph=(t*1.6+r())%1; c.fillStyle=`rgba(255,255,255,${.35*(1-ph)})`; c.beginPath(); c.ellipse(x,lvl+4+ph*30,10+r()*26,3,0,0,7); c.fill(); }
 // Kammerwände (Vordergrund) + Tor rechts
 const wg=c.createLinearGradient(0,1260,0,1920); wg.addColorStop(0,'#9A9CA3'); wg.addColorStop(1,'#3E4048'); c.fillStyle=wg; c.fillRect(-100,1440,1280,600);
 c.fillStyle='rgba(0,0,0,.25)'; for(let k=0;k<12;k++) c.fillRect(-100+k*110,1440,4,600);
 c.fillStyle='#2D3038'; c.fillRect(960,820,120,700); c.fillStyle='#1E2027'; for(let k=0;k<8;k++) c.fillRect(960,840+k*80,120,8);
 c.fillStyle='rgba(255,200,130,.25)'; c.fillRect(960,820,6,700);
 c.restore(); }
// J: Urwald/Berge – Franzosen graben, Regen, Schlamm
function shotJ(c,t){ const u=pr(t,TS('s5',-0.3),TS('s8',0)-TS('s5',-0.3)); const px=u*260;
 const dusk=pr(t,TS('s7',0),1.5);
 skyGrad(c,[mixc('#9FB7C2','#3A3446',dusk),mixc('#D8E2D8','#6E5A62',dusk),mixc('#B9C9B5','#4A4A4A',dusk)],0,1200);
 c.drawImage(JUNGLE.far,-700-px*.3,-40); c.globalAlpha=.75; c.drawImage(MIST,-600-px*.5-t*6,560); c.globalAlpha=1; c.drawImage(JUNGLE.mid,-600-px*.6,0);
 c.drawImage(JUNGLE.near,-500-px,40);
 // Graben quer durch den Berg (ab s6)
 const dig=eio(pr(t,TS('s6@Meereshöhe',-0.3),2.0));
 if(dig>0){ c.save(); c.translate(-px*.9,0); const gx=820; const dep=1060+220*dig; c.fillStyle='#8A6038'; c.beginPath(); c.moveTo(gx-380*dig,1050); c.lineTo(gx-110*dig,dep); c.lineTo(gx+110*dig,dep); c.lineTo(gx+380*dig,1050); c.closePath(); c.fill();
  c.fillStyle='rgba(40,24,12,.55)'; c.beginPath(); c.moveTo(gx-380*dig,1050); c.lineTo(gx-110*dig,dep); c.lineTo(gx-40*dig,dep); c.lineTo(gx-250*dig,1050); c.closePath(); c.fill(); c.fillStyle='#3A2616'; c.fillRect(gx-110*dig,dep-14,220*dig,14);
  const slide=eio(pr(t,TS('s7@pleite',-0.4),1.2)); if(slide>0){ c.fillStyle='#5A3B22'; c.beginPath(); c.moveTo(gx-380,1050); c.quadraticCurveTo(gx-200,1100+60*slide,gx-110+150*slide,1280); c.lineTo(gx-110,1280); c.closePath(); c.fill(); }
  // Arbeiter-Silhouetten
  for(let k=0;k<6;k++){ const wx=gx-200+k*80, wy=1250; c.fillStyle='rgba(20,14,10,.9)'; c.fillRect(wx,wy-34,8,34); c.beginPath(); c.arc(wx+4,wy-40,6,0,7); c.fill(); c.strokeStyle='rgba(20,14,10,.9)'; c.lineWidth=3; c.beginPath(); c.moveTo(wx+4,wy-28); c.lineTo(wx+18,wy-46+6*Math.sin(t*6+k)); c.stroke(); }
  c.restore(); }
//NEAR
 // Regen
 const rain=pr(t,TS('s7',-0.5),0.8); if(rain>0){ c.strokeStyle=`rgba(210,220,235,${.35*rain})`; c.lineWidth=2; const r=rnd(8); c.beginPath(); for(let i=0;i<260;i++){ const x=(r()*1300+t*120)%1300-110, y=(r()*2000+t*1600*(.7+r()*.6))%2000-40; c.moveTo(x,y); c.lineTo(x-10,y+40);} c.stroke(); c.fillStyle=`rgba(40,40,55,${.25*rain})`; c.fillRect(0,0,1080,1920); }
}
function hx(c){const n=parseInt(c.slice(1),16);return [n>>16,n>>8&255,n&255];}
function mixc(c1,c2,k){const a=hx(c1),b=hx(c2);return `rgb(${Math.round(L(a[0],b[0],k))},${Math.round(L(a[1],b[1],k))},${Math.round(L(a[2],b[2],k))})`;}

// ---------- X: Querschnitt „Wassertreppe“ (Welt 0..3000) ----------
const SEA=1100, LAKE=700, STEP=(SEA-LAKE)/3;
// Kammern: [x0,x1,unten,oben]
const CH_=[[470,600,SEA,SEA-STEP],[600,730,SEA-STEP,SEA-2*STEP],[730,860,SEA-2*STEP,LAKE],[2140,2270,LAKE,LAKE+STEP],[2380,2510,LAKE+STEP,LAKE+2*STEP],[2510,2640,LAKE+2*STEP,SEA]];
const TERR=(()=>{ const r=rnd(12); const pts=[]; for(let x=-400;x<=3400;x+=20){ let y=SEA+250; if(x>380&&x<2720){ const m=Math.sin((x-380)/2340*Math.PI); y=SEA+250-m*700-60*Math.sin(x/90)-30*Math.sin(x/37)-r()*12; } pts.push([x,y]); } return pts; })();
function terrY(x){ for(let i=0;i<TERR.length-1;i++) if(x>=TERR[i][0]&&x<TERR[i+1][0]){ const u=(x-TERR[i][0])/20; return L(TERR[i][1],TERR[i+1][1],u);} return 1160; }
// Wasserstand je Kammer (0=unten,1=oben) über Keyframes
const LV=[ [["s8",0,0],["s12@strömt",-0.2,0],["s12@oben",0.3,1],["s13",0.1,1],["s13",0.5,0]],
           [["s8",0,0],["s13",0,0],["s13",0.45,1],["s13@See",0,1],["s13@See",0.6,0]],
           [["s8",0,0],["s13",0.35,0],["s13",0.8,1],["s13@anderen",0,1]],
           [["s8",0,1],["s13@anderen",0,1],["s13@anderen",0.4,0],["s13@hinunter",0.2,1]],
           [["s8",0,1],["s13@drei",-0.1,1],["s13@drei",0.4,0],["s14",0,1]],
           [["s8",0,1],["s13@Stufen",0,1],["s13@hinunter",0.5,0],["s14@leeren",-0.3,0],["s14@leeren",-0.29,1],["s14@ab",-0.4,1],["s15@weg",0.2,0]] ];
function lvl(k,t){ return kf(LV[k],t)[0]; }
// Schiffsposition (x, Kammer-Index oder See/Meer)
const SHIPX=[["s8",0,150],["s11",-0.2,330],["s11@Schleuse",0.3,535],["s13",0,535],["s13",0.15,665],["s13",0.55,665],["s13",0.6,795],["s13",0.95,795],["s13@See",0.2,1500],["s13@anderen",0,2205],["s13@anderen",0.45,2205],["s13@drei",0,2445],["s13@drei",0.45,2445],["s13@Stufen",0,2575],["s13@hinunter",0.6,2575],["s14",0,2900],["end",0,3300]];
function shipXY(t){ const x=kf(SHIPX,t)[0]; let y=SEA; for(let k=0;k<CH_.length;k++){ const c_=CH_[k]; if(x>=c_[0]&&x<c_[1]){ y=L(c_[2],c_[3],lvl(k,t)); return [x,y]; } } if(x>=860&&x<2140) y=LAKE; return [x,y]; }
const XCAM=[["s8",-0.3,1500,860,0.32],["s8",0.6,1500,860,0.32],["s9",0,1500,780,0.34],["s10",0,700,820,0.55],["s10@Haus",0.2,640,860,0.62],["s11",0,520,1030,1.0],["s11@Becken",0.3,535,1010,2.2],["s12@oben",0.4,535,990,2.2],["s13",0,560,980,1.2],["s13",0.4,700,900,0.75],["s13@See",0,1500,820,0.34],["s13@hinunter",0,2450,850,0.62],["s14",0,2575,950,1.1],["s14@leeren",0,2600,960,1.6],["s15",0,2720,1040,1.1],["s16",0,2600,960,1.2],["s17",0,1600,780,0.4],["s18",0,1500,800,0.34],["s19",0,1500,800,0.34]];
function shotX(c,t){ const [cx,cy,z]=kf(XCAM,t,2);
 skyGrad(c,['#13324D','#3E6A86','#E5A36A','#F3C98A'],0,1300);
 rg(c,880,1080,420,'rgba(255,220,160,.55)','rgba(255,180,100,0)');
 c.save(); c.translate(540,960); c.scale(z,z); c.translate(-cx,-cy);
 // Meer beidseitig
 waterBody(c,-3000,520,SEA,6000,t,'#2C6F8F','#0E2E44','rgba(255,230,190,.25)'); waterBody(c,2600,6000,SEA,6000,t,'#2C6F8F','#0E2E44','rgba(255,230,190,.25)');
 // Gelände
 c.fillStyle='#3D6B4A'; c.beginPath(); c.moveTo(TERR[0][0],6000); for(const p of TERR) c.lineTo(p[0],p[1]); c.lineTo(3400,6000); c.closePath(); c.fill(); c.fillStyle='rgba(255,210,160,.12)'; c.fill();
 // Schnittfläche: Boden unter Kanal/See/Meer
 const sg=c.createLinearGradient(0,LAKE,0,2400); sg.addColorStop(0,'#7A5B3B'); sg.addColorStop(1,'#2E2116'); c.fillStyle=sg; c.beginPath(); c.moveTo(-3000,SEA+260); c.lineTo(470,SEA+260); c.lineTo(470,SEA+40); c.lineTo(600,SEA+40); c.lineTo(600,SEA-STEP+40); c.lineTo(730,SEA-STEP+40); c.lineTo(730,SEA-2*STEP+40); c.lineTo(860,SEA-2*STEP+40); c.lineTo(860,LAKE+90); c.lineTo(2140,LAKE+90); c.lineTo(2140,LAKE+STEP+40); c.lineTo(2270,LAKE+STEP+40); c.lineTo(2270,LAKE+STEP+40); c.lineTo(2380,LAKE+STEP+40); c.lineTo(2380,LAKE+2*STEP+40); c.lineTo(2510,LAKE+2*STEP+40); c.lineTo(2510,SEA+40); c.lineTo(2640,SEA+40); c.lineTo(2640,SEA+260); c.lineTo(6000,SEA+260); c.lineTo(6000,6000); c.lineTo(-3000,6000); c.closePath(); c.fill();
 c.fillStyle='#6E5236'; c.fillRect(2270,LAKE+30,110,STEP+10);
 // Kanal-Rinne (ausgehoben) + See
  waterBody(c,860,2140,LAKE,LAKE+90,t,'#3FA7C9','#1D6E8E','rgba(255,255,255,.3)');
 const lakeGlow=pr(t,TS('s17@See',-0.3),0.5)*(1-pr(t,TS('s19'),0.5)); if(lakeGlow>0){ c.save(); c.globalAlpha=lakeGlow; c.shadowColor=CYAN; c.shadowBlur=40; c.strokeStyle=CYAN; c.lineWidth=8; c.strokeRect(860,LAKE-4,1280,94); c.restore(); }
 // Kammern
 CH_.forEach((ch,k)=>{ const [x0,x1,yb,yt]=ch; const lo=Math.max(yb,yt), hi=Math.min(yb,yt); const wl=L(yb,yt,lvl(k,t));
  c.fillStyle='#9A9DA5'; c.fillRect(x0-6,hi-30,x1-x0+12,lo-hi+70); const bw=c.createLinearGradient(0,hi,0,lo+40); bw.addColorStop(0,'#B9BCC3'); bw.addColorStop(1,'#7A7D86'); c.fillStyle=bw; c.fillRect(x0,hi-26,x1-x0,lo-hi+56); c.fillStyle='rgba(0,0,0,.12)'; for(let q=hi-10;q<lo+30;q+=14) c.fillRect(x0,q,x1-x0,1.2);
  waterBody(c,x0,x1,wl,lo+30,t,'#47A6C4','#1E5E78','rgba(255,255,255,.35)');
  c.fillStyle='#1C1F26'; const gw=8; c.fillRect(x0-gw/2,hi-34,gw,lo-hi+66); c.fillRect(x1-gw/2,hi-34,gw,lo-hi+66); });
 // Haus-Vergleich (s10)
 const hv=pr(t,TS('s10@Haus',-0.3),0.5)*(1-pr(t,TS('s11'),0.4)); if(hv>0){ c.save(); c.globalAlpha=hv; const hx_=380, hb=SEA, hh=SEA-LAKE; const grow=eio(pr(t,TS('s10@Haus',-0.3),0.9));
  c.fillStyle='#E9E3D6'; c.fillRect(hx_-60,hb-hh*grow,90,hh*grow); c.fillStyle='#8A4F3A'; c.beginPath(); c.moveTo(hx_-70,hb-hh*grow); c.lineTo(hx_-15,hb-hh*grow-30); c.lineTo(hx_+40,hb-hh*grow); c.fill();
  c.fillStyle='#3E5A78'; for(let f=0;f<8;f++){ const fy=hb-(f+1)*hh/8+12; if(fy<hb-hh*grow) continue; c.fillRect(hx_-48,fy,22,22); c.fillRect(hx_-6,fy,22,22); }
  c.strokeStyle=PURL; c.lineWidth=4; c.setLineDash([10,8]); c.beginPath(); c.moveTo(hx_+60,LAKE); c.lineTo(480,LAKE); c.stroke(); c.setLineDash([]); c.restore(); }
 // Schiff
 const [sx,sy]=shipXY(t); ship(c,sx,sy+2*Math.sin(t*1.4),0.15,{lights:.4});
 // Abfluss ins Meer (s14–s15)
 const fl=Math.max(pr(t,TS('s14@ab',-0.4),0.3)*(1-pr(t,TS('s15@weg',0.6),0.4)), 0);
 if(fl>0){ const r=rnd(19); for(let i=0;i<140;i++){ const ph=(t*0.9+r())%1; const x=2640+ph*520, y=SEA-20+ph*ph*60+(r()-.5)*40; c.fillStyle=`rgba(${180+r()*60|0},235,255,${fl*(1-ph)*.9})`; c.beginPath(); c.ellipse(x,y,6+r()*12,3+r()*4,0.2,0,7); c.fill(); }
  c.save(); c.globalAlpha=fl; c.strokeStyle=CYAN; c.lineWidth=10; c.lineCap='round'; c.beginPath(); c.moveTo(2660,SEA-40); c.quadraticCurveTo(2780,SEA-30,2860,SEA+10); c.stroke(); c.beginPath(); c.moveTo(2830,SEA-14); c.lineTo(2866,SEA+12); c.lineTo(2830,SEA+30); c.stroke(); c.restore(); }
 // Schwerkraft-Pfeil (s16)
 const gv=pr(t,TS('s16@Gewicht',-0.4),0.4)*(1-pr(t,TS('s17@See'),0.4)); if(gv>0){ c.save(); c.globalAlpha=gv; c.strokeStyle='#FFD27A'; c.lineWidth=10; c.lineCap='round'; c.beginPath(); c.moveTo(2400,LAKE+20); c.quadraticCurveTo(2520,850,2700,SEA-10); c.stroke(); c.beginPath(); c.moveTo(2660,SEA-40); c.lineTo(2702,SEA-8); c.lineTo(2650,SEA+6); c.stroke(); c.restore(); }
 c.restore();
 // 80 Schwimmbecken (s19)
 const pl=pr(t,TS('s19',-0.2),0.4); if(pl>0){ c.save(); c.globalAlpha=pl; c.fillStyle='rgba(4,16,28,.72)'; c.fillRect(0,0,1080,1920);
  const fillU=pr(t,TS('s19@genau',-0.4),1.8); for(let i=0;i<80;i++){ const col=i%8, row=(i/8)|0; const x=95+col*114, y=560+row*62; const on=i<fillU*80;
   c.fillStyle='#E8EEF2'; c.fillRect(x,y,100,50); c.fillStyle=on?'#29A9D6':'#29424F'; c.fillRect(x+5,y+5,90,40); if(on){ c.strokeStyle='rgba(255,255,255,.55)'; c.lineWidth=1.5; for(let l=1;l<5;l++){ c.beginPath(); c.moveTo(x+5,y+5+l*8); c.lineTo(x+95,y+5+l*8); c.stroke(); } } }
  c.restore(); }
}
// M: Karte (s2 Panama-Zoom, s3–s4 Amerika)
const MCAM=[["s2",-0.4,560,380,1.6],["s2",1.2,560,380,1.25],["s3",-0.2,560,390,1.1]];
const ACAM=[["s3",-0.2,440,420,1.0],["s3",0.6,420,560,0.85],["s4",0.4,440,560,0.85],["s5",0,440,420,1.3]];
function shotM(c,t){ const cam=kf(MCAM,t,2); panamaMap(c,t,cam,1,{canal:eio(pr(t,TS('s2@verbindet',-0.2),1.6))});
 // Ozean-Labels
 c.fillStyle='rgba(255,255,255,.85)'; c.font='800 34px JBM'; const la=pr(t,TS('s2@Atlantik',-0.2),0.3); c.globalAlpha=la; c.fillText('ATLANTIK',120,620); c.globalAlpha=pr(t,TS('s2@Pazifik',-0.2),0.3); c.fillText('PAZIFIK',640,1250); c.globalAlpha=1; }
function shotAm(c,t){ const cam=kf(ACAM,t,2); amMap(c,t,cam,{horn:pr(t,TS('s3@um',-0.2),2.4), via:pr(t,TS('s4',0),1.4), pa:pr(t,TS('s4',0),0.5)}); }
// N: Nacht-Zeitraffer, viele Schiffe
const NCAM=[["s20",-0.4,560,400,1.25],["s21",0,560,420,1.15]];
function shotN(c,t){ const cam=kf(NCAM,t,2); const ships=[]; for(let i=0;i<16;i++) ships.push(((t*0.08+i/16)%1)); panamaMap(c,t,cam,2,{canal:1,glowCol:'rgba(255,210,140,.8)',ships}); }
// D: Dürre (Karte Tag, See schrumpft) + Stau draußen
const DCAM=[["s21",-0.2,560,380,1.3],["s22",0,520,330,1.9],["s23",0,620,520,1.6],["s23@draußen",0,680,580,2.4],["s24",0,560,400,1.3]];
const QUEUE=(()=>{ const r=rnd(91), a=[]; for(let i=0;i<110;i++) a.push([GEO.panama[0]+40+r()*260, GEO.panama[1]+60+r()*240, r()*6]); return a; })();
function shotD(c,t){ const cam=kf(DCAM,t,2); const dry=eio(pr(t,TS('s22@wenig',-0.6),1.6)); const q=pr(t,TS('s23@draußen',-0.2),1.2);
 panamaMap(c,t,cam,0,{canal:1,lake:1-0.75*dry,dry,cloudA:0.4*(1-dry),glowCol:'rgba(127,227,255,.6)',extra:(g,z)=>{ const n=Math.floor(q*QUEUE.length); for(let i=0;i<n;i++){ const s=QUEUE[i]; shipTop(g,s[0],s[1],0.32,s[2]); } }});
 // Sonne
 if(dry>0){ c.save(); c.globalCompositeOperation='screen'; rg(c,900,300,520*dry,'rgba(255,220,150,.55)','rgba(255,160,60,0)'); c.restore(); }
}
// $: Sonnenuntergang auf dem Meer, Warteschlange, ein Schiff fährt vor
function shotQ(c,t){ const u=pr(t,TS('s25',-0.4),TS('s26')-TS('s25',-0.4));
 skyGrad(c,['#1E1236','#6E2E58','#E0694A','#F5A55A','#3B2A3E','#101826'],0,1920);
 rg(c,540,1080,600,'rgba(255,200,130,.6)','rgba(255,150,80,0)'); rg(c,540,1100,110,'rgba(255,245,210,1)','rgba(255,220,150,0)');
 c.fillStyle='#16202E'; c.fillRect(0,1120,1080,800); c.strokeStyle='rgba(255,190,120,.35)'; c.lineWidth=2; for(let k=0;k<26;k++){ const y=1126+k*k*1.2; c.beginPath(); c.moveTo(540-200+k*6+8*Math.sin(t+k),y); c.lineTo(540+200-k*6,y); c.stroke(); }
 const r=rnd(17); for(let i=0;i<22;i++){ const d=0.25+r()*0.55, x=(r()*1400-160), y=1120+(1-d)*40+d*30; c.save(); c.globalAlpha=0.9; c.filter='none'; ship(c,x,y,0.12*d,{lights:.5}); c.restore(); }
 const hx_=L(-200,540,eio(u*1.2)); ship(c,hx_,1250,0.42,{rim:'rgba(183,155,255,1)',lights:.9}); rg(c,hx_,1210,160,'rgba(123,63,228,.35)','rgba(123,63,228,0)'); }
// W: Trinkwasser + neuer Stausee
const WCAM=[["s26",-0.3,600,420,1.3],["s26@Menschen",0,640,480,1.5],["s27",0,380,420,1.05],["end",0,400,420,1.0]];
const RIO=[ (-80.18+80.6)*GEO.K2, (9.75-9.02)*GEO.K2 ];
function shotW(c,t){ const cam=kf(WCAM,t,2); const pw=pr(t,TS('s26@trinkt',-0.3),1.0); const nr=eio(pr(t,TS('s27@neuer',-0.3),1.4)); const pipe=eio(pr(t,TS('s27@nachfüllen',-0.4),1.2));
 panamaMap(c,t,cam,1,{canal:1,cloudA:0.35,extra:(g,z)=>{
  // Wasser zu den Städten
  if(pw>0){ g.save(); g.globalAlpha=pw; g.strokeStyle=CYAN; g.lineWidth=5/z; g.setLineDash([10/z,8/z]); g.lineDashOffset=-t*30/z; g.beginPath(); g.moveTo(GEO.locks.pedro[0]-40,GEO.locks.pedro[1]-60); g.quadraticCurveTo(GEO.panama[0]-20,GEO.panama[1]-60,GEO.panama[0],GEO.panama[1]); g.stroke();
   g.beginPath(); g.moveTo(GEO.locks.gatun[0]+30,GEO.locks.gatun[1]-10); g.lineTo(GEO.colon[0],GEO.colon[1]); g.stroke(); g.setLineDash([]); g.restore();
   rg(g,GEO.panama[0],GEO.panama[1],40*pw,'rgba(255,230,160,.8)','rgba(255,230,160,0)'); rg(g,GEO.colon[0],GEO.colon[1],26*pw,'rgba(255,230,160,.8)','rgba(255,230,160,0)'); }
  // neuer Stausee Río Indio (schematisch)
  if(nr>0){ g.save(); g.globalAlpha=nr; g.fillStyle='#3BB8DA'; g.shadowColor=CYAN; g.shadowBlur=20; g.beginPath(); g.ellipse(RIO[0],RIO[1],70*nr,40*nr,-0.5,0,7); g.fill(); g.restore();
   if(pipe>0){ g.save(); g.strokeStyle=PURL; g.lineWidth=7/z; g.lineCap='round'; const ex=L(RIO[0],GEO.locks.gatun[0]+60,pipe), ey=L(RIO[1],GEO.locks.gatun[1]+60,pipe); g.beginPath(); g.moveTo(RIO[0]+50,RIO[1]-10); g.lineTo(ex,ey); g.stroke(); g.restore(); } } }});
 if(pw>0){ // Menschen-Icons: mehr als die Hälfte
  c.save(); c.globalAlpha=pw*(1-pr(t,TS('s27'),0.4)); for(let i=0;i<20;i++){ const x=170+(i%10)*76, y=1070+((i/10)|0)*96; const on=i<11; c.fillStyle=on?CYAN:'rgba(255,255,255,.35)'; c.beginPath(); c.arc(x,y,14,0,7); c.fill(); c.fillRect(x-14,y+18,28,40); } c.restore(); }
}

/*FRAME*/
 // ===================== FRAME =====================
 {
  X.setTransform(1,0,0,1,0,0); X.globalAlpha=1; X.filter='none'; X.globalCompositeOperation='source-over';
  X.fillStyle='#000'; X.fillRect(0,0,1080,1920);
  const hdx=2.0*Math.sin(t*.9)+1.0*Math.sin(t*2.3), hdy=1.6*Math.sin(t*1.1+1);
  X.setTransform(1.012,0,0,1.012,-6.5+hdx,-11.5+hdy);
  const tr=(a0,o0,a1,o1)=>{ const t0=TS(a0,o0), t1=TS(a1,o1); return [t0,t1,eio(pr(t,t0,t1-t0))]; };
  const [aM0,aM1,kAM]=tr('s2',-0.35,'s2',0.35);
  if(t<aM1) comp(shotA,t,1-kAM,1+0.8*kAM,540,1000,10*kAM,0);
  const [mA0,mA1,kMA]=tr('s3',-0.3,'s3',0.3);
  if(t>aM0&&t<mA1) comp(shotM,t,kAM*(1-kMA),L(1.4,1,kAM)*L(1,0.6,kMA),540,960,(1-kAM)*8,0);
  const [aJ0,aJ1,kAJ]=tr('s5',-0.35,'s5',0.35);
  if(t>mA0&&t<aJ1) comp(shotAm,t,kMA*(1-kAJ),L(1.5,1,kMA),540,960,kAJ*10,0);
  const [jX0,jX1,kJX]=tr('s8',-0.35,'s8',0.4);
  if(t>aJ0&&t<jX1) comp(shotJ,t,kAJ*(1-kJX),L(1.15,1,kAJ),540,960,kJX*8,-300*kJX);
  const [xN0,xN1,kXN]=tr('s20',-0.35,'s20',0.3);
  if(t>jX0&&t<xN1) comp(shotX,t,kJX*(1-kXN),L(1.1,1,kJX),540,960,kXN*8,300*(1-kJX));
  const [nD0,nD1,kND]=tr('s21',-0.3,'s21',0.4);
  if(t>xN0&&t<nD1) comp(shotN,t,kXN*(1-kND),L(1.3,1,kXN),540,960,0,0);
  const [dQ0,dQ1,kDQ]=tr('s25',-0.4,'s25',0.3);
  if(t>nD0&&t<dQ1) comp(shotD,t,kND*(1-kDQ),1,540,960,kDQ*10,0);
  const [qW0,qW1,kQW]=tr('s26',-0.35,'s26',0.35);
  if(t>dQ0&&t<qW1) comp(shotQ,t,kDQ*(1-kQW),L(1.2,1,kDQ),540,1100,kQW*10,0);
  if(t>qW0) comp(shotW,t,kQW,L(1.3,1,kQW),540,960,0,0);
  // Post
  X.setTransform(1,0,0,1,0,0); X.filter='none';
  X.globalCompositeOperation='screen'; X.globalAlpha=0.08+0.03*Math.sin(t*0.8); rg(X,1000,120,700,'rgba(255,170,90,1)','rgba(255,120,60,0)');
  X.globalCompositeOperation='source-over'; X.globalAlpha=1; X.drawImage(VIG,0,0);
  const fi=Math.round(t*30); X.globalCompositeOperation='overlay'; X.globalAlpha=0.07; X.fillStyle=GRAINS[fi%4];
  X.save(); X.translate((fi*37)%256,(fi*91)%256); X.fillRect(-256,-256,1080+512,1920+512); X.restore();
  X.globalCompositeOperation='source-over'; X.globalAlpha=1;
  cv.style.opacity=1-pr(t,END,0.4);
  { const hf=1-pr(t,S['s2@verbindet']-0.2,0.3); const H_=document.getElementById('head'); H_.style.opacity=(+H_.style.opacity||0)*hf; const HB=document.getElementById('headbg'); HB.style.opacity=(+HB.style.opacity||0)*hf; }
 }
