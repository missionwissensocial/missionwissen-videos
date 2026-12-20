 // ---- Hotelling-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const sm=u=>{u=cl(u,0,1);return u*u*(3-2*u);};
  const $=id=>document.getElementById(id); const Q=s=>document.querySelectorAll(s);
  const RED_='#E5484D',TQ_='#19C6B4',TQD_='#0E8C7F',PUR_='#7B3FE4',INK_='#2B2D35';
  const {X0,X1,RY,NC,POS}=PAN; const X=u=>X0+(X1-X0)*u;
  if(!window._PS) window._PS=POS.map(p=>({t:TS(p[0],p[1]),l:p[2],r:p[3]}));
  const PS=window._PS;
  const posAt=tt=>{ if(tt<=PS[0].t) return [PS[0].l,PS[0].r]; for(let i=0;i<PS.length-1;i++){const a=PS[i],b=PS[i+1]; if(tt>=a.t&&tt<b.t){const u=sm((tt-a.t)/Math.max(1e-6,b.t-a.t)); return [a.l+(b.l-a.l)*u,a.r+(b.r-a.r)*u];}} const z=PS[PS.length-1]; return [z.l,z.r]; };
  const [uL,uR]=posAt(t); const lag=posAt(t-0.4); const bnd=(lag[0]+lag[1])/2;
  // Zoom (Maßstabswechsel)
  const zo=sm(pr(t,TS('h2',-0.2),1.4)), zi=sm(pr(t,TS('h19',-0.1),1.2)); const z=zo*(1-zi);
  const sc=Math.exp(Math.log(2.3)*(1-z)); const cx=500, cy=RY;
  $('world').setAttribute('transform',`translate(500 ${(440+(RY-440)*z).toFixed(2)}) scale(${sc.toFixed(4)}) translate(${-cx} ${-cy})`);
  // Häuser
  const colA=pr(t,TS('h5@Hälfte',-0.2),0.5);
  let nL=0;
  Q('.hs').forEach(g=>{ const c=+g.dataset.c; const u=(c+.5)/NC; const isL=u<bnd; if(isL) nL++;
    const k=colA; g.setAttribute('fill',k<0.01?'#fff':(isL?`rgba(123,63,228,${(0.35*k).toFixed(3)})`:`rgba(25,198,180,${(0.4*k).toFixed(3)})`));
    g.setAttribute('stroke',k<0.5?INK_:(isL?PUR_:TQD_)); });
  // Zähler
  { const o=win(t,TS('h5@Hälfte',-0.1),TS('h14@Haken',0),0.3,0.3); $('cnts').setAttribute('opacity',o.toFixed(3));
    const L=nL, R=100-nL; $('cL').textContent=L; $('cR').textContent=R;
    const lose=t>=TS('h13',0)&&t<TS('h14',0);
    $('cL').setAttribute('fill',(lose&&L<50)?RED_:PUR_); $('cR').setAttribute('fill',(!lose&&R<50)?RED_:TQD_); }
  // Läden
  const icon=(t>=TS('h16@Eisdielen',-0.1)&&t<TS('h16@Tankstellen',-0.1))?'🍦':((t>=TS('h16@Tankstellen',-0.1)&&t<TS('h17',-0.1))?'⛽':'🍔');
  Q('.shop').forEach((g,i)=>{ const u=i?uR:uL; const mv=Math.abs(posAt(t+0.05)[i]-posAt(t-0.05)[i]); const tilt=cl(mv*400,0,8)*Math.sin(t*22);
    const bp=pr(t,TS('h4@Läden',-0.1)+i*0.15,0.4); const bs=bp>0&&bp<1?1+0.25*Math.sin(Math.PI*bp):1;
    g.setAttribute('transform',`translate(${X(u).toFixed(1)} ${RY}) rotate(${tilt.toFixed(1)}) scale(${bs.toFixed(3)})`); g.setAttribute('opacity',1);
    g.querySelector('.ico').textContent=icon;
    const lo=Math.max(1-pr(t,TS('h2',-0.1),0.3), pr(t,TS('h19',0.4),0.4)); g.querySelector('.slab').setAttribute('opacity',lo.toFixed(3)); });
  // Beispielwege
  $('demo').setAttribute('opacity',win(t,TS('h3@nächsten',-0.3),TS('h4',0),0.3,0.3).toFixed(3));
  $('demo').setAttribute('stroke-dashoffset',(-30*t).toFixed(1));
  // Lineal
  $('ruler').setAttribute('opacity',win(t,TS('h4@Viertel',-0.3),TS('h6',0),0.3,0.3).toFixed(3));
  // Grenze
  { const o=win(t,TS('h6@Grenze',-0.2),TS('h14',0),0.3,0.3); const g=$('bnd'); g.setAttribute('opacity',o.toFixed(3)); g.setAttribute('transform',`translate(${X(bnd).toFixed(1)} 0)`);
    $('barr').setAttribute('opacity',win(t,TS('h9',-0.1),TS('h10',0),0.2,0.3).toFixed(3)); }
  // Haken: Laufwege
  { const o=win(t,TS('h14@Ende',-0.3),TS('h15@Hotelling-Gesetz',-0.2),0.3,0.3); $('walk').setAttribute('opacity',o.toFixed(3)); $('ghost').setAttribute('opacity',(o*0.9).toFixed(3));
    const g=sm(pr(t,TS('h14@doppelt',-0.4),0.8)); const x0=X(0.5/NC); $('wNew').setAttribute('x2',(x0+(X(uL)-x0)*g).toFixed(1)); $('wNewT').setAttribute('opacity',pr(t,TS('h14@doppelt',0.3),0.3).toFixed(3)); }
  // Strand
  { const o=win(t,TS('h16@Eisdielen',-0.2),TS('h16@Tankstellen',-0.1),0.3,0.3); $('sea').setAttribute('opacity',o.toFixed(3));
    $('road').setAttribute('fill',o>0.5?'#F4E6BF':'#E4E6EB'); }
  // Verkehr
  { const o=win(t,TS('h17@viele',-0.3),TS('h19',-0.1),0.3,0.3); $('cross').setAttribute('opacity',o.toFixed(3)); $('hotc').setAttribute('opacity',(o*(0.75+0.25*Math.sin(t*5))).toFixed(3));
    Q('.car').forEach((g,i)=>{ let x,y,r; const sp=90+15*(i%3); if(i<8){ const dir=i%2?1:-1; x=((i*137+dir*sp*t)%1100+1100)%1100-50; y=RY+(dir>0?12:-12); r=0; } else { const dir=i%2?1:-1; x=500+(dir>0?13:-13); y=((i*211+dir*sp*t)%1000+1000)%1000-100; r=90; }
      g.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${r})`); g.setAttribute('opacity',o.toFixed(3)); }); }
  // Abschauen
  { const o=win(t,TS('h18@schauen',-0.2),TS('h19',0),0.3,0.3); const p=pr(t,TS('h18@schauen',-0.2),0.35); const s2=p<1?0.4+0.6*p+0.3*Math.sin(Math.PI*p):1;
    $('eye').setAttribute('transform',`translate(${X(uR).toFixed(1)} ${RY-30}) scale(${s2.toFixed(3)})`); $('eye').setAttribute('opacity',o.toFixed(3)); }
 }
