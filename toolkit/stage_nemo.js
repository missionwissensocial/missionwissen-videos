 // ---- Point-Nemo-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi||0.35)*(1-pr(tt,b,fo||0.35));
  const sm=u=>u*u*(3-2*u);
  const $=id=>document.getElementById(id);
  function mkcam(list){ return list.map(k=>({t:TS(k[0],k[1]),x:k[2],y:k[3],z:k[4]})); }
  function camAt(ks,tt){ if(tt<=ks[0].t) return ks[0]; for(let i=0;i<ks.length-1;i++){const k0=ks[i],k1=ks[i+1]; if(tt>=k0.t&&tt<k1.t){const e=sm((tt-k0.t)/Math.max(1e-6,k1.t-k0.t));
      return {x:k0.x+(k1.x-k0.x)*e,y:k0.y+(k1.y-k0.y)*e,z:Math.exp(Math.log(k0.z)+(Math.log(k1.z)-Math.log(k0.z))*e)};}} return ks[ks.length-1]; }
  if(!window._KW){ window._KW=mkcam(PAN.camw); window._KM=mkcam(PAN.camm); window._KT=mkcam(PAN.camt);
    window._PR=PAN.probe.map(k=>({t:TS(k[0],k[1]),d:k[2]})); }
  const setCam=(id,c,drift)=>{ const z=c.z*(1+(drift?0.012*Math.sin(t*0.8):0)); $(id).setAttribute('transform',`translate(500 400) scale(${z.toFixed(5)}) translate(${(-c.x).toFixed(2)} ${(-c.y).toFixed(2)})`); return z; };
  const ivs=(root,z)=>root.querySelectorAll('.iv').forEach(g=>{ if(g.dataset.fixed) return; g.setAttribute('transform',`translate(${g.dataset.x} ${g.dataset.y}) scale(${(1/z).toFixed(5)})`); });
  const place=(g,x,y,z,extra)=>g.setAttribute('transform',`translate(${x.toFixed(2)} ${y.toFixed(2)}) scale(${(1/z).toFixed(5)})${extra||''}`);
  // ---- Ebenen-Sichtbarkeit ----
  const oW=Math.max(1-pr(t,TS('n4',-0.3),0.4), win(t,TS('n13',-0.35),TS('n14',-0.2)), pr(t,TS('n15',-0.3),0.35));
  const oM=Math.max(win(t,TS('n4',-0.4),TS('n6@dir',0.1),0.4,0.35), win(t,TS('n11',-0.35),TS('n13',-0.35)));
  const oT=Math.max(win(t,TS('n6@dir',-0.15),TS('n11',-0.35)), win(t,TS('n14',-0.35),TS('n15',-0.3)));
  $('wsvg').style.opacity=oW.toFixed(3); $('msvg').style.opacity=oM.toFixed(3); $('tsvg').style.opacity=oT.toFixed(3);
  // ================= W =================
  if(oW>0){
   const c=camAt(window._KW,t); const z=setCam('camw',c,true); ivs($('camw'),z);
   const x0=c.x-700/z, x1=c.x+700/z; let p='',p2=''; const st=(x1-x0)/90;
   for(let i=0;i<=90;i++){ const x=x0+i*st, xs=(x-c.x)*z; const y=(5*Math.sin(xs*0.03+t*2.4)+3*Math.sin(xs*0.071-t*1.9))/z; p+=(i?'L':'M')+x.toFixed(2)+' '+y.toFixed(3); p2+=(i?'L':'M')+x.toFixed(2)+' '+(y+16/z+3*Math.sin(xs*0.05+t*1.3)/z).toFixed(3); }
   $('wwave').setAttribute('d',p); $('wwave2').setAttribute('d',p2);
   document.querySelectorAll('.wst').forEach((s,i)=>{ s.setAttribute('r',(1.6/z).toFixed(3)); s.setAttribute('opacity',(0.35+0.35*Math.sin(t*2+i)).toFixed(2)); });
   // Boot schaukelt
   const bt=$('boat'); const bob=3*Math.sin(t*2.1); place(bt,0,bob/z,z,` rotate(${(4*Math.sin(t*1.7)).toFixed(2)})`); bt.setAttribute('opacity',(1-pr(t,TS('n12'),0.1)).toFixed(2));
   // Land-Linie
   const lp=ease(pr(t,TS('n2@rund',-0.1),1.0)); const ll=$('landline'); ll.setAttribute('x2',(2688*lp).toFixed(1)); ll.setAttribute('y1',(-22/z).toFixed(2)); ll.setAttribute('y2',(-22/z).toFixed(2));
   ll.setAttribute('opacity',win(t,TS('n2@rund',-0.1),TS('n4',-0.3),0.2,0.3).toFixed(3));
   const isl=$('island'); isl.setAttribute('opacity',(pr(t,TS('n2@rund',0.6),0.3)*(1-pr(t,TS('n12'),0.1))).toFixed(3));
   { const u=pr(t,TS('n2@rund',0.6),0.3); place(isl,2688,0,z,` scale(${(u<1?0.4+0.6*u+0.25*Math.sin(Math.PI*u):1).toFixed(3)})`); }
   // ISS fliegt über das Boot
   { const td=TS('n3@dich',-0.15); const xi=t<td?450*(t-td):70*(t-td); const iw=$('issw');
     place(iw,xi,-400,z); iw.setAttribute('opacity',win(t,TS('n3',-0.4),TS('n4',-0.3),0.3,0.3).toFixed(3));
     const il=$('issline'); il.setAttribute('x2',xi.toFixed(1)); il.setAttribute('opacity',win(t,TS('n3@dich',-0.05),TS('n4',-0.3),0.25,0.3).toFixed(3)); }
   // Absturz: Frachter, Verglühen, Fragmente, Platsch
   { const t0=TS('n13',-0.35), tI=TS('n13@Sturz',0.25);
     const P=u=>[-330+180*u, -175+175*Math.pow(u,1.25)]; const U=tt=>cl((tt-t0)/(tI-t0),0,1);
     const tb=TS('n13@große',-0.1);
     const f=$('faller'); const [fx,fy]=P(U(Math.min(t,tb)));
     const fo=(t>=t0-0.05&&t<tb&&t<TS('n14'))?1:0; place(f,fx,fy,z,` rotate(28)`); f.setAttribute('opacity',fo);
     f.querySelector('.fglow').setAttribute('opacity',(0.4+0.6*pr(t,t0+0.2,0.6)).toFixed(2)); f.querySelector('.fglow').setAttribute('r',(45+35*pr(t,t0+0.2,0.6)+8*Math.sin(t*20)).toFixed(1));
     document.querySelectorAll('.frag').forEach((g,k)=>{ if(t>TS('n14',0.2)){g.setAttribute('opacity',0);return;}
       let x,y,o;
       if(k<3){ const dt=t-tb; if(dt<0){g.setAttribute('opacity',0);return;} const [bx,by]=P(U(t)); x=bx+(k-1)*9*Math.min(1,dt*2); y=Math.min(0,by+(k-1)*3); o=t<tI+0.05?1:0; }
       else { const ts=TS('n13@verglüht',-0.25)+(k-3)*0.11; const dt=t-ts; if(dt<0){g.setAttribute('opacity',0);return;} const [sx,sy]=P(U(ts)); const a=k*2.399;
         x=sx+Math.cos(a)*6*dt-14*dt; y=sy+Math.sin(a)*5*dt-6*dt; o=1-pr(t,ts+0.15,0.6); }
       place(g,x,y,z,' scale(2.2)'); g.setAttribute('opacity',o.toFixed(3)); });
     document.querySelectorAll('.spl').forEach((s,k)=>{ const dt=t-tI; if(dt<0||dt>1.0||t>TS('n14',0.2)){s.setAttribute('opacity',0);return;}
       const vx=(-14+28*((k*29)%18)/18), vy=-(18+((k*13)%7)*4); const x=-150+(k%3-1)*16+vx*dt, y=vy*dt+55*dt*dt;
       s.setAttribute('cx',x.toFixed(2)); s.setAttribute('cy',Math.min(0,y).toFixed(2)); s.setAttribute('r',(4.5/z).toFixed(2)); s.setAttribute('opacity',(y<0?1-dt:0).toFixed(2)); }); }
   // ISS 2030
   { const t0=TS('n15',-0.3), t1=TS('end',0.2); const u=pr(t,t0,t1-t0); const i2=$('iss2');
     const x=-260+200*u, y=-330+290*u*u; place(i2,x,y,z,` rotate(${(16*u).toFixed(2)})`); i2.setAttribute('opacity',(t>=t0?1:0)*pr(t,t0,0.3));
     i2.querySelector('.iglow').setAttribute('opacity',(pr(t,TS('n15@folgen',-0.5),0.5)*(0.85+0.15*Math.sin(t*18))).toFixed(3)); }
  }
  // ================= M =================
  if(oM>0){
   const c=camAt(window._KM,t); const z=setCam('camm',c,true); ivs($('camm'),z);
   const pin=$('pin'); { const u=pr(t,TS('n4@Point',-0.2),0.35); place(pin,0,0,z,` scale(${(u<1?0.3+0.7*u+0.3*Math.sin(Math.PI*u):1).toFixed(3)})`); pin.setAttribute('opacity',Math.min(1,u*3).toFixed(2)); }
   const pr_=(t*1.3)%1; const pring=pin.querySelector('.pring'); pring.setAttribute('r',(16+40*pr_).toFixed(1)); pring.setAttribute('opacity',(1-pr_).toFixed(2));
   const second=t>TS('n10');
   const rg=$('ring'); rg.setAttribute('stroke-width',(4/z).toFixed(3)); rg.setAttribute('stroke-dashoffset',second?0:(1-ease(pr(t,TS('n5@Kein',-0.1),1.1))).toFixed(4));
   rg.setAttribute('opacity',second?(0.35+0.65*pr(t,TS('n12@treffen',-0.3),0.3)):1);
   document.querySelectorAll('.ray').forEach((r,k)=>r.setAttribute('opacity',(second?0:win(t,TS('n5@weiter',0.1+k*0.18),TS('n6@dir',0.1),0.25,0.3)).toFixed(3)));
   document.querySelectorAll('.isl').forEach((g,k)=>{ const u=second?1:pr(t,TS('n5@weiter',0.1+k*0.18),0.3); g.setAttribute('opacity',Math.min(1,u*3).toFixed(2)); });
   $('zone').setAttribute('opacity',(0.22*win(t,TS('n11@gezielt',-0.4),TS('n13',-0.35),0.4,0.3)*(0.85+0.15*Math.sin(t*4))).toFixed(3));
   const ta=TS('n11@Raumstationen',-0.3), tb2=TS('n12@niemanden',0.6);
   document.querySelectorAll('.stk').forEach((g,k)=>{ const per=1.3; const ph=(t-ta-k*0.16); const active=t>ta&&t<tb2&&ph>0;
     const u=active?(ph%per)/per:0; const a=k*0.698+0.4; const tx=-20+Math.cos(k*1.7)*110, ty=20+Math.sin(k*2.3)*70;
     const sx=tx+Math.cos(a)*700, sy=ty+Math.sin(a)*700; const hx=sx+(tx-sx)*u, hy=sy+(ty-sy)*u; const dl=70;
     const L=g.querySelector('.stl'), H=g.querySelector('.sth');
     L.setAttribute('x1',hx.toFixed(1)); L.setAttribute('y1',hy.toFixed(1)); L.setAttribute('x2',(hx+Math.cos(a)*dl).toFixed(1)); L.setAttribute('y2',(hy+Math.sin(a)*dl).toFixed(1));
     L.setAttribute('stroke-width',(5/z).toFixed(2)); H.setAttribute('cx',hx.toFixed(1)); H.setAttribute('cy',hy.toFixed(1)); H.setAttribute('r',(7/z).toFixed(2));
     g.setAttribute('opacity',active?(u<0.9?1:(1-u)*10).toFixed(2):0); });
  }
  // ================= T =================
  if(oT>0){
   const c=camAt(window._KT,t); const z=setCam('camt',c,false); ivs($('camt'),z);
   // Sonde
   let d=0; const K=window._PR; if(t>=K[K.length-1].t) d=K[K.length-1].d; else if(t>K[0].t){ for(let i=0;i<K.length-1;i++){ if(t>=K[i].t&&t<K[i+1].t){ d=K[i].d+(K[i+1].d-K[i].d)*sm((t-K[i].t)/(K[i+1].t-K[i].t)); break; } } }
   const pb=$('probe'); place(pb,0,d,z,''); pb.setAttribute('opacity',(1-pr(t,TS('n9@Zugspitze',-0.3),0.3)).toFixed(3));
   const dep=$('dep'); if(dep){ const v=d>=3960?4000:Math.round(d/10)*10; dep.textContent=v.toLocaleString('de-DE'); }
   place($('tboat'),0,3*Math.sin(t*2.1)/z,z,` rotate(${(4*Math.sin(t*1.7)).toFixed(2)})`);
   { const x0=c.x-700/z, x1=c.x+700/z; let p=''; for(let i=0;i<=60;i++){ const x=x0+i*(x1-x0)/60, xs=(x-c.x)*z; p+=(i?'L':'M')+x.toFixed(1)+' '+((4*Math.sin(xs*0.03+t*2.4))/z).toFixed(2); } $('twave').setAttribute('d',p); }
   const tl=[...document.querySelectorAll('.tl')];
   const zz=TS('n9@Zugspitze');
   tl[0].setAttribute('opacity',win(t,TS('n6@dämmrig',-0.3),zz,0.25,0.3)); tl[1].setAttribute('opacity',win(t,TS('n7@stockdunkel',-0.3),zz,0.25,0.3)); tl[2].setAttribute('opacity',win(t,TS('n8@Boden',-0.2),zz,0.25,0.3));
   tl[3].setAttribute('opacity',win(t,TS('n9@Zugspitze',0.4),TS('n10',-0.1),0.3,0.3)); tl[4].setAttribute('opacity',win(t,TS('n9@versinken',-0.2),TS('n10',-0.1),0.3,0.3));
   $('wabove').setAttribute('opacity',win(t,TS('n9@versinken',-0.2),TS('n10',-0.1),0.3,0.3));
   document.querySelectorAll('.dl').forEach((l,k)=>l.setAttribute('opacity',win(t,k?TS('n7@stockdunkel',-0.3):TS('n6@dämmrig',-0.3),zz,0.25,0.3)));
   { const g=ease(pr(t,TS('n9@Zugspitze',-0.15),1.1)); $('mountg').setAttribute('opacity',pr(t,TS('n9@Zugspitze',-0.2),0.15)); $('mountg').setAttribute('transform',`translate(0 4000) scale(1 ${Math.max(0.001,g).toFixed(4)}) translate(0 -4000)`); }
   document.querySelectorAll('.bio').forEach((b,i)=>{ b.setAttribute('r',(3.5/z).toFixed(2)); b.setAttribute('opacity',(pr(t,TS('n7@stockdunkel',0.2),0.6)*(1-pr(t,zz,0.3))*(0.25+0.75*Math.max(0,Math.sin(t*2.3+i*1.7)))).toFixed(3)); });
   document.querySelectorAll('.bdeb').forEach((g,k)=>{ const t0=TS('n10@unten',0.15+k*0.14); const u=pr(t,t0,0.45); const y=+g.dataset.y-260*(1-ease(u));
     g.setAttribute('transform',`translate(${g.dataset.x} ${y.toFixed(1)})`); g.setAttribute('opacity',(u>0?Math.min(1,u*4):0).toFixed(2)); });
   document.querySelectorAll('.sdeb').forEach((g,k)=>{ const t0=TS('n14@über',-0.3+k*0.022); const u=pr(t,t0,0.22); const sc=u<1?0.3+0.7*u+0.3*Math.sin(Math.PI*u):1;
     g.setAttribute('transform',`translate(${g.dataset.x} ${g.dataset.y}) scale(${sc.toFixed(3)})`); g.setAttribute('opacity',(u>0?1:0)); });
  }
  // Headline nach dem Hook ausblenden (dyn_ws überschreibt die Opacity)
  { const H_=$('head'); H_.style.opacity=(+H_.style.opacity||0)*(1-pr(t,S['n4']-0.3,0.35)); }
 }
