 // ---- ISS-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+o;
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const D=Math.PI/180, TAU=2*Math.PI;
  const ks=PAN.cam.map(k=>({t:TS(k[0],k[1]),x:k[2],y:k[3],z:k[4],f:k[5],r:k[6]}));
  function cam(tt){ if(tt<=ks[0].t) return ks[0]; for(let i=0;i<ks.length-1;i++){const k0=ks[i],k1=ks[i+1]; if(tt>=k0.t&&tt<k1.t){const u=(tt-k0.t)/Math.max(1e-6,k1.t-k0.t), e=u*u*(3-2*u);
      return {x:k0.x+(k1.x-k0.x)*e,y:k0.y+(k1.y-k0.y)*e,z:Math.exp(Math.log(k0.z)+(Math.log(k1.z)-Math.log(k0.z))*e),f:k0.f+(k1.f-k0.f)*e,r:k0.r+(k1.r-k0.r)*e};}} return ks[ks.length-1]; }
  const tG=S['b17@gezielt'], tV=S['b18@verglüht'];
  function phiAt(tt){ return 0.03*tt + 0.5*ease(pr(tt,S['b9'],S['b10']-S['b9'])) + TAU*ease(pr(tt,S['b10']+0.5,S['b11']-S['b10']-0.4)) + 1.1*pr(tt,tG,tV-tG+0.4); }
  function rAt(tt){ let r=318.8-7*ease(pr(tt,S['b13'],S['b14']-S['b13']))+7*ease(pr(tt,S['b15@Schwung'],1.2));
    const d=pr(tt,tG,tV-tG+0.4); r-=(r-300)*d*d; return r; }
  const c=cam(t); const z=c.z*(1+0.012*Math.sin(t*0.8));
  const phi=phiAt(t), r=rAt(t);
  const rot=-c.r*(phi-(t>S['b11']?TAU:0));
  const cs=Math.cos(rot), sn=Math.sin(rot);
  const R2=(x,y)=>[x*cs-y*sn, x*sn+y*cs];
  const iw=[r*Math.sin(phi), -r*Math.cos(phi)]; const ir=R2(iw[0],iw[1]);
  const cx=c.x+(ir[0]-c.x)*c.f, cy=c.y+(ir[1]+70/z-c.y)*c.f;
  const toS=(p)=>[500+z*(p[0]-cx), 400+z*(p[1]-cy)];
  document.getElementById('camg').setAttribute('transform',`translate(500 400) scale(${z.toFixed(4)}) translate(${(-cx).toFixed(3)} ${(-cy).toFixed(3)})`);
  document.getElementById('rotg').setAttribute('transform',`rotate(${(rot/D).toFixed(3)})`);
  // Erde (orthografisch, dreht sich)
  const e17=ease(pr(t,S['b17'],2.6)); const base=10+3*t; const dl=((-123-base+540)%360+360)%360-180; const l0=base+dl*e17; const p0=25-50*e17;
  const sp0=Math.sin(p0*D), cp0=Math.cos(p0*D);
  function proj(lon,lat){ const L=(lon-l0)*D, P=lat*D; const cp=Math.cos(P), sp=Math.sin(P), cl_=Math.cos(L);
    let x=cp*Math.sin(L), y=-(cp0*sp-sp0*cp*cl_); const cc=sp0*sp+cp0*cp*cl_;
    if(cc<0){const n=Math.hypot(x,y)||1; x/=n; y/=n;} return [x*300,y*300,cc]; }
  let d='';
  for(let ri=0;ri<PAN.land.length;ri++){ const ring=PAN.land[ri]; if(p0>-10&&PAN.ant.includes(ri)) continue; let vis=false, s='';
    for(let i=0;i<ring.length;i++){ const q=proj(ring[i][0],ring[i][1]); if(q[2]>=0) vis=true; s+=(i?'L':'M')+q[0].toFixed(1)+' '+q[1].toFixed(1); }
    if(vis) d+=s+'Z'; }
  document.getElementById('land').setAttribute('d',d);
  // Bahn, Atmosphäre, Spuren
  const OR=document.getElementById('orbit'); OR.setAttribute('r',r.toFixed(2)); OR.setAttribute('opacity',(0.8*win(t,S['b3']-0.2,tG,0.4,0.4)).toFixed(3));
  document.getElementById('atmo').setAttribute('opacity',(0.55*pr(t,S['b12@Luft']-0.4,0.5)).toFixed(3));
  function trailD(t0,t1,n){ let s=''; for(let i=0;i<=n;i++){const tt=t0+(t1-t0)*i/n; const p=phiAt(tt), rr=rAt(tt); s+=(i?'L':'M')+(rr*Math.sin(p)).toFixed(2)+' '+(-rr*Math.cos(p)).toFixed(2);} return s; }
  const TR=document.getElementById('trail'); const tro=win(t,S['b10']+0.4,S['b12'],0.2,0.4);
  TR.setAttribute('opacity',tro.toFixed(3)); if(tro>0) TR.setAttribute('d',trailD(S['b10']+0.5,Math.min(t,S['b11']+0.2),90));
  const DT=document.getElementById('dtrail'); const dto=win(t,tG+0.3,S['b18@Reste']+0.6,0.3,0.5);
  DT.setAttribute('opacity',dto.toFixed(3)); if(dto>0) DT.setAttribute('d',trailD(Math.max(tG,t-2.2),Math.min(t,tV+0.4),40));
  // ISS (Screen-Ebene)
  const si=toS(ir); const k=0.3*Math.pow(z,0.62)*(1+0.04*Math.sin(t*2.1));
  const issA=(phi+rot)/D;
  const ISS=document.getElementById('iss');
  const gone=pr(t,tV+0.35,0.6);
  ISS.setAttribute('transform',`translate(${si[0].toFixed(2)} ${si[1].toFixed(2)}) rotate(${issA.toFixed(2)}) scale(${(k*(1-0.5*gone)).toFixed(4)})`);
  ISS.setAttribute('opacity',(1-gone).toFixed(3));
  document.getElementById('field').setAttribute('opacity',(0.95*win(t,S['b1@Fußballfeld']-0.25,S['b2']+0.2,0.3,0.3)).toFixed(3));
  { const g=document.getElementById('ghost'); const w5=win(t,S['b5@fällt']-0.1,S['b6'],0.2,0.2); const u=((t-S['b5@fällt'])*0.9%1+1)%1;
    g.setAttribute('transform',`translate(0 ${(u*240).toFixed(1)})`); g.setAttribute('opacity',(w5*(1-u)).toFixed(3)); }
  document.getElementById('fallv').setAttribute('opacity',Math.max(win(t,S['b4@Erdanziehung']-0.1,S['b6'],0.3,0.3),win(t,S['b9'],S['b10'],0.3,0.3)).toFixed(3));
  document.getElementById('fwdv').setAttribute('opacity',Math.max(win(t,S['b6@seitwärts']-0.1,S['b8'],0.3,0.3),win(t,S['b9'],S['b10'],0.3,0.3)).toFixed(3));
  { const T_=document.getElementById('tang'); const w=win(t,S['b8@krümmt']-0.2,S['b10'],0.4,0.3); T_.setAttribute('opacity',(0.9*w).toFixed(3)); T_.setAttribute('stroke-width',(4/k).toFixed(2)); }
  document.getElementById('rglow').setAttribute('opacity',(win(t,tV-0.3,S['b18@Reste']+0.2,0.3,0.4)*(0.85+0.15*Math.sin(t*25))).toFixed(3));
  { const wa=win(t,S['b12@Luft']-0.2,S['b14'],0.3,0.3);
    [...document.querySelectorAll('.air')].forEach((e,i)=>{ const u=((t*0.9+i/16)%1); e.setAttribute('cx',(520-1040*u).toFixed(1)); e.setAttribute('cy',(((i*61)%260)-130).toFixed(1)); e.setAttribute('opacity',(wa*Math.sin(Math.PI*u)).toFixed(3)); }); }
  // Versorgungs-Raumschiff + Triebwerk
  { const sup=document.getElementById('supply'); sup.setAttribute('opacity',win(t,S['b14']-0.3,S['b16'],0.3,0.4).toFixed(3));
    const sx=-300*(1-ease(pr(t,S['b14']-0.3,0.7))); sup.setAttribute("transform",`translate(${sx.toFixed(1)} 0) scale(1.6)`);
    const fl=win(t,S['b14@zünden'],S['b15@steigt']+0.7,0.1,0.3); const f=sup.querySelector('.flame'); f.setAttribute('opacity',fl.toFixed(3)); f.setAttribute('transform',`translate(-12 35) scale(${(1+0.25*Math.sin(t*31)).toFixed(3)} 1) translate(12 -35)`); }
  { const de=document.getElementById('deorb'); de.setAttribute('opacity',win(t,S['b17@Raumschiff']-0.4,tV+0.4,0.3,0.4).toFixed(3));
    const dx=-420*(1-ease(pr(t,S['b17@Raumschiff']-0.4,0.8))); de.setAttribute("transform",`translate(${dx.toFixed(1)} 0) scale(1.7)`);
    const fl=win(t,tG,tV,0.1,0.3); const f=de.querySelector('.flame'); f.setAttribute('opacity',fl.toFixed(3)); f.setAttribute('transform',`translate(-12 35) scale(${(1+0.25*Math.sin(t*29)).toFixed(3)} 1) translate(12 -35)`); }
  // Astronauten-Einschub
  { const ac=document.getElementById('astrocard'); const w=win(t,S['b11']-0.1,S['b12'],0.3,0.3); ac.style.opacity=w.toFixed(3); ac.style.transform=`scale(${(0.85+0.15*ease(pr(t,S['b11']-0.1,0.4))).toFixed(3)})`;
    document.getElementById('astro').setAttribute('transform',`translate(${(170+30*Math.sin(t*1.3)).toFixed(1)} ${(120+14*Math.cos(t*1.7)).toFixed(1)}) rotate(${(14*Math.sin(t*0.9)).toFixed(1)})`);
    document.getElementById('apen').setAttribute('transform',`translate(${(290+12*Math.cos(t*1.1)).toFixed(1)} ${(90+18*Math.sin(t*1.4)).toFixed(1)}) rotate(${(t*60%360).toFixed(1)})`); }
  { const ib=document.getElementById('issbar'); ib.style.transform=`scaleX(${ease(pr(t,S['b7@dreißigmal']-0.1,0.7)).toFixed(3)})`; }
  // Trümmer + Zielgebiet
  const nw=proj(-123.4,-48.9); const nr=R2(nw[0],nw[1]); const ns=toS(nr);
  const NE=document.getElementById('nemo'); NE.setAttribute('opacity',pr(t,S['b18@Reste']-0.1,0.4).toFixed(3)); NE.setAttribute('transform',`translate(${ns[0].toFixed(1)} ${ns[1].toFixed(1)}) scale(${(1+0.08*Math.sin(t*4)).toFixed(3)})`);
  { const tf=tV+0.35; const p0_=toS(R2(300*Math.sin(phiAt(tf)),-300*Math.cos(phiAt(tf))));
    [...document.querySelectorAll('.frag')].forEach((e,i)=>{ const u=ease(pr(t,tf+i*0.05,1.6)); const sp=1-pr(t,S['b18@Reste']+1.2,0.6);
      const ox=((i*37)%60-30)*(1-u)*1.6, oy=((i*23)%50-25)*(1-u);
      const x=p0_[0]+(ns[0]-p0_[0])*u+ox+((i*13)%24-12)*u, y=p0_[1]+(ns[1]-p0_[1])*u+oy+((i*7)%20-10)*u;
      e.setAttribute('x',x.toFixed(1)); e.setAttribute('y',y.toFixed(1)); e.setAttribute('opacity',(t>tf+i*0.05?sp*(1-0.4*u):0).toFixed(3)); }); }
  // Headline nach dem Hook ausblenden (dyn_ws überschreibt die Opacity)
  { const H_=document.getElementById('head'); H_.style.opacity=(+H_.style.opacity||0)*(1-pr(t,S['b3']-0.3,0.35)); }
 }
