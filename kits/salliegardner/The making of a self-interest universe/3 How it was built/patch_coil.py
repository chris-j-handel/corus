#!/usr/bin/env python3
"""v10: Side by side. The web with the count's own coil, lesson ten's tube made live, and a score strip, all from one clock.
Built on the v9 page; every earlier view is left as it was."""
import re, sys

SRC = '/home/claude/orbweb_test/index_v9_backup.html'
DST = '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)


# ---------------------------------------------------------------- styles and markup
rep('#snd.tl{right:auto;bottom:auto;left:12px;top:12px}',
    '#snd.tl{right:auto;bottom:auto;left:12px;top:12px}\n'
    '#cvw.tg #sty,#cvw.tg #styo{display:none}#cvw.tg #snd{right:auto;bottom:auto;left:12px;top:12px}\n'
    '#tgn{position:absolute;padding:0 12px;font-size:14px;background:rgba(13,22,18,.86)}#tgn[hidden]{display:none}')
rep('<option value="follow">Follow spider</option>',
    '<option value="follow">Follow spider</option><option value="tog">Side by side</option>')
rep('<button id="snd" type="button" aria-pressed="false">Sound</button></div>',
    '<button id="snd" type="button" aria-pressed="false">Sound</button>\n'
    '  <button id="tgn" type="button" aria-label="Next picture" title="Show the next picture" hidden>Next</button></div>')

# ---------------------------------------------------------------- draw(): the web keeps to its pane, the other pictures take the rest
rep("  const base=whole,SL=st.story?stLay(s,base):null;if(SL)whole=SL.cam;      // with her story showing, the web keeps clear of its box\n",
    "  const tg=st.view==='tog'?tgLay():null,base=whole,SL=st.story&&!tg?stLay(s,base):null;if(SL)whole=SL.cam;      // with her story showing, the web keeps clear of its box\n"
    "  if(tg)whole=tg.cam;const mr=tg?tg.web[0]+tg.web[2]:cw,mb=tg?tg.web[1]+tg.web[3]:ch;      // side by side, the web keeps to its own pane\n")
rep("  scene(main,t,G,rateNow,true);\n",
    "  if(tg){ctx.save();ctx.setTransform(dpr,0,0,dpr,0,0);ctx.beginPath();ctx.rect(tg.web[0],tg.web[1],tg.web[2],tg.web[3]);ctx.clip();scene(main,t,G,rateNow,true);ctx.restore()}\n"
    "  else scene(main,t,G,rateNow,true);\n")
rep("x=clamp(main.ox+P.Q[0]*main.sc+12,6,cw-w-6),y=clamp(main.oy+P.Q[1]*main.sc+16,12,ch-12)",
    "x=clamp(main.ox+P.Q[0]*main.sc+12,6,mr-w-6),y=clamp(main.oy+P.Q[1]*main.sc+16,12,mb-12)")
rep("x=clamp(main.ox+G.P.x*main.sc+16,6,cw-w-6),y=clamp(main.oy+G.P.y*main.sc-20,12,ch-12)",
    "x=clamp(main.ox+G.P.x*main.sc+16,6,mr-w-6),y=clamp(main.oy+G.P.y*main.sc-20,12,mb-12)")
rep("const x=clamp(X(q.e)+q.u[0]*13,12,cw-12),y=clamp(Y(q.e)+q.u[1]*13,10,ch-10);",
    "const x=clamp(X(q.e)+q.u[0]*13,12,mr-12),y=clamp(Y(q.e)+q.u[1]*13,10,mb-10);")
rep("if(dx>cw-46){dx=sx-off;side=-1}", "if(dx>mr-46){dx=sx-off;side=-1}")
rep("  const ix=12,iy=ch-s-12,r=st.view!=='follow'?s/2:14;\n",
    "  if(tg)tgDraw(tg,t,G);else{const ix=12,iy=ch-s-12,r=st.view!=='follow'?s/2:14;\n")
rep("ctx.roundRect(ix,iy,s,s,r);ctx.stroke();\n  if(st.story)stUpdate(t);",
    "ctx.roundRect(ix,iy,s,s,r);ctx.stroke()}\n  if(st.story&&!tg)stUpdate(t);")

