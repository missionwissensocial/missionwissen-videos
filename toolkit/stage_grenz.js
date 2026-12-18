 // ---- Grenznutzen-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const sm=u=>{u=cl(u,0,1);return u*u*(3-2*u);};
  const $=id=>document.getElementById(id); const Q=s=>document.querySelectorAll(s);
  const {OX,OY,XW,YH}=PAN;
  const U=m=>Math.log(1+Math.max(0,m)/1000);
  // Skala Xmax(t): log-Interpolation zwischen Keyframes
  if(!window._XK){ window._XK=PAN.XK.map(k=>({t:TS(k[0],k[1]),v:k[2]})); window._DK=PAN.DK.map(k=>({t:TS(k[0],k[1]),v:k[2]})); }
  const XK=window._XK; let Xm=XK[0].v;
  for(let i=0;i<XK.length-1;i++){ const a=XK[i],b=XK[i+1]; if(t>=a.t&&t<b.t){ Xm=Math.exp(Math.log(a.v)+(Math.log(b.v)-Math.log(a.v))*sm((t-a.t)/Math.max(1e-6,b.t-a.t))); break;} if(t>=b.t) Xm=b.v; }
  const Ym=U(Xm)*1.07;
  const X=m=>OX+XW*m/Xm, Y=u=>OY-YH*u/Ym;
  // gezeichnete Strecke der Kurve
  let mD;
  const tHide0=TS('g2',-0.1), tDraw0=TS('g4@Nötigste',-0.3), tFull=TS('g8@heraus',-0.3);
  if(t<tHide0) mD=Xm; else if(t<tFull){ mD=1; for(const k of window._DK){ const u=sm(pr(t,k.t-0.15,0.55)); if(u>0) mD=mD+(k.v-mD)*u; } } else mD=Xm;
  const copa=(t<tHide0)?1:(t<tDraw0?1-pr(t,tHide0,0.3):1);
  const N=360; let cp='', ap='';
  for(let i=0;i<=N;i++){ const s=i/N; const m=mD*Math.pow(s,3); const x=X(m), y=Y(U(m)); cp+=(i?'L':'M')+x.toFixed(1)+' '+y.toFixed(1); }
  ap=cp+`L${X(mD).toFixed(1)} ${OY}L${OX} ${OY}Z`;
  const showC=!(t>=tHide0+0.3&&t<tDraw0);
  $('curve').setAttribute('d',showC?cp:'M0 0'); $('curvehl').setAttribute('d',showC?cp:'M0 0'); $('carea').setAttribute('d',showC?ap:'M0 0');
  $('curve').setAttribute('opacity',copa); $('curvehl').setAttribute('opacity',0.55*copa); $('carea').setAttribute('opacity',copa);
  // Achsen hervorheben
  $('xglow').setAttribute('opacity',(0.22*win(t,TS('g2@waagerechten',-0.1),TS('g3',0),0.3,0.3)).toFixed(3));
  $('yglow').setAttribute('opacity',(0.22*win(t,TS('g3@vertikalen',-0.1),TS('g4',0),0.3,0.3)).toFixed(3));
  // Ticks (4 Teilstriche, deutsches Zahlformat)
  const fmt=v=>{ if(v>=1e12) return (v/1e12).toLocaleString('de-DE',{maximumFractionDigits:1})+' BIO.'; if(v>=1e9) return (v/1e9).toLocaleString('de-DE',{maximumFractionDigits:0})+' MRD.'; if(v>=1e6) return (v/1e6).toLocaleString('de-DE',{maximumFractionDigits:1})+' MIO.'; return Math.round(v).toLocaleString('de-DE')+' €'; };
  const nice=v=>{ const p=Math.pow(10,Math.floor(Math.log10(v))); const f=v/p; return (f<1.5?1:f<3?2:f<7?5:10)*p; };
  const step=nice(Xm/4.2);
  Q('.tk').forEach((g,i)=>{ const v=step*(i+1); const x=X(v); const on=x<=OX+XW+5; g.setAttribute('transform',`translate(${(x).toFixed(1)} 0)`); g.setAttribute('opacity',on?1:0); g.querySelector('text').textContent=fmt(v); });
  // Lupen-Phase: Diagramm abblenden
  const tL0=TS('g12',-0.2), tL1=TS('g16',-0.3);
  const lensA=win(t,tL0,tL1,0.45,0.45);
  $('chart').setAttribute('opacity',(1-0.9*lensA).toFixed(3));
  // Stufen + Icons
  const tStepOut=TS('g8@heraus',-0.4);
  PAN.STEPS.forEach((s,i)=>{ const [m0,m1,a]=s; const p=pr(t,TS(a,-0.15),0.35); const o=p*(1-pr(t,tStepOut,0.4));
    const x0=X(m0), x1=X(m1), y0=Y(U(m0)), y1=Y(U(m1)); const r=document.querySelector(`.stp[data-i="${i}"]`);
    const hh=(y0-y1)*sm(p); r.setAttribute('x',(x0+1.5).toFixed(1)); r.setAttribute('width',Math.max(0,x1-x0-3).toFixed(1)); r.setAttribute('y',(y0-hh).toFixed(1)); r.setAttribute('height',Math.max(0,hh).toFixed(1)); r.setAttribute('opacity',o.toFixed(3));
    const ic=document.querySelector(`.sic[data-i="${i}"]`); const wv=x1-x0; const vis=sm(cl((wv-26)/20,0,1));
    const sc=p<1?0.4+0.6*p+0.25*Math.sin(Math.PI*p):1;
    ic.style.left=(40+(x0+x1)/2-29).toFixed(1)+'px'; ic.style.top=(440+y1-78).toFixed(1)+'px'; ic.style.opacity=(o*vis).toFixed(3); ic.style.transform=`scale(${(sc*(0.8+0.2*vis)).toFixed(3)})`; });
  // Münze
  let mc=null; const co=$('coin');
  if(t<tHide0) { const ph=(t*0.32)%1; mc=Xm*Math.pow(ph,2.2); }
  else if(t>=tDraw0 && t<TS('g7@zusätzliche',-0.2)) mc=mD;
  else if(t>=TS('g7@zusätzliche',-0.2) && t<tStepOut){ const u=sm(pr(t,TS('g7@zusätzliche',-0.2),TS('g7@erfüllt',0.3)-TS('g7@zusätzliche',-0.2))); mc=Math.exp(Math.log(2000)+(Math.log(4.3e5)-Math.log(2000))*u); }
  else if(t>=TS('g16',0.8)) { const ph=((t-TS('g16',0.8))*0.18)%1; mc=Xm*(0.02+0.9*ph); }
  if(mc!==null){ const x=X(mc), y=Y(U(mc)); co.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(8*Math.sin(t*3)).toFixed(1)})`); co.setAttribute('opacity',(t<tHide0?copa:1)*(1-lensA)); }
  else co.setAttribute('opacity',(t<tHide0+0.3?1-pr(t,tHide0,0.3):0));
  // Tangente = Grenznutzen
  { const o=win(t,TS('g7@abnehmenden',-0.2),tStepOut,0.3,0.3); $('tang').setAttribute('opacity',o.toFixed(3));
    if(o>0&&mc!==null){ const d=mc*0.02+1; const x=X(mc), y=Y(U(mc)); const sx=(X(mc+d)-x), sy=(Y(U(mc+d))-y); const L=Math.hypot(sx,sy)||1; const ux=sx/L, uy=sy/L; const R=120;
      $('tl').setAttribute('x1',(x-ux*R).toFixed(1)); $('tl').setAttribute('y1',(y-uy*R).toFixed(1)); $('tl').setAttribute('x2',(x+ux*R).toFixed(1)); $('tl').setAttribute('y2',(y+uy*R).toFixed(1));
      $('tt').setAttribute('x',(x+40).toFixed(1)); $('tt').setAttribute('y',(y+64).toFixed(1)); } }
  // Marker
  Q('.mk2').forEach((g,i)=>{ const [m,a]=PAN.MARK[i]; const p=pr(t,TS(a,-0.2),0.35); const o=p*(1-pr(t,tL0,0.3))*(t<TS('g16',0)?1:0);
    const x=X(m), y=Y(U(m)); g.setAttribute('opacity',o.toFixed(3));
    g.querySelector('.ml').setAttribute('x1',x.toFixed(1)); g.querySelector('.ml').setAttribute('x2',x.toFixed(1)); g.querySelector('.ml').setAttribute('y2',y.toFixed(1));
    const d=g.querySelector('.md'); d.setAttribute('cx',x.toFixed(1)); d.setAttribute('cy',y.toFixed(1)); d.setAttribute('r',(13*(p<1?0.5+0.5*p+0.3*Math.sin(Math.PI*p):1)).toFixed(1));
    const tx=g.querySelector('.mt'), bx=g.querySelector('.mb'); const ly=y+52+i*0; let lx=Math.min(OX+XW-80,Math.max(OX+130,x));
    const showL=(i===PAN.MARK.length-1)||!PAN.MARK.slice(i+1).some(mm=>pr(t,TS(mm[1],-0.2),0.35)>0.5);
    tx.setAttribute('x',lx.toFixed(1)); tx.setAttribute('y',(ly+26).toFixed(1)); tx.setAttribute('opacity',showL?1:0);
    const w=tx.textContent.length*13+28; bx.setAttribute('x',(lx-w/2).toFixed(1)); bx.setAttribute('y',(ly).toFixed(1)); bx.setAttribute('width',w); bx.setAttribute('opacity',showL?1:0); });
  // Flach-Band
  { const o=win(t,TS('g11@waagerecht',-0.4),tL0,0.4,0.3); const fb=$('flatband'); const x0=X(Xm*0.06); fb.setAttribute('x',x0.toFixed(1)); fb.setAttribute('width',(OX+XW+20-x0).toFixed(1)); fb.setAttribute('y',(Y(U(Xm))-40).toFixed(1)); fb.setAttribute('height','90'); fb.setAttribute('opacity',o.toFixed(3)); }
  // ---- Lupen ----
  { const KY=34; // px pro Nutzen-Einheit (gleich für beide Lupen)
    const lensDef=[['lensA',270,1000,0,1.2e7,TS('g13@Geldsorgen',-0.9)],['lensB',730,1e9,0.998e9,1.010e9,TS('g14@Prozent',-0.5)]];
    for(const [id,cx,m0,lo,hi,tm] of lensDef){ const g=$(id); g.setAttribute('opacity',lensA.toFixed(3)); if(lensA<=0) continue;
      const x0=cx-200, y0=150, h=500; const bx=x0+40, bw=320, by=y0+h-90; const base=by-60;
      const LX=m=>bx+bw*(m-lo)/(hi-lo), LY=m=>base-KY*(U(m)-U(m0));
      let p=''; for(let i=0;i<=200;i++){ const m=lo+(hi-lo)*Math.pow(i/200,id==='lensA'?3:1); p+=(i?'L':'M')+LX(m).toFixed(1)+' '+Math.max(y0+70,LY(m)).toFixed(1); }
      g.querySelector('.lc').setAttribute('d',p);
      const pb=sm(pr(t,TS('g12@10',-0.1),0.6)); const xa=LX(m0), xb=LX(m0+1e7);
      const bar=g.querySelector('.lbar'); bar.setAttribute('x',xa.toFixed(1)); bar.setAttribute('width',((xb-xa)*pb).toFixed(1)); g.querySelector('.lbt').setAttribute('opacity',pb.toFixed(3));
      const u=sm(pr(t,tm,1.1)); const m=m0+1e7*u; const dx=LX(m), dy=LY(m);
      const d=g.querySelector('.ldot'); d.setAttribute('cx',dx.toFixed(1)); d.setAttribute('cy',dy.toFixed(1));
      const ya=LY(m0), yb=LY(m0+1e7); const ao=u>0.05?1:0; const ax=Math.min(x0+380,xb+22);
      if(Math.abs(ya-yb)>30){ g.querySelector('.larr').setAttribute('d',`M${ax} ${ya}V${(ya+(yb-ya)*u+14).toFixed(1)}`); g.querySelector('.larh').setAttribute('d',`M${ax-13} ${(ya+(yb-ya)*u+20).toFixed(1)}l13 -22l13 22z`); g.querySelector('.larr').setAttribute('opacity',ao); g.querySelector('.larh').setAttribute('opacity',ao); }
      const rs=g.querySelector('.lres'); rs.textContent=id==='lensA'?'NUTZEN ⬆⬆⬆':'NUTZEN ≈ +0'; rs.setAttribute('x',cx); rs.setAttribute('x',id==='lensA'?cx+40:cx); rs.setAttribute('y',(id==='lensA'?y0+250:ya-30).toFixed(1)); rs.setAttribute('opacity',pr(t,tm+0.7,0.3).toFixed(3)); } }
  // Gemälde (Milliardär)
  { const p=pr(t,TS('g14@Gemälde',-0.15),0.35); const o=p*(1-pr(t,tL1,0.3)); const sc=p<1?0.3+0.7*p+0.25*Math.sin(Math.PI*p):1;
    $('paint').setAttribute('opacity',o.toFixed(3)); $('paint').setAttribute('transform',`translate(730 330) scale(${sc.toFixed(3)}) rotate(${(-4+2*Math.sin(t*2)).toFixed(2)})`); }
  // Headline nach dem Hook ausblenden
  { const H_=$('head'); H_.style.opacity=(+H_.style.opacity||0)*(1-pr(t,S['g2']-0.3,0.35)); }
 }
