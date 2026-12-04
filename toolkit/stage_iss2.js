 // ---- ISS-Bau-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+o;
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const D=Math.PI/180;
  const ks=PAN.cam.map(k=>({t:TS(k[0],k[1]),x:k[2],y:k[3],z:k[4],f:k[5]}));
  const sm=u=>u*u*(3-2*u);
  function cam(tt){ if(tt<=ks[0].t) return ks[0]; for(let i=0;i<ks.length-1;i++){const k0=ks[i],k1=ks[i+1]; if(tt>=k0.t&&tt<k1.t){const e=sm((tt-k0.t)/Math.max(1e-6,k1.t-k0.t));
      return {x:k0.x+(k1.x-k0.x)*e,y:k0.y+(k1.y-k0.y)*e,z:Math.exp(Math.log(k0.z)+(Math.log(k1.z)-Math.log(k0.z))*e),f:k0.f+(k1.f-k0.f)*e};}} return ks[ks.length-1]; }
  const gk=PAN.glob.map(k=>({t:TS(k[0],k[1]),l:k[2],p:k[3]}));
  function glob(tt){ if(tt<=gk[0].t) return gk[0]; for(let i=0;i<gk.length-1;i++){const k0=gk[i],k1=gk[i+1]; if(tt>=k0.t&&tt<k1.t){const du=Math.max(1e-6,Math.min(0.7,k1.t-k0.t)); const e=sm(cl((tt-(k1.t-du))/du,0,1)); return {l:k0.l+(k1.l-k0.l)*e,p:k0.p+(k1.p-k0.p)*e};}} return gk[gk.length-1]; }
  const c=cam(t); const z=c.z*(1+0.012*Math.sin(t*0.8));
  const r=318.8; const ir=[0,-r];
  const cx=c.x+(ir[0]-c.x)*c.f, cy=c.y+(ir[1]+70/z-c.y)*c.f;
  const toS=(p)=>[500+z*(p[0]-cx), 400+z*(p[1]-cy)];
  document.getElementById('camg').setAttribute('transform',`translate(500 400) scale(${z.toFixed(4)}) translate(${(-cx).toFixed(3)} ${(-cy).toFixed(3)})`);
  // Erde
  const g=glob(t); const l0=g.l+4*Math.sin(t*0.25), p0=g.p; const sp0=Math.sin(p0*D), cp0=Math.cos(p0*D);
  function proj(lon,lat){ const L=(lon-l0)*D, P=lat*D; const cp=Math.cos(P), sp=Math.sin(P), cl_=Math.cos(L);
    let x=cp*Math.sin(L), y=-(cp0*sp-sp0*cp*cl_); const cc=sp0*sp+cp0*cp*cl_;
    if(cc<0){const n=Math.hypot(x,y)||1; x/=n; y/=n;} return [x*300,y*300,cc]; }
  function rings(list,skipAnt){ let d=''; for(let ri=0;ri<list.length;ri++){ if(skipAnt&&PAN.ant.includes(ri)) continue; const ring=list[ri]; let vis=false,s='';
      for(let i=0;i<ring.length;i++){const q=proj(ring[i][0],ring[i][1]); if(q[2]>=0) vis=true; s+=(i?'L':'M')+q[0].toFixed(1)+' '+q[1].toFixed(1);} if(vis) d+=s+'Z'; } return d; }
  document.getElementById('land').setAttribute('d',rings(PAN.land,p0>-10));
  const GW={usa:win(t,S['c3@USA']-0.15,S['c6']+0.5,0.3,0.4), eur:win(t,S['c4@Europa']-0.1,S['c6']+0.5,0.3,0.4), jpn:win(t,S['c4@Japan']-0.1,S['c6']+0.5,0.3,0.4),
    can:win(t,S['c4@Kanada']-0.1,S['c6']+0.5,0.3,0.4), rus:win(t,S['c5@Russland']-0.15,S['c6']+0.5,0.3,0.4), ind:win(t,S['c14@Indien']-0.1,S['c15']+0.6,0.3,0.4),
    mex:win(t,S['c14@Mexiko']-0.1,S['c15']+0.6,0.3,0.4), deu:pr(t,S['c16@Deutschland']-0.1,0.3)};
  for(const k in GW){ const e=document.getElementById('g_'+k); const o=GW[k]; e.setAttribute('opacity',(0.9*o).toFixed(3)); if(o>0) e.setAttribute('d',rings(PAN.groups[k],false)); }
  document.getElementById('orbit').setAttribute('opacity',(0.7*win(t,S['c6']+0.3,S['c12'],0.4,0.4)).toFixed(3));
  // ISS
  const si=toS(ir); const k=0.3*Math.pow(z,0.62)*(1+0.03*Math.sin(t*2.1));
  document.getElementById('iss').setAttribute('opacity',cl((c.f-0.2)/0.5,0,1).toFixed(3)); document.getElementById('iss').setAttribute('transform',`translate(${si[0].toFixed(2)} ${si[1].toFixed(2)}) scale(${k.toFixed(4)})`);
  const tX=S['c6@Einzelteilen']-0.1; const ex=ease(pr(t,tX,0.7));
  const DIR=[[0,1],[0,-1],[0,1.4],[0,-1],[1,0.4],[-1.4,0],[1.4,0],[-0.8,-0.6],[0.8,-0.6],[-1.3,0.4],[1.3,0.4],[-1,0.6],[1,1],[0,-1.4]];
  const A0=S['c7@Rakete']+0.4, A1=S['c8@Teil']+0.25, B0=S['c9@Baukasten']-0.2, B1=S['c11']-0.4;
  const parts=[...document.querySelectorAll('.part')];
  parts.forEach((e,i)=>{ let x=0,y=0,o=1;
    if(t<tX+0.75){ x=DIR[i][0]*260*ex; y=DIR[i][1]*200*ex; o=1-ex; }
    else { const Ai=i===0?A0:(i===1?A1:B0+(B1-B0)*(i-2)/(parts.length-3)); const fl=i<2?1.5:0.7; const u=ease(pr(t,Ai-fl,fl)); y=420*(1-u); o=pr(t,Ai-fl,0.25); }
    e.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)})`); e.setAttribute('opacity',o.toFixed(3)); });
  document.getElementById('ghost').setAttribute('opacity',(0.8*win(t,tX+0.3,S['c11'],0.4,0.4)).toFixed(3));
  { const R_=document.getElementById('rocket'); const u=ease(pr(t,A0-1.5,1.5)); const away=pr(t,A0,0.8);
    R_.setAttribute('transform',`translate(0 ${(130+420*(1-u)+200*away).toFixed(1)})`); R_.setAttribute('opacity',(pr(t,A0-1.5,0.25)*(1-away)).toFixed(3)); }
  { const H=document.getElementById('shuttle'); const u=ease(pr(t,A1-1.5,1.5)); const away=pr(t,A1+0.2,0.9);
    H.setAttribute('transform',`translate(${(90*away).toFixed(1)} ${(80+420*(1-u)+60*away).toFixed(1)})`); H.setAttribute('opacity',(pr(t,A1-1.5,0.25)*(1-away)).toFixed(3)); }
  document.querySelectorAll('.rflame').forEach(f=>f.setAttribute('transform',`scale(1 ${(1+0.3*Math.sin(t*33)).toFixed(3)})`));
  document.getElementById('cmpr').setAttribute('opacity',win(t,S['c1@Rakete']-0.2,S['c3'],0.3,0.3).toFixed(3));
  { const wa=win(t,S['c10']-0.1,S['c11'],0.3,0.3);
    [...document.querySelectorAll('.astro')].forEach((e,i)=>{ const x=i?84:-84, y=-20+4*Math.sin(t*2+i); e.setAttribute('transform',`translate(${x} ${y.toFixed(1)}) rotate(${(10*Math.sin(t*1.5+i)).toFixed(1)})`); e.setAttribute('opacity',wa.toFixed(3)); });
    [...document.querySelectorAll('.spark')].forEach((e,i)=>{ const x=(i%2?84:-84)+(i<2?-16:16), y=-8; const b=Math.max(0,Math.sin(t*9+i*1.7)); e.setAttribute('transform',`translate(${x} ${y}) scale(${(0.5+0.7*b).toFixed(2)})`); e.setAttribute('opacity',(wa*b).toFixed(3)); }); }
  document.querySelectorAll('.win').forEach((e,i)=>e.setAttribute('opacity',(pr(t,S['c11@Crew']+i*0.12,0.3)*(0.75+0.25*Math.sin(t*3+i))).toFixed(3)));
  { const cr=document.getElementById('colrect'); const on=pr(t,S['c16@Columbus']-0.1,0.4); cr.setAttribute('fill',on>0.5?'#B79BFF':'#F2F3F6'); cr.setAttribute('stroke',on>0.5?'#7B3FE4':'#2B2D35'); cr.setAttribute('stroke-width',on>0.5?(4+1.5*Math.sin(t*6)).toFixed(2):'3'); }
  // Karten-Animationen
  { const wb=document.getElementById('wball'); if(wb) wb.setAttribute('transform',`scale(${(1+0.08*Math.sin(t*5)).toFixed(3)} ${(1-0.08*Math.sin(t*5)).toFixed(3)})`);
    const fm=document.getElementById('flm'); if(fm) fm.setAttribute('transform',`scale(${(1+0.05*Math.sin(t*11)).toFixed(3)})`);
    const bt=document.getElementById('bodyt'); if(bt) bt.setAttribute('transform',`translate(0 ${(6*Math.sin(t*1.6)).toFixed(1)}) rotate(${(8*Math.sin(t*1.1)).toFixed(1)})`);
    const cy_=document.getElementById('cyc'); if(cy_) cy_.setAttribute('transform',`rotate(${(t*60%360).toFixed(1)})`);
    document.querySelectorAll('.bdot').forEach((e,i)=>e.setAttribute('opacity',(1-(i%3?0.85:0.3)*pr(t,S['c15@Knochenmasse']-0.6+i*0.04,0.8)).toFixed(3))); }
  // Headline nach dem Hook ausblenden (dyn_ws überschreibt die Opacity)
  { const H_=document.getElementById('head'); H_.style.opacity=(+H_.style.opacity||0)*(1-pr(t,S['c3']-0.3,0.35)); }
 }
