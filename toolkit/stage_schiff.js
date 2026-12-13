 // ---- Schiff-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi||0.3)*(1-pr(tt,b,fo||0.3));
  const sm=u=>u*u*(3-2*u);
  const $=id=>document.getElementById(id);
  // Kamera
  if(!window._KC) window._KC=PAN.cam.map(k=>({t:TS(k[0],k[1]),x:k[2],y:k[3],z:k[4]}));
  const K=window._KC; let cx,cy,cz;
  if(t<=K[0].t){cx=K[0].x;cy=K[0].y;cz=K[0].z;} else if(t>=K[K.length-1].t){const k=K[K.length-1];cx=k.x;cy=k.y;cz=k.z;}
  else for(let i=0;i<K.length-1;i++){const a=K[i],b=K[i+1]; if(t>=a.t&&t<b.t){const e=sm((t-a.t)/Math.max(1e-6,b.t-a.t)); cx=a.x+(b.x-a.x)*e; cy=a.y+(b.y-a.y)*e; cz=Math.exp(Math.log(a.z)+(Math.log(b.z)-Math.log(a.z))*e); break;}}
  cx+=6*Math.sin(t*0.7)/cz; cy+=5*Math.sin(t*0.9)/cz;
  $('camg').setAttribute('transform',`translate(500 400) scale(${cz.toFixed(4)}) translate(${(-cx).toFixed(2)} ${(-cy).toFixed(2)})`);
  // Wasser
  const W=560/cz+60; let d=`M${(cx-W).toFixed(0)} 1000 `; let sd='';
  for(let i=0;i<=80;i++){const x=cx-W+2*W*i/80; const y=5*Math.sin(x*0.02+t*2.2)+3*Math.sin(x*0.007-t*1.3); d+=`L${x.toFixed(1)} ${y.toFixed(1)} `; sd+=(i?'L':'M')+`${x.toFixed(1)} ${y.toFixed(1)} `;}
  d+=`L${(cx+W).toFixed(0)} 1000 Z`; $('water').setAttribute('d',d); $('surf').setAttribute('d',sd);
  // Nagel
  const tE=TS('s1@sofort',-0.2), tB=TS('s1@unter',0.5);
  let ny, nr=0;
  if(t<tE){const u=pr(t,-0.6,tE+0.6); ny=(-300+300*u*u)/1.8;} else if(t<tB){ny=452*sm((t-tE)/(tB-tE));} else {ny=452;}
  if(t>tB-0.15) nr=78*ease(pr(t,tB-0.15,0.4));
  $('nail').setAttribute('transform',`translate(0 ${(ny-(nr>0?40*nr/78:0)).toFixed(1)}) rotate(${nr.toFixed(1)} 0 40)`);
  document.querySelectorAll('.bub').forEach((b,k)=>{const t0=tE+k*0.1; const ph=t-t0; if(ph<0||ph>1.4||t0>tB){b.setAttribute('opacity',0);return;}
    const ys=1.8*452*sm(Math.min(1,(t0-tE)/(tB-tE))); const y=ys-ph*260; if(y<0){b.setAttribute('opacity',0);return;}
    b.setAttribute('cx',(18*Math.sin(k*2+ph*6)+(k%2?14:-14)).toFixed(1)); b.setAttribute('cy',y.toFixed(1)); b.setAttribute('opacity',(0.9*(1-ph/1.4)).toFixed(2));});
  $('ncube').setAttribute('opacity',win(t,TS('s9',-0.1),TS('s11',0),0.3,0.3).toFixed(3));
  // Knete
  const k0=TS('s4',-0.2), kW=TS('s4@Wasser',0), kS=TS('s4@sinkt',0.5), r0=TS('s5',-0.05), r1=TS('s5@Schale',-0.15);
  let by;
  if(t<k0) by=-110; else if(t<kW){const u=(t-k0)/(kW-k0); by=-110+110*u*u;} else if(t<kS) by=842*sm((t-kW)/(kS-kW)); else if(t<r0) by=842; else by=842+(-180-842)*sm(pr(t,r0,r1-r0));
  const mo=pr(t,r1,0.3);
  $('ball').setAttribute('transform',`translate(0 ${by.toFixed(1)}) scale(${(1+1.4*mo).toFixed(3)} ${(1-0.6*mo).toFixed(3)})`); $('ball').setAttribute('opacity',(1-pr(t,r1+0.15,0.15)).toFixed(2));
  const bIn=r1+0.2; const tSw=TS('s5@schwimmt',-0.2);
  const coinT=TS('s7',0.1); const dd=20*ease(pr(t,coinT+0.3,0.6));
  let yb= t<tSw? -180+180*Math.min(1,Math.pow(pr(t,bIn,tSw-bIn),2)) : (6*Math.exp(-(t-tSw)*3)*Math.sin((t-tSw)*9)+3*Math.sin(t*2.2)+dd);
  $('bowl').setAttribute('opacity',pr(t,r1+0.1,0.15).toFixed(2)); $('bowl').setAttribute('transform',`translate(0 ${yb.toFixed(1)})`);
  $('coin').setAttribute('opacity',pr(t,coinT,0.2).toFixed(2)); $('coin').setAttribute('transform',`translate(0 ${(-160*(1-ease(pr(t,coinT,0.35)))).toFixed(1)})`);
  $('arrowsB').setAttribute('opacity',win(t,TS('s6@drückt',-0.3),TS('s8',-0.2),0.3,0.3).toFixed(2));
  const ag=1+0.6*ease(pr(t,coinT+0.4,0.6)); const pul=1+0.08*Math.sin(t*7);
  document.querySelectorAll('.arB').forEach(a=>{a.setAttribute('y1',(70+80*ag*pul).toFixed(1)); a.setAttribute('stroke-width',(10*ag).toFixed(1));});
  $('bowlsub').setAttribute('opacity',win(t,TS('s7',0),TS('s8',-0.2),0.3,0.3).toFixed(2)); $('bowlsub').setAttribute('transform',`scale(1 ${(1+dd/40).toFixed(3)})`);
  // Schiff
  const tL=TS('s14@Ladung',0); const sy=4*Math.sin(t*1.6)+42*ease(pr(t,tL+0.5,0.8));
  $('ship').setAttribute('transform',`translate(1400 ${sy.toFixed(1)})`);
  document.querySelectorAll('.cx').forEach((c,k)=>{const t0=tL-0.2+k*0.04; const u=ease(pr(t,t0,0.35)); c.setAttribute('opacity',pr(t,t0,0.05).toFixed(2)); c.setAttribute('transform',`translate(0 ${(-300*(1-u)).toFixed(1)})`);});
  $('xray').setAttribute('opacity',win(t,TS('s11@hohl',-0.4),TS('s12@Mengen',0.3),0.35,0.4).toFixed(2));
  $('sub').setAttribute('opacity',win(t,TS('s12@riesige',-0.2),TS('s15',0),0.35,0.4).toFixed(2));
  $('arrowsS').setAttribute('opacity',win(t,TS('s12@riesige',0.2),TS('s15',0),0.35,0.4).toFixed(2));
  document.querySelectorAll('.arS').forEach(a=>{a.setAttribute('y1',(260+30*Math.sin(t*6)).toFixed(1));});
  $('len').setAttribute('opacity',win(t,TS('s2@400',-0.4),TS('s3',0.3),0.3,0.3).toFixed(2));
  const c4=$('c400'); if(c4) c4.textContent=Math.round(400*ease(pr(t,TS('s2@400',-0.3),0.8)));
  // Waage
  const B_=$('bal'); const ph1=win(t,TS('s9',-0.1),TS('s11',-0.1),0.3,0.3), ph2=win(t,TS('s13',-0.1),TS('s14',0),0.3,0.3);
  if(B_){ B_.style.opacity=Math.max(ph1,ph2).toFixed(3);
   const ship_=t>TS('s12',0);
   $('lNail').setAttribute('opacity',ship_?0:1); $('rCube').setAttribute('opacity',ship_?0:1); $('lShip').setAttribute('opacity',ship_?1:0); $('rBlock').setAttribute('opacity',ship_?1:0);
   let ang; if(!ship_) ang=-12*ease(pr(t,TS('s9@weniger',-0.4),0.6)); else { const u=ease(pr(t,TS('s13@genauso',-0.6),0.9)); ang=-12*(1-u); $('rBlock').setAttribute('transform',`translate(0 110) scale(1 ${(0.15+0.85*u).toFixed(3)}) translate(0 -110)`); }
   $('beam').setAttribute('transform',`rotate(${ang.toFixed(2)})`);
   $('panL').setAttribute('transform',`translate(-230 0) rotate(${(-ang).toFixed(2)})`); $('panR').setAttribute('transform',`translate(230 0) rotate(${(-ang).toFixed(2)})`); }
 }
