 // ---- Spenden-Bühne ----
 { { const hf2=1-pr(t,S['b2']-0.3,0.35); const H2=document.getElementById('head'); H2.style.opacity=((+H2.style.opacity)||0)*hf2; document.getElementById('headbg').style.opacity=hf2; }
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const sm=u=>{u=cl(u,0,1);return u*u*(3-2*u);};
  const $=id=>document.getElementById(id); const Q=s=>document.querySelectorAll(s);
  const P_=PAN; const G0=P_.GROUND;
  if(!window._K){ const conv=L=>L.map(p=>[TS(p[0],p[1]),...p.slice(2)]); window._K={CAM:conv(P_.CAM),CRF:conv(P_.CRF),CRD:conv(P_.CRD),VF:conv(P_.VF),VD:conv(P_.VD),
     LF:P_.LOADF.map(p=>[TS(p[0],p[1]),TS(p[2],p[3])]),LD:P_.LOADD.map(p=>[TS(p[0],p[1]),TS(p[2],p[3])])}; }
  const K=window._K;
  const kf=(L,tt,logIdx)=>{ if(tt<=L[0][0]) return L[0].slice(1); for(let i=0;i<L.length-1;i++){const a=L[i],b=L[i+1]; if(tt>=a[0]&&tt<b[0]){const u=sm((tt-a[0])/Math.max(1e-6,b[0]-a[0])); return a.slice(1).map((v,j)=>j===logIdx?Math.exp(Math.log(v)+(Math.log(b[j+1])-Math.log(v))*u):v+(b[j+1]-v)*u);}} return L[L.length-1].slice(1); };
  const op=(id,v)=>{const e=$(id); if(e) e.setAttribute('opacity',cl(v,0,1).toFixed(3));};
  // Kamera
  const [cx,cy,sc]=kf(K.CAM,t,2); const drift=1+0.012*Math.sin(t*0.9);
  $('world').setAttribute('transform',`translate(500 400) scale(${(sc*drift).toFixed(4)}) translate(${(-cx).toFixed(2)} ${(-cy).toFixed(2)})`);
  op('cttl',1-pr(t,TS('b2',0.1),0.4));
  // Kisten
  for(const [id,L] of [['crF',K.CRF],['crD',K.CRD]]){ const [x,y,s,o]=kf(L,t); const e=$(id); e.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${s.toFixed(3)})`); e.setAttribute('opacity',o.toFixed(3)); }
  // Transporter
  for(const [id,L,LD] of [['vanF',K.VF,K.LF],['vanD',K.VD,K.LD]]){ const [x]=kf(L,t); const v=kf(L,t+0.05)[0]-kf(L,t-0.05)[0]; const bob=Math.abs(v)>0.5?1.5*Math.sin(t*30):0;
    const e=$(id); e.setAttribute('transform',`translate(${x.toFixed(1)} ${(G0+28+bob).toFixed(1)}) scale(${v<-0.5?-1:1} 1)`);
    let lo=0; for(const [a,b] of LD) lo=Math.max(lo,win(t,a,b,0.15,0.15)); e.querySelector('.vcr').setAttribute('opacity',lo.toFixed(3)); }
  // Herz-Puls an den Tafeln, wenn Transporter ankommt
  // Deckel
  const lid=(id,ws)=>{ let a=0; for(const [p,q] of ws) a=Math.max(a,win(t,p,q,0.2,0.3)); $(id).querySelector('.lid').setAttribute('transform',`rotate(${(-35*a).toFixed(1)} ${id==='binF'?55:P_.OX+55} ${G0-84})`); };
  lid('binF',[[TS('b7@unbrauchbar',0.1),TS('b9',0.4)]]); lid('binD',[[TS('b1@uns',0.2),TS('b1@Tonne',0.8)],[TS('b15@Tonne',0.1),TS('b16',0.2)]]);
  // b2 Waren + Mond
  { const o=win(t,TS('b2@Abend',-0.2),TS('b3',0.2),0.3,0.3); op('wares',o); op('moon',o);
    Q('#wares > g').forEach((g,i)=>{ const p=sm(pr(t,TS('b2@Brot',0.1+i*0.12),0.5)); const tx=(380-[208,250,276][i])*p, ty=(G0-40-470)*p; const s=1-0.35*p;
      const pop=pr(t,TS('b2@übrig',i*0.15),0.3); g.setAttribute('transform',`translate(${tx.toFixed(1)} ${ty.toFixed(1)})`); g.setAttribute('opacity',(pop*(1-pr(t,TS('b2@Brot',0.55+i*0.12),0.1))).toFixed(3)); }); }
  // Grundriss
  { op('plan',win(t,TS('b3',-0.1),TS('b5',0.4),0.3,0.3)); op('year',1-pr(t,TS('b3@400',-0.3),0.3)); op('lawdoc',1-pr(t,TS('b3@400',-0.4),0.3)); Q('#lawdoc .ll').forEach((l,k)=>l.setAttribute('stroke-dashoffset',(1-sm(pr(t,TS('b3',0.3+k*0.3),0.4))).toFixed(3)));
    {const pq=sm(pr(t,TS('b3@400',-0.2),0.8)); $('psq').setAttribute('stroke-dashoffset',(1-pq).toFixed(3)); $('psq').setAttribute('fill-opacity',pq.toFixed(3)); $('psq').setAttribute('stroke-opacity',pq>0?1:0);} op('psqT',pr(t,TS('b3@Quadratmetern',0),0.3));
    op('pdisc',pr(t,TS('b4',0),0.4)); op('psml',pr(t,TS('b4@kleine',-0.1),0.3)); }
  // Vertrag + Kalender
  { op('contract',win(t,TS('b5@Hilfsorganisation',-0.2),TS('b7',0),0.3,0.3)); $('sig').setAttribute('stroke-dashoffset',(1-sm(pr(t,TS('b5@Spendenvertrag',0),0.8))).toFixed(3));
    op('cal',win(t,TS('b6',0),TS('b7',0),0.3,0.3)); Q('#cal .cd').forEach((g,k)=>{ const on=t>=TS('b6@regelmäßig',k*0.18); g.querySelector('circle').setAttribute('fill',on?'#19C6B4':'#fff'); g.querySelector('text').setAttribute('fill',on?'#fff':'#0E8C7F'); }); }
  // Verbot
  { op('ban',win(t,TS('b7@verboten',-0.05),TS('b10',0),0.2,0.3));
    const bo=win(t,TS('b8',0),TS('b9',0.5),0.3,0.3); op('btlF',bo); const tilt=-110*sm(pr(t,TS('b8@Bleiche',-0.1),0.5));
    $('btlF').querySelector('.btl').setAttribute('transform',`rotate(${tilt.toFixed(1)} 0 -40)`);
    Q('#btlF .drop').forEach((d,k)=>{ const ph=((t-TS('b8@Bleiche',0.4))*1.6+k/8)%1; const on=t>TS('b8@Bleiche',0.4)&&t<TS('b9',0.3); d.setAttribute('cx',(-62-6*Math.sin(k)).toFixed(1)); d.setAttribute('cy',(-30+ph*70).toFixed(1)); d.setAttribute('opacity',on?(1-ph).toFixed(2):0); });
    const so=win(t,TS('b8@niemand',-0.3),TS('b9',0.2),0.3,0.3); op('seeker',so); op('skq',pr(t,TS('b8@Tonne',0),0.3));
    $('seeker').setAttribute('transform',`translate(${(-60+60*sm(pr(t,TS('b8@niemand',-0.3),0.8))).toFixed(1)} 0)`);
    op('coins',win(t,TS('b9@Geldstrafe',0),TS('b10',0),0.2,0.3));
    Q('#coins .coin').forEach((c,k)=>{ const p=sm(pr(t,TS('b9@Geldstrafe',0.05+k*0.08),0.7)); const x=300+(k-2.5)*30+ (k-2.5)*60*p, y=430-260*p+150*p*p; c.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)})`); }); }
  // Steuer
  { op('tax',win(t,TS('b10',0.1),TS('b11',0.3),0.3,0.3)); const h=250-110*sm(pr(t,TS('b10@weniger',-0.1),0.6)); $('taxb').setAttribute('y',(550-h).toFixed(1)); $('taxb').setAttribute('height',h.toFixed(1)); op('taxm',pr(t,TS('b10@weniger',0.1),0.3)); }
  // Pfeile
  { op('arrows',win(t,TS('b11',0.2),TS('b12',0),0.3,0.3)); $('arT').setAttribute('stroke-dashoffset',(1-sm(pr(t,TS('b11',0.2),0.7))).toFixed(3)); }
  // DE
  { op('contractD',win(t,TS('b12@Spendenvertrag',-0.3),TS('b13',0.2),0.3,0.3)); op('contractX',win(t,TS('b12@kein',0),TS('b13',0.2),0.2,0.3));
    op('btlD',0); op('nolaw',win(t,TS('b13@nicht',-0.1),TS('b14',0),0.3,0.3));
    op('freiw',win(t,TS('b14@freiwillig',-0.1),TS('b15',0),0.3,0.3));
    op('org',win(t,TS('b15@jeder',-0.1),TS('b15@Tonne',0.6),0.3,0.3)); Q('#orgI .oi').forEach((g,k)=>{ const p=pr(t,TS('b15@selbst',k*0.2),0.3); const s=p<1?0.3+0.7*p+0.3*Math.sin(Math.PI*p):1; g.setAttribute('opacity',p.toFixed(2)); g.setAttribute('transform',`translate(0 ${(-8*Math.sin(t*6+k)).toFixed(1)})`); }); }
  // Balken
  { op('bars',win(t,TS('b16',0.5),TS('b17',0.6),0.3,0.3)); const g=sm(pr(t,TS('b16@stiegen',-0.1),0.9)); const h=260+60*g; $('bar1').setAttribute('y',(-360-h).toFixed(1)); $('bar1').setAttribute('height',h.toFixed(1)); op('bar1t',g); }
  // Raster
  { op('grid',pr(t,TS('b17',0.6),0.4)); op('gbin',1-pr(t,TS('b18',-0.1),0.3)); op('gsm',win(t,TS('b17@nicht',-0.1),TS('b18',0),0.3,0.3));
    const t0=TS('b18',0); const hh=TS('b18@Hälfte',-0.2), hr=TS('b18@Haushalten',-0.1);
    Q('#grid .cell').forEach(c=>{ const k=+c.dataset.k, cat=c.dataset.cat; c.setAttribute('opacity',pr(t,t0-0.1+k*0.004,0.2).toFixed(2));
      let f='#fff', st='#C9CCD3';
      if(cat==='h'&&t>=hh+k*0.012){ f='rgba(123,63,228,.82)'; st='#7B3FE4'; }
      if(cat==='r'&&t>=hr+(k-52)*0.05){ f='rgba(25,198,180,.85)'; st='#0E8C7F'; }
      if(cat==='o'&&t>=hr+0.4){ f='#E4E6EB'; }
      c.setAttribute('fill',f); c.setAttribute('stroke',st);
      const pu=(cat==='h'&&t>TS('b19@meisten',-0.2))?1+0.08*Math.max(0,Math.sin((t-TS('b19@meisten',-0.2))*7-k*0.15)):1;
      c.setAttribute('transform',pu>1?`translate(${(+c.getAttribute('x')+21).toFixed(0)} ${(+c.getAttribute('y')+21).toFixed(0)}) scale(${pu.toFixed(3)}) translate(${(-(+c.getAttribute('x'))-21).toFixed(0)} ${(-(+c.getAttribute('y'))-21).toFixed(0)})`:''); }); }
 }
 { const R0=document.getElementById('robot'); const hk=t<S['b2']; R0.style.left=(hk?690:40)+'px'; R0.style.top=(hk?800:790)+'px'; }
