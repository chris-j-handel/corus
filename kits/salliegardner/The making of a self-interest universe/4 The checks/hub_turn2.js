const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage({viewport:{width:1280,height:860}});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(process.env.ORB_URL,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.e8);
  const out=await p.evaluate(()=>{const W=__web,E=W.e8,S=W.sim;const sh=x=>JSON.stringify(x,(k,v)=>typeof v==='number'?+v.toFixed(2):v).slice(0,330);
    const o={faces:(S.faces||[]).slice(0,12).map(sh),prey:(S.prey||[]).slice(0,6).map(sh),pulses:(S.pulses||[]).filter(x=>(x.t||x.t0||0)>655).slice(0,8).map(sh)};
    o.caps=(S.caps||[]).filter(c=>c.t>640||c.t0>640).map(sh);
    o.stages=(S.stages||[]).slice(-6).map(sh);
    const P=[];for(let t=660;t<=675;t+=0.75){let q;try{q=S.pose(t)}catch(e){q={err:String(e)}};P.push(t.toFixed(2)+' '+sh(q).slice(0,200))}o.pose=P;
    // moves around the hub: the film's own name for what she does
    const M=[];let last='';for(let t=656;t<=692;t+=0.05){let m;try{m=S.moveAt(t)}catch(e){m=null};const s=m&&(m.label||m.name||m.k||JSON.stringify(m).slice(0,80));if(s!==last){M.push(t.toFixed(2)+' '+s);last=s}}o.moves=M.slice(0,60);
    o.gotFirst=E.got.length?{t:E.got[0].t,i:E.got[0].i,n:E.got.length,legs:[...new Set(E.got.map(g=>g.i))],times:[E.got[0].t,E.got[E.got.length-1].t]}:null;
    return o});
  console.log(JSON.stringify(out,null,1).slice(0,12000));await b.close()})();
