const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const pg=await b.newPage({viewport:{width:1280,height:800}});await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto('http://127.0.0.1:8765/index.html?plain=1',{waitUntil:'domcontentloaded'});await pg.waitForFunction(()=>window.__web&&window.__web.hld.init(),null,{timeout:15000});
  const v=await pg.evaluate(()=>{const s=__web.sim,H=s.H,ang=p=>Math.atan2(p[1]-H[1],p[0]-H[0]);      // screen angle about the hub; y runs down, so a growing angle is clockwise on the screen
    const turn=(pts)=>{let cw=0,ccw=0,tot=0;for(let i=1;i<pts.length;i++){let d=ang(pts[i])-ang(pts[i-1]);while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;tot+=d;if(d>1e-9)cw++;else if(d<-1e-9)ccw++}return{cw,ccw,turns:tot/(2*Math.PI)}};
    const aux=s.threads.filter(t=>t.kind==='aux').sort((a,b)=>a.t0-b.t0),st=s.cross.map(c=>c.p);
    const rd=p=>Math.hypot(p[0]-H[0],p[1]-H[1]);
    return{R0:s.R[0].u,R1:s.R[1].u,R1ang:s.R[1].ang,auxN:aux.length,aux:turn([aux[0].a].concat(aux.map(t=>t.b))),auxR:[rd(aux[0].a),rd(aux[aux.length-1].b)],sticky:turn(st),stickyR:[rd(st[0]),rd(st[st.length-1])],hubLaps:null}});
  console.log(JSON.stringify(v));await b.close()})();
