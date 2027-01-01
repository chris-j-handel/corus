// her ties of the sticky spiral in order, with her move on to the next tie and the two cues at each, read from the film itself
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage();await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await p.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html?plain=1',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.hld.init(),null,{timeout:20000});
const d=await p.evaluate(()=>{const s=__web.sim,C=__web.cue.all(),f=v=>+v.toFixed(3),X=s.cross,segs=s.segs,N=s.R.length;
  let q=0;const between=(a,b)=>{const out=[];while(q<segs.length&&segs[q].t1<=a+1e-9)q++;for(let k=q;k<segs.length&&segs[k].t0<b-1e-9;k++){const m=segs[k].m;if(m&&m!=='stitch'&&out[out.length-1]!==m)out.push(m)}return out};
  const tn=[];for(const t of s.stitches){if(s.stageAt(t+1e-6).id!=='sticky')continue;const w=s.nowAt(t+1e-6);if(!w.turn)tn[w.n]=t}
  const ties=X.map((c,n)=>({no:c.no,ri:c.ri,t:f(tn[c.no]),tCross:f(c.t),d:f(Math.hypot(c.p[0]-s.H[0],c.p[1]-s.H[1])),lastLap:C[c.no].o?1:0,firstSpiral:C[c.no].i?1:0,dout:C[c.no].dout==null?null:f(C[c.no].dout),din:C[c.no].din==null?null:f(C[c.no].din)}));
  for(let n=0;n+1<X.length;n++){ties[n].moveOn=between(tn[n],tn[n+1]);ties[n].stepOn=((X[n+1].ri-X[n].ri)%N+N)%N}
  return{N,T:s.T,ties,nScenes:tn.length,uturns:s.uturns.map(f),stages:s.stages.map(g=>({id:g.id,t:f(g.t)})),seq:s.seq.map(e=>({i:e.i,L:e.L,d:e.d,hp:e.hp?1:0}))}});
fs.writeFileSync(process.argv[2],JSON.stringify(d));console.log('ties',d.ties.length,'first',JSON.stringify(d.ties[0]),'last',JSON.stringify(d.ties[d.ties.length-1]),'uturns',d.uturns.length,'seq',d.seq.length,'N',d.N);await b.close()})();
