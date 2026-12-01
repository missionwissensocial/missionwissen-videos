 // ---- Zungen-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+o;
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const ks=PAN.cam.map(k=>({t:TS(k[0],k[1]),x:k[2],y:k[3],z:k[4]}));
  function cam(tt){ if(tt<=ks[0].t) return ks[0]; for(let i=0;i<ks.length-1;i++){const k0=ks[i],k1=ks[i+1]; if(tt>=k0.t&&tt<k1.t){const u=(tt-k0.t)/Math.max(1e-6,k1.t-k0.t), e=u*u*(3-2*u); return {x:k0.x+(k1.x-k0.x)*e,y:k0.y+(k1.y-k0.y)*e,z:Math.exp(Math.log(k0.z)+(Math.log(k1.z)-Math.log(k0.z))*e)};}} return ks[ks.length-1]; }
  const c=cam(t); const zz=c.z*(1+0.015*Math.sin(t*0.9)); const dxh=4*Math.sin(t*0.7)/c.z;
  document.getElementById('camg').setAttribute('transform',`translate(500 400) scale(${zz.toFixed(4)}) translate(${(-c.x-dxh).toFixed(3)} ${(-c.y).toFixed(3)})`);
  // Zunge 0 (Metall)
  let x0=470+4*Math.sin(t*2.2)*(1-pr(t,S['s5']-0.2,0.2));
  x0+=(362-470)*ease(pr(t,S['s5']-0.1,0.6));
  const pullW=win(t,S['s13@Nicht'],S['s14@Lauwarmes'],0.1,0.2); x0+=pullW*7*Math.abs(Math.sin(t*14));
  const free=ease(pr(t,S['s14@taut']+0.1,0.8)); x0+=(500-362)*free;
  document.getElementById('tg0').setAttribute('transform',`translate(${x0.toFixed(2)} 360)`);
  // Zunge 1 (Holz)
  const x1=600+(698-600)*ease(pr(t,S['s10']+0.3,0.7));
  const g1=document.getElementById('tg1'); g1.setAttribute('transform',`translate(${x1.toFixed(2)} 360)`); g1.setAttribute('opacity',win(t,S['s10']-0.4,S['s12']+0.5,0.3,0.3).toFixed(3));
  const glows=document.querySelectorAll('.tglow'); glows[0].setAttribute('opacity',win(t,S['s3']-0.1,S['s4'],0.3,0.3).toFixed(3)); glows[1].setAttribute('opacity',win(t,S['s11@warm']-0.2,S['s12'],0.3,0.3).toFixed(3));
  // Spucke-Film: gefriert
  const frz=ease(pr(t,S['s7@gefriert']-0.1,0.4))*(1-pr(t,S['s14@taut'],0.5));
  const f0=document.querySelector('.film0'); f0.setAttribute('stroke',frz>0.5?'#7CC7E8':'#19C6B4'); f0.setAttribute('stroke-width',(4+3*frz).toFixed(2));
  // Kaltes Metall
  document.getElementById('coldpole').setAttribute('opacity',(0.85*pr(t,0.1,0.8)).toFixed(3));
  document.querySelectorAll('.frost').forEach((e,i)=>e.setAttribute('opacity',(0.5+0.5*Math.sin(t*3+i*1.7)).toFixed(3)));
  // Eiskristall (Makro)
  const im=ease(pr(t,S['s7@gefriert']-0.1,0.35))*(1-ease(pr(t,S['s14@taut'],0.6)));
  const IM=document.getElementById('icem'); IM.setAttribute('opacity',Math.min(1,im*1.5).toFixed(3)); IM.setAttribute('transform',`translate(362 360) scale(${(0.2+0.8*im).toFixed(3)}) rotate(${(20*(1-im)).toFixed(1)}) translate(-362 -360)`);
  // Wärme-Teilchen
  const hm=win(t,S['s5@Wärme']-0.3,S['s7@gefriert']+0.2,0.2,0.3), hw=win(t,S['s11'],S['s12'],0.3,0.3);
  [...document.querySelectorAll('.heat')].forEach((e,i)=>{
    let x=0,y=0,o=0;
    if(hm>0){ const u=((t-S['s5@Wärme'])*1.3+i/28)%1; const uu=u<0?u+1:u;
      const sx=x0+22+(i*37)%130, sy=360+((i*53)%44-22);
      if(uu<0.4){const q=uu/0.4; x=sx+(362-sx)*q; y=sy+(360+((i*29)%30-15)-sy)*q;}
      else {const q=(uu-0.4)/0.6; x=310+(i*17)%42; y=360+((i*29)%30-15)+(i%2?1:-1)*q*320;}
      o=hm*(1-uu)*1.2; }
    else if(hw>0&&i<12){ const uu=((t-S['s11'])*0.3+i/12)%1; const sx=x1-25-(i*37)%140, sy=360+((i*53)%44-22);
      x=sx+(x1-6-sx)*Math.min(1,uu*1.6); y=sy; o=hw*0.9; }
    e.setAttribute('cx',x.toFixed(2)); e.setAttribute('cy',y.toFixed(2)); e.setAttribute('opacity',Math.min(1,o).toFixed(3));
  });
  // Mikro-Szene
  const mo=win(t,S['s8']+0.35,S['s10']+0.2,0.35,0.35); document.getElementById('micro').setAttribute('opacity',mo.toFixed(3));
  const ip=ease(pr(t,S['s8@wächst']-0.1,1.6)); const CR=document.getElementById('iceclipr'); CR.setAttribute('x',(205-375*ip).toFixed(1)); CR.setAttribute('width',(375*ip+400).toFixed(1));
  const ML=document.getElementById('mlab'); ML.textContent=ip>0.6?'EIS':'SPUCKE'; ML.setAttribute('fill',ip>0.6?'#2E9CC8':'#19C6B4');
  // Becher + Wasser
  document.getElementById('cup').setAttribute('opacity',win(t,S['s14@Lauwarmes']-0.3,S['s14@frei']+0.4,0.3,0.3).toFixed(3));
  const sp=pr(t,S['s14@Lauwarmes']+0.1,0.4)*(1-pr(t,S['s14@frei'],0.3)); const ST=document.getElementById('stream');
  ST.style.strokeDashoffset=(1-sp).toFixed(3); ST.setAttribute('opacity',sp>0?1:0);
  [...document.querySelectorAll('.wdrop')].forEach((e,i)=>{ const u=((t*1.8+i/10)%1); e.setAttribute('cx',(366+((i*7)%14-7)+u*6).toFixed(1)); e.setAttribute('cy',(345+u*40).toFixed(1)); e.setAttribute('opacity',(sp*(1-u)).toFixed(3)); });
  // Fragezeichen
  document.getElementById('qm').style.opacity=win(t,S['s12@festklebt']-0.2,S['s13'],0.25,0.2).toFixed(3);
  // Temperatur
  const tb=document.getElementById('tempbox'); tb.style.opacity=Math.max(win(t,-1,S['s2']+0.2,0.01,0.3),win(t,S['s5']-0.1,S['s6'],0.3,0.3)).toFixed(3);
  const tv=-4-11*ease(pr(t,0.1,2.0)); const tr=Math.round(tv); document.getElementById('tempnum').textContent=(tr<0?'−':'')+Math.abs(tr)+'°';
  { const h=80-50*(-tv/15); const M=document.getElementById('merc'); M.setAttribute('height',h.toFixed(1)); M.setAttribute('y',(120-h).toFixed(1)); }
  // Schnee
  const snow=1-mo;
  for(const f of document.querySelectorAll('.flake')){ const i=+f.dataset.k; const y=((t*70+i*97)%860)-50; f.style.transform=`translate(${(16*Math.sin(t*1.3+i)).toFixed(1)}px,${y.toFixed(1)}px) rotate(${(t*40+i*30)%360}deg)`; f.style.opacity=(snow*0.6).toFixed(3); f.style.fontSize=(24+(i%3)*12)+'px'; }
  // Wärmeleitungs-Balken
  { const hb=document.getElementById('hbm'); if(hb) hb.style.transform=`scaleX(${ease(pr(t,S['s4@leitet']+0.1,0.6)).toFixed(3)})`; }
  // Headline nach dem Hook ausblenden (dyn_ws überschreibt die Opacity)
  { const H_=document.getElementById('head'); H_.style.opacity=(+H_.style.opacity||0)*(1-pr(t,S['s3']-0.3,0.35)); }
 }
