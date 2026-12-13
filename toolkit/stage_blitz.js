 // ---- Blitz-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi||0.3)*(1-pr(tt,b,fo||0.3));
  const sm=u=>u*u*(3-2*u);
  const $=id=>document.getElementById(id);
  const tL=TS('b17@Landung',-0.3);
  const PLY=tt=>590*sm(pr(tt,tL,1.3));
  const ply=PLY(t);
  // Kamera
  if(!window._KC) window._KC=PAN.cam.map(k=>({t:TS(k[0],k[1]),x:k[2],y:k[3],z:k[4],f:k[5]}));
  const K=window._KC; let cx,cy,cz;
  const ev=(k)=>k.f?k.y+ply:k.y;
  if(t<=K[0].t){cx=K[0].x;cy=ev(K[0]);cz=K[0].z;} else if(t>=K[K.length-1].t){const k=K[K.length-1];cx=k.x;cy=ev(k);cz=k.z;}
  else for(let i=0;i<K.length-1;i++){const a=K[i],b=K[i+1]; if(t>=a.t&&t<b.t){const e=sm((t-a.t)/Math.max(1e-6,b.t-a.t)); cx=a.x+(b.x-a.x)*e; cy=ev(a)+(ev(b)-ev(a))*e; cz=Math.exp(Math.log(a.z)+(Math.log(b.z)-Math.log(a.z))*e); break;}}
  cx+=8*Math.sin(t*0.7); cy+=6*Math.sin(t*0.9);
  const strikes=[[0,-0.5],[TS('b1@getroffen',-0.1),0],[TS('b5@Nase',-0.05),0],[TS('b14@hellen',0),0]];
  let shx=0,shy=0; for(const [t0] of strikes.slice(1)){ if(t>t0&&t<t0+0.5){const a=Math.exp(-(t-t0)*9)*12; shx+=a*Math.sin(t*93); shy+=a*Math.cos(t*71);} }
  $('camg').setAttribute('transform',`translate(${(500+shx).toFixed(2)} ${(400+shy).toFixed(2)}) scale(${cz.toFixed(4)}) translate(${(-cx).toFixed(2)} ${(-cy).toFixed(2)})`);
  // Flugzeug: leichtes Schaukeln + Landung
  const bob=(1-pr(t,tL,0.6))*(5*Math.sin(t*2.1));
  $('plane').setAttribute('transform',`translate(0 ${(ply+bob).toFixed(2)}) rotate(${((1-pr(t,tL,1.3))*0.6*Math.sin(t*1.3)).toFixed(3)})`);
  // Himmel / Wetter
  const day=pr(t,tL,1.0); $('skyd').setAttribute('opacity',day.toFixed(3)); $('ground').setAttribute('opacity',day.toFixed(3));
  document.querySelectorAll('.cld').forEach(c=>{const v=+c.dataset.v; let x=((+c.dataset.x-260*v*t)%3600+3600)%3600-1800; c.setAttribute('transform',`translate(${x.toFixed(1)} ${c.dataset.y})`); c.style.opacity=(1-day)*1;});
  document.querySelectorAll('.rd').forEach(r=>{const x=((+r.dataset.x-420*t)%2800+2800)%2800-1400+cx; const y=((+r.dataset.y+1300*t)%1800+1800)%1800-900+cy; r.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)})`); r.style.opacity=0.55*(1-day);});
  // Blitze
  const flick=(tt,t0,d)=>{ if(tt<t0||tt>t0+d) return 0; const u=(tt-t0)/d; return (1-u)*(0.55+0.45*Math.sign(Math.sin((tt-t0)*70)));};
  const bIn=Math.max(t<0.45?1-0.4*pr(t,0.2,0.25):0, flick(t,TS('b1@getroffen',-0.1),0.55), flick(t,TS('b5@Nase',-0.05),0.6));
  $('boltIn').setAttribute('opacity',bIn.toFixed(3)); $('hitN').setAttribute('opacity',(bIn*0.9).toFixed(3));
  const tH=TS('b11@Heck',-0.05), tW=TS('b11@Flügelspitze',-0.05);
  const o1=flick(t,tH,0.6), o2=flick(t,tW,0.6);
  $('boltOut1').setAttribute('opacity',o1.toFixed(3)); $('hitT').setAttribute('opacity',(o1*0.9).toFixed(3));
  $('boltOut2').setAttribute('opacity',o2.toFixed(3)); $('hitW').setAttribute('opacity',(o2*0.9).toFixed(3));
  // Strom auf der Hülle
  const cur=Math.max(win(t,TS('b10',-0.1),TS('b11@Flügelspitze',0.6),0.25,0.3), win(t,TS('b1@getroffen',0),TS('b2',0.3),0.2,0.3), win(t,TS('b5@Nase',0.1),TS('b6',0.2),0.2,0.3));
  const off=(-(t*0.9)%1).toFixed(3);
  for(const id of ['cTop','cBot']){ $(id).setAttribute('opacity',cur.toFixed(3)); $(id).setAttribute('stroke-dashoffset',off); }
  $('cWing').setAttribute('opacity',win(t,TS('b11@Flügelspitze',-0.5),TS('b12',0),0.2,0.3).toFixed(3)); $('cWing').setAttribute('stroke-dashoffset',(-(t*1.4)%1).toFixed(3));
  $('skinGlow').setAttribute('opacity',(0.9*Math.max(win(t,TS('b7@Metall',-0.15),TS('b8@Kohlefaser',0),0.25,0.3), win(t,TS('b10',0),TS('b11',0),0.3,0.3))).toFixed(3));
  // Innenraum
  const ins=win(t,TS('b2',-0.1),TS('b15',0),0.35,0.4); $('inside').setAttribute('opacity',ins.toFixed(3)); $('wins').setAttribute('opacity',(1-ins).toFixed(3));
  $('youlab').setAttribute('opacity',Math.max(win(t,TS('b2@dir',-0.3),TS('b4',0),0.25,0.3),win(t,TS('b12',0),TS('b13',0.4),0.25,0.3)).toFixed(3));
  const tk=TS('b14@Knall',-0.05); $('cup').setAttribute('transform',t>tk&&t<tk+0.6?`translate(0 ${(-4*Math.exp(-(t-tk)*6)*Math.abs(Math.sin((t-tk)*30))).toFixed(2)})`:'');
  $('meshr').setAttribute('opacity',(0.85*win(t,TS('b8@Kohlefaser',0),TS('b9@leichter',0),0.4,0.3)).toFixed(3));
  $('block').setAttribute('opacity',win(t,TS('b9@Luft',-0.2),TS('b10',0),0.25,0.25).toFixed(3));
  $('cage').setAttribute('opacity',(0.9*win(t,TS('b12@Käfig',-0.2),TS('b14',0.2),0.4,0.3)).toFixed(3));
  // Lichtblitz + Knall
  const tf=TS('b14@hellen',0); $('flash').setAttribute('opacity',(t>tf?0.85*Math.exp(-(t-tf)*5):0).toFixed(3));
  if(t>tf&&t<tf+0.5){ $('boltIn').setAttribute('opacity',flick(t,tf,0.5).toFixed(3)); $('hitN').setAttribute('opacity',(0.9*flick(t,tf,0.5)).toFixed(3)); }
  const kn=win(t,tk,TS('b15',-0.05),0.12,0.25); $('knall').setAttribute('opacity',kn.toFixed(3)); $('knall').setAttribute('transform',`translate(${0} ${0}) scale(${(1+0.25*(1-ease(pr(t,tk,0.25)))).toFixed(3)})`);
  // Tank
  const tko=win(t,TS('b15@Treibstoff',-0.2),TS('b17@Landung',0),0.35,0.3); $('tank').setAttribute('opacity',tko.toFixed(3));
  $('tankwall').setAttribute('opacity',win(t,TS('b16@gebaut',-0.2),TS('b17@Landung',0),0.3,0.3).toFixed(3));
  const tsp=TS('b16@Funke',-0.25);
  document.querySelectorAll('.spk').forEach((s,k)=>{ const ph=t-tsp-k*0.06; if(ph<0||ph>1.1||t>TS('b17',0)){s.setAttribute('opacity',0);return;}
    const u=ph/1.1; const a=-2.6+k*0.33; const r=150-95*Math.sin(Math.PI*Math.min(1,u*1.0));
    s.setAttribute('cx',(-120+r*Math.cos(a)).toFixed(1)); s.setAttribute('cy',(66+r*Math.sin(a)*0.7).toFixed(1)); s.setAttribute('opacity',(1-u).toFixed(2)); s.setAttribute('r',(7*(1-u)+2).toFixed(1)); });
  // Landung
  $('gear').setAttribute('opacity',pr(t,TS('b17',-0.2),0.4).toFixed(3));
  $('tech').setAttribute('opacity',pr(t,TS('b17@Techniker',-0.2),0.35).toFixed(3));
  $('burn').setAttribute('opacity',pr(t,TS('b17@Flugzeug',-0.2),0.35).toFixed(3));
 }