# ---------------------------------------------------------------- the view itself
BLOCK = r'''/* Side by side: the web with three other pictures of the same moment, all drawn from the one clock. The count's coil sets now n at
   distance root n from the middle, each step one unit long and square to the spoke it leaves. The tube is lesson ten's side view with
   only the threads that are on the web at this moment. The score sets each row's now and its far side with 440 at the pitch the sound
   gives them. Where there is not room for all three, one shows at a time and Next brings the next. Nothing here feeds back into the film. */
const TG={pick:0,key:'',L:null,hit:{},rh:999,lab:cv.getAttribute('aria-label')};
const CO={x:new Float64Array(441),y:new Float64Array(441)};{let a=0;for(let n=1;n<=440;n++){const r=Math.sqrt(n);CO.x[n]=r*Math.cos(a);CO.y[n]=r*Math.sin(a);a+=Math.atan(1/r)}}
const TU={rim:0,inn:1e9,seg:[],rad:[]};
{const H=sim.H,pol=p=>{const dx=p[0]-H[0],dy=p[1]-H[1];return[Math.hypot(dx,dy),Math.atan2(-dy,dx)]};      // distance from the hub, and the angle as seen on the film
 for(const th of sim.byKind.sticky||[])for(const p of[th.a,th.b]){const r=pol(p)[0];TU.rim=Math.max(TU.rim,r);TU.inn=Math.min(TU.inn,r)}
 const add=(th,k)=>{if(th.dyn||!th.a||!th.b)return;const[r0,a0]=pol(th.a),[r1,a1]=pol(th.b);if(r0<40||r1<40)return;let am=(a0+a1)/2;if(Math.abs(a0-a1)>Math.PI)am+=Math.PI;
   TU.seg.push({th,k,near:Math.cos(am)>0,d0:TU.rim/r0,c0:Math.cos(a0),s0:Math.sin(a0),d1:TU.rim/r1,c1:Math.cos(a1),s1:Math.sin(a1)})};
 for(const th of sim.byKind.aux||[])add(th,0);for(const th of sim.byKind.sticky||[])add(th,1);
 const rad=(sim.byKind.radius||[]).filter(th=>!th.dyn&&th.a&&th.b);      // a radius is on the tube from the moment its first line is laid
 TU.rad=sim.R.map(r=>{const[len,a]=pol(r.tip);let t0=1e9;for(const th of rad){const[rq,aq]=pol(pol(th.a)[0]>pol(th.b)[0]?th.a:th.b);let d=Math.abs(aq-a);d=Math.min(d,TAU-d);if(d<.03&&rq>60)t0=Math.min(t0,th.t0)}
   return{t0,d:TU.rim/len,c:Math.cos(a),s:Math.sin(a)}})}
function tgLay(){const tiny=TG.rh<158,key=cw+'|'+ch+'|'+tiny;if(TG.key===key)return TG.L;TG.key=key;
  const m=8,wide=cw/ch>=1.25,small=cw*ch<200000,panes=[];let web,r;      // on a small canvas the web and the other picture share the room more evenly
  if(wide){const hi=cw*(small?.5:.6),ww=Math.round(Math.max(Math.min(240,hi),Math.min(hi,ch*.955)));web=[0,0,ww,ch];r=[ww,m,cw-ww-m,ch-2*m]}
  else{const wh=Math.round(clamp(cw/.955,ch*.42,ch*(small?.52:.6)));web=[0,0,cw,wh];r=[m,wh,cw-2*m,ch-wh-m]}
  if(tiny){web=[0,0,cw,ch];r=[0,0,0,0]}      // a film area too short for a second picture keeps the web alone
  const[x,y,w,h]=r;
  if(w>=100&&h>=100){
    if(w/h<=1.1){const hT=clamp(h*.21,84,130),hS=clamp(h*.25,96,150),hC=h-hT-hS-2*m;      // a column: coil, tube, score
      if(hC>=190&&w>=200)panes.push({kind:0,r:[x,y,w,hC]},{kind:1,r:[x,y+hC+m,w,hT]},{kind:2,r:[x,y+hC+m+hT+m,w,hS]})}
    else{const sq=clamp(w-200-m,150,Math.min(h,w*.6)),wo=w-sq-m,ho=(h-m)/2;      // or the coil beside the other two
      if(wo>=200&&ho>=84)panes.push({kind:0,r:[x,y,sq,h]},{kind:1,r:[x+sq+m,y,wo,ho]},{kind:2,r:[x+sq+m,y+ho+m,wo,ho]})}
    if(!panes.length)panes.push({kind:null,r:[x,y,w,h]})}      // or one at a time, with Next in its heading
  const one=panes.length===1,b=$('tgn');b.hidden=!one;if(one){b.style.right=(cw-x-w+4)+'px';b.style.top=(y+4)+'px'}
  let cam=fit(web[0],web[1],web[2],web[3]);
  if(wide&&small&&!tiny){const low=fit(web[0],web[1]+50,web[2],web[3]-50);if(low.sc>=cam.sc*.8)cam=low}      // there the web sits below the Sound button, unless that would cost it a fifth of its size
  return TG.L={web,panes,one,cam}}
// what the three pictures mark at this moment: the now, its far side, a fly, a touch, and the crossings of the radius she runs along
function tgInfo(t,P){const w=sim.nowAt(t),S=sim.stageAt(t),f=sim.flyAt(t),K=sim.strikeAt(t),T=nbTouch(t),done=S.id==='finish'||S.id==='work';
  const I={n:w.n,laid:done?440:w.n,col:done?STK:COL[S.id],fly:null,run:null,touch:T?T.no:null,chain:null},F=K||f;if(F&&F.no!=null)I.fly=F.no;
  const ri=K&&K.ri!=null?K.ri:T?sim.cross[T.no].ri:null;
  if(ri!=null){const dH=K?Math.hypot(P.x-sim.H[0],P.y-sim.H[1]):-1;I.chain=sim.crossBy[ri].filter(c=>c.t<=t).map(c=>({no:c.no,passed:c.d<=dH-2}));
    if(K){let k=0;for(const c of I.chain)if(c.passed)k++;if(k)I.run=I.chain[k-1].no}}
  const m=I.fly!=null?I.fly:I.n;I.row=m;I.far=NB?(NB[m][8]===''?null:+NB[m][8]):440-m;return I}
const tgText=(str,x,y,col,wt)=>{ctx.font=(wt||'500')+' 13px Inter,system-ui,sans-serif';ctx.lineJoin='round';ctx.lineWidth=4;ctx.strokeStyle='rgba(12,20,17,.92)';ctx.globalAlpha=1;ctx.strokeText(str,x,y);ctx.fillStyle=col;ctx.fillText(str,x,y)};
const tgFit=(a,b,mw)=>{ctx.font='500 13px Inter,system-ui,sans-serif';return ctx.measureText(a).width<=mw?a:b&&ctx.measureText(b).width<=mw?b:''};
function tgCoil(x,y,w,h,t,I){
  let side=Math.min(w,h),sx=x+(w-side)/2,sy=y+(h-side)/2,lx=null,ly=0,lw=0;      // the square the coil is drawn in, and where its two lines of words go
  if(h-side>=38){sy=y+(h-side-38)/2;lx=x+w/2;ly=sy+side+11;lw=w-8}else if(w-side>=136){sx=x;lx=x+side+(w-side)/2;ly=y+h/2-9;lw=w-side-12}
  else if(Math.min(w,h-38)>=150){side=Math.min(w,h-38);sx=x+(w-side)/2;sy=y;lx=x+w/2;ly=y+side+11;lw=w-8}      // or the square gives up a little height for them, if it stays large enough
  const cx=sx+side/2,cy=sy+side/2,k=(side/2-9)/21.1,big=k>=2.8,px=n=>cx+k*CO.x[n],py=n=>cy-k*CO.y[n],g=ghost(t),n=I.n;
  const out=(m,d)=>{if(!m)return[cx,cy+d];const r=Math.sqrt(m);return[clamp(px(m)+CO.x[m]/r*d,x+13,x+w-13),clamp(py(m)-CO.y[m]/r*d,y+8,y+h-8)]};      // a place for a label, d out from point m
  TG.hit.coil={r:[sx,sy,side,side],cx,cy,k};
  ctx.lineJoin='round';ctx.lineCap='round';ctx.setLineDash([]);ctx.textAlign='center';ctx.textBaseline='middle';
  // the whole count, faint; the stretch from 296 to 414 a little brighter, and the line from the middle that both stand on
  ctx.beginPath();ctx.moveTo(cx,cy);for(let m=1;m<=440;m++)ctx.lineTo(px(m),py(m));ctx.strokeStyle=SILK;ctx.globalAlpha=.2;ctx.lineWidth=1;ctx.stroke();
  ctx.beginPath();ctx.moveTo(px(296),py(296));for(let m=297;m<=414;m++)ctx.lineTo(px(m),py(m));ctx.globalAlpha=.46;ctx.lineWidth=1.2;ctx.stroke();
  {const r=Math.sqrt(414),ux=CO.x[414]/r,uy=CO.y[414]/r;ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(cx+k*ux*21.4,cy-k*uy*21.4);ctx.setLineDash([2,4]);ctx.globalAlpha=.8;ctx.strokeStyle='#9db0a5';ctx.lineWidth=1;ctx.stroke();ctx.setLineDash([])}
  // every sixteenth now from 1: a short tick across the coil
  if(big){ctx.beginPath();for(let m=1;m<=440;m+=16){const r=Math.sqrt(m),ux=CO.x[m]/r,uy=CO.y[m]/r;ctx.moveTo(px(m)-ux*3.5,py(m)+uy*3.5);ctx.lineTo(px(m)+ux*3.5,py(m)-uy*3.5)}ctx.globalAlpha=.7;ctx.strokeStyle=SILK;ctx.lineWidth=1.2;ctx.stroke()}
  // the count laid so far, and the prime nows on it, marked as on the web
  if(I.laid>0){ctx.beginPath();ctx.moveTo(cx,cy);for(let m=1;m<=I.laid;m++)ctx.lineTo(px(m),py(m));ctx.strokeStyle=I.col;ctx.globalAlpha=.95*g;ctx.lineWidth=big?1.9:1.5;ctx.stroke()}
  if(NB&&big){const hh=clamp(k*.42,1.9,3.2);ctx.beginPath();for(let m=2;m<=I.laid;m++){if(!nbPrime(m))continue;const X=px(m),Y=py(m);ctx.moveTo(X,Y-hh);ctx.lineTo(X+hh*.78,Y);ctx.lineTo(X,Y+hh);ctx.lineTo(X-hh*.78,Y);ctx.closePath()}
    ctx.globalAlpha=g;ctx.fillStyle=PRIME;ctx.fill();ctx.lineWidth=.8;ctx.strokeStyle='rgba(12,20,17,.9)';ctx.stroke()}
  ctx.globalAlpha=1;ctx.strokeStyle='#9db0a5';ctx.lineWidth=1.3;for(const m of[296,414]){ctx.beginPath();ctx.arc(px(m),py(m),2.6,0,TAU);ctx.fillStyle='#0d1612';ctx.fill();ctx.stroke()}
  // the crossings of one radius: the radius of her run, or of a touch
  if(I.chain)for(const c of I.chain){ctx.beginPath();ctx.arc(px(c.no),py(c.no),2.7,0,TAU);ctx.globalAlpha=1;ctx.fillStyle=c.passed?SILK:'#0d1612';ctx.fill();ctx.strokeStyle=SILK;ctx.lineWidth=1.2;ctx.stroke()}
  // the far side with 440: an open ring; a touch: a ring; a fly: a ring in the accent
  const far=I.far!=null&&I.far!==I.row?I.far:null;
  if(far!=null){ctx.globalAlpha=1;ctx.strokeStyle=SILK;ctx.lineWidth=1.6;ctx.beginPath();ctx.arc(px(far),py(far),5.2,0,TAU);ctx.stroke()}
  if(I.touch!=null){ctx.globalAlpha=1;ctx.strokeStyle=SILK;ctx.lineWidth=2;ctx.beginPath();ctx.arc(px(I.touch),py(I.touch),6.5,0,TAU);ctx.stroke()}
  if(I.fly!=null){ctx.globalAlpha=1;ctx.strokeStyle=ACC;ctx.lineWidth=2;ctx.beginPath();ctx.arc(px(I.fly),py(I.fly),7,0,TAU);ctx.stroke()}
  if(I.run!=null){ctx.globalAlpha=1;ctx.fillStyle=ACC;ctx.beginPath();ctx.arc(px(I.run),py(I.run),3.3,0,TAU);ctx.fill()}
  // the now: the same diamond that rides beside her on the web, pointing the way the count runs
  {const a=n<440?n:439,ang=Math.atan2(-(CO.y[a+1]-CO.y[a]),CO.x[a+1]-CO.x[a]),sc=big?.8:.62;ctx.save();ctx.translate(px(n),py(n));ctx.rotate(ang+Math.PI/2);ctx.scale(sc,sc);ctx.globalAlpha=1;
   ctx.beginPath();ctx.moveTo(0,-12);ctx.lineTo(7.5,0);ctx.lineTo(0,12);ctx.lineTo(-7.5,0);ctx.closePath();ctx.fillStyle='rgba(12,20,17,.92)';ctx.fill();ctx.lineWidth=1.5/sc;ctx.strokeStyle=SILK;ctx.stroke();
   ctx.beginPath();ctx.moveTo(0,-12);ctx.lineTo(4.4,-4.9);ctx.lineTo(-4.4,-4.9);ctx.closePath();ctx.fillStyle=ACC;ctx.fill();ctx.restore()}
  const used=[],put=(str,q,col,wt)=>{tgText(str,q[0],q[1],col,wt);used.push(q)};      // the names of the moving marks first; 296 and 414 are named where that leaves room
  if(side>=120){if(far!=null&&Math.abs(far-I.row)>6)put(String(far),out(far,far>I.row?13:-13),SILK);
    if(I.touch!=null&&I.touch!==n)put(String(I.touch),out(I.touch,-14),nbPrime(I.touch)?PRIME:SILK,'700');
    if(I.fly!=null)put('fly \u00b7 '+I.fly,out(I.fly,17),SILK,'600');
    put(String(n),out(n,n?19:21),nbPrime(n)?PRIME:SILK,'600')}
  if(k>=3.4)for(const[m,d]of[[296,-12],[414,13]]){const q=out(m,d);if(!used.some(u=>Math.abs(u[0]-q[0])<32&&Math.abs(u[1]-q[1])<15))tgText(String(m),q[0],q[1],'#9db0a5')}
  if(lx!=null){const a=tgFit((I.fly!=null?'fly '+I.fly:'now '+n)+(I.far!=null?' \u00b7 far side '+I.far:''),I.fly!=null?'fly '+I.fly:'now '+n,lw),b=tgFit('296 to 414: 118 steps, one turn','296 to 414: one turn',lw);
    ctx.globalAlpha=1;ctx.fillStyle='#9db0a5';if(a)ctx.fillText(a,lx,ly);if(b)ctx.fillText(b,lx,ly+18)}
  ctx.textAlign='start'}
function tgTube(x,y,w,h,t,P){
  const g=ghost(t),yc=y+h/2,Rp=Math.max(10,Math.min(h/2-3,w*.28)),K=Rp*.21,xe=x+8,xf=x+w-K-14,kd=(xf-xe)/(TU.rim/TU.inn*1.04);
  const line=(near,k,col,lw,al)=>{let n=0;ctx.beginPath();for(const q of TU.seg){if(q.k!==k||q.near!==near)continue;const th=q.th;if(th.t0>t||t>=th.t1)continue;n++;
      ctx.moveTo(xe+kd*q.d0-K*q.c0,yc-Rp*q.s0);ctx.lineTo(xe+kd*q.d1-K*q.c1,yc-Rp*q.s1)}
    if(n){ctx.strokeStyle=col;ctx.lineWidth=lw;ctx.globalAlpha=al*g;ctx.stroke()}};
  const radii=(near,al)=>{let n=0;ctx.beginPath();for(const r of TU.rad){if(r.t0>t||(r.c>0)!==near)continue;n++;const yy=yc-Rp*r.s;ctx.moveTo(Math.max(xe+7,xe+kd*r.d-K*r.c),yy);ctx.lineTo(xf-K*r.c,yy)}
    if(n){ctx.strokeStyle=SILK;ctx.lineWidth=.8;ctx.globalAlpha=al*g;ctx.stroke()}};
  ctx.lineCap='round';ctx.lineJoin='round';ctx.setLineDash([]);
  radii(false,.12);line(false,0,AUX,1,.34);line(false,1,STK,.9,.3);      // the far half of the wall, light
  ctx.globalAlpha=.7;ctx.strokeStyle='#9db0a5';ctx.lineWidth=1;ctx.setLineDash([2,5]);ctx.beginPath();ctx.moveTo(xe+9,yc);ctx.lineTo(x+w,yc);ctx.stroke();ctx.setLineDash([]);
  radii(true,.26);line(true,0,AUX,1.6,.95);line(true,1,STK,1.2,.95);      // the near half, heavy
  ctx.globalAlpha=.8;ctx.strokeStyle='#9db0a5';ctx.lineWidth=1.1;ctx.beginPath();ctx.ellipse(xf,yc,K,Rp,0,0,TAU);ctx.stroke();
  ctx.globalAlpha=1;ctx.strokeStyle=SILK;ctx.lineWidth=1.6;ctx.beginPath();ctx.arc(xe,yc,5,0,TAU);ctx.stroke();
  // she: an open ring on the wall. Out past the rim she is nearer the eye; inside the last lap she runs on toward the far end
  {const dx=P.x-sim.H[0],dy=P.y-sim.H[1],r=Math.hypot(dx,dy),a=Math.atan2(-dy,dx),u=clamp(r/TU.inn,0,1),xi=xe+kd*TU.rim/TU.inn,c=Math.cos(a);
   const sx=u>=1?Math.max(xe+10,xe+kd*TU.rim/r-K*c):xi+(xf+K+7-xi)*(1-u)-K*c*u,sy=yc-Rp*Math.sin(a)*u;
   ctx.globalAlpha=c>0||u<1?1:.62;ctx.strokeStyle=ACC;ctx.lineWidth=2;ctx.beginPath();ctx.arc(sx,sy,4.6,0,TAU);ctx.stroke();ctx.globalAlpha=1}}
function tgScore(x,y,w,h,t,I){
  const lab=w>=180&&h>=64,x0=x+4,x1=x+w-(lab?31:5),top=y+17,bot=y+h-4,wc=x1-x0,hc=bot-top,X=n=>x0+n/440*wc,Y=f=>bot-Math.log2(f/110)/2*hc;
  const farOf=m=>NB?+NB[m][8]:440-m,g=ghost(t);TG.hit.score={x0,x1,top,bot};
  ctx.setLineDash([]);ctx.lineCap='butt';ctx.textBaseline='middle';
  ctx.lineWidth=1;ctx.strokeStyle=SILK;ctx.globalAlpha=.16;ctx.beginPath();for(const f of[110,220,440]){ctx.moveTo(x0,Y(f));ctx.lineTo(x1,Y(f))}ctx.stroke();      // two octaves, 110 to 440
  ctx.globalAlpha=1;ctx.font='500 13px Inter,system-ui,sans-serif';ctx.fillStyle='#9db0a5';
  if(lab){ctx.textAlign='start';for(const f of[110,220,440])ctx.fillText(f,x1+5,clamp(Y(f),top+2,bot-5))}
  // where now and far side stand in a simple ratio
  ctx.textAlign='center';ctx.strokeStyle='#9db0a5';ctx.lineWidth=1;
  for(const[m,s]of wc>=300?[[110,'1:3'],[176,'2:3'],[220,'1:1'],[264,'3:2'],[330,'3:1']]:wc>=150?[[110,'1:3'],[220,'1:1'],[330,'3:1']]:[[220,'1:1']]){
    ctx.globalAlpha=1;ctx.fillText(s,X(m),y+6);ctx.globalAlpha=.5;ctx.beginPath();ctx.moveTo(X(m),top-3);ctx.lineTo(X(m),bot);ctx.setLineDash([1,4]);ctx.stroke();ctx.setLineDash([])}
  // the two voices: the far side, then the now on top of it, bright as far as the count is laid
  ctx.fillStyle='#9db0a5';for(let m=0;m<=440;m++){const f=sndLift(farOf(m));if(f>0){ctx.globalAlpha=m<=I.laid?.36+.59*g:.36;ctx.fillRect(X(m)-.75,Y(f)-.75,1.5,1.5)}}
  for(let m=1;m<=440;m++){const p=nbPrime(m),d=p?2.4:1.6;ctx.globalAlpha=m<=I.laid?.36+.64*g:.36;ctx.fillStyle=p?PRIME:SILK;ctx.fillRect(X(m)-d/2,Y(sndLift(m))-d/2,d,d)}
  // the row that sounds: a line, a ring on each of its two notes
  const bar=(m,col,al,lw)=>{ctx.globalAlpha=al;ctx.strokeStyle=col;ctx.lineWidth=lw;ctx.beginPath();ctx.moveTo(X(m),top-2);ctx.lineTo(X(m),bot+2);ctx.stroke()};
  if(I.touch!=null)bar(I.touch,SILK,.85,1.2);if(I.run!=null)bar(I.run,ACC,.55,1.2);
  const m=I.row;bar(m,ACC,.95,1.6);ctx.globalAlpha=1;ctx.lineWidth=1.5;
  {const f=sndLift(farOf(m));if(f>0){ctx.strokeStyle=SILK;ctx.beginPath();ctx.arc(X(m),Y(f),4,0,TAU);ctx.stroke()}}
  if(m>0){ctx.strokeStyle=ACC;ctx.beginPath();ctx.arc(X(m),Y(sndLift(m)),4,0,TAU);ctx.stroke()}
  ctx.textAlign='start';ctx.lineCap='round'}
const TGT=[['The count\u2019s coil \u00b7 0 in the middle, 440 at the rim','The count\u2019s coil','The coil'],['The web as a tube \u00b7 eye at the left, hub far right','The web as a tube','The tube'],['The rows as a score \u00b7 now across, pitch up','The rows as a score','The score']];
function tgDraw(L,t,G){const I=tgInfo(t,G.P);ctx.setTransform(dpr,0,0,dpr,0,0);TG.hit={};
  for(const p of L.panes){const[x,y,w,h]=p.r,kind=p.kind==null?TG.pick:p.kind;
    ctx.globalAlpha=1;ctx.setLineDash([]);ctx.beginPath();ctx.roundRect(x,y,w,h,10);ctx.fillStyle='#0d1612';ctx.fill();ctx.lineWidth=1;ctx.strokeStyle='rgba(233,239,233,.18)';ctx.stroke();
    ctx.save();ctx.beginPath();ctx.rect(x+1,y+1,w-2,h-2);ctx.clip();
    ctx.font='600 13px Inter,system-ui,sans-serif';ctx.textBaseline='middle';ctx.textAlign='start';ctx.fillStyle='#9db0a5';
    {const T=TGT[kind],mw=w-20-(L.one?62:0);ctx.fillText(ctx.measureText(T[0]).width<=mw?T[0]:ctx.measureText(T[1]).width<=mw?T[1]:T[2],x+10,y+(L.one?26:14))}
    const cx=x+8,cy=y+(L.one?52:27),cW=w-16,cH=h-(L.one?60:35);
    if(kind===0)tgCoil(cx,cy,cW,cH,t,I);else if(kind===1)tgTube(cx,cy,cW,cH,t,G.P);else tgScore(cx,cy,cW,cH,t,I);
    ctx.restore()}
  ctx.setTransform(dpr,0,0,dpr,0,0);ctx.globalAlpha=1;ctx.textAlign='start'}
// a number under a point of the coil or the score, and the piece of thread that ends there if it is on the web
const tgOut=(x,y)=>{const L=TG.L;return!!L&&!(x>=L.web[0]&&x<L.web[0]+L.web[2]&&y>=L.web[1]&&y<L.web[1]+L.web[3])};
function tgAt(x,y){const c=TG.hit.coil,q=TG.hit.score;
  if(c&&x>=c.r[0]&&x<=c.r[0]+c.r[2]&&y>=c.r[1]&&y<=c.r[1]+c.r[3]){let best=null,bd=10;for(let m=0;m<=440;m++){const d=Math.hypot(c.cx+c.k*CO.x[m]-x,c.cy-c.k*CO.y[m]-y);if(d<bd){bd=d;best=m}}return best}
  if(q&&x>=q.x0-3&&x<=q.x1+3&&y>=q.top-4&&y<=q.bot+4)return clamp(Math.round((x-q.x0)/(q.x1-q.x0)*440),0,440);
  return null}
const tgCan=m=>{if(m==null)return null;const c=sim.cross[m],th=c&&(c.th||(sim.cross[1]&&sim.cross[1].th));return th&&th.t0<=st.t&&st.t<th.t1?{th,no:m,Q:c.p}:null};
function tgClick(x,y){if(!st.nowbox)return;const hit=tgCan(tgAt(x,y)),was=st.touch;
  st.touch=hit&&!(was&&was.no===hit.no)?hit:null;if(st.touch||was){dirty=true;sndHush();if(st.touch)sndChord(st.touch.no,7,true)}}
$('tgn').onclick=()=>{TG.pick=(TG.pick+1)%3;dirty=true};
'''
rep('/* lessons: each button opens the film at its moment, with the now box showing */\n',
    BLOCK + '/* lessons: each button opens the film at its moment, with the now box showing */\n')

