// panel checks: node nbq.js W H
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const W=+(process.argv[2]||1100),H=+(process.argv[3]||800);
  const pg=await b.newPage({viewport:{width:W,height:H}});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));pg.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_/.test(m.text()))errs.push('CONSOLE '+m.text())});
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(500);
  const at=async t=>pg.evaluate(t=>{__web.st.playing=false;__web.seek(t);__web.draw();const g=id=>document.getElementById(id);
    return{t,h2:g('nbh2').textContent,now:g('nbst').textContent+' / '+g('nbof').textContent,msg:g('nbmsg').hidden?'':g('nbmsg').textContent,c:g('nbc').textContent,
      six:[0,1,2,3,4,5].map(i=>g('nb'+i).textContent+(g('nb'+i).getAttribute('class')==='p'?'*':'')).join(' '),
      rows:[...document.querySelectorAll('#nbt .r, #nbr .r')].filter(r=>!r.hidden).map(r=>[r.children[0].className.slice(4),r.querySelector('.lg').textContent,r.children[2].textContent,r.children[3].textContent,r.children[4].textContent].join(' | ')),
      why:g('nbwhy').textContent,cas:g('nbcas').textContent,fly:g('nbfly').getAttribute('display')!=='none'?[g('nbfly').getAttribute('cx'),g('nbfly').getAttribute('cy')]:null,rot:g('nbg').getAttribute('transform'),fwd:g('nbf').disabled}},t);
  for(const t of (process.argv[4]||'5,30,330,500,654.2,662.8,669.7,674,686.7,700').split(',').map(Number)){const r=await at(t);console.log(JSON.stringify(r))}
  const geo=await pg.evaluate(()=>{const g=id=>document.getElementById(id),R=e=>{const r=e.getBoundingClientRect();return[Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]};
    const nb=g('nb');return{nb:R(nb),cv:R(g('cv')),scrollH:nb.scrollHeight,clientH:nb.clientHeight,docW:document.documentElement.scrollWidth,
      over:[...document.querySelectorAll('#nb .r:not([hidden]) small, #nb .r:not([hidden]) .f')].filter(e=>e.scrollWidth>e.clientWidth+1).length}});
  console.log(JSON.stringify(geo));
  if(errs.length)console.log(errs.join('\n'));else console.log('no errors');
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
