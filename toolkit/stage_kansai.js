 // ---- Kansai-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const sm=u=>u*u*(3-2*u);
  const $=id=>document.getElementById(id);
  function mkcam(list){ return list.map(k=>({t:TS(k[0],k[1]),x:k[2],y:k[3],z:k[4]})); }
  function camAt(ks,tt){ if(tt<=ks[0].t) return ks[0]; for(let i=0;i<ks.length-1;i++){const k0=ks[i],k1=ks[i+1]; if(tt>=k0.t&&tt<k1.t){const e=sm((tt-k0.t)/Math.max(1e-6,k1.t-k0.t));
      return {x:k0.x+(k1.x-k0.x)*e,y:k0.y+(k1.y-k0.y)*e,z:Math.exp(Math.log(k0.z)+(Math.log(k1.z)-Math.log(k0.z))*e)};}} return ks[ks.length-1]; }
  if(!window._KS){ window._KS=mkcam(PAN.cam); window._MKS=mkcam(PAN.mcam); }
  // ---- Map-Ebene ----
  const tMapIn=TS('k2',-0.35), tMapOut=TS('k2@aufgeschüttet',0.0);
  const mA=pr(t,tMapIn,0.35)*(1-pr(t,tMapOut,0.45));
  $('msvg').style.opacity=mA.toFixed(3);
  if(mA>0){
   const m=camAt(window._MKS,t);
   $('mcam').setAttribute('transform',`translate(500 400) scale(${m.z.toFixed(4)}) translate(${(-m.x).toFixed(3)} ${(-m.y).toFixed(3)})`);
   const z=m.z;
   $('osk').setAttribute('r',(7/z).toFixed(3));
   const os=$('osaka'); os.setAttribute('font-size',(24/z).toFixed(3)); os.setAttribute('dx',(12/z).toFixed(3)); os.setAttribute('dy',(-10/z).toFixed(3));
   $('japan').setAttribute('opacity',(0.85*(1-pr(t,TS('k2@Japan',0.2),0.5))).toFixed(3));
   const kx=$('kix'); kx.setAttribute('font-size',(26/z).toFixed(3)); kx.setAttribute('dx',(-22/z).toFixed(3)); kx.setAttribute('dy',(34/z).toFixed(3)); kx.setAttribute('opacity',pr(t,TS('k2@Kansai',-0.1),0.3).toFixed(3));
   const rg=$('mring'); const rp=(t*1.6)%1; rg.setAttribute('r',((18+40*rp)/z).toFixed(3)); rg.setAttribute('opacity',((1-rp)*pr(t,TS('k2@Kansai',-0.1),0.3)).toFixed(3));
  }
  // ---- Querschnitt ----
  $('wsvg').style.opacity=(1-mA).toFixed(3);
  const c=camAt(window._KS,t); const z=c.z*(1+0.012*Math.sin(t*0.8)); const dx=5*Math.sin(t*0.6)/z;
  $('camg').setAttribute('transform',`translate(500 400) scale(${z.toFixed(4)}) translate(${(-c.x-dx).toFixed(2)} ${(-c.y).toFixed(2)})`);
  // Senkung s(t)
  const tBuild0=TS('k2@aufgeschüttet',0.1), tBuild1=TS('k3@Schlamm',-0.1);
  let s=0;
  if(t<tMapOut) s=132+5*pr(t,0,3.0);
  else {
   s=22*sm(pr(t,TS('k4@presst'),TS('k5@sackt')-TS('k4@presst')));
   const u5=pr(t,TS('k5@sackt',-0.05),0.6); s+=33*(1-Math.pow(1-u5,3))+3*Math.sin(Math.PI*u5)*(u5<1?1:0);
   const t6a=TS('k6@Baubeginn',-0.1), t6b=TS('k6@ersten',0.6); const u6=pr(t,t6a,t6b-t6a);
   const F=(1-Math.exp(-4*u6))/(1-Math.exp(-4)); s+=82*F;
   window._yr=1987+Math.round(38*u6);
   for(const [a,o] of [['k10@fünf',0.3],['k10@fünf',0.9],['k10@Jahr',0.2]]){ const u=pr(t,TS(a,o),0.25); s+=2*ease(u); }
  }
  const yr=$('yr'); if(yr) yr.textContent=(t<TS('k6@Baubeginn',-0.1)?1987:window._yr||1987);
  const yr2=$('yr2'); if(yr2){ let y=2026; if(t>=TS('k10@fünf',0.9)) y=2027; if(t>=TS('k10@Jahr',0.2)) y=2028; yr2.textContent=y; }
  // Füllstand (Bauphase)
  let fill=123; if(t>=tMapOut-0.5) fill=480-(480-123)*sm(pr(t,tBuild0,tBuild1-tBuild0));
  $('fillrect').setAttribute('y',(fill).toFixed(2));
  $('topstuff').setAttribute('opacity',(fill<126?1:0)*(t<tMapOut?1:pr(t,tBuild1-0.1,0.3)));
  $('isl').setAttribute('transform',`translate(0 ${s.toFixed(2)})`);
  // Gelände-Pfade (Kompression unter der Insel)
  const w=x=>{ if(x>=-40&&x<=1040) return 1; const d=x<-40?(-40-x):(x-1040); return d>=260?0:1-sm(d/260); };
  const X0=-2200, X1=3200, STEP=40;
  const line=(fy)=>{ let p=''; for(let x=X0;x<=X1;x+=STEP){ p+=(p?'L':'M')+x+' '+fy(x).toFixed(1); } return p; };
  const lineR=(fy)=>{ let p=''; for(let x=X1;x>=X0;x-=STEP){ p+='L'+x+' '+fy(x).toFixed(1); } return p; };
  const mt=x=>480+s*w(x), mb=x=>700+0.25*s*w(x);
  const wy=x=>300+3.5*Math.sin(x*0.02+t*2.2)+2*Math.sin(x*0.051-t*1.7);
  $('water').setAttribute('d',line(wy)+lineR(x=>Math.max(mt(x),482)+2)+'Z');
  $('wavel').setAttribute('d',line(wy));
  $('mud').setAttribute('d',line(mt)+lineR(mb)+'Z');
  document.querySelectorAll('.deep').forEach(e=>{ const k=+e.dataset.k; const yk=x=>700+k*100+0.25*s*w(x)*(1-k/10), yk1=x=>700+(k+1)*100+0.25*s*w(x)*(1-(k+1)/10);
    e.setAttribute('d',line(yk)+lineR(yk1)+'Z'); });
  // Tropfen im Schlamm
  const tDropIn=TS('k3@voller',-0.1), tSq=TS('k4@presst',-0.1);
  document.querySelectorAll('.drop').forEach((e,i)=>{
   const [x0,f,dir]=PAN.drops[i];
   const under=x0>-40&&x0<1040;
   let x=x0, y=mt(x0)+f*(mb(x0)-mt(x0)), o=pr(t,tDropIn+i*0.02,0.2);
   if(under && i%3!==0){ const u=ease(pr(t,tSq+i*0.025,1.3)); const tx=dir<0?-330:1330; x=x0+(tx-x0)*u; y=y+(470-y)*Math.pow(u,0.7); o*=1-pr(u,0.75,0.25); }
   else o*=1-pr(t,TS('k6'),0.4);
   const pop=pr(t,tDropIn+i*0.02,0.25); const r=7*(pop<1?0.4+0.6*pop+0.3*Math.sin(Math.PI*pop):1);
   e.setAttribute('cx',x.toFixed(1)); e.setAttribute('cy',y.toFixed(1)); e.setAttribute('r',r.toFixed(2)); e.setAttribute('opacity',o.toFixed(3));
  });
  // tiefe Tropfen (langsam)
  document.querySelectorAll('.ddrop').forEach((e,i)=>{
   const [x0,y0]=PAN.ddrops[i]; const t0=TS('k9@tief',-0.2)+i*0.04;
   const o=win(t,t0,TS('k10',0.4),0.3,0.4); const y=y0-14*pr(t,t0,4.0)+0.25*s;
   e.setAttribute('cx',x0.toFixed(1)); e.setAttribute('cy',y.toFixed(1)); e.setAttribute('opacity',(o*(0.85+0.15*Math.sin(t*3+i))).toFixed(3));
  });
  // Gewichtspfeile (Hook + Pressen)
  { const o=Math.max(t<tMapOut?1-pr(t,TS('k2',-0.4),0.3):0, win(t,TS('k4@Gewicht',-0.1),TS('k5@ab',0.5),0.3,0.3));
    const bob=6*Math.abs(Math.sin(t*4)); $('warr').setAttribute('opacity',o.toFixed(3)); $('warr').setAttribute('transform',`translate(0 ${(s+28+bob).toFixed(1)})`); }
  // Ursprungslinie + Maßpfeil
  { const o=win(t,TS('k6@Baubeginn',-0.1),TS('k9@sehr',0),0.3,0.3);
    $('origtop').setAttribute('opacity',o.toFixed(3));
    const od=win(t,TS('k6@Baubeginn',-0.1),TS('k8',0),0.3,0.3); $('dim').setAttribute('opacity',od.toFixed(3));
    const yb=123+s; $('dimline').setAttribute('y2',(yb-10).toFixed(1)); $('dimhead').setAttribute('d',`M848 ${(yb-16).toFixed(1)} L860 ${yb.toFixed(1)} L872 ${(yb-16).toFixed(1)} Z`); }
  // Haus mit 4 Stockwerken
  { const o=win(t,TS('k7@Haus',-0.15),TS('k8@eingeplant',0),0.2,0.3); $('house').setAttribute('opacity',o.toFixed(3));
    const keys=[['k7@Haus',-0.1],['k7@vier',-0.05],['k7@vier',0.2],['k7@Stockwerken',0.15]];
    document.querySelectorAll('.floor').forEach((g,k)=>{ const p=pr(t,TS(keys[k][0],keys[k][1]),0.22); const sc=p<1?0.3+0.7*p+0.2*Math.sin(Math.PI*p):1;
      g.setAttribute('opacity',p>0?1:0); g.setAttribute('transform',`translate(725 ${(123-34.25*k).toFixed(1)}) scale(${sc.toFixed(3)}) translate(-725 ${(-(123-34.25*k)).toFixed(1)})`); }); }
  // Eingeplant: Geister-Umriss + Soll-Linie
  { const o=win(t,TS('k8@eingeplant',-0.2),TS('k9@tief',0),0.3,0.4);
    $('ghost').setAttribute('opacity',o.toFixed(3)); $('gband').setAttribute('opacity',(0.35*win(t,TS('k8@extra',-0.1),TS('k9@tief',0),0.3,0.4)).toFixed(3));
    $('sollline').setAttribute('opacity',win(t,TS('k8@höher',-0.05),TS('k9@tief',0),0.3,0.4).toFixed(3)); }
  // Schiff + Schüttgut
  { const o=win(t,tMapOut-0.1,tBuild1-0.2,0.3,0.4); const sx=1450-800*ease(pr(t,tMapOut-0.2,1.0))+(t>tBuild1-0.9?700*ease(pr(t,tBuild1-0.9,0.8)):0);
    const sh=$('ship'); sh.setAttribute('opacity',o.toFixed(3)); sh.setAttribute('transform',`translate(${sx.toFixed(1)} ${(292+2*Math.sin(t*3)).toFixed(1)}) rotate(${(1.5*Math.sin(t*2.4)).toFixed(2)})`);
    const dumping=o>0.5&&fill>300&&t<tBuild1-0.9;
    document.querySelectorAll('.grain').forEach((g,j)=>{ const ph=((t*1.7)+j/30)%1; const gx=sx-40+((j*37)%70); const gy=320+(Math.max(fill,330)-320)*ph*ph;
      g.setAttribute('cx',gx.toFixed(1)); g.setAttribute('cy',gy.toFixed(1)); g.setAttribute('opacity',dumping?(ph<0.9?1:0):0); }); }
  // Flugzeug rollt
  { const px=280+60*Math.sin(t*0.35); $('plane').setAttribute('transform',`translate(${px.toFixed(1)} 112)`); }
  // Terminal: Fundament sinkt, Säule anheben, Stahlplatte
  { const d=6*ease(pr(t,TS('k11@Terminal',0.2),TS('k11@schief',0.3)-TS('k11@Terminal',0.2)));
    const L=d*ease(pr(t,TS('k11@heben',0.1),0.7));
    const ang=Math.atan((d-L)/132)*180/Math.PI;
    $('footR').setAttribute('transform',`translate(0 ${d.toFixed(2)})`);
    $('term').setAttribute('transform',`rotate(${ang.toFixed(3)} 490 123)`);
    const jo=win(t,TS('k11@heben',-0.25),TS('k11@darunter',0.1),0.2,0.3);
    const j=$('jack'); j.setAttribute('opacity',jo.toFixed(3)); const jr=j.querySelector('rect');
    const colB=123+(d-L)*(128/132); jr.setAttribute('x','603'); jr.setAttribute('y',(colB).toFixed(2)); jr.setAttribute('height',Math.max(0,123+d-colB).toFixed(2));
    jr.setAttribute('width','8'); jr.setAttribute('transform','');
    const pu=ease(pr(t,TS('k11@Stahlplatten',-0.1),0.6)); const pl=$('plate');
    pl.setAttribute('height',(pu>0?Math.max(0.01,d-0.2):0).toFixed(2)); pl.setAttribute('y','123'); pl.setAttribute('x',(611+70*(1-pu)).toFixed(1)); pl.setAttribute('opacity',pu>0?1:0); }
  // Schutzmauer wächst, Sturmwellen
  { const h=12+12*ease(pr(t,TS('k12@immer',-0.05),0.35))+12*ease(pr(t,TS('k12@wieder',0.0),0.35));
    for(const id of ['wallR','wallL']){ const e=$(id); e.setAttribute('y',(123-h).toFixed(2)); e.setAttribute('height',h.toFixed(2)); }
    const waves=[[TS('k12@Sturmwellen',-0.3),78],[TS('k12@erhöht',-0.2),62]];
    let A=0, xc=1200; for(const [t0,amp] of waves){ const u=pr(t,t0,0.75); if(u>0&&u<1){ xc=1010-185*u; A=amp*Math.sin(Math.PI*Math.min(1,0.2+u*0.85)); } }
    const bw=$('bigwave');
    if(A>0.5){ const xa=Math.max(806,xc-170), xb=xc+170; let p=`M${xa} 301`; for(let x=xa;x<=xb;x+=6){ const y=300-A*Math.exp(-Math.pow((x-xc)/55,2)); p+='L'+x+' '+y.toFixed(1); } p+=`L${xb} 301Z`; bw.setAttribute('d',p); bw.setAttribute('opacity','1'); $('bigwavel').setAttribute('d',p.replace(/L[\d.]+ 301Z$/,'').replace(/^M[\d.]+ 301L/,'M')); $('bigwavel').setAttribute('opacity','1'); }
    else { bw.setAttribute('opacity','0'); $('bigwavel').setAttribute('opacity','0'); }
    const hitT=[TS('k12@Sturmwellen',0.25),TS('k12@erhöht',0.35)]; const wallTop=123+s-h;
    document.querySelectorAll('.spx').forEach((e,k)=>{ const t0=hitT[k%2]; const u=pr(t,t0,0.55); const big=k%2===0;
      const vx=(-1.6+((k*53)%10)/10*2.2)*70, vy=-(big?110:50)-((k*31)%7)*12;
      const x=812+vx*u, y=(big?123+s-10:123+s-18)+vy*u+160*u*u;
      e.setAttribute('cx',x.toFixed(1)); e.setAttribute('cy',y.toFixed(1)); e.setAttribute('r',(big?5:3.5)); e.setAttribute('opacity',(u>0&&u<1?1-u*u:0).toFixed(3)); }); }
  // Headline nach dem Hook ausblenden (dyn_ws überschreibt die Opacity)
  { const H_=$('head'); H_.style.opacity=(+H_.style.opacity||0)*(1-pr(t,S['k2']-0.3,0.35)); }
 }