rep("cw=Math.max(160,r.width);ch=Math.max(160,r.height);", "cw=Math.max(160,r.width);ch=Math.max(160,r.height);TG.rh=r.height;")
# ---------------------------------------------------------------- controls
rep("for(const b of $('less').querySelectorAll('button'))b.onclick=()=>{if(b.dataset.snd&&!SND.on)$('snd').onclick();nbOn(true);setView('web');seek(+b.dataset.t);",
    "for(const b of $('less').querySelectorAll('button'))b.onclick=()=>{if(b.dataset.snd&&!SND.on)$('snd').onclick();if(!(b.dataset.v&&innerWidth<700))nbOn(true);setView(b.dataset.v||'web');seek(+b.dataset.t);")
rep("function setView(v){st.view=v;$('view').value=v;",
    "function setView(v){st.view=v;$('view').value=v;$('cvw').classList.toggle('tg',v==='tog');if(v==='tog')TG.key='';else $('tgn').hidden=true;"
    "cv.setAttribute('aria-label',v==='tog'?'The same moment of the film in four pictures: the spider on her web, the count\\u2019s coil, the web as a tube, and the rows as a score':TG.lab);")
rep("  if(x>=12&&x<=12+s&&y>=ch-s-12&&y<=ch-12){setView(st.view==='web'?'follow':'web');return}",
    "  if(st.view==='tog'){if(tgOut(x,y)){tgClick(x,y);return}}else if(x>=12&&x<=12+s&&y>=ch-s-12&&y<=ch-12){setView(st.view==='web'?'follow':'web');return}")
