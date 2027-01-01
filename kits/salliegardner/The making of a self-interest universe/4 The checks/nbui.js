const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:1100,height:800}});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(600);
  const S=()=>pg.evaluate(()=>{const g=id=>document.getElementById(id),s=__web.sim,st=__web.st;return{t:+st.t.toFixed(2),playing:st.playing,h2:g('nbh2').textContent,of:g('nbof').textContent,stg:g('nbst').textContent,play:g('play').textContent,view:st.view,
    cv:[g('cv').width,g('cv').height],cvCss:Math.round(g('cv').getBoundingClientRect().width),nbHidden:g('nb').hidden,pressed:g('nbx').getAttribute('aria-pressed'),fwdDis:g('nbf').disabled,fly:[...document.querySelectorAll('#nbt .r')].map(r=>r.hidden?'':r.children[3].textContent).join('')}});
  const out={};
  out.start=await S();
  // step forward five times from a seek into the sticky spiral
  await pg.evaluate(()=>{__web.seek(330);__web.st.playing=true});await pg.waitForTimeout(100);
  const seq=[];for(let i=0;i<5;i++){await pg.click('#nbf');await pg.waitForTimeout(60);const s=await S();seq.push([s.h2.replace('The now box of ',''),s.playing,s.play])}
  out.fwd=seq;
  const seqb=[];for(let i=0;i<7;i++){await pg.click('#nbb');await pg.waitForTimeout(60);const s=await S();seqb.push(s.h2.replace('The now box of ','')+(s.stg.startsWith('U-turn')?'u':''))}
  out.back=seqb;
  // across a U-turn: find one and step over it
  const ut=await pg.evaluate(()=>__web.sim.uturns[0]);
  await pg.evaluate(t=>{__web.seek(t-1)},ut);await pg.waitForTimeout(60);
  const us=[];for(let i=0;i<6;i++){await pg.click('#nbf');await pg.waitForTimeout(60);const s=await S();us.push(s.h2.replace('The now box of ','')+(s.stg.startsWith('U-turn')?'u':''))}
  out.uturn=us;
  // stage boundary: last scaffold stitch to first sticky
  await pg.evaluate(()=>{__web.seek(311)});await pg.waitForTimeout(60);
  const sb=[];for(let i=0;i<6;i++){await pg.click('#nbf');await pg.waitForTimeout(60);const s=await S();sb.push(s.stg+' '+s.of)}
  out.boundary=sb;
  // the end: stitches of the finish, then the two flies, then nothing
  await pg.evaluate(()=>{__web.seek(658)});await pg.waitForTimeout(60);
  const en=[];for(let i=0;i<7;i++){const dis=await pg.evaluate(()=>document.getElementById('nbf').disabled);if(dis){en.push('disabled');break}await pg.click('#nbf');await pg.waitForTimeout(60);const s=await S();en.push(s.t+' '+s.stg+' '+s.of+(s.fly?' fly '+s.fly:''))}
  out.end=en;
  // back from the very start
  await pg.evaluate(()=>{__web.seek(1)});await pg.click('#nbb');await pg.waitForTimeout(60);out.backAtStart=(await S()).t;
  // from the storyboard, a step returns to the film
  await pg.selectOption('#view','board');await pg.waitForTimeout(200);await pg.click('#nbf',{force:true}).catch(e=>out.boardClick='not clickable (covered)');await pg.waitForTimeout(100);out.afterBoard=(await S()).view;
  await pg.selectOption('#view','web');
  // toggle
  const a=await S();await pg.click('#nbx');await pg.waitForTimeout(300);const o=await S();await pg.click('#nbx');await pg.waitForTimeout(300);const c=await S();
  out.toggle=[[a.nbHidden,a.pressed,a.cvCss,a.cv],[o.nbHidden,o.pressed,o.cvCss,o.cv],[c.nbHidden,c.pressed,c.cvCss,c.cv]];
  // keyboard: buttons reachable and labelled
  out.labels=await pg.evaluate(()=>['nbb','nbf','nbx'].map(i=>{const e=document.getElementById(i);return[e.getAttribute('aria-label')||e.textContent,e.tabIndex,Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height)]}));
  console.log(JSON.stringify(out,null,1));console.log(errs.length?errs.join('\n'):'no errors');
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
