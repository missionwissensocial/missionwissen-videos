 // ---- Nikolaus-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+o;
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const sm=u=>u*u*(3-2*u);
  const ks=PAN.cam.map(k=>({t:TS(k[0],k[1]),x:k[2],y:k[3],z:k[4]}));
  function cam(tt){ if(tt<=ks[0].t) return ks[0]; for(let i=0;i<ks.length-1;i++){const k0=ks[i],k1=ks[i+1]; if(tt>=k0.t&&tt<k1.t){const e=sm((tt-k0.t)/Math.max(1e-6,k1.t-k0.t));
      return {x:k0.x+(k1.x-k0.x)*e,y:k0.y+(k1.y-k0.y)*e,z:Math.exp(Math.log(k0.z)+(Math.log(k1.z)-Math.log(k0.z))*e)};}} return ks[ks.length-1]; }
  const nk=PAN.night.map(k=>({t:TS(k[0],k[1]),v:k[2]}));
  function nightAt(tt){ if(tt<=nk[0].t) return nk[0].v; for(let i=0;i<nk.length-1;i++){const k0=nk[i],k1=nk[i+1]; if(tt>=k0.t&&tt<k1.t) return k0.v+(k1.v-k0.v)*sm((tt-k0.t)/Math.max(1e-6,k1.t-k0.t));} return nk[nk.length-1].v; }
  const c=cam(t); const z=c.z*(1+0.015*Math.sin(t*0.8)); const dx=6*Math.sin(t*0.6)/z;
  document.getElementById('camg').setAttribute('transform',`translate(500 400) scale(${z.toFixed(4)}) translate(${(-c.x-dx).toFixed(2)} ${(-c.y).toFixed(2)})`);
  const n=nightAt(t);
  document.getElementById('sky').setAttribute('opacity',(0.92*n).toFixed(3));
  document.getElementById('stars').setAttribute('opacity',n.toFixed(3));
  document.getElementById('sun').setAttribute('opacity',(1-n).toFixed(3));
  document.getElementById('winA').setAttribute('fill',n>0.5?'#FFD27A':'#DDEFF7');
  // Myra-Pin wippt
  document.getElementById('pinB').setAttribute('transform',`translate(0 ${(-6*Math.abs(Math.sin(t*3))).toFixed(1)})`);
  // Feuer flackert
  document.getElementById('flame1').setAttribute('transform',`translate(3205 615) scale(${(1+0.08*Math.sin(t*13)).toFixed(3)} ${(1+0.14*Math.sin(t*9)).toFixed(3)}) translate(-3205 -615)`);
  // Nikolaus in Szene C: erscheint bei "heimlich", schleicht zum Fenster
  { const nc=document.getElementById('nikC'); const a=pr(t,S['n5@heimlich']-0.4,0.4); const x=2250+80*ease(pr(t,S['n5@heimlich']-0.3,1.0));
    nc.setAttribute('transform',`translate(${x.toFixed(1)} 620)`); nc.setAttribute('opacity',(a*(1-pr(t,S['n7'],0.4))).toFixed(3)); }
  // Goldbeutel: Wurf durchs Fenster in den Schuh
  { const B=document.getElementById('bag'); const t0=S['n5@warf']; const u=ease(pr(t,t0,1.2));
    const x0=2360,y0=420,x1=3135,y1=596; const x=x0+(x1-x0)*u, y=y0+(y1-y0)*u-260*Math.sin(Math.PI*u);
    B.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(u*540).toFixed(0)})`); B.setAttribute('opacity',(pr(t,t0-0.1,0.15)*(1-pr(t,S['n6@landet']+0.2,0.3))).toFixed(3));
    document.getElementById('shoeglow').setAttribute('opacity',(0.7*win(t,S['n6@landet']-0.1,S['n7']+0.5,0.3,0.4)*(0.8+0.2*Math.sin(t*8))).toFixed(3)); }
  // Familie: kleine Atembewegung
  document.getElementById('family').setAttribute('transform',`translate(0 ${(2*Math.sin(t*2)).toFixed(1)})`);
  // Nikolaus in Szene A: schleicht nachts zum Stiefel
  { const na=document.getElementById('nikA'); const w1=win(t,S['n7@heimlich']-0.6,S['n8'],0.3,0.4), w2=win(t,S['n9@Nacht']-0.3,S['n10']-0.2,0.3,0.4);
    let x=-200, o=0;
    if(w1>0){ x=-150+900*pr(t,S['n7@heimlich']-0.6,2.4); o=w1; }
    if(w2>0){ x=380+180*ease(pr(t,S['n9@Nacht']-0.3,1.4)); o=w2; }
    const bob=-6*Math.abs(Math.sin(t*6));
    na.setAttribute('transform',`translate(${x.toFixed(1)} ${(620+bob).toFixed(1)}) scale(.95)`); na.setAttribute('opacity',(0.9*o).toFixed(3)); }
  // Stiefel: wackelt, leuchtet beim Füllen, Geschenke poppen
  { const fill=S['n9@heimlich']; const gl=win(t,fill-0.2,S['n10']+0.3,0.3,0.5);
    document.getElementById('bglow').setAttribute('opacity',(0.55*gl*(0.8+0.2*Math.sin(t*9))).toFixed(3));
    const wob=Math.sin(t*2.2)*2+(gl>0?4*Math.sin(t*14)*gl:0);
    document.getElementById('boot').setAttribute('transform',`rotate(${wob.toFixed(2)})`);
    const keys=['n10@Nüsse','n10@Äpfel','n10@Süßes'];
    [...document.querySelectorAll('.gift')].forEach((g,i)=>{ const p=pr(t,S[keys[i]]-0.05,0.3); const k=p<1?0.3+0.7*p+0.25*Math.sin(Math.PI*p):1;
      g.setAttribute('opacity',p>0?1:0); g.setAttribute('transform',`translate(0 ${(-20*Math.sin(Math.PI*p)).toFixed(1)}) scale(${k.toFixed(3)})`); g.style.transformOrigin='0px -100px'; }); }
  // Kalender 5. -> 6.
  { const cn=document.getElementById('calnum'); const six=t>=S['n8@6']-0.05; cn.textContent=six?'6.':'5.';
    const cs=document.getElementById('calsub'); cs.textContent=t>=S['n8@Gedenktag']-0.1?'GEDENKTAG':(six?'TODESTAG (ÜBERLIEFERT)':'VORABEND'); }
  // Headline nach dem Hook ausblenden (dyn_ws überschreibt die Opacity)
  { const H_=document.getElementById('head'); H_.style.opacity=(+H_.style.opacity||0)*(1-pr(t,S['n2']-0.3,0.35)); }
 }
