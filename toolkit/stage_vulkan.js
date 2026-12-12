 // ---- Supervulkan-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const sm=u=>u*u*(3-2*u);
  const $=id=>document.getElementById(id);
  function mkcam(list){ return list.map(k=>({t:TS(k[0],k[1]),x:k[2],y:k[3],z:k[4]})); }
  function camAt(ks,tt){ if(tt<=ks[0].t) return ks[0]; for(let i=0;i<ks.length-1;i++){const k0=ks[i],k1=ks[i+1]; if(tt>=k0.t&&tt<k1.t){const e=sm((tt-k0.t)/Math.max(1e-6,k1.t-k0.t));
      return {x:k0.x+(k1.x-k0.x)*e,y:k0.y+(k1.y-k0.y)*e,z:Math.exp(Math.log(k0.z)+(Math.log(k1.z)-Math.log(k0.z))*e)};}} return ks[ks.length-1]; }
  if(!window._KS){ window._KS=mkcam(PAN.cam); window._MKS=mkcam(PAN.mcam); }
  // ---- Karten-Ebene ----
  const mA=Math.max(pr(t,TS('v3',-0.35),0.35)*(1-pr(t,TS('v4',-0.25),0.4)), pr(t,TS('v14',-0.35),0.35));
  $('msvg').style.opacity=mA.toFixed(3);
  if(mA>0){
   const m=camAt(window._MKS,t); const z=m.z;
   $('mcam').setAttribute('transform',`translate(500 400) scale(${z.toFixed(4)}) translate(${(-m.x).toFixed(3)} ${(-m.y).toFixed(3)})`);
   $('nap').setAttribute('r',(7/z).toFixed(4));
   const nl=$('napl'); nl.setAttribute('font-size',(26/z).toFixed(4)); nl.setAttribute('dx',(12/z).toFixed(4)); nl.setAttribute('dy',(-12/z).toFixed(4));
   const pl=$('pozl'); pl.setAttribute('font-size',(26/z).toFixed(4)); pl.setAttribute('dx',(-16/z).toFixed(4)); pl.setAttribute('dy',(36/z).toFixed(4));
   pl.setAttribute('opacity',(pr(t,TS('v3@eingestürzter',0),0.3)*(t<TS('v14',-1)?1:pr(t,TS('v15@Notfallplan',0.2),0.3))).toFixed(3));
   $('ital').setAttribute('opacity',(0.85*(1-pr(t,TS('v3@Neapel',0.2),0.4))).toFixed(3));
   $('ital').setAttribute('font-size',(30/Math.min(z,2.2)).toFixed(3));
   $('rusl').setAttribute('font-size',(30/z).toFixed(3)); $('rusl').setAttribute('opacity',(0.85*win(t,TS('v14@Russland',-0.2),TS('v15@Ausbruch',0),0.3,0.3)).toFixed(3));
   $('kost').setAttribute('opacity',win(t,TS('v14@Russland',-0.1),TS('v15@Ausbruch',0),0.3,0.3).toFixed(3));
   const cr=$('cring'); const cu=pr(t,TS('v3@riesiger',0),0.5); cr.setAttribute('opacity',(cu*(t<TS('v14',-1)?1:0)).toFixed(3));
   cr.setAttribute('stroke-dashoffset',(-t*30).toFixed(1));
   document.querySelectorAll('.cd').forEach((c,i)=>{ const p=pr(t,TS('v3@ganze',-0.1)+i*0.012,0.25); c.setAttribute('r',(7/z*(p<1?0.4+0.6*p+0.4*Math.sin(Math.PI*p):1)).toFixed(4)); c.setAttribute('opacity',(p*(t<TS('v14',-1)?1:0)).toFixed(3)); });
   // Asche
   document.querySelectorAll('.ash').forEach((a,i)=>{ const u=i/33; const t0=TS('v14@Asche',-0.2)+u*1.1; const p=pr(t,t0,0.35);
     a.setAttribute('opacity',(0.5*p*(1-pr(t,TS('v15@Ausbruch',-0.2),0.4))).toFixed(3)); });
   $('vsrc').setAttribute('opacity',win(t,TS('v14',-0.2),TS('v15@Notfallplan',0),0.3,0.3).toFixed(3)); $('vsrc').setAttribute('r',(6/z*(1+0.25*Math.sin(t*8))).toFixed(4));
   // Rote Zone + Menschen
   const rz=pr(t,TS('v15@Notfallplan',-0.1),0.4); $('rzone').setAttribute('opacity',rz.toFixed(3));
   const tGo=TS('v15@Menschen',-0.1);
   document.querySelectorAll('.pp').forEach((e,i)=>{ const [x0,y0,a]=PAN.ppl[i]; const pin=pr(t,TS('v15@Notfallplan',0.1)+i*0.01,0.2);
     const u=ease(pr(t,tGo+i*0.012,1.0)); const R=7*PAN.km*u; const x=x0+R*Math.cos(a), y=y0+R*Math.sin(a);
     e.setAttribute('cx',x.toFixed(3)); e.setAttribute('cy',y.toFixed(3)); e.setAttribute('r',(6/z).toFixed(4)); e.setAttribute('opacity',pin.toFixed(3)); });
  }
  // ---- Querschnitt ----
  $('wsvg').style.opacity=(1-mA).toFixed(3);
  // Hebung U(t)
  let U=30+25*sm(pr(t,0,TS('v3',-0.3)));
  U+=25*sm(pr(t,TS('v5@drückt',-0.1),TS('v5@Topfdeckel',0.2)-TS('v5@drückt',-0.1)));      // -> 80
  const tRw=TS('v6@2005',-0.1), tRw1=TS('v6@2005',0.5), tUp=TS('v6@eineinhalb',-0.4), tUp1=TS('v6@gehoben',0.4);
  if(t>=tRw){ U-=40*sm(pr(t,tRw,tRw1-tRw)); U+=55*sm(pr(t,tUp-1.0,tUp1-tUp+1.0)); }                              // 80 -> 40 -> 95
  for(const [a,o] of [['v7@ein',0],['v7@Zentimeter',0.1],['v7@dazu',0.15]]) U+=3*ease(pr(t,TS(a,o),0.2));          // -> 104
  { const a=TS('v12@oft',-0.1), b=TS('v12@gesenkt',0.3); const u=pr(t,a,b-a); U+=-30*Math.sin(Math.PI*Math.min(1,u*1.5))*(u<0.67?1:0)+ (u>=0.67?0:0); }
  window._U=U;
  const bump=x=>Math.exp(-Math.pow((x-500)/270,2));
  const land=x=>x<690?0:(x>730?1:sm((x-690)/40));
  const g=x=>300+40*land(x)-U*bump(x);
  // Beben-Shake
  let sh=0; sh+=6*win(t,TS('v8@Erde',-0.1),TS('v8@bebt',0.6),0.05,0.4); sh+=12*win(t,TS('v9@stärkste',0),TS('v9@Jahren',0.2),0.05,0.4);
  const shx=sh*Math.sin(t*71), shy=sh*0.6*Math.sin(t*53+1);
  const c=camAt(window._KS,t); const z=c.z*(1+0.012*Math.sin(t*0.8));
  $('camg').setAttribute('transform',`translate(${(500+shx).toFixed(2)} ${(400+shy).toFixed(2)}) scale(${z.toFixed(4)}) translate(${(-c.x).toFixed(2)} ${(-c.y).toFixed(2)})`);
  const X0=-1800, X1=2800, STEP=20;
  const line=(fy)=>{ let p=''; for(let x=X0;x<=X1;x+=STEP){ p+=(p?'L':'M')+x+' '+fy(x).toFixed(1); } return p; };
  const lineR=(fy)=>{ let p=''; for(let x=X1;x>=X0;x-=STEP){ p+='L'+x+' '+fy(x).toFixed(1); } return p; };
  const dep=(y0,f)=>x=>y0-U*f*bump(x);
  $('deep').setAttribute('d',line(dep(540,0.15))+`L${X1} 2400L${X0} 2400Z`);
  $('hyd').setAttribute('d',line(dep(440,0.6))+lineR(dep(540,0.15))+'Z');
  $('hydst').setAttribute('d',line(dep(440,0.6))+lineR(dep(540,0.15))+'Z');
  $('crust').setAttribute('d',line(g)+lineR(dep(440,0.6))+'Z');
  const sy=x=>300+2.5*Math.sin(x*0.03+t*2.2);
  $('sea').setAttribute('d',`M700 ${sy(700).toFixed(1)}`+(()=>{let p='';for(let x=700;x<=X1;x+=STEP)p+='L'+x+' '+sy(x).toFixed(1);return p;})()+(()=>{let p='';for(let x=X1;x>=700;x-=STEP)p+='L'+x+' '+(g(x)+1).toFixed(1);return p;})()+'Z');
  $('seal').setAttribute('d',`M700 ${sy(700).toFixed(1)}`+(()=>{let p='';for(let x=700;x<=X1;x+=STEP)p+='L'+x+' '+sy(x).toFixed(1);return p;})());
  $('surf').setAttribute('d',line(g));
  $('fL').setAttribute('d',`M60 ${g(60).toFixed(1)} Q120 ${(520-U*0.3*bump(150)).toFixed(1)} 270 ${(700-U*0.1).toFixed(1)}`);
  $('fR').setAttribute('d',`M940 ${g(940).toFixed(1)} Q880 ${(520-U*0.3*bump(850)).toFixed(1)} 730 ${(700-U*0.1).toFixed(1)}`);
  // Magma
  const pulse=1+0.04*Math.sin(t*3)+0.08*win(t,TS('v10',0),TS('v11',0),0.2,0.3)*Math.sin(t*10);
  $('magma').setAttribute('transform',`translate(500 ${(730-U*0.1).toFixed(1)}) scale(${pulse.toFixed(3)}) translate(-500 -730)`);
  $('mglow').setAttribute('opacity',(0.7+0.3*Math.sin(t*2.3)).toFixed(3)); $('mglow').setAttribute('cy',(730-U*0.1).toFixed(1));
  $('maglab').setAttribute('opacity',win(t,TS('v4@Magma',-0.2),TS('v6',0),0.3,0.3).toFixed(3)); $('maglab').setAttribute('y',(742-U*0.1).toFixed(1));
  // Gasblasen
  const gOn=Math.max(0.5*(1-pr(t,TS('v3',-0.3),0.3)), pr(t,TS('v4@Gase',-0.2),0.3));
  document.querySelectorAll('.gb').forEach((e,i)=>{ const [x0,ph,sp]=PAN.gas[i]; const u=((t*0.45*sp)+ph)%1; const y=(665-U*0.1)+((520-U*0.3)-(665-U*0.1))*u; const x=x0+8*Math.sin(t*3+i);
    e.setAttribute('cx',x.toFixed(1)); e.setAttribute('cy',y.toFixed(1)); e.setAttribute('r',(5+5*u).toFixed(2)); e.setAttribute('opacity',(gOn*Math.sin(Math.PI*u)).toFixed(3)); });
  // Dampf
  const stOn=Math.max(0.6*(1-pr(t,TS('v3',-0.3),0.3)), pr(t,TS('v4@Dampf',-0.3),0.5)*(1-pr(t,TS('v6',0),0.5)*0.4));
  $('hydst').setAttribute('opacity',(0.75*stOn).toFixed(3));
  document.querySelectorAll('.st').forEach((e,i)=>{ const [x0,y0]=PAN.steam[i]; const p=pr(t,TS('v4@Dampf',-0.3)+i*0.04,0.3); const o=Math.max(stOn*(t<TS('v4',0)?1:p),0);
    const yy=y0-U*0.6*bump(x0)*0.8+4*Math.sin(t*2+i); const sc=0.8+0.25*Math.sin(t*1.7+i*1.3);
    e.setAttribute('cx',(x0+6*Math.sin(t+i)).toFixed(1)); e.setAttribute('cy',yy.toFixed(1)); e.setAttribute('rx',(22*sc).toFixed(1)); e.setAttribute('ry',(12*sc).toFixed(1)); e.setAttribute('opacity',o.toFixed(3)); });
  // Druckpfeile
  { const o=Math.max(1-pr(t,TS('v3',-0.4),0.3), win(t,TS('v5@drückt',-0.1),TS('v6',0),0.25,0.3)); $('parr').setAttribute('opacity',o.toFixed(3));
    document.querySelectorAll('.pa').forEach((e,i)=>{ const x=+e.dataset.x; const bob=8*Math.abs(Math.sin(t*4+i)); e.setAttribute('transform',`translate(${x} ${(dep(440,0.6)(x)-6-bob).toFixed(1)})`); }); }
  // Häuser auf der Oberfläche
  const place=(e,x)=>{ const y=g(x); const sl=(g(x+6)-g(x-6))/12; e.setAttribute('transform',`translate(${x} ${y.toFixed(2)}) rotate(${(Math.atan(sl)*180/Math.PI*0.5+(sh?0.4*sh*Math.sin(t*40+x):0)).toFixed(2)})`); };
  document.querySelectorAll('.hs').forEach(e=>place(e,+e.dataset.x));
  place($('mainh'),520);
  { const yp=g(700); $('pier').setAttribute('transform',`translate(700 ${yp.toFixed(2)})`);
    const by=sy(760)-yp; $('boat').setAttribute('transform',`translate(70 ${(by+2).toFixed(1)}) rotate(${(2*Math.sin(t*2.4)).toFixed(2)})`); }
  // Originalniveau 2005 + Maßpfeil
  { const o=win(t,TS('v6@Pozzuoli',-0.1),TS('v8',0),0.3,0.3); const y0=300-40*bump(520);
    $('orig').setAttribute('y1',y0.toFixed(1)); $('orig').setAttribute('y2',y0.toFixed(1)); $('orig').setAttribute('opacity',o.toFixed(3));
    const yb=g(640); $('dim').setAttribute('opacity',o.toFixed(3)); const dl=$('dimline'); dl.setAttribute('x1','640'); dl.setAttribute('x2','640'); dl.setAttribute('y1',y0.toFixed(1)); dl.setAttribute('y2',(yb+12).toFixed(1));
    $('dimhead').setAttribute('d',`M628 ${(yb+16).toFixed(1)} L640 ${yb.toFixed(1)} L652 ${(yb+16).toFixed(1)} Z`); }
  const yr=$('yr'); if(yr) yr.textContent=String(2005+Math.round(21*pr(t,tUp-1.0,tUp1-tUp+1.0)));
  // Risse im Gestein
  { const crk=[[230,380,[[0,0],[14,22],[4,40],[20,62],[10,84]]],[760,370,[[0,0],[-12,24],[2,46],[-14,70]]],[420,470,[[0,0],[18,14],[10,34],[28,50]]],[610,470,[[0,0],[-16,18],[-6,38],[-22,56]]],[330,560,[[0,0],[12,20],[-2,40]]],[690,560,[[0,0],[-10,22],[6,40]]]];
    const o=win(t,TS('v8@reißt',-0.1),TS('v10',0),0.1,0.4);
    document.querySelectorAll('.crk').forEach((e,i)=>{ const [x0,y0,pts]=crk[i]; const yy=y0-U*0.6*bump(x0); e.setAttribute('d','M'+pts.map(p=>`${x0+p[0]} ${(yy+p[1]).toFixed(1)}`).join(' L'));
      e.setAttribute('stroke-dashoffset',(1-ease(pr(t,TS('v8@reißt',-0.05)+i*0.08,0.35))).toFixed(3)); e.setAttribute('opacity',o.toFixed(3)); }); }
  { const p=pr(t,TS('v9@Beben',-0.1),0.4), p2=pr(t,TS('v9@vierzig',0),0.4); const o=1-pr(t,TS('v12',0),0.4);
    $('hcrack').setAttribute('stroke-dashoffset',(1-p).toFixed(3)); $('hcrack2').setAttribute('stroke-dashoffset',(1-p2).toFixed(3)); $('hcrack').setAttribute('opacity',o); $('hcrack2').setAttribute('opacity',o); }
  // Headline nach dem Hook ausblenden (dyn_ws überschreibt die Opacity)
  { const H_=$('head'); H_.style.opacity=(+H_.style.opacity||0)*(1-pr(t,S['v3']-0.3,0.35)); }
 }
