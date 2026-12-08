 // ---- GTA-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const $=id=>document.getElementById(id);
  const K=120, fmt=v=>v.toFixed(1).replace('.',',');
  // Headline nur im Hook (dyn_ws überschreibt die Opacity)
  { const H=$('head'); H.style.opacity=(parseFloat(H.style.opacity)||0)*(1-pr(t,TS('s2')-0.3,0.35)); $('headbg').style.opacity=1-pr(t,TS('s2')-0.3,0.35); }
  // ---------- Szene 1: Säulen ----------
  const s1end=TS('s7')-0.1;
  $('gCols').setAttribute('opacity',(1-pr(t,s1end,0.3)).toFixed(3));
  // Hook: Bühne nach rechts versetzt (Platz für Roboter), danach in die Mitte
  const hk=ease(pr(t,TS('s2')-0.2,0.7)); const sc=0.85+0.15*hk, tx=130*(1-hk)+6*Math.sin(t*0.8)*(1-hk);
  $('gColsT').setAttribute('transform',`translate(${(500+tx).toFixed(2)} 640) scale(${sc.toFixed(4)}) translate(-500 -640)`);
  // Spiel-Säule: Hook wächst 1,2 → 3,8; in s3 neu von 0 → 3,8 (Zähler)
  let vG;
  const r3=TS('s3'), r3e=TS('s3@verkauft');
  if(t<r3-0.15){ vG=1.2+(3.8-1.2)*ease(pr(t,0,TS('s1@Kinofilm')+0.3)); }
  else { vG=3.8*ease(pr(t,r3+0.15,Math.max(0.5,r3e-r3-0.15))); }
  if(t>=r3-0.15&&t<r3+0.15) vG=3.8*(1-pr(t,r3-0.15,0.3));
  // Kino-Säule: Hook voll 2,9; in s4 neu 0 → 2,9
  let vK=2.9; const r4=TS('s4'), r4e=TS('s4@Dollar');
  if(t>=r4-0.15&&t<r4+0.15) vK=2.9*(1-pr(t,r4-0.15,0.3));
  else if(t>=r4+0.15) vK=2.9*ease(pr(t,r4+0.15,Math.max(0.5,r4e-r4-0.15)));
  const hG=vG*K, hKk=vK*K;
  $('barG').setAttribute('y',(640-hG).toFixed(1)); $('barG').setAttribute('height',hG.toFixed(1));
  $('barK').setAttribute('y',(640-hKk).toFixed(1)); $('barK').setAttribute('height',hKk.toFixed(1));
  const glw=0.55*win(t,TS('s1@Kinofilm'),TS('s2'),0.3,0.4)+0.55*win(t,r3e,TS('s4'),0.3,0.3)+0.45*win(t,TS('s5'),TS('s6'),0.3,0.3)*0;
  $('glowG').setAttribute('y',(640-hG-10).toFixed(1)); $('glowG').setAttribute('height',(hG+10).toFixed(1)); $('glowG').setAttribute('opacity',glw.toFixed(3));
  $('valG').textContent=fmt(vG); $('valK').textContent=fmt(vK);
  $('valG').setAttribute('y',(640-hG-58).toFixed(1)); $('unG').setAttribute('y',(640-hG-14).toFixed(1));
  $('valK').setAttribute('y',(640-hKk-58).toFixed(1)); $('unK').setAttribute('y',(640-hKk-14).toFixed(1));
  // Kino-Tag pulsiert bei "ganzen Kinozeit"
  const pk=win(t,TS('s5@ganzen')-0.1,TS('s6'),0.2,0.3);
  $('tagK').setAttribute('fill',pk>0.5?'#7B3FE4':'#5D616B'); $('tagK').setAttribute('font-size',(26+6*pk).toFixed(1));
  const pg=win(t,TS('s1@ersten'),TS('s1@mehr')+0.4,0.2,0.3)+win(t,TS('s3@ersten'),TS('s3@Spiele')+0.3,0.2,0.3);
  $('tagG').setAttribute('font-size',(26+6*Math.min(1,pg)).toFixed(1));
  // ---------- Szene 3: Vorbestellungen ----------
  const p3in=TS('s9')-0.1, p3out=TS('s12')-0.1;
  $('gPre').setAttribute('opacity',(pr(t,p3in,0.3)*(1-pr(t,p3out,0.3))).toFixed(3));
  document.querySelectorAll('.mon').forEach((m,i)=>m.setAttribute('opacity',ease(pr(t,TS('s9')+0.1+i*0.12,0.3)).toFixed(3)));
  const c0=TS('s9')+0.5, c1=TS('s10@Start')+0.2; const N=22; const preMax=2.4*120;
  let landed=0;
  document.querySelectorAll('.coin').forEach((c,i)=>{
    const ts=c0+(c1-c0)*i/N, d=0.6; const u=pr(t,ts,d);
    const mx=120+((i*5)%6)*152; // Monat
    if(t<ts||u>=1){ c.setAttribute('opacity',0); if(u>=1) landed++; return; }
    const topY=640-preMax*(landed/N);
    const x=mx+(500-mx)*u, y=700+(topY-20-700)*u-260*Math.sin(Math.PI*u);
    c.setAttribute('cx',x.toFixed(1)); c.setAttribute('cy',y.toFixed(1)); c.setAttribute('opacity',Math.min(1,u*6).toFixed(2));
  });
  const ph=preMax*(landed/N);
  for(const id of ['preBar','preHatch']){ $(id).setAttribute('y',(640-ph).toFixed(1)); $(id).setAttribute('height',ph.toFixed(1)); }
  $('preLab').setAttribute('opacity',ease(pr(t,TS('s10@zwei')-0.1,0.3)).toFixed(3));
  const dh=(3.8-2.4)*120*ease(pr(t,TS('s11@Zahl')-0.3,0.8));
  $('dayBar').setAttribute('y',(640-preMax-dh).toFixed(1)); $('dayBar').setAttribute('height',dh.toFixed(1));
  $('brk').setAttribute('opacity',ease(pr(t,TS('s11@ersten')-0.1,0.3)).toFixed(3));
  // ---------- Szene 4: Verteilung ----------
  const h4=TS('s12')-0.1;
  $('gHist').setAttribute('opacity',pr(t,h4,0.3).toFixed(3));
  const k0=TS('s12@verteilt'), k1=TS('s12@Monate')+0.2;
  document.querySelectorAll('.hk').forEach((r,i)=>{ const u=ease(pr(t,k0+(k1-k0)*i/26,0.25)); r.setAttribute('opacity',u.toFixed(3)); r.setAttribute('transform',`translate(0 ${(20*(1-u)).toFixed(1)})`); });
  $('hkLab').setAttribute('opacity',pr(t,k1-0.2,0.3).toFixed(3));
  const sp=TS('s13@landet'); const su=ease(pr(t,sp,0.45)); const sh=360*su*(1+0.06*Math.sin(Math.max(0,t-sp-0.45)*9)*Math.exp(-Math.max(0,t-sp-0.45)*3));
  $('spike').setAttribute('y',(730-sh).toFixed(1)); $('spike').setAttribute('height',sh.toFixed(1));
  $('spikeGlow').setAttribute('y',(730-sh-10).toFixed(1)); $('spikeGlow').setAttribute('height',(sh+10).toFixed(1)); $('spikeGlow').setAttribute('opacity',(0.6*pr(t,TS('s13@einem'),0.3)).toFixed(3));
  document.querySelectorAll('.hs').forEach((r,i)=>r.setAttribute('opacity',pr(t,sp+0.3+i*0.02,0.2).toFixed(3)));
  $('hsLab').setAttribute('opacity',pr(t,TS('s13@einem'),0.3).toFixed(3));
  // Bühne zum CTA ausblenden
  $('stg').style.opacity=1-pr(t,END,0.25);
 }
