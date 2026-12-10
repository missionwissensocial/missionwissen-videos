 // ---- Aufzug-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi||0.3)*(1-pr(tt,b,fo||0.3));
  const sm=u=>u*u*(3-2*u);
  const $=id=>document.getElementById(id);
  // ---- Kabinen-Position ----
  const VMAX=240, ACC=150;
  const tR=TS('a3@Ruck'), tK=TS('a4@Knall'), tA=TS('a10@reißen'), tF=TS('a11@fällt',-0.15), tBK=TS('a17@krallen',-0.1), tST=TS('a18@stoppt',0.1), tB=TS('a14@blockieren',0.1);
  const dRun=tau=>{ if(tau<=0) return 0; const r1=VMAX/ACC; return tau<r1?0.5*ACC*tau*tau:0.5*ACC*r1*r1+VMAX*(tau-r1); };
  const vRun=tau=>tau<=0?0:Math.min(VMAX,ACC*tau);
  function fall(tt){ if(tt<=tF) return 0; if(tt<=tBK) return dRun(tt-tF); const vb=vRun(tBK-tF), Tb=tST-tBK, u=Math.min(tt,tST)-tBK; return dRun(tBK-tF)+vb*u-0.5*(vb/Tb)*u*u; }
  function vel(tt){ if(tt<=tF) return 0; if(tt<=tBK) return vRun(tt-tF); if(tt>=tST) return 0; const vb=vRun(tBK-tF); return vb*(1-(tt-tBK)/(tST-tBK)); }
  function yb(tt){ let y=400+70*(1-ease(pr(tt,0,tR))); if(tt>tR) y+=14*Math.exp(-(tt-tR)*6)*Math.sin((tt-tR)*30); y+=8*ease(pr(tt,tK,0.2)); y+=fall(tt); if(tt>tST) y+=4*Math.exp(-(tt-tST)*7)*Math.sin((tt-tST)*25); return y; }
  const Y=yb(t), V=vel(t);
  // ---- Kamera ----
  if(!window._KC) window._KC=PAN.cam.map(k=>({t:TS(k[0],k[1]),x:k[2],y:k[3],z:k[4],f:k[5]}));
  const K=window._KC; let cx,cy,cz;
  const ev=(k,tt)=>k.f?yb(tt)+k.y:k.y;
  if(t<=K[0].t){cx=K[0].x;cy=ev(K[0],t);cz=K[0].z;} else if(t>=K[K.length-1].t){const k=K[K.length-1];cx=k.x;cy=ev(k,t);cz=k.z;}
  else for(let i=0;i<K.length-1;i++){const a=K[i],b=K[i+1]; if(t>=a.t&&t<b.t){const e=sm((t-a.t)/Math.max(1e-6,b.t-a.t)); cx=a.x+(b.x-a.x)*e; cy=ev(a,t)+(ev(b,t)-ev(a,t))*e; cz=Math.exp(Math.log(a.z)+(Math.log(b.z)-Math.log(a.z))*e); break;}}
  let shx=0,shy=0; for(const t0 of [tR,tK,tA,TS('a14@blockieren',0.05),tBK]){ if(t>t0&&t<t0+0.5){const a=Math.exp(-(t-t0)*9)*14; shx+=a*Math.sin(t*93); shy+=a*Math.cos(t*71);} }
  $('camg').setAttribute('transform',`translate(${(500+shx).toFixed(2)} ${(400+shy).toFixed(2)}) scale(${cz.toFixed(4)}) translate(${(-cx).toFixed(2)} ${(-cy).toFixed(2)})`);
  $('flash').setAttribute('opacity',(Math.max(t>tK?0.8*Math.exp(-(t-tK)*7):0, t>tA?0.6*Math.exp(-(t-tA)*7):0)).toFixed(3));
  // ---- Kabine ----
  $('cab').setAttribute('transform',`translate(0 ${Y.toFixed(2)})`);
  const flick=(t>tK&&t<TS('a7'))?(Math.sin(t*37)+Math.sin(t*23)>0.6?0.55:0.08):0;
  $('cabdark').setAttribute('opacity',Math.max(flick,(t>tF&&t<tST)?0.25:0).toFixed(2));
  $('excl').setAttribute('opacity',win(t,tR,TS('a7'),0.15,0.3).toFixed(2));
  // Etagen-Anzeige
  const fl=Math.max(0,Math.round(20-(Y-400)/240)); const F=$('flr'); if(F) F.textContent=fl;
  const FA=$('farr'); if(FA){ if(t<tR){FA.textContent='▲';FA.style.color='#B79BFF';} else if(t>tF&&t<tST){FA.textContent='▼';FA.style.color='#E5484D';} else {FA.textContent='■';FA.style.color=t>tST?'#19C6B4':'#8A8F99';} }
  document.querySelectorAll('.fnum').forEach(e=>e.setAttribute('fill',+e.dataset.n===fl?'#B79BFF':'#8A8F99'));
  // ---- Tragseile ----
  const XS=[-45,-15,15,45];
  document.querySelectorAll('.rope').forEach((r,k)=>{ const x=XS[k]; const ts=k===0?tK:tA; const top=Y-212;
    if(t<ts){ r.setAttribute('d',`M${x} ${top.toFixed(1)} L${(x*1.1).toFixed(1)} -40`);
      let col='#C9CDD6', op=1; if(t>TS('a8@mehreren',-0.1)&&t<tA){ col=k===0?'#E5484D':'#19C6B4'; }
      if(t>TS('a9@Jedes',-0.1)&&t<tA&&k!==2&&k!==0) op=0.3; if(t>TS('a9@Jedes',-0.1)&&t<tA&&k===2) col='#7B3FE4';
      r.setAttribute('stroke',col); r.setAttribute('opacity',op); r.setAttribute('stroke-width',k===2&&t>TS('a9@Jedes',-0.1)&&t<tA?10:7); }
    else { const u=pr(t,ts,0.6); const L=40+60*u; const w=(k%2?1:-1)*(14+10*Math.sin(t*6+k));
      r.setAttribute('d',`M${x} ${top.toFixed(1)} q ${w.toFixed(1)} ${(-L/2).toFixed(1)} 0 ${(-L).toFixed(1)} q ${(-w).toFixed(1)} ${(-L/2).toFixed(1)} ${(w*0.5).toFixed(1)} ${(-L*0.9).toFixed(1)}`);
      r.setAttribute('stroke','#E5484D'); r.setAttribute('opacity',1); r.setAttribute('stroke-width',7); } });
  document.querySelectorAll('.ropeu').forEach((r,k)=>{ const x=XS[k]; const ts=k===0?tK:tA; if(t<ts){r.setAttribute('opacity',0);return;}
    const brk=yb(ts)-212-200; const yE=Math.max(-30,brk-260*ease(pr(t,ts,0.5)))+6*Math.sin(t*9+k)*Math.exp(-(t-ts)*2);
    r.setAttribute('d',`M${(x*1.1).toFixed(1)} -40 L${x} ${yE.toFixed(1)}`); r.setAttribute('opacity',1); });
  $('spokes').setAttribute('transform',`rotate(${(-(470-Math.min(Y,470))*0.8).toFixed(2)} 0 -60)`);
  // ---- Begrenzer ----
  const travel=(Math.min(t,tB)<=tF?0:fall(Math.min(t,tB)))+(470-Math.min(470,yb(Math.min(t,tR))));
  $('gmarks').setAttribute('stroke-dashoffset',(-travel).toFixed(1));
  const blocked=t>=tB;
  $('gdisk').setAttribute('transform',`rotate(${(travel/50*57.3).toFixed(2)})`);
  let out=Math.min(1,vel(Math.min(t,tB))/VMAX)*0.45; out=Math.max(out,ease(pr(t,TS('a14@schleudern',0),1.2)));
  document.querySelectorAll('.fw').forEach(g=>{ const s=+g.dataset.s; const r=34+20*out; g.querySelector('line').setAttribute('y2',(-s*r).toFixed(1)); g.querySelector('circle').setAttribute('cy',(-s*r).toFixed(1)); });
  $('govlab').setAttribute('opacity',win(t,TS('a13@Rad',0),TS('a15'),0.3,0.3).toFixed(2));
  $('grope').setAttribute('stroke',(t>TS('a12@Extra-Seil',-0.2)&&t<tST)?'#B79BFF':'#8A8F99'); $('grope').setAttribute('stroke-width',(t>TS('a12@Extra-Seil',-0.2)&&t<TS('a13'))?7:4);
  // Hebel + Keile
  const la=-30*ease(pr(t,TS('a16@Hebel',-0.25),0.5)); $('lever').setAttribute('transform',`rotate(${la.toFixed(2)} 132 -140)`);
  const e=ease(pr(t,tBK,0.25)); $('wedgeL').setAttribute('transform',`translate(${(-6*e).toFixed(2)} 0)`); $('wedgeR').setAttribute('transform',`translate(${(6*e).toFixed(2)} 0)`);
  for(const id of ['wedgeL','wedgeR']) $(id).querySelector('path').setAttribute('fill',e>0.5?'#FF8A3D':'#E5484D');
  // Funken
  document.querySelectorAll('.spk').forEach((s,k)=>{ const per=0.45; const ph=((t-tBK)-k*0.016); const act=t>tBK&&t<tST+0.1&&ph>0; if(!act){s.setAttribute('opacity',0);return;}
    const u=(ph%per)/per; const side=k%2?1:-1; const vx=side*(30+((k*37)%40)), vy=-(40+((k*53)%60));
    s.setAttribute('cx',(side*146+vx*u).toFixed(1)); s.setAttribute('cy',(Y-20+vy*u+90*u*u).toFixed(1)); s.setAttribute('r',(5*(1-u)+2).toFixed(1)); s.setAttribute('opacity',(1-u).toFixed(2)); });
  // Headline nach dem Hook ausblenden
  { const H_=$('head'); H_.style.opacity=(+H_.style.opacity||0)*(1-pr(t,S['a4']-0.2,0.3)); }
 }