rep("const r=cv.getBoundingClientRect(),c=nbHit(e.clientX-r.left,e.clientY-r.top)?'pointer':'';",
    "const r=cv.getBoundingClientRect(),px=e.clientX-r.left,py=e.clientY-r.top,c=(st.view==='tog'&&tgOut(px,py)?tgCan(tgAt(px,py)):nbHit(px,py))?'pointer':'';")
rep("playing:st.playing,nowbox:st.nowbox,story:st.story}))", "playing:st.playing,nowbox:st.nowbox,story:st.story,pick:TG.pick}))")
rep("if(typeof d.story==='boolean')stOn(d.story);if(d.view)setView(d.view)}",
    "if(typeof d.story==='boolean')stOn(d.story);if(typeof d.pick==='number')TG.pick=((d.pick|0)%3+3)%3;if(d.view)setView(d.view)}")
rep("window.__web={sim,st,seek,setView,", "window.__web={tg:{S:TG,info:tgInfo,at:tgAt,can:tgCan,co:CO,tu:TU},sim,st,seek,setView,")

# ---------------------------------------------------------------- lesson twelve
rep('<h2>Eleven things to watch</h2>', '<h2>Twelve things to watch</h2>')
rep("ls?'Eleven things to watch, in order. Each one opens the film at that moment.'", "ls?'Twelve things to watch, in order. Each one opens the film at that moment.'")
rep('data-snd="1">Hear the count begin</button></li>\n</ol>',
    'data-snd="1">Hear the count begin</button></li>\n'
    '<li><h3>Four pictures, one clock</h3><p><b>Watch</b> Side by side with the web run three other pictures of the same moment. '
    'The count&rsquo;s coil sets the nows on a spiral of square roots: now n stands &radic;n from the middle, each step one unit long. '
    'The tube is the tenth lesson running live, with her as an open ring on its wall. '
    'The score is the eleventh written out: now across, pitch up, a line at the row that sounds. '
    'Where there is not room for all three, Next brings them one at a time.</p>'
    '<p><b>On the surface</b> On the web the sticky spiral&rsquo;s count is laid from the rim inward; on the coil the same count runs from the middle out, bright as far as it is laid. '
    'The diamond is the now and the ring its far side with 440, which comes in from the rim as she does; they meet at 220. '
    'The dotted line passes through 296 and 414, the nearest any two of the 440 points come to standing in line with the middle: 118 steps and one turn apart, 0.0001&deg; off. '
    'The short ticks mark every sixteenth now from 1; no two of them stand in line. '
    'With the now box open, touch a number already laid, on coil or score, and the web shows that crossing.</p>'
    '<button type="button" data-t="319.2" data-play="1" data-v="tog">Show the four side by side</button></li>\n</ol>')
