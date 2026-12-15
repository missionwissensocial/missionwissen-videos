 // ---- Kiruna-Bühne ----
 {
  const TS=(a,o)=>(S[a]??(console.log('missing '+a),0))+(o||0);
  const win=(tt,a,b,fi,fo)=>pr(tt,a,fi)*(1-pr(tt,b,fo));
  const sm=u=>{u=cl(u,0,1);return u*u*(3-2*u);};
  const $=id=>document.getElementById(id);
  const Q=s=>document.querySelectorAll(s);
  function mkcam(list){ return list.map(k=>({t:TS(k[0],k[1]),x:k[2],y:k[3],z:k[4]})); }
  function camAt(ks,tt){ if(tt<=ks[0].t) return ks[0]; for(let i=0;i<ks.length-1;i++){const k0=ks[i],k1=ks[i+1]; if(tt>=k0.t&&tt<k1.t){const e=sm((tt-k0.t)/Math.max(1e-6,k1.t-k0.t));
      return {x:k0.x+(k1.x-k0.x)*e,y:k0.y+(k1.y-k0.y)*e,z:Math.exp(Math.log(k0.z)+(Math.log(k1.z)-Math.log(k0.z))*e)};}} return ks[ks.length-1]; }
  if(!window._KS){ window._KS=mkcam(PAN.cam); window._MKS=mkcam(PAN.mcam); }
  // ---- Karte ----
  const tMapIn=TS('k2',-0.35), tMapOut=TS('k2@rollte',-0.15);
  const mA=pr(t,tMapIn,0.35)*(1-pr(t,tMapOut,0.4));
  $('msvg').style.opacity=mA.toFixed(3);
  if(mA>0){
   const m=camAt(window._MKS,t); const z=m.z;
   $('mcam').setAttribute('transform',`translate(500 400) scale(${z.toFixed(4)}) translate(${(-m.x).toFixed(3)} ${(-m.y).toFixed(3)})`);
   $('kdot').setAttribute('r',(9/z).toFixed(3));
   const kt=$('kirt'); kt.setAttribute('font-size',(30/z).toFixed(3)); kt.setAttribute('dx',(16/z).toFixed(3)); kt.setAttribute('dy',(-14/z).toFixed(3)); kt.setAttribute('opacity',pr(t,TS('k2@Kiruna',-0.2),0.3).toFixed(3));
   $('swe').setAttribute('opacity',(0.85*pr(t,TS('k2@Schweden',-0.3),0.3)*(1-pr(t,TS('k2@Schweden',0.5),0.4))).toFixed(3));
   const pt=$('polt'); pt.setAttribute('font-size',(16/z).toFixed(3));
   const rg=$('mring'); const rp=(t*1.6)%1; rg.setAttribute('r',((14+40*rp)/z).toFixed(3)); rg.setAttribute('opacity',((1-rp)*pr(t,TS('k2@Kiruna',-0.1),0.3)).toFixed(3));
  }
  $('wsvg').style.opacity=(1-mA).toFixed(3);
  const c=camAt(window._KS,t); const z=c.z*(1+0.012*Math.sin(t*0.8)); const dxc=5*Math.sin(t*0.6)/z;
  $('camg').setAttribute('transform',`translate(500 400) scale(${z.toFixed(4)}) translate(${(-c.x-dxc).toFixed(2)} ${(-c.y).toFixed(2)})`);
  // ---- Geometrie ----
  const xW=y=>-40+(y-140)*0.577, xE=y=>xW(y)+92;
  const base=x=>300-165*Math.exp(-Math.pow((x+80)/190,2));
  // Abbautiefe m
  let m=140;
  const steps=[['k6@Stockwerk',-0.1,220],['k6@ab',-0.1,300],['k7@losgesprengt',0.55,380]];
  for(const [a,o,v] of steps){ const u=sm(pr(t,TS(a,o),0.35)); if(u>0) m=m+(v-m)*u; }
  const t12a=TS('k12@tiefer',-0.1), t12b=TS('k12@Häuser',0.0); const M12=1260;
  if(t>=t12a){ const u=pr(t,t12a,t12b-t12a); const n=(M12-380)/80; const k=Math.min(n,Math.floor(u*n)); const fr=sm(cl((u*n-k)/0.5,0,1)); m=380+80*k+80*(k<n?fr:0); }
  const xs=xE(m)+70+(m-300)*0.05, xd=xs+80+(m-300)*0.06;
  // Krater/Absenkung
  let cd=50*sm(pr(t,TS('k10@Oberfläche',-0.1),0.8)); cd+=30*sm(pr(t,t12a,t12b-t12a));
  let dz=22*sm(pr(t,TS('k11@sackt',-0.05),0.6)); dz+=8*sm(pr(t,t12a,t12b-t12a));
  const sub=x=>{ const f=cd*sm((x-20)/40)*(1-sm((x-(xs-90))/90)); const g=dz*sm((x-(xs-60))/60)*(1-sm((x-xs)/(xd-xs))); return Math.max(f,g); };
  const surf=x=>base(x)+sub(x);
  const X0=-1400, X1=2800, STEP=8;
  let sp=''; for(let x=X0;x<=X1;x+=STEP){ sp+=(sp?'L':'M')+x+' '+surf(x).toFixed(1); }
  const gpath=sp+`L${X1} 2200L${X0} 2200Z`;
  $('ground').setAttribute('d',gpath); $('gclipp').setAttribute('d',gpath); $('surfl').setAttribute('d',sp);
  // Erzplatte
  const sb=Math.max(160,160+360*sm(pr(t,TS('k4@Platte',-0.2),0.9))+980*sm(pr(t,TS('k5@unter',-0.2),1.3)));
  const slabP=(y0,y1)=>`M${xW(y0).toFixed(1)} ${y0}L${xE(y0).toFixed(1)} ${y0}L${xE(y1).toFixed(1)} ${y1}L${xW(y1).toFixed(1)} ${y1}Z`;
  $('slab').setAttribute('d',slabP(90,sb)); $('slab').setAttribute('opacity',pr(t,TS('k4@Platte',-0.3),0.4).toFixed(3));
  $('slabx').setAttribute('d',slabP(90,sb)); $('slabx').setAttribute('opacity',(win(t,TS('k5@unter',-0.2),TS('k6',0),0.2,0.4)).toFixed(3));
  // Dip-Pfeil
  { const o=win(t,TS('k5@schräg',-0.1),TS('k6',0),0.3,0.3); $('diparr').setAttribute('opacity',o.toFixed(3));
    const L=sm(pr(t,TS('k5@schräg',-0.1),1.2)); const y0=230, y1=230+800*L; const cx=y=>xW(y)+46;
    $('dipl').setAttribute('d',`M${cx(y0).toFixed(1)} ${y0}L${cx(y1-30).toFixed(1)} ${(y1-30).toFixed(1)}`);
    const a=Math.atan2(1,0.577), hx=cx(y1), hy=y1; const nx=Math.cos(a), ny=Math.sin(a);
    $('diph').setAttribute('d',`M${(hx).toFixed(1)} ${hy.toFixed(1)}L${(hx-nx*44-ny*24).toFixed(1)} ${(hy-ny*44+nx*24).toFixed(1)}L${(hx-nx*44+ny*24).toFixed(1)} ${(hy-ny*44-nx*24).toFixed(1)}Z`); }
  // Schacht, Stollen, Ebenen
  $('shaft').setAttribute('opacity',pr(t,TS('k6@LKAB',0),0.4).toFixed(3));
  Q('.tun').forEach(e=>{ const y=+e.dataset.y; const t0=(y<=380)?TS('k6@LKAB',0.1+(y-220)/80*0.25):0; let u;
    if(y<=380) u=sm(pr(t,t0,0.4)); else u=sm(cl((m-(y-80))/80,0,1));
    e.setAttribute('width',(Math.max(0,(xW(y)+12-(-199))*u)).toFixed(1)); e.setAttribute('opacity',(u>0?1:0)); });
  Q('.lvl').forEach(e=>{ const y=+e.dataset.y; const u=sm(cl((m-y+40)/40,0,1)); e.setAttribute('x1',xW(y).toFixed(1)); e.setAttribute('x2',(xW(y)+92*u).toFixed(1)); e.setAttribute('opacity',(u>0?0.95:0)); });
  // Abgebaut (Schraffur) -> Hohlraum -> Einsturz
  const tVoid=TS('k8',-0.1), tFill0=TS('k9@stürzt',-0.1), tFill1=TS('k9@Absicht',0.4);
  const yFill=m-(m-120)*sm(pr(t,tFill0,tFill1-tFill0));
  $('mined').setAttribute('d',slabP(100,m)); $('mined').setAttribute('opacity',(m>145?1:0)*(1-pr(t,tVoid,0.3)));
  $('void').setAttribute('d',slabP(100,Math.max(100,yFill))); $('void').setAttribute('opacity',(pr(t,tVoid,0.3)*(yFill>104?1:0)).toFixed(3));
  const tW0=TS('k10@Einsturz',-0.1), tW1=TS('k10@Oberfläche',0.2);
  const yWT=m-(m-120)*sm(pr(t,tW0,tW1-tW0));
  const Lx=y=>xE(m)+(xs-xE(m))*(m-y)/Math.max(40,m-300);
  let cave=''; if(t>=tFill0){ cave+=`M${xW(yFill).toFixed(1)} ${yFill.toFixed(1)}L${xE(yFill).toFixed(1)} ${yFill.toFixed(1)}L${xE(m).toFixed(1)} ${m.toFixed(1)}L${xW(m).toFixed(1)} ${m.toFixed(1)}Z`; }
  if(t>=tW0&&yWT<m-1){ cave+=`M${xE(yWT).toFixed(1)} ${yWT.toFixed(1)}L${Lx(yWT).toFixed(1)} ${yWT.toFixed(1)}L${xE(m).toFixed(1)} ${m.toFixed(1)}Z`; }
  $('cave').setAttribute('d',cave||'M0 0'); $('cave').setAttribute('opacity',cave?1:0);
  // Gestein darüber (k8) – gestrichelter Keil
  { const o=win(t,TS('k8@Gestein',-0.1),TS('k10@Einsturz',0),0.3,0.3); const sk=10*sm(pr(t,tFill0,0.8));
    $('wedgeq').setAttribute('d',`M${xE(120).toFixed(1)} 120L${(Lx(120)+30).toFixed(1)} 120L${xE(m).toFixed(1)} ${m}Z`); $('wedgeq').setAttribute('opacity',o.toFixed(3)); $('wedgeq').setAttribute('transform',`translate(0 ${sk.toFixed(1)})`);
    const q=$('qm'); q.setAttribute('x',(Lx(250)+40).toFixed(1)); q.setAttribute('y','215'); q.setAttribute('opacity',win(t,TS('k8@darüber',-0.1),TS('k9',0),0.25,0.3).toFixed(3));
    q.setAttribute('font-size',(70+6*Math.sin(t*5)).toFixed(1)); }
  // Bohrfächer, Sprengung, Brocken, Lader (k7)
  { const P=[xW(380)+22,372]; const o=win(t,TS('k7',-0.2),TS('k7@losgesprengt',0.6),0.2,0.15); $('fan').setAttribute('opacity',o.toFixed(3));
    const d=sm(pr(t,TS('k7',-0.1),0.7));
    Q('.fl').forEach((e,i)=>{ const a=(-158+i*15)*Math.PI/180; const L=78*d; e.setAttribute('x1',P[0]);e.setAttribute('y1',P[1]);
      e.setAttribute('x2',(P[0]+Math.cos(a)*L).toFixed(1)); e.setAttribute('y2',(P[1]+Math.sin(a)*L).toFixed(1)); });
    const tb=TS('k7@losgesprengt',0.5); const bu=pr(t,tb,0.45); const b=$('blast');
    b.setAttribute('opacity',(bu>0&&bu<1?1-bu*bu:0).toFixed(3)); b.setAttribute('transform',`translate(${(xW(340)+46).toFixed(1)} 340) scale(${(0.4+1.1*Math.sqrt(bu)).toFixed(3)})`);
    Q('.chk').forEach((e,i)=>{ const u=pr(t,tb+0.05+i*0.03,0.55); const x0=xW(330)+18+(i*13)%64, y0=310+(i*17)%55; const x1=xW(380)+14+(i*7)%30; const y1=372-(i%3)*6;
      const x=x0+(x1-x0)*u, y=y0+(y1-y0)*u*u; const ou=u>0?(1-pr(t,TS('k7@Maschinen',0.3),0.2)):0;
      e.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(i*47+u*200)%360})`); e.setAttribute('opacity',ou.toFixed(3)); });
    const lt0=TS('k7@Maschinen',-0.3), lt1=TS('k7@weg',0.9); const lo=win(t,lt0,lt1,0.2,0.3);
    const lx=t<TS('k7@Maschinen',0.3)? (xW(380)-60+70*sm(pr(t,lt0,0.5))) : (xW(380)+10-260*sm(pr(t,TS('k7@Maschinen',0.35),lt1-TS('k7@Maschinen',0.35))));
    const L_=$('loader'); L_.setAttribute('opacity',lo.toFixed(3)); L_.setAttribute('transform',`translate(${lx.toFixed(1)} 386) scale(${t<TS('k7@Maschinen',0.3)?1:-1} 1)`);
    $('ldload').setAttribute('opacity',t>=TS('k7@Maschinen',0.3)?1:0); }
  // Fallende Blöcke (k9)
  Q('.blk').forEach((e,i)=>{ const u=pr(t,TS('k9@stürzt',-0.15)+i*0.07,0.6); const y0=150+(i*37)%200; const x0=xE(y0)+10+(i*23)%60; const x1=xW(Math.min(370,y0+120))+20+(i*11)%50, y1=Math.min(370,y0+120)+((i*13)%20);
    e.setAttribute('transform',`translate(${(x0+(x1-x0)*u).toFixed(1)} ${(y0+(y1-y0)*u*u).toFixed(1)}) rotate(${(i*61+u*240)%360})`); e.setAttribute('opacity',(u>0&&u<1?1:0)); });
  // Risse an der Oberfläche
  { const t0=TS('k11@Risse',-0.25); Q('.crk').forEach((e,i)=>{ const uk=(i+0.5)/16; const x=xs-40+(xd-xs+40)*uk; const L=sm(pr(t,t0+i*0.03,0.35))*(1-(i%3)*0.2);
      if(L<=0){e.setAttribute('opacity',0);return;} const y=surf(x); const s=i%2?1:-1; const segs=[[6*s,10],[-7*s,11],[5*s,12],[-4*s,10]];
      let d=`M${x.toFixed(1)} ${(y+1).toFixed(1)}`, cx=x, cy=y+1; const n=Math.max(1,Math.round(4*L)); for(let k=0;k<n;k++){cx+=segs[k][0];cy+=segs[k][1]*1.2;d+=`L${cx.toFixed(1)} ${cy.toFixed(1)}`;}
      e.setAttribute('d',d); e.setAttribute('opacity',(1-pr(t,TS('k14@weicht',0),0.4)).toFixed(3)); }); }
  // Häuser (alte Stadt) – sitzen auf der Oberfläche, kippen mit; fliegen bei k14 nach Osten
  const OLDX=PAN.OLDX, NEWX=PAN.NEWX;
  const tFly=TS('k14@weicht',-0.1);
  Q('.house').forEach((e,i)=>{ const x0=OLDX[i]; const y0=surf(x0); const sl=(surf(x0+22)-surf(x0-22))/44; let ang=Math.atan(sl)*180/Math.PI; const s0=sub(x0);
    if(s0>6) ang+= (i%2?1:-1)*Math.min(9,s0*0.25);
    const u=sm(pr(t,tFly+i*0.11,0.9)); const x1=NEWX[i], y1=base(x1);
    const x=x0+(x1-x0)*u, y=y0+(y1-y0)*u-260*Math.sin(Math.PI*u); const a=ang*(1-u)+ (u>0&&u<1?12*Math.sin(Math.PI*u):0);
    e.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${a.toFixed(2)})`); });
  Q('.nhouse').forEach((e,i)=>{ const x=1700+i*124+31; const p=pr(t,TS('k15@neue',-0.1)+i*0.12,0.3); const sc=p<1?0.3+0.7*p+0.2*Math.sin(Math.PI*p):1;
    e.setAttribute('transform',`translate(${x.toFixed(1)} ${(base(x)-2).toFixed(1)}) scale(${(0.82*sc).toFixed(3)})`); e.setAttribute('opacity',p>0?1:0); });
  // Menschen ziehen um (k15)
  Q('.pp').forEach((e,i)=>{ const [x0,uu]=PAN.PP[i]; const t0=TS('k15@Menschen',-0.2)+uu*1.6; const u=sm(pr(t,t0,2.2)); const x1=1650+(x0-440)/720*640;
    const x=x0+(x1-x0)*u; const y=surf(x)-8-Math.abs(Math.sin(u*Math.PI*6))*10*(u<1?1:0);
    e.setAttribute('cx',x.toFixed(1)); e.setAttribute('cy',y.toFixed(1)); e.setAttribute('r',(6/Math.max(0.6,Math.min(1.2,z))).toFixed(2)); e.setAttribute('opacity',(pr(t,t0-0.2,0.2)*(1-pr(t,TS('k16',0.4),0.4))).toFixed(3)); });
  // Kirche auf Anhänger
  { let cx=760+40*pr(t,0,TS('k2',0)); cx+=530*sm(pr(t,TS('k2@rollte',-0.1),TS('k3@schwer',0.2)-TS('k2@rollte',-0.1)));
    const t16=TS('k16',-0.1); cx+=575*sm(pr(t,t16,TS('k16@Kirche',0.5)-t16));
    const cy=surf(cx); $('church').setAttribute('transform',`translate(${cx.toFixed(1)} ${cy.toFixed(1)})`);
    const rot=(cx-760)/6*180/Math.PI; Q('.wh').forEach(w=>{ const wx=+w.dataset.x; w.setAttribute('transform',`rotate(${rot.toFixed(1)} ${wx} -6)`); });
    $('chb').setAttribute('transform',`translate(0 ${(0.8*Math.sin(cx*0.6)).toFixed(2)})`); }
  // Pfeil Richtung Stadt (k12)
  { const o=win(t,TS('k12@näher',-0.1),TS('k13',0),0.3,0.3); $('tarr').setAttribute('opacity',o.toFixed(3));
    const yA=170, xa=xs-180, xb=xs+40; $('tarrl').setAttribute('d',`M${xa.toFixed(1)} ${yA}L${(xb-30).toFixed(1)} ${yA}`);
    $('tarrh').setAttribute('d',`M${(xb+12).toFixed(1)} ${yA}L${(xb-34).toFixed(1)} ${yA-28}L${(xb-34).toFixed(1)} ${yA+28}Z`); }
  // Headline nach dem Hook ausblenden
  { const H_=$('head'); H_.style.opacity=(+H_.style.opacity||0)*(1-pr(t,S['k2']-0.3,0.35)); }
 }
