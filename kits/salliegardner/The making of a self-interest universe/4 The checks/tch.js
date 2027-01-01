// touch tests: node tch.js W H
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const W=+(process.argv[2]||1100),H=+(process.argv[3]||800);
  const pg=await b.newPage({viewport:{width:W,height:H}});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));pg.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_/.test(m.text()))errs.push('CONSOLE '+m.text())});
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(600);
  const at=async(t,view)=>pg.evaluate(([t,view])=>{__web.st.playing=false;if(view)__web.setView(view);__web.seek(t);__web.draw()},[t,view||null]);
  const pt=async(no,u)=>pg.evaluate(([no,u])=>{const c=__web.sim.cross[no],th=c.th,cam=__web.cam(),r=document.getElementById('cv').getBoundingClientRect();
    const x=th.a[0]+(th.b[0]-th.a[0])*u,y=th.a[1]+(th.b[1]-th.a[1])*u;return[r.left+cam.ox+x*cam.sc,r.top+cam.oy+y*cam.sc]},[no,u]);
  const S=()=>pg.evaluate(()=>{const g=id=>document.getElementById(id);return{touch:__web.st.touch?__web.st.touch.no:null,
    rows:[...document.querySelectorAll('#nbt .r, #nbr .r')].filter(r=>!r.hidden).slice(0,2).map(r=>[r.querySelector('.lg').textContent,r.children[2].textContent,r.children[3].textContent,r.children[4].textContent].join(' | ')),
    chain:g('nbch').hidden?null:g('nbcht').textContent+' :: '+[...g('nbchn').children].map(e=>e.tagName==='I'?'<>':e.textContent+(e.className.includes('t')?'!':'')+(e.className.includes('p')?'*':'')).join(' '),
    ring:g('nbtch').getAttribute('display')!=='none'?[g('nbtch').getAttribute('cx'),g('nbtch').getAttribute('cy')]:null,cursor:g('cv').style.cursor}});
  const out={};
  await at(700);
  // touch piece 137 near its end: crossing 137
  let p=await pt(137,.8);await pg.mouse.move(p[0],p[1]);await pg.waitForTimeout(50);await pg.mouse.click(p[0],p[1]);await pg.waitForTimeout(120);out.t137=await S();
  await pg.screenshot({path:'/home/claude/orbweb_test/tch_137.jpg',type:'jpeg',quality:88});
  // near its start: crossing 136
  p=await pt(137,.2);await pg.mouse.click(p[0],p[1]);await pg.waitForTimeout(120);out.t136=await S();
  // same again clears
  await pg.mouse.click(p[0],p[1]);await pg.waitForTimeout(120);out.cleared=await S();
  // a prime: 79's piece end
  p=await pt(79,.9);await pg.mouse.click(p[0],p[1]);await pg.waitForTimeout(120);out.t79=await S();
  await pg.screenshot({path:'/home/claude/orbweb_test/tch_79.jpg',type:'jpeg',quality:88});
  // empty space clears
  await pg.mouse.click(40,300);await pg.waitForTimeout(120);out.empty=await S();
  // a cut piece cannot be touched after the first fly (92 was cut out)
  p=await pt(92,.5);await pg.mouse.click(p[0],p[1]);await pg.waitForTimeout(120);out.cut92=await S();
  // during building: touch a laid piece at t=420, then scrub back before it was laid: the touch hides, then returns
  await at(420.3);p=await pt(60,.7);await pg.mouse.click(p[0],p[1]);await pg.waitForTimeout(120);out.build=await S();
  await at(330);await pg.waitForTimeout(80);out.before=await S();await at(420.3);await pg.waitForTimeout(80);out.again=await S();
  // an unlaid piece cannot be touched
  p=await pt(300,.5);await pg.mouse.click(p[0],p[1]);await pg.waitForTimeout(120);out.unlaid=await S();
  // follow view
  await at(700,'follow');await pg.waitForTimeout(80);p=await pt(431,.7);await pg.mouse.click(p[0],p[1]);await pg.waitForTimeout(120);out.follow=await S();
  await pg.screenshot({path:'/home/claude/orbweb_test/tch_follow.jpg',type:'jpeg',quality:88});
  // strike chain: marker progress through the first strike
  await at(700,'web');await pg.mouse.click(40,300);
  const prog=[];for(const t of [669.6,671,673.2,673.5,673.8,674.5,676.5,677.3,678,678.6]){await at(t);await pg.waitForTimeout(40);const s=await S();prog.push(t+': '+(s.chain?s.chain.replace(/.*:: /,''):'-'))}
  out.strike1=prog;
  const prog2=[];for(const t of [686.7,688.6,689.3,690.5,692,692.6]){await at(t);await pg.waitForTimeout(40);const s=await S();prog2.push(t+': '+(s.chain?s.chain.replace(/.*:: /,''):'-'))}
  out.strike2=prog2;
  await at(673.6);await pg.waitForTimeout(60);await pg.screenshot({path:'/home/claude/orbweb_test/tch_strike.jpg',type:'jpeg',quality:88});
  // now box off: no touch
  await at(700);await pg.click('#nbx');await pg.waitForTimeout(200);p=await pt(137,.8);await pg.mouse.click(p[0],p[1]);await pg.waitForTimeout(100);out.off=await S();await pg.click('#nbx');
  console.log(JSON.stringify(out,null,1));console.log(errs.length?errs.join('\n'):'no errors');
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