rep('The tenth and the eleventh are readings, of the drawing and of the rows, not reports.',
    'The tenth, the eleventh and the twelfth are readings, of the drawing, of the rows and of the count, not reports.')

# ---------------------------------------------------------------- Sources
rep('</dl>\n<p><b>Coverage:</b>',
    '</dl>\n<h3>Four pictures, one clock</h3>\n<dl>\n'
    '<dt>Whose reading this is</dt><dd>The side-by-side view answers a wish for this film: one script of nows told in several pictures that run together. '
    'The coil, the tube and the score are readings offered for the film. None is a report about spiders, and nothing the spider does here depends on them.</dd>\n'
    '<dt>What is drawn</dt><dd>All four pictures are drawn from the film&rsquo;s one timeline at the same instant, and the view adds nothing to that timeline. '
    'The coil is the square-root spiral of the tunnel section carried on to 440 points: 6.33 turns, out to 20.98 steps from the middle. '
    'In each stage of building the count starts again at nought, so the bright part of the coil starts again too; once the web is finished the whole count stays lit. '
    'The tube follows the rule of lesson ten and shows only the threads on the web at that moment. The score sets each number at the pitch the sound gives it, between 110 and 440.</dd>\n'
    '<dt>What is computed</dt><dd>Among all pairs of the 440 points, 296 and 414 come nearest to standing in line with the middle: 0.00011&deg; apart, 13 times nearer than the next pair, 153 and 348. '
    'They are 118 steps and one turn apart, and their distances from the middle differ by 3.142 steps. '
    'Every sixteenth point from 1 gives 28 marks; the nearest two of them, 33 and 145, are 0.72&deg; apart.</dd>\n'
    '<dt>What does not follow</dt><dd>The near miss at 118 steps is arithmetic on square roots and depends on nothing but the count: among any 440 such points some pair must come nearest. '
    'The living files tell 118 as an out and a back. That the coil&rsquo;s nearest return is also 118 steps is a match of numbers, kept here because matches were asked for, and nothing here shows it is more than that. '
    'The coil does not show the web&rsquo;s radii: on the web a radius gathers, lap after lap, every 26th now into one straight line, while on the coil such nows wander round, turning less from each to the next: from 295&deg; down to 73&deg; for the comb that starts at 14.</dd>\n'
    '</dl>\n<p><b>Coverage:</b>')

rep('The eleventh is heard; see The rows as chords.', 'The eleventh is heard; see The rows as chords. The twelfth sets four pictures side by side; see Four pictures, one clock.')
# ---------------------------------------------------------------- the page's description, kept true
m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
assert m
new = ('Webbing a universe is aiming: an animated simulation of a garden spider building an orb web and catching prey in it. '
       'Play, pause, scrub, change speed, follow the spider in close-up, or set the web side by side with a square-root coil of its count, a tube and a score. '
       'Sound plays each stitch as a chord. A scrolling box tells the story in the spider&rsquo;s voice, and a side panel counts every stitch as a now box from 0 to 440, with prime crossings marked. '
       'With a storyboard, lessons and sources. A dark night-garden scene; also called a spider web construction animation or orb-weaver explainer.')
assert len(new) < 600, len(new)
s = s.replace(m.group(0), '<meta name="claude:search" content="' + new + '">')

open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s.encode('utf-8')), 'bytes; description', len(new), 'chars')
