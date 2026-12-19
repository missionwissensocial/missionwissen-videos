 // ---- Allmende-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const sm=u=>{u=cl(u,0,1);return u*u*(3-2*u);};
  const $=id=>document.getElementById(id); const Q=s=>document.querySelectorAll(s);
  const RED_='#E5484D',TQ_='#19C6B4',PUR_='#7B3FE4',INK_='#2B2D35';
  const {CX0,CY0,NF,NB,BOATS,FISH,FACT,GX,GY0,GY1,GB,KEYS}=PAN;
  // Bestand
  if(!window._PK) window._PK=KEYS.pop.map(k=>({t:TS(k[0],k[1]),v:k[2]}));
  const PK=window._PK;
  const popAt=tt=>{ let v=PK[0].v; for(let i=0;i<PK.length-1;i++){const a=PK[i],b=PK[i+1]; if(tt>=a.t&&tt<b.t){v=a.v+(b.v-a.v)*sm((tt-a.t)/Math.max(1e-6,b.t-a.t)); return v;} if(tt>=b.t) v=b.v;} return v; };
  // Fänger je Phase
  const catchers=tt=>{ if(tt<TS('a5',0)) return [0]; if(tt>=TS('a6@anderen',-0.3)&&tt<TS('a7',0)) return [4,6]; return [0,1,2,3,4,5,6,7,8,9]; };
  // Ereignisse je Fisch vorberechnen
  if(!window._FE){ const FE=[]; for(let i=0;i<NF;i++) FE.push([]); const BC=[]; for(let k=0;k<NB;k++) BC.push([]);
    let prev=Math.round(popAt(0)*NF); for(let i=0;i<prev;i++) FE[i].push({t:-1,in:1});
    for(let tt=0;tt<AUD+4;tt+=1/60){ const n=Math.round(popAt(tt)*NF);
      if(n>prev){ for(let i=prev;i<n;i++) FE[i].push({t:tt,in:1}); }
      else if(n<prev){ const cs=catchers(tt); for(let i=prev-1;i>=n;i--){ const b=cs[i%cs.length]; FE[i].push({t:tt,in:0,b}); BC[b].push(tt);} }
      prev=n; }
    window._FE=FE; window._BC=BC; }
  const FE=window._FE, BC=window._BC;
  // Maßstabswechsel Bucht <-> Karte
  const zo=sm(pr(t,TS('a9',-0.25),1.5)), zi=sm(pr(t,TS('a12',-0.35),1.3)); const z=zo*(1-zi);
  const s=Math.exp(Math.log(0.08)*z); const gx=CX0+(GB.x-CX0)*z, gy=CY0+(GB.y-CY0)*z;
  $('bay').setAttribute('transform',`translate(${gx.toFixed(2)} ${gy.toFixed(2)}) scale(${s.toFixed(4)}) translate(${-CX0} ${-CY0})`);
  $('bay').setAttribute('opacity',(1-sm(cl((z-0.6)/0.35,0,1))).toFixed(3));
  $('mapz').setAttribute('transform',`translate(${gx.toFixed(2)} ${gy.toFixed(2)}) scale(${(s*12.5).toFixed(4)}) translate(${-GB.x} ${-GB.y})`);
  $('map').setAttribute('opacity',sm(cl(z/0.45,0,1)).toFixed(3));
  $('gbm').setAttribute('opacity',sm(cl((z-0.75)/0.25,0,1)).toFixed(3));
  const uiA=1-sm(cl(z/0.3,0,1));
  $('gauge').setAttribute('opacity',uiA.toFixed(3));
  // Fische
  const pos=(i,tt)=>{ const f=FISH[i]; const sp=f[3]; return [f[0]+16*Math.sin(0.9*sp*tt+f[2])+6*Math.sin(0.35*tt), f[1]+9*Math.sin(1.3*sp*tt+f[2]*1.7)]; };
  const fishEls=Q('.fi');
  for(let i=0;i<NF;i++){ const g=fishEls[i]; let ev=null; for(const e of FE[i]) if(e.t<=t) ev=e;
    if(!ev){ g.setAttribute('opacity',0); continue; }
    if(ev.in){ const p=pos(i,t), p2=pos(i,t+0.05); const ang=Math.atan2(p2[1]-p[1],p2[0]-p[0])*57.3; const u=ev.t<0?1:pr(t,ev.t,0.35); const sc=u<1?0.3+0.7*u+0.35*Math.sin(Math.PI*u):1;
      g.setAttribute('transform',`translate(${p[0].toFixed(1)} ${p[1].toFixed(1)}) rotate(${ang.toFixed(0)}) scale(${sc.toFixed(3)})`); g.setAttribute('opacity',u.toFixed(3)); }
    else { const u=pr(t,ev.t,0.6); if(u>=1){ g.setAttribute('opacity',0); continue; } const p=pos(i,ev.t); const B=BOATS[ev.b]; const e_=sm(u);
      const x=p[0]+(B[0]-p[0])*e_, y=p[1]+(B[1]-p[1])*e_-50*Math.sin(Math.PI*u); const ang=Math.atan2(B[1]-p[1],B[0]-p[0])*57.3;
      g.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${ang.toFixed(0)}) scale(${(1-0.6*u).toFixed(3)})`); g.setAttribute('opacity',(1-0.4*u).toFixed(3)); } }
  // Boote + Netze
  Q('.boat').forEach((g,k)=>{ const B=BOATS[k]; const bob=3*Math.sin(t*1.7+k); g.setAttribute('transform',`translate(${B[0].toFixed(1)} ${B[1].toFixed(1)}) rotate(${(B[2]+bob).toFixed(1)}) scale(1.45)`);
    let o=0; for(const tc of BC[k]){ if(tc>t+0.4) break; o=Math.max(o,win(t,tc-0.35,tc+0.45,0.2,0.3)); }
    const n=g.querySelector('.net'); n.setAttribute('opacity',o.toFixed(3)); n.setAttribute('transform',`scale(${(0.6+0.4*o).toFixed(3)})`); });
  // Münzen (lila Boot)
  { const B=BOATS[0]; let c=0; for(const tc of BC[0]) if(tc+0.55<=t && tc<TS('a5',0)) c++; const fo=1-pr(t,TS('a6',-0.2),0.3);
    Q('.cn').forEach((g,j)=>{ const on=j<c; const u=on?1:0; g.setAttribute('transform',`translate(${(B[0]+78).toFixed(1)} ${(B[1]+28-j*9).toFixed(1)})`); g.setAttribute('opacity',(u*fo).toFixed(3)); });
    const ct=$('cntxt'); const p=pr(t,TS('a4@Extra-Fang',-0.1),0.3); ct.setAttribute('x',(B[0]+78).toFixed(0)); ct.setAttribute('y',(B[1]-(c*9)-6-14*p).toFixed(0)); ct.setAttribute('opacity',(p*fo).toFixed(3)); }
  // Schadens-Tags
  { const t0=TS('a5@trifft',-0.15), t1=TS('a5@Gewinn',-0.2);
    Q('.dm').forEach((g,k)=>{ const u=sm(pr(t,t0+k*0.05,0.6)); const B=BOATS[k]; const x=CX0+(B[0]-CX0)*0.82*u, y=CY0+(B[1]-CY0)*0.82*u;
      g.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)})`); g.setAttribute('opacity',(pr(t,t0+k*0.05,0.15)*(1-pr(t,t1,0.3))).toFixed(3)); }); }
  // Zurückhalten
  { const o=win(t,TS('a6@zurückhält',-0.15),TS('a7',-0.1),0.3,0.3); const B=BOATS[5]; const hp=pr(t,TS('a6@zurückhält',-0.15),0.35); const sc=hp<1?0.4+0.6*hp+0.3*Math.sin(Math.PI*hp):1;
    $('hold').setAttribute('transform',`translate(${B[0].toFixed(1)} ${(B[1]+58).toFixed(1)}) scale(${sc.toFixed(3)})`); $('hold').setAttribute('opacity',o.toFixed(3));
    const so=win(t,TS('a6@anderen',-0.25),TS('a7',-0.1),0.3,0.3); const L=BOATS[4], R2=BOATS[6]; const u=sm(pr(t,TS('a6@anderen',-0.25),0.6));
    $('steal').setAttribute('d',`M${(B[0]-40).toFixed(0)} ${(B[1]+90).toFixed(0)} Q${((B[0]+L[0])/2).toFixed(0)} ${(B[1]+120).toFixed(0)} ${L[0].toFixed(0)} ${(L[1]+26).toFixed(0)} M${(B[0]+40).toFixed(0)} ${(B[1]+90).toFixed(0)} Q${((B[0]+R2[0])/2).toFixed(0)} ${(B[1]+120).toFixed(0)} ${R2[0].toFixed(0)} ${(R2[1]+26).toFixed(0)}`);
    $('steal').setAttribute('stroke-dashoffset',(-40*t).toFixed(1)); $('steal').setAttribute('opacity',(so*u).toFixed(3)); }
  // Anzeige + große Zahl
  { const p=popAt(t); const H=GY1-GY0-10; const f=$('gfill'); f.setAttribute('height',(H*p).toFixed(1)); f.setAttribute('y',(GY1-5-H*p).toFixed(1)); const low=p<0.3; f.setAttribute('fill',low?RED_:TQ_);
    const fl=win(t,TS('a3@genug',-0.2),TS('a4',0),0.2,0.3)+win(t,TS('a7@wenige',-0.2),TS('a7@zusammen',0.6),0.2,0.3); $('glab').setAttribute('opacity',(0.65+0.35*Math.max(fl*(0.5+0.5*Math.sin(t*12)),0)).toFixed(3));
    const bn=$('bign'); bn.textContent=Math.round(p*100)+' %'; bn.setAttribute('fill',low?RED_:PUR_);
    const bo=uiA*(1-win(t,TS('a8@Tragik',-0.1),TS('a9',0),0.2,0.2)*0.0); bn.setAttribute('opacity',bo.toFixed(3)); $('bigl').setAttribute('opacity',bo.toFixed(3));
    const sk=t<TS('a1',0.05)?1:1; }
  // Schiffe (Karte)
  Q('.ship').forEach((g,i)=>{ const o=win(t,TS('a9@riesigen',-0.3+i*0.15),TS('a12',-0.3),0.3,0.3); const dx=(-150+i*90)+12*(t-TS('a9',0)); const dy=[-55,10,70][i];
    g.setAttribute('transform',`translate(${(GB.x+dx).toFixed(1)} ${(GB.y+dy).toFixed(1)}) scale(0.9) rotate(${(2*Math.sin(t*1.3+i)).toFixed(1)})`); g.setAttribute('opacity',o.toFixed(3)); });
  // Kabeljau-Raster
  { const o=win(t,TS('a10',-0.2),TS('a11',-0.1),0.35,0.3); $('codc').setAttribute('opacity',o.toFixed(3));
    const t0=TS('a10@ein',-0.4); Q('.cod').forEach((g,i)=>{ if(i===0){ g.setAttribute('fill',PUR_); return; } const ti=t0+(99-i)/99*1.2; g.setAttribute('fill',t>=ti?'#D5D8DE':PUR_); }); }
  // Arbeitsplätze
  { const o=win(t,TS('a11@Zehntausende',-0.25),TS('a12',-0.2),0.3,0.3); $('jobs').setAttribute('opacity',o.toFixed(3));
    const t0=TS('a11@verloren',-0.2); Q('.job').forEach((g,i)=>{ g.setAttribute('fill',t>=t0+i*0.07?'#C9CCD3':INK_); }); }
  // Quoten-Schilder
  { const t0=TS('a12@Feste',-0.1), t1=TS('a13@hoch',-0.1); const oEnd=1-pr(t,TS('a13@Deshalb',-0.2),0.3);
    Q('.quota').forEach((g,k)=>{ const u=pr(t,t0+k*0.06,0.3); const sc=u<1?0.4+0.6*u+0.3*Math.sin(Math.PI*u):1; const bad=t>=t1+k*0.05&&k%2===0;
      const tr=g.getAttribute('transform').split(' scale')[0]; g.setAttribute('transform',tr+` scale(${sc.toFixed(3)})`); g.setAttribute('opacity',(u*oEnd*(1-z)).toFixed(3));
      const tx=g.querySelector('.qt'); tx.textContent=bad?(k%4===0?'9':'?'):'5'; tx.setAttribute('fill',bad?RED_:'#0E8C7F'); g.querySelector('rect').setAttribute('stroke',bad?RED_:'#0E8C7F'); }); }
  // Weltweit
  { const o=win(t,TS('a13@Deshalb',-0.2),TS('a14',-0.2),0.35,0.3); $('world').setAttribute('opacity',o.toFixed(3));
    Q('.wf').forEach((g,i)=>{ const u=pr(t,TS('a13@weltweit',-0.2)+i*0.25,0.35); const sc=u<1?0.3+0.7*u+0.3*Math.sin(Math.PI*u):1; const w=i===2?4*Math.sin(t*9)*pr(t,TS('a13@dritten',-0.1),0.2):0;
      g.setAttribute('transform',`translate(${270+i*230} 380) scale(${sc.toFixed(3)}) rotate(${w.toFixed(1)})`); g.setAttribute('opacity',u.toFixed(3)); }); }
  // Luft: Fabriken + Rauch
  { const t0=TS('a14',-0.1);
    Q('.fac').forEach((g,i)=>{ const u=pr(t,t0+i*0.12,0.3); const F=FACT[i]; const sc=u<1?0.3+0.7*u+0.3*Math.sin(Math.PI*u):1; g.setAttribute('transform',`translate(${F[0]} ${F[1]}) scale(${sc.toFixed(3)})`); g.setAttribute('opacity',u.toFixed(3)); });
    Q('.sm').forEach((c,k)=>{ const f=FACT[k%5]; const tb=t0+0.4+(k/60)*3.2; const u=(t-tb)/2.4; if(u<0||u>1){ c.setAttribute('opacity',0); return; }
      const tx=CX0+((k*137)%400-200), ty=CY0+((k*71)%240-150); const x=f[0]+24+(tx-f[0])*sm(u), y=f[1]-62+(ty-f[1]+62)*sm(u)-30*Math.sin(Math.PI*u);
      c.setAttribute('cx',x.toFixed(1)); c.setAttribute('cy',y.toFixed(1)); c.setAttribute('r',(18+70*u).toFixed(1)); c.setAttribute('opacity',(Math.sin(Math.PI*u)*0.9).toFixed(3)); });
    $('haze').setAttribute('opacity',(0.16*sm(pr(t,TS('a14@Luft',0),2.2))).toFixed(3)); }
  // Headline nach dem Hook ausblenden
  { const H_=$('head'); H_.style.opacity=(+H_.style.opacity||0)*(1-pr(t,S['a2']-0.3,0.35)); }
 }
